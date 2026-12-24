#!/usr/bin/env node
/**
 * Read-only five-evidence verifier for DSH natural runs (K3.2 Flash baseline).
 * Does not trigger a model call, edit a schedule, release a lock, or write lane-status.
 * Exit: 0=VERIFIED_PASS, 3=PENDING/RUNNING, 1=FAILED, 2=usage/read error.
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath } from 'node:url';
import { dshLaneIndex } from './dsh-delivery-index.mjs';

const SCRIPT_REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const LANES = ['ZP-daily-content', 'ZP-weekly-meta', 'ZP-blog-deepfix', 'ZP-k3-review', 'ZP-cron-watchdog'];
const GOOD_VERDICTS = new Set(['OK', 'PARTIAL', 'NO_OP']);
const EXPECTED_MODEL = { provider: 'kimi-coding', model: 'k3d2-flash', reasoningEffort: 'low' };
const GRACE_MIN = 45;

function localDay(value) {
  const d = value instanceof Date ? value : new Date(value);
  if (Number.isNaN(d.getTime())) return null;
  const p = (n) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`;
}

function localScheduleDate(day, hhmm) {
  const [y, m, d] = day.split('-').map(Number);
  const [hh, mm] = hhmm.split(':').map(Number);
  return new Date(y, m - 1, d, hh, mm, 0, 0);
}

function splitZstdFrames(buf) {
  const frames = [];
  let p = 0;
  while (p + 4 <= buf.length) {
    const magic = buf.readUInt32LE(p);
    if (magic >= 0x184d2a50 && magic <= 0x184d2a5f) {
      const sz = buf.readUInt32LE(p + 4);
      p += 8 + sz;
      continue;
    }
    if (magic !== 0xfd2fb528) throw new Error(`bad zstd magic at ${p}`);
    const start = p;
    p += 4;
    const fhd = buf[p++];
    const fcsFlag = fhd >> 6;
    const single = (fhd >> 5) & 1;
    const checksum = (fhd >> 2) & 1;
    const dictFlag = fhd & 3;
    if (!single) p += 1;
    p += [0, 1, 2, 4][dictFlag];
    p += fcsFlag === 0 ? (single ? 1 : 0) : (fcsFlag === 1 ? 2 : (fcsFlag === 2 ? 4 : 8));
    while (true) {
      if (p + 3 > buf.length) throw new Error('truncated zstd block');
      const bh = buf.readUIntLE(p, 3);
      p += 3;
      const last = bh & 1;
      const type = (bh >> 1) & 3;
      const bs = bh >> 3;
      if (type === 0 || type === 2) p += bs;
      else if (type === 1) p += 1;
      else throw new Error('reserved zstd block type');
      if (last) break;
    }
    if (checksum) p += 4;
    frames.push(buf.subarray(start, p));
  }
  return frames;
}

function decodeSessionLines(file) {
  const buf = fs.readFileSync(file);
  const text = Buffer.concat(splitZstdFrames(buf).map((f) => zlib.zstdDecompressSync(f))).toString('utf8');
  return text.split(/\r?\n/).filter(Boolean).map((line) => {
    try { return JSON.parse(line); } catch { return null; }
  }).filter(Boolean);
}

function findSessionLog(root, sessionId) {
  if (!sessionId || !/^[A-Za-z0-9-]+$/.test(sessionId) || !fs.existsSync(root)) return null;
  for (const entry of fs.readdirSync(root, { withFileTypes: true })) {
    if (!entry.isDirectory()) continue;
    const candidate = path.join(root, entry.name, sessionId, 'session.v4.jsonl.zstd');
    if (fs.existsSync(candidate)) return candidate;
  }
  return null;
}

function readJsonSafe(file, fallback = null) {
  try { return JSON.parse(fs.readFileSync(file, 'utf8')); } catch { return fallback; }
}

function expectedStartFor(lane, day, repo, dshLane) {
  const cfg = readJsonSafe(path.join(repo, '.hermes', 'cron-lanes.json'), {});
  const found = (cfg.lanes || []).find((x) => x.task === lane);
  if (found?.start) return found.start;
  const local = String(dshLane?.next_scheduled_at_local || '');
  return local.match(/\d{2}:\d{2}/)?.[0] || null;
}

function chooseDelivery(index, lane, day, expectedStart) {
  const rows = (index.delivery_history || []).map((x) => ({
    scheduledAt: x.scheduled_at_utc,
    deliveredAt: x.delivered_at_utc,
    targetSessionId: x.target_session,
  })).filter((x) => x.deliveredAt && localDay(x.deliveredAt) === day && x.targetSessionId);
  if (index.last_delivered_at_utc && index.last_target_session) {
    rows.push({ scheduledAt: index.last_scheduled_at_utc, deliveredAt: index.last_delivered_at_utc, targetSessionId: index.last_target_session });
  }
  const unique = [...new Map(rows.map((x) => [`${x.deliveredAt}|${x.targetSessionId}`, x])).values()];
  const expected = expectedStart ? localScheduleDate(day, expectedStart) : null;
  const matching = expected ? unique.filter((x) => {
    const scheduled = new Date(x.scheduledAt || x.deliveredAt);
    return Math.abs(scheduled.getTime() - expected.getTime()) <= 20 * 60000;
  }) : unique;
  const pool = matching.length ? matching : unique;
  return pool.sort((a, b) => String(a.deliveredAt).localeCompare(String(b.deliveredAt))).at(-1) || null;
}

function selectBusRun(repo, lane, day, delivery) {
  const file = path.join(repo, '.hermes', 'logs', 'lane-runs.jsonl');
  if (!fs.existsSync(file)) return null;
  const rows = fs.readFileSync(file, 'utf8').split(/\r?\n/).filter(Boolean).map((line) => {
    try { return JSON.parse(line); } catch { return null; }
  }).filter((r) => r && r.lane === lane && !r.test_record && r.phase !== 'preflight'
    && (String(r.fired_at || '').startsWith(day) || String(r.ended_at || '').startsWith(day)));
  if (!rows.length) return null;
  const minTime = delivery ? new Date(delivery.deliveredAt).getTime() - 15 * 60000 : -Infinity;
  const recent = rows.filter((r) => {
    const t = Date.parse(r.ended_at || r.fired_at || '');
    return Number.isFinite(t) ? t >= minTime : true;
  });
  return (recent.length ? recent : rows).sort((a, b) => String(a.ended_at || a.fired_at).localeCompare(String(b.ended_at || b.fired_at))).at(-1);
}

function selectReport(repo, lane, day) {
  const dirs = [path.join(repo, '.hermes', 'logs'), path.join(repo, '.hermes', 'reports')];
  const candidates = [];
  for (const dir of dirs) {
    if (!fs.existsSync(dir)) continue;
    for (const name of fs.readdirSync(dir)) {
      if (!name.startsWith(`${day}-`) || !name.endsWith('.md') || name.endsWith('.failure.md')) continue;
      const owned = name.endsWith(`-${lane}.md`) || name.endsWith(`-${lane.replace(/^ZP-/, '')}.md`);
      if (!owned) continue;
      const full = path.join(dir, name);
      const text = fs.readFileSync(full, 'utf8');
      const fields = ['VERDICT', 'CONSUMED', 'DELIVERED', 'NEXT'].every((f) => new RegExp(`^[-*\\s]*\\*?\\*?${f}\\*?\\*?:\\s*\\S.*$`, 'm').test(text));
      const vm = text.match(/^[-*\s]*\*?\*?VERDICT\*?\*?:\s*\*?\*?(OK|PARTIAL|NO_OP|BLOCKED|FAILED|STALE)\*?\*?(?=\s*$|\s*[—–\-:：()（）])/m);
      const autoFilled = /VERDICT\*?\*?:.*AUTO-FILL/i.test(text.match(/^.*VERDICT.*$/m)?.[0] || '');
      candidates.push({ file: path.relative(repo, full).replace(/\\/g, '/'), fields_complete: fields, verdict: vm ? vm[1] : null, auto_filled: autoFilled, mtime: fs.statSync(full).mtimeMs });
    }
  }
  candidates.sort((a, b) => Number(b.fields_complete && !b.auto_filled) - Number(a.fields_complete && !a.auto_filled) || b.mtime - a.mtime);
  return candidates[0] || null;
}

function inspectSession(sessionRoot, delivery) {
  if (!delivery?.targetSessionId) return { session_file: null, headers: [], turn_ends: [], error: 'NO_TARGET_SESSION' };
  const file = findSessionLog(sessionRoot, delivery.targetSessionId);
  if (!file) return { session_file: null, headers: [], turn_ends: [], error: 'SESSION_LOG_NOT_FOUND' };
  const events = decodeSessionLines(file);
  const after = new Date(delivery.deliveredAt).getTime() - 5 * 60000;
  const headers = [];
  const turnEnds = [];
  for (const e of events) {
    if (!Number.isFinite(Number(e.time)) || Number(e.time) < after) continue;
    if (e.type === 'request/header') {
      const c = e.data?.header?.config || {};
      headers.push({ time: e.time, provider: c.provider || null, model: c.model || null, reasoningEffort: c.reasoningEffort ?? null });
    } else if (e.type === 'turn/end') {
      turnEnds.push({ time: e.time, kind: e.data?.reason?.kind || null, status: e.data?.reason?.error?.status || null, code: e.data?.reason?.error?.code || null });
    }
  }
  return { session_file: file, headers, turn_ends: turnEnds, error: null };
}

export function verifyNaturalRun(options) {
  const repo = options.repo || SCRIPT_REPO;
  const lane = options.lane || 'ZP-k3-review';
  const day = options.date || localDay(new Date());
  const now = options.now instanceof Date ? options.now : new Date(options.now || Date.now());
  const graceMin = options.graceMin ?? GRACE_MIN;
  if (!LANES.includes(lane)) throw new Error(`unsupported lane ${lane}`);
  const index = dshLaneIndex(options.schedule || undefined).lanes.find((x) => x.lane === lane);
  if (!index || !index.schedule_id) return { status: 'FAILED', reason: 'LANE_NOT_SCHEDULED_IN_DSH', lane, day };
  const expectedStart = expectedStartFor(lane, day, repo, index);
  if (!expectedStart) return { status: 'NOT_DUE_TODAY', lane, day };
  const expected = localScheduleDate(day, expectedStart);
  const graceEnd = new Date(expected.getTime() + graceMin * 60000);
  const delivery = chooseDelivery(index, lane, day, expectedStart);
  const session = inspectSession(options.sessionsDir || path.join(os.homedir(), '.dsh', 'sessions'), delivery);
  const latestHeader = session.headers.slice().sort((a, b) => a.time - b.time).at(-1) || null;
  const modelOk = Boolean(latestHeader && latestHeader.provider === EXPECTED_MODEL.provider
    && latestHeader.model === EXPECTED_MODEL.model && latestHeader.reasoningEffort === EXPECTED_MODEL.reasoningEffort);
  const run = selectBusRun(repo, lane, day, delivery);
  const busOk = Boolean(run && GOOD_VERDICTS.has(run.verdict) && run.report_auto_generated !== true);
  const report = selectReport(repo, lane, day);
  const reportOk = Boolean(report && report.fields_complete && !report.auto_filled && GOOD_VERDICTS.has(report.verdict));
  const scheduleOk = Boolean(delivery && delivery.deliveredAt && delivery.targetSessionId);
  const lockFile = path.join(repo, '.hermes', 'locks', 'lane.lock');
  const lock = fs.existsSync(lockFile) ? readJsonSafe(lockFile, { unreadable: true }) : null;
  const lockReleased = !lock;
  const evidence = {
    model_header: { ok: modelOk, expected: EXPECTED_MODEL, observed: latestHeader, headers_after_delivery: session.headers.length, session_log_error: session.error },
    bus_run: { ok: busOk, run_id: run?.run_id || null, verdict: run?.verdict || null, ended_at: run?.ended_at || null, blocked_reason: run?.blocked_reason || null },
    daily_report: { ok: reportOk, ...(report || { file: null }) },
    schedule_delivery: { ok: scheduleOk, scheduled_at: delivery?.scheduledAt || null, delivered_at: delivery?.deliveredAt || null, target_session: delivery?.targetSessionId || null, last_delivery_now: index.last_delivered_at_utc },
    lock_release: { ok: lockReleased, lock: lock },
    turn_ends: session.turn_ends,
  };
  const checksOk = modelOk && busOk && reportOk && scheduleOk && lockReleased;
  let status = 'FAILED';
  if (checksOk) status = 'VERIFIED_PASS';
  else if (now.getTime() < expected.getTime()) status = 'PENDING_NOT_DUE';
  else if (now.getTime() < graceEnd.getTime() && !((modelOk && session.headers.length) || run)) status = 'PENDING_GRACE_OR_RUNNING';
  else if (session.turn_ends.length === 0 && now.getTime() < graceEnd.getTime() && !run) status = 'RUNNING_OR_AWAITING_REPORT';
  return { status, lane, day, expected_start_local: `${day} ${expectedStart}`, grace_end_local: `${localDay(graceEnd)} ${String(graceEnd.getHours()).padStart(2, '0')}:${String(graceEnd.getMinutes()).padStart(2, '0')}`, evaluated_at: now.toISOString(), all_five_evidence_pass: checksOk, evidence };
}

function makeZstd(frames) {
  return Buffer.concat(frames.map((s) => zlib.zstdCompressSync(Buffer.from(s))));
}

function selftest() {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'k32-natural-verify-'));
  const repo = path.join(root, 'repo');
  const sessionId = 'session-selftest-k32';
  const day = '2026-12-24';
  const lane = 'ZP-k3-review';
  const expected = localScheduleDate(day, '12:05');
  const schedFile = path.join(root, 'schedule.json');
  const delivery = { scheduledAt: expected.toISOString(), deliveredAt: new Date(expected.getTime() + 60000).toISOString(), targetSessionId: sessionId };
  fs.mkdirSync(path.join(repo, '.hermes', 'logs'), { recursive: true });
  fs.mkdirSync(path.join(repo, '.hermes', 'locks'), { recursive: true });
  fs.writeFileSync(path.join(repo, '.hermes', 'cron-lanes.json'), JSON.stringify({ lanes: [{ task: lane, start: '12:05' }] }));
  fs.writeFileSync(schedFile, JSON.stringify({ tables: { tasks: { test: { record: { id: 'test', title: lane, prompt: `對應車道：\`${lane}\``, rrule: 'FREQ=DAILY' }, status: 'active', lastDelivery: delivery, deliveryHistory: { records: [delivery] } } } } }));
  const logDir = path.join(root, 'sessions', 'ws', sessionId);
  fs.mkdirSync(logDir, { recursive: true });
  const base = expected.getTime() + 120000;
  const ev = (type, time, data) => JSON.stringify({ type, time, data });
  const goodLines = [
    ev('request/header', base, { header: { config: EXPECTED_MODEL } }),
    ev('turn/end', base + 10000, { reason: { kind: 'completed' } }),
  ].join('\n') + '\n';
  const logFile = path.join(logDir, 'session.v4.jsonl.zstd');
  fs.writeFileSync(logFile, makeZstd([goodLines.slice(0, 40), goodLines.slice(40)]));
  const run = { run_id: 'r1', lane, fired_at: `${day} 12:05:00`, ended_at: `${day} 12:10:00`, verdict: 'PARTIAL', report_auto_generated: false, test_record: false };
  fs.writeFileSync(path.join(repo, '.hermes', 'logs', 'lane-runs.jsonl'), JSON.stringify(run) + '\n');
  const reportFile = path.join(repo, '.hermes', 'logs', `${day}-${lane}.md`);
  fs.writeFileSync(reportFile, 'VERDICT: PARTIAL\nCONSUMED: test\nDELIVERED: report\nNEXT: none\n');
  const baseOpts = { repo, lane, date: day, schedule: schedFile, sessionsDir: path.join(root, 'sessions') };
  const checks = [];
  const pass = verifyNaturalRun({ ...baseOpts, now: new Date(expected.getTime() + 30 * 60000) });
  checks.push(['all_five_pass', pass.status === 'VERIFIED_PASS']);
  const early = verifyNaturalRun({ ...baseOpts, now: new Date(expected.getTime() - 5 * 60000) });
  // Model and bus already exist in this synthetic fixture, so evidence can pass; use a clean repo for pre-due test.
  const cleanRepo = path.join(root, 'clean-repo');
  fs.cpSync(repo, cleanRepo, { recursive: true });
  fs.rmSync(path.join(cleanRepo, '.hermes', 'logs', 'lane-runs.jsonl'));
  fs.rmSync(reportFile.replace(repo, cleanRepo));
  const pending = verifyNaturalRun({ ...baseOpts, repo: cleanRepo, now: new Date(expected.getTime() - 5 * 60000) });
  checks.push(['before_due_pending_without_forced_delivery', pending.status === 'PENDING_NOT_DUE']);
  const wrongLog = [ev('request/header', base, { header: { config: { provider: 'deepseek-official', model: 'deepseek-flash', reasoningEffort: 'high' } } }), ev('turn/end', base + 10000, { reason: { kind: 'completed' } })].join('\n') + '\n';
  fs.writeFileSync(logFile, makeZstd([wrongLog]));
  const wrongModel = verifyNaturalRun({ ...baseOpts, now: new Date(expected.getTime() + 50 * 60000) });
  checks.push(['wrong_model_after_delivery_fails', wrongModel.status === 'FAILED' && !wrongModel.evidence.model_header.ok]);
  fs.writeFileSync(logFile, makeZstd([goodLines]));
  fs.writeFileSync(reportFile, 'VERDICT: STALE\nAUTO-FILL\n');
  const staleReport = verifyNaturalRun({ ...baseOpts, now: new Date(expected.getTime() + 60 * 60000) });
  checks.push(['auto_fill_report_rejected', staleReport.status === 'FAILED' && !staleReport.evidence.daily_report.ok]);
  fs.writeFileSync(reportFile, 'VERDICT: OK\nCONSUMED: x\nDELIVERED: x\nNEXT: x\n');
  fs.writeFileSync(path.join(repo, '.hermes', 'locks', 'lane.lock'), JSON.stringify({ lane, pid: 1 }));
  const locked = verifyNaturalRun({ ...baseOpts, now: new Date(expected.getTime() + 60 * 60000) });
  checks.push(['unreleased_lock_rejected', locked.status === 'FAILED' && !locked.evidence.lock_release.ok]);
  const failed = checks.filter(([, ok]) => !ok);
  fs.rmSync(root, { recursive: true, force: true });
  for (const [name, ok] of checks) console.log(`[selftest] ${ok ? 'PASS' : 'FAIL'} ${name}`);
  console.log(JSON.stringify({ status: failed.length ? 'FAIL' : 'PASS', checks: checks.length - failed.length, total: checks.length }));
  return failed.length ? 1 : 0;
}

const isMain = process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (isMain) {
  try {
    if (process.argv.includes('--selftest')) process.exit(selftest());
    const opt = (name) => { const prefix = `--${name}=`; return process.argv.slice(2).find((x) => x.startsWith(prefix))?.slice(prefix.length); };
    const result = verifyNaturalRun({ lane: opt('lane'), date: opt('date'), repo: opt('repo'), schedule: opt('schedule'), sessionsDir: opt('sessions-dir') });
    const out = opt('out');
    if (out) fs.writeFileSync(out, JSON.stringify(result, null, 2) + '\n', 'utf8');
    console.log(JSON.stringify(result, null, 2));
    process.exit(result.status === 'VERIFIED_PASS' ? 0 : (result.status === 'NOT_DUE_TODAY' || result.status.startsWith('PENDING') || result.status.startsWith('RUNNING')) ? 3 : 1);
  } catch (error) {
    console.error(JSON.stringify({ status: 'ERROR', message: error.message }));
    process.exit(2);
  }
}
