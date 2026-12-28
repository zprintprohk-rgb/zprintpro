#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the shared, deterministic SEO/AEO/GEO coordination board.

The board is evidence routing, not an approval engine. Only READY tasks are
assigned to a lane. Missing optional evidence degrades to NO_CURRENT_BASELINE;
malformed readable JSON or an unwritable output is a real builder failure.
"""
import argparse
import datetime as dt
import glob
import hashlib
import json
import os
import sys
import tempfile
import time

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

BOARD_REL = ".hermes/logs/coordination-board.json"
QUEUE_REL = ".hermes/logs/strategy-task-queue.json"
BLOG_REL = ".hermes/cron-prompts/blog-money-keyword-queue.json"
STATUS_REL = ".hermes/logs/lane-status.json"
# Active five DSH native-schedule lanes only (gsc-feedback and monthly-matrix retired 2026-11-23).
LANES = [
    "ZP-daily-content", "ZP-weekly-meta",
    "ZP-blog-deepfix", "ZP-k3-review",
    "ZP-cron-watchdog",
]
ACTIVE_STATUSES = {"READY", "WAITING_K3", "BLOCKED_INFRA", "SCHEDULED", "MEASURE_HOLD"}
QUERY_MAP = {
    "POSTER": ["海報印刷", "印海報", "a2 poster"],
    "STICKER-ZH": ["貼紙印刷", "貼紙訂製"],
    "STICKER-PRICE": ["貼紙印刷", "貼紙訂製"],
    "FIVE-CATEGORY": ["宣傳單張", "宣傳單張印刷", "書刊印刷", "海報印刷", "紙盒印刷", "包裝盒訂製", "包裝盒印刷"],
    "SMALLBATCH": ["small batch sticker printing"],
    "CATALOG": ["china catalog printing"],
    "JA-EDUCATION": ["コミケ 印刷", "教材 印刷製本"],
    "C109": ["コミケ 印刷"],
    "PRIMARY-URL": ["海報印刷", "喜帖印刷"],
}
LANE_CONTRACT = {
    "ZP-weekly-meta": "Run weekly review and prepare bounded title/snippet proposals; production changes require SERP and truth gates.",
    "ZP-daily-content": "Run merged daily GSC evidence chain and at most one approved due transaction-page batch; do not redo DONE history.",
    "ZP-blog-deepfix": "Consume at most one bounded approved existing-article information-gap task; no generic long article without information gain.",
    "ZP-k3-review": "Independently verify deployment/live assertions and reconcile queue evidence without self-approval or src edits.",
    "ZP-cron-watchdog": "Reconcile DSH delivery, session turn/model header, bus start-finish, same-day report and host-finalize ledger.",
}



def _priority_score(raw):
    """Defensive score parse: queue cards may carry priority labels (P0/P1/P2/P3)
    from peer batches; map them to numeric priorities instead of crashing (2026-11-27 fix)."""
    if raw is None:
        return 0.0
    if isinstance(raw, (int, float)):
        return float(raw)
    txt = str(raw).strip().upper()
    label_map = {"P0": 95.0, "P1": 90.0, "P2": 80.0, "P3": 70.0}
    if txt in label_map:
        return label_map[txt]
    try:
        return float(txt)
    except (TypeError, ValueError):
        return 0.0

def read_json(path, optional=True):
    if not os.path.isfile(path):
        if optional:
            return None
        raise OSError(f"missing required JSON: {path}")
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def rel(repo, path):
    try:
        return os.path.relpath(path, repo).replace("\\", "/")
    except ValueError:  # Windows 跨盘符 relpath 会抛 ValueError
        return os.path.abspath(path).replace("\\", "/")


def atomic_write_json(output, obj):
    """同目录唯一临时文件 + Windows 共享冲突重试（2026-12-27 并发修复）。

    旧实现所有进程共用 `output + '.tmp'`，多车道同时启动时互相覆盖/搬走临时文件，
    在 Windows 上实测 8 并发 7 个报 `PermissionError: [WinError 32]` 退出 1。
    """
    out_abs = os.path.abspath(output)
    out_dir = os.path.dirname(out_abs) or "."
    os.makedirs(out_dir, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix=".coord-board-", suffix=".tmp", dir=out_dir)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(obj, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        last_err = None
        for attempt in range(8):
            try:
                os.replace(temp, output)
                return
            except PermissionError as e:
                last_err = e
                time.sleep(0.1 * (attempt + 1))
        raise last_err
    finally:
        try:
            if os.path.exists(temp):
                os.unlink(temp)
        except OSError:
            pass


def as_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def exact_date(value):
    if not isinstance(value, str):
        return None
    try:
        return dt.date.fromisoformat(value[:10]).isoformat() if len(value) >= 10 and value[4] == "-" else None
    except ValueError:
        return None


def latest_json(repo, pattern, date_key):
    candidates = []
    for path in glob.glob(os.path.join(repo, pattern)):
        try:
            data = read_json(path, optional=False)
        except (OSError, ValueError):
            continue
        day = str(data.get(date_key) or "")
        if day:
            candidates.append((day, path, data))
    if not candidates:
        return None, None, None
    day, path, data = max(candidates, key=lambda row: (row[0], row[1]))
    return data, rel(repo, path), day


def query_rows(gsc):
    rows = {}
    for item in (gsc or {}).get("focus_query_deltas_28d", []):
        query = item.get("query")
        if not query:
            continue
        observations = item.get("observations_28d") or []
        current = observations[-1] if observations else {}
        rows[query] = {"item": item, "current": current}
    return rows


def baseline_for(queries, rows, source, window):
    result = {}
    for query in queries:
        row = rows.get(query)
        current = (row or {}).get("current") or {}
        if current.get("impressions") is None or current.get("position") is None:
            result[query] = "NO_CURRENT_BASELINE"
        else:
            result[query] = {
                "impressions": current.get("impressions"),
                "clicks": current.get("clicks"),
                "ctr_pct": current.get("ctr_pct"),
                "position": current.get("position"),
                "export_date": current.get("export_date"),
            }
    return {
        "status": "AVAILABLE" if any(isinstance(v, dict) for v in result.values()) else "NO_CURRENT_BASELINE",
        "scope": "all-country GSC query rows; no query/page/country join inferred",
        "window": window or "NO_CURRENT_BASELINE",
        "source": source or "NO_CURRENT_BASELINE",
        "rows": result,
    }


def infer_queries(task, blog_items):
    task_id = str(task.get("task_id") or "")
    for marker, queries in QUERY_MAP.items():
        if marker in task_id:
            return list(queries)
    linked = [item for item in blog_items if item.get("commercial_truth", {}).get("execution_task_id") == task_id]
    queries = []
    for item in linked:
        queries.extend(item.get("money_queries") or [])
    haystack = json.dumps({k: task.get(k) for k in ("target", "evidence", "market")}, ensure_ascii=False).lower()
    for query in ("食品包裝印刷", "貼紙印刷", "宣傳單張", "宣傳單張印刷", "書刊印刷", "海報印刷",
                  "china catalog printing", "small batch sticker printing", "コミケ 印刷", "教材 印刷製本"):
        if query.lower() in haystack and query not in queries:
            queries.append(query)
    return queries


def cluster_for(task, queries, blog_items):
    task_id = str(task.get("task_id") or "")
    for item in blog_items:
        if item.get("commercial_truth", {}).get("execution_task_id") == task_id:
            return item.get("cluster")
    if "POSTER" in task_id:
        return "posters"
    if "STICKER" in task_id or "SMALLBATCH" in task_id:
        return "stickers"
    if "CATALOG" in task_id:
        return "catalog"
    if "JA-EDUCATION" in task_id or "C109" in task_id:
        return "ja-education-c109"
    if "FIVE-CATEGORY" in task_id:
        return "flyers-books-packaging-posters"
    return queries[0] if queries else str(task.get("market") or "operations")


def learning_status(task):
    status = task.get("status")
    if status == "READY":
        return "BASELINE_CAPTURED_NO_OUTCOME"
    if status in ("WAITING_K3", "BLOCKED_INFRA", "SCHEDULED", "MEASURE_HOLD"):
        return "HOLD_NO_LEARNING_CLAIM"
    online = task.get("online_verify")
    online_ok = isinstance(online, dict) and str(online.get("status", "")).upper() in ("PASS", "OK")
    if status == "DONE" and online_ok:
        return "MEASURE_NOT_SCALE"
    if status == "DONE" and online == "PENDING":
        return "AWAITING_INDEPENDENT_ONLINE_VERIFY"
    if status == "DONE":
        return "DONE_HISTORY_NO_NEW_LEARNING_CLAIM"
    return "NOT_EVALUATED"


def normalize_queue_task(task, rows, gsc_source, window, blog_items):
    queries = infer_queries(task, blog_items)
    evidence = as_list(task.get("evidence"))
    upstream = list(evidence)
    if task.get("decision_record"):
        upstream.append(task["decision_record"])
    if queries and gsc_source:
        upstream.append(gsc_source)
    raw_status = task.get("status") or "UNKNOWN"
    gate_ok = task.get("approval_gate_satisfied") is True
    # Defense in depth: a legacy queue row with status=READY but gate not explicitly True
    # is shown as PROPOSED, never handed to preflight's ready_tasks.
    status = "READY" if (raw_status == "READY" and gate_ok) else ("PROPOSED" if raw_status == "READY" else raw_status)
    return {
        "task_id": task.get("task_id"),
        "source": "strategy_task_queue",
        "cluster": cluster_for(task, queries, blog_items),
        "query": queries,
        "baseline": baseline_for(queries, rows, gsc_source, window),
        "owner_lane": task.get("owner_lane") or "manual",
        "status": status,
        "approval_gate_satisfied": gate_ok,
        "next_check": task.get("next_check"),
        "priority": _priority_score(task.get("score")),
        "upstream_inputs": upstream,
        "approval_gate": task.get("approval_gate") or "NO_IMPLICIT_APPROVAL",
        "write_scope": as_list(task.get("write_scope")),
        "production_deploy": task.get("production_deploy"),
        "online_verify": task.get("online_verify"),
        "retest": task.get("retest") or {"next_check": task.get("next_check"), "required_windows": ["7d", "14d", "28d"]},
        "retry_at": exact_date(task.get("next_check")),
        "exit_criteria": task.get("exit_criteria") or (
            "Consume only the bounded scope, record deployment and independent online verification, then retest; DONE history is immutable."
            if status == "READY" else "Preserve the current gate; an executor must not promote this task to READY."
        ),
        "learning_status": learning_status(task),
        "result": task.get("result"),
        "execution_commit": task.get("execution_commit"),
        "decision_record": task.get("decision_record"),
    }


def blog_constraints(blog_items):
    constraints = {}
    for item in blog_items:
        for query in item.get("money_queries") or []:
            constraints[query] = {
                "cluster": item.get("cluster"),
                "recheck_after": exact_date(item.get("recheck_after")),
                "status": item.get("status"),
                "execution_task_id": item.get("commercial_truth", {}).get("execution_task_id"),
            }
    return constraints


def gsc_task_id(route, day, query):
    digest = hashlib.sha256(query.encode("utf-8")).hexdigest()[:10]
    return f"GSC-{route}-{day}-{digest}"


def derive_gsc_tasks(gsc, gsc_source, window, rows, constraints, run_day, serp_status):
    if not gsc:
        return []
    tasks = []
    for query, row in rows.items():
        item = row["item"]
        current = row["current"]
        if current.get("impressions") is None or current.get("position") is None:
            continue
        page1_fix = bool(item.get("latest_page1") and item.get("latest_zero_click") and current.get("impressions", 0) >= 20)
        worsening = item.get("two_window_direction") == "CONFIRMED_TWO_WINDOW_WORSENING"
        if not page1_fix and not worsening:
            continue
        route = "FIX" if page1_fix else "MEASURE"
        constraint = constraints.get(query) or {}
        recheck = constraint.get("recheck_after")
        # Derived GSC candidates are proposals, never self-approved READY tasks (v2 §0.2 / §10).
        status = "PROPOSED"
        retry_at = run_day
        gate = (
            "Proposal only until real SERP features/title/snippet and commercial truth are verified; no automatic title/meta rewrite. "
            f"Current SERP status: {serp_status}."
            if page1_fix else
            "Measurement only; diagnose index, intent, query-by-page attribution, page changes and truth before content. No automatic article/canonical/redirect."
        )
        if recheck and recheck > run_day:
            status = "MEASURE_HOLD"
            retry_at = recheck
            gate = f"Retest is not due until {recheck}; do not overlay snippet/title/content variables. " + gate
        owner = "ZP-weekly-meta" if page1_fix else "ZP-daily-content"
        tasks.append({
            "task_id": gsc_task_id(route, run_day, query),
            "source": "latest_gsc_delta",
            "cluster": constraint.get("cluster") or query,
            "query": [query],
            "baseline": baseline_for([query], rows, gsc_source, window),
            "owner_lane": owner,
            "status": status,
            "approval_gate_satisfied": False,
            "priority": (95 if page1_fix else 80) + min(float(current.get("impressions") or 0) / 1000.0, 1.0),
            "upstream_inputs": [gsc_source, BLOG_REL],
            "approval_gate": gate,
            "write_scope": [".hermes/logs/", "docs/"],
            "production_deploy": None,
            "online_verify": None,
            "retest": {"next_check": retry_at, "required_windows": ["7d", "14d", "28d"]},
            "retry_at": retry_at,
            "exit_criteria": (
                "Record SERP/snippet evidence and one bounded proposal, or HOLD with an explicit blocker; deployment is a separate task."
                if page1_fix else
                "Record root-cause evidence and a comparable baseline; assign any subsequent FIX without treating a moving window as an experiment result."
            ),
            "learning_status": "HOLD_NO_LEARNING_CLAIM" if status != "READY" else "BASELINE_CAPTURED_NO_OUTCOME",
            "two_window_direction": item.get("two_window_direction"),
            "idempotency": f"{gsc.get('analysis_date')}|{query}|{route}",
        })
    return tasks


def derive_online_verify_tasks(queue_tasks, normalized, rows, gsc_source, window):
    by_id = {task.get("task_id"): task for task in normalized}
    tasks = []
    for raw in queue_tasks:
        if raw.get("status") != "DONE" or raw.get("online_verify") != "PENDING":
            continue
        parent = by_id.get(raw.get("task_id"), {})
        queries = parent.get("query") or []
        tasks.append({
            "task_id": "VERIFY-" + str(raw.get("task_id")),
            "source": "deployment_verification_gap",
            "cluster": parent.get("cluster") or "operations",
            "query": queries,
            "baseline": baseline_for(queries, rows, gsc_source, window),
            "owner_lane": "ZP-k3-review",
            "status": "PROPOSED",
            "approval_gate_satisfied": False,
            "priority": 99.0,
            "upstream_inputs": [QUEUE_REL, ".hermes/logs/lane-runs.jsonl", raw.get("production_deploy", {}).get("evidence")],
            "approval_gate": "Read-only production/deployment verification; do not redo the source change or infer deployment from git push.",
            "write_scope": [".hermes/logs/"],
            "production_deploy": raw.get("production_deploy"),
            "online_verify": "PENDING",
            "retest": parent.get("retest"),
            "retry_at": None,
            "exit_criteria": "Record Cloudflare deployment evidence and live URL assertions, or keep PENDING with the failed check; no ranking/CTR claim.",
            "learning_status": "AWAITING_INDEPENDENT_ONLINE_VERIFY",
            "parent_task_id": raw.get("task_id"),
        })
    return tasks


def scheduler_health(status):
    rows = []
    for lane in (status or {}).get("lanes", []):
        scheduler = lane.get("scheduler") or {}
        result = scheduler.get("Result")
        rows.append({
            "lane": lane.get("task"),
            "state": scheduler.get("State"),
            "last": scheduler.get("Last"),
            "next": scheduler.get("Next"),
            "last_task_result": result,
            "status": "BLOCKED_INFRA" if isinstance(result, int) and result != 0 else "OBSERVED",
            "natural_recovery": "NOT_PROVEN",
            "evidence": ".hermes/tmp/scheduler-inspection-20261114.json",
        })
    return rows


def build(repo, run_day):
    queue_path = os.path.join(repo, QUEUE_REL)
    blog_path = os.path.join(repo, BLOG_REL)
    status_path = os.path.join(repo, STATUS_REL)
    queue = read_json(queue_path)
    blog = read_json(blog_path)
    status = read_json(status_path)
    gsc, gsc_source, gsc_day = latest_json(repo, ".hermes/logs/gsc-*-money-keyword-delta.json", "analysis_date")
    weekly, weekly_source, weekly_day = latest_json(repo, ".hermes/logs/periodic-review-weekly-*.json", "review_date")
    monthly, monthly_source, monthly_day = latest_json(repo, ".hermes/logs/periodic-review-monthly-*.json", "review_date")
    rows = query_rows(gsc)
    window = (blog or {}).get("source_window") or "NO_CURRENT_BASELINE"
    serp_status = (blog or {}).get("latest_evidence_handoff", {}).get("serp_status") or "SERP_UNAVAILABLE"
    blog_items = (blog or {}).get("items") or []
    queue_tasks = (queue or {}).get("tasks") or []
    normalized = [normalize_queue_task(task, rows, gsc_source, window, blog_items) for task in queue_tasks]
    derived = derive_gsc_tasks(gsc, gsc_source, window, rows, blog_constraints(blog_items), run_day, serp_status)
    verify = derive_online_verify_tasks(queue_tasks, normalized, rows, gsc_source, window)
    tasks = normalized + derived + verify
    tasks.sort(key=lambda task: (-float(task.get("priority") or 0), str(task.get("task_id"))))
    assignments = {lane: [] for lane in LANES}
    for task in tasks:
        if (task.get("status") != "READY" or task.get("approval_gate_satisfied") is not True
                or task.get("owner_lane") not in assignments):
            continue
        retry_at = task.get("retry_at")
        if retry_at and retry_at > run_day:
            continue
        assignments[task["owner_lane"]].append(task["task_id"])
    by_id = {task["task_id"]: task for task in tasks}
    lane_details = {
        lane: [by_id[task_id] for task_id in task_ids]
        for lane, task_ids in assignments.items()
    }
    inputs = {
        "strategy_queue": {"available": queue is not None, "path": QUEUE_REL},
        "blog_queue": {"available": blog is not None, "path": BLOG_REL},
        "lane_status": {"available": status is not None, "path": STATUS_REL},
        "gsc_delta": {"available": gsc is not None, "path": gsc_source or "NO_CURRENT_BASELINE", "analysis_date": gsc_day},
        "weekly_review": {"available": weekly is not None, "path": weekly_source or "NO_CURRENT_BASELINE", "review_date": weekly_day},
        "monthly_review": {"available": monthly is not None, "path": monthly_source or "NO_CURRENT_BASELINE", "review_date": monthly_day},
    }
    return {
        "schema_version": 1,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "run_date": run_day,
        "board_path": BOARD_REL,
        "policy": {
            "executable_status": "READY",
            "no_self_approval": True,
            "missing_baseline": "NO_CURRENT_BASELINE",
            "serp_unavailable": serp_status,
            "gsc_boundary": "Search performance only; never infer enquiries, orders or revenue.",
            "deployment_boundary": "Git push/HEAD is not production deployment or independent online verification.",
            "learning_gate": ["baseline", "change", "approval", "production_deploy", "online_verify", "retest"],
            "scale_allowed": False,
        },
        "inputs": inputs,
        "lane_contract": LANE_CONTRACT,
        "tasks": tasks,
        "lane_assignments": assignments,
        "lane_assignment_details": lane_details,
        "scheduler_health": scheduler_health(status),
        "reviews": {
            "weekly": inputs["weekly_review"],
            "monthly": inputs["monthly_review"],
            "historical_missing_monthly_not_backfilled": True,
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--date", default=time.strftime("%Y-%m-%d"))
    parser.add_argument("--output", default=None)
    args = parser.parse_args()
    run_day = dt.date.fromisoformat(args.date).isoformat()
    repo = os.path.abspath(args.repo)
    board = build(repo, run_day)
    output = args.output or os.path.join(repo, BOARD_REL)
    atomic_write_json(output, board)
    counts = {lane: len(rows) for lane, rows in board["lane_assignments"].items() if rows}
    print(json.dumps({"ok": True, "board": rel(repo, output), "tasks": len(board["tasks"]),
                      "ready_assignments": counts,
                      "gsc_available": board["inputs"]["gsc_delta"]["available"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"coordination board build failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
