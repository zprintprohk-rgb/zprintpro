#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts/host-lane-finalize.py -- host 非沙箱车道交付收口器 (2026-12-27)

背景根因:
  DSH 五车道会话运行在 workspace-write 沙箱内, 执行 `git commit` (写 .git/index + 跑
  bash pre-commit 钩子) 必然触发 `approval/asked`; headless / schedule 无人批准即永久
  冻结 (12-25 weekly、12-27 blog 两次实证; 12-27 blog 靠 host 接管才部署)。而
  Windows wrapper 的 `scripts/lane-git-commit.py` 自 2026-12-09 起随 `\\ZP-*` Disabled
  不再被调用, 且它扫 `git status` 白名单容易把他人 dirty 文件/共享 runtime 状态带入。

本脚本定位 (只在 host 非沙箱运行, 车道沙箱内禁止调用 --apply):
  1. 只按车道显式声明的交付清单 (`.hermes/logs/deliverables-<lane>-<YYYY-MM-DD>.json`)
     或命令行 `--files` 精确 pathspec 提交; **绝不扫描 git status 凑文件**。
  2. 拒绝他人已 staged 的非本批文件 (FOREIGN_STAGED_FILES); 不动 `public/sitemap*.xml`。
  3. `src/` 文件必须绑定 `--card` (或 manifest.card_id) 对应队列中
     `approval_gate_satisfied is True` 且 `next_check` 为已到期 ISO 日期的卡; 未过门一律拒提。
  4. 提交走真实 pre-commit 门童 (绝不 --no-verify); push 只走 `node scripts/safe-push.mjs`。
     默认仅当提交含 `src/` 变更时才 push (触发 CF 构建); 纯 docs/报告提交默认本地攒批不 push。
  5. 收尾回执写独立账本 `.hermes/logs/host-finalize-runs.jsonl`, **不追加 `lane-runs.jsonl`**,
     避免干扰 lane-status / watchdog 的自然轮判定与幂等键计数。

用法:
  python scripts/host-lane-finalize.py --self-test
  python scripts/host-lane-finalize.py --lane ZP-blog-deepfix                 # dry-run (默认)
  python scripts/host-lane-finalize.py --lane ZP-blog-deepfix --apply --card TASK-xxx
"""
from __future__ import annotations

import argparse
import json
import os
import posixpath
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCK_PATH = os.path.join(ROOT, ".hermes", "locks", "lane.lock")
QUEUE_PATH = os.path.join(ROOT, ".hermes", "logs", "strategy-task-queue.json")
LEDGER_PATH = os.path.join(ROOT, ".hermes", "logs", "host-finalize-runs.jsonl")
SUMMARY_PATH = os.path.join(ROOT, ".hermes", "logs", "host-finalize-latest.json")

ISO_DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")

# 永远拒绝由本脚本自动提交的路径前缀/精确文件 (防配置篡改、防 sitemap 既有脏文件、防共享运行时态)
FORBIDDEN_EXACT = {
    "middleware.ts",
    "next.config.js",
    "next.config.mjs",
    "scripts/safe-push.mjs",
    ".hermes/locks/lane.lock",
}


def norm_rel(p: str) -> str:
    return posixpath.normpath(str(p).replace("\\", "/").strip())


def is_forbidden_non_src_path(p: str, lane: str, day: str) -> bool:
    """非 src 路径中, 只允许本车道当日报告 + docs/ + .hermes/reports/ 证据。"""
    if p in FORBIDDEN_EXACT:
        return True
    low = p.lower()
    if low.startswith("public/sitemap") or low.startswith(".git/") or low.startswith(".hermes/locks/"):
        return True
    if ".credentials" in low or low.endswith(".pem") or low.endswith(".key"):
        return True
    if p.startswith(".hermes/logs/"):
        allowed_reports = {f".hermes/logs/{day}-{lane}.md"}
        if lane.startswith("ZP-"):
            allowed_reports.add(f".hermes/logs/{day}-{lane[3:]}.md")
        return p not in allowed_reports
    return False


def card_src_gate_reason(card: dict | None, day: str) -> str | None:
    """src 提交门禁: 卡存在 + gate=True + next_check 首个 ISO 日期 <= 运行日 (不允许多释 future 卡)。"""
    if card is None:
        return "CARD_REQUIRED_FOR_SRC"
    if card.get("approval_gate_satisfied") is not True:
        return "CARD_APPROVAL_GATE_NOT_TRUE"
    nc = str(card.get("next_check") or "")
    m = ISO_DATE_RE.search(nc)
    if not m:
        return "CARD_NEXT_CHECK_NOT_ISO_DATE"
    if m.group(1) > day:
        return f"CARD_NEXT_CHECK_NOT_DUE({m.group(1)}>{day})"
    return None


def evaluate_files(
    files: list[str],
    lane: str,
    day: str,
    card: dict | None = None,
) -> tuple[list[str], dict[str, str]]:
    """纯函数: 对声明文件列表逐项判定 (不调用 git / 不读写磁盘)。返回 (allowed, rejected_map)。"""
    allowed: list[str] = []
    rejected: dict[str, str] = {}
    src_gate_err = card_src_gate_reason(card, day)
    for raw in files:
        p = norm_rel(raw)
        if (not p or p == "." or p.startswith("../") or p.startswith("/") or ":" in p
                or p != str(raw).replace("\\", "/").strip()):
            rejected[p] = "INVALID_RELATIVE_PATH"
            continue
        if p.startswith("src/"):
            if src_gate_err:
                rejected[p] = src_gate_err
                continue
        else:
            if not (p.startswith("docs/") or p.startswith(".hermes/reports/") or p.startswith(".hermes/logs/")):
                rejected[p] = "NON_SRC_OUTSIDE_ALLOWED_SCOPES"
                continue
            if is_forbidden_non_src_path(p, lane, day):
                rejected[p] = "FORBIDDEN_SHARED_OR_RUNTIME_PATH"
                continue
        if p not in allowed:
            allowed.append(p)
    return allowed, rejected


def load_json(path: str):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def find_queue_card(card_id: str | None, queue_path: str = QUEUE_PATH) -> dict | None:
    if not card_id:
        return None
    q = load_json(queue_path)
    for t in q.get("tasks", []):
        if t.get("task_id") == card_id or t.get("id") == card_id:
            return t
    return None


def manifest_path_for(lane: str, day: str) -> str:
    return os.path.join(ROOT, ".hermes", "logs", f"deliverables-{lane}-{day}.json")


def load_manifest(lane: str, day: str, manifest_arg: str | None = None) -> tuple[dict | None, str | None]:
    path = manifest_arg or manifest_path_for(lane, day)
    if not os.path.isfile(path):
        return None, None
    try:
        m = load_json(path)
    except (OSError, ValueError) as e:
        return None, f"MANIFEST_UNREADABLE({type(e).__name__})"
    if m.get("lane") != lane:
        return None, f"MANIFEST_LANE_MISMATCH({m.get('lane')} != {lane})"
    if not isinstance(m.get("files"), list) or not all(isinstance(x, str) for x in m["files"]):
        return None, "MANIFEST_FILES_INVALID"
    return m, None


def run_git(args: list[str], check: bool = False) -> subprocess.CompletedProcess:
    r = subprocess.run(["git"] + args, cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed ({r.returncode}): {r.stderr[-400:]}")
    return r


def write_ledger(entry: dict) -> None:
    os.makedirs(os.path.dirname(LEDGER_PATH), exist_ok=True)
    with open(LEDGER_PATH, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    with open(SUMMARY_PATH, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(entry, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def self_test() -> int:
    day = "2026-12-27"
    lane = "ZP-daily-content"
    due_card = {"task_id": "C1", "approval_gate_satisfied": True, "next_check": "2026-12-27"}
    future_card = {"task_id": "C2", "approval_gate_satisfied": True, "next_check": "2026-12-30"}
    gate_false_card = {"task_id": "C3", "approval_gate_satisfied": False, "next_check": "2026-12-27"}
    checks = []

    a, r = evaluate_files(["src/data/products.ts", "docs/a.md"], lane, day, due_card)
    checks.append(("due_card_src_allowed", a == ["src/data/products.ts", "docs/a.md"] and not r))

    a, r = evaluate_files(["src/data/products.ts"], lane, day, future_card)
    checks.append(("future_card_src_rejected", not a and "CARD_NEXT_CHECK_NOT_DUE" in r["src/data/products.ts"]))

    a, r = evaluate_files(["src/data/products.ts"], lane, day, gate_false_card)
    checks.append(("gate_false_src_rejected", not a and bool(r)))

    a, r = evaluate_files(["src/data/products.ts"], lane, day, None)
    checks.append(("no_card_src_rejected", not a and r.get("src/data/products.ts") == "CARD_REQUIRED_FOR_SRC"))

    a, r = evaluate_files([
        "public/sitemap.xml", ".hermes/locks/lane.lock", ".hermes/logs/lane-runs.jsonl",
        ".hermes/logs/strategy-task-queue.json", "../outside.txt", "/abs/x.ts",
        ".hermes/logs/run-context-ZP-daily-content.json", "scripts/safe-push.mjs",
    ], lane, day, due_card)
    checks.append(("forbidden_and_shared_paths_all_rejected", not a and len(r) == 8))

    a, r = evaluate_files([
        f".hermes/logs/{day}-{lane}.md",
        f".hermes/logs/{day}-ZP-weekly-meta.md",
        ".hermes/reports/evidence.json",
        "docs/2026-12-27-report.md",
    ], lane, day, None)
    checks.append(("own_report_docs_evidence_allowed_other_lane_log_blocked",
                   a == [f".hermes/logs/{day}-{lane}.md", ".hermes/reports/evidence.json", "docs/2026-12-27-report.md"]
                   and len(r) == 1))

    ok = all(v for _, v in checks)
    for name, val in checks:
        print(f"[selftest] {'PASS' if val else 'FAIL'} {name}")
    print(json.dumps({"status": "PASS" if ok else "FAIL", "checks": len(checks)}, ensure_ascii=False))
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", help="车道名, 如 ZP-daily-content")
    ap.add_argument("--date", default=time.strftime("%Y-%m-%d"), help="交付归属日 YYYY-MM-DD")
    ap.add_argument("--manifest", help="显式清单 JSON 路径 (默认 .hermes/logs/deliverables-<lane>-<date>.json)")
    ap.add_argument("--files", nargs="*", help="直接指定精确文件相对路径 (覆盖 manifest files)")
    ap.add_argument("--card", help="src 变更对应的已批准卡 task_id")
    ap.add_argument("--apply", action="store_true", help="真实执行 git add/commit (默认 dry-run)")
    ap.add_argument("--push-non-src", action="store_true", help="允许纯 docs/报告提交也走 safe-push (默认不 push 以省 CF 配额)")
    ap.add_argument("--remote", default="origin_ssh", help="safe-push.mjs 使用的 remote (默认 origin_ssh)")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()

    if args.self_test:
        return self_test()
    if not args.lane:
        ap.error("--lane is required unless --self-test")

    day = args.date
    manifest, m_err = load_manifest(args.lane, day, args.manifest)
    if m_err:
        print(json.dumps({"status": m_err}, ensure_ascii=False))
        return 6
    if manifest is None and args.files is None:
        out = {"lane": args.lane, "date": day, "status": "NO_MANIFEST_NO_OP", "applied": False}
        print(json.dumps(out, ensure_ascii=False))
        return 0

    raw_files = args.files if args.files is not None else (manifest or {}).get("files", [])
    if not raw_files:
        out = {"lane": args.lane, "date": day, "status": "EMPTY_FILES_NO_OP", "applied": False}
        print(json.dumps(out, ensure_ascii=False))
        return 0

    card_id = args.card or (manifest or {}).get("card_id")
    card = find_queue_card(card_id)
    allowed, rejected = evaluate_files(raw_files, args.lane, day, card)
    missing = [p for p in allowed if not os.path.isfile(os.path.join(ROOT, p))]

    out = {
        "lane": args.lane,
        "date": day,
        "mode": "APPLY" if args.apply else "DRY_RUN",
        "card_id": card_id,
        "declared_files": raw_files,
        "allowed_files": allowed,
        "rejected_files": rejected,
        "missing_files": missing,
    }
    # 失败关闭: 有任一路径被拒或缺失即不提交 (防半包上线或静默丢件)
    if rejected or missing:
        out["status"] = "VALIDATION_REJECTED_NO_COMMIT"
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 10

    if not args.apply:
        out["status"] = "DRY_RUN_OK"
        out["would_push"] = any(p.startswith("src/") for p in allowed) or bool(args.push_non_src)
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    # --apply 路径 (host 非沙箱专用)
    if os.path.isfile(LOCK_PATH):
        out["status"] = "LANE_LOCK_PRESENT_ABORT"
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 11

    staged_before = [x for x in run_git(["diff", "--cached", "--name-only"]).stdout.splitlines() if x.strip()]
    foreign = [p for p in staged_before if norm_rel(p) not in set(allowed)]
    if foreign:
        out["status"] = "FOREIGN_STAGED_FILES_ABORT"
        out["foreign_staged"] = foreign
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 12

    run_git(["add", "--"] + allowed, check=True)
    diff_quiet = run_git(["diff", "--cached", "--quiet", "--"] + allowed)
    ts = time.strftime("%Y-%m-%dT%H:%M:%S%z")

    if diff_quiet.returncode == 0:
        out.update({"status": "ALREADY_COMMITTED_NO_DIFF", "applied": True, "committed": False, "pushed": False})
        write_ledger({**out, "finished_at": ts})
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    msg = (f"chore(host-finalize): {args.lane} verified deliverables {day}\n\n"
           f"files={len(allowed)}; card={card_id or 'none'}; finalized by host outside sandbox")
    c = run_git(["commit", "-m", msg, "--"] + allowed)
    if c.returncode != 0:
        out.update({
            "status": "COMMIT_FAILED_GUARD_REJECTED",
            "applied": False,
            "stdout_tail": c.stdout[-1200:],
            "stderr_tail": c.stderr[-1200:],
        })
        write_ledger({**out, "finished_at": ts})
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 4

    head = run_git(["rev-parse", "HEAD"]).stdout.strip()
    committed_files = [x for x in run_git(["show", "--pretty=", "--name-only", "HEAD"]).stdout.splitlines() if x.strip()]
    has_src = any(p.startswith("src/") for p in committed_files)
    want_push = has_src or bool(args.push_non_src)
    push_status = "SKIPPED_NON_SRC_LOCAL_BATCH" if not want_push else "PENDING"
    push_rc = None
    if want_push:
        pr = subprocess.run(["node", "scripts/safe-push.mjs", args.remote], cwd=ROOT,
                            capture_output=True, text=True, encoding="utf-8", errors="replace")
        push_rc = pr.returncode
        if push_rc == 0:
            push_status = "PUSHED_OR_ALREADY_UP_TO_DATE"
        elif push_rc == 1:
            push_status = "SAFE_PUSH_GATE_DEFERRED_LOCAL_COMMIT_OK"
        else:
            push_status = "PUSH_FAILED"

    out.update({
        "status": "COMMITTED",
        "applied": True,
        "committed": True,
        "head": head,
        "committed_files": committed_files,
        "has_src": has_src,
        "pushed": push_status == "PUSHED_OR_ALREADY_UP_TO_DATE",
        "push_status": push_status,
        "push_rc": push_rc,
        "finished_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    })
    write_ledger(out)
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 5 if push_status == "PUSH_FAILED" else 0


if __name__ == "__main__":
    sys.exit(main())
