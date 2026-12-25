#!/usr/bin/env node
/**
 * scripts/lane-status.mjs -- 定时任务结果总线汇总器 (2026-09-19)
 *
 * 目的 (K3 2026-09-19 指令): 定时任务必须把「执行结果 + 数据」交给主程序做判断依据。
 *   本脚本把四处散落的证据汇成一份机器可读 + 一份人读的状态文件:
 *     A. .hermes/logs/lane-runs.jsonl    结构化 run 记录 (lane-git-commit.py / 后续 lane-preflight.py 写入)
 *     B. .hermes/logs/cron-ZP-<lane>.log wrapper 原始日志 (run start/end + dsh exit + guard 拦截)
 *     C. .hermes/logs|reports/<lane>     本 lane 报告文件 (文件名日期 token 必须等于目标日)
 *     D. Get-ScheduledTask 实测        (LastRunTime / LastTaskResult / NextRunTime, 不依赖控制台语言)
 *   输出:
 *     .hermes/logs/lane-status.json -- 主程序(含 cron prompt / 复盘流程)读取的判断依据
 *     .hermes/logs/lane-status.md   -- 人读一页 (5 lane x 近 N 天: 期望/实跑/verdict/证据)
 *
 * 用法: node scripts/lane-status.mjs [--days=7] [--json-only] [--quiet] [--no-sched]
 * 退出码: 0 = 无问题 / 1 = 存在 MISSING|FAILED|BLOCKED|STALE / 2 = 配置或读取错误
 *
 * 判据定义 (与 docs/2026-09-19-scheduler-source-of-truth-and-results-bus.md §五 P1-A 一致):
 *   OK      run 记录/日志证明跑过, 且产出文件名日期 == 目标日的报告
 *   FAILED  exit != 0 (run 记录 dsh_exit, 或 wrapper 日志 dsh exit) 或调度器 LastTaskResult != 0
 *   BLOCKED 前置检查拒绝执行 (记录 blocked_reason)
 *   MISSING 触发点已过 45min 但既无 run 记录也无 wrapper 日志 (9/17 之前「触发器真空」那类)
 *   STALE   跑过但当天没有「当天日期」的报告 => 空转/零产出 (9/17 21:17 那类: dsh 在已删除 worktree 空找 4 分钟)
 *   PENDING 触发点未到或仍在 45min 宽限期内
 */

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import os from 'node:os';
import zlib from 'node:zlib';
import { fileURLToPath } from 'node:url';
import { dshLaneIndex } from './dsh-delivery-index.mjs';

const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const LOGS = path.join(REPO, '.hermes', 'logs');
const REPORTS = path.join(REPO, '.hermes', 'reports');
const CFG = path.join(REPO, '.hermes', 'cron-lanes.json');
const RUNS = path.join(LOGS, 'lane-runs.jsonl');
const OUT_JSON = path.join(LOGS, 'lane-status.json');
const OUT_MD = path.join(LOGS, 'lane-status.md');
const GRACE_MIN = 45;
const DATE_RE = /\d{4}-\d{2}-\d{2}/;

const argv = process.argv.slice(2);
const DAYS = Number((argv.find((a) => a.startsWith('--days=')) || '').split('=')[1] || 7);
const JSON_ONLY = argv.includes('--json-only');
const QUIET = argv.includes('--quiet');
const NO_SCHED = argv.includes('--no-sched');

const pad = (n) => String(n).padStart(2, '0');
const fmt = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
const dayKey = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;

/**
 * 8 态执行状态机 (P3-12) —— 每次 lane 执行必须落在其中一个状态, 并只允许合法迁移:
 *   pending -> running -> completed            (正常)
 *   pending -> running -> failed -> pending    (瞬时失败, 下轮重试)
 *   pending -> running -> failed -> dead_letter(同因连败 >=2 次, 停止自动重试)
 *   pending -> blocked -> pending              (锁竞争/前置不过, 下轮重试)
 *   pending -> running -> quarantined          (产物可疑/毒数据, 需人工放行)
 *   pending -> skipped                         (显式判定无需执行, 如幂等命中)
 * 迁移表: 只允许下列边; 出现表外边 = 状态机违规 (problems 里报 STATE_MACHINE_VIOLATION)
 */
const STATE_MACHINE = {
  pending: ['running', 'skipped'],
  running: ['completed', 'failed', 'blocked', 'quarantined'],
  completed: [],
  failed: ['pending', 'dead_letter'],
  blocked: ['pending', 'dead_letter'],
  dead_letter: [],
  quarantined: ['pending', 'dead_letter'],
  skipped: [],
};
const VERDICT_TO_STATE = {
  OK: 'completed',
  PARTIAL: 'completed',
  NO_OP: 'completed',
  // 2026-12-13 P0-001/P1-008: DSH 已真实投递 (或当日报告存在) 但缺 run-context/锁/bus 行。
  // 内容交付是真的, 证据链是断的 —— 既不能判 MISSING (它不是没跑), 也不能判 OK。
  CONTENT_DELIVERED_BUT_BUS_PARTIAL: 'completed',
  RUNNING: 'running',
  PENDING: 'pending',
  MISSING: 'blocked',
  FAILED: 'failed',
  BLOCKED: 'blocked',
  STALE: 'quarantined',
  UNKNOWN: 'pending',
};
const FINALIZABLE_VERDICTS = ['OK', 'PARTIAL', 'NO_OP'];
const SUCCESS_VERDICTS = new Set(FINALIZABLE_VERDICTS);

/**
 * 恢复分类 (P3-11) —— 让执行层知道下一步该干什么, 而不是只看到"失败了":
 *   retry            瞬时/外部原因 (网络/额度/锁竞争) -> 下轮自然重跑
 *   modify_payload   输入或前置条件变了 (slug 不存在/文件改名/参数错) -> 先改入参再跑
 *   request_human    需 K3 动作 (管理员权限/拍板/外部平台) -> 附一条可粘贴命令
 *   abort            设计缺陷/红线冲突 -> 停手撞墙, 不带病重试第三次
 */
// 2026-12-23 21:20 K3 拍板：DSH 默认模型切到 kimi-coding/k3d2-flash。若当前默认 provider 已非
// deepseek-official，则历史 deepseek-official 402 属切换前旧轮，下一自然轮应用新模型 retry 而非 request_human。
function currentDshDefaultModel() {
  try {
    const p = process.env.DSH_DESKTOP_PATCH || 'C:\\Users\\Administrator\\.dsh\\profiles\\desktop\\cordis.patch.yml';
    if (!fs.existsSync(p)) return null;
    const txt = fs.readFileSync(p, 'utf8');
    const m = txt.match(/- id:\s*agent-default-model[\s\S]*?(?=\n- id:|$)/);
    if (!m) return null;
    const pick = (k) => { const x = m[0].match(new RegExp('\\b' + k + ':\\s*[\'"]?([^\\s\'"]+)[\'"]?')); return x ? x[1] : null; };
    const provider = pick('provider');
    return provider ? { provider, model: pick('model'), reasoningEffort: pick('reasoningEffort') } : null;
  } catch { return null; }
}
function currentDshDefaultProvider() {
  return currentDshDefaultModel()?.provider || null;
}
function readFundedSwitchState() {
  try {
    const p = path.join(REPO, '.hermes', 'logs', 'dsh-provider-switch-state.json');
    if (!fs.existsSync(p)) return null;
    return JSON.parse(fs.readFileSync(p, 'utf8'));
  } catch { return null; }
}

function recoveryPlan(status, lane, day, notes, exitCode) {
  const n = (notes || []).join(' ');
  const seatbelt = 'node scripts/lane-status.mjs --days=7';
  if (status === 'MISSING') {
    if (/DSH_DELIVERED_ZERO_EXECUTION/.test(n)) {
      return { action: 'request_human', reason: 'DSH 已投递到会话但无报告/无 bus（非 402 的零执行或未写完证据链）；先查目标会话日志再决定重试，禁止盲跑',
               evidence: notes.slice(0, 3).join(' ; ').slice(0, 320), retry_after_days: null };
    }
    return { action: 'request_human', reason: '触发点已过但无任何 run 记录 (调度器/执行器未装载)',
             evidence: `Get-ScheduledTask -TaskName ${lane} | Get-ScheduledTaskInfo`, retry_after_days: null };
  }
  if (status === 'BLOCKED') {
    if (/credential|DEEPSEEK_API_KEY|provider|model|dsh CLI/i.test(n)) return { action: 'request_human', reason: 'dsh 凭据/模型/运行时未通过预检; 不得盲目重试', evidence: 'powershell -NoProfile -ExecutionPolicy Bypass -File scripts\\repair-dsh-scheduler-credential.ps1', retry_after_days: null };
    if (/锁|lock/i.test(n)) return { action: 'retry', reason: '锁竞争 (另一条 lane 或人手会话持锁)', evidence: '.hermes/locks/lane.lock', retry_after_days: 0 };
    if (/preflight|前置|repo/i.test(n)) return { action: 'request_human', reason: '前置检查不过 (repo/worktree/branch)', evidence: `.hermes/logs/run-context-${lane}.json`, retry_after_days: null };
    return { action: 'retry', reason: '前置不过, 下轮重试', evidence: seatbelt, retry_after_days: 0 };
  }
  if (status === 'FAILED') {
    if (/Insufficient Balance|\bQUOTA\b|status["']?\s*[:=]\s*402|余额不足/i.test(n)) {
      const curProv = currentDshDefaultProvider();
      const sw = readFundedSwitchState();
      if (sw && sw.balance_available === true && sw.switched_at) {
        const swMs = Date.parse(sw.switched_at);
        const isoTimes = (n.match(/\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?/g) || []).map(Date.parse).filter(Number.isFinite);
        const preSwitch = isoTimes.length ? Math.max(...isoTimes) < swMs : String(day) < String(sw.switched_at).slice(0, 10);
        if (preSwitch) {
          return { action: 'retry',
                   reason: `历史 DeepSeek 402 发生在 2026-12-25 充值恢复切回 DeepSeek 之前（零余额旧轮）；K3 12-25 已拍板切回 deepseek-official/deepseek-flash 且实测余额 ¥${sw.balance_verified_cny} 可用，历史 402 闭合，下一自然轮重试`,
                   evidence: (notes.join(' ; ') || `lane=${lane} day=${day}`).slice(0, 320), retry_after_days: 0 };
        }
        return { action: 'request_human',
                 reason: `充值恢复切回 DeepSeek 后新轮仍返回 402 Insufficient Balance（当前默认 provider=${curProv}）：余额 ¥${sw.balance_verified_cny} 可能已耗尽或 key 异常；立即熔断禁止自动重试烧额度，需 K3 加充或拍板`,
                 evidence: (notes.join(' ; ') || `lane=${lane} day=${day}`).slice(0, 360), retry_after_days: null };
      }
      if (curProv && curProv !== 'deepseek-official') {
        return { action: 'retry',
                 reason: `历史 DeepSeek 402 属默认模型切换前旧轮；当前 DSH 默认 provider=${curProv}，下一自然轮重试`,
                 evidence: (notes.join(' ; ') || `lane=${lane} day=${day}`).slice(0, 320), retry_after_days: 0 };
      }
      return { action: 'request_human',
               reason: 'DeepSeek 官方额度 402 Insufficient Balance（当前默认 provider 仍为 deepseek-official）：需 K3 充值或更换有效 provider key；恢复前禁止自动重试内容任务',
               evidence: (notes.join(' ; ') || `lane=${lane} day=${day}`).slice(0, 360), retry_after_days: null };
    }
    if (/credential|DEEPSEEK_API_KEY|provider|model|dsh CLI/i.test(n)) return { action: 'request_human', reason: 'dsh 凭据/模型/运行时失败; 需管理员修复后做一次受控 smoke test', evidence: 'powershell -NoProfile -ExecutionPolicy Bypass -File scripts\\repair-dsh-scheduler-credential.ps1', retry_after_days: null };
    if (exitCode === 5) return { action: 'retry', reason: 'push 失败 (网络/远端)', evidence: `.hermes/logs/cron-${lane}.log`, retry_after_days: 0 };
    if (exitCode === 3) return { action: 'modify_payload', reason: 'encoding guard 拒绝 (需先修文件编码)', evidence: 'node scripts/check-encoding.js', retry_after_days: null };
    if (exitCode === 2) return { action: 'modify_payload', reason: 'git 操作失败 (冲突/状态异常)', evidence: 'git status --porcelain', retry_after_days: null };
    return { action: 'retry', reason: `dsh/wrapper 退出码 ${exitCode}`, evidence: `.hermes/logs/cron-${lane}.log`, retry_after_days: 0 };
  }
  if (status === 'STALE') {
    if (/guard/i.test(n)) return { action: 'modify_payload', reason: 'pre-commit guard 拦下 src commit -> 必须先让改动过对应断言', evidence: `node scripts/guards/sop10-guard.js`, retry_after_days: null };
    return { action: 'retry', reason: '跑过但无当日报告 (空转/零产出)', evidence: `.hermes/logs/cron-${lane}.log`, retry_after_days: 0 };
  }
  if (status === 'RUNNING') {
    return { action: 'none', reason: '车道正在运行中 (in-flight: wrapper 已启动, 尚无 run end), 不是空转; 等本轮收尾', evidence: `.hermes/logs/cron-${lane}.log`, retry_after_days: null };
  }
  if (status === 'PARTIAL') {
    return { action: 'modify_payload', reason: 'PARTIAL 已有真实交付, 不是空转; 下轮只处理报告 NEXT 与缺失外部输入, 禁止重做 DELIVERED',
             evidence: `.hermes/logs/run-context-${lane}.json`, retry_after_days: null };
  }
  if (status === 'CONTENT_DELIVERED_BUT_BUS_PARTIAL') {
    return {
      action: 'modify_payload',
      reason: 'DSH 已交付 (或当日报告存在) 但缺 run-context/锁/lane-runs 行; 下一轮先接回 dsh-lane-bus.py start/finish, 再谈内容扩产',
      evidence: `python scripts/dsh-lane-bus.py status --lane=${lane}`,
      retry_after_days: null,
    };
  }
  if (status === 'OK' || status === 'NO_OP') {
    return { action: 'none', reason: status === 'NO_OP' ? '有完整证据的合法 NO_OP, 无需重试' : '无异常',
             evidence: null, retry_after_days: null };
  }
  return { action: 'none', reason: '触发点未到或宽限期内', evidence: null, retry_after_days: null };
}



// 2026-12-23: DSH session logs are multi-frame zstd (one frame per append flush).
// Node's zlib.zstdDecompressSync(buf) only decodes the first frame -> returned 2 lines instead of 326.
// Parse standard zstd frame headers + blocks to slice exact frames, then decompress each frame.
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
    if (magic !== 0xfd2fb528) throw new Error(`bad zstd magic at ${p}: ${magic.toString(16)}`);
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
      if (p + 3 > buf.length) throw new Error('truncated zstd block header');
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
    if (p > buf.length) throw new Error('truncated zstd frame');
    frames.push(buf.subarray(start, p));
  }
  return frames;
}

const sessionDirsCache = { list: null };
const sessionFileCache = new Map();
const sessionEventsCache = new Map();

function findSessionLogFile(sessionId) {
  if (!sessionId || typeof sessionId !== 'string' || !/^[A-Za-z0-9-]+$/.test(sessionId)) return null;
  if (sessionFileCache.has(sessionId)) return sessionFileCache.get(sessionId);
  const root = process.env.DSH_SESSIONS_DIR || path.join(os.homedir(), '.dsh', 'sessions');
  if (!sessionDirsCache.list) {
    try {
      sessionDirsCache.list = fs.readdirSync(root, { withFileTypes: true }).filter((e) => e.isDirectory()).map((e) => path.join(root, e.name));
    } catch { sessionDirsCache.list = []; }
  }
  let found = null;
  for (const dir of sessionDirsCache.list) {
    const cand = path.join(dir, sessionId, 'session.v4.jsonl.zstd');
    try {
      const st = fs.statSync(cand);
      if (st.isFile() && st.size > 0 && st.size <= 25 * 1024 * 1024) { found = cand; break; }
    } catch { /* try next */ }
  }
  sessionFileCache.set(sessionId, found);
  return found;
}

function sessionEvents(sessionId) {
  if (sessionEventsCache.has(sessionId)) return sessionEventsCache.get(sessionId);
  const file = findSessionLogFile(sessionId);
  if (!file) { sessionEventsCache.set(sessionId, null); return null; }
  let events = [];
  try {
    const buf = fs.readFileSync(file);
    const text = Buffer.concat(splitZstdFrames(buf).map((f) => zlib.zstdDecompressSync(f))).toString('utf8');
    for (const line of text.split('\n')) {
      if (line.includes('"type":"turn/end"')) {
        try {
          const j = JSON.parse(line);
          const t = Number(j.time);
          const r = j.data?.reason || {};
          const err = r.error || r.failure || {};
          if (Number.isFinite(t)) events.push({ t, kind: 'turn_end', endKind: r.kind || null, message: err.message || '', code: err.code || '', status: err.status || null });
        } catch { /* ignore malformed line */ }
      } else if (line.includes('"assistant/attempt"') && (line.includes('Insufficient Balance') || line.includes('"QUOTA"'))) {
        const tm = line.match(/"time":(\d+)/);
        const mm = line.match(/"message":"((?:[^"\\]|\\.)*)"/);
        if (tm) events.push({ t: Number(tm[1]), kind: 'attempt_error', message: mm ? mm[1] : 'Insufficient Balance', code: 'QUOTA', status: 402 });
      } else if (line.includes('"type":"tool/call"')) {
        const tm = line.match(/"time":(\d+)/);
        if (tm) events.push({ t: Number(tm[1]), kind: 'tool_call' });
      }
    }
  } catch { events = null; }
  sessionEventsCache.set(sessionId, events);
  return events;
}

function inspectDshSessionOutcome(sessionIds, day) {
  const ids = [...new Set((sessionIds || []).filter(Boolean))].slice(-3);
  const [y, m, d] = day.split('-').map(Number);
  const startMs = new Date(y, m - 1, d, 0, 0, 0, 0).getTime();
  const endMs = startMs + 24 * 3600 * 1000;
  let logsFound = 0; let quota = false; let toolCalls = 0;
  const messages = new Set(); const requestIds = new Set(); const endKinds = new Set(); const quotaRequestIds = new Set();
  for (const id of ids) {
    const ev = sessionEvents(id);
    if (!ev) continue;
    logsFound++;
    for (const e of ev) {
      if (e.t < startMs || e.t >= endMs) continue;
      if (e.kind === 'tool_call') toolCalls++;
      if (e.kind === 'turn_end' && e.endKind) endKinds.add(e.endKind);
      const msg = e.message || '';
      const isQuota = e.status === 402 || /Insufficient Balance/i.test(msg) || String(e.code || '').toUpperCase() === 'QUOTA';
      if (isQuota) {
        quota = true;
        if (msg) messages.add(msg.slice(0, 180));
        const rm = msg.match(/request_id:\s*([0-9a-f-]+)/i);
        if (rm) quotaRequestIds.add(rm[1]);
      }
      const rmAny = msg.match(/request_id:\s*([0-9a-f-]+)/i);
      if (rmAny) requestIds.add(rmAny[1]);
    }
  }
  return {
    logs_found: logsFound,
    sessions_checked: ids,
    quota,
    tool_calls_in_day: toolCalls,
    turn_end_kinds: [...endKinds],
    quota_messages: [...messages].slice(0, 3),
    request_ids: [...quotaRequestIds].slice(0, 5),
  };
}

function readJson(p, fallback = null) {
  try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch { return fallback; }
}

function walk(dir, base = dir, acc = []) {
  let ents = [];
  try { ents = fs.readdirSync(dir, { withFileTypes: true }); } catch { return acc; }
  for (const e of ents) {
    const full = path.join(dir, e.name);
    if (e.isDirectory()) walk(full, base, acc);
    else acc.push({ full, rel: path.relative(base, full).replace(/\\/g, '/'), name: e.name, mtime: fs.statSync(full).mtimeMs });
  }
  return acc;
}

/** 该 lane 在 day 当天是否应触发; 返回 'HH:MM' 或 null */
function expectedStart(lane, d) {
  const s = lane.schedule || {};
  if (s.kind === 'DAILY') return lane.start;
  if (s.kind === 'WEEKLY') {
    const wd = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT'][d.getDay()];
    return wd === s.day ? lane.start : null;
  }
  if (s.kind === 'MONTHLY') return d.getDate() === s.day ? lane.start : null;
  return null;
}

/** Parse every wrapper run by day. A newer preflight block must never erase an older
 *  day's dsh exit evidence. Guard text remains suspected because human output can share a log. */
function logRunsByDay(lane) {
  const p = path.join(LOGS, `cron-${lane.task}.log`);
  let txt;
  try { txt = fs.readFileSync(p, 'utf8'); } catch { return {}; }
  const byDay = {};
  let current = null;
  let runsTotal = 0;
  for (const l of txt.split(/\r?\n/)) {
    let m = l.match(/^===== run start (\d{4})\/(\d{2})\/(\d{2})\s+\S*\s+(\d{1,2}):(\d{2}):(\d{2})/);
    if (m) {
      runsTotal++;
      const day = `${m[1]}-${m[2]}-${m[3]}`;
      current = { start: `${day} ${pad(m[4])}:${m[5]}:${m[6]}`, end: null, dshExit: null,
                  guardBlocked: false, commitOnly: false, runsTotal: 0,
                  logFile: path.relative(REPO, p).replace(/\\/g, '/') };
      byDay[day] = current;
      continue;
    }
    if (!current) continue;
    m = l.match(/^===== dsh exit=(\d+)/);
    if (m) { current.dshExit = Number(m[1]); continue; }
    m = l.match(/^===== run end\s+.*exit=(\d+)/);
    if (m) { current.end = m[1]; current.wrapperExit = Number(m[1]); continue; }
    if (/src commit 被拦|生产文件未过 guard|check-encoding FAILED/.test(l)) current.guardBlocked = true;
    if (/只 commit 不 push|push 失败/.test(l)) current.commitOnly = true;
  }
  for (const row of Object.values(byDay)) {
    row.runsTotal = runsTotal;
    if (row.wrapperExit === undefined) row.wrapperExit = null;
  }
  return byDay;
}

function lastLogRun(lane) {
  const rows = Object.values(logRunsByDay(lane));
  return rows.length ? rows[rows.length - 1] : null;
}

/** 近似「该 lane 在该日是否跑过」: 解析全日志, 列出所有 run start 的日期集合 */
function logRunDays(lane) {
  const p = path.join(LOGS, `cron-${lane.task}.log`);
  const days = new Set();
  let txt;
  try { txt = fs.readFileSync(p, 'utf8'); } catch { return days; }
  for (const l of txt.split(/\r?\n/)) {
    const m = l.match(/^===== run start (\d{4})\/(\d{2})\/(\d{2})/);
    if (m) days.add(`${m[1]}-${m[2]}-${m[3]}`);
  }
  return days;
}

/** Get-ScheduledTask 快照 (不依赖控制台语言, 不走 schtasks 本地化标签) */
function schtasksSnapshot(tasks) {
  if (NO_SCHED || !tasks.length) return {};
  const script = `Get-ScheduledTask -TaskName ${tasks.map((t) => `'${t}'`).join(',')} -ErrorAction SilentlyContinue | ` +
    `ForEach-Object { $i = $_ | Get-ScheduledTaskInfo; ` +
    `[pscustomobject]@{ Name=$_.TaskName; State=[string]$_.State; Last=$i.LastRunTime.ToString('yyyy-MM-dd HH:mm:ss'); Result=$i.LastTaskResult; Next=$i.NextRunTime.ToString('yyyy-MM-dd HH:mm:ss') } } | ConvertTo-Json -Compress`;
  const tmp = path.join(process.env.TEMP || '/tmp', `lane-status-sched-${process.pid}.ps1`);
  try {
    fs.writeFileSync(tmp, script, 'utf8');
    const out = execFileSync('powershell.exe', ['-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', tmp], { encoding: 'utf8', windowsHide: true });
    const arr = JSON.parse(out.trim() || '[]');
    const snap = {};
    for (const row of Array.isArray(arr) ? arr : [arr]) snap[row.Name] = row;
    return snap;
  } catch {
    return {};
  } finally {
    try { fs.unlinkSync(tmp); } catch { /* ignore */ }
  }
}

function main() {
  const cfg = readJson(CFG);
  if (!cfg) { console.error(`lane-status: cannot read ${CFG}`); process.exit(2); }

  const allFiles = [...walk(LOGS), ...walk(REPORTS)];
  const runs = fs.existsSync(RUNS)
    ? fs.readFileSync(RUNS, 'utf8').split(/\r?\n/).filter(Boolean)
      .map((l) => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean)
    : [];
  const runsReal = runs.filter((r) => !r.test_record);
  const runsTest = runs.length - runsReal.length;

  const sched = schtasksSnapshot([...cfg.lanes.map((l) => l.task), cfg.watchdog?.task].filter(Boolean));

  // 2026-12-13 P0-001: the real trigger layer since 2026-12-09 is DSH, not Windows.
  // Read it as a first-class leg; a missing store degrades to NO_DSH_STORE, never to "zero runs".
  const dshIndex = dshLaneIndex();
  const dshByLane = new Map((dshIndex.lanes || []).map((l) => [l.lane, l]));

  // 以下三个容器必须在任何使用之前初始化 (2026-09-19 两次实测踩到 TDZ:
  // "Cannot access 'seenIdem'/'warnings' before initialization" -- 循环写在声明之前)
  const seenIdem = new Map();   // idempotency_key -> run_id
  const lanesOut = [];
  const problems = [];
  const warnings = [];

  // OK, PARTIAL and evidence-backed NO_OP all consume delivered work; PARTIAL still
  // enters attention for its NEXT items. BLOCKED never called dsh and is not consumption.
  for (const r of runsReal) {
    const k = r.idempotency_key;
    if (!k || r.key_consumed === false || !SUCCESS_VERDICTS.has(r.verdict) || (r.state && r.state !== 'completed')) continue;
    if (seenIdem.has(k)) warnings.push(`DUPLICATE_IDEMPOTENCY_KEY ${k}: ${seenIdem.get(k)} 与 ${r.run_id} 同日同目标重复处理`);
    else seenIdem.set(k, r.run_id);
  }

  const today = new Date();
  const window = [];
  for (let i = DAYS - 1; i >= 0; i--) window.push(new Date(today.getFullYear(), today.getMonth(), today.getDate() - i));


  for (const lane of cfg.lanes) {
    const logRuns = logRunsByDay(lane);
    const logRunValues = Object.values(logRuns);
    const logRun = logRunValues.length ? logRunValues[logRunValues.length - 1] : null;
    const ranOn = logRunDays(lane);
    const laneRuns = runsReal.filter((r) => r.lane === lane.task);
    const dshLane = dshByLane.get(lane.task) || null;
    const dshDeliveries = (Array.isArray(dshLane?.delivery_history) ? dshLane.delivery_history : [])
      .concat(dshLane?.last_delivered_at_utc ? [{ delivered_at_utc: dshLane.last_delivered_at_utc, target_session: dshLane.last_target_session || null }] : [])
      .filter((x) => x && x.delivered_at_utc && !Number.isNaN(Date.parse(x.delivered_at_utc)))
      .map((x) => ({ delivered_at_utc: x.delivered_at_utc, target_session: x.target_session || null, day: dayKey(new Date(x.delivered_at_utc)) }))
      .sort((a, b) => a.delivered_at_utc.localeCompare(b.delivered_at_utc));
    const dshDeliveredDays = new Set(dshDeliveries.map((x) => x.day));

    // 本车道当日报告判定 (K3 口径, 见 cron-lanes.json._report_naming_rule):
    //   strict = 文件名以「目标日 YYYY-MM-DD」开头 且 以车道后缀结尾 (e.g. 2026-09-19-blog-deepfix.md)
    //   loose  = 文件名含目标日 且 以车道后缀结尾 (e.g. 2026-09-18-daily-content.md)
    //   其余 (日期不在文件名 / 无车道后缀) 一律不认 —— 防 step5-merge-batch-report-<date>.md
    //   或 .hermes/logs/2026-09-19-cron-source-of-truth-findings.md 这类第三方文件冒充
    const suffix = lane.reportGlob ? lane.reportGlob.slice(lane.reportGlob.indexOf('*') + 1) : '';
    const laneToken = lane.task.replace('ZP-', '');
    const mdFiles = allFiles
      .filter((f) => f.name.endsWith('.md'))
      .map((f) => {
        const strict = f.name.match(/^(\d{4}-\d{2}-\d{2})-/);
        const anyDate = f.name.match(DATE_RE);
        const laneOwned = f.name.includes(laneToken) || f.name.includes(lane.task);
        const endsOk = Boolean(suffix) && f.name.endsWith(suffix);
        const dateToken = (strict || anyDate) ? (strict ? strict[1] : anyDate[0]) : null;
        let text = '';
        try { text = fs.readFileSync(f.full, 'utf8'); } catch { /* unreadable = invalid */ }
        const verdictLine = text.match(/^[-*\s]*\*?\*?VERDICT\*?\*?:.*$/m)?.[0] || '';
        const autoFilled = /VERDICT\*?\*?:\s*\*?\*?(?:STALE|FAILED|BLOCKED|MISSING)\*?\*?\s*[（(]?AUTO-FILL(?:ED)?/.test(verdictLine);
        // Only the machine VERDICT line declares a placeholder. Prose may document
        // an earlier AUTO-FILL incident. Accepted verdicts keep their distinct meaning.
        const fieldRe = (field) => new RegExp(`^[-*\\s]*\\*?\\*?${field}\\*?\\*?:\\s*\\S.*$`, 'm');
        const verdictMatch = text.match(/^[-*\s]*\*?\*?VERDICT\*?\*?:\s*\*?\*?(OK|PARTIAL|NO_OP)\*?\*?(?=\s*$|\s*[—–\-:：()（）])/m);
        const reportVerdict = verdictMatch ? verdictMatch[1] : null;
        const contractOk = ['VERDICT', 'CONSUMED', 'DELIVERED', 'NEXT'].every((field) => fieldRe(field).test(text))
          && Boolean(reportVerdict);
        return { ...f, dateToken, laneOwned, owned: laneOwned && Boolean(dateToken), strict: Boolean(strict) && laneOwned, loose: Boolean(anyDate) && laneOwned && endsOk, autoFilled, contractOk, reportVerdict };
      })
      .filter((f) => f.owned && !f.name.endsWith('.failure.md'))
      .sort((a, b) => Number(b.contractOk && !b.autoFilled) - Number(a.contractOk && !a.autoFilled)
        || Number(b.strict) - Number(a.strict) || b.dateToken.localeCompare(a.dateToken) || b.mtime - a.mtime);

    const days = [];
    for (const d of window) {
      const day = dayKey(d);
      const start = expectedStart(lane, d);
      if (!start) continue;
      const [hh, mm] = start.split(':').map(Number);
      const fireAt = new Date(d.getFullYear(), d.getMonth(), d.getDate(), hh, mm, 0);
      const graceOver = today.getTime() > fireAt.getTime() + GRACE_MIN * 60000;

      // Latest record wins: an earlier OK must never mask a later FAILED/BLOCKED/STALE.
      const rec = [...laneRuns].reverse().find((r) => (r.fired_at || r.ended_at || '').startsWith(day)) || null;
      const rep = mdFiles.find((f) => f.dateToken === day && (f.strict || f.loose)) || null;
      const hasRun = Boolean(rec) || ranOn.has(day);
      const dayDshDeliveries = dshDeliveries.filter((x) => x.day === day);
      let dshOutcome = null;

      let status; const notes = [];
      const dayLog = logRuns[day] || null;
      // 2026-12-09 (第 5 次复发修复): wrapper 已写 run start 但未写 run end = 正在运行, 不是空转。
      // 旧逻辑只看 hasRun + !rep, 把 in-flight 轮误判 STALE/quarantined 并计入 problems。
      const inFlight = Boolean(dayLog && dayLog.start && dayLog.end === null &&
        (today.getTime() - new Date(dayLog.start.replace(' ', 'T')).getTime()) < 60 * 60 * 1000);
      // 2026-12-13: a preflight row written BEFORE today's scheduled window (manual/validation
      // invocation) is not the lane's scheduled outcome. Condemning the day at 08:xx for a
      // 18:17 lane would be a measurement artifact — keep it PENDING, do not hide the row.
      const preWindowPreflight = Boolean(rec && rec.phase === 'preflight' && fireAt.getTime() > today.getTime());
      if (preWindowPreflight) {
        const note = `preflight record ${rec.fired_at} precedes today's ${start} window; scheduled run still ahead`;
        days.push({
          day, expected: start, status: 'PENDING', state: 'pending',
          recovery_plan: { action: 'none', reason: note, evidence: rec.report || null, retry_after_days: null },
          notes: [note], exit: rec.wrapper_exit ?? null, report: rep ? rep.rel : null,
          reportStrict: rep ? rep.strict : null, idempotency_keys: [rec.idempotency_key].filter(Boolean),
        });
        continue;
      }
      if (inFlight) {
        status = 'RUNNING';
        notes.push(`in-flight: wrapper run started ${dayLog.start}, no run end yet`);
      } else if (!hasRun) {
        // 2026-12-23: DSH delivery != lane execution success. Only a same-day real report with
        // no bus row is CONTENT_DELIVERED_BUT_BUS_PARTIAL. A DSH delivery without report/bus
        // is checked against the target session's actual turn/end (402 QUOTA vs zero execution).
        if (rep) {
          status = 'CONTENT_DELIVERED_BUT_BUS_PARTIAL';
          notes.push(`report ${rep.name} exists but no run-context/lock/lane-runs row for this trigger (DSH leg unbounded)`);
        } else if (dayDshDeliveries.length) {
          const lastDel = dayDshDeliveries[dayDshDeliveries.length - 1];
          if (!graceOver) {
            status = 'PENDING';
            notes.push(`DSH delivered ${lastDel.delivered_at_utc} within ${GRACE_MIN}min grace period; awaiting report/bus`);
          } else {
            dshOutcome = inspectDshSessionOutcome(dayDshDeliveries.map((x) => x.target_session), day);
            if (dshOutcome.quota) {
              status = 'FAILED';
              notes.push(`QUOTA 402 Insufficient Balance: DSH delivered ${lastDel.delivered_at_utc} but session turn ended with 402 (${dshOutcome.quota_messages.join(' | ') || 'Insufficient Balance'}; sessions=${dshOutcome.sessions_checked.join(',')})`);
              if (dshOutcome.tool_calls_in_day > 0) notes.push(`interrupted mid-run after ${dshOutcome.tool_calls_in_day} tool calls that local day; check checkpoint before redoing work`);
            } else {
              status = 'MISSING';
              notes.push(`DSH_DELIVERED_ZERO_EXECUTION: delivered ${dayDshDeliveries.map((x) => x.delivered_at_utc).join(', ')} but no report/run-context/bus (logs_found=${dshOutcome.logs_found}, tool_calls=${dshOutcome.tool_calls_in_day}, turn_end_kinds=${dshOutcome.turn_end_kinds.join('/') || 'none'})`);
            }
          }
        } else {
          status = graceOver ? 'MISSING' : 'PENDING';
          if (graceOver) {
            const otherDays = [...dshDeliveredDays].sort();
            notes.push(`no DSH delivery on this local day, no wrapper log run-start and no bus record for this trigger (known DSH delivery days: ${otherDays.slice(-5).join(', ') || 'none'})`);
          }
        }
      } else {
        const logExit = dayLog ? dayLog.dshExit : null;
        const exitCode = rec && typeof rec.dsh_exit === 'number' ? rec.dsh_exit : logExit;
        status = rec && SUCCESS_VERDICTS.has(rec.verdict) ? rec.verdict : 'OK';
        if (rec && rec.blocked_reason) notes.push(rec.blocked_reason);
        if (rec && ['FAILED', 'BLOCKED', 'STALE'].includes(rec.verdict)) status = rec.verdict;
        else if (typeof exitCode === 'number' && exitCode !== 0) status = 'FAILED';
        else if (rec && rec.report_auto_generated) status = 'STALE';
        if (rec && rec.guard && rec.guard.ok === false) { notes.push('guard blocked src commit'); if (SUCCESS_VERDICTS.has(status)) status = 'STALE'; }
        if (dayLog && dayLog.guardBlocked) { notes.push('guard-blocked message seen in console log (suspected: log may also carry human-session output)'); if (SUCCESS_VERDICTS.has(status)) status = 'STALE'; }
        if (!rep) {
          if (SUCCESS_VERDICTS.has(status)) status = 'STALE';
          notes.push(`ran but no report file dated ${day}`);
        } else {
          if (!rep.strict) {
            if (SUCCESS_VERDICTS.has(status)) status = 'STALE';
            notes.push(`report naming not date-first (${rep.name}) -> not authoritative`);
          }
          if (rep.autoFilled || !rep.contractOk) {
            if (SUCCESS_VERDICTS.has(status)) status = 'STALE';
            notes.push(`report is AUTO-FILLED or lacks a complete OK/PARTIAL/NO_OP contract (${rep.name})`);
          } else if (SUCCESS_VERDICTS.has(status)) {
            status = rep.reportVerdict;
          }
          // Narrow compatibility repair for the proven legacy OK-only host bug.
          // Never rewrite the historical bus row, and never mask any other STALE cause.
          if (status === 'STALE' && rep.contractOk && !rep.autoFilled
              && /VERDICT is not exactly OK/.test(notes.join(' '))) {
            status = rep.reportVerdict;
            notes.push('legacy OK-only host misclassification corrected from the complete real report; historical bus row preserved');
          }
        }
        days.push({
          day,
          expected: start,
          status,
          state: VERDICT_TO_STATE[status] || 'pending',
          recovery_plan: recoveryPlan(status, lane.task, day, notes, exitCode),
          notes,
          exit: exitCode,
          report: rep ? rep.rel : null,
          reportStrict: rep ? rep.strict : null,
          idempotency_keys: laneRuns.filter((r) => (r.fired_at || r.ended_at || '').startsWith(day)).map((r) => r.idempotency_key).filter(Boolean),
          dsh_delivered_at: dayDshDeliveries.length ? dayDshDeliveries[dayDshDeliveries.length - 1].delivered_at_utc : null,
          dsh_session_outcome: dshOutcome,
        });
      }
      if (!hasRun) days.push({
        day, expected: start, status, state: VERDICT_TO_STATE[status] || 'pending',
        recovery_plan: recoveryPlan(status, lane.task, day, notes, null), notes,
        // Carry the report evidence: dropping it here made a real same-day report invisible
        // and turned every no-bus day into "report=no" (fixed 2026-12-13, P0-001).
        exit: null, report: rep ? rep.rel : null, reportStrict: rep ? rep.strict : null,
        idempotency_keys: [],
        dsh_delivered_at: dayDshDeliveries.length ? dayDshDeliveries[dayDshDeliveries.length - 1].delivered_at_utc : null,
        dsh_session_outcome: dshOutcome,
      });
    }

    const last = days[days.length - 1] || null;
    if (last && !['OK', 'NO_OP', 'PENDING', 'RUNNING', 'CONTENT_DELIVERED_BUT_BUS_PARTIAL'].includes(last.status)) problems.push(`${lane.task} ${last.day} -> ${last.status}`);

    const s = sched[lane.task] || null;
    const dshActive = Boolean(dshLane && dshLane.status === 'active');
    // Windows is DISABLED_BY_DESIGN since 2026-12-09. While an active DSH schedule owns the
    // lane, a Disabled/never-successful Windows task is expected state, not an outage.
    if (!dshActive && s && Number(s.Result) !== 0 && Number(s.Result) !== 267009) problems.push(`${lane.task} scheduler LastTaskResult=${s.Result}`);
    if (!dshActive && s && s.State === 'Disabled') problems.push(`${lane.task} scheduler State=Disabled (不会自然触发; 需管理员 Enable-ScheduledTask)`);

    // Evidence-chain gaps: content delivered (report or DSH delivery) with no bus row.
    const busGaps = days.filter((d) => d.status === 'CONTENT_DELIVERED_BUT_BUS_PARTIAL').map((d) => d.day);
    if (busGaps.length) {
      problems.push(`${lane.task} ${busGaps[busGaps.length - 1]} -> CONTENT_DELIVERED_BUT_BUS_PARTIAL (交付真实但缺 run-context/锁/lane-runs; ${busGaps.length} 天窗口内缺口)`);
    }
    if (dshLane && typeof dshLane.last_delay_minutes === 'number' && dshLane.last_delay_minutes >= 30) {
      warnings.push(`${lane.task} DSH delivery delayed ${dshLane.last_delay_minutes} min (scheduled ${dshLane.last_scheduled_at_utc}, delivered ${dshLane.last_delivered_at_utc})`);
    }

    lanesOut.push({
      task: lane.task,
      schedule: lane.schedule,
      start: lane.start,
      scheduler: s,
      dsh: dshLane,
      trigger_owner: dshActive ? 'DSH' : 'WINDOWS_OR_NONE',
      bus_gaps: busGaps,
      lastReportFile: mdFiles[0] ? { file: mdFiles[0].rel, dateToken: mdFiles[0].dateToken, mtime: new Date(mdFiles[0].mtime).toISOString() } : null,
      lastWrapperRun: logRun,
      lastRunRecord: laneRuns.length ? laneRuns[laneRuns.length - 1] : null,
      days,
      verdict: last ? last.status : 'UNKNOWN',
      state: last ? (VERDICT_TO_STATE[last.status] || 'pending') : 'pending',
      recovery_plan: last
        ? last.recovery_plan
        : (s && Number(s.Result) !== 0
          ? { action: 'request_human', reason: `窗口内无应触发日, 但调度器 LastTaskResult=${s.Result} (从未成功跑过)`, evidence: `Get-ScheduledTaskInfo -TaskName ${lane.task}`, retry_after_days: null }
          : { action: 'none', reason: '窗口内无应触发日', evidence: null, retry_after_days: null }),
    });
  }

  const out = {
    generated_at: new Date().toISOString(),
    generated_local: fmt(today),
    repo: REPO,
    source_of_truth: 'docs/2026-09-19-scheduler-source-of-truth-and-results-bus.md',
    trigger_layer: dshIndex.status === 'OK'
      ? 'DSH schedule store (active) + Windows Task Scheduler (\\ZP-*, DISABLED_BY_DESIGN since 2026-12-09)'
      : 'Windows Task Scheduler (\\ZP-*) -> .hermes/cron-run/*.cmd -> dsh --profile headless (DSH store unavailable)',
    trigger_layers: {
      dsh: {
        status: dshIndex.status,
        file: dshIndex.file,
        note: dshIndex.note,
        active_lanes: dshIndex.active_lanes,
      },
      windows: {
        status: 'DISABLED_BY_DESIGN',
        since: '2026-12-09T20:20:47+08:00',
        note: 'ZP-* Windows tasks are intentionally disabled while DSH entities are active; do NOT re-enable them in parallel (would double-run).',
      },
    },
    bus_file: '.hermes/logs/lane-runs.jsonl',
    bus_records: runsReal.length,
    bus_records_test_excluded: runsTest,
    window_days: DAYS,
    state_machine: STATE_MACHINE,
    states_doc: 'pending -> running -> completed | failed -> {pending,dead_letter} | blocked -> {pending,dead_letter} | quarantined -> {pending,dead_letter} | skipped',
    recovery_actions_doc: 'retry (瞬时/外部原因, 下轮重跑) | modify_payload (输入/前置变了, 先改入参) | request_human (需 K3 动作, 附可粘贴命令) | abort (设计缺陷/红线, 停手撞墙)',
    consumers: {
      primary: `执行层 (DSH 五车道；当前默认模型 ${JSON.stringify(currentDshDefaultModel())}；最近一次切换状态见 .hermes/logs/dsh-provider-switch-state.json) — 见 .hermes/cron-prompts/lane-results-bus-contract.md; 每轮开工先读 run-context-<lane>.json + 本文件`,
      secondary: 'K3 复盘 (k3-ceo-daily-review.md v2) — 把结果翻成次日指令',
    },
    need_human: problems.map((p) => ({ problem: p, hint: '见对应 lane 的 recovery_plan; K3 动作类问题请一次性处理' })),
    lanes: lanesOut,
    watchdog: { task: cfg.watchdog?.task, scheduler: sched[cfg.watchdog?.task] || null },
    legacy_tasks_pending_removal: cfg.legacyTasksToRemove || [],
    problems,
    warnings,
    verdict: problems.length ? 'ATTENTION' : 'OK',
  };

  fs.mkdirSync(LOGS, { recursive: true });
  fs.writeFileSync(OUT_JSON, JSON.stringify(out, null, 2) + '\n', 'utf8');

  if (!JSON_ONLY) {
    const L = [];
    L.push('# 定时任务状态 (lane-status)');
    L.push('');
    // K3-20261225-01: md 头部触发层真值 — 与 JSON trigger_layers 同源, 不得再把 Windows 写成现行触发层
    L.push(`> 生成: ${out.generated_local} · 触发层: ${out.trigger_layers.dsh.status === 'OK'
      ? `DSH schedule（唯一真触发层, active_lanes=${out.trigger_layers.dsh.active_lanes}）`
      : out.trigger_layer}`);
    if (out.trigger_layers.dsh.status === 'OK') {
      L.push(`> Windows \`\\ZP-*\`: **DISABLED_BY_DESIGN**（${out.trigger_layers.windows.since} 起, 防双跑; 不得并行启用; 下表「Windows 快照」列仅为历史参考, 非现行触发）`);
    }
    L.push(`> 结构记录来源: \`${out.bus_file}\` (${out.bus_records} 条真实记录${out.bus_records_test_excluded ? `, 已排除 ${out.bus_records_test_excluded} 条自测记录` : ''}, 逐步接入中) · 兜底证据: wrapper 原始日志 \`.hermes/logs/cron-ZP-*.log\``);
    L.push(`> SSoT: \`${out.source_of_truth}\``);
    L.push(`> **verdict: ${out.verdict}**${problems.length ? ' — ' + problems.join(' ; ') : ''}`);
    L.push('');
    L.push(`| lane | 触发 | 近 ${DAYS} 天逐日 verdict | state | 最近报告 | Windows 快照 LastRun / Result / Next（已停用, 仅参考） | 证据日志 |`);
    L.push('|------|------|----------------------|-------|----------|-------------------------------|----------|');
    for (const l of lanesOut) {
      const flags = l.days.map((d) => `${d.day.slice(5)}:${d.status}`).join(' ') || '—';
      const rep = l.lastReportFile ? `\`${l.lastReportFile.file}\` (${l.lastReportFile.dateToken})` : '—';
      const s = l.scheduler;
      const sc = s ? `${s.Last} / ${s.Result} / ${s.Next}` : 'n/a';
      L.push(`| ${l.task} | ${l.schedule.kind}${l.schedule.day ? ' ' + l.schedule.day : ''} ${l.start} | ${flags} | ${l.state} | ${rep} | ${sc} | \`${l.lastWrapperRun?.logFile || '—'}\` |`);
    }
    L.push('');

    // 恢复分类 (P3-11): 让执行层/主程序知道下一步该干什么
    const actionable = lanesOut.filter((l) => l.recovery_plan && l.recovery_plan.action && l.recovery_plan.action !== 'none');
    L.push('## 恢复分类 (recovery_plan — 下一步该干什么)');
    L.push('');
    if (!actionable.length) {
      L.push('无 (所有 lane 无异常)。');
    } else {
      L.push('| lane | state | 动作 | 原因 | 证据/命令 | 建议重试 |');
      L.push('|------|-------|------|------|-----------|----------|');
      for (const l of actionable) {
        const r = l.recovery_plan;
        L.push(`| ${l.task} | ${l.state} | \`${r.action}\` | ${r.reason} | ${r.evidence ? '`' + r.evidence + '`' : '—'} | ${r.retry_after_days === 0 ? '下轮自然重跑' : (r.retry_after_days ? `+${r.retry_after_days} 天` : '需人处理')} |`);
      }
      L.push('');
      L.push('> 动作含义: `retry`=瞬时/外部原因下轮重跑 ; `modify_payload`=先改入参/prompt 再跑 ; `request_human`=需 K3 动作(附一条可粘贴命令) ; `abort`=设计缺陷/红线, 停手撞墙。');
    }
    L.push('');
    if (out.warnings.length) {
      L.push('## 警告 (warnings)');
      L.push('');
      for (const w of out.warnings) L.push(`- ${w}`);
      L.push('');
    }
    L.push('## 逐 lane 明细 (最近一次应触发日)');
    L.push('');
    for (const l of lanesOut) {
      const last = l.days[l.days.length - 1];
      if (!last) { L.push(`### ${l.task}`); L.push(''); L.push('近窗口内无应触发日。'); L.push(''); continue; }
      L.push(`### ${l.task} — ${last.day} \`${last.status}\``);
      L.push('');
      L.push(`- 期望触发: ${last.expected}`);
      L.push(`- run 记录: ${l.lastRunRecord ? JSON.stringify(l.lastRunRecord) : '（总线尚无记录，证据来自 wrapper 日志）'}`);
      L.push(`- wrapper 最近一次: ${l.lastWrapperRun ? `start=${l.lastWrapperRun.start} end=${l.lastWrapperRun.end ?? '-'} dsh_exit=${l.lastWrapperRun.dshExit} guardBlocked=${l.lastWrapperRun.guardBlocked} runsTotal=${l.lastWrapperRun.runsTotal}` : '无日志'}`);
      L.push(`- 当天报告: ${last.report ? '`' + last.report + '`' : '**缺失**（空转/零产出的判据）'}`);
      L.push(`- 调度器: LastRun=${l.scheduler?.Last ?? 'n/a'} Result=${l.scheduler?.Result ?? 'n/a'} State=${l.scheduler?.State ?? 'n/a'}`);
      if (last.notes.length) L.push(`- notes: ${last.notes.join(' ; ')}`);
      L.push('');
    }
    if (out.legacy_tasks_pending_removal.length) {
      L.push('## 待 K3 管理员清理的遗留任务');
      L.push('');
      for (const t of out.legacy_tasks_pending_removal) L.push(`- \`\\${t.task}\` (${t.start}) — ${t.reason}`);
      L.push('');
      L.push('执行: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\\remove-legacy-cron-tasks.ps1` (需管理员; 非提升会话实测无法 delete)');
      L.push('');
    }
    L.push('## verdict 定义');
    L.push('');
    L.push('| verdict | 含义 |');
    L.push('|---------|------|');
    L.push('| OK | 跑过且产出「文件名日期 == 目标日」的完整真实报告 |');
    L.push('| PARTIAL | 已完成且有真实交付, 但 NEXT/外部输入仍需跟进; completed + ATTENTION, 不重做 DELIVERED |');
    L.push('| NO_OP | 四字段证据完整的合法无变更退出; completed, 不重试、不算异常 |');
    L.push('| MISSING | 触发点已过 45min 仍无 wrapper 日志 / 无总线记录 |');
    L.push('| FAILED | dsh exit != 0 |');
    L.push('| BLOCKED | 前置检查拒绝执行 |');
    L.push('| STALE | 跑过但无当日报告 (空转零产出) 或 guard 拦下 src commit |');
    L.push('| PENDING | 触发点未到 / 宽限期内 |');
    fs.writeFileSync(OUT_MD, L.join('\n') + '\n', 'utf8');
  }

  if (!QUIET) {
    console.log(`lane-status: verdict=${out.verdict} problems=${problems.length} bus_records=${runsReal.length} days=${DAYS}`);
    for (const l of lanesOut) {
      const last = l.days[l.days.length - 1];
      console.log(`  ${(last ? last.status : 'UNKNOWN').padEnd(8)} ${l.task.padEnd(18)} last=${last ? last.day : '-'} report=${last && last.report ? 'yes' : 'no'}`);
    }
    console.log(`  json -> ${path.relative(REPO, OUT_JSON)}  md -> ${path.relative(REPO, OUT_MD)}`);
  }
  process.exit(problems.length ? 1 : 0);
}

main();
