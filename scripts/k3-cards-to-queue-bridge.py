#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""k3-cards-to-queue-bridge.py — task-card JSON -> strategy-task-queue bridge.

Why this exists (2026-12-23 root cause):
  Lanes read `strategy-task-queue.json` (READY for daily-content). Review reports and
  next-stage-task-cards.json hold rich task cards that otherwise never reach the queue.

Safety contract (matches strategy-task-queue.json status_policy verbatim):
  "Only READY tasks with satisfied approval_gate may be consumed by daily-content.
   WAITING_K3/BLOCKED_INFRA/SCHEDULED must not be rewritten as READY by an executor."

Rules:
  1. Default mode is dry-run: prints plan, writes NOTHING.
  2. `--apply` NEVER modifies existing task_id entries. New lane cards are created ONLY
     as `SCHEDULED` with `next_check = not_before` (YYYY-MM-DD from TASK-YYYYMMDD- prefix).
  3. K3-only cards (id starts with K3- or owner not one of the 5 DSH lanes) are NOT
     injected into lane READY; reported under `k3_only_cards` (or written WAITING_K3
     only if `--include-k3-waiting` is passed).
  4. `--promote-due` ONLY promotes SCHEDULED items previously created by THIS bridge
     (score_model == BRIDGE_MODEL) whose `next_check <= today` and whose gate text does
     NOT contain K3 approval markers. Never promotes items belonging to anyone else.
  5. Atomic write via temp file + os.replace; backup written to .hermes/tmp before apply.

Usage:
  python scripts/k3-cards-to-queue-bridge.py                     # dry-run today
  python scripts/k3-cards-to-queue-bridge.py --selftest          # isolated unit tests
  python scripts/k3-cards-to-queue-bridge.py --apply             # create SCHEDULED entries
  python scripts/k3-cards-to-queue-bridge.py --apply --promote-due --today 2026-12-30
"""
import argparse
import json
import os
import shutil
import sys
import tempfile
import time

BRIDGE_MODEL = 'k3-cards-to-queue-bridge-v1'
STRATEGY_TAG = '2026-12-23-three-site-money-word-review-and-next-flywheel-strategy'
QUEUE_REL = '.hermes/logs/strategy-task-queue.json'
CARDS_REL = 'docs/assets/2026-12-23/next-stage-task-cards.json'
EVIDENCE_REL = [
    'docs/assets/2026-12-23/next-stage-task-cards.json',
    'docs/assets/2026-12-23/keyword-page-evidence-master.json',
]
LANE_NAMES = ('ZP-daily-content', 'ZP-blog-deepfix', 'ZP-weekly-meta', 'ZP-k3-review', 'ZP-cron-watchdog')
K3_GATE_MARKERS = ('K3', 'k3-review 评估签字', '拍板 →', '人工审批', '需管理员')


def load_json(path):
    with open(path, encoding='utf-8-sig') as f:
        return json.load(f)


def save_atomic(path, obj, indent=2):
    d = os.path.dirname(os.path.abspath(path))
    os.makedirs(d, exist_ok=True)
    tmp = path + f'.tmp-{os.getpid()}'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, ensure_ascii=False, indent=indent)
        f.write('\n')
    os.replace(tmp, path)


def norm_scope(v):
    if isinstance(v, list):
        return [str(x) for x in v if x]
    if isinstance(v, str) and v.strip():
        return [v.strip()]
    return ['src/']


def not_before_for(card):
    import re
    cid = str(card.get('id') or card.get('task_id') or '')
    m = re.search(r'(20\d{2})(\d{2})(\d{2})', cid)
    if m:
        return f'{m.group(1)}-{m.group(2)}-{m.group(3)}'
    nb = card.get('not_before') or card.get('start_date')
    if isinstance(nb, str) and len(nb) >= 10:
        return nb[:10]
    return None


def owner_lane_for(card):
    txt = str(card.get('owner') or card.get('owner_lane') or '')
    hits = [(txt.find(ln), ln) for ln in LANE_NAMES if txt.find(ln) >= 0]
    if not hits:
        return None
    # First mentioned lane is the accountable owner (e.g. "A 评估签字 → B 执行" -> A)
    return min(hits, key=lambda x: x[0])[1]


def is_k3_gated(card, lane):
    if str(card.get('id') or card.get('task_id') or '').startswith('K3-'):
        return True
    if lane is None:
        return True
    gate = str(card.get('approval_gate') or '')
    # "K3 另拍" style conditional notes are not K3 approval requirements when a baseline exists;
    # only treat explicit decision/approval gate markers as K3-blocked.
    for m in ('K3 明确选项', 'K3 本人执行', 'K3 在 GSC', 'K3 拍板 →', '评估签字'):
        if m in gate:
            return True
    return False


def build_queue_item(card, not_before):
    cid = card.get('id') or card.get('task_id')
    prio = str(card.get('priority') or 'P1').upper()
    score = 100 if prio == 'P0' else 80 if prio == 'P1' else 60
    title = str(card.get('title') or card.get('summary') or cid)
    gate = str(card.get('approval_gate') or '')
    gate_text = f'门控到期日 {not_before}（未到不得提前执行）; {gate}'
    return {
        'task_id': cid,
        'source_strategy': STRATEGY_TAG,
        'market': card.get('market') or 'seo_truth_and_flywheel',
        'target': title,
        'evidence': list(EVIDENCE_REL),
        'score': score,
        'score_model': BRIDGE_MODEL,
        'write_scope': norm_scope(card.get('write_scope')),
        'approval_gate': gate_text,
        'owner_lane': owner_lane_for(card),
        'status': 'SCHEDULED',
        'next_check': not_before,
        'result': '',
    }


def gate_blocks_ready(item):
    # Gate must not require external K3 sign-off, and must still be due.
    g = item.get('approval_gate') or ''
    if any(m in g for m in K3_GATE_MARKERS):
        return True
    return False


def plan_bridge(queue, cards_doc, today, include_k3_waiting=False):
    tasks = queue.setdefault('tasks', [])
    existing = {t.get('task_id'): t for t in tasks}
    cards = cards_doc.get('cards') if isinstance(cards_doc, dict) else cards_doc
    to_add = []
    skipped_existing = []
    k3_only = []
    invalid = []
    for c in cards:
        cid = c.get('id') or c.get('task_id')
        nb = not_before_for(c)
        lane = owner_lane_for(c)
        if not cid or not nb:
            invalid.append({'id': cid, 'reason': 'missing id or parseable YYYYMMDD / not_before'})
            continue
        if cid in existing:
            skipped_existing.append(cid)
            continue
        if lane is None or str(cid).startswith('K3-') or not str(c.get('status', 'PROPOSED_NOT_QUEUED')).startswith('PROPOSED'):
            k3_only.append({'id': cid, 'reason': 'K3-only or non-lane owner (not placed in lane READY)', 'not_before': nb})
            if include_k3_waiting:
                it = build_queue_item(c, nb)
                it['owner_lane'] = lane or 'K3'
                it['status'] = 'WAITING_K3'
                existing[cid] = it
                to_add.append(it)
                tasks.append(it)
            continue
        it = build_queue_item(c, nb)
        existing[cid] = it
        to_add.append(it)
        tasks.append(it)
    return {
        'to_add': to_add,
        'skipped_existing': skipped_existing,
        'k3_only_cards': k3_only,
        'invalid_cards': invalid,
    }


def promote_due(queue, today):
    promoted = []
    blocked = []
    for t in queue.get('tasks', []):
        if t.get('score_model') != BRIDGE_MODEL or t.get('status') != 'SCHEDULED':
            continue
        nc = str(t.get('next_check') or '')
        if not (len(nc) == 10 and nc <= today):
            continue
        if gate_blocks_ready(t) or (t.get('owner_lane') not in LANE_NAMES):
            blocked.append(t['task_id'])
            continue
        t['status'] = 'READY'
        promoted.append(t['task_id'])
    return promoted, blocked


def summarize(queue, plan, today, mode, promoted=None, blocked=None):
    tasks = queue.get('tasks', [])
    return {
        'mode': mode,
        'today': today,
        'plan_to_add_count': len(plan['to_add']),
        'to_add_ids_and_next_check': [(t['task_id'], t['status'], t['next_check']) for t in plan['to_add']],
        'skipped_existing_ids': plan['skipped_existing'],
        'k3_only_cards': plan['k3_only_cards'],
        'invalid_cards': plan['invalid_cards'],
        'promoted_ready_ids': promoted or [],
        'promote_blocked_by_gate_ids': blocked or [],
        'queue_total_tasks': len(tasks),
        'queue_ready_count': sum(1 for t in tasks if t.get('status') == 'READY'),
    }


def run_once(queue_path, cards_path, today, apply=False, promote=False, include_k3_waiting=False):
    queue = load_json(queue_path)
    cards_doc = load_json(cards_path)
    before_text = open(queue_path, encoding='utf-8-sig').read()
    plan = plan_bridge(queue, cards_doc, today, include_k3_waiting)
    promoted, blocked = ([], [])
    if promote:
        promoted, blocked = promote_due(queue, today)
    if apply and (plan['to_add'] or promoted):
        bdir = os.path.join(os.path.dirname(os.path.abspath(queue_path)), '..', 'tmp')
        os.makedirs(bdir, exist_ok=True)
        bpath = os.path.join(bdir, f'queue-backup-{time.strftime("%Y%m%d-%H%M%S")}.json')
        shutil.copyfile(queue_path, bpath)
        # Preserve original metadata (last_review is an object); queue file is indent=1 + trailing LF (byte-identical roundtrip).
        save_atomic(queue_path, queue, indent=1)
        mode = f'APPLIED (backup {bpath})'
    else:
        mode = 'APPLY_NO_CHANGES' if apply else 'DRY_RUN_NO_WRITE'
    summary = summarize(queue, plan, today, mode, promoted, blocked)
    return summary, queue, before_text


def selftest():
    import datetime
    checks = []

    def check(name, cond):
        checks.append((name, bool(cond)))
        print(f"[{'PASS' if cond else 'FAIL'}] {name}")

    with tempfile.TemporaryDirectory() as td:
        qp = os.path.join(td, 'queue.json')
        cp = os.path.join(td, 'cards.json')
        seed = {'schema_version': 1, 'tasks': [
            {'task_id': 'EXIST-1', 'status': 'SCHEDULED', 'next_check': '2026-01-01', 'approval_gate': 'someone else', 'score_model': 'human', 'owner_lane': 'ZP-daily-content'}
        ]}
        save_atomic(qp, seed)
        cards = {'cards': [
            {'id': 'TASK-20261229-FUTURE-LANE', 'owner': 'ZP-daily-content', 'priority': 'P1', 'title': 'future', 'approval_gate': 'D7 gate', 'write_scope': ['src/data/x.ts'], 'status': 'PROPOSED_NOT_QUEUED'},
            {'id': 'TASK-20261220-PAST-DUE', 'owner': 'ZP-blog-deepfix', 'priority': 'P1', 'title': 'past', 'approval_gate': 'D7 passed check only', 'write_scope': 'src/data/blog-data/', 'status': 'PROPOSED_NOT_QUEUED'},
            {'id': 'TASK-20261221-K3-GATED', 'owner': 'ZP-k3-review 评估签字 → ZP-daily-content', 'priority': 'P1', 'title': 'k3g', 'approval_gate': 'K3 评估签字后执行', 'status': 'PROPOSED_NOT_QUEUED'},
            {'id': 'K3-20261223-01-DEEPSEEK', 'owner': 'K3 / host', 'priority': 'P0', 'title': 'k3 only', 'approval_gate': 'K3 本人充值', 'status': 'PROPOSED_NOT_QUEUED'},
        ]}
        save_atomic(cp, cards)

        run_once(qp, cp, '2026-12-23', apply=False)
        raw_before = open(qp, encoding='utf-8').read()
        s2, _, _ = run_once(qp, cp, '2026-12-23', apply=False)
        check('dry-run leaves queue file byte-identical', open(qp, encoding='utf-8').read() == raw_before)
        check('dry-run plans 3 lane cards (excludes K3-only)', len(s2['to_add_ids_and_next_check']) == 3 and len(s2['k3_only_cards']) == 1)

        s3, _, _ = run_once(qp, cp, '2026-12-23', apply=True)
        q1 = load_json(qp)
        by_id = {t['task_id']: t for t in q1['tasks']}
        check('apply creates all lane cards as SCHEDULED (never READY on creation)', all(by_id[cid]['status'] == 'SCHEDULED' for cid in ('TASK-20261229-FUTURE-LANE', 'TASK-20261220-PAST-DUE', 'TASK-20261221-K3-GATED')))
        check('next_check date derived from YYYYMMDD id', by_id['TASK-20261229-FUTURE-LANE']['next_check'] == '2026-12-29')
        check('pre-existing non-bridge SCHEDULED item untouched', by_id['EXIST-1']['status'] == 'SCHEDULED' and by_id['EXIST-1']['score_model'] == 'human')
        check('K3-only card NOT injected into queue by default', 'K3-20261223-01-DEEPSEEK' not in by_id)

        s4, _, _ = run_once(qp, cp, '2026-12-23', apply=True)
        check('second apply is idempotent (0 new)', len(s4['to_add_ids_and_next_check']) == 0)

        sp, _, _ = run_once(qp, cp, '2026-12-23', apply=True, promote=True)
        q2 = load_json(qp)
        b2 = {t['task_id']: t for t in q2['tasks']}
        check('promote-due flips due non-K3 card to READY', b2['TASK-20261220-PAST-DUE']['status'] == 'READY')
        check('promote-due keeps future card SCHEDULED', b2['TASK-20261229-FUTURE-LANE']['status'] == 'SCHEDULED')
        check('promote-due never promotes K3-gated card to READY', b2['TASK-20261221-K3-GATED']['status'] == 'SCHEDULED')
        check('promote-due never touches human SCHEDULED item', b2['EXIST-1']['status'] == 'SCHEDULED')

    ok = sum(1 for _, c in checks if c)
    print(f'SELFTEST {ok}/{len(checks)} PASS')
    return 0 if ok == len(checks) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cards', default=CARDS_REL)
    ap.add_argument('--queue', default=QUEUE_REL)
    ap.add_argument('--today', default=time.strftime('%Y-%m-%d'))
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--promote-due', action='store_true')
    ap.add_argument('--include-k3-waiting', action='store_true')
    ap.add_argument('--json', dest='json_out')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        raise SystemExit(selftest())
    if not os.path.exists(args.queue):
        print(json.dumps({'error': f'queue not found: {args.queue}'}, ensure_ascii=False))
        raise SystemExit(2)
    summary, _, _ = run_once(args.queue, args.cards, args.today, args.apply, args.promote_due, args.include_k3_waiting)
    out = json.dumps(summary, ensure_ascii=False, indent=2)
    print(out)
    if args.json_out:
        save_atomic(args.json_out, json.loads(out))


if __name__ == '__main__':
    main()
