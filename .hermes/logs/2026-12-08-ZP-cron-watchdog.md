# 2026-12-08 ZP-cron-watchdog — 五车道四方对账：k3 12:05 与 daily 18:17 两条自然轮都真实跑完并落报告，但两次 `git push` 均失败（wrapper_exit=5，本地 ahead 4）；weekly 12-04 / blog 12-05 自然轮仍 MISSING；lane-status 12:05 快照再次把 k3 判成 in-flight 伪 STALE（第 4 次）

VERDICT: PARTIAL（本看门狗轮：报告与事实已交付，但五车道不干净）。逐条 = ZP-daily-content **FAILED**（18:17:02→18:22:11 自然轮成立，dsh exit=0，preflight 10/10，报告 25,466 B；host `git push` 失败 `wrapper_exit=5`，2 个 src 文件未上线）· ZP-weekly-meta **MISSING**（12-04 19:23 自然轮 0 wrapper / 0 bus，carry-over；下窗 12-11）· ZP-blog-deepfix **MISSING**（12-05 20:17 自然轮 0，carry-over；下窗 12-12）· ZP-k3-review **FAILED**（12:05:07→12:09:38 自然轮成立，dsh 0，报告 34,834 B，22 白名单文件；`git push` 失败 `wrapper_exit=5`）· ZP-cron-watchdog **OK**（脚本轮 18:07:02→18:07:22 exit=1 = 6 条新告警，语义正常；DSH 轮 18:07 按点交付，本报告即产出；12-07 自身缺口已登记）。整体 `lane-status` verdict = **ATTENTION**。判定不采「wrapper exit=0」「文件 mtime」「自我播报」单独为证。

CONSUMED: `AGENTS.md` §0.35（调度 SSoT / 结果总线 / 判据铁律 / 8 态 / recovery_plan）| `.hermes/cron-lanes.json`（4 lane + watchdog；18:17 / FRI 19:23 / SAT 20:17 / 12:05 / 18:07；`legacyTasksToRemove` 含 gsc-feedback、monthly-matrix）| `.hermes/logs/lane-runs.jsonl` @18:22（**174 条**；今日新增 2 条：`ZP-k3-review-20261208T120938-24436`、`ZP-daily-content-20261208T182210-35000`，两条均 `dsh_exit=0 / wrapper_exit=5 / verdict=FAILED`）| `.hermes/logs/lane-status.json` + `.md` @**2026-12-08T10:07:16.483Z（bus 173 / ATTENTION / problems 6）**——这是今日唯一一份带真实 scheduler 腿的快照，早于 daily 18:17 轮 | `run-context-ZP-{k3-review,daily-content,weekly-meta,blog-deepfix}.json`（12-08 12:05:07 / 12-08 18:17:02 / 11-27 19:23 / 11-28 20:17）| `cron-ZP-{k3-review,daily-content,weekly-meta,blog-deepfix,cron-watchdog}.log`（今日命中：k3 有 run start/exit；daily 有 run start/dsh exit/run end；watchdog 18:07 脚本轮；weekly/blog 对 `2026/12/08` 命中 0）| 报告：`2026-12-08-ZP-k3-review.md` 34,834 B、`2026-12-08-ZP-daily-content.md` 25,466 B、`2026-12-04-ZP-weekly-meta.md` 40,300 B、`2026-12-06-ZP-blog-deepfix.md` 18,586 B、`2026-12-06-ZP-cron-watchdog.md` + state v6 | `重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md` §12（L409-431 实读）| `cron-watchdog-alerts.md`（18:07:22 已追加 6 条）| `ZP-cron-watchdog-state.json` v6（9 anomalies / 8 watch_items / 4 closed）| 锁：`.hermes/locks/`（空）+ `SESSION_LOCK.md` 顶部 | git：`HEAD 62f116c8 / origin/main 87753d70 / ahead 4 / src 0 行` | push-gate.log 尾（12-07 22:28 后无新记录）

DELIVERED: `.hermes/logs/2026-12-08-ZP-cron-watchdog.md`（本文件）· `.hermes/logs/2026-12-08-ZP-cron-watchdog-facts.json`（五车道四腿 + scheduler 快照 + push 专题 + 锁 + 异常增量，机器可读）· `.hermes/logs/ZP-cron-watchdog-state.json` **v7**（recurrence / last_seen / next_check / evidence / result 回写；新开 4 单、关闭 4 单、更新 3 单，不重复开单）· `.hermes/logs/cron-watchdog-alerts.md` 追加 18:2x 复核段。**零 `src/`、零 commit、零 push；未改写 `lane-runs.jsonl` / `lane-status.json` / `coordination-board.json` / 他人报告；未删除任何锁。**

NEXT: ①（**host / K3-admin，P0，今日新增**）把本地 4 个 commit 推上去：`62f116c8`、`d5538eab`（daily 纸袋 MOQ src）、`fb5924f6`、`8c7b9c88`（k3 报告与产物），在**非受限、可用任务身份**的 shell 执行 `git push origin main`，并用 `git rev-parse origin/main` 验证 = `62f116c8` 后再谈 CF build；②（**host，P0，新发现**）修 wrapper exit 传递：`.hermes/cron-run/ZP-<lane>.cmd` 的 `set RC=%ERRORLEVEL%` 只在 dsh 后取一次，`lane-git-commit.py` 的 5 被 `preflight --release` 的 0 覆盖 → `run end exit=0` 掩盖 push 失败；须在 lane-git 后重新取 RC，并让 `lane-git-commit.py` L225-231 打印 `git push` 的 stderr，改 `scripts/register-cron-tasks.ps1` 后 `-ArtifactsOnly` 重生成；③（**K3-admin，P0，持续**）daily/weekly/blog 三条任务 `LastTaskResult=2147946720`（`0x800710E0` ERROR_REQUEST_REFUSED）：按任务身份做一次受控 smoke + `StartWhenAvailable=true`；weekly 下窗 12-11、blog 下窗 12-12；④（**host，P1，第 4 次**）修 `scripts/lane-status.mjs` in-flight 误判：`lastWrapperRun.start` 今日且 `end=null` 时应判 `PENDING/running`，不得写 `STALE/quarantined`，也不得把 `267009` 列进 problems（现判据 L316 + L333-335）；**本会话故意不刷新 lane-status**（非提升刷新会清空 scheduler 腿，见 §8）；⑤（**daily 下轮，P1**）白名单只差 2 个组件：`CategoryIndustries.tsx`、`CategoryPillarContent.tsx`；补齐后只清这两处 100 MOQ 残留，不碰 title/价格；`CategorySidebar.tsx` 旧号另批单变量；⑥（**k3 下轮，P1**）push + build 后对 `/zh-hk|/en|/ja/category/paper-bags/` 做独立线上复探（MOQ 10 在位、100/100-250 归零），不得由 daily 自翻 PASS；k3 报告 §6 D2 的「posters hub 首屏三套价」已在其 NEXT ⑤ 交 K3，本看门狗不重复开单；⑦（**watchdog 自身，P2**）12-07 轮缺口已记；下一轮确认「脚本 exit=1」继续按「有新增告警」解读，不误判为崩溃。

数据来源: 运行面 = `cron-ZP-k3-review.log`（`run start 12:05:07.06` → `dsh exit=0` → `run end 12:09:38.71 exit=0`）+ `cron-ZP-daily-content.log`（`run start 18:17:02.08` → `dsh exit=0` → `run end 18:22:11.31 exit=0`）+ `cron-ZP-cron-watchdog.log`（`watchdog run start 18:07:02.17` → `run end 18:07:22.37 exit=1`）+ weekly/blog 日志对 `2026/12/08` 命中 0（末次 run-start 11/27 19:23:00.55、11/28 20:17:00.51）· 总线 = `lane-runs.jsonl` 174 条，今日两条原文（`wrapper_exit=5`、`pushed=false`、`head=fb5924f6` / `62f116c8`）· 调度器 = `lane-status.json @ 2026-12-08T10:07:16.483Z` 的 `scheduler` 腿（由 Task Scheduler 提升进程读取；本会话 `Get-ScheduledTask` 仍 `0x80041003` 拒绝访问，不作实时证据）· 报告 = 四份在盘报告实读首段（k3 34,834 B / daily 25,466 B / weekly 40,300 B / blog 18,586 B，四字段齐）· git = `HEAD 62f116c8`、`origin/main 87753d70`、`git rev-list --count` = **4**、`git status --porcelain -- src/` = **0** · push 失败复现 = 本会话 `git push --dry-run origin main` → `ssh.exe: fatal error - couldn't create signal pipe, Win32 error 5`（**DSH 受限期边界，不能证明车道同因**）；`Test-NetConnection github.com:22 / ssh.github.com:443` 均 True；`git config --get-regexp 'url\..*\.insteadof'` 空 · 锁 = `.hermes/locks/` 空、`SESSION_LOCK.md` 顶部「✅ 已释放 2026-12-08 07:15」· 12-06 历史 = `ZP-cron-watchdog-state.json` v6 + `2026-12-06-ZP-cron-watchdog.md`。**无估算、无补造数字；未做线上 SEO 探针（非看门狗职责）；未把补投当自然轮，未把「有 Next 时间」当「已运行」。**

---

## §0 一句话结论（10 条）

1. **两条自然轮今天真的起来了，且都跑完**：k3 `12:05:07→12:09:38`（4m31s），daily `18:17:02→18:22:11`（5m09s）；两条 `dsh exit=0`、preflight 均 10/10、锁均正常释放、报告均在盘（34,834 B / 25,466 B）。这打破了 12-06/12-07 的「到期 0 wrapper」形态。
2. **但两条都在最后一步 push 失败**：`git push origin main` 返回非零，`lane-git-commit.py` 写 `wrapper_exit=5 / verdict=FAILED / pushed=false` 并 `return 5`。**本地 ahead 4**：`fb5924f6`、`8c7b9c88`（k3）、`d5538eab`、`62f116c8`（daily）。daily 的 2 个 src 文件（`category-conversion-blocks.ts`、`category-seo-content.ts`，纸袋 MOQ 16 处）因此**尚未上线**。
3. **wrapper 日志的 `exit=0` 是假的**：`.cmd` 里 `set RC=%ERRORLEVEL%` 只取 dsh 的 0；随后 `lane-git-commit.py` 返回 5、`preflight --release` 返回 0，`echo run end ... exit=%RC%` 与 `exit /b %RC%` 仍用 dsh 的 0。**这是与 §0.35.4「wrapper exit=0 不得当成功」同源的第二个陷阱：连失败都被 wrapper 写成了 0。**
4. **k3 的 12-08 判定是 FAILED（push），不是它自报的 PARTIAL**：报告 `2026-12-08-ZP-k3-review.md` 写于 12:09:16，早于 host 收尾 12:09:38，作者按惯例不预称 push；总线（host 侧）才是终态。四条腿齐全，但 ③ 与 ④ 的 verdict 不同，看门狗取 **③ + wrapper 5**。
5. **daily 12-08 判定同样是 FAILED（push）**：报告自报 PARTIAL、真交付 2 个 src 数据文件 + 3 份当日证据；`2026-12-07` 的 MISSING 由本轮自然轮闭合，12-06 的 `DEEPSEEK_API_KEY absent` 也由 18:17 preflight 10/10 证明已恢复（key 由 `.cmd` 从 Machine/User 域回填）。
6. **weekly 12-04 与 blog 12-05 仍是 MISSING，不是「补投报告在就算过」**：两条的 19:23 / 20:17 到期点都 0 wrapper / 0 bus；12-04 19:53:03 与 12-06 09:20:56 的调度器启动尝试被 `0x800710E0` 拒绝。补投报告（40,300 B / 18,586 B）是真实内容，但不冒充自然轮，也不重做。
7. **`0x800710E0` 不是「任务没跑」，是「启动请求被拒」**：daily/weekly/blog 三条的 `LastTaskResult` 恒为 `2147946720`，且 daily 与 watchdog 的 `Last` 同为 `2026-12-07 19:54:09`（同一批启动尝试）；k3 今天 `Result=0` 证明任务本体可跑。**判据：LastResult 非 0 不能单独判「车道失败」，必须配 wrapper/bus。**
8. **`lane-status` 的 in-flight 伪 STALE 第 4 次复发**：12:05:21 的快照在 k3 run start 后 14 秒生成，把 `2026-12-08` 判成 `STALE/quarantined`，并把 `267009`（= 正在运行）写进 problems；18:07:16 的刷新才改成 `FAILED`（真实原因又是 push）。11-28 / 11-29 / 12-07 / 12-08 = 4 次。
9. **看门狗自身有一个 12-07 缺口**：12-07 无 `2026-12-07-ZP-cron-watchdog.md`，watchdog 的 scheduler `Last=2026-12-07 19:54:09 / Result=2147946720`；今天 18:07 脚本轮与 DSH 轮都按点，缺口闭合，但说明「看门狗也会被同一触发层问题打掉」。
10. **锁干净**：`lane.lock` 不存在（18:22 查），`SESSION_LOCK.md` 顶部是「✅ 已释放 — 2026-12-08 07:15」，无活跃持有；12-08 04:43 / 06:35 两轮人手会话均已释放（06:35 的持有条目在 07:15 释放条目之下）。本会话未代删任何锁。

---

## §1 五车道四方对账（A）

> 四方 = ① 调度器 `LastRun/LastResult/Next` ② wrapper `run start` / `dsh exit` / `run end exit` ③ `lane-runs.jsonl` 当期记录 ④ 当期报告存在且首段含 `VERDICT / CONSUMED / DELIVERED / NEXT`。
> **① 的边界**：本会话 non-elevated（`Get-ScheduledTask` → 拒绝访问 `0x80041003`），只能引用 **18:07:16 提升进程快照**；该快照 **早于 daily 18:17 轮**，故 daily 的 ① 仍是 12-07 的拒绝记录，今天的自然轮证据取 ②③④。

| 车道 | ① 调度器（18:07:16 快照） | ② wrapper 日志（今日） | ③ lane-runs（今日） | ④ 报告（今日/当期） | 判定 |
|---|---|---|---|---|---|
| **ZP-daily-content**（每日 18:17） | Last `2026-12-07 19:54:09` / Result **2147946720** / Next `2026-12-08 18:17` | `run start 18:17:02.08` → `dsh exit=0` → `run end 18:22:11.31 exit=0`（**RC 被 dsh 覆盖**）；preflight 10/10；lock pid 17356 | **1 条** `…20261208T182210-35000`：`dsh 0 / wrapper 5 / FAILED / pushed=false / head 62f116c8`；files 5 | `2026-12-08-ZP-daily-content.md` **25,466 B @18:21:46**，自报 PARTIAL，四字段齐 | **FAILED（push）**：真实自然轮 + 真实 src 交付，卡在 push |
| **ZP-weekly-meta**（周五 19:23） | Last `2026-12-04 19:53:03` / Result **2147946720** / Next `2026-12-11 19:23` | 今日非到期；末次 `11/27 19:23:00.55 → 19:32:09.30 exit=0`；12-04 无 run-start | **0 条**（12-04 无记录） | `2026-12-04-ZP-weekly-meta.md` 40,300 B @19:56:13 PARTIAL（补投） | **MISSING**（12-04 carry-over，下窗 12-11） |
| **ZP-blog-deepfix**（周六 20:17） | Last `2026-12-06 09:20:56` / Result **2147946720** / Next `2026-12-12 20:17` | 今日非到期；末次 `11/28 20:17:00.51 → 20:22:58.52 exit=0`；12-05 无 run-start | **0 条**（12-05 无记录） | `2026-12-06-ZP-blog-deepfix.md` 18,586 B @09:45:53 PARTIAL（补投，`48664710` 已 push） | **MISSING**（12-05 carry-over，下窗 12-12） |
| **ZP-k3-review**（每日 12:05） | Last `2026-12-08 12:05:01` / Result **0** / Next `2026-12-09 12:05` | `run start 12:05:07.06` → `dsh exit=0` → `run end 12:09:38.71 exit=0`（**RC 被 dsh 覆盖**）；preflight 10/10；lock pid 19520 | **1 条** `…20261208T120938-24436`：`dsh 0 / wrapper 5 / FAILED / pushed=false / head fb5924f6`；files 9 | `2026-12-08-ZP-k3-review.md` **34,834 B @12:09:16**，自报 PARTIAL，四字段齐 | **FAILED（push）**：真实自然轮 + 真实报告，卡在 push |
| **ZP-cron-watchdog**（每日 18:07） | Last `2026-12-08 18:07:01` / Result **267009**（快照时刻正在运行）/ Next `2026-12-09 18:07` | `18:07:02.17 → 18:07:22.37 exit=1`（6 条新告警，脚本语义） | 脚本型，不写 bus | 本文件 + facts JSON | **OK**（12-07 缺口已登记并闭合） |

**判定纪律**：
- 两条 FAILED 的 **dsh_exit=0 且报告在盘**，所以不是「空转」；**wrapper_exit=5 + pushed=false + ahead 4** 才是终态依据。报告自报 PARTIAL 是**写报告时刻**的事实，host 收尾后以总线为准（§0.35.2 调用链：报告 → lane-git）。
- 两条 MISSING 的 scheduler `LastResult=2147946720` **不能**单独判「任务跑过」：对应时刻 wrapper 无 `run start`、bus 无行，只有 DSH 补投报告 → 按 §0.35.4「补投不冒充自然轮」维持 MISSING。
- watchdog 的 `Result=267009` 是**快照时刻自身在运行**，不是失败；`0x41301` 的正确读法见 §0.35.4 与 12-06 报告 §2。

---

## §2 今日两条自然轮的时间线（原始读数）

### 2.1 ZP-k3-review（12:05 轮）

```
12:05:01  调度器 LastRun（18:07:16 快照：Result=0 / State=Ready；12:05:21 中间快照当时为 Running / 267009）
12:05:07.06  wrapper run start
12:05:07  run-context 生成；preflight 10/10；lane.lock pid 19520
12:09:16  报告 2026-12-08-ZP-k3-review.md 落盘（34,834 B，VERDICT PARTIAL）
12:09:38.71  run end exit=0（但 lane-git 已写 wrapper_exit=5）
12:09:38  bus：FAILED / dsh 0 / wrapper 5 / pushed=false / head fb5924f6
12:09:38  两个本地 commit：8c7b9c88（产物 11 文件）+ fb5924f6（报告 11 文件）
```

- 白名单改动 22 个（log 实读），`src commit 完成` 与 `report commit 完成` 都有；**没有任何 `push 完成` 行，也没有 push 报错行** —— 因为 `lane-git-commit.py` 在 push 失败分支不打印 `r.stdout/r.stderr`（L225-231）。
- report 的 `RETRY_OF` 与 `数据来源` 都在；`independent-verify-2026-12-08.json` 16,083 B 在盘。

### 2.2 ZP-daily-content（18:17 轮）

```
18:17:02.08  wrapper run start
18:17:02  run-context 生成；preflight 10/10（含 DEEPSEEK_API_KEY present）；lock pid 17356
18:21:46  报告 2026-12-08-ZP-daily-content.md 落盘（25,466 B，VERDICT PARTIAL）
18:22:10  host 收尾
18:22:11.31  run end exit=0（但 lane-git 已写 wrapper_exit=5）
18:22:11  bus：FAILED / dsh 0 / wrapper 5 / pushed=false / head 62f116c8
18:22:11  两个本地 commit：d5538eab（src 2 + docs 3 + logs 若干）+ 62f116c8（报告）
```

- 交付面：`src/data/category-seo-content.ts`（9 处）+ `src/data/category-conversion-blocks.ts`（6+1 处）纸袋 MOQ 真值；零 title/H1/meta/价格/交期改动。
- **12-06 的凭据阻断已解除**：同一条 `.cmd` 会从 Machine/User 域回填 `DEEPSEEK_API_KEY`；12-08 两次 preflight 都是 `dsh_credential_environment OK`，dsh 实际返回 0。12-06 的 `ZP-daily-content|BLOCKED|10` 单**关闭**。
- 12-07 的 `MISSING` 由本轮自然轮闭合（`resolved_by_day=2026-12-08`），不回溯改历史总线。

---

## §3 push 失败专题（P0，今日新增）

### 3.1 事实

| 项 | k3 | daily |
|---|---|---|
| push 时刻 | 2026-12-08 12:09:38 | 2026-12-08 18:22:11 |
| `git push` 返回 | 非零（`return 5`） | 非零（`return 5`） |
| 总线 | `wrapper_exit=5 / FAILED / pushed=false` | 同左 |
| 本地 commit | `8c7b9c88`、`fb5924f6` | `d5538eab`、`62f116c8` |
| wrapper 日志 | `run end exit=0`（**假**） | `run end exit=0`（**假**） |

`git` 现状：`HEAD=62f116c8`、`origin/main=87753d70`、`ahead=4`、`src` 工作区 0 行。**daily 的纸袋 MOQ 修复没有上线；k3 的 12-08 报告没有推到远端。**

### 3.2 为什么会「失败但日志无报错」

1. `scripts/lane-git-commit.py` L215-233：`gap>=600` → `git push`；`returncode != 0` → 写总线 `exit_code=5`、`verdict=FAILED(push)`、`return 5`。**失败分支没有打印 `r.stdout/r.stderr`**，所以 wrapper 日志里看不到 ssh/git 的错误。
2. `.hermes/cron-run/ZP-<lane>.cmd`：`set RC=%ERRORLEVEL%` 只在 dsh 之后；lane-git（5）→ preflight --release（0）→ `echo run end exit=%RC%` / `exit /b %RC%` 用的还是 dsh 的 0。**Task Scheduler 的 LastResult 也会是 0**，与总线矛盾。

### 3.3 本会话能证实/不能证实的

- **能证实**：两次 push 都返回非零；`git` 本地 ahead 4；`src` 干净；TCP `github.com:22` 与 `ssh.github.com:443` 当前均可达；无 `insteadOf` 重写配置。
- **能证实（但属本会话边界）**：本会话 `git push --dry-run origin main` → `ssh.exe: fatal error - couldn't create signal pipe, Win32 error 5` → `Could not read from remote repository`。这是 **DSH 受限期进程不能建管道** 的边界（与系统提示的 sandbox 行为一致），**不能**据此断言车道 12:09/18:22 是同一原因。
- **不能证实**：车道 host 侧 ssh 失败的精确原因（认证、任务身份、job object、瞬时网络均可能）。**因此不给「已定位根因」的结论，只给「下一步取证命令」。**

### 3.4 recovery_plan（retry）

| 动作 | 责任 | 命令 / 证据 |
|---|---|---|
| 推 4 个 commit | host / K3-admin | `git log --oneline origin/main..HEAD` → `git push origin main` → `git rev-parse origin/main`（应 = `62f116c8`） |
| 验证 ssh 身份 | host | `ssh -T git@github.com`（在**非** DSH 受限 shell） |
| 取证失败原因 | host | 临时在 `lane-git-commit.py` push 失败分支打印 `r.stdout`/`r.stderr`，或下次失败后查 `%USERPROFILE%\.ssh` 与任务身份的凭据 |
| 修 wrapper exit | host | 见 §5 的 ②；改生成器，不手改 `.cmd` |

> 不在本会话执行 push：本会话是看门狗，且处于受限沙箱；**「本会话 push 成功/失败」都不是车道健康证据**。

---

## §4 触发层与 carry-over（B）

| 车道 | 期望点 | 12-04 / 12-05 / 12-07 实况 | 下一次 | 判据 |
|---|---|---|---|---|
| weekly-meta | FRI 19:23 | 12-04 19:23 无 wrapper/无 bus；19:53:03 启动尝试被拒 `0x800710E0`；19:47 补投、19:56 报告（PARTIAL） | **12-11 19:23** | MISSING（自然轮），补投不算 |
| blog-deepfix | SAT 20:17 | 12-05 20:17 无 wrapper/无 bus；12-06 09:20:56 启动尝试被拒；09:21 真实内容 `48664710` 已 push、09:45 报告 | **12-12 20:17** | MISSING（自然轮），内容不重做 |
| daily-content | DAILY 18:17 | 12-07 18:17 无 wrapper/无 bus；12-07 19:54:09 启动尝试被拒；**12-08 18:17 已恢复自然轮** | 12-09 18:17 | 12-07 MISSING 闭合；12-08 FAILED(push) |
| watchdog | DAILY 18:07 | 12-07 无报告；12-07 19:54:09 启动尝试被拒；**12-08 18:07 脚本轮 + DSH 轮都在** | 12-09 18:07 | 12-07 缺口闭合 |

**结构性观察（不改判，只登记）**：
1. daily 与 watchdog 的 `Last=2026-12-07 19:54:09` 同秒同值 → 是一次**批量启动尝试**（非计划触发），被统一拒绝；这类尝试会污染 `LastResult`，但不产生 wrapper/bus。
2. `0x800710E0` 在 12-04（weekly）、12-06（blog）、12-07（daily + watchdog）反复出现，而 k3 12-08 `Result=0`、daily 12-08 自然轮成功 → **不是任务 XML 坏了，更像「以非任务身份/非提升方式启动」被拒**。需要管理员用任务身份 smoke 一次区分。
3. `StartWhenAvailable` 仍为 `false`（12-04 读 XML 的结论，未变）→ 机器离线/错过窗口后不会自动补跑，这也是 weekly/blog 连续缺轮的放大器。

---

## §5 recovery_plan 汇总（C）

| # | 异常 | 车道 | 动作 | 原因 | 证据命令 |
|---|---|---|---|---|---|
| 1 | 4 commit 未 push（k3 + daily 的 src/报告） | 跨车道 | **retry** | push 返回 5；wrapper exit 被覆盖成 0 | `git log --oneline origin/main..HEAD` / `git push origin main` / `git rev-parse origin/main` |
| 2 | wrapper exit 掩盖 host 收尾失败 | watchdog（host 侧） | **modify_payload** | `.cmd` 的 RC 只取 dsh | `Select-String -Path .hermes\cron-run\ZP-daily-content.cmd -Pattern 'set RC'`（两处应各取一次） |
| 3 | daily/weekly/blog `0x800710E0` | 三条 lane | **request_human** | 启动请求被拒，非计划触发 | `Get-ScheduledTask -TaskName ZP-weekly-meta \| Get-ScheduledTaskInfo` |
| 4 | weekly 12-04 自然轮 MISSING | weekly | **request_human**（下窗 12-11） | 无 wrapper/bus；补投不改判 | `Select-String .hermes\logs\cron-ZP-weekly-meta.log -Pattern '2026/12/04'`（应 0） |
| 5 | blog 12-05 自然轮 MISSING | blog | **request_human**（下窗 12-12） | 同上 | `Select-String .hermes\logs\cron-ZP-blog-deepfix.log -Pattern '2026/12/05'`（应 0） |
| 6 | lane-status in-flight 伪 STALE（第 4 次） | watchdog | **modify_payload** | L316/L333-335 无 in-flight 分支 | `Select-String scripts\lane-status.mjs -Pattern 'STALE'` + 12:05:21 快照 |
| 7 | 白名单还差 2 个组件 | daily | **modify_payload** | `CategoryIndustries.tsx` / `CategoryPillarContent.tsx` 不在 ALLOWED_PATHS | `Select-String scripts\lane-git-commit.py -Pattern 'CategoryIndustries\|CategoryPillarContent'`（应 0） |
| 8 | watchdog 12-07 缺口 | watchdog | **none**（已闭合） | 12-08 轮已产出 | `Get-ChildItem .hermes\logs\2026-12-07-ZP-cron-watchdog.md`（不存在=历史事实） |

**PARTIAL 只提示 NEXT，不重做**：k3 与 daily 的报告都是 PARTIAL 自报，但它们的 DELIVERED 已在盘/已 commit；下一轮**只做** NEXT 项，不回炉重写已交付内容（幂等铁律）。

---

## §6 自进化回写（D：同一异常不重复开单）

`ZP-cron-watchdog-state.json` v6 → **v7**，规则不变：`signature = <lane>|<verdict>|<scheduler_result>`，只有**新的自然轮**复现同签名才 `recurrence_count+1`；同一轮被再次观察只更新 `last_seen / evidence / next_check / result`。

| 签名 | 计数 | 变更 | 依据 |
|---|---|---|---|
| `ZP-daily-content\|BLOCKED\|10` | 1 → **closed** | 关闭 | 12-06 凭据缺失；12-08 两次 preflight 10/10 + dsh 0 |
| `ZP-daily-content\|FAILED\|5` | **new 1** | 新开 | 12-08 18:22 总线 |
| `ZP-k3-review\|BLOCKED` | 3 → **closed** | 关闭 | 12-08 自然轮 dsh 0 + 报告 |
| `ZP-k3-review\|FAILED\|5` | **new 1** | 新开 | 12-08 12:09 总线 |
| `ZP-cron-watchdog\|LANE_ARTIFACTS_UNPUSHED` | 1 → **2** | 更新（P0） | 12-06 是 1 个 docs commit；今天 4 个含 src |
| `ZP-cron-watchdog\|LANE_STATUS_REFRESH_DEGRADED` | 1 → **4** | 更新（P1） | 11-28 / 11-29 / 12-07 / 12-08 in-flight 伪 STALE |
| `ZP-cron-watchdog\|WRAPPER_EXIT_MASKS_FINALIZE` | **new 1** | 新开（P1） | 今日两次 `exit=0` vs 总线 5 |
| `ZP-daily-content\|NF-02-WHITELIST` | **new 1** | 新开（P1） | daily 报告 NEXT①：2 个组件缺 |
| `ZP-daily-content\|NF-01-WHITELIST` | 4 → **closed** | 关闭 | `lane-git-commit.py` L52-61 九条实读 |
| `ZP-weekly-meta\|MISSING` | 1 | 保持 open | 12-04 carry-over，next 12-11 |
| `ZP-blog-deepfix\|MISSING` | 1 | 保持 open | 12-05 carry-over，next 12-12 |
| `ZP-cron-watchdog\|MISSING 2026-12-07` | **new 1 → closed** | 自审后关闭 | 12-08 报告已产出 |
| `ZP-cron-watchdog\|SCHEDULER_MANUAL_START_FAILED_0x800710E0` | 3 → **5** | 更新（watch） | 新增 12-06 09:20:56 / 12-07 19:54:09 |
| `ZP-cron-watchdog\|DUAL_TRIGGER_LAYER` | 3 | 保持 open | 今日 Windows 自然轮恢复；未见同日双跑冲突 |
| `ZP-cron-watchdog\|OVERDUE_BATCH_DELIVERY` | 2 | 保持 open（本轮按点，无新增） | DSH 18:07 按点 |
| `ZP-cron-watchdog\|REPO_DIRTY_NONSRC` | 3 | 保持 open | 工作区仍有大量 `.hermes` M/untracked；`src` 0 |

**不重复开单**：k3 报告里的「posters hub 三套价」是内容层新发现，归 k3 NEXT⑤（K3 决策），本看门狗只在 facts 记一行，不另开异常单；weekly/blog 的「补投 PARTIAL」仍是原单的 evidence，不新开。

---

## §7 锁与并发（E：只报告，不代删）

| 项 | 实况 | 结论 |
|---|---|---|
| `.hermes/locks/lane.lock` | **不存在**（18:22 查）；k3 12:09:38、daily 18:22:11 的日志都有「锁已释放」 | 无残留 |
| `SESSION_LOCK.md` 顶部 | 「✅ 已释放 — 2026-12-08 07:15 Kimi Work 人手会话（四 hub 首屏直答组件独立批 + P0/P1 任务卡）」 | 无活跃持有 |
| 06:35 持有条目 | 位于 07:15 释放条目**之下**，同一会话，已释放 | 不重复计 |
| mtime 异常 | 文件 mtime `2026-12-08 06:38:24`，早于条目所标 `07:15` | 仅记录（标注/写盘不一致），不据此判锁状态 |
| 本会话动作 | 未创建/未删除/未改写任何锁 | 符合「只报告」 |

并发面：今日 k3（12:05）与 daily（18:17）互不重叠；daily 写 `src/data/` 时 `lane.lock` 由 preflight 持有（pid 17356），`src` 收尾后 0 行。**未发现 9-19 式撞车。**

---

## §8 `lane-status` 现状与「为何本会话不刷新」

- 最后一份：`2026-12-08T10:07:16.483Z`，bus **173**，verdict **ATTENTION**，problems **6**；其中 `ZP-daily-content` 仍为 `PENDING`（18:07 快照早于 18:17 轮），`ZP-k3-review` 已为 **FAILED**（18:07 刷新时 12:09 总线已在盘）。**它是「一轮前的快照」，不是今天的完整终态**；今天新增的 daily 18:17 结果（FAILED/push）在下一份刷新前不会进入该文件。
- 12:05:21 那份中间快照（由 k3 preflight 内部触发）把 k3 12-08 写成 `STALE/quarantined`、把 `267009` 列进 problems；**这是 in-flight 误判，不是当天真实终态**。18:07 的刷新已纠正。
- **本会话不执行 `node scripts/lane-status.mjs` 刷新**：本会话非提升，`Get-ScheduledTask` 拒绝访问；刷新会把 4 条 lane 的 `scheduler` 腿写成空 `{}`（12-06 已实测，P1 `LANE_STATUS_REFRESH_DEGRADED`）。**宁可不刷新，也不做证据降级。**
- 给下一轮的刷新输入：本文件 + facts JSON 的 `lanes[]`（daily/k3 的 `wrapper_exit=5`、`head`、`report` 字节数；weekly/blog 的 scheduler 拒绝记录）。

---

## §9 边界与数据诚信

- **未做**：任何 `src/` 读写、commit、push、线上 SEO 探针、GSC 重算、任务创建/修改、锁删除。
- **未改写**：`lane-runs.jsonl`、`lane-status.json`、`coordination-board.json`、`cron-execution-report.md`（host 侧自动追加）、他人报告。
- **判据诚实性**：`wrapper exit=0` 不作成功；报告自报 PARTIAL 不作 host 终态；补投不作自然轮；mtime 不作存活证据；`LastResult` 非 0 不单独判车道失败。
- **数字来源**：所有字节数、时间戳、commit、ahead 计数均来自本会话 `Get-Item` / `git` / 日志原文；无估算、无补造。
- **未接入**：GA4 / 008 询盘 / 订单 / 支付（K3 §0.37 已关闭）；不做排名、CTR、转化结论。

> 本轮是「结果总线看门狗」，不是内容车道：只对账、只给恢复动作、只写状态；内容交付与线上验收分别由 daily / k3 车道执行。
