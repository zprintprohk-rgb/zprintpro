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
且**不做 git commit/push** —— 车道沙箱内同样禁止 git 提交（必触发 approval 死锁）；
交付清单由车道写 `.hermes/logs/deliverables-<lane>-<day>.json`，收尾由 host 非沙箱
`scripts/host-lane-finalize.py` 按清单精确提交（含 src 才走 safe-push）。

用法 (车道会话在开工/收尾各跑一次):
  python scripts/dsh-lane-bus.py start  --lane ZP-daily-content
  python scripts/dsh-lane-bus.py finish --lane ZP-daily-content            # verdict 从当日报告读
  python scripts/dsh-lane-bus.py finish --lane ZP-daily-content --verdict BLOCKED --reason "GSC 无新档"
  python scripts/dsh-lane-bus.py status --lane ZP-daily-content
  python scripts/dsh-lane-bus.py reconcile --date 2026-12-13               # 四方对账 JSON
  python scripts/dsh-lane-bus.py recover --lane ZP-daily-content --apply --reason "..."  # 只收 >3600s 孤儿锁, 先写真实 FAILED 总线再删锁
  python scripts/dsh-lane-bus.py checkpoint --lane ZP-daily-content --stage data_supplied --detail "bundle=2026-12-23"
  python scripts/dsh-lane-bus.py selftest                                  # 隔离夹具, 不碰真总线

退出码: 0 成功 / 2 参数错 / 6 当日报告无效或缺失 / 10 preflight 不过或锁未达陈旧阈值/TOCTOU 跳过 /
        11 锁被占用或车道不匹配 / 12 总线或文件写入失败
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
STALE_LOCK_SECONDS = 3600
TERMINAL_VERDICTS = {"OK", "PARTIAL", "NO_OP", "FAILED", "BLOCKED", "STALE"}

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


def checkpoint_path(repo, lane):
    safe_lane = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in str(lane))
    return os.path.join(repo, ".hermes", "logs", f"checkpoint-{safe_lane}.json")


def read_checkpoint(repo, lane):
    try:
        with open(checkpoint_path(repo, lane), "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def write_checkpoint(repo, lane, stage, detail=""):
    path = checkpoint_path(repo, lane)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = {
        "lane": lane,
        "stage": str(stage)[:80],
        "detail": str(detail or "")[:500],
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "updated_ts": time.time(),
        "writer_pid": os.getpid(),
    }
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)
    return payload


def _parse_local_ts(value):
    if not value or not isinstance(value, str):
        return None
    try:
        return datetime.strptime(value[:19], "%Y-%m-%d %H:%M:%S").timestamp()
    except ValueError:
        return None


def recover_stale_lane(repo, lane=None, reason="", force=False, apply=False, now_ts=None, _test_hook=None):
    """回收超时未闭合的 lane.lock。所有路径只基于参数 repo, 便于隔离自测。

    铁律 (2026-12-23 事故): lock.pid 是 preflight 子进程 PID, 退出即失效, 绝不能拿 PID 不存在判死。
    只按锁年龄 (>3600s) + ledger/checkpoint/bus 终态判定; 写 FAILED 总线先于删锁, 删锁前重读原文防 TOCTOU。
    """
    repo = os.path.abspath(repo)
    lock_path = os.path.join(repo, ".hermes", "locks", "lane.lock")
    logs_dir = os.path.join(repo, ".hermes", "logs")
    bus_path = os.path.join(logs_dir, "lane-runs.jsonl")
    now_ts = float(now_ts if now_ts is not None else time.time())
    out = {"action": "recover", "repo": repo, "apply": bool(apply), "dry_run": not bool(apply)}
    if not os.path.exists(lock_path):
        out.update({"status": "NO_LOCK", "recovered_lock": False})
        return 0, out
    try:
        with open(lock_path, "rb") as fh:
            raw_lock = fh.read()
        cur = json.loads(raw_lock.decode("utf-8"))
    except (OSError, ValueError) as e:
        out.update({"status": "LOCK_UNREADABLE", "recovered_lock": False, "error": f"{type(e).__name__}: {e}"})
        return 12, out

    lock_lane = cur.get("lane")
    lock_ts = float(cur.get("acquired_ts") or 0)
    age = now_ts - lock_ts
    out.update({"lock_lane": lock_lane, "lock_acquired_at": cur.get("acquired_at"), "age_seconds": round(age, 1)})
    if lane and lock_lane != lane:
        out.update({"status": "LANE_MISMATCH", "recovered_lock": False})
        return 11, out
    if age < STALE_LOCK_SECONDS and not force:
        out.update({"status": "FRESH_LOCK_SKIPPED", "recovered_lock": False})
        return 10, out

    ledger = {}
    try:
        with open(os.path.join(logs_dir, f"dsh-run-{lock_lane}.json"), "r", encoding="utf-8") as fh:
            ledger = json.load(fh)
    except (OSError, ValueError):
        ledger = {}
    ledger_started_ts = _parse_local_ts(ledger.get("started_at"))
    ledger_matches_lock = bool(ledger_started_ts is not None and abs(ledger_started_ts - lock_ts) <= 600)
    cp = read_checkpoint(repo, lock_lane)

    rows = []
    try:
        with open(bus_path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rows.append(json.loads(line))
                except ValueError:
                    continue
    except OSError:
        rows = []
    existing_terminal = []
    for r in rows:
        if r.get("lane") != lock_lane or r.get("verdict") not in TERMINAL_VERDICTS:
            continue
        if r.get("phase") == "preflight" or str(r.get("source", "")).endswith("lane-preflight.py"):
            continue
        if str(r.get("source", "")).endswith("#recover"):
            continue
        f_ts = _parse_local_ts(r.get("fired_at"))
        if f_ts is not None and lock_ts - 300 <= f_ts <= lock_ts + STALE_LOCK_SECONDS:
            existing_terminal.append(r)

    lock_day = (str(cur.get("acquired_at") or "")[:10] if _parse_local_ts(cur.get("acquired_at")) else time.strftime("%Y-%m-%d"))
    reason_text = reason or "Orphan lane.lock exceeded 3600s wall-clock TTL without a terminal bus row"
    out.update({"ledger_matches_lock": ledger_matches_lock, "existing_terminal_rows": len(existing_terminal),
                "checkpoint_stage": (cp or {}).get("stage")})

    if not apply:
        out["status"] = "DRY_RUN_WOULD_CLEAR_EXISTING_TERMINAL" if existing_terminal else "DRY_RUN_WOULD_RECOVER_FAILED"
        out["recovered_lock"] = False
        return 0, out

    fz = load_finalizer()
    if existing_terminal:
        bus_written = False
        record = None
    else:
        report_rel = fz.write_failure_report(repo, lock_lane, lock_day, "FAILED", reason_text, None)
        record = {
            "run_id": f"{lock_lane}-recover-{time.strftime('%Y%m%dT%H%M%S', time.localtime(now_ts))}-{os.getpid()}",
            "lane": lock_lane,
            "trigger": "dsh",
            "phase": "recovery",
            "fired_at": cur.get("acquired_at") or time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(lock_ts)),
            "ended_at": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(now_ts)),
            "idempotency_key": fz.idempotency_key(lock_lane, "run", "lane-default", lock_day),
            "key_consumed": False,
            "dsh_exit": None,
            "wrapper_exit": None,
            "verdict": "FAILED",
            "state": STATE["FAILED"],
            "blocked_reason": reason_text,
            "guard": {"ok": True},
            "report": report_rel,
            "report_auto_generated": True,
            "files": [],
            "pushed": False,
            "head": "",
            "source": "dsh-lane-bus.py#recover",
            "note": "Stale lock (>3600s) closed by recover with truthful FAILED record; no historical bus rows backfilled.",
            "delivered_summary": "",
            "host_finalize": "NONE_RECOVERY_ONLY",
            "recovery_context": {
                "lock_pid": cur.get("pid"),
                "lock_host": cur.get("host"),
                "ledger_run_id": ledger.get("run_id"),
                "ledger_started_at": ledger.get("started_at"),
                "ledger_matches_lock": ledger_matches_lock,
                "last_checkpoint": cp,
            },
        }
        try:
            os.makedirs(logs_dir, exist_ok=True)
            with open(bus_path, "a", encoding="utf-8", newline="\n") as fh:
                fh.write(json.dumps(record, ensure_ascii=False) + "\n")
                fh.flush()
                os.fsync(fh.fileno())
        except OSError as e:
            out.update({"status": "BUS_WRITE_FAILED", "recovered_lock": False, "error": str(e)})
            return 12, out
        bus_written = True

    # TOCTOU guard: if another process replaced the lock while we appended the bus row, never unlink the new lock.
    if _test_hook is not None:
        _test_hook(lock_path)
    try:
        with open(lock_path, "rb") as fh:
            still_same = fh.read() == raw_lock
    except OSError:
        still_same = False
    if still_same:
        try:
            os.remove(lock_path)
        except OSError as e:
            out.update({"status": "LOCK_REMOVE_FAILED", "recovered_lock": False, "bus_written": bus_written, "error": str(e)})
            return 12, out
    else:
        out.update({"status": "TOCTOU_LOCK_CHANGED", "recovered_lock": False, "bus_written": bus_written})
        return 10, out

    out.update({
        "status": "LOCK_CLEARED_EXISTING_TERMINAL" if existing_terminal else "RECOVERED_FAILED",
        "recovered_lock": True,
        "bus_written": bus_written,
        "record_verdict": record.get("verdict") if record else None,
        "report": (record or {}).get("report"),
        "fired_at": (record or {}).get("fired_at"),
    })
    return 0, out


def cmd_checkpoint(lane, stage, detail):
    try:
        payload = write_checkpoint(REPO, lane, stage, detail)
    except OSError as e:
        print(f"[dsh-bus] checkpoint 写入失败: {e}", file=sys.stderr)
        return 12
    print(json.dumps({"status": "OK", "checkpoint": payload}, ensure_ascii=False, indent=2))
    return 0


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
    rec_rc, rec_out = recover_stale_lane(
        REPO, lane=None,
        reason="Auto-recovered stale unfinished lane lock (>3600s wall-clock TTL) before preflight; prior round did not write finish",
        force=False, apply=not dry_run,
    )
    out["stale_lock_recovery"] = {k: rec_out.get(k) for k in (
        "status", "lock_lane", "lock_acquired_at", "age_seconds", "bus_written", "recovered_lock", "checkpoint_stage")}
    if not dry_run and rec_rc not in (0, 10):
        out["status"] = "BLOCKED"
        out["hint"] = "stale lock recovery failed; lock left in place for human review"
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 11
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
        write_checkpoint(REPO, lane, "started", out["run_id"])
    except OSError as e:  # noqa: BLE001
        print(f"[dsh-bus] ledger 写入失败: {e}", file=sys.stderr)
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def load_deliverables_manifest(repo, lane, day):
    """读取车道沙箱写出的交付清单 (纯 JSON, 不经 git)。返回 (files, manifest_rel_or_None, err_or_None)。"""
    rel = f".hermes/logs/deliverables-{lane}-{day}.json"
    path = os.path.join(repo, rel)
    if not os.path.isfile(path):
        return [], None, None
    try:
        with open(path, "r", encoding="utf-8") as fh:
            m = json.load(fh)
    except (OSError, ValueError) as e:
        return [], rel, f"MANIFEST_UNREADABLE({type(e).__name__})"
    if not isinstance(m, dict) or m.get("lane") != lane:
        return [], rel, f"MANIFEST_LANE_MISMATCH({m.get('lane') if isinstance(m, dict) else type(m).__name__})"
    files = m.get("files")
    if not isinstance(files, list) or len(files) > 200 or not all(isinstance(x, str) and x.strip() for x in files):
        return [], rel, "MANIFEST_FILES_INVALID"
    clean = []
    for x in files:
        nx = x.replace("\\", "/").strip()
        if nx not in clean:
            clean.append(nx)
    return clean, rel, None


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

    m_files, m_rel, m_err = load_deliverables_manifest(REPO, lane, day)
    host_finalize = ("PENDING_HOST_FINALIZE" if m_files and not m_err
                     else ("MANIFEST_INVALID_HOST_CHECK" if m_err else "NO_FILES_DECLARED"))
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
        "files": m_files,
        "pushed": False,
        "head": "",
        "source": os.path.basename(__file__),
        "note": note or "",
        "delivered_summary": delivered or "",
        "deliverables_manifest": m_rel,
        "manifest_error": m_err or "",
        "host_finalize": host_finalize,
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
    try:
        write_checkpoint(REPO, lane, "finished", f"{final}: {reason or note or ''}")
    except OSError:
        pass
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
        # recover / TOCTOU / checkpoint 隔离自测 (全部在 tmp repo 内)
        def mk_stale(lane_name, age_s, with_terminal=False):
            ldir = os.path.join(tmp, ".hermes", "locks")
            os.makedirs(ldir, exist_ok=True)
            now = time.time()
            acq_ts = now - age_s
            acq_str = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(acq_ts))
            lp2 = os.path.join(ldir, "lane.lock")
            with open(lp2, "w", encoding="utf-8", newline="\n") as fh:
                json.dump({"lane": lane_name, "pid": 999999, "acquired_at": acq_str, "acquired_ts": acq_ts, "host": "SELFTEST"}, fh)
            with open(os.path.join(tmp, ".hermes", "logs", f"dsh-run-{lane_name}.json"), "w", encoding="utf-8") as fh:
                json.dump({"run_id": f"{lane_name}-fixture", "started_at": acq_str, "lane": lane_name}, fh)
            write_checkpoint(tmp, lane_name, "data_supplied", "fixture checkpoint")
            if with_terminal:
                with open(os.path.join(tmp, ".hermes", "logs", "lane-runs.jsonl"), "a", encoding="utf-8") as fh:
                    fh.write(json.dumps({"lane": lane_name, "fired_at": acq_str, "ended_at": acq_str, "verdict": "PARTIAL", "source": "fixture"}) + "\n")

        lp = os.path.join(tmp, ".hermes", "locks", "lane.lock")
        bp = os.path.join(tmp, ".hermes", "logs", "lane-runs.jsonl")
        mk_stale("ZP-stale-a", 4200)
        rc_a, out_a = recover_stale_lane(tmp, lane="ZP-stale-a", reason="selftest stale 402", apply=True)
        bus_rows = [json.loads(x) for x in open(bp, encoding="utf-8").read().splitlines() if x.strip()]
        rec_a = bus_rows[-1]
        checks.append(("stale_recover_writes_failed_bus_and_removes_lock",
                       rc_a == 0 and out_a["status"] == "RECOVERED_FAILED" and not os.path.exists(lp)
                       and rec_a["verdict"] == "FAILED" and rec_a["phase"] == "recovery"
                       and rec_a["fired_at"] == rec_a["recovery_context"]["ledger_started_at"]
                       and (rec_a["recovery_context"].get("last_checkpoint") or {}).get("stage") == "data_supplied"))
        checks.append(("stale_recover_failure_report_created",
                       isinstance(rec_a.get("report"), str) and os.path.exists(os.path.join(tmp, rec_a["report"]))))

        mk_stale("ZP-fresh-b", 60)
        rc_b, out_b = recover_stale_lane(tmp, lane="ZP-fresh-b", apply=True)
        checks.append(("fresh_lock_not_recovered_without_force",
                       rc_b == 10 and out_b["status"] == "FRESH_LOCK_SKIPPED" and os.path.exists(lp)))
        rc_c, out_c = recover_stale_lane(tmp, lane="ZP-other-lane", force=True, apply=True)
        checks.append(("lane_mismatch_refused", rc_c == 11 and out_c["status"] == "LANE_MISMATCH" and os.path.exists(lp)))
        os.remove(lp)

        mk_stale("ZP-toctou-d", 5000)
        def touch_lock(path):
            cur = json.load(open(path, encoding="utf-8"))
            cur["acquired_ts"] = float(cur["acquired_ts"]) + 50
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(cur, fh)
        rc_d, out_d = recover_stale_lane(tmp, lane="ZP-toctou-d", apply=True, _test_hook=touch_lock)
        checks.append(("toctou_new_lock_not_unlinked", rc_d == 10 and out_d["status"] == "TOCTOU_LOCK_CHANGED" and os.path.exists(lp)))
        os.remove(lp)

        n_before = len([json.loads(x) for x in open(bp, encoding="utf-8").read().splitlines() if x.strip()])
        mk_stale("ZP-term-e", 5000, with_terminal=True)
        rc_e, out_e = recover_stale_lane(tmp, lane="ZP-term-e", apply=True)
        n_after = len([json.loads(x) for x in open(bp, encoding="utf-8").read().splitlines() if x.strip()])
        checks.append(("existing_terminal_clears_lock_without_duplicate_bus",
                       rc_e == 0 and out_e["status"] == "LOCK_CLEARED_EXISTING_TERMINAL" and n_before == n_after - 1 and not os.path.exists(lp)))

        mf_files, mf_rel, mf_err = load_deliverables_manifest(tmp, lane, day)
        checks.append(("manifest_missing_ok", mf_files == [] and mf_rel is None and mf_err is None))
        mf_path = os.path.join(tmp, f".hermes/logs/deliverables-{lane}-{day}.json")
        with open(mf_path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump({"lane": lane, "date": day, "files": ["src/a.ts", "src/a.ts", "docs/b.md"]}, fh)
        mf_files, mf_rel, mf_err = load_deliverables_manifest(tmp, lane, day)
        checks.append(("manifest_valid_deduped", mf_files == ["src/a.ts", "docs/b.md"] and mf_rel and mf_err is None))
        with open(mf_path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump({"lane": "ZP-other", "files": ["src/a.ts"]}, fh)
        mf_files, _, mf_err = load_deliverables_manifest(tmp, lane, day)
        checks.append(("manifest_wrong_lane_rejected", mf_files == [] and bool(mf_err)))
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

    rc_p = sub.add_parser("recover")
    rc_p.add_argument("--lane")
    rc_p.add_argument("--reason", default="")
    rc_p.add_argument("--force", action="store_true")
    rc_p.add_argument("--apply", action="store_true", help="不加则只 dry-run 预览")
    rc_p.add_argument("--repo", default=REPO)

    cp = sub.add_parser("checkpoint")
    cp.add_argument("--lane", required=True)
    cp.add_argument("--stage", required=True)
    cp.add_argument("--detail", default="")
    cp.add_argument("--repo", default=REPO)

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
    if args.cmd == "recover":
        rc, out = recover_stale_lane(REPO, lane=args.lane, reason=args.reason, force=args.force, apply=args.apply)
        out["exit_code"] = rc
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return rc
    if args.cmd == "checkpoint":
        return cmd_checkpoint(args.lane, args.stage, args.detail)
    return 2


if __name__ == "__main__":
    sys.exit(main())
