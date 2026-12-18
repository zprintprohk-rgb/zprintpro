# 定时任务状态 (lane-status)

> 生成: 2026-12-18 12:06 · 触发层: Windows Task Scheduler `\ZP-*` → `.hermes/cron-run/*.cmd` → `dsh --profile headless`
> 结构记录来源: `.hermes/logs/lane-runs.jsonl` (188 条真实记录, 逐步接入中) · 兜底证据: wrapper 原始日志 `.hermes/logs/cron-ZP-*.log`
> SSoT: `docs/2026-09-19-scheduler-source-of-truth-and-results-bus.md`
> **verdict: ATTENTION** — ZP-daily-content 2026-12-12 -> CONTENT_DELIVERED_BUT_BUS_PARTIAL (交付真实但缺 run-context/锁/lane-runs; 1 天窗口内缺口) ; ZP-blog-deepfix 2026-12-12 -> CONTENT_DELIVERED_BUT_BUS_PARTIAL (交付真实但缺 run-context/锁/lane-runs; 1 天窗口内缺口) ; ZP-k3-review 2026-12-18 -> PARTIAL ; ZP-k3-review 2026-12-14 -> CONTENT_DELIVERED_BUT_BUS_PARTIAL (交付真实但缺 run-context/锁/lane-runs; 3 天窗口内缺口)

| lane | 触发 | 近 7 天逐日 verdict | state | 最近报告 | 调度器 LastRun / Result / Next | 证据日志 |
|------|------|----------------------|-------|----------|-------------------------------|----------|
| ZP-daily-content | DAILY 18:17 | 12-12:CONTENT_DELIVERED_BUT_BUS_PARTIAL 12-13:BLOCKED 12-14:PARTIAL 12-15:PARTIAL 12-16:PARTIAL 12-17:PARTIAL 12-18:PENDING | pending | `2026-12-17-ZP-daily-content.md` (2026-12-17) | n/a | `.hermes/logs/cron-ZP-daily-content.log` |
| ZP-weekly-meta | WEEKLY FRI 19:23 | 12-18:PENDING | pending | `2026-12-11-ZP-weekly-meta.md` (2026-12-11) | n/a | `.hermes/logs/cron-ZP-weekly-meta.log` |
| ZP-blog-deepfix | WEEKLY SAT 20:17 | 12-12:CONTENT_DELIVERED_BUT_BUS_PARTIAL | completed | `2026-12-12-ZP-blog-deepfix.md` (2026-12-12) | n/a | `.hermes/logs/cron-ZP-blog-deepfix.log` |
| ZP-k3-review | DAILY 12:05 | 12-12:CONTENT_DELIVERED_BUT_BUS_PARTIAL 12-13:CONTENT_DELIVERED_BUT_BUS_PARTIAL 12-14:CONTENT_DELIVERED_BUT_BUS_PARTIAL 12-15:PARTIAL 12-16:PARTIAL 12-17:PARTIAL 12-18:PARTIAL | completed | `2026-12-18-ZP-k3-review.md` (2026-12-18) | n/a | `.hermes/logs/cron-ZP-k3-review.log` |

## 恢复分类 (recovery_plan — 下一步该干什么)

| lane | state | 动作 | 原因 | 证据/命令 | 建议重试 |
|------|-------|------|------|-----------|----------|
| ZP-blog-deepfix | completed | `modify_payload` | DSH 已交付 (或当日报告存在) 但缺 run-context/锁/lane-runs 行; 下一轮先接回 dsh-lane-bus.py start/finish, 再谈内容扩产 | `python scripts/dsh-lane-bus.py status --lane=ZP-blog-deepfix` | 需人处理 |
| ZP-k3-review | completed | `modify_payload` | PARTIAL 已有真实交付, 不是空转; 下轮只处理报告 NEXT 与缺失外部输入, 禁止重做 DELIVERED | `.hermes/logs/run-context-ZP-k3-review.json` | 需人处理 |

> 动作含义: `retry`=瞬时/外部原因下轮重跑 ; `modify_payload`=先改入参/prompt 再跑 ; `request_human`=需 K3 动作(附一条可粘贴命令) ; `abort`=设计缺陷/红线, 停手撞墙。

## 警告 (warnings)

- DUPLICATE_IDEMPOTENCY_KEY e5038594dc97fb9f: ZP-blog-deepfix-20261010T001710 与 ZP-blog-deepfix-20261010T004733 同日同目标重复处理
- DUPLICATE_IDEMPOTENCY_KEY eeab665ac84424ea: ZP-gsc-feedback-20261028T194739-35600 与 ZP-gsc-feedback-20261028T201821-36460 同日同目标重复处理
- DUPLICATE_IDEMPOTENCY_KEY 0453ab66a64d9edd: ZP-gsc-feedback-20261029T012114-harness 与 ZP-gsc-feedback-20261029T202003-11152 同日同目标重复处理
- DUPLICATE_IDEMPOTENCY_KEY 2d920c1eb06bb1a1: ZP-weekly-meta-20261030T071010-32596 与 ZP-weekly-meta-20261030T205755-32592 同日同目标重复处理

## 逐 lane 明细 (最近一次应触发日)

### ZP-daily-content — 2026-12-18 `PENDING`

- 期望触发: 18:17
- run 记录: {"run_id":"ZP-daily-content-20261217T184956-27288","lane":"ZP-daily-content","trigger":"dsh","fired_at":"2026-12-17 18:17:06","ended_at":"2026-12-17 18:49:56","idempotency_key":"5cb1183342b108f3","key_consumed":true,"dsh_exit":null,"wrapper_exit":null,"verdict":"PARTIAL","state":"completed","blocked_reason":"","guard":{"ok":true},"report":".hermes/logs/2026-12-17-ZP-daily-content.md","report_auto_generated":false,"files":[],"pushed":false,"head":"","source":"dsh-lane-bus.py","note":"","delivered_summary":"","host_finalize":"DEFERRED_TO_SESSION_SAFE_PUSH"}
- wrapper 最近一次: start=2026-12-09 18:17:02 end=0 dsh_exit=0 guardBlocked=false runsTotal=57
- 当天报告: **缺失**（空转/零产出的判据）
- 调度器: LastRun=n/a Result=n/a State=n/a

### ZP-weekly-meta — 2026-12-18 `PENDING`

- 期望触发: 19:23
- run 记录: {"run_id":"ZP-weekly-meta-20261127T193209-1272","lane":"ZP-weekly-meta","trigger":"schtasks","fired_at":"2026-11-27 19:32:09","ended_at":"2026-11-27 19:32:09","idempotency_key":"5d9d752c5405e3f0","key_consumed":true,"dsh_exit":0,"wrapper_exit":0,"verdict":"PARTIAL","state":"completed","blocked_reason":"","guard":{"ok":true},"report":".hermes/logs/2026-11-27-ZP-weekly-meta.md","report_auto_generated":false,"files":[],"pushed":true,"head":"a9f7c72d","source":"lane-git-commit.py"}
- wrapper 最近一次: start=2026-11-27 19:23:00 end=0 dsh_exit=0 guardBlocked=false runsTotal=6
- 当天报告: **缺失**（空转/零产出的判据）
- 调度器: LastRun=n/a Result=n/a State=n/a

### ZP-blog-deepfix — 2026-12-12 `CONTENT_DELIVERED_BUT_BUS_PARTIAL`

- 期望触发: 20:17
- run 记录: {"run_id":"ZP-blog-deepfix-20261128T202258-24640","lane":"ZP-blog-deepfix","trigger":"schtasks","fired_at":"2026-11-28 20:22:58","ended_at":"2026-11-28 20:22:58","idempotency_key":"0dc9395a11ff8ab7","key_consumed":true,"dsh_exit":0,"wrapper_exit":0,"verdict":"PARTIAL","state":"completed","blocked_reason":"","guard":{"ok":true},"report":".hermes/logs/2026-11-28-ZP-blog-deepfix.md","report_auto_generated":false,"files":["src/data/blog-data/en.json","src/data/blog-data/ja.json","src/data/blog-data/zh-hk.json"],"pushed":true,"head":"ef51b830","source":"lane-git-commit.py"}
- wrapper 最近一次: start=2026-11-28 20:17:00 end=0 dsh_exit=0 guardBlocked=false runsTotal=6
- 当天报告: `2026-12-12-ZP-blog-deepfix.md`
- 调度器: LastRun=n/a Result=n/a State=n/a
- notes: report 2026-12-12-ZP-blog-deepfix.md exists but no run-context/lock/lane-runs row for this trigger (DSH leg unbounded)

### ZP-k3-review — 2026-12-18 `PARTIAL`

- 期望触发: 12:05
- run 记录: {"run_id":"ZP-k3-review-20261218T120648-28256","lane":"ZP-k3-review","trigger":"dsh","fired_at":"2026-12-18 12:06:01","ended_at":"2026-12-18 12:06:48","idempotency_key":"95cbd212f9792e34","key_consumed":true,"dsh_exit":null,"wrapper_exit":null,"verdict":"PARTIAL","state":"completed","blocked_reason":"","guard":{"ok":true},"report":".hermes/logs/2026-12-18-ZP-k3-review.md","report_auto_generated":false,"files":[],"pushed":false,"head":"","source":"dsh-lane-bus.py","note":"","delivered_summary":"","host_finalize":"DEFERRED_TO_SESSION_SAFE_PUSH"}
- wrapper 最近一次: start=2026-12-09 12:05:02 end=0 dsh_exit=0 guardBlocked=false runsTotal=28
- 当天报告: `2026-12-18-ZP-k3-review.md`
- 调度器: LastRun=n/a Result=n/a State=n/a

## 待 K3 管理员清理的遗留任务

- `\ZprintPro-CronWatchdog-2125` (21:25) — reads autoclaw jobs.json indices 5..9 (historical one-shot jobs, not the ZP lanes) -> PASS/FAIL meaningless; superseded by ZP-cron-watchdog
- `\ZP-gsc-feedback` (20:13) — 2026-11-23 consolidation: GSC feedback merged into ZP-daily-content (harness-daily-growth-20261120.md step 1); delete after S4U rollout, XML backup first
- `\ZP-monthly-matrix` (12:13) — 2026-11-23 consolidation: monthly review merged into ZP-weekly-meta on the first Friday of each month; delete after S4U rollout, XML backup first

执行: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\remove-legacy-cron-tasks.ps1` (需管理员; 非提升会话实测无法 delete)

## verdict 定义

| verdict | 含义 |
|---------|------|
| OK | 跑过且产出「文件名日期 == 目标日」的完整真实报告 |
| PARTIAL | 已完成且有真实交付, 但 NEXT/外部输入仍需跟进; completed + ATTENTION, 不重做 DELIVERED |
| NO_OP | 四字段证据完整的合法无变更退出; completed, 不重试、不算异常 |
| MISSING | 触发点已过 45min 仍无 wrapper 日志 / 无总线记录 |
| FAILED | dsh exit != 0 |
| BLOCKED | 前置检查拒绝执行 |
| STALE | 跑过但无当日报告 (空转零产出) 或 guard 拦下 src commit |
| PENDING | 触发点未到 / 宽限期内 |
