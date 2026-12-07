# 2026-12-06 ZP-cron-watchdog — 五车道四方对账：到期窗口 0 个 wrapper run；daily 20:50 preflight 被进程 env 挡住（wrapper_exit=10）后由会话补出 BLOCKED 报告 + GSC 12-06 复算；k3 连续第 3 次 BLOCKED；blog 补投真实交付但 49fe8ccc 未 push

VERDICT: PARTIAL（本看门狗轮）。五车道逐条 = ZP-daily-content **BLOCKED**（20:50:45 preflight `wrapper_exit=10`、dsh 未调用、10 项 3 红；同轮 20:53 由该会话补出 27,418 B BLOCKED 报告 + GSC 12-06 复算，零 src）· ZP-weekly-meta **MISSING**（12-04 自然轮仍缺，carry-over，下窗 12-11）· ZP-blog-deepfix **MISSING**（12-05 20:17 自然轮 0；12-06 09:14 补投已真实交付 en 文并 push `48664710`，报告 PARTIAL）· ZP-k3-review **BLOCKED**（连续第 3 次；12-06 12:26 补投落 BLOCKED 报告）· ZP-cron-watchdog **PARTIAL**（Windows 18:07 脚本轮 0 run；本轮为 DSH 18:07 到期、20:48 补投）。判定不采「wrapper exit=0」「文件 mtime」「自我播报」单独为证。

CONSUMED: `AGENTS.md` §0.35（调度 SSoT / 结果总线 / 判据铁律）| `.hermes/cron-lanes.json` @ 20:48（4 lane + watchdog；working 18:17/19:23/20:17/12:05/18:07）| `.hermes/logs/lane-runs.jsonl` @ 20:56（**171 条**：12-06 新增 1 条 `ZP-daily-content-20261206T205052` BLOCKED / `wrapper_exit=10` / `dsh_exit=null`；12-03 / 12-04 仍 0）| `.hermes/logs/lane-status.json` + `.md` @ **2026-12-06T12:50:52.280Z（20:50:52 被 preflight 内的 `lane-status.mjs` 自动刷新：bus 170、ATTENTION、problems 4、四条 lane 的 `scheduler` 腿变空）** | `run-context-ZP-{daily-content,weekly-meta,blog-deepfix,k3-review}.json`（12-06 20:50:45 / 11-27 19:23 / 11-28 20:17 / 12-02 12:05）| `cron-ZP-{daily-content,weekly-meta,blog-deepfix,k3-review,cron-watchdog}.log`（`2026/12/06` 命中 **0/0/0/0/0**；末次 run-start 12-05 18:17:02.07 / 11-27 19:23:00.55 / 11-28 20:17:00.51 / 12-02 12:05:01.52 / 12-05 18:07:11.10）| 报告与证据：`2026-12-06-ZP-daily-content.md`（27,418 B）+ `…-evidence.json`（14,327 B）+ `gsc-2026-12-06-recount.json` + `…-money-word-layers.csv`、`2026-12-06-ZP-k3-review.md`、`2026-12-06-ZP-blog-deepfix.md`、`2026-12-04-ZP-weekly-meta.md`、`2026-12-05-ZP-daily-content.md` + `…-reminder-addendum.md`、`2026-12-05-ZP-cron-watchdog.md` | `重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md` §12（L409-431）| DSH `schedule_list` 5 条（`scheduledAt`/`lastDelivery`）| `GSC数据/`（**2026-12-06 的 21 份 XLSX，导出 14:03–14:22**）| `.hermes/locks/`（空）+ `SESSION_LOCK.md` 顶部 | `ZP-cron-watchdog-state.json` v5 | `git rev-parse HEAD / origin/main`、`git status --porcelain`、`git rev-list --left-right --count`、`git diff -- .hermes/logs/lane-status.json`

DELIVERED: `.hermes/logs/2026-12-06-ZP-cron-watchdog.md`（本文件）· `.hermes/logs/2026-12-06-ZP-cron-watchdog-facts.json`（lane-status 刷新/复核所需机器事实：五车道四腿 + 双触发层投递 + GSC 供给 + git + 锁 + 已观测到的刷新降级）· `.hermes/logs/ZP-cron-watchdog-state.json` **v6**（recurrence / last_seen / next_check / evidence / result 回写；关闭 QUOTA 单与 transient MISSING，新增 daily preflight BLOCKED、blog MISSING、本地未推产物、无锁写 src、lane-status 刷新降级）· `.hermes/logs/cron-watchdog-alerts.md` 追加 2026-12-06 段（含 20:5x 更正）。**零 `src/`、零 commit、零 push，未改写共享 `lane-runs.jsonl` / `coordination-board.json` / 他人报告；`lane-status.*` 的改动来自 preflight 自动刷新，非本会话手改。**

NEXT: ①（K3-admin，P0）用**任务身份**做一次受控 smoke test，判定 20:50 的 `DEEPSEEK_API_KEY absent` 是「DSH 会话拉起 preflight 时的进程 env 没传递」还是「S4U 任务环境真的丢 key」——daily 车道本轮报告称 Machine 域 key 在位（len 35），若属实则是 env 传递问题，不是重贴 key；②（K3-admin，P0，第 2 次）裁决触发层二选一：保留 Windows 则给 k3/weekly 设 `StartWhenAvailable=true` 并修 `0x800710E0`；切 DSH 则 5 条 Windows 任务 `Disable-ScheduledTask`（**不删除**）并让补投轮写 `run-context`/锁/bus；③（K3/ops）**GSC 12-06 档已到位（21 份，14:03–14:22，晚于 k3 12:28 的报告）**，12-07 k3 可直接用 12-06 档重算 28d/四窗/带钱词；12-01–12-05 仍缺，按需补；④（K3-admin/host，P0 第 6 次）补 `scripts/lane-git-commit.py` 9 条 `ALLOWED_PATHS`；⑤（blog lane / 下个 ≥30min push 窗）推本地 `49fe8ccc` + 未跟踪的 `2026-12-06-ZP-k3-review.md`、`independent-verify-2026-12-06.json`、daily 12-06 三件；⑥（**新增，P1，lane-status.mjs owner**）修刷新器：调度器腿读取失败**不得写空腿**、报告选择**不得**让 `-reminder-addendum` 覆盖主报告、preflight-only 行应判 `BLOCKED` 而非 `MISSING`；⑦（K3-admin）把 watchdog 后移到 daily 收尾之后（本车不新建任务）。

数据来源: 结果总线 = `.hermes/logs/lane-runs.jsonl`（171 条；12-06 唯一一条 = `ZP-daily-content-20261206T205052`，`fired_at 2026-12-06 20:50:45`，`trigger=schtasks`，`phase=preflight`，`wrapper_exit=10`，`dsh_exit=null`，`key_consumed=false`，`report_auto_generated=true`；12-03/04 仍 0）· `.hermes/logs/lane-status.json`（generated `2026-12-06T12:50:52.280Z`，bus 170，ATTENTION，problems 4，**scheduler 腿空**；与 HEAD 版 diff 418 插入 / 199 删除）· `.hermes/logs/run-context-ZP-daily-content.json`（`generated_at 2026-12-06 20:50:45`，`preflight.verdict=blocked`，`blocked_reason=DEEPSEEK_API_KEY absent…`）。运行面 = 五份 wrapper 日志逐份 grep `2026/12/06` = 0（daily 9.08 MB @12-05 18:21:28；k3 3,494,686 B @12-02 12:05:16；blog 1,475,872 B @11-28 20:22:58；weekly 1,448,417 B @11-27 19:32:09；watchdog 50,863 B @12-05 18:07:35）→ **20:50 那次没有 `run start`/`run end`，是绕过 wrapper 的一次 preflight 调用**。触发层 = `lane-status` 12-05 18:07 快照（daily/weekly/k3 `Result=2147946720`；blog `0`；watchdog `Running/267009`）+ 本会话 `Get-ScheduledTask` **拒绝访问**（HRESULT `0x80041003`）、`schtasks /query` exit 1 → 调度器腿只作快照引用，**不作 12-06 实时证据**。DSH 层 = `schedule_list` 5 条（k3 `04:05Z→04:26:32Z`；watchdog `10:07Z→12:48:09Z`；daily `10:17Z→12:48:11Z`；weekly `12-04 11:23Z→11:47:05Z`；blog `12-05 12:17Z→12-06 01:14:56Z`）。GSC 供给 = `GSC数据/` 实查（12-06 共 21 份 XLSX：24h/7d/28d 三站汇总 + 美/日/港 × 24h/7d/28d × 关键词/网页；导出 14:03–14:22；12-01–12-05 无导出）。报告 = 12-06 daily（27,418 B @20:53:25，BLOCKED，五字段齐）、12-06 k3（18,751 B @12:28:45，BLOCKED，五字段齐，**未跟踪**）、12-06 blog（18,586 B @09:45:53，PARTIAL，随 `49fe8ccc` 本地）、12-04 weekly（40,300 B @19:56:13，PARTIAL）、12-05 daily（25,444 B @18:20:41，PARTIAL）+ addendum（13,511 B @18:42:25，NO_OP/ALREADY_DONE）。git = `HEAD 49fe8ccc`、`origin/main 48664710`、**ahead 1（49fe8ccc 未推）**、`git status --porcelain -- src/` = 0 行、dirty 109 行（untracked 93）。锁 = `.hermes/locks/` 空、`SESSION_LOCK.md` 顶部「✅ 已釋放 2026-11-30 03:35」。**无估算、无补造数字；未做线上探针（非看门狗职责）；未把「有 Next 时间」当「已运行」，未把补投当自然轮，未把 AUTO-FILL 当交付。**

---

## §0 一句话结论（9 条）

1. **到期窗口 0 个 wrapper run**：k3 12:05、daily 18:17、watchdog 18:07 三个到期点，`cron-ZP-*.log` 对 `2026/12/06` 命中全部为 0，无 `run start` / `dsh exit` / `run end`；12-06 唯一的总线行来自 20:50 那次 **preflight-only** 调用。
2. **20:50:45 daily 被 preflight 拦下（P0）**：10 项检查 7 过 3 红 —— `dsh_credential_environment`（**DEEPSEEK_API_KEY absent from scheduled process environment**）、`dsh_effective_provider_model`（`dsh --dump-config` exit 1，无 key 的连带失败）、`lock_acquired`（前置未过不抢锁）→ **不调用 dsh**，`wrapper_exit=10`，先落 AUTO-FILL（1,169 B），随后被该会话 20:53:25 的正式报告（27,418 B，BLOCKED）覆盖。
3. **这次 preflight 顺手刷新了 `lane-status`，把调度器腿刷没了（P1）**：20:50:52 的 `lane-status.json`（bus 170，problems 4）四条 lane 的 `scheduler` 全为空（非提升进程读不到 `Get-ScheduledTask`），同时 **12-05 daily 从 PARTIAL 被改判 NO_OP**（报告选择落到 `…-reminder-addendum.md`），**12-06 daily 判 MISSING**——而 20:53 已经有一份 27 KB 的正式报告。这是一次**证据降级**，恢复与修法见 §7。
4. **daily 12-06 = BLOCKED（不是 MISSING、不是 PARTIAL）**：有总线行、有 `run-context`、有报告（27,418 B，五字段齐）、有真实证据交付（`gsc-2026-12-06-recount.json`、95 词分层 CSV、evidence JSON），但 **dsh 未调用、零 src、自然轮缺失**。车道自判 BLOCKED 是对的（不把「有证据交付」包装成正常轮）；本看门狗采纳该判定。
5. **k3 连续第 3 次 BLOCKED（12-04 / 12-05 / 12-06）**：12-06 12:05 无 wrapper / 无 bus；12:26:32 补投 → 12:28:45 报告（BLOCKED：B1 任务 `0x800710E0` 拒绝 / B2 GSC 无新档 / B3 白名单 9 条）。**注意 B2 在 12:28 之后已被事实改写**：GSC 的 12-06 三窗 + 关键词/网页已导出 21 份（14:03–14:22），12-07 起 28d 判决有 data day 可用。
6. **weekly 12-04 自然轮仍缺**：19:23 无 wrapper / 无 bus；19:47 补投、19:56 落报告（PARTIAL，28d 全 HOLD）。下窗 12-11 19:23；今日非到期日，不改判、不加计数。
7. **blog 12-05 20:17 自然轮缺，但补投做出了真实交付**：12-06 09:14:56 投递（延迟 12h57m56s）、09:21 commit `48664710`（en `catalog-printing-china-supplier-guide` 13,911→23,965 字元）、09:45 报告 + `49fe8ccc`（报告/ledger/queue）。**`48664710` 已到 origin；`49fe8ccc` 仍本地（ahead 1）**。
8. **调度器判据被污染且被误读**：`2147946720` = `0x800710E0` = **ERROR_REQUEST_REFUSED（4320，「操作员或管理员拒绝了请求」）**；12-05 看门狗与 state v5 写作 `0x800700A0`（=2147942560，ERROR_BAD_ARGUMENTS）是**换算错误**，本轮更正（`net helpmsg 4320` 实测）。
9. **锁干净，但 12-06 有一次 src 写入无锁无声明**：`.hermes/locks/lane.lock` 不存在（全程 4 次查），`SESSION_LOCK.md` 最新条目仍是 11-30 03:35 已释放；而 blog 补投 09:21 直接写了 `src/data/blog-data/en.json` + `blog-posts.ts` → 登记 P2，只说事实不追责。

---

## §1 五车道四方对账（A）

> 四方 = ① 调度器 `LastRun/LastResult/Next` ② wrapper `run start` / `dsh exit` / `run end exit` ③ `lane-runs.jsonl` 该车道当期记录 ④ 当期报告是否存在且首段含 `VERDICT / CONSUMED / DELIVERED / NEXT`。
> **① 注**：本会话 non-elevated（`whoami`=`jerome\administrator`，`IsInRole(Administrator)`=False），`Get-ScheduledTask` 返回「拒绝访问」`0x80041003`，`schtasks /query` exit 1。故 ① 只能引用 **12-05 18:07 快照**，标注「快照 · 不可实时核」；20:50 的自动刷新已把这份快照从 `lane-status.json` 里抹掉（§7）。

| 车道 | ① 调度器（12-05 18:07 快照） | ② wrapper 日志（12-06 命中） | ③ lane-runs（12-06） | ④ 报告 | 判定 |
|---|---|---|---|---|---|
| **ZP-daily-content**（每日 18:17） | Last `2026-12-04 19:53:03` / Result **2147946720** / Next `2026-12-05 18:17` | **0**；末次 `12/05 18:17:02.07 → dsh 0 → 18:21:28.69 exit=0`；**20:50:45 有 preflight 调用但无 run-start** | **1 条**：`…20261206T205052` **BLOCKED** / `wrapper_exit=10` / `dsh_exit=null` / `key_consumed=false` / `report_auto_generated=true` | `2026-12-06-ZP-daily-content.md` **27,418 B @20:53:25 BLOCKED**（五字段齐）+ evidence JSON 14,327 B + `gsc-2026-12-06-recount.json` + 95 词分层 CSV | **BLOCKED**（preflight 3 红；真实证据交付但零 src、自然轮缺失） |
| **ZP-weekly-meta**（周五 19:23） | Last `2026-12-04 19:53:03` / Result **2147946720** / Next `2026-12-11 19:23` | **0**；末次 `11/27 19:23:00.55 → 19:32:09.30 exit=0`；**12-04 无 run-start** | **0 条**（12-03/04/05/06 全无） | `2026-12-04-ZP-weekly-meta.md` 40,300 B @19:56:13 PARTIAL（补投，非自然轮） | **MISSING**（12-04 自然轮，carry-over） |
| **ZP-blog-deepfix**（周六 20:17） | Last `2026-11-28 20:17:00` / Result **0** / Next `2026-12-05 20:17` | **0**；末次 `11/28 20:17:00.51 → 20:22:58.52 exit=0`；**12-05/06 无 run-start** | **0 条** | `2026-12-06-ZP-blog-deepfix.md` 18,586 B @09:45:53 PARTIAL（补投 09:14:56，延迟 12h57m56s）+ live-evidence JSON | **MISSING**（自然轮）；补投交付=真实（`48664710` 已 push） |
| **ZP-k3-review**（每日 12:05） | Last `2026-12-05 15:57:03` / Result **2147946720** / Next `2026-12-06 12:05` | **0**；末次 `12/02 12:05:01.52 → dsh QUOTA → 12:05:16.31 exit=1` | **0 条** | `2026-12-06-ZP-k3-review.md` 18,751 B @12:28:45 **BLOCKED**（补投 12:26:32，延迟 21m32s；未跟踪） | **BLOCKED**（第 3 次） |
| **ZP-cron-watchdog**（每日 18:07） | Last `2026-12-05 18:07:01` / Result **267009**（`0x41301`=Running）/ Next `2026-12-06 18:07` | **0**；末次 `12/05 18:07:11.10 → 18:07:35.38 exit=1`（5 条新告警，脚本设计语义） | 脚本型，不写 bus | 本文件 + facts JSON（本轮 DSH 补投 20:48:09，延迟 2h41m09s） | **PARTIAL** |

**判定纪律**（逐条对照 §0.35.4）：① 5 条 lane 在各自到期点都没有 `run start`；② `wrapper exit=0` 本期没有出现，所以「exit 0 = 成功」陷阱不适用，但也不能反推成功；③ 在盘的三份车道报告（k3 / blog / weekly-12-04）全部由 DSH 补投产生，按 12-05 口径**不升级为自然轮**；④ blog 是唯一有仓库交付的一条，用 commit 立证而非 mtime；⑤ daily 的 AUTO-FILL 与正式报告都**只证明「被拦 + 证据交付」**，不证明自然轮或内容上线。

**判据更正（数据诚信 §0.23）**：`2147946720` → `0x800710E0`；低字 `0x10E0`=4320，`net helpmsg 4320` = 「操作员或管理员拒绝了请求」。12-05 报告与 state 写的 `0x800700A0`（2147942560，ERROR_BAD_ARGUMENTS）**不成立**，v6 state 已改名并注明。

---

## §2 触发层实况：Windows 到期 0 run，DSH 在补（B）

| 车道 | DSH `scheduledAt`（本地） | `deliveredAt`（本地） | 延迟 | 落点 / 产物 |
|---|---|---|---|---|
| ZP-k3-review | 12-06 12:05 | 12-06 12:26:32 | 21m32s | 新会话 → 12:28:45 报告（BLOCKED） |
| ZP-cron-watchdog | 12-06 18:07 | 12-06 **20:48:09** | **2h41m09s** | 本会话 |
| ZP-daily-content | 12-06 18:17 | 12-06 **20:48:11** | **2h31m11s** | 新会话 `session-a72ca73e` → 20:50:45 preflight（blocked）→ 20:53:25 正式 BLOCKED 报告 |
| ZP-weekly-meta | 12-04 19:23 | 12-04 19:47:05 | 24m05s | 19:56 报告（12-04 PARTIAL） |
| ZP-blog-deepfix | 12-05 20:17 | **12-06 01:14:56** | **12h57m56s** | 09:21/09:45 两个 commit + 报告 |

**三条结构性事实**：
1. **双层同点**：`.hermes/cron-lanes.json` 的 4 条 lane 时刻（18:17 / FRI 19:23 / SAT 20:17 / 12:05）与 DSH 5 条 rrule 完全同点，watchdog 18:07 亦同点。两层同时「应该跑」，但只有 Windows 链路会写 `run-context` / `lane.lock` / `lane-runs.jsonl` / host commit；DSH 链路（含它拉起的 preflight）**不写 wrapper 日志**，所以「整天 wrapper 命中 0」与「实际有人干活」会并存。
2. **`trigger=schtasks` 不能单独当触发证据**：20:50 那条总线行写的是 `trigger=schtasks`，但同秒没有 wrapper `run start`，`report_auto_generated=true` —— 这个字段是 `lane-preflight.py` 的默认值，不是计划任务的证明。凡「只有 preflight 行、没有 run-start」的记录，一律按「绕过 wrapper」处理。
3. **watchdog 与 daily 的时序矛盾仍在**：watchdog 18:07 早于 daily 18:17 十分钟，天然看不到当日 daily；12-06 又在 20:48 同时补投 watchdog + daily，导致「看门狗与被执行者同时开跑」，看门狗只能给「preflight BLOCKED」而不是完整车道终判。

---

## §3 20:50 那次 preflight 的十项检查（原始读数，不加工）

```
repo_worktree_branch            OK    repo OK, branch=main
deps_tree_integrity             OK    依赖树 OK (328 个包)
dsh_executable                  OK    dsh CLI found
dsh_credential_environment      FAIL  DEEPSEEK_API_KEY absent from scheduled process environment
dsh_effective_provider_model    FAIL  dsh --dump-config exited 1; output suppressed
lock_free                       OK    无锁
prev_run_known                  OK    总线最近记录 verdict=PARTIAL @ 2026-12-05 18:21:28
lane_status_available           OK    verdict=ATTENTION problems=4; refreshed_stale=True; refresh=exit=1
coordination_board              OK    coordination board rebuilt
lock_acquired                   FAIL  前置检查未过, 未抢锁
```

**如何读这三条红**（避免把「一次会话的环境」升级成「系统全挂」）：
- `dsh_credential_environment` FAIL 只能证明**当次进程**没有 `DEEPSEEK_API_KEY`。12-05 18:17 的同一检查是 OK（preflight 10/10），所以这是**环境变化**，不是长期状态；daily 车道的 12-06 报告另称 Machine 域 key 在位（len 35）——**该说法未经本会话独立验证**，只作转引。两者放在一起，指向「进程 env 传递」而不是「key 不存在」。
- 该次调用没有 wrapper `run start`，**无法判断它是否与 S4U 计划任务同环境**；因此不能说「12-07 的 S4U 任务一定也会缺 key」。要判定必须用任务身份跑一次 smoke test（§4 证据命令）。
- `dsh_effective_provider_model` FAIL 是 `dsh --dump-config` 无 key 时的连带失败，不是第二个独立故障。
- `lock_acquired` FAIL 是 preflight 的设计结果（前置不过不抢锁），不是锁冲突。

---

## §4 recovery_plan（C：只对 FAILED/BLOCKED/STALE/MISSING 给动作，PARTIAL 只提 NEXT）

| 签名 | 车道/verdict | action | 理由 | 证据命令 | next_check |
|---|---|---|---|---|---|
| `ZP-daily-content\|BLOCKED\|10` | daily / BLOCKED | **request_human** | 凭据/env 传递属管理员动作；执行层不得自改 key/env，也不得无 key 调 dsh | `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\repair-dsh-scheduler-credential.ps1`；`schtasks /run /tn ZP-daily-content`（管理员，观察 `run start`） | 2026-12-07 18:17 |
| `ZP-k3-review\|BLOCKED` | k3 / BLOCKED | **request_human** | 自然轮连续 3 次缺失 + 任务 `0x800710E0` 拒绝 + 白名单 9 条（GSC 供给已于 14:22 到位，B2 部分解除） | `Get-ScheduledTaskInfo -TaskName ZP-k3-review`（管理员）；`schtasks /query /tn ZP-k3-review /v /fo LIST` | 2026-12-07 12:05 |
| `ZP-weekly-meta\|PARTIAL\|0` | weekly / MISSING(12-04) | **request_human** | 12-04 19:23 无 wrapper；补投已给 PARTIAL（全 HOLD），无内容可重做；卡在触发层 | `Get-ScheduledTaskInfo -TaskName ZP-weekly-meta` | 2026-12-11 19:23 |
| `ZP-blog-deepfix\|MISSING` | blog / MISSING(12-05) | **modify_payload** | 内容已真实交付并 push（`48664710`），**不得重做**；只差推本地 `49fe8ccc` + 触发器修复 | `git rev-list --count origin/main..HEAD`（=1）；`git show --stat 49fe8ccc` | 2026-12-12 20:17 |
| `ZP-cron-watchdog\|WINDOWS_SCRIPT_ZERO_RUN` | watchdog / PARTIAL | **request_human** | 18:07 脚本轮 0 run；12-05 快照 `State=Running / Result=267009`（疑实例悬挂 → `IgnoreNew` 吞掉 12-06 触发） | `Get-ScheduledTask -TaskName ZP-cron-watchdog \| Format-List State`；`Get-ScheduledTaskInfo -TaskName ZP-cron-watchdog` | 2026-12-07 18:07 |
| `ZP-cron-watchdog\|LANE_STATUS_REFRESH_DEGRADED` | lane-status / P1 | **modify_payload** | 刷新器在非提升环境下把 `scheduler` 写成空、把 12-05 daily PARTIAL 改判 NO_OP、把已有报告的 12-06 daily 判 MISSING | `git diff -- .hermes/logs/lane-status.json`；`node scripts/lane-status.mjs --days=8`（管理员令牌） | 2026-12-07 12:05 |

**不给动作的两类**：① `PARTIAL`（补投已交付）只转 NEXT，不要求重跑；② 本轮无 `NO_OP` 车道（daily 的 addendum 是 12-05 的，不是 12-06 的）。

---

## §5 自进化回写（D：同一异常不重复开单）

| 签名 | 首见 | 本次 last_seen | recurrence | 变化 | result |
|---|---|---|---|---|---|
| `ZP-k3-review\|BLOCKED` | 12-04 19:49 | 12-06 12:28 | 2 → **3** | +12-06 自然轮 0 / 补投 12:26 / 报告 BLOCKED | 三连 BLOCKED；B1/B3 未解，B2 已由 12-06 GSC 档部分解除 |
| `ZP-daily-content\|FAILED`（QUOTA） | 12-01 18:20 | 12-05 18:21 | 2 → **closed** | 12-05 dsh 0；12-06 未调用 dsh（非 QUOTA 复现） | 两轮无 QUOTA 复现 → 关闭，改由 BLOCKED-preflight 单跟踪 |
| `ZP-daily-content\|BLOCKED\|10` | 12-06 20:50 | 12-06 20:53 | **1（新）** | 20:50:45 preflight 3 红 → 不调 dsh；20:53 正式 BLOCKED 报告 + GSC 12-06 复算 | 凭据/env 传递待管理员复测；证据链已交付 |
| `ZP-blog-deepfix\|MISSING` | 12-05 21:02 | 12-06 20:56 | **1（新）** | 12-05 0 wrapper；12-06 补投交付 en 文 | 自然轮缺，交付真实 |
| `ZP-blog-deepfix\|PARTIAL\|0` | 11-29 18:07 | 12-06 20:56 | 1（不变） | 11-28 自然轮仍为最后一条自然轮 | 12-06 补投不计入自然轮 |
| `ZP-weekly-meta\|PARTIAL\|0` | 11-29 18:07 | 12-06 20:56 | 1（不变） | 12-04 自然轮仍 MISSING | 候 12-11 19:23 |
| `ZP-cron-watchdog\|LANE_ARTIFACTS_UNPUSHED` | 12-06 09:45 | 12-06 20:56 | **1（新，P2）** | `49fe8ccc` 未推；12-06 k3 报告 + verify JSON + daily 12-06 三件未跟踪 | 需下个 ≥30min push 窗带出 |
| `ZP-blog-deepfix\|SRC_WRITE_WITHOUT_LOCK` | 12-06 09:21 | 12-06 09:45 | **1（新，P2）** | 无 `lane.lock` / 无 12-06 `SESSION_LOCK` 声明即写 `blog-data/en.json` + `blog-posts.ts` | 事实登记；建议下轮先声明 |
| `ZP-cron-watchdog\|LANE_STATUS_REFRESH_DEGRADED` | 12-06 20:50 | 12-06 20:50 | **1（新，P1）** | 刷新后 scheduler 腿空、12-05 daily PARTIAL→NO_OP、12-06 daily MISSING（实际已有 27 KB 报告） | 需修 `lane-status.mjs`（§7） |
| `ZP-cron-watchdog\|SCHEDULER_MANUAL_START_FAILED_0x800700A0` | 12-04 19:53 | 12-05 15:57 | 3（不变） | **改名 `…_0x800710E0`**（原十六进制换算错误） | 待管理员确认起动来源 |

**已关闭**：`ZP-daily-content|FAILED (QUOTA)`（两轮无复现）、`ZP-daily-content|MISSING (transient)`（同日 20:50 出现 preflight 行后不成立，改写为 BLOCKED|10，不跨轮计数）。

**未开新单的既有 watch_items**（只更新，不重开）：`DUAL_TRIGGER_LAYER`（P0）、`OVERDUE_BATCH_DELIVERY`（20:48 两条相隔 2s）、`WINDOWS_LAYER_ZERO_RUNS`（12-06 到期点全 0）、`SCHEDULER_LEG_UNOBSERVABLE`（仍拒绝访问，且被刷新器写成空腿）、`NF-01-WHITELIST`（第 6 天）、`REPO_DIRTY_NONSRC`（109 脏行 / 93 未跟踪 / ahead 1）。

---

## §6 锁与并发（E：只报告，不代删）

| 项 | 实测 | 判定 |
|---|---|---|
| `.hermes/locks/lane.lock` | **不存在**（20:49 / 20:50 / 20:52 / 20:56 四次查；20:50:45 preflight 记录 `lock_free=True`、`lock_acquired` 因前置未过未抢） | 无残留 |
| `SESSION_LOCK.md` | 顶部「✅ 已釋放 — 2026-11-30 03:35 DSH 主會話」，mtime `11-30 03:10:24` | **无人工锁持有人**；12-06 无人新增声明 |
| 12-06 src 写入 | blog 补投 09:21 写 `src/data/blog-data/en.json` + `src/data/blog-posts.ts`（commit `48664710`） | **无锁写入**（既无 lane.lock 也无 SESSION_LOCK 声明）；P2 登记，未代改 |
| 当前 src 面 | `git status --porcelain -- src/` = 0 行 | 干净；本轮看门狗未写 src |

---

## §7 `lane-status` 刷新降级：事实、影响、恢复（P1）

**发生了什么**（时间线可复现）：
1. 20:50:45 `lane-preflight.py` 起跑，写 `run-context`（verdict=blocked）。
2. 它同时调用 `node scripts/lane-status.mjs --days=8 --quiet`（`lane_status_available` 检查项）；该进程与 preflight 同令牌（非提升）。
3. 20:50:52 `lane-status.json` / `.md` 落盘：`generated_at 2026-12-06T12:50:52.280Z`、`bus_records 170`、`verdict ATTENTION`、`problems 4`。
4. 四条 lane 的 `scheduler` 全为 `{}`（读不到 `Get-ScheduledTask` 时静默写空），12-05 daily 从 PARTIAL 变 NO_OP（报告选择落到 `…-reminder-addendum.md`），12-06 daily 判 MISSING（忽略同秒的 preflight 行与 3 分钟后的正式报告）。
5. 与 HEAD 版 diff：`418 insertions / 199 deletions`——**旧快照被覆盖，不可从工作区找回，只能从 HEAD 取**。

**影响**：① 12-07 12:05 k3 / 18:17 daily 的消费者会读到「无调度器腿」+「daily 昨天 NO_OP」+「今天 MISSING」，低估 12-05 的 PARTIAL 与 12-06 的 BLOCKED 证据交付；② 12-05 `problems` 里三条调度器告警消失，基线漂移。

**恢复（不代改，给出可粘贴命令）**：
```powershell
# 1) 提升会话（管理员）重刷：恢复调度器腿 + 按真实总线重算
powershell -NoProfile -ExecutionPolicy Bypass -File .hermes\cron-run\ZP-cron-watchdog.ps1
# 2) 对照丢失内容
git diff -- .hermes/logs/lane-status.json
# 3) 彻底回滚工作区版本（可选，会丢掉 20:50 之后的总线增量）
git checkout -- .hermes/logs/lane-status.json .hermes/logs/lane-status.md
```
**修脚本（建议，属 lane-status.mjs owner）**：① `Get-ScheduledTask` 读取失败时**不要写空腿**，改写 `scheduler: null` + `scheduler_error` 并让 `problems` 记一条；② 同日多报告时按「主报告 > `-evidence` > `-reminder-addendum`」优先级选，且 `NO_OP` 不得覆盖同日 `PARTIAL/OK`；③ 有 `run_id`/`run-context` 但 `phase=preflight` 的行应判 `BLOCKED`（`wrapper_exit=10`），不是 `MISSING`。

---

## §8 交付面 / git（供 lane-status 刷新）

| 项 | 值 |
|---|---|
| `HEAD` | `49fe8ccc`（2026-12-06 09:45:40） |
| `origin/main` | `48664710`（2026-12-06 09:21:22，en blog 深度复活，已 push） |
| ahead / behind | **ahead 1 / behind 0** → `49fe8ccc`（报告 + `flywheel-learning-ledger.json` + `blog-money-keyword-queue.json`）**未推** |
| 12-06 commits | `48664710`、`49fe8ccc` |
| 未跟踪车道产物 | `2026-12-06-ZP-k3-review.md`、`independent-verify-2026-12-06.json`、`2026-12-06-ZP-daily-content.md` + evidence + gsc recount + layers CSV（daily 会话 20:5x 新落） |
| dirty 总量 | 109 行（untracked 93，多为 11 月 `_bak-*-merge-*` 残留；含 `public/sitemap-image.xml`、`.hermes/cron-lanes.json` 9 行 SSoT 时刻差） |
| 本轮看门狗写入 | 本报告 + facts JSON + state v6 + alerts 追加（均在 `.hermes/logs/`） |

---

## §9 GSC 供给：12-06 档已到位（对 B2 的更正）

- `GSC数据/` 实查：**2026-12-06 共 21 份 XLSX**，导出时间 14:03–14:22 —— 三站汇总 24h/7d/28d（3 份）+ 美/日/港 × 24h/7d/28d × 关键词/网页（18 份）。
- 这意味着 k3 12-06 12:28 报告里的 **B2「无 12-01–12-06 导出」在时间上已过时**（报告写于导出之前）；**12-01–12-05 仍无导出**。
- 12-07 12:05 k3 的自然轮若触发，可用 12-06 档做 28d/四窗/带钱词重算；daily 已在 20:53 的报告里做了首份 12-06 三窗双方法复算（`gsc-2026-12-06-recount.json`）。
- 本会话**未独立复算**这些数字（不属于看门狗职责，且需要 Excel 读取 + 双方法），只登记「档已到位」这一事实与其时间戳。

---

## §10 数据来源 / 校准 / 边界

```
数据来源:
- 总线: .hermes/logs/lane-runs.jsonl (171 条; 12-06 = 1 条 ZP-daily-content-20261206T205052 BLOCKED/wrapper_exit=10/dsh=null; 12-03=0, 12-04=0; 末条自然轮 2026-12-05 daily PARTIAL/dsh0/pushed/fdd6eed3)
- 状态: .hermes/logs/lane-status.json @ 2026-12-06T12:50:52.280Z (bus 170, ATTENTION, problems 4, scheduler 腿空; 与 HEAD diff 418+/199-)
- 运行面: .hermes/logs/cron-ZP-*.log (2026/12/06 命中 0/0/0/0/0); 20:50 无 wrapper run-start
- 调度器: 12-05 18:07 快照 (daily/weekly/k3 Result=2147946720; blog 0; watchdog Running/267009); 本会话 Get-ScheduledTask=拒绝访问 0x80041003
- DSH 触发: schedule_list 5 条 (k3 04:05Z→04:26:32Z; watchdog 10:07Z→12:48:09Z; daily 10:17Z→12:48:11Z; weekly 12-04 11:23Z→11:47:05Z; blog 12-05 12:17Z→12-06 01:14:56Z)
- GSC: GSC数据/ 12-06 21 份 XLSX, 导出 14:03–14:22; 12-01–12-05 无导出
- 报告: 2026-12-06-ZP-daily-content.md (27,418 B BLOCKED) + -evidence.json (14,327 B) / 2026-12-06-ZP-k3-review.md (BLOCKED, 未跟踪) / 2026-12-06-ZP-blog-deepfix.md (PARTIAL, 49fe8ccc) / 2026-12-04-ZP-weekly-meta.md (PARTIAL) / 2026-12-05-ZP-daily-content.md + -reminder-addendum.md
- 错误码: net helpmsg 4320 = "The operator or administrator has refused the request."; 0x800710E0 = 2147946720
- git: HEAD 49fe8ccc / origin/main 48664710 / ahead 1 / src clean / dirty 109 (untracked 93)
- 锁: .hermes/locks/ 空; SESSION_LOCK.md 顶部 2026-11-30 03:35 已释放
- 校准状态: 🟡 部分校准 — 五车道逐条双源（日志 + 总线段）、调度器单源（快照）、DSH 单源（schedule_list）、凭据单源（preflight 当次 env）、GSC 单源（目录实查，未复算）
- 撤回/更正: ① 12-05 的 0x800700A0 换算错误 → 0x800710E0；② 本报告草稿曾把 12-06 daily 判 MISSING → 20:50 preflight 行出现后改 BLOCKED|10；③ 草稿曾写「AUTO-FILL 1,169 B 即最终报告」→ 20:53:25 被 27,418 B 正式报告覆盖；④ k3 的 B2「GSC 无新档」→ 12-06 档 14:22 已到位（12-01–12-05 仍缺）
```

**边界（未验证项）**：① 12-06 调度器实时 `LastRunTime/LastTaskResult` **未读到**（权限），所有调度器结论标「快照」；② `DEEPSEEK_API_KEY` 缺失的**作用域**未证（当次进程 vs S4U 任务环境），daily 报告称 Machine 域 key 在位但本会话未独立验证；③ 未跑 tsc / build / 门童 / 线上 curl（零 src，无新部署，非看门狗职责）；④ 未复算 GSC 12-06 档数字；⑤ Windows watchdog 实例是否真悬挂（`267009`）只能由管理员确认；⑥ 未读其他会话内容，只对账其落盘产物。

*Generated by ZP-cron-watchdog（DSH 18:07 到期 → 20:48:09 补投）at 2026-12-06 20:55 (+08:00)，20:5x 三次追记（daily preflight BLOCKED / daily 正式报告 / GSC 12-06 档）。零 src、零 commit、零 push。*
