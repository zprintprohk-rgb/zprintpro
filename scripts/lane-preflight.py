#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/lane-preflight.py -- lane 前置检查 + 互斥锁 + 结果回喂 (K3 2026-09-19 指令)

定位 (为什么存在):
  1. 9/17 daily-content lane 在【已删除的 worktree】里空找 4 分钟, 零产出, 却 exit=0 ->
     Task Scheduler Result=0 -> 看门狗旧实现判 [OK]。前置检查把这类空转挡在调用 dsh 之前。
  2. 9/19 blog-deepfix lane (05:37-05:49) 与人手会话 (05:41 起) 并发改写同一文件
     src/data/blog-data/zh-hk.json -> 产生坏版。互斥锁 (.hermes/locks/lane.lock) 是根治手段。
  3. K3 2026-09-19: 「定时任务结果是要给 deepseek 执行任务的数据依据和支撑的」->
     本脚本把上一轮结果 + 其他车道当日动作 + 待重做项, 汇成 .hermes/logs/run-context-<lane>.json,
     由 wrapper 作为**第一句话**喂给本轮 dsh (先读结果, 再决定今天干什么)。

用法 (wrapper 内调用):
  python scripts/lane-preflight.py --lane ZP-blog-deepfix --repo F:\\zprintpro-nextjs --acquire
  python scripts/lane-preflight.py --lane ZP-blog-deepfix --release
退出码:
  0 = 可以开工 (--acquire 时锁已持有) ; 10 = 前置检查不过 (禁止调用 dsh) ;
  11 = 已被占用 (同 repo 有另一条 lane 持锁) ; 2 = 参数/环境错误
"""

import argparse
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

try:  # Windows 控制台 GBK 崩根治 (同 cron-watchdog.py v9.4 教训)
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

REPO_DEFAULT = r"F:\zprintpro-nextjs"
LOCK_STALE_SECONDS = 3600          # 超过 = 陈旧锁, 可夺 (与 lane 墙钟上限 3600s 对齐)
BUS = "lane-runs.jsonl"


def run_utf8(cmd, cwd, timeout):
    """统一 UTF-8 解码子进程输出（2026-12-27 修复）。

    项目内 Python 脚本均在开头 reconfigure stdout/stderr 为 UTF-8。Windows 上裸用
    `text=True` 默认按 GBK(cp936) 解码，遇到含中文系统错误（如 WinError 32）的 stderr 会
    抛 UnicodeDecodeError —— 它是 ValueError 子类，不在 (OSError, SubprocessError) 捕获内，
    导致 preflight 异常中断且真实根因丢失。
    """
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=timeout)


def compact_tail(text, limit=300):
    """压缩多行为单行并保留尾部关键错误信息，避免 output suppressed 黑盒。"""
    flat = " ".join((text or "").split())
    return flat[-limit:] if len(flat) > limit else flat


def idempotency_key(lane, intent, target, day=None):
    """P3-10 幂等键: (intent + target + day) 三元组的稳定哈希。

    消费者 (执行层) 据此判断"这一件事今天是否已经处理过" -> 命中即跳过 (幂等铁律的可执行形式)。
    同一天同一 intent 同一 target 必然得到同一 key; 换天/换目标 => 新 key (允许重做)。
    """
    day = day or time.strftime("%Y-%m-%d")
    raw = f"{lane}|{intent}|{target}|{day}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def read_json(path, fallback=None):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return fallback


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def append_bus(repo, record):
    p = os.path.join(repo, ".hermes", "logs", BUS)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def newest_report(repo, lane):
    """本车道当日报告: 口径强制 <YYYY-MM-DD>-<lane>.md; 剔除第三方报告 (如 cron-watchdog-alerts.md)。"""
    logs = os.path.join(repo, ".hermes", "logs")
    lane_suffix = lane.replace("ZP-", "")
    cands = []
    for pat in (os.path.join(logs, f"*-{lane_suffix}.md"), os.path.join(logs, f"*-{lane}.md")):
        cands += glob.glob(pat)
    if not cands:
        return None, []
    # 只要文件名里含日期 token 的 (无日期的第三方文件不认)
    cands = [c for c in cands if len(os.path.basename(c)) >= 10 and os.path.basename(c)[:4].isdigit()]
    if not cands:
        return None, []
    cands.sort(key=lambda f: (os.path.basename(f)[:10], os.path.getmtime(f)), reverse=True)
    files = []
    rep = cands[0]
    try:
        with open(rep, "r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if line.startswith("DELIVERED:"):
                    files = [x.strip() for x in line.split(":", 1)[1].split(",") if x.strip() and x.strip() != "NONE"]
                    break
    except OSError:
        pass
    return os.path.relpath(rep, repo).replace("\\", "/"), files


def report_field(repo, report_path, field):
    """Read one machine contract field from a lane report without inferring outcomes."""
    if not report_path:
        return ""
    try:
        with open(os.path.join(repo, report_path), "r", encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError:
        return ""
    match = re.search(rf"^[-*\s]*\*?\*?{re.escape(field)}\*?\*?:\s*(\S.*)$", text, re.MULTILINE)
    return match.group(1).strip() if match else ""


def last_run_record(repo, lane):
    p = os.path.join(repo, ".hermes", "logs", BUS)
    last = None
    try:
        with open(p, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except ValueError:
                    continue
                if rec.get("lane") == lane and not rec.get("test_record"):
                    last = rec
    except OSError:
        pass
    return last


def check_deps(repo):
    """依赖树完整性 (2026-10-09 加, 源于 10/09 全局 commit 阻断事故).

    事故形态: `node_modules` 被清空 (0 条目) 后, pre-commit 的门童 #24
    (`node node_modules/tsx/dist/cli.mjs scripts/moq10-books-context-scan.ts`)
    以 MODULE_NOT_FOUND 失败 -> hook 默认 hard-block -> **任何 commit 都被拦**,
    但报错文案是「MOQ 口径漂移 (新漂移未清)」-> **把环境缺失伪装成内容违规**,
    执行层据此去改文案 = 南辕北辙 (违反 §0.23.2 匹配口径).

    判据分层:
      - HARD (阻塞): node_modules 缺失/空 或 tsx CLI 缺失 —— 门童无法运行, 必拦
      - WARN (不阻塞): typescript 缺失 —— tsc 门禁不可实测, 记入 checks 供报告引用
    返回 (ok, msg) 与 check_repo 同形; 另返回 warn 文本列表。
    """
    nm = os.path.join(repo, "node_modules")
    if not os.path.isdir(nm):
        return False, "node_modules 目录缺失 (依赖未安装) -> 门童/tsc/构建全部不可实测"
    try:
        entries = os.listdir(nm)
    except OSError as e:  # noqa: BLE001
        return False, f"node_modules 不可读: {e}"
    real = [e for e in entries if not e.startswith(".")]
    if len(real) == 0:
        return False, ("node_modules 为空 (0 条目) -> 门童 #24 会以 MODULE_NOT_FOUND 伪装成"
                       "「MOQ 漂移」阻断全部 commit; 修: npm install --legacy-peer-deps")
    warns = []
    tsx_cli = os.path.join(nm, "tsx", "dist", "cli.mjs")
    if not os.path.isfile(tsx_cli):
        return False, ("node_modules/tsx/dist/cli.mjs 缺失 -> 门童 #24 无法运行会误报内容违规; "
                       "修: 声明 tsx 到 devDependencies 或 npm i -D tsx")
    if not os.path.isfile(os.path.join(nm, "typescript", "bin", "tsc")):
        warns.append("typescript 缺失 -> tsc 门禁不可实测 (报告须写 UNVERIFIABLE, 禁写 PASS)")
    return True, (f"依赖树 OK ({len(real)} 个包)" + ("; WARN: " + "; ".join(warns) if warns else ""))


def check_repo(repo):
    """① 目录存在 ② 是 git worktree ③ 分支 = main"""
    if not os.path.isdir(repo):
        return False, f"repo 目录不存在: {repo}"
    if not os.path.isdir(os.path.join(repo, ".git")) and not os.path.isfile(os.path.join(repo, ".git")):
        return False, f"{repo} 不是 git worktree (.git 缺失)"
    for f in ("src/data/products.ts", "src/data/blog-data", "package.json"):
        if not os.path.exists(os.path.join(repo, f)):
            return False, f"仓库结构不完整, 缺 {f} (疑似空 worktree -> 9/17 空转同类风险)"
    try:
        r = run_utf8(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=repo, timeout=20)
        branch = (r.stdout or "").strip()
    except (OSError, ValueError, subprocess.SubprocessError) as e:  # noqa: BLE001
        return False, f"git 不可用: {e}"
    if r.returncode != 0:
        return False, "git rev-parse 失败 (仓库损坏?)"
    if branch != "main":
        return False, f"当前分支 {branch} != main (生产车道只允许在 main 上跑)"
    return True, f"repo OK, branch={branch}"


DSH_DEFAULT = r"C:\Users\Administrator\AppData\Roaming\DSH Desktop\host-commands\desktop\bin\dsh.cmd"
ALLOWED_FLASH_MODEL = re.compile(r"^deepseek-flash(?:[-.][a-z0-9._-]+)?$", re.IGNORECASE)


def check_dsh_runtime(skip=False, environ=None, runner=subprocess.run, dsh_session=False):
    """Validate the scheduled runtime without printing or persisting credentials.

    The 2026-10-27 failure proved that a credential reference in .dsh is not enough:
    Task Scheduler could not resolve it. Until a real credential-service run is proven,
    DEEPSEEK_API_KEY must therefore be present in the wrapper process environment.
    Presence is only a preflight check; a subsequent dsh exit=0 is still required.

    2026-12-13 (P0-001): a DSH-triggered run is NOT the Windows wrapper path. The model
    call is executed by the DSH session itself, whose credential lives in the DSH store;
    DEEPSEEK_API_KEY is neither required nor meaningful there. Declaring
    `--runtime dsh` therefore records an explicit trigger mode instead of silently
    skipping the check (silent skips are how 12-10…12-12 lost their evidence chain).
    """
    env = os.environ if environ is None else environ
    if skip:
        return [{"name": "dsh_runtime", "ok": True,
                 "detail": "TEST ONLY: runtime check explicitly skipped"}], None
    if dsh_session:
        return [{"name": "trigger_runtime", "ok": True,
                 "detail": "DSH_SESSION: trigger owned by the DSH scheduler; the dsh CLI credential/provider "
                           "checks are Windows-wrapper-only and are not applicable (declared mode, not a silent skip)"}], None

    checks = []
    dsh = env.get("ZP_DSH_PATH") or DSH_DEFAULT
    exe_ok = os.path.isfile(dsh)
    checks.append({"name": "dsh_executable", "ok": exe_ok,
                   "detail": "dsh CLI found" if exe_ok else f"dsh CLI missing: {dsh}"})

    key_ok = bool((env.get("DEEPSEEK_API_KEY") or "").strip())
    checks.append({"name": "dsh_credential_environment", "ok": key_ok,
                   "detail": ("DEEPSEEK_API_KEY present in process environment (value not inspected)"
                              if key_ok else
                              "DEEPSEEK_API_KEY absent from scheduled process environment; "
                              "restore it with scripts/repair-dsh-scheduler-credential.ps1")})

    provider = None
    model = None
    config_ok = False
    config_detail = "dsh executable unavailable; effective config not read"
    if exe_ok:
        try:
            r = runner([dsh, "--profile", "headless", "--dump-config"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
            if r.returncode == 0:
                pm = re.search(r"^\s*provider:\s*([^\s#]+)\s*$", r.stdout or "", re.MULTILINE)
                mm = re.search(r"^\s*model:\s*([^\s#]+)\s*$", r.stdout or "", re.MULTILINE)
                provider = pm.group(1) if pm else None
                model = mm.group(1) if mm else None
                config_ok = provider == "deepseek-official" and bool(model and ALLOWED_FLASH_MODEL.match(model))
                config_detail = (f"effective provider={provider or 'UNKNOWN'} model={model or 'UNKNOWN'}; "
                                 + ("allowed" if config_ok else "expected deepseek-official + deepseek-flash variant"))
            else:
                config_detail = f"dsh --dump-config exited {r.returncode}; output suppressed"
        except (OSError, subprocess.SubprocessError) as e:
            config_detail = f"dsh --dump-config failed: {type(e).__name__}"
    checks.append({"name": "dsh_effective_provider_model", "ok": config_ok, "detail": config_detail})

    blocked = next((c["detail"] for c in checks if not c["ok"]), None)
    return checks, blocked


def write_blocked_report(repo, lane, day, reason, checks):
    """Leave honest evidence when preflight prevents dsh from starting; never commit it."""
    rel = f".hermes/logs/{day}-{lane}.md"
    path = os.path.join(repo, rel)
    if os.path.exists(path):
        return rel
    lines = [
        f"# {lane} preflight BLOCKED (AUTO-FILL)", "",
        "VERDICT: BLOCKED",
        "CONSUMED: preflight only; dsh was not called",
        "DELIVERED: NONE",
        f"NEXT: K3-admin resolve preflight blocker before retry: {reason}", "",
        f"Blocked at: {time.strftime('%Y-%m-%d %H:%M:%S')}",
        f"Reason: {reason}", "",
        "## Checks", "",
    ]
    lines += [f"- {'OK' if c['ok'] else 'FAIL'} `{c['name']}`: {c['detail']}" for c in checks]
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(lines) + "\n")
        return rel
    except OSError:
        return "NONE"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", required=True)
    ap.add_argument("--repo", default=REPO_DEFAULT)
    ap.add_argument("--acquire", action="store_true", help="执行前置检查并抢锁")
    ap.add_argument("--release", action="store_true", help="释放锁 (wrapper 收尾)")
    ap.add_argument("--skip-runtime-check", action="store_true",
                    help="TEST FIXTURES ONLY; production wrappers must never use this")
    ap.add_argument("--runtime", choices=["schtasks", "dsh"], default="schtasks",
                    help="trigger layer declaring the run: schtasks = Windows wrapper (dsh CLI credential required); "
                         "dsh = DSH scheduler session (credential owned by DSH, CLI checks not applicable)")
    args = ap.parse_args()

    repo = args.repo
    lock_path = os.path.join(repo, ".hermes", "locks", "lane.lock")
    ctx_path = os.path.join(repo, ".hermes", "logs", f"run-context-{args.lane}.json")

    # ---------------- release ----------------
    if args.release:
        try:
            cur = read_json(lock_path)
            if cur and cur.get("lane") == args.lane:
                os.remove(lock_path)
                print(f"[preflight] 锁已释放: {lock_path}")
            elif cur:
                print(f"[preflight] 锁属于 {cur.get('lane')}, 本 lane 不释放", file=sys.stderr)
            else:
                print("[preflight] 无锁, 无需释放")
        except OSError as e:
            print(f"[preflight] 释放锁失败: {e}", file=sys.stderr)
        return 0

    # ---------------- acquire (前置检查 + 抢锁 + 写上下文) ----------------
    now = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    checks = []

    ok, msg = check_repo(repo)
    checks.append({"name": "repo_worktree_branch", "ok": ok, "detail": msg})

    # 依赖树完整性 (2026-10-09 加: 防 node_modules 缺失被门童报成「内容违规」)
    deps_ok, deps_msg = check_deps(repo)
    checks.append({"name": "deps_tree_integrity", "ok": deps_ok, "detail": deps_msg})

    runtime_checks, runtime_blocked = check_dsh_runtime(skip=args.skip_runtime_check,
                                                        dsh_session=(args.runtime == "dsh"))
    checks.extend(runtime_checks)
    blocked = None if ok and deps_ok and not runtime_blocked else (
        msg if not ok else (deps_msg if not deps_ok else runtime_blocked))

    # 锁检查 (陈旧可夺)
    lock_holder = None
    cur_lock = read_json(lock_path)
    if cur_lock:
        age = time.time() - float(cur_lock.get("acquired_ts") or 0)
        if age <= LOCK_STALE_SECONDS and cur_lock.get("lane") != args.lane:
            lock_holder = cur_lock
            checks.append({"name": "lock_free", "ok": False,
                           "detail": f"{cur_lock.get('lane')} 持锁 {age / 60:.1f} min (pid={cur_lock.get('pid')})"})
            blocked = blocked or f"锁被 {cur_lock.get('lane')} 持有 ({age / 60:.1f} min)"
        else:
            checks.append({"name": "lock_free", "ok": True,
                           "detail": f"陈旧锁 (age {age / 60:.1f} min) 或本 lane 持有 -> 可夺"})
    else:
        checks.append({"name": "lock_free", "ok": True, "detail": "无锁"})

    # 上一轮状态 (来自总线)
    prev = last_run_record(repo, args.lane)
    prev_report, prev_files = newest_report(repo, args.lane)
    checks.append({"name": "prev_run_known", "ok": prev is not None,
                   "detail": (f"总线最近记录 verdict={prev.get('verdict')} @ {prev.get('ended_at')}"
                              if prev else "总线无本车道记录 (可能是首次/总线刚启用) -> 以报告文件为准")})

    # 结果总线汇总: 缺失或日期陈旧都现场重建, 再计算兄弟车道与恢复队列.
    today = time.strftime("%Y-%m-%d")
    status_path = os.path.join(repo, ".hermes", "logs", "lane-status.json")
    status = read_json(status_path)
    status_was_stale = bool(status) and str(status.get("generated_local") or "")[:10] != today
    status_refresh_detail = "not_needed"
    if not status or status_was_stale:
        try:
            refresh = run_utf8([shutil.which("node") or "node", "scripts/lane-status.mjs", "--days=7", "--quiet"],
                               cwd=repo, timeout=120)
            status_refresh_detail = f"exit={refresh.returncode}"
            if refresh.returncode not in (0, 1):
                status_refresh_detail += f"; stderr={compact_tail(refresh.stderr, 300)}"
        except (OSError, ValueError, subprocess.SubprocessError) as e:
            status_refresh_detail = f"failed={type(e).__name__}"
        status = read_json(status_path)
    checks.append({"name": "lane_status_available", "ok": status is not None,
                   "detail": ((f"verdict={status.get('verdict')} problems={len(status.get('problems') or [])}; "
                               f"refreshed_stale={status_was_stale}; refresh={status_refresh_detail}")
                              if status else f"lane-status.json 不可读; refresh={status_refresh_detail}")})

    # Weekly/monthly review is produced on the host before dsh, so sandbox tool limits
    # cannot turn it into a hand-written, evidence-free narrative.
    review_period = {"ZP-weekly-meta": "weekly", "ZP-monthly-matrix": "monthly"}.get(args.lane)
    if review_period:
        feedback_script = os.path.join(repo, "scripts", "strategy-feedback.py")
        try:
            fr = run_utf8([sys.executable, feedback_script, "--period", review_period,
                           "--date", today, "--repo", repo, "--write-queue"],
                          cwd=repo, timeout=120)
            feedback_ok = fr.returncode == 0
            feedback_detail = (f"periodic {review_period} review generated" if feedback_ok
                               else f"strategy-feedback exited {fr.returncode}: {compact_tail(fr.stderr) or compact_tail(fr.stdout) or 'no stderr/stdout'}")
        except (OSError, ValueError, subprocess.SubprocessError) as e:
            feedback_ok = False
            feedback_detail = f"strategy-feedback failed: {type(e).__name__}"
        checks.append({"name": "periodic_strategy_review", "ok": feedback_ok, "detail": feedback_detail})
        if not feedback_ok:
            blocked = blocked or feedback_detail

    # Shared coordination board: one evidence/approval/retest contract for every lane.
    # A builder failure is a hard stop; missing optional GSC/review inputs degrade inside
    # the builder to NO_CURRENT_BASELINE and are not themselves a failure.
    board = None
    board_path = os.path.join(repo, ".hermes", "logs", "coordination-board.json")
    board_script = os.path.join(repo, "scripts", "build-coordination-board.py")
    try:
        br = run_utf8([sys.executable, board_script, "--repo", repo, "--date", today],
                      cwd=repo, timeout=120)
        board_ok = br.returncode == 0
        board_detail = ("coordination board rebuilt" if board_ok
                        else f"build-coordination-board exited {br.returncode}: {compact_tail(br.stderr) or compact_tail(br.stdout) or 'no stderr/stdout'}")
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        board_ok = False
        board_detail = f"build-coordination-board failed: {type(e).__name__}"
    if board_ok:
        # Windows transient PermissionError while another lane's preflight os.replace()s the same
        # board: retry briefly (never retry torn content past retry budget silently; JSONDecodeError
        # is already collapsed to None by read_json and re-read from atomic target).
        for attempt in range(20):
            board = read_json(board_path)
            if isinstance(board, dict) and isinstance(board.get("tasks"), list):
                break
            board = None
            time.sleep(0.03)
        if board is None:
            # One clean rebuild fallback if target was missing/corrupt beyond transient lock.
            try:
                run_utf8([sys.executable, board_script, "--repo", repo, "--date", today],
                         cwd=repo, timeout=120)
                board = read_json(board_path)
            except (OSError, ValueError, subprocess.SubprocessError):
                board = None
        if not (isinstance(board, dict) and isinstance(board.get("tasks"), list)):
            board = None
            board_ok = False
            board_detail = "coordination-board.json missing or invalid after retries and one rebuild"
    checks.append({"name": "coordination_board", "ok": board_ok, "detail": board_detail})
    if not board_ok:
        blocked = blocked or board_detail

    # 今日兄弟车道动作 (跨车道避让: 防 9/19 同文件撞车)
    siblings = []
    if status:
        for l in status.get("lanes", []):
            if l.get("task") == args.lane:
                continue
            last = (l.get("days") or [{}])[-1]
            if last.get("day") == today:
                siblings.append({"lane": l.get("task"), "status": last.get("status"),
                                 "report": last.get("report"), "start": l.get("start")})
            elif l.get("lastWrapperRun", {}) and str(l["lastWrapperRun"].get("start", "")).startswith(today):
                siblings.append({"lane": l.get("task"), "status": "ran-today",
                                 "report": None, "start": l.get("start")})

    # 恢复队列: PARTIAL 只跟进 NEXT, NO_OP 不重试; 后续终态已闭合的历史异常不重复派发.
    retry = []
    suppressed_retries = []
    if prev:
        v = prev.get("verdict")
        if v in ("FAILED", "BLOCKED", "STALE"):
            retry.append({"kind": "RETRY_OF", "run_id": prev.get("run_id"),
                          "reason": prev.get("blocked_reason") or v,
                          "candidate_files": prev.get("files") or []})
        elif v == "PARTIAL":
            retry.append({"kind": "FOLLOW_UP_PARTIAL", "run_id": prev.get("run_id"),
                          "reason": "真实交付已完成; 仅处理 NEXT, 不得重做 DELIVERED",
                          "next": report_field(repo, prev_report, "NEXT"),
                          "report": prev_report, "candidate_files": []})
    if status:
        for l in status.get("lanes", []):
            if l.get("task") != args.lane:
                continue
            lane_days = l.get("days", [])
            terminal_days = sorted(d.get("day") for d in lane_days
                                   if d.get("status") in ("OK", "PARTIAL", "NO_OP") and d.get("day"))
            for d in lane_days:
                if d.get("status") not in ("FAILED", "BLOCKED", "STALE") or d.get("day") < today[:8] + "01":
                    continue
                later_terminal = next((day for day in terminal_days if day > d.get("day")), None)
                if later_terminal:
                    suppressed_retries.append({"kind": "SUPPRESSED_RESOLVED_DAY", "day": d.get("day"),
                                               "status": d.get("status"), "resolved_by_day": later_terminal,
                                               "reason": "后续日期已有 OK/PARTIAL/NO_OP 真实终态报告; 历史总线不改写, 不重复恢复"})
                    continue
                retry.append({"kind": "UNRESOLVED_DAY", "day": d["day"], "status": d["status"],
                              "notes": d.get("notes") or []})

    # 抢锁 (前置检查通过才抢)
    lock_info = None
    if not blocked:
        lock_info = {"lane": args.lane, "pid": os.getpid(), "acquired_at": now,
                     "acquired_ts": time.time(), "host": os.environ.get("COMPUTERNAME", "")}
        write_json(lock_path, lock_info)
        checks.append({"name": "lock_acquired", "ok": True, "detail": lock_path})
    else:
        checks.append({"name": "lock_acquired", "ok": False, "detail": "前置检查未过, 未抢锁"})

    ctx = {
        "lane": args.lane,
        "generated_at": now,
        "repo": repo,
        "contract": ".hermes/cron-prompts/lane-results-bus-contract.md",
        "idempotency": {
            "this_run_key": idempotency_key(args.lane, "run", "lane-default"),
            "day": time.strftime("%Y-%m-%d"),
            "rule": "key = sha256(lane|intent|target|day)[:16]; 消费者命中相同 key 即视为同一件事已处理 -> 跳过 (幂等)",
        },
        "preflight": {"verdict": "blocked" if blocked else "ok",
                      "blocked_reason": blocked or "",
                      "checks": checks},
        "lock": lock_info,
        "previous_run": {
            "bus_record": prev,
            "latest_report": prev_report,
            "delivered_files_from_report": prev_files,
        },
        "sibling_lanes": siblings,
        "retry_queue": retry,
        "suppressed_retry_queue": suppressed_retries,
        "coordination": {
            "board_path": ".hermes/logs/coordination-board.json",
            "available": board_ok,
            "run_date": today,
            "ready_task_ids": (board or {}).get("lane_assignments", {}).get(args.lane, []),
            "ready_tasks": (board or {}).get("lane_assignment_details", {}).get(args.lane, []),
            "input_availability": (board or {}).get("inputs", {}),
            "scheduler_recovery": "NOT_PROVEN",
        },
        "instructions_to_lane": [
            "先读本文件与 .hermes/logs/lane-status.json, 再决定今天做什么 (契约第 -1 优先级)",
            "必须先消费 coordination.ready_tasks 与共享板的上游证据; 只有 status=READY 且 approval_gate_satisfied=true 且 owner_lane=本车道的任务可执行 (PROPOSED 一律不可执行)",
            "WAITING_K3/BLOCKED_INFRA/SCHEDULED/MEASURE_HOLD 不得被本车道改写为 READY; 复测未到不得叠加新变量",
            "缺 GSC/周报等可选输入时保留 available=false 与 NO_CURRENT_BASELINE; 不得造数, 也不得退回独立选词/独立写文",
            "FOLLOW_UP_PARTIAL 只处理报告 NEXT, 不重做 DELIVERED; 其他 retry_queue 项才按 RETRY_OF(<run_id>) 恢复",
            "NO_OP 是证据完整的合法退出, 不自动重试; suppressed_retry_queue 已闭合, 不得重新派发",
            "sibling_lanes 里今日已改过的文件, 本轮不得再次改写 (跨车道避让, 防撞车)",
            "报告名 <YYYY-MM-DD>-<lane>.md, 首段必含 VERDICT/CONSUMED/DELIVERED/NEXT 四行; PARTIAL 不得写成 OK",
        ],
    }
    write_json(ctx_path, ctx)
    print(f"[preflight] 上下文已写: {ctx_path}")
    print(f"[preflight] verdict={ctx['preflight']['verdict']} lock={bool(lock_info)} "
          f"retry={len(retry)} siblings={len(siblings)}")
    for c in checks:
        print(f"  [{'OK  ' if c['ok'] else 'FAIL'}] {c['name']}: {c['detail']}")

    if blocked:
        blocked_report = write_blocked_report(repo, args.lane, today, blocked, checks)
        append_bus(repo, {
            "run_id": f"{args.lane}-{time.strftime('%Y%m%dT%H%M%S', time.localtime())}",
            "lane": args.lane, "trigger": args.runtime, "phase": "preflight",
            "fired_at": now, "ended_at": now,
            "idempotency_key": idempotency_key(args.lane, "run", "lane-default"),
            "key_consumed": False,
            "dsh_exit": None, "wrapper_exit": 10,
            "verdict": "BLOCKED", "state": "blocked", "blocked_reason": blocked,
            "guard": {"ok": True}, "report": blocked_report, "report_auto_generated": True,
            "files": [], "pushed": False, "source": "lane-preflight.py",
        })
        print(f"\n[preflight] BLOCKED -> 禁止调用 dsh: {blocked}", file=sys.stderr)
        return 10
    if lock_holder:
        return 11
    return 0


if __name__ == "__main__":
    sys.exit(main())
