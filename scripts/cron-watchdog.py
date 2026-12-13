#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/cron-watchdog.py -- 车道存活看门狗 v2 (K3 v9.4 §五 2026-09-13 建 / 2026-09-19 改正判据)

v2 为什么改 (K3 2026-09-19 指令「定时任务结果要给 deepseek 执行任务做依据」):
  v1 只做一件事: 看 .hermes/logs 里「本车道报告文件的最新 mtime」是否在期望间隔内。三个失效点:
    ① 9/17 全档复制把 2026-09-1x 报告的 mtime 统一刷成 2026-09-17 13:31:55 -> mtime 不再是新鲜度证据;
    ② 9/17 21:17 daily-content lane 在已删除的 worktree 空转 4 分钟零产出, v1 却拿 9/16 旧报告判 [OK];
    ③ 只在「文件太旧」时告警, 完全不看 wrapper exit / 当日有无真实产出 / 调度器 LastTaskResult。
  v2 改为**四方对账** (调度器 + 结果总线 lane-runs.jsonl + wrapper 原始日志 + 本车道当日报告文件),
  实现委托 scripts/lane-status.mjs (verdict: OK/MISSING/FAILED/BLOCKED/STALE/PENDING), 并额外检查
  .hermes/locks/lane.lock 是否留下陈旧锁。

调度: Task Scheduler ZP-cron-watchdog (每天 06:43 Asia/Shanghai)。
退出码: 0 = 无新问题 (或告警去重后无新增) / 1 = 有新告警 / 3 = 对账器不可用
"""
import glob
import json
import os
import subprocess
import sys
import time
import datetime

try:  # 根治 Windows 控制台 GBK 崩 (v9.4 §三-1)
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS = os.path.join(REPO, ".hermes", "logs")
REPORTS = os.path.join(REPO, ".hermes", "reports")
ALERT = os.path.join(LOGS, "cron-watchdog-alerts.md")
STATUS_JSON = os.path.join(LOGS, "lane-status.json")
LOCK = os.path.join(REPO, ".hermes", "locks", "lane.lock")
LOCK_STALE_SECONDS = 3600
WINDOW_DAYS = 8  # 覆盖 daily(每日) + weekly(周五/周六靠窗口边界) + monthly(靠 problems/未触发判定)

# v1 的 mtime 口径保留为**兜底参考**(仅当对账器不可用时打印, 不再作为判据)
FALLBACK_LANES = [
    ("ZP-daily-content", [os.path.join(LOGS, "*-daily-content.md"), os.path.join(REPORTS, "daily-content-*.md")], 26),
    ("ZP-gsc-feedback", [os.path.join(LOGS, "*-gsc-feedback.md"), os.path.join(REPORTS, "gsc-feedback-*.md")], 26),
    ("ZP-weekly-meta", [os.path.join(REPORTS, "weekly-meta-*.md"), os.path.join(LOGS, "*-weekly-meta.md")], 8 * 24),
    ("ZP-blog-deepfix", [os.path.join(REPORTS, "blog-deepfix-*.md"), os.path.join(LOGS, "*-blog-deepfix.md")], 8 * 24),
    ("ZP-monthly-matrix", [os.path.join(REPORTS, "monthly-matrix-*.md"), os.path.join(LOGS, "*-monthly-matrix-audit.md")], 32 * 24),
]


def run_lane_status():
    """调用结果总线对账器 (node scripts/lane-status.mjs), 返回 (dict|None, stderr-ish str)"""
    try:
        r = subprocess.run(["node", "scripts/lane-status.mjs", f"--days={WINDOW_DAYS}", "--quiet"],
                           cwd=REPO, capture_output=True, text=True, timeout=180)
        if r.returncode not in (0, 1):
            return None, f"lane-status.mjs exit={r.returncode}: {(r.stderr or '').strip()[:200]}"
    except (OSError, subprocess.SubprocessError) as e:  # noqa: BLE001
        return None, f"lane-status.mjs 调用失败: {e}"
    try:
        with open(STATUS_JSON, "r", encoding="utf-8") as fh:
            return json.load(fh), ""
    except (OSError, ValueError) as e:  # noqa: BLE001
        return None, f"lane-status.json 读取失败: {e}"


def run_coordination_board():
    """Refresh the shared lane handoff after lane-status; never fabricate a DSH result."""
    script = os.path.join(REPO, "scripts", "build-coordination-board.py")
    try:
        result = subprocess.run([sys.executable, script, "--repo", REPO],
                                cwd=REPO, capture_output=True, text=True, timeout=120)
        if result.returncode != 0:
            return None, f"build-coordination-board exit={result.returncode}; output suppressed"
        with open(os.path.join(LOGS, "coordination-board.json"), "r", encoding="utf-8") as fh:
            return json.load(fh), ""
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        return None, f"coordination-board 构建/读取失败: {type(e).__name__}: {e}"


def fallback_mtime_rows():
    rows = []
    for name, pats, limit_h in FALLBACK_LANES:
        best = None
        for pat in pats:
            for f in glob.glob(pat):
                try:
                    m = os.path.getmtime(f)
                except OSError:
                    continue
                if best is None or m > best[0]:
                    best = (m, f)
        if best is None:
            rows.append(f"  [????] {name}: 无报告文件")
            continue
        age_h = (time.time() - best[0]) / 3600.0
        rows.append(f"  [{'OK  ' if age_h <= limit_h else 'FAIL'}] {name}: mtime {os.path.basename(best[1])} "
                    f"({age_h:.1f}h 前, 上限 {limit_h}h) [仅兜底参考, mtime 已失真 2026-09-17]")
    return rows


def check_stale_lock():
    """陈旧锁 = lane 崩溃/被 kill 后残留, 会挡住后续所有车道"""
    try:
        with open(LOCK, "r", encoding="utf-8") as fh:
            cur = json.load(fh)
    except (OSError, ValueError):
        return None
    age = time.time() - float(cur.get("acquired_ts") or 0)
    if age > LOCK_STALE_SECONDS:
        return (f"- **锁残留**: `.hermes/locks/lane.lock` 由 `{cur.get('lane')}` 持有 "
                f"**{age / 3600:.1f}h** (pid={cur.get('pid')}, acquired {cur.get('acquired_at')}) "
                f"-> 超过 {LOCK_STALE_SECONDS}s 视为陈旧, 后续车道可夺; 若持续残留请人工清理")
    return None


def check_live_seo_assertions():
    """线上 SEO 断言 (spam 恢复防护, K3 2026-10-12):
    B1a 已删全站 <meta name="keywords"> 渲染 — 若线上重新出现 = 回流事故 (9/6 清洗后 regen 回流的教训)。
    网络异常只 print 不告警 (防误报); 确定性违规才进 alerts。"""
    import re
    import urllib.request
    pages = [
        "/zh-hk/product/waterproof-stickers/",
        "/en/product/folding-boxes/",
        "/ja/product/a5-flyers/",
        "/zh-hk/",
    ]
    kw_re = re.compile(r'<meta\s+name="keywords"', re.I)
    title_re = re.compile(r"<title>([\s\S]*?)</title>")
    alerts = []
    for p in pages:
        url = "https://zprintpro.com" + p
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; ZP-watchdog/1.0)"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                html = resp.read().decode("utf-8", errors="replace")
                status = resp.status
        except Exception as e:  # 网络/5xx 不确定 -> 不告警
            print(f"[watchdog] 线上断言 {p}: 探测失败 ({e}), 跳过 (不作判据)")
            continue
        if status != 200:
            alerts.append(f"- **线上断言失败**: `{p}` HTTP {status} (期望 200)")
            continue
        if kw_re.search(html):
            alerts.append(f"- **keywords meta 回流**: `{p}` 线上重新渲染 <meta name=\"keywords\"> "
                          f"(B1a 已删, 回流 = 部署回滚或渲染层被改回, 立刻查最近 deploy)")
        m = title_re.search(html)
        if not m or len(m.group(1).strip()) < 10:
            alerts.append(f"- **线上断言失败**: `{p}` <title> 缺失或过短 (渲染层异常)")
    if not alerts:
        print(f"[watchdog] 线上 SEO 断言 {len(pages)} URL 全过 (keywords meta=0 / 200 / title 在位)")
    return alerts


def check_stuck_lane_tasks():
    """车道任务卡死检测 (K3 2026-10-13 查案):
    ZP-* 任务 MultipleInstancesPolicy=IgnoreNew — 残留 Running 实例会让后续每次触发
    在调度层直接被拒 (LastTaskResult=0x800710E0, wrapper 连 run start 都不写)。
    2026-10-10~10-12 daily-content/gsc-feedback/weekly-meta/monthly-matrix 全中此形态。
    本看门狗每天 06:43 以最高权限运行 -> 发现 Running 即处置 + 告警。
    豁免自身 (ZP-cron-watchdog 运行时 State 必然是 Running)。

    2026-11-24 教训 (真实误杀事件): 正常 dsh 车道单轮合法运行 5-45 min;
    对任何 Running 实例直接 /end 会杀掉活车道 (07:10 k3-review 启动 2 分钟
    被重叠审计 /end, Result=267014)。故加最小年龄护栏:
    - 实例年龄 (now - LastRunTime) >= 90 min -> 判卡死, schtasks /end
      (wrapper 自带墙钟上限 ~45 min, 90 min 仍在跑必为真卡死);
    - 年龄 < 90 min -> 仅写观察告警, 不动手。
    """
    import subprocess
    STUCK_MIN_AGE_MINUTES = 90
    try:
        out = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "Get-ScheduledTask | Where-Object {$_.TaskName -like 'ZP-*'} | "
             "ForEach-Object { $i = $_ | Get-ScheduledTaskInfo; "
             "[pscustomobject]@{TaskName=$_.TaskName; State=$_.State; LastRunTime=$i.LastRunTime} } | "
             "ConvertTo-Json"],
            capture_output=True, text=True, timeout=90)
        tasks = json.loads(out.stdout) if out.stdout.strip() else []
        if isinstance(tasks, dict):
            tasks = [tasks]
    except Exception as e:
        print(f"[watchdog] 卡死检测不可用 ({e}), 跳过 (不作判据)")
        return []
    alerts = []
    for t in tasks:
        name = t.get("TaskName", "")
        state = t.get("State")  # JSON 枚举: 3=Ready, 4=Running (部分环境回字符串)
        running = state == 4 or str(state).lower() == "running"
        if not running or name == "ZP-cron-watchdog":
            continue
        # 实例年龄护栏: LastRunTime 即当前 Running 实例的启动时间
        age_min = None
        lrt = t.get("LastRunTime")
        if lrt:
            try:
                started = datetime.datetime.fromisoformat(str(lrt))
                if started.tzinfo is None:
                    started = started.replace(tzinfo=datetime.datetime.now().astimezone().tzinfo)
                age_min = (datetime.datetime.now(started.tzinfo) - started).total_seconds() / 60.0
            except Exception:
                age_min = None
        if age_min is not None and age_min < STUCK_MIN_AGE_MINUTES:
            alerts.append(
                f"- **车道任务运行中 (观察, 不处置)**: `{name}` Running 实例年龄 "
                f"{age_min:.0f} min < {STUCK_MIN_AGE_MINUTES} min 护栏 -> 合法运行窗口内, 不 /end; "
                f"下次审计再入护栏才处置")
            continue
        end = subprocess.run(["schtasks", "/end", "/tn", f"\\{name}"],
                             capture_output=True, text=True, timeout=60)
        ok = end.returncode == 0
        age_txt = f"{age_min:.0f} min" if age_min is not None else "未知年龄"
        alerts.append(
            f"- **车道任务卡死已处置**: `{name}` 残留 Running 实例 (年龄 {age_txt} >= {STUCK_MIN_AGE_MINUTES} min 护栏; "
            f"IgnoreNew 策略下后续触发全部被拒, 0x800710E0, 10-10~10-12 四条车道断跑根因) -> "
            f"schtasks /end {'✅ 成功' if ok else '❌ 失败(需管理员)'}; "
            f"根因排查: `.hermes/logs/cron-{name}.log` 尾部 + 残留 node/dsh 进程树")
    if not alerts:
        print("[watchdog] 车道任务实例状态: 全部 Ready (无卡死)")
    return alerts


def check_external_deps():
    """第五方对账: 外部依赖健康 (K3 2026-11-26 批准增强包 WD1)
    GSC API 命脈 = 本机代理 127.0.0.1:7890 (FlClash 常驻服务, 开机自启已验证);
    fetch_gsc_data.py 经 GSC_PROXY 走该端口, 断开 = daily 车道 D1 自动拉取必降级。
    本地 socket 连接是确定性判据 (与线上探测的"网络异常不告警"原则不同):
    连不上 = 代理进程死了, 直接告警 ATTENTION。"""
    import socket
    alerts = []
    try:
        with socket.create_connection(("127.0.0.1", 7890), timeout=3):
            pass
        print("[watchdog] 第五方对账: 代理 7890 存活 (GSC API 通路 OK)")
    except OSError as e:
        alerts.append(f"- **外部依赖失联 (ATTENTION)**: GSC API 代理 127.0.0.1:7890 不可连 ({e}) -> "
                      f"daily 车道 D1 自动拉取将降级用旧批; 处置: 确认 FlClash 服务进程 "
                      f"(数据目录 %APPDATA%\\\\com.flclash\\\\speclash) 是否存活, 重启后 "
                      f"`GSC_PROXY=http://127.0.0.1:7890 python scripts/fetch_gsc_data.py --days 28 --dimensions query --dry-run` 复验")
    return alerts


def check_dsh_leg(status):
    """DSH 触发腿对账 (2026-12-13 P1-008)。

    lane-status 已把 DSH store 读成第一等触发层 (trigger_layers.dsh) 并给出每条车道
    dsh 段与 bus_gaps。这里只把「DSH 今天真的投递了, 但总线上没有今天的行」翻译成告警 ——
    这正是 12-10…12-12 的诊断盲区: 报告存在被当成轮次成功, 或反过来被判成 MISSING。
    """
    alerts = []
    layers = (status or {}).get("trigger_layers") or {}
    dsh = layers.get("dsh") or {}
    print(f"[watchdog] 触发层: DSH={dsh.get('status')} active_lanes={dsh.get('active_lanes')} "
          f"| Windows={layers.get('windows', {}).get('status')}")
    if dsh.get("status") not in ("OK", None):
        alerts.append(f"- **DSH 触发层不可读**: status={dsh.get('status')} file={dsh.get('file')} "
                      f"note={dsh.get('note')} -> 触发层真伪无法判定, 需人工确认 DSH store 是否被移动/加密")
    today = time.strftime("%Y-%m-%d")
    for lane in (status or {}).get("lanes", []):
        d = lane.get("dsh") or {}
        task = lane.get("task")
        if not d or d.get("status") != "active":
            continue
        if d.get("last_delivered_at_utc"):
            try:
                delivered_day = datetime.datetime.fromisoformat(
                    d["last_delivered_at_utc"].replace("Z", "+00:00")).astimezone().strftime("%Y-%m-%d")
            except ValueError:
                delivered_day = None
            if delivered_day == today and not any(g == today for g in (lane.get("bus_gaps") or [])):
                day_rows = [x for x in (lane.get("days") or []) if x.get("day") == today]
                has_bus = bool(day_rows and day_rows[-1].get("status") not in ("PENDING", "MISSING"))
                if not has_bus:
                    alerts.append(f"- **DSH 今日已投递但总线无行**: `{task}` delivered "
                                  f"{d.get('last_delivered_at_utc')} (delay {d.get('last_delay_minutes')} min) "
                                  f"-> 车道必须跑 `python scripts/dsh-lane-bus.py start/finish`; "
                                  f"报告存在不等于证据链完整")
        delay = d.get("last_delay_minutes")
        if isinstance(delay, int) and delay >= 30:
            alerts.append(f"- **DSH 投递延迟**: `{task}` 晚 {delay} min "
                          f"(scheduled {d.get('last_scheduled_at_utc')}, delivered {d.get('last_delivered_at_utc')}) "
                          f"-> 只记录延迟事实, 不得用当日有报告掩盖")
    return alerts


def write_exec_line(status_txt, detail):
    rep = os.path.join(LOGS, "cron-execution-report.md")
    ts = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    line = (f"| {ts} | ZP-cron-watchdog | {status_txt} | `cron-watchdog-alerts.md` (告警时才写) | "
            f"{detail} | — |\n")
    try:
        if not os.path.exists(rep):
            header = ("# Cron 执行报告总览\n\n"
                      "> 每次 lane / watchdog 运行后自动追加一条。"
                      "机器可读版: `lane-runs.jsonl` + `lane-status.json` (scripts/lane-status.mjs)。\n\n"
                      "| 时间 | 任务 | 结果 | 报告路径 | 详情/产物 | push 状态 |\n"
                      "|------|------|------|----------|----------|-----------|\n")
            with open(rep, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(header + line)
        else:
            with open(rep, "a", encoding="utf-8", newline="\n") as fh:
                fh.write(line)
        print(f"[watchdog] 执行报告已追加: {rep}")
    except OSError as e:
        print(f"[watchdog] 执行报告写入失败: {e}", file=sys.stderr)


def main():
    now = time.time()
    print("== 车道对账看门狗 (v2 四方对账: 调度器/总线/日志/当日报告, K3 2026-09-19) ==")
    alerts = []

    status, err = run_lane_status()
    if status is None:
        print(f"[watchdog] 对账器不可用 -> {err}", file=sys.stderr)
        print("  兜底 mtime 视图 (不作判据):")
        for r in fallback_mtime_rows():
            print(r)
        alerts.append(f"- **对账器不可用**: {err} -> 本日无法机器判定车道结果, 需人工检查 "
                      f"`scripts/lane-status.mjs` 是否可执行 (node 缺失?)")

    detail = "—"
    if status:
        lanes = status.get("lanes", [])
        rows = []
        for l in lanes:
            last = (l.get("days") or [None])[-1]
            v = last.get("status") if last else "UNKNOWN"
            rep = (last or {}).get("report")
            # 四类必须分开显示: OK / PARTIAL / BUS_PARTIAL (交付真实但证据链断) / FAIL
            tag = {"OK": "OK", "NO_OP": "NO_OP", "PARTIAL": "PARTIAL",
                   "CONTENT_DELIVERED_BUT_BUS_PARTIAL": "BUS_PARTIAL",
                   "PENDING": "PEND", "RUNNING": "RUN", "MISSING": "MISSING"}.get(v, "FAIL")
            rows.append(f"  [{tag:<11}] {l.get('task')}: "
                        f"{last.get('day') if last else '-'} {v} "
                        f"report={os.path.basename(rep) if rep else 'NONE'}")
        for r in rows:
            print(r)
        print(f"  总线记录 {status.get('bus_records')} 条 · 窗口 {status.get('window_days')} 天 · "
              f"verdict={status.get('verdict')}")
        detail = " | ".join(
            f"{(l.get('days') or [{}])[-1].get('status', 'UNKNOWN')} {l.get('task')}" for l in lanes
        ) or "—"
        for p in status.get("problems", []):
            alerts.append(f"- **车道结果异常**: {p} -> 见 `.hermes/logs/lane-status.md` 逐 lane 明细")
        alerts.extend(check_dsh_leg(status))

        board, board_err = run_coordination_board()
        if board_err:
            alerts.append(f"- **协同板构建失败**: {board_err} -> 所有车道必须保持阻断/NO_OP, 不得退回独立执行")
            print(f"[watchdog] {board_err}", file=sys.stderr)
        else:
            ready = sum(len(rows) for rows in board.get("lane_assignments", {}).values())
            print(f"[watchdog] 协同板已刷新: {len(board.get('tasks', []))} tasks / {ready} READY assignments")

    lock_alert = check_stale_lock()
    if lock_alert:
        alerts.append(lock_alert)
        print(lock_alert)

    alerts.extend(check_live_seo_assertions())
    alerts.extend(check_stuck_lane_tasks())
    alerts.extend(check_external_deps())

    status_txt = "✅ 通过" if not alerts else f"⚠️ {len(alerts)} 条告警"
    write_exec_line(status_txt, detail)

    if not alerts:
        print("\n[PASS] 四方对账无异常 (无 MISSING/FAILED/BLOCKED/STALE, 无锁残留)")
        return 0

    os.makedirs(LOGS, exist_ok=True)
    ts = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    today = ts[:10]
    # 去重 v4 (2026-10-29, k3-review F6'/D6 修复): 按「日历日」去重 — 仅当最近一个告警
    # section 属于**今天**时才去重; 上一轮告警若来自更早的日期, 今日全部重新可见。
    # 旧实现全文件去重: 10-07 已记录的 0x800710E0 文本被永久静默, 持续未决的调度故障
    # (weekly/blog/monthly) 每日不可见 (10-29 只报 1 条漏 3 条)。
    # v3 曾按「最近 section」去重: 今天 19:10 报了 3 条后, 明早 06:43 又会被昨天 section
    # 静默 → 只新鲜一天。v4 改为按日历日: 活跃问题**每一天**至少可见一次, 修复后自动消失。
    prev_last_section = ""
    prev_section_day = ""
    try:
        with open(ALERT, "r", encoding="utf-8") as fh:
            prev = fh.read()
        # 取最后一个 "## <YYYY-MM-DD> ..." section 及其日期
        idx = prev.rfind("\n## ")
        if idx >= 0:
            prev_last_section = prev[idx:]
            m = __import__("re").match(r"\n## (\d{4}-\d{2}-\d{2})", prev_last_section)
            if m:
                prev_section_day = m.group(1)
    except OSError:
        pass
    fresh = alerts if prev_section_day != today else [a for a in alerts if a not in prev_last_section]
    if not fresh:
        print("\n[PASS] 告警均为今日已记录项 (当日 section 内无新增), 文件未追加")
        return 0
    with open(ALERT, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(f"\n## {ts} 车道对账告警\n\n")
        fh.write("\n".join(fresh) + "\n")
    print(f"\n[FAIL] {len(fresh)} 条新告警 -> 已追加 {ALERT}")
    for a in fresh:
        print("  " + a)
    return 1


if __name__ == "__main__":
    sys.exit(main())
