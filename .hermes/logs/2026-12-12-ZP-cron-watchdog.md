# 2026-12-12 ZP-cron-watchdog — 4 條執行車道 + 看門狗四方對賬：k3 12:05 排程、14:21 才補投（+2h16m12s）；12-11 daily/weekly 都交了四欄報告卻仍不進總線；bus 第 3 天停在 176；ref 口徑糾正（真 ahead 1，不是 3）

VERDICT: **OK（本看門狗輪）／ATTENTION（車隊）**。逐條 = **ZP-daily-content PARTIAL**（12-11 輪：`cccf745b` 已推已部署，報告 26,258 B 四欄齊；缺 preflight／鎖／bus／host 收尾；12-12 18:17 於採樣時未到點 = PENDING）· **ZP-weekly-meta PARTIAL**（12-11 19:23:00.606 按點、報告 45,594 B 四欄齊；缺 bus；下輪 12-18 19:23）· **ZP-blog-deepfix PENDING**（今日 20:17 未到；carry-over PARTIAL：12-06 遲 12h57m56s、缺 bus）· **ZP-k3-review PARTIAL**（12:05 排程 → **14:21:12.224 補投，遲 2h16m12s**；報告 16,222 B 四欄齊 + verify JSON；無 preflight／鎖／bus／host commit）· **ZP-cron-watchdog OK**（18:07:00.186 按點 +0.186s，本報告 + facts 即產出；腳本輪仍停擺）。

CONSUMED: `AGENTS.md` §0.35（調度 SSoT／四方判據鐵律／8 態／recovery_plan）| `.hermes/cron-lanes.json`（**4 條執行車道 + watchdog = 5 實體**；`ZP-gsc-feedback`／`ZP-monthly-matrix` 已於 11-23 併入，列 legacyTasksToRemove；daily 18:17／weekly FRI 19:23／blog SAT 20:17／k3 12:05／watchdog 18:07）| `.hermes/logs/lane-runs.jsonl`（**176 條不變**；**12-10／12-11／12-12 各 0 行**；末條 12-09 daily PARTIAL／pushed／`5dfbc8f0`）| `.hermes/logs/lane-status.json` @ **2026-12-09T12:22:33.009Z（20:22:33 +08；bus 176／problems 7／need_human 7／ATTENTION）**，JSON 本體 `JSON.parse` 通過，**本輪不刷新** | `run-context-*.json`（k3 12-09 12:05:25／daily 12-09 18:17:12／weekly 11-27 19:23:01／blog 11-28 20:17:00，全 stale）| `cron-ZP-k3-review.log`（末次 `run end 2026/12/09 12:09:41 exit=0`；12-10～12-12 命中 0）| `cron-ZP-daily-content.log`（末次 12-09 18:21:41）| `cron-ZP-weekly-meta.log`（末次 11-27 19:32:09）| `cron-ZP-blog-deepfix.log`（末次 11-28 20:22:58）| `cron-ZP-cron-watchdog.log`（末次 12-09 18:07:40 exit=1）| 報告實讀：`2026-12-12-ZP-k3-review.md` 16,222 B @14:23:31、`2026-12-11-ZP-daily-content.md` 26,258 B @19:44:32、`2026-12-11-ZP-weekly-meta.md` 45,594 B @19:31:43、`2026-12-11-ZP-k3-review.md` 16,158 B、`2026-12-11-ZP-cron-watchdog.md` 17,829 B | **DSH `schedule_list`**（5 條 `active`；lastDelivery 逐條實讀，見 §2）| `重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md` §12（五車道職責、四方證據、失敗也寫報告）| `ZP-cron-watchdog-state.json` v10（anomalies 17／watch 4／closed 13）| `.hermes/locks/`（空）、`SESSION_LOCK.md` 頂部 | git 雙方法 + 線上探針 1 URL。

DELIVERED: `.hermes/logs/2026-12-12-ZP-cron-watchdog.md`（本文件）· `.hermes/logs/2026-12-12-ZP-cron-watchdog-facts.json`（機器可讀四方事實，供 `lane-status` 生成器用）· `.hermes/logs/ZP-cron-watchdog-state.json` **v11**（復發更新 5 單、watch item 2 項、**閉合 1 單**、carry-over 3 單更新 next_check）。**零 `src/`、零 commit、零 push；未改寫 `lane-runs.jsonl`／`lane-status.json`／他人報告；未刪任何鎖；未新建或修改任何定時任務。**

NEXT: ①（**host，P0 復發第 3 輪**）把 DSH 輪接回結果總線：5 條 DSH 車道收尾必須跑 `python scripts/lane-preflight.py --lane <lane>` + `python scripts/lane-git-commit.py`；否則每輪只有「報告 + 未跟蹤檔」，`lane-runs` 永遠停在 176。②（**host，P0**）`lane-status.mjs`／`cron-watchdog.py` 觸發腿仍 Windows-only；需新增 DSH 腿（`next`／`lastDelivery`）或明確標 `TRIGGER=DSH`。③（**host，P0**）k3 12-12 遲到 2h16m12s 屬主機休眠後補投；查主機電源／喚醒排程，避免固定排程被推遲（不影響報告真實性）。④（**daily 今日 18:17 輪，P1**）收尾先寫 `<YYYY-MM-DD>-ZP-daily-content.md`（四欄）再寫 evidence；`delivered_files` 逐項 `Test-Path` 後才可列入（12-10 缺報告單已於本輪閉合，閘門保留）。⑤（**K3-admin，P0**）不要 `Enable-ScheduledTask` 回退：DSH 5 條仍 active，會同車道雙跑；若確需回退，先停 DSH 再 `-Rollback`。⑥（**host，P1**）push 債：真 ahead **1**（`bc5e9b22` docs-only）+ 24 項未跟蹤輪產物；下次 push 窗口（≥10min，§0.25.11）一併帶出，禁為看門狗自身產物單獨連推。⑦（**blog 今日 20:17 輪，P1**）現有 5 處客戶可見內部引用未清（k3 12-12 §0.5），本輪只記錄不代改。⑧（**watchdog 自身，P2**）腳本輪停擺＝自動告警停擺；本輪為 prompt 輪人工對賬，未代寫 `cron-watchdog-alerts.md`。

数据来源: 觸發層 = DSH `schedule_list` 5 條 `active`（daily last 2026-12-11T10:17:00.116Z／next 2026-12-12T18:17+08；weekly last 2026-12-11T11:23:00.606Z／next 12-18 19:23；blog last 2026-12-06T01:14:56.748Z／next 今日 20:17；k3 last **2026-12-12T06:21:12.224Z**／next 12-13 12:05；watchdog last 2026-12-12T10:07:00.186Z）· Windows 腿 = 非提升 `Get-ScheduledTask -TaskName 'ZP-*'` **無任何返回行**（讀不到，不編造 LastRun/LastResult）；第二方法 = `C:\Windows\System32\Tasks\ZP-*` 5 份 XML **全部 `<Enabled>false</Enabled>`、mtime 2026-12-09 20:20:47**，與 `trigger-switch-dsh-20261201-audit.json`（apply=true 12-09 20:20:51）一致，屬 K3 12-09 拍板的設計 · 運行面 = `lane-runs.jsonl` 176（12-10/11/12 = 0）、4 份 wrapper log 末次 run 時間、4 份 `run-context` mtime · 產物 = 12-12 k3 16,222 B（四欄齊）+ `independent-verify-2026-12-12.json`；12-11 daily 26,258 B + `cccf745b`；12-11 weekly 45,594 B · git = HEAD `bc5e9b22`／**`origin/main` `cccf745b` → 真 ahead 1**／`origin_ssh/main` `a8963055` 為未 fetch 陳舊 ref → 表面 ahead 3（**雙方法否證**：`merge-base --is-ancestor cccf745b origin/main` exit 0；線上 ja PDP 無 `{PRODUCT_NAME}`）／`src/` 0 行／dirty 121／untracked 105（車道產物 24）· 鎖 = `.hermes/locks/` 空、`SESSION_LOCK.md` 頂部 12-08 07:15 已釋放。**無估算、無補造數字；未做排名/CTR 結論；未把「有 next 時間」當「已運行」，未把自報當交付。**

---

## §1 口徑先校正：今天是「4 條執行車道 + 1 監督」，不是 5 條執行

`cron-lanes.json` 現有 **4 條執行車道**（daily-content／weekly-meta／blog-deepfix／k3-review）+ watchdog；`ZP-gsc-feedback` 與 `ZP-monthly-matrix` 已於 2026-11-23 分別併入 daily 與 weekly，列在 `legacyTasksToRemove`。歷史報告與 prompt 仍寫「五車道」，本報告沿用「五實體」說法但不再把已退役的兩條當在跑車道。

| 實體 | 排程 | 本輪角色 |
|---|---|---|
| ZP-daily-content | 每日 18:17 | 內容／真值／帶錢詞 |
| ZP-weekly-meta | 週五 19:23 | 週復盤／月度首週五 |
| ZP-blog-deepfix | 週六 20:17 | 深度 Blog |
| ZP-k3-review | 每日 12:05 | 獨立驗收／次日派單 |
| ZP-cron-watchdog | 每日 18:07 | 四方對賬／告警（本輪） |

---

## §2 四方對賬（A）

> 四方 = ① 觸發層（今日取 DSH `lastDelivery/scheduledAt`）② wrapper `run start`／`dsh exit`／`run end` ③ `lane-runs.jsonl` 當期行 ④ 當期報告存在且首段四欄齊。**mtime、自我播報、wrapper exit=0 均不得單獨作成功證據。**

| 實體 | ① 觸發層（DSH） | ② wrapper | ③ lane-runs | ④ 當期報告 | 判定 |
|---|---|---|---|---|---|
| **ZP-daily-content** | active；last **12-11 18:17:00.116 按點**；next **今日 18:17**（18:08 採樣未到） | 無 `run start`；末次 12-09 `18:17:02 → 18:21:41 exit=0` | 12-11 **0 行** | `2026-12-11-ZP-daily-content.md` **26,258 B @19:44:32**，四欄齊；12-12 未到 | **PARTIAL**（12-11）／**PENDING**（今日） |
| **ZP-weekly-meta** | active；last **12-11 19:23:00.606 按點**；next 12-18 19:23 | 無 `run start`；末次 11-27 19:32:09 | 12-11 **0 行** | `2026-12-11-ZP-weekly-meta.md` **45,594 B @19:31:43**，四欄齊 | **PARTIAL**（缺總線；本週輪完成） |
| **ZP-blog-deepfix** | active；last **12-06 01:14:56.748Z（+12h57m56s）**；next **今日 20:17**（未到） | 無 `run start`；末次 11-28 20:22:58 | 0 行 | 12-12 未到；carry-over `2026-12-06-ZP-blog-deepfix.md` 18,586 B 四欄齊 | **PENDING**（今日）／carry-over **PARTIAL** |
| **ZP-k3-review** | active；**scheduled 12:05 → delivered 14:21:12.224（+2h16m12s）**；next 12-13 12:05 | 無 `run start`；末次 12-09 12:09:41 | 12-12 **0 行** | `2026-12-12-ZP-k3-review.md` **16,222 B @14:23:31**，四欄齊 + verify JSON | **PARTIAL**（真交付、遲到、缺總線） |
| **ZP-cron-watchdog** | active；last **18:07:00.186（+0.186s）**；next 12-13 18:07 | 腳本輪未跑（Windows Disabled）；末次 12-09 18:07:40 exit=1 | 腳本型，不寫 bus | 本文件 + facts JSON | **OK**（按點交付；腳本腿停擺另記） |

**判據紀律**：四條執行車道今日**都沒有 wrapper 輪**（Windows 5 任務自 12-09 20:20:47 停用，屬設計），故不以 wrapper exit 判成敗；daily 12-12 的 PENDING 純因 18:17 未到點，不是缺報；k3 的遲到是**觸發層延遲**，其報告與 verify 均為真交付，故判 PARTIAL 而非 MISSING／FAILED。

---

## §3 本輪兩個重點發現

### 3.1 k3 不是「失敗」，是「遲到 2h16m12s 後補投」

| 事實 | 讀數 | 來源 |
|---|---|---|
| 排程時刻 | 2026-12-12T04:05:00Z = **12:05 +08** | DSH schedule-a06b8b25 `scheduledAt` |
| 實際遞送 | **2026-12-12T06:21:12.224Z = 14:21:12.224 +08** | 同上 `lastDelivery.deliveredAt` |
| 延遲 | **+2h16m12.224s** | 計算 |
| 報告落盤 | `2026-12-12-ZP-k3-review.md` 16,222 B @**14:23:31**（遞送後 2m19s） | 檔案實讀 |
| 四欄 | VERDICT／CONSUMED／DELIVERED／NEXT + 数据来源 全在（§0 前 7 行） | 檔案實讀 |

⇒ 判定 **PARTIAL**：內容真、四欄齊、有 verify JSON；缺的是 preflight／鎖／bus／host commit，以及準點。這是主機休眠後 DSH「只補最新一次」的行為，**不是車道空轉**；也不把 `NextRunTime` 當「已按時跑過」。

### 3.2 ref 口徑糾正：真 ahead = 1，不是 3

| 方法 | 讀數 | 判讀 |
|---|---|---|
| `origin_ssh/main` | `a8963055`（12-09 20:24）→ `bc5e9b22` 表面 **ahead 3** | **陳舊 ref**：該 remote 自 12-09 後未 fetch |
| `origin/main` | `cccf745b`（12-11 18:22:04）→ **ahead 1** | 與部署事實一致 |
| `git merge-base --is-ancestor cccf745b origin/main` | **exit 0** | `cccf745b`（ja 模板變量修復）確在遠端 |
| 線上探針 | `https://zprintpro.com/ja/product/small-batch-stickers/` HTTP 200，正文**無 `{PRODUCT_NAME}`**（實見「本サービスは、国内外 5,000 社以上の法人取引実績があり…」） | 修復**已上線**，反證「ahead 3＝全部未推」的假讀數 |

⇒ 12-11 daily 的 `cccf745b` 是**已推已部署**的真交付（不是「本地未上線」）；未推的只有 `bc5e9b22`（docs 補記）+ 24 項未跟蹤輪產物。**上一輪報告寫「ahead 1」是結論對、依據錯**（它同時引了 `origin_ssh` 的 `a8963055` 與「ahead 1」，兩者不自洽）；本輪以祖先判定 + 線上探針雙方法收口。

---

## §4 觸發層與 `lane-status.json`（仍凍結，本輪不刷新）

- **DSH 5 條全 active**，next／last 見 §2；Windows 5 任務自 2026-12-09 20:20:47 起 `Disabled`（不刪除、5 份 XML 備份、audit `apply=true`），是 K3 拍板的正式切換，不是故障。第二方法（Task XML）本輪實讀：5/5 `<Enabled>false</Enabled>`。
- **非提升進程讀不到調度器**：`Get-ScheduledTask -TaskName 'ZP-*'` 本輪**無返回行**（不以空結果推「任務不存在」，也不編造 LastResult）。
- **`lane-status.json` 停在 2026-12-09T12:22:33.009Z**（bus 176／problems 7／need_human 7／ATTENTION），JSON 本體合法；`trigger_layer` 仍寫 Windows、5 條全 `Disabled`，`Next` 永不前進——7 條 problem 全是停用後的假象。
- **為何不刷新**：`lane-status.mjs` 調度腿是 Windows-only；`--no-sched` 可繞開調度腿，但 bus 12-10/11/12 = 0 行，重生成只會把「DSH 有交付但沒入總線」寫成新的 `MISSING`，是另一種誤導。**本輪只提供刷新所需事實**（`2026-12-12-ZP-cron-watchdog-facts.json` 的 `lane_status.facts_needed_by_generator`），不改檔案。

---

## §5 自進化回寫（state v11，同一異常只更計數，不重複開單）

| signature | status | severity | rc | last_seen | next_check | 本輪變化 |
|---|---|---|---|---|---|---|
| ZP-cron-watchdog&#124;DSH_ONLY_TRIGGER_OFF_BUS | open | P0 | 2 → **3** | 12-12 18:09 | 12-12 18:17 | **復發第 3 輪**：12-11 daily/weekly 四欄報告 + 12-12 k3 報告，bus 仍 176 |
| ZP-cron-watchdog&#124;LANE_STATUS_REFRESH_DEGRADED | open | P1 | 6 → **7** | 12-12 18:09 | 12-13 12:05 | 仍停在 12-09 20:22；第 4 天 |
| ZP-cron-watchdog&#124;LANE_ARTIFACTS_UNPUSHED | open | P1 | 3 → **4** | 12-12 18:09 | 12-12 18:17 | **口徑糾正**：真 ahead 1（非 3）；未跟蹤 24 項 |
| ZP-weekly-meta&#124;DSH_LATE_OFF_BUS | open | P1 | 1 → **2** | 12-12 18:09 | **12-18 19:23** | 12-11 按點交付 + 四欄報告，仍缺 bus |
| ZP-blog-deepfix&#124;DSH_LATE_OFF_BUS | open | P1 | 1 | 12-10 18:12 | **12-12 20:17** | carry-over；今日未到點，不增計數 |
| ZP-daily-content&#124;NF-02-WHITELIST | open | P1 | 1 | 12-12 18:09 | **12-12 18:17** | 紙袋 8 處仍在；白名單仍缺 3 檔 |
| ZP-blog-deepfix&#124;SRC_WRITE_WITHOUT_LOCK | open | P2 | 1 | 12-06 09:45 | 12-12 20:17 | carry-over，未復發 |
| ZP-cron-watchdog&#124;WRAPPER_EXIT_MASKS_FINALIZE | open | P1 | 1 | 12-09 12:09 | null（休眠） | Windows 停用期間不暴露；回退前必須修 `.cmd` RC 傳遞 |
| **ZP-daily-content&#124;REPORT_MISSING_SELF_CLAIMED** | **closed** | P1 | 1 | 12-12 18:09 | — | **閉合**：12-11 輪已按契約先寫 26,258 B 四欄報告，未再自報不存在檔；12-10 缺報告保留為史實不改寫 |
| watch: ZP-cron-watchdog&#124;OVERDUE_BATCH_DELIVERY | open | P1 | 2 → **3** | 12-12 18:09 | 12-12 18:17 | k3 +2h16m12s；單條補投，非積壓 |
| watch: ZP-cron-watchdog&#124;REPO_DIRTY_NONSRC | open | medium | 4 → **5** | 12-12 18:09 | 12-12 18:17 | dirty 121／src 0／untracked 105 |

**未重複開單**：DSH 未接總線只把 rc 2→3；lane-status 凍結只把 rc 6→7；push 債只把 rc 3→4 並改正 ref 口徑；k3 遲到併入既有 `OVERDUE_BATCH_DELIVERY`（trigger_latency），不新開。

---

## §6 鎖與倉庫（只報告，不代刪）

- **`lane.lock`**：`.hermes/locks/` **空**，無殘留（`Test-Path .hermes/locks/lane.lock` = False）。
- **`SESSION_LOCK.md`**：頂部為 2026-12-08 07:15「已釋放」（Kimi Work 人手會話，commit `87753d70` 已 push，12 URL 探針 PASS）；其下 12-08 06:35「持有中」區塊已由頂部釋放記錄覆蓋；未見 12-09～12-12 新持有聲明，**無活躍人工鎖**。本輪未代删任何鎖、未代持。
- **git**：HEAD `bc5e9b22`（12-11 19:44:38，docs-only）；`origin/main` `cccf745b` → **ahead 1**；`src/` porcelain **0 行**；dirty **121 行**、未跟蹤 **105 項**（18:08 採樣；本報告與 facts 落盤後為 123／107），其中車道產物 **24 項**（12-10 五份、12-11 四份、12-12 k3+verify、`periodic-review-weekly-2026-12-11.json/.md`、`geo-probe-2026-12-11.json`、trigger-switch audit、`docs/assets/2026-12-10/`）。**零 commit、零 push**（不為看門狗自身產物單獨連推）。

---

## §7 recovery_plan（FAILED／BLOCKED／STALE／P0 復發才給，附證據命令）

| 對象 | action | 原因 | 證據命令 | 重試時機 |
|---|---|---|---|---|
| DSH 輪未接總線（P0 復發） | `modify_payload` | prompt 收尾未呼叫 preflight／lane-git；改 prompt 本體，**不要**改 wrapper 冒充 | `python scripts/lane-preflight.py --lane ZP-k3-review`；`python scripts/lane-git-commit.py`；`tail -1 .hermes/logs/lane-runs.jsonl` | 下一輪 DSH（今日 18:17 daily） |
| `lane-status` 觸發腿凍結（P0） | `modify_payload` | `lane-status.mjs`／`cron-watchdog.py` 仍 Windows-only | `node scripts/lane-status.mjs --days=3 --no-sched`（僅部分）；`Get-ScheduledTask -TaskName 'ZP-*'`（非提升 → 無返回行） | 12-13 12:05 前 |
| k3 遲到 2h16m12s（P0 觸發層） | `request_human` | 主機休眠／喚醒後補投；需查電源與喚醒排程 | DSH `schedule_list`（schedule-a06b8b25 lastDelivery）；`Get-Item .hermes/logs/2026-12-12-ZP-k3-review.md` | 12-13 12:05 觀察 |
| push 債（P1） | `retry` | ahead 1 + 24 未跟蹤 | `git rev-list --left-right --count origin/main...HEAD`；`git status --porcelain` | 下次 push 窗口（≥10min） |
| 紙袋 8 處 `100`（P1） | `request_human` | 3 個檔案不在 ALLOWED_PATHS，硬改會被門童攔 | `git grep -n "100 個起" -- src/`；`Select-String scripts/lane-git-commit.py -Pattern CategoryIndustries` | 白名單補齊後 |
| 回退 Windows 觸發層（P0 決策） | `request_human` | 若回退，先停 DSH 再 `-Rollback`，否則同車道雙跑 | `schtasks /query /tn ZP-k3-review /v /fo LIST`（需提升） | K3 一句話拍板 |

**明確不採納**：不改採「重新 `Enable-ScheduledTask` 4 條」作為 P0 處方——DSH 5 條仍 active，照做等於同車道雙跑（§0.3 明文禁止）。

---

## §8 邊界與自查

- 本輪**未做**：改 `src/`、改 Blog、寫庫存／隊列／看板、改寫 `lane-runs.jsonl`／`lane-status.json`／他人報告、刪鎖、新建或修改定時任務、push。
- 本輪**未採信**：檔案 mtime 當存活證據、wrapper `exit=0` 當成功、自報 `delivered_files` 當交付、`Next` 時間當「已運行」、`origin_ssh` 表面 ahead 數當遠端真相。
- 時間戳說明：本報告事實採樣於 **18:07:00–18:09 +08**；`facts.generated_at` 與 state `updated_at` 記 18:09（採樣時間）。18:08 採樣時 daily 18:17 尚未到點，故記 PENDING，不預先判成敗。
- 下一輪看門狗（12-13 18:07）自查：① `lane-runs` 是否首次出現 12-1x 行 ② daily 12-12 是否寫出四欄報告 ③ blog 今日 20:17 是否入總線、5 處內部引用是否清 ④ `lane-status` 是否仍凍結 ⑤ k3 12-13 是否回復準點（不再 +2h）。
