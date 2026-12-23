#!/usr/bin/env node
/**
 * scripts/dsh-delivery-index.mjs — 2026-12-13 ZP-20261213-P0-001 / P1-008
 *
 * Purpose: expose the DSH scheduler (the real trigger layer since 2026-12-09) as a
 * machine-readable delivery index, so lane-status.mjs and cron-watchdog.py stop
 * pretending Windows Task Scheduler is the only trigger source.
 *
 * Why a separate module: the DSH store layout is owned by DSH and may move. One
 * reader isolates that coupling; consumers stay on a stable per-lane schema.
 *
 * Source of truth (read-only): $DSH_HOME/storages/schedule.json
 *   shape: { unit, global, tables: { tasks: { <id>: { record: {...} } } } }
 *   record: { id, kind, title, prompt, rrule, scheduledAt, scheduledAtLocal,
 *             target, status, updatedAt, lastDelivery:{scheduledAt,deliveredAt,targetSessionId} }
 *
 * Lane mapping: the schedule prompt names its lane verbatim ("對應車道：`ZP-daily-content`"),
 * so we map by the ZP-<lane> token inside the prompt, not by the human title.
 *
 * CLI:
 *   node scripts/dsh-delivery-index.mjs            # pretty JSON
 *   node scripts/dsh-delivery-index.mjs --json      # compact JSON
 *   node scripts/dsh-delivery-index.mjs --lane ZP-daily-content
 *
 * Exit codes: 0 = index produced (even when the store is missing -> status NO_DSH_STORE),
 *             1 = store exists but is unreadable/corrupt (INVALID_DSH_STORE, never "zero tasks").
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

export const DSH_SCHEDULE_PATH =
  process.env.DSH_SCHEDULE_JSON ||
  path.join(os.homedir(), '.dsh', 'storages', 'schedule.json');

const LANE_TOKENS = ['ZP-daily-content', 'ZP-weekly-meta', 'ZP-blog-deepfix', 'ZP-k3-review', 'ZP-cron-watchdog'];

export function readDshStore(file = DSH_SCHEDULE_PATH) {
  if (!fs.existsSync(file)) {
    return { status: 'NO_DSH_STORE', file, records: [], note: 'schedule.json absent; DSH is not the trigger layer on this host' };
  }
  let raw;
  try {
    raw = JSON.parse(fs.readFileSync(file, 'utf8'));
  } catch (e) {
    return { status: 'INVALID_DSH_STORE', file, records: [], note: `unparsable schedule store: ${e.message}` };
  }
  const tasks = raw?.tables?.tasks;
  if (!tasks || typeof tasks !== 'object') {
    return { status: 'INVALID_DSH_STORE', file, records: [], note: 'tables.tasks missing from schedule store' };
  }
  const records = Object.values(tasks)
    .map((entry) => {
      const record = entry?.record;
      if (!record || typeof record !== 'object' || !record.id) return null;
      // Store split (verified 2026-12-13): `record` holds the definition,
      // while status / target / lastDelivery live on the entry itself.
      return {
        ...record,
        status: entry.status ?? record.status ?? 'unknown',
        updatedAt: entry.updatedAt ?? record.updatedAt ?? null,
        target: entry.target ?? record.target ?? null,
        lastDelivery: entry.lastDelivery ?? record.lastDelivery ?? null,
        deliveryHistory: Array.isArray(entry.deliveryHistory)
          ? entry.deliveryHistory
          : (Array.isArray(entry?.deliveryHistory?.records)
            ? entry.deliveryHistory.records
            : (Array.isArray(record.deliveryHistory) ? record.deliveryHistory
              : (Array.isArray(record?.deliveryHistory?.records) ? record.deliveryHistory.records : []))),
      };
    })
    .filter(Boolean);
  return { status: 'OK', file, records, note: `${records.length} records` };
}

function laneFor(record) {
  const prompt = String(record.prompt || '');
  for (const token of LANE_TOKENS) if (prompt.includes(token)) return token;
  return null;
}

function minutesBetween(a, b) {
  if (!a || !b) return null;
  const t = (Date.parse(a) - Date.parse(b)) / 60000;
  return Number.isFinite(t) ? Math.round(t) : null;
}

/** One entry per ZP lane that has a DSH schedule: last delivery, next run, lateness. */
export function dshLaneIndex(file = DSH_SCHEDULE_PATH) {
  const store = readDshStore(file);
  const byLane = {};
  for (const record of store.records) {
    const lane = laneFor(record);
    if (!lane) continue;
    const last = record.lastDelivery || null;
    const late = last ? minutesBetween(last.deliveredAt, last.scheduledAt) : null;
    const entry = {
      lane,
      schedule_id: record.id,
      title: record.title,
      rrule: record.rrule || null,
      status: record.status || 'unknown',
      updated_at: record.updatedAt || null,
      next_scheduled_at_utc: record.scheduledAt || null,
      next_scheduled_at_local: record.scheduledAtLocal || null,
      last_scheduled_at_utc: last?.scheduledAt || null,
      last_delivered_at_utc: last?.deliveredAt || null,
      last_delay_minutes: late === null || late < 0 ? null : late,
      last_target_session: last?.targetSessionId || null,
      target_kind: record.target?.kind || null,
    };
    const hist = (Array.isArray(record.deliveryHistory) ? record.deliveryHistory : [])
      .filter((h) => h && h.deliveredAt)
      .sort((a, b) => String(a.deliveredAt).localeCompare(String(b.deliveredAt)))
      .slice(-25)
      .map((h) => ({ scheduled_at_utc: h.scheduledAt || null, delivered_at_utc: h.deliveredAt, target_session: h.targetSessionId || null }));
    if (!hist.length && last?.deliveredAt) {
      hist.push({ scheduled_at_utc: last.scheduledAt || null, delivered_at_utc: last.deliveredAt, target_session: last.targetSessionId || null });
    }
    const localDay = (iso) => {
      const d = new Date(iso);
      if (Number.isNaN(d.getTime())) return null;
      const p2 = (n) => String(n).padStart(2, '0');
      return `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())}`;
    };
    entry.delivery_history = hist;
    entry.delivery_dates_local = [...new Set(hist.map((h) => localDay(h.delivered_at_utc)).filter(Boolean))].sort();
    // A lane can hold many historical schedules (one-shot checks etc.); prefer an
    // active rrule schedule, then the most recently updated entry.
    const prev = byLane[lane];
    const score = (e) => (e.status === 'active' ? 2 : e.status === 'paused' ? 1 : 0);
    if (!prev || score(entry) > score(prev)
      || (score(entry) === score(prev) && String(entry.updated_at || '') > String(prev.updated_at || ''))) {
      byLane[lane] = entry;
    }
  }
  const lanes = LANE_TOKENS.map((lane) => byLane[lane] || {
    lane,
    schedule_id: null,
    status: 'NOT_SCHEDULED_IN_DSH',
    next_scheduled_at_utc: null,
    next_scheduled_at_local: null,
    last_delivered_at_utc: null,
    last_delay_minutes: null,
    delivery_history: [],
    delivery_dates_local: [],
  });
  return {
    status: store.status,
    file: store.file,
    note: store.note,
    generated_at: new Date().toISOString(),
    active_lanes: lanes.filter((l) => l.status === 'active').length,
    lanes,
  };
}

const isMain = Boolean(process.argv[1]) && process.argv[1].replace(/\\/g, '/').endsWith('scripts/dsh-delivery-index.mjs');
if (isMain) {
  const argv = process.argv.slice(2);
  const idx = dshLaneIndex();
  const laneArg = (argv.find((a) => a.startsWith('--lane=')) || '').split('=')[1];
  const payload = laneArg ? idx.lanes.find((l) => l.lane === laneArg) || null : idx;
  if (idx.status === 'INVALID_DSH_STORE') {
    console.error(JSON.stringify(payload, null, argv.includes('--json') ? 0 : 2));
    process.exit(1);
  }
  console.log(JSON.stringify(payload, null, argv.includes('--json') ? 0 : 2));
  process.exit(0);
}
