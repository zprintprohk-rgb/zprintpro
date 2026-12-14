#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts/dsh-lane-bus.py -- DSH 触发层的结果总线适配器 (ZP-20261213-P0-001 / P1-008)

问题 (2026-12-12 K3 审计):
  Windows \\ZP-* 任务自 2026-12-09 20:20:47 起 Disabled (防双跑, 既定设计), 真正触发层换成
  DSH schedule (5 实体 active)。但 DSH 只是「把 prompt 投给一个会话」, 它不经过
  .hermes/cron-run/*.cmd, 于是 12-10…12-12 三天出现:
    报告有 (内容真交付) + run-context 无 / lane.lock 无 / lane-runs.jsonl 0 行 / host finalize 无
  → 「有交付, 证据链 PARTIAL」。lane-status 把这类日子误判 MISSING, 看门狗又只能看 Windows。

本脚本把 DSH 轮次接回同一套证据链 (start = preflight + 锁 + run-context; finish = bus 行 + 释放锁),
且**不做 git commit/push** —— 提交仍由会话自己的 safe-push 流程负责, 避免两个提交者抢 index。

用法 (车道会话在开工/收尾各跑一次):
  python scripts/dsh-lane-bus.py start  --lane ZP-daily-content
  python scripts/dsh-lane-bus.py finish --lane ZP-daily-content            # verdict 从当日报告读
  python scripts/dsh-lane-bus.py finish --lane ZP-daily-content --verdict BLOCKED --reason "GSC 无新档"
  python scripts/dsh-lane-bus.py status --lane ZP-daily-content
  python scripts/dsh-lane-bus.py reconcile --date 2026-12-13               # 四方对账 JSON
  python scripts/dsh-lane-bus.py selftest                                  # 隔离夹具, 不碰真总线

退出码: 0 成功 / 2 参数错 / 6 当日报告无效或缺失 / 10 preflight 不过 (未调用内容工作) /
        11 锁被占用 / 12 总线写入失败
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import subprocess
import sys
import time
from datetime import datetime

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

SCRIPTS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(SCRIPTS)
LOGS = os.path.join(REPO, ".hermes", "logs")
BUS = os.path.join(LOGS, "lane-runs.jsonl")
LOCK = os.path.join(REPO, ".hermes", "locks", "lane.lock")
PREFLIGHT = os.path.join(SCRIPTS, "lane-preflight.py")

STATE = {
    "OK": "completed", "PARTIAL": "completed", "NO_OP": "completed",
    "FAILED": "failed", "BLOCKED": "blocked", "STALE": "quarantined",
}


def load_finalizer():
    """复用 lane-git-commit.py 的报告校验/总线写入 (单一口径, 不复制一份会漂移的规则)。"""
    spec = importlib.util.spec_from_file_location("lane_git_commit", os.path.join(SCRIPTS, "lane-git-commit.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def preflight(lane, acquire=True, release=False):
    cmd = [sys.executable, PREFLIGHT, "--lane", lane, "--repo", REPO, "--runtime", "dsh"]
    if acquire:
        cmd.append("--acquire")
    if release:
        cmd.append("--release")
    r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def read_bus():
    rows = []
    try:
        with open(BUS, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rows.append(json.loads(line))
                except ValueError:
                    continue
    except OSError:
        pass
    return rows


def dsh_index():
    try:
        r = subprocess.run(["node", "scripts/dsh-delivery-index.mjs", "--json"], cwd=REPO,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        if r.returncode == 0:
            return json.loads(r.stdout)
        return {"status": "INVALID_DSH_STORE", "note": (r.stderr or "")[:200], "lanes": []}
    except (OSError, ValueError, subprocess.SubprocessError) as e:  # noqa: BLE001
        return {"status": "INVALID_DSH_STORE", "note": f"{type(e).__name__}: {e}", "lanes": []}


def lock_present():
    if not os.path.exists(LOCK):
        return None
    try:
        with open(LOCK, "r", encoding="utf-8") as fh:
            cur = json.load(fh)
        return {"lane": cur.get("lane"), "pid": cur.get("pid"),
                "acquired_at": cur.get("acquired_at"), "acquired_ts": cur.get("acquired_ts")}
    except (OSError, ValueError):
        return {"lane": "unreadable", "pid": None, "acquired_at": None, "acquired_ts": None}


def cmd_start(lane, intent, target, dry_run):
    fz = load_finalizer()
    day = time.strftime("%Y-%m-%d")
    key = fz.idempotency_key(lane, intent, target, day)
    rows = [r for r in read_bus() if r.get("lane") == lane and str(r.get("fired_at", "")).startswith(day)]
    out = {
        "action": "start",
        "lane": lane,
        "day": day,
        "run_id": f"{lane}-{time.strftime('%Y%m%dT%H%M%S')}-{os.getpid()}",
        "idempotency_key": key,
        "same_day_bus_rows": rows,
        "duplicate_idempotency_key": any(r.get("idempotency_key") == key for r in rows),
        "trigger_layer": "DSH",
        "dry_run": bool(dry_run),
    }
    if not dry_run:
        rc, log = preflight(lane, acquire=True)
        out["preflight_exit"] = rc
        out["preflight_tail"] = log.strip().splitlines()[-3:]
        if rc != 0:
            out["status"] = "BLOCKED"
            out["hint"] = "preflight 不过 -> 不调用内容工作; 10 = 前置检查不过, 11 = 锁被占用"
            print(json.dumps(out, ensure_ascii=False, indent=2))
            return rc if rc in (10, 11) else 10
    out["status"] = "OK"
    ledger = os.path.join(LOGS, f"dsh-run-{lane}.json")
    try:
        os.makedirs(LOGS, exist_ok=True)
        with open(ledger, "w", encoding="utf-8", newline="\n") as fh:
            json.dump({**out, "started_at": time.strftime("%Y-%m-%d %H:%M:%S")}, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    except OSError as e:  # noqa: BLE001
        print(f"[dsh-bus] ledger 写入失败: {e}", file=sys.stderr)
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def cmd_finish(lane, verdict, reason, note, delivered, dry_run):
    fz = load_finalizer()
    day = time.strftime("%Y-%m-%d")
    started_at = None
    try:
        with open(os.path.join(LOGS, f"dsh-run-{lane}.json"), "r", encoding="utf-8") as fh:
            ledger = json.load(fh)
        if str(ledger.get("day")) == day:
            started_at = ledger.get("started_at")
    except (OSError, ValueError):
        pass
    report_rel, report_err = fz.validate_lane_report(REPO, lane, day)
    report_verdict = fz.read_lane_report_verdict(REPO, report_rel) if report_rel else None

    final = (verdict or "").upper() or report_verdict or ""
    auto_report = False
    if verdict and verdict.upper() in ("FAILED", "BLOCKED"):
        # 显式失败: 报告可以是失败报告 (不要求 OK 契约), 但必须写原因。
        final = verdict.upper()
        if not reason:
            print("[dsh-bus] FAILED/BLOCKED 必须带 --reason", file=sys.stderr)
            return 2
        if not report_rel:
            report_rel = fz.write_failure_report(REPO, lane, day, final, reason, None)
            auto_report = True
    else:
        if report_err:
            print(f"[dsh-bus] 当日报告无效: {report_err}", file=sys.stderr)
            print("[dsh-bus] 未写 OK/PARTIAL 总线行 —— 不准用 AUTO-FILL 冒充自然轮收尾", file=sys.stderr)
            return 6
        final = final or report_verdict
        if final not in fz.FINALIZABLE_VERDICTS:
            print(f"[dsh-bus] verdict 必须是 {fz.FINALIZABLE_VERDICTS} 之一 (读到的: {final!r})", file=sys.stderr)
            return 6

    record = {
        "run_id": f"{lane}-{time.strftime('%Y%m%dT%H%M%S')}-{os.getpid()}",
        "lane": lane,
        "trigger": "dsh",
        # 2026-12-14: fired_at should be the round's real start (the start ledger), not the
        # finish wall clock — otherwise a 4-hour DSH round looks like a 1-second run.
        "fired_at": started_at or time.strftime("%Y-%m-%d %H:%M:%S"),
        "ended_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "idempotency_key": fz.resolve_idempotency_key(lane, REPO),
        "key_consumed": final in fz.FINALIZABLE_VERDICTS,
        # dsh_exit 未知就写 null: 不编一个 0 出来冒充"进程成功"。
        "dsh_exit": None,
        "wrapper_exit": None,
        "verdict": final,
        "state": STATE.get(final, "failed"),
        "blocked_reason": reason or "",
        "guard": {"ok": True},
        "report": report_rel,
        "report_auto_generated": auto_report,
        "files": [],
        "pushed": False,
        "head": "",
        "source": os.path.basename(__file__),
        "note": note or "",
        "delivered_summary": delivered or "",
        "host_finalize": "DEFERRED_TO_SESSION_SAFE_PUSH",
    }
    out = {"action": "finish", "lane": lane, "day": day, "verdict": final,
           "report": report_rel, "dry_run": bool(dry_run), "record": record}
    if dry_run:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0
    try:
        os.makedirs(LOGS, exist_ok=True)
        with open(BUS, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    except OSError as e:  # noqa: BLE001
        print(f"[dsh-bus] 总线写入失败: {e}", file=sys.stderr)
        return 12
    rc, log = preflight(lane, acquire=False, release=True)
    out["release_exit"] = rc
    out["release_tail"] = log.strip().splitlines()[-2:]
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def cmd_status(lane):
    rows = [r for r in read_bus() if lane and r.get("lane") == lane]
    idx = dsh_index()
    lane_dsh = next((l for l in idx.get("lanes", []) if l.get("lane") == lane), None)
    out = {
        "lane": lane,
        "lock": lock_present(),
        "dsh_store_status": idx.get("status"),
        "dsh": lane_dsh,
        "last_bus_rows": rows[-3:],
        "last_bus_verdict": rows[-1].get("verdict") if rows else None,
        "today_has_bus_row": any(str(r.get("fired_at", "")).startswith(time.strftime("%Y-%m-%d")) for r in rows),
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def cmd_reconcile(day):
    fz = load_finalizer()
    idx = dsh_index()
    rows = [r for r in read_bus() if str(r.get("fired_at", "")).startswith(day)]
    lanes = {}
    for entry in idx.get("lanes", []):
        lane = entry.get("lane")
        delivered_day = None
        if entry.get("last_delivered_at_utc"):
            try:
                delivered_day = datetime.fromisoformat(entry["last_delivered_at_utc"].replace("Z", "+00:00")).astimezone().strftime("%Y-%m-%d")
            except ValueError:
                delivered_day = None
        lane_rows = [r for r in rows if r.get("lane") == lane]
        report_rel, report_err = fz.validate_lane_report(REPO, lane, day)
        delivered = delivered_day == day
        if not delivered and not report_rel and not lane_rows:
            state = "NOT_DELIVERED_TODAY"
        elif lane_rows:
            last = lane_rows[-1]
            state = last.get("verdict") or "UNKNOWN"
            if last.get("source") != os.path.basename(__file__):
                state = f"{state}_LEGACY_WINDOWS_ROW"
        elif report_rel:
            state = "CONTENT_DELIVERED_BUT_BUS_PARTIAL"
        else:
            state = "DELIVERED_BUT_NO_REPORT"
        lanes[lane] = {
            "dsh_status": entry.get("status"),
            "dsh_delivered_today": delivered,
            "dsh_delivered_at": entry.get("last_delivered_at_utc"),
            "dsh_delay_minutes": entry.get("last_delay_minutes"),
            "bus_rows_today": len(lane_rows),
            "report": report_rel,
            "report_error": report_err,
            "reconciled_state": state,
        }
    out = {
        "action": "reconcile",
        "day": day,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "dsh_store": {"status": idx.get("status"), "file": idx.get("file"), "active_lanes": idx.get("active_lanes")},
        "windows_layer": "DISABLED_BY_DESIGN_SINCE_2026-12-09",
        "lanes": lanes,
        "summary": {
            "lanes": len(lanes),
            "with_bus_row": sum(1 for v in lanes.values() if v["bus_rows_today"]),
            "bus_partial": sum(1 for v in lanes.values() if v["reconciled_state"] == "CONTENT_DELIVERED_BUT_BUS_PARTIAL"),
            "delivered_no_report": sum(1 for v in lanes.values() if v["reconciled_state"] == "DELIVERED_BUT_NO_REPORT"),
        },
    }
    path = os.path.join(LOGS, f"dsh-reconcile-{day}.json")
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(out, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        out["written"] = path
    except OSError as e:  # noqa: BLE001
        out["written"] = f"FAILED: {e}"
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def cmd_selftest():
    """隔离夹具: 在临时目录造一个假 repo + 假报告, 验证 finish 的判定, 不碰真总线。

    2026-09-19 的教训: 禁止在真实生产 wrapper 上跑端到端测试。这里只测纯判定逻辑:
      ① 无报告 -> 拒收 (6); ② 四字段齐全的 OK 报告 -> 接受; ③ AUTO-FILL -> 拒收。
    """
    import shutil
    checks = []
    # 不用 tempfile: 本机 TMP 解析到 repo 根, 沙箱下新建目录继承受限 ACL 会 PermissionError。
    tmp = os.path.join(REPO, ".hermes", "tmp", f"selftest-dsh-bus-{os.getpid()}")
    try:
        os.makedirs(os.path.join(tmp, ".hermes", "logs"), exist_ok=True)
        fz = load_finalizer()
        day = "2026-12-13"
        lane = "ZP-selftest"
        path = os.path.join(tmp, ".hermes", "logs", f"{day}-{lane}.md")

        rel, err = fz.validate_lane_report(tmp, lane, day)
        checks.append(("missing_report_rejected", rel is None and bool(err)))

        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("VERDICT: OK\nCONSUMED: fixture\nDELIVERED: fixture\nNEXT: NONE\n")
        rel, err = fz.validate_lane_report(tmp, lane, day)
        checks.append(("valid_report_accepted", rel is not None and err is None))
        checks.append(("valid_report_verdict", fz.read_lane_report_verdict(tmp, rel) == "OK"))

        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("VERDICT: STALE (AUTO-FILL)\nCONSUMED: x\nDELIVERED: NONE\nNEXT: x\n")
        rel2, err2 = fz.validate_lane_report(tmp, lane, day)
        checks.append(("auto_fill_rejected", rel2 is None and bool(err2)))
    finally:
        shutil.rmtree(os.path.join(REPO, ".hermes", "tmp", f"selftest-dsh-bus-{os.getpid()}"), ignore_errors=True)

    ok = all(v for _, v in checks)
    for name, val in checks:
        print(f"[selftest] {'PASS' if val else 'FAIL'} {name}")
    print(json.dumps({"status": "PASS" if ok else "FAIL", "checks": len(checks)}, ensure_ascii=False))
    return 0 if ok else 1


def main():
    global REPO, LOGS, BUS, LOCK, PREFLIGHT, SCRIPTS
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("start")
    s.add_argument("--lane", required=True)
    s.add_argument("--intent", default="run")
    s.add_argument("--target", default="lane-default")
    s.add_argument("--repo", default=REPO)
    s.add_argument("--dry-run", action="store_true")

    f = sub.add_parser("finish")
    f.add_argument("--lane", required=True)
    f.add_argument("--verdict")
    f.add_argument("--reason", default="")
    f.add_argument("--note", default="")
    f.add_argument("--delivered", default="")
    f.add_argument("--repo", default=REPO)
    f.add_argument("--dry-run", action="store_true")

    st = sub.add_parser("status")
    st.add_argument("--lane", required=True)

    r = sub.add_parser("reconcile")
    r.add_argument("--date", default=time.strftime("%Y-%m-%d"))

    sub.add_parser("selftest")

    args = ap.parse_args()
    if getattr(args, "repo", None) and args.repo != REPO:
        REPO = os.path.abspath(args.repo)
        LOGS = os.path.join(REPO, ".hermes", "logs")
        BUS = os.path.join(LOGS, "lane-runs.jsonl")
        LOCK = os.path.join(REPO, ".hermes", "locks", "lane.lock")
        SCRIPTS = os.path.join(REPO, "scripts")
        PREFLIGHT = os.path.join(SCRIPTS, "lane-preflight.py")

    if args.cmd == "start":
        return cmd_start(args.lane, args.intent, args.target, args.dry_run)
    if args.cmd == "finish":
        return cmd_finish(args.lane, args.verdict, args.reason, args.note, args.delivered, args.dry_run)
    if args.cmd == "status":
        return cmd_status(args.lane)
    if args.cmd == "reconcile":
        return cmd_reconcile(args.date)
    if args.cmd == "selftest":
        return cmd_selftest()
    return 2


if __name__ == "__main__":
    sys.exit(main())
