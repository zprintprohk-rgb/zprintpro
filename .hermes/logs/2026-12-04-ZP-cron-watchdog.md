# 2026-12-04 ZP-cron-watchdog — 週五四方對賬：12-03 主機全天關機 · 12-04 Windows 層 0/2 · DSH 排程 19:47 一次性補投 4 條車道

VERDICT: PARTIAL（本輪看門狗：證據三又四分之三腿 —— 調度器 `LastRunTime/LastTaskResult` 在本沙箱不可查；週五兩條車道 19:47 才開跑 —— daily 19:52:14 已出 BLOCKED 報告、weekly 19:53 仍在飛，不能判 OK。系統面：2 BLOCKED（k3 19:49、daily 19:52，皆 DSH 補投輪自判）+ 1 PENDING（weekly 今日）+ 12-03 五車道全 MISSING（主機停機）+ 1 PENDING 未到點（blog 12-05）；dsh QUOTA 未解）
CONSUMED: `AGENTS.md` §0.35（調度 SSoT / 結果總線 / 判據鐵律 / 8 態）| `.hermes/cron-lanes.json` @19:48（實際 4 lane + watchdog：daily 18:17 / weekly FRI 19:23 / blog SAT 20:17 / k3 12:05 / watchdog 18:07；working copy 與 HEAD `95a1fb6d` 差 9 行時間）| `.hermes/logs/lane-runs.jsonl` @19:51（**169 條 JSON，0 壞行**；末日 **2026-12-02**，12-03/12-04 **0 條**）| `.hermes/logs/lane-status.json` @19:48（**generated 2026-12-02T10:07:04Z = 12-02 18:07**，bus 168，problems 5，verdict ATTENTION；已 2 天未刷新）| `run-context-ZP-{daily-content,weekly-meta,blog-deepfix,k3-review}.json`（12-02 18:17:01 / 11-27 19:23:00 / 11-28 20:17:00 / 12-02 12:05:01，**今日 0 份新 context**）| `.hermes/logs/cron-ZP-*.log`（`run start` / `dsh exit=` / `run end exit=` 全量尾段）| 報告 `2026-12-04-ZP-k3-review.md`（19:49:09）、`2026-12-01-ZP-{daily-content,k3-review,cron-watchdog}.md`、`2026-12-02-*.failure.md`×2、12-03 **無任何車道報告** | `重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md` §12 @19:49 | `SESSION_LOCK.md` 頂部 + `.hermes/locks/` @19:50 | `C:\Windows\System32\Tasks\ZP-daily-content`（任務 XML 實讀）| Windows `System` 事件 6005/6006/1074/12/13 | DSH 排程 `schedule_list` + `.dsh/sessions/--F-zprintpro-nextjs--/` 文件時間戳 | `scripts/switch-zp-trigger-to-dsh-20261201.ps1` 及其 backup/audit 產物缺失
DELIVERED: `.hermes/logs/2026-12-04-ZP-cron-watchdog.md`（本文件，新建）+ `.hermes/logs/ZP-cron-watchdog-state.json`（DUAL_TRIGGER 1→2、新增 OVERDUE_BATCH_DELIVERY / WINDOWS_LAYER_ZERO_RUNS / SCHEDULER_LEG_UNOBSERVABLE / daily FAILED(QUOTA) / k3 BLOCKED、NF-01 2→3、REPO_DIRTY 1→2）；**零 `src/` 寫入、零 commit、零 push、未改寫 `lane-status.json/.md`、未代刪任何鎖**
NEXT: ① **P0（K3-admin）**：先確認 Windows 觸發層為何在機器已開機的 12-04（12:05 k3、18:17 daily）仍 0 運行 —— 需在**管理員/非沙箱會話**執行 §7 的 3 條查詢（本 DSH 會話 4 種查法全被拒，見 §3.4），並決定是否執行 `scripts/switch-zp-trigger-to-dsh-20261201.ps1 -Apply`（**該腳本至今未跑過任何模式**：無 backup 目錄、無 audit json）| ② **P0（K3-admin）**：dsh headless 額度 —— `dsh: QUOTA: Insufficient Balance` 仍是 12-01/12-02 三次 FAILED 的直接原因；今日 DSH 會話跑得通**不代表** headless profile 已恢復，需 headless 側一次受控 smoke | ③ daily/weekly 今日 19:47 的 DSH 補投輪**收尾後**才可用作 12-04 證據；今日 28d 判決門（weekly）只能由該輪出，不得由看門狗代判 | ④ k3 12-05 只做「解 B1–B4 blocker」複探，不排內容（見其報告 §5）| ⑤ 下一輪看門狗：把「DSH 補投延遲」與「Windows 0 運行」並列為必查項；`SCHEDULER_LEG_UNOBSERVABLE` 需改由 wrapper 側（有 RPC 權限）補讀
数据来源: `.hermes/logs/lane-runs.jsonl`（169 條，末日 12-02 `ZP-daily-content-20261202T181708-20360` FAILED / dsh 1 / wrapper 1）· `.hermes/logs/cron-ZP-*.log` 原始 `run start` / `dsh exit=` / `run end exit=`（k3 12-02 `12:05:01.52→12:05:16.31 exit=1`；daily 12-02 `18:17:01.51→18:17:09.08 exit=1`；watchdog 12-02 `18:07:01.42→18:07:15.43 exit=1`；weekly 11-27 `19:23:00→19:32:09.30 exit=0`；blog 11-28 `20:17:00→20:22:58.52 exit=0`）· wrapper 內 `dsh: QUOTA: Insufficient Balance (request_id: …)` 原文（daily 7 次 / k3 4 次 / gsc-feedback 5 次）· Windows `System` 事件：關機 6006 @**2026-12-02 22:39:04**、1074 @22:38:49（StartMenuExperienceHost 發起）、Kernel-General 13 @22:39:12；開機 Kernel-General 12 @**2026-12-04 02:12:52**、6005 @02:13:06、Wininit 12 @02:13:03 · `net statistics workstation`「Statistics since 2026/12/4 2:13:06」· 排程任務 XML `C:\Windows\System32\Tasks\ZP-daily-content`（StartBoundary `2026-11-25T10:17:00Z`、Trigger Enabled=true、Settings Enabled=true、`StartWhenAvailable=false`、`MultipleInstancesPolicy=IgnoreNew`、`LogonType=S4U`、`RunLevel=HighestAvailable`）· DSH `schedule_list` 四条 `lastDelivery`（scheduledAt → deliveredAt：k3 `04:05Z→11:47:04Z`、watchdog `10:07Z→11:47:04Z`、daily `10:17Z→11:47:04Z`、weekly `11:23Z→11:47:05Z`；blog 下次 `2026-12-05T12:17Z`，無 lastDelivery）· `git rev-parse HEAD = origin/main = 9b15b3a3`（2026-12-01 12:12:41，之後 0 commit）· `git status --porcelain -- src/` = 0 行、dirty 總數 101 · 檔案 mtime 實查（12-03 全 repo mtime = **0 個**；12-04 `.hermes/logs` 新檔 7 個）· **無估算、無編造數字；未做線上探針（非 watchdog 職責）；未把「有 Next 時間」當「已運行」**

---

## §0 一句話結論

1. **12-03 五車道全部 MISSING，原因是主機停機，不是車道故障**：`System` 事件顯示 **2026-12-02 22:39:04 正常關機**（使用者由開始菜單發起）→ **2026-12-04 02:12:52 開機**。整個 12-03 機器不在線，且全 repo  **0 個檔案 mtime 落在 12-03**（雙方法一致）。任務 XML `StartWhenAvailable=false` → 錯過的觸發點不會補跑。
2. **12-04 機器在線（02:12 起），但 Windows 觸發層 0/2**：12:05 k3、18:17 daily 兩個應觸發點都**沒有** wrapper `run start`、**沒有** bus 行、**沒有** 當日報告。這是本輪最需要 K3-admin 處理的異常（不是「關機」能解釋的部分）。
3. **今日 4 條車道確實跑了，但走的是 DSH 排程，且在 19:47 同一秒批量補投**：k3 `12:05` 延遲 **7h42m**、watchdog `18:07` 延遲 **1h40m**、daily `18:17` 延遲 **1h30m**、weekly `19:23` 延遲 **24m**。四條 `deliveredAt` 落在 `19:47:04.069Z–19:47:05.419Z`（1.35 秒內）→ 典型的**積壓補投**，不是按時刻自然輪。
4. **截至 19:53 的實際產出**：k3-review **19:49:09** 落 `2026-12-04-ZP-k3-review.md`（16026 B，VERDICT=**BLOCKED**，四欄 + 數據來源齊）+ `independent-verify-2026-12-04.json`；daily-content **19:52:14** 落 `2026-12-04-ZP-daily-content.md`（20508 B，VERDICT=**BLOCKED**，四欄齊）+ `gsc-2026-12-04-recount.json`（7427 B）+ 帳本 `update_log` 追加；weekly-meta 19:48 已產 `periodic-review-{weekly,monthly}-2026-12-04.{json,md}` 與 `learning-candidates.jsonl`（0 B），19:53:41 再落 `2026-12-04-ZP-weekly-meta-hold-state.json`（8829 B，自判 `verdict: PARTIAL`、`run_mode: manual_session_via_dsh_schedule`），**車道 `.md` 報告仍未落**。→ k3/daily 判 **BLOCKED**（皆自判，非看門狗代判），weekly 暫判 **PENDING**，一律不判 OK。
5. **今日 4 條車道都沒有走 preflight**：無新 `run-context-*.json`（最新仍是 12-02）、無 `lane.lock`、`lane-runs.jsonl` 無 12-04 行。也就是說今日的產出**不會自動進結果總線**，也不會被 host 側 `lane-git-commit.py` commit/push。
6. **dsh 額度未解**：12-01 18:20 daily、12-02 12:05 k3、12-02 18:17 daily 三次 `FAILED`，wrapper 原文都是 `dsh: QUOTA: Insufficient Balance`。今日 DSH 會話能跑（另一條可用 key），**不能**反推 headless profile 已恢復。
7. **看門狗自身本輪 PARTIAL**：四方對賬只完成三腿半 —— 調度器腿在本沙箱 4 種查法全被拒（§3.4），只能引用 12-02 18:07 的舊快照，不得當作 12-04 事實。

---

## §1 四方對賬（A）

四方 = ① 調度器 `LastRunTime / LastTaskResult / Next` ② wrapper 日誌該輪 `dsh exit=` / `run end exit=` ③ `lane-runs.jsonl` 該車道該日記錄 ④ 該日期報告是否存在且首段含 `VERDICT / CONSUMED / DELIVERED / NEXT`。

> ① 列說明：本會話**無法**查調度器（§3.4），下表 ① 一律標為 **「不可查 + 12-02 18:07 舊快照」**，不作今日判據。

| 車道 | ① 調度器（本會話不可查；括號為 12-02 18:07 舊快照） | ② wrapper 日誌 | ③ lane-runs 記錄 | ④ 當日/前一日報告 | 判定 |
|---|---|---|---|---|---|
| **ZP-daily-content** | 不可查（Last `2026-12-02 18:17:08` / Result **1** / Next `2026-12-03 18:17` —— Next 已過期未前移） | 末次 `run start 2026/12/02 18:17:01.51` → `QUOTA` → `dsh exit=1` → `run end 2026/12/02 18:17:09.08 exit=1`；**12-03 / 12-04 無 `run start`** | 末條 `ZP-daily-content-20261202T181708-20360` FAILED（dsh 1 / wrapper 1 / pushed false / head `9b15b3a3`）；**12-03 = 0 條、12-04 = 0 條** | 12-03 **無**；12-04 **有** `2026-12-04-ZP-daily-content.md`（20508 B，19:52:14；`VERDICT: BLOCKED` L3 / `CONSUMED` L4 / `DELIVERED` L5 / `NEXT` L6 / 數據來源 L7）+ `gsc-2026-12-04-recount.json` | **12-03 MISSING**（主機停機）／**12-04 BLOCKED**（DSH 輪自判，非看門狗代判） |
| **ZP-weekly-meta** | 不可查（Last `2026-11-27 19:23:00` / Result 0 / Next **`2026-12-04 19:23`** —— 今日到期） | 末次 `19:23:00` → `run end 2026/11/27 19:32:09.30 exit=0`；**今日無 `run start`** | 末條 `ZP-weekly-meta-20261127T193209-1272` PARTIAL（dsh 0 / wrapper 0 / pushed true / head `a9f7c72d`）；**12-04 = 0 條** | **無 `2026-12-04-ZP-weekly-meta.md`**；有 `periodic-review-weekly-2026-12-04.{json(60559B),md(12804B)}` @19:48:09、`periodic-review-monthly-*` @19:48:11、`2026-12-04-ZP-weekly-meta-hold-state.json`（8829 B @19:53:41，自判 `verdict: PARTIAL`）—— 均為工作產物/中間態，非車道報告 | **12-04 PENDING**（DSH 輪仍在跑；hold-state 自判 PARTIAL，待 `.md` 落盤後以報告為準） |
| **ZP-blog-deepfix** | 不可查（Last `2026-11-28 20:17:00` / Result 0 / Next **`2026-12-05 20:17`**） | 末次 `20:17:00` → `run end 2026/11/28 20:22:58.52 exit=0`；今日無 `run start`（未到點） | 末條 `ZP-blog-deepfix-20261128T202258-24640` PARTIAL（dsh 0 / wrapper 0 / pushed true / head `ef51b830` / files 3）；12-03/12-04 = 0 條 | 12-03 無；12-04 無（未到點） | **PENDING**（未到點，12-05 20:17） |
| **ZP-k3-review** | 不可查（Last `2026-12-02 12:05:01` / Result **1** / Next `2026-12-03 12:05`） | 末次 `run start 2026/12/02 12:05:01.52` → `QUOTA` → `dsh exit=1` → `run end 2026/12/02 12:05:16.31 exit=1`；**12-03 / 12-04 無 `run start`** | 末條 `ZP-k3-review-20261202T120516-44132` FAILED（dsh 1 / wrapper 1）；**12-03 = 0、12-04 = 0** | **有** `2026-12-04-ZP-k3-review.md`（16026 B，19:49:09；`VERDICT: BLOCKED` L3 / `CONSUMED` L4 / `DELIVERED` L5 / `NEXT` L6 / 數據來源 L7）+ `independent-verify-2026-12-04.json`（4122 B，19:48:38） | **BLOCKED**（今日 DSH 輪有報告；Windows 輪 MISSING） |
| **ZP-cron-watchdog（自身）** | 不可查（12-02 快照 `Running` / Result `267009`=0x41301 運行中 / Next `2026-12-03 18:07`） | 末次 `run start 2026/12/02 18:07:01.42` → `run end 2026/12/02 18:07:15.43 exit=1`（6 條告警的設計行為）；**12-03 / 12-04 無 run start** | 腳本型不寫 bus；12-03/12-04 = 0 行 | 本文件（19:5x 新建）；12-02 **無** watchdog 報告（腳本只寫 alerts，見 §3.2） | **PARTIAL**（產物在，調度器腿不可查） |

**四件交叉結論**：
- 12-03：②③④ 三者同時為空，且主機當時不在線 → **MISSING（外部停機）**，不是「跑了沒寫報告」。
- 12-04 Windows 層：②③④ 同時為空，但主機在線 → **應觸發而未觸發**，屬 P1 調度異常（非 MISSING 的自然原因）。
- 12-04 DSH 層：①②③ 都空，④ 有 k3（19:49）與 daily（19:52）報告、weekly 有工作產物 → **DSH 補投輪真實存在**，但**繞過 preflight / 鎖 / 總線**。

---

## §2 判定與 recovery_plan（B/C）

| 對象 | 判定 | recovery.action | 理由 | 證據命令（可複製） |
|---|---|---|---|---|
| ZP-daily-content **12-03** | **MISSING** | `retry` | 主機停機導致應觸發點不存在；機器已於 12-04 02:12 恢復，下一自然輪 12-05 18:17 即可 | `Get-WinEvent -FilterHashtable @{LogName='System';Id=6006,1074,12} -MaxEvents 6` |
| ZP-daily-content **12-04** | **BLOCKED** | `request_human` | 其報告 19:52:14 自判 BLOCKED，阻斷鏈與 k3 同源：無 12-04 preflight/鎖、Windows 12-03/12-04 零運行、dsh QUOTA、GSC 無 12-04 檔（最新 11-28）、白名單未解、驗收車道同日 BLOCKED；零 `src/` | `Get-Content .hermes\logs\2026-12-04-ZP-daily-content.md -TotalCount 8` |
| ZP-weekly-meta **12-04** | **PENDING** | `none` | 今日為週五 28d 判決日；19:47 補投後 19:48 已產 `periodic-review-*`、19:53:41 落 `hold-state.json`（自判 PARTIAL），但車道報告至 19:54 未落 → 以報告為準，看門狗不代判 | `Get-ChildItem .hermes\logs\*weekly-meta*2026-12-04*` |
| ZP-blog-deepfix **12-04** | **PENDING** | `none` | 未到點（12-05 20:17）；11-28 PARTIAL 的 NEXT 順延 | `Get-Content .hermes\logs\cron-ZP-blog-deepfix.log -Tail 3` |
| ZP-k3-review **12-04** | **BLOCKED** | `request_human` | 其報告自判 BLOCKED，4 個 blocker 全部需人：B1 調度零運行、B2 dsh 額度、B3 GSC 無 12-04 檔、B4 白名單 9 路徑 | `Get-Content .hermes\logs\2026-12-04-ZP-k3-review.md -TotalCount 45` |
| ZP-k3-review **12-02** | **FAILED** | `request_human` | `dsh: QUOTA: Insufficient Balance`（wrapper 原文），非 payload 問題，重試同一 key 必再失敗 | `Select-String .hermes\logs\cron-ZP-k3-review.log -Pattern 'QUOTA|dsh exit'` |
| ZP-daily-content **12-01 / 12-02** | **FAILED** | `request_human` | 同額度原因：daily 自身 2 次，跨車道（含 12-02 k3）共 3 次，屬同一根因 | 同上 |
| ZP-k3-review **11-27** | **BLOCKED**（歷史） | `retry`（已自然恢復） | 11-27 `build-coordination-board exited 1` 已在當日 in-run 修復；11-28 起恢復 PARTIAL，**本輪不重開單** | `Select-String .hermes\logs\2026-11-27-ZP-k3-review.md -Pattern 'build-coordination'` |
| ZP-daily-content **11-26 / 11-27** | **STALE**（歷史，已隔離） | `retry`（已被 11-28 起 3 次 PARTIAL 覆蓋） | `lane-status` 將兩日標 STALE/quarantined；後續 11-28/29/30 均有真實交付 → 不重複開單 | `node scripts/lane-status.mjs --days=8`（生成端，非看門狗代跑） |
| ZP-cron-watchdog（本輪） | **PARTIAL** | `modify_payload` | 調度器腿不可查 + weekly 仍在飛；下一輪需由具 RPC 權限的 wrapper 側補讀 `LastTaskResult` | §7 三條查詢 |

**PARTIAL 只提示 NEXT、不重做 DELIVERED**：weekly 11-27 的 NEXT（28d 判決 + 11-18 desc 14d 讀數）與 blog 11-28 的 NEXT ①–⑤ 均保留，由今日/12-05 的自然輪接續；本文件不重述、不代做。

---

## §3 觸發層證據鏈

### 3.1 主機時間線（System 事件，雙方法）

| 時間 | 事件 | 來源 |
|---|---|---|
| 2026-12-02 22:38:49 | 使用者由 `StartMenuExperienceHost` 發起關機 | Event 1074（User32） |
| 2026-12-02 22:39:04 | 事件日誌服務停止 | Event 6006 |
| 2026-12-02 22:39:12 | 作業系統關閉（`2026-12-02T14:39:12Z`） | Kernel-General 13 |
| **2026-12-04 02:12:52** | 作業系統啟動（`2026-12-03T18:12:52Z`） | Kernel-General 12 |
| 2026-12-04 02:13:06 | 事件日誌服務啟動（`net statistics` 同秒） | Event 6005 |

→ 12-03 **全天不在線**；12-04 02:12 起在線。旁證：全 repo 12-03 mtime 檔案數 = **0**。

### 3.2 Windows 觸發層：12-02 18:17 之後 0 運行

- wrapper 最後四行 `run end`：k3 `2026/12/02 12:05:16.31 exit=1`、watchdog `2026/12/02 18:07:15.43 exit=1`、daily `2026/12/02 18:17:09.08 exit=1`、weekly `2026/11/27 19:32:09.30 exit=0`、blog `2026/11/28 20:22:58.52 exit=0`。
- 12-02 之後 `cron-execution-report.md` 末條仍是 `2026-12-02 18:17:08 ZP-daily-content FAILED(dsh)`。
- 12-02 的 watchdog 腳本輪**沒有寫 `.md` 報告**（只 append `cron-watchdog-alerts.md` 6 條 + `lane-status`），這是已知腳本行為，不是本輪缺檔。
- 任務定義仍在且啟用：`C:\Windows\System32\Tasks\ZP-daily-content` 實讀 → Trigger `Enabled=true`、Settings `Enabled=true`、`StartWhenAvailable=false`、`MultipleInstancesPolicy=IgnoreNew`。主機為台式機（`BatteryChargeStatus=NoSystemBattery`、`PowerLineStatus=Online`）→ `DisallowStartIfOnBatteries=true` **不適用**。
- `scripts/switch-zp-trigger-to-dsh-20261201.ps1` **從未執行過任何模式**：`backup` 目錄不存在、`trigger-switch-dsh-20261201-audit.json` 不存在 → Windows 任務不是被該腳本關掉的。

### 3.3 DSH 排程層：19:47:04–05 一次性補投 4 條

| 車道 | scheduledAt（本地） | deliveredAt（本地） | 延遲 | 目標 |
|---|---|---|---|---|
| ZP-k3-review | 12-04 **12:05:00** | **19:47:04** | **7h42m04s** | 常駐會話 `session-74b32d9e` |
| ZP-cron-watchdog | 12-04 **18:07:00** | **19:47:04** | **1h40m04s** | 新會話 `session-ab967e49`（本輪） |
| ZP-daily-content | 12-04 **18:17:00** | **19:47:04** | **1h30m04s** | 新會話 `session-307c386f` |
| ZP-weekly-meta | 12-04 **19:23:00** | **19:47:05** | **24m05s** | 新會話 `session-1b41a4b3` |
| ZP-blog-deepfix | 下次 **12-05 20:17** | 尚無 delivery | — | 未到點 |

- 四條在 **1.35 秒內**全部投遞 → 積壓補投，非按時刻輪轉。
- `.dsh/sessions/--F-zprintpro-nextjs--/` 19:47 起 4 個會話檔同時活躍（最後寫入落在 19:49–19:51），與上述四個目標一致。
- **代價**：這 4 條都不跑 `lane-preflight.py` → 不搶 `lane.lock`、不寫 `run-context`、不寫 `lane-runs`，且 host 側 `lane-git-commit.py` 不會替它們 commit/push。今日若 daily 真的寫 `src/`，**與同時在跑的 weekly / k3 之間沒有任何互斥保護**（§0.35.7 雙條件在 DSH 會話裡不會被檢查）。

### 3.4 調度器 leg 為何不可查（本輪證據邊界，逐條實測）

| 方法 | 結果 |
|---|---|
| `Get-ScheduledTask` / `Get-ScheduledTaskInfo` | `拒绝访问`（HRESULT 0x80041003） |
| `schtasks /query /tn ZP-*` | `ERROR: The system cannot find the path specified.`（exit 1） |
| COM `Schedule.Service.Connect()` | `0x80070003`（The system cannot find the path specified） |
| `reg query HKLM\...\Schedule\TaskCache\Tree\ZP-daily-content` | `ERROR: Access is denied.` |
| `Microsoft-Windows-TaskScheduler/Operational` | `IsEnabled = False`（系統預設關閉，RecordCount 空）→ 無事件可作證 |

→ 這是 **DSH 沙箱對 RPC / 命名管道 / HKLM 的限制**，不是調度器本身故障的證據；因此本輪**不**宣稱「調度器 LastResult=1」，只宣稱「wrapper/bus/報告三件為空」。補讀必須在管理員/非沙箱會話做。

---

## §4 自進化回寫（D）

> 口徑沿用 v2：signature = `<lane>|<verdict>|<scheduler_result>`；只有**新的自然輪**復現同簽名才 `recurrence_count+1`，同一輪被下一輪再觀察只更新 `last_seen/evidence/next_check`。本輪為第一次記錄 12-01/12-02 的 FAILED（12-01 那輪狀態檔更新於 18:18，早於 18:20 的 daily FAILED），故按**兩次已發生的自然輪**計 2。

| signature / 事件 | 類型 | recurrence | last_seen | next_check | result |
|---|---|---|---|---|---|
| `ZP-cron-watchdog|DUAL_TRIGGER_LAYER` | systemic P0 | **1 → 2** | 2026-12-04 19:52 | 2026-12-05 18:07 | 今日升級形態：Windows 層 0 運行、DSH 層獨跑並補投；兩層仍未二選一 |
| `ZP-cron-watchdog|OVERDUE_BATCH_DELIVERY` | trigger P1（新） | **1** | 2026-12-04 19:47 | 2026-12-05 18:07 | 4 條車道 1.35 秒內補投，最大延遲 7h42m；期間 0 產出可歸因 |
| `ZP-cron-watchdog|WINDOWS_LAYER_ZERO_RUNS` | trigger P1（新） | **1** | 2026-12-04 18:17（應觸發點） | 2026-12-05 18:17 | 機器在線仍 0/2；12-03 由停機解釋，12-04 不能 |
| `ZP-cron-watchdog|SCHEDULER_LEG_UNOBSERVABLE` | evidence P2（新） | **1** | 2026-12-04 19:50 | 2026-12-05 18:07 | 4 種查法全拒；四方對賬退化为三方，需 wrapper 側補讀 |
| `ZP-daily-content|FAILED`（QUOTA；併入 12-04 BLOCKED） | lane P0（新） | **2**（12-01、12-02） | 2026-12-04 19:52 | 2026-12-05 18:17 | 同一根因 `QUOTA: Insufficient Balance`；12-04 補投輪自判 BLOCKED 屬同一阻斷鏈，**併入本單不另開** |
| `ZP-k3-review|BLOCKED` | lane P1（新） | **1** | 2026-12-04 19:49 | 2026-12-05 12:05 | 4 blocker 全需人；今日 DSH 輪已交付 BLOCKED 報告 |
| `ZP-k3-review|PARTIAL` | lane P2 | 3（不變） | 2026-12-01 12:13 | 2026-12-05 12:05 | 被今日 BLOCKED 簽名取代，**不重開單**；有真實交付，僅跟 NEXT |
| `ZP-weekly-meta|PARTIAL` | lane P2 | 1（不變） | 2026-12-01 18:07 | 2026-12-05 18:07 | 今日輪在飛，未產生新完成輪 → 不計數 |
| `ZP-blog-deepfix|PARTIAL` | lane P2 | 1（不變） | 2026-12-01 18:07 | 2026-12-05 20:17 | 未到點 |
| `ZP-daily-content|NF-01-WHITELIST` | precondition P1 | **2 → 3** | 2026-12-04 19:49 | 2026-12-05 12:05 | k3 今日報告 B4 仍在，且註明「連續第 4 天」；host 側未動 |
| `ZP-cron-watchdog|REPO_DIRTY_NONSRC` | hygiene P2 | **1 → 2** | 2026-12-04 19:51 | 2026-12-05 18:07 | dirty 101 項、`src/` 0；`cron-lanes.json` 仍與 HEAD 差 9 行時間 |
| `ZP-k3-review|UNATTRIBUTED_SCRIPT_COMMIT` | attribution low | 1（不變） | 2026-12-01 18:15 | 2026-12-05 12:05 | 無新證據，維持 |

**已關閉（沿用，不重開）**：`ZP-blog-deepfix|MANUAL_ROUND_UNPUSHED`（11-30 關）、`ZP-k3-review|UNPUSHED_DOCS`（12-01 關）。

---

## §5 鎖檢查（E）

| 檢查 | 結果 | 處置 |
|---|---|---|
| `.hermes/locks/lane.lock` | **不存在**（`.hermes/locks/` 目錄空，19:50 查） | 無殘留可報；不代建、不代刪 |
| `SESSION_LOCK.md` 人工鎖 | 頂部 = **2026-11-30 03:35 已釋放**（DSH 主會話，P0-4）；往下依次為 11-29 已釋放記錄 → **當前無生效人工鎖** | 只報告，不改寫 |
| 今日 DSH 車道是否持鎖 | **否**：4 條車道 19:47 開跑，無 preflight、無 lock 檔 | 並發風險見 §3.3；本輪不代為搶鎖 |

---

## §6 lane-status 更新所需事實（給生成端，非本輪代跑）

```text
bus_records            = 169 (JSON 0 壞行; 末條 ZP-daily-content-20261202T181708-20360 FAILED)
bus_days_present       = 2026-11-28(4) 11-29(2) 11-30(2) 12-01(2) 12-02(2)
bus_days_missing       = 2026-12-03, 2026-12-04
lane_status_snapshot   = generated 2026-12-02T10:07:04Z (12-02 18:07) -> STALE 2 天
run_context_latest     = daily 12-02 18:17:01 | weekly 11-27 19:23:00 | blog 11-28 20:17:00 | k3 12-02 12:05:01
reports_12_03          = NONE
reports_12_04          = 2026-12-04-ZP-k3-review.md (19:49:09, BLOCKED, 四欄齊)
head                   = 9b15b3a3 (2026-12-01 12:12:41) = origin/main; 之後 0 commit
dirty                  = 101 總; src/ = 0
```

建議寫入（依 §0.35.4 三方證據，**不含**不可查的調度器腿）：

| lane | 2026-12-03 | 2026-12-04 | 建議 state |
|---|---|---|---|
| ZP-daily-content | `MISSING`（主機停機） | `BLOCKED`（報告自判） | missing / blocked |
| ZP-weekly-meta | `MISSING`（非排程日，不計） | `PENDING`（hold-state 自判 PARTIAL；`.md` 報告未落） | pending |
| ZP-blog-deepfix | `MISSING`（非排程日，不計） | `PENDING`（未到點） | pending |
| ZP-k3-review | `MISSING`（主機停機） | `BLOCKED`（報告自判） | blocked |
| ZP-cron-watchdog | `MISSING`（主機停機） | `PARTIAL`（本文件；調度器腿不可查） | completed(partial) |

> 註：`lane-status.mjs` 只認 `lane-runs.jsonl` + 當日報告，**看不到 DSH 補投輪**。若要讓 12-04 的 k3 BLOCKED 進總線，必須由該輪自行補寫 bus 行（含 `trigger=dsh-schedule`），或由 host 側人工補錄；**看門狗不代寫他人 bus 行**。

---

## §7 證據命令（管理員/非沙箱會話執行）

```powershell
# 1) 調度器四件（本會話被沙箱拒，需提升會話）
Get-ScheduledTask -TaskName 'ZP-*' |
  ForEach-Object { $_ | Get-ScheduledTaskInfo } |
  Select-Object TaskName,LastRunTime,LastTaskResult,NextRunTime

# 2) 12-02 關機 → 12-04 開機（已在沙箱內跑通，可複現）
Get-WinEvent -FilterHashtable @{LogName='System';Id=6005,6006,1074,12,13} -MaxEvents 12 |
  Select-Object TimeCreated,Id,ProviderName

# 3) Windows 觸發層是否真的 0 運行（wrapper 端）
Get-ChildItem .hermes\logs\cron-ZP-*.log |
  ForEach-Object { $_.Name; (Select-String $_.FullName -Pattern 'run (start|end)' | Select-Object -Last 2) }

# 4) 總線是否有 12-03/12-04 行
node -e "const fs=require('fs');const L=fs.readFileSync('.hermes/logs/lane-runs.jsonl','utf8').split(/\r?\n/).filter(Boolean);console.log(L.map(s=>JSON.parse(s).fired_at.slice(0,10)).filter(d=>d>='2026-12-03'))"

# 5) 今日產物
Get-ChildItem .hermes\logs\2026-12-04-*, .hermes\logs\periodic-review-*-2026-12-04.* |
  Select-Object LastWriteTime,Length,Name

# 6) 額度是否修復（headless 受控 smoke，勿在生產 wrapper 上跑端到端）
Select-String .hermes\logs\cron-ZP-daily-content.log -Pattern 'QUOTA: Insufficient Balance' |
  Select-Object -Last 1
```

---

## §8 邊界與未驗證項

- **未讀到** `LastRunTime / LastTaskResult`（§3.4）；「Windows 層 0 運行」的結論只建立在 wrapper/bus/報告三件為空 + 主機在線，**不**建立在調度器讀數。
- **未斷言** 12-04 12:05/18:17 為何沒觸發；候選（S4U 登入失敗 / 任務實例佇列 / `StartWhenAvailable=false` + 錯過後不前移 / 被其它管理動作改動）**均未證實**，需 §7 第 1 條回讀。
- **未完成** weekly 今日輪（19:54 仍在跑；daily 19:52:14、k3 19:49:09 已落盤並自判 BLOCKED；weekly 已落 `hold-state.json` 自判 PARTIAL，`.md` 報告未落）。weekly 判定必須等其報告落盤後由下一輪或生成端更新，本文件不代判 OK。
- **未做** 線上探針、未讀 GSC 資料檔、未改 `src/`、未 commit、未 push、未改寫 `lane-status`。
- 12-03 是否「整天停機」由三源推斷（關機 22:39、開機 12-04 02:12、全 repo 12-03 mtime=0）；缺 Windows 電源事件 1 級明細（本會話未取到睡眠/喚醒事件）。
