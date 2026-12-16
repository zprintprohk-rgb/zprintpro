# 2026-12-13 ZP-cron-watchdog — 看門狗自身 +887min 補投；12-13 五實體四方對賬：daily 自然輪 MISSING（DSH 12-14 08:53 補投、08:54 起跑持鎖）、k3 +208min、weekly/blog 四欄齊但離總線；lane-status 08:54 刷新卻把「DSH 已投遞」誤寫成「交付真實」

VERDICT: **PARTIAL（本看門狗輪：報告／事實成立，但 +887min 遲到）／ATTENTION（車隊）**。逐條 = **ZP-daily-content MISSING（12-13 自然輪）→ PENDING（12-14 補投 08:54 已起跑、持鎖）** · **ZP-weekly-meta PARTIAL（12-11）** · **ZP-blog-deepfix PARTIAL（12-12）** · **ZP-k3-review PARTIAL（12-13，+208min）** · **ZP-cron-watchdog PARTIAL（本輪 +887min；腳本腿停擺）**。

CONSUMED: `AGENTS.md` §0.35（L63-120 全文重讀）| `.hermes/cron-lanes.json`（4 條執行車道 + watchdog = 5 實體；`ZP-gsc-feedback`／`ZP-monthly-matrix` 已併入、列 legacy）| `.hermes/logs/lane-runs.jsonl`（**177 條**；12-10／11／12／14 = 0；12-13 僅 1 條 08:22 preflight BLOCKED）| `.hermes/logs/lane-status.json` @ **2026-12-14T00:54:35.133Z（08:54，28,287 B，bus 177，ATTENTION，problems 4）**——由 daily 補投 preflight 刷新，非本輪改寫 | `.hermes/logs/run-context-ZP-daily-content.json` @ **2026-12-14 08:54:34**（preflight ok，key `08ef69b7bba3b982`，day=2026-12-14，lock acquired）| 其餘 run-context：k3 12-09 12:05:25／weekly 11-27 19:23:01／blog 11-28 20:17:00（全 stale）| wrapper logs 五份末次 `run end`：daily `2026/12/09 18:21:41 exit=0`、k3 `2026/12/09 12:09:41 exit=0`、weekly `2026/11/27 19:32:09 exit=0`、blog `2026/11/28 20:22:58 exit=0`、watchdog `2026/12/09 18:07:40 exit=1`（OEM 編碼實讀）| 報告實讀：`2026-12-13-ZP-daily-content.md` 1,174 B @08:22:53（AUTO-FILL BLOCKED，22 行）、`2026-12-13-ZP-k3-review.md` 15,778 B @15:34:34、`independent-verify-2026-12-13.json` 2,363 B @15:34:40、`2026-12-12-ZP-daily-content.md` 25,167 B @21:39:56、`2026-12-12-ZP-blog-deepfix.md` 14,915 B @2026-12-13 00:23:18、`2026-12-11-ZP-weekly-meta.md` 45,594 B @19:31:43、`2026-12-12-ZP-cron-watchdog.md` 18,490 B | DSH `schedule.json`（`tables.tasks` 五實體 + watchdog 的 `lastDelivery.deliveredAt`／延遲，逐條實讀）| `重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md` §12（L409-426：五車道職責／四方證據／失敗也寫報告）| `ZP-cron-watchdog-state.json` v11（anomalies 16／watch_items 4／closed 14）| `2026-12-12-ZP-cron-watchdog-facts.json`（schema）| `.hermes/locks/lane.lock`（**存在**：ZP-daily-content pid 23320 @08:54:34）| `SESSION_LOCK.md` 頂部（12-08 07:15 已釋放）| git：HEAD／origin_ssh/main／origin/main／reflog／src porcelain。

DELIVERED: `.hermes/logs/2026-12-13-ZP-cron-watchdog.md`（本文件）· `.hermes/logs/2026-12-13-ZP-cron-watchdog-facts.json`（機器可讀四方事實，供 `lane-status` 生成器與下一輪消費）· `.hermes/logs/ZP-cron-watchdog-state.json` **v12**（復發計數／last_seen／next_check／evidence 更新；閉合 2 單、拆分 1 單、新增 1 單 + 2 watch）。**本輪零 `src/` 寫入、零 `git add`、零 commit、零 push；repo 內 1 個 staged `src/` 檔（`CategoryIndustries.tsx` @08:57:03）由 daily 12-14 補投產生，非本輪；未改寫 `lane-runs.jsonl`／`lane-status.json`／他人報告；未代刪或代搶 `lane.lock`；未新建／修改任何定時任務。**

NEXT: ①（**host，P0**）12-13 晚間投遞黑洞已量化：watchdog +887min、daily +877min，兩者在 **00:53:48 同一秒補投**（差 0.717s）＝主機休眠後喚醒補投，不是車道空轉；查電源／喚醒排程，並觀察今日 18:07／18:17 是否重演。②（**daily 12-14 補投，P0**）08:54:34 已持 `lane.lock`（pid 23320）並寫 run-context，採樣時尚無報告；**不可雙跑**。若 09:54:34（TTL 3600s）後仍持鎖且無 12-14 報告，按 §0.35.5 由下一次 preflight 判陈旧，**看門狗不代刪**。③（**host，P0**）DSH 收尾仍未回總線：bus 177、12-10～12-14 completion 0 行；12-14 daily preflight 只寫 run-context+lock，未寫完成行；需把 `lane-git-commit.py`／`dsh-lane-bus.py finish` 接回 prompt 收尾。④（**生成器，P1**）`lane-status` 12-14 daily 誤判：`CONTENT_DELIVERED_BUT_BUS_PARTIAL`／need_human 寫「交付真实」，但同一條 note 自認「no report, run-context, lock or bus row」；實際上 run-context+lock 都在、報告未出、run 仍在跑——**DSH lastDelivery 只等於觸發，不等於內容交付**。⑤（**k3 12-14 12:05，P1**）不要重複 12-13 的 stale premise：`5f39471e`（12-13 08:26）已加 `trigger_runtime` DSH 分支，12-14 08:54 preflight 明示「credential checks are Windows-wrapper-only」；`DEEPSEEK_API_KEY` 不是 DSH 腿的前置。⑥（**weekly 12-18，P1**）12-11 按點 +0.606s、報告 45,594 B 四欄齊，但無 preflight／鎖／bus；下輪補收尾。⑦（**blog 12-19，P1**）12-12 按點 +0.291s、報告 14,915 B 四欄齊，但無 bus；下輪補收尾。⑧（**push 口徑，P2**）真 ahead = **0**（HEAD `462f0b87` == `origin_ssh/main`），`origin/main` 停在 `cccf745b` 是**陳舊 tracking ref**，表面 ahead 11 為假讀數；勿為看門狗自身產物 push。⑨（**鎖，P2**）`SESSION_LOCK.md` 無 12-09 後人工持有；`lane.lock` 屬 daily 12-14 補投，僅報告不代刪。

数据来源: 觸發層 = DSH `C:\Users\Administrator\.dsh\storages\schedule.json` 的 `tables.tasks`，五實體 + watchdog 的 `lastDelivery.scheduledAt/deliveredAt` 逐條實讀（watchdog `schedule-2d434142…`：`2026-12-13T10:07:00Z` → `2026-12-14T00:53:48.030Z`，+886.8min；daily `schedule-9a8c0290…`：`12-13T10:17Z` → `12-14T00:53:48.747Z`，+876.8min；k3 `schedule-a06b8b25…`：`12-13T04:05Z` → `07:33:15.937Z`，+208.3min；weekly／blog 各 +0.606s／+0.291s）· Windows 腿 = `Get-ScheduledTask` **拒绝访问**、`C:\Windows\System32\Tasks` **拒绝访问**、`schtasks /query` exit 1，故本輪**未讀到** LastRun/LastResult，不編造；第二來源 = `lane-status.trigger_layers`（DSH active 5／Windows `DISABLED_BY_DESIGN since 2026-12-09 20:20:47`）+ trigger-switch audit · 運行面 = `lane-runs.jsonl` 177 條（**12-10/11/12/14 各 0；12-13 僅 08:22 preflight BLOCKED 1 條**）+ 五份 wrapper log 末次 `run end`（OEM 解碼實讀）+ `run-context` mtime/內容 · 交付面 = 六份報告逐份實讀（大小／mtime／首段四欄）· `lane-status` = `2026-12-14T00:54:35.133Z` 本體（bus 177／problems 4／ATTENTION），非本輪生成 · 鎖 = `.hermes/locks/lane.lock` 實讀（ZP-daily-content／pid 23320／08:54:34）＋ `SESSION_LOCK.md` 頂部 · git = HEAD `462f0b87`、`origin_ssh/main` `462f0b87`（reflog `update by push 2026-12-13 11:00:28`）、`origin/main` `cccf745b`（陳舊，11 behind）；`ls-remote` 因 ssh signal pipe Win32 error 5 失敗，未以網絡讀數冒充 · **無估算、無補造數字；未做排名／CTR 結論；未把「有 next 時間」當「已按時跑」，未把 mtime／自報／wrapper exit=0 當成功。**

> **判定釋義**：`PARTIAL（看門狗輪）` = 本輪報告、facts、state 三件已落盤，四方證據可復算；但本輪 occurrence 18:07 遲至次日 08:53 才投遞（+887min），且腳本告警腿自 12-09 後停擺，不能稱 OK。`ATTENTION（車隊）` = 五實體中 4 條有真實交付或可解釋的延遲，但**無一條同時具備「按點 + 總線 + 當日報告」三件**；daily 12-13 自然輪直接缺失。**不是**「全線停擺」（weekly／blog／k3 均有四欄報告），**不是**「daily 已完成」（12-14 補投仍在跑），**不是**「12-13 daily 被 key 擋死」（08:22 那條是人工 preflight，key 檢查已於 5f39471e 對 DSH 失效）。

---

## §1 口徑先校正：4 條執行車道 + 1 監督；DSH 是實際觸發層

`cron-lanes.json` 現有 **4 條執行車道**（daily-content／weekly-meta／blog-deepfix／k3-review）+ watchdog；`ZP-gsc-feedback` 與 `ZP-monthly-matrix` 已於 2026-11-23 分別併入 daily 與 weekly，列 legacy。歷史 prompt 仍寫「五車道」，本報告沿用「五實體」但不再把兩條退役車道當在跑。

| 實體 | 排程 | 本輪角色 |
|---|---|---|
| ZP-daily-content | 每日 18:17 | 內容／真值／帶錢詞 |
| ZP-weekly-meta | 週五 19:23 | 週復盤／月度首週五 |
| ZP-blog-deepfix | 週六 20:17 | 深度 Blog |
| ZP-k3-review | 每日 12:05 | 獨立驗收／次日派單 |
| ZP-cron-watchdog | 每日 18:07 | 四方對賬／告警（本輪） |

**觸發層事實**：DSH 五條全 `active`；Windows `\ZP-*` 自 2026-12-09 20:20:47 起 `Disabled`（K3 12-09 拍板的正式切換，audit `apply=true`，**不是故障、不得並行 Enable**）。`AGENTS.md` §0.35.1 仍寫「Windows 是唯一真觸發層」，屬**文檔落後於 12-09 切換**，本報告以 DSH 實際 `lastDelivery` 為觸發事實，並把該落差記為 P2 文檔債（不改 AGENTS）。

**本輪是否自然輪**：是。`schedule-2d434142…` 的 `lastDelivery` 由 DSH 在 2026-12-14T00:53:48.030Z 自動投遞（非我手動開啟、非補跑腳本）。**不是自然輪的兩件事**：① 12-13 08:22 preflight（見 §3.2）；② 12-13 08:24 `cron-watchdog-alerts.md` 追加（腳本腿手動/測試批，非 18:07 自然輪）。

---

## §2 四方對賬（A）

> 四方 = ① 觸發層（本輪取 DSH `lastDelivery/scheduledAt`；Windows 腿拒絕訪問，未讀）② wrapper `run start`／`dsh exit`／`run end` ③ `lane-runs.jsonl` 當期行 ④ 當期報告存在且首段四欄齊。**mtime、自我播報、wrapper exit=0 均不得單獨作成功證據。**

| 實體 | ① 觸發層（DSH） | ② wrapper | ③ lane-runs | ④ 當期報告 | 判定 |
|---|---|---|---|---|---|
| **ZP-daily-content** | `12-13 18:17` → **`12-14 08:53:48.747`（+877min）**；next `12-14 18:17` | 無 12-13/14 run；末次 `12/09 18:21:41 exit=0` | 12-13 **僅 1 條**（08:22 preflight BLOCKED，人工，見 §3.2）；12-14 **0** | 12-13 只有 **1,174 B AUTO-FILL BLOCKED**；無 12-13 內容報告；12-14 採樣時無報告（補投 run-context @08:54:34、持鎖、08:57:03 staged `CategoryIndustries.tsx`） | **MISSING**（12-13 自然輪）／**PENDING**（12-14 補投 running） |
| **ZP-weekly-meta** | `12-11 19:23:00.606`（**+0.606s 按點**）；next `12-18 19:23` | 無 run；末次 `11/27 19:32:09 exit=0` | 12-11 **0 行** | `2026-12-11-ZP-weekly-meta.md` **45,594 B @19:31:43**，四欄+來源齊 | **PARTIAL**（缺總線；本週輪完成） |
| **ZP-blog-deepfix** | `12-12 20:17:00.291`（**+0.291s 按點**）；next `12-19 20:17` | 無 run；末次 `11/28 20:22:58 exit=0` | 12-12 **0 行** | `2026-12-12-ZP-blog-deepfix.md` **14,915 B @12-13 00:23:18**，四欄+來源齊 | **PARTIAL**（缺總線；本輪完成） |
| **ZP-k3-review** | **`12-13 12:05` → `15:33:15.937`（+208min）**；next `12-14 12:05` | 無 run；末次 `12/09 12:09:41 exit=0` | 12-13 **0 行** | `2026-12-13-ZP-k3-review.md` **15,778 B @15:34:34**，四欄+來源齊 + `independent-verify-2026-12-13.json` | **PARTIAL**（真交付、遲到、缺總線） |
| **ZP-cron-watchdog** | **`12-13 18:07` → `12-14 08:53:48.030`（+887min）**；next `12-14 18:07` | 腳本腿未跑；末次 `12/09 18:07:40 exit=1` | 腳本型，不寫 bus | 本文件 + facts JSON（08:59） | **PARTIAL**（交付成立、遲到；腳本腿停擺另記） |

**判據紀律**：五實體今日**都沒有 wrapper 自然輪**（Windows 5 任務自 12-09 20:20:47 停用，屬設計），故不以 wrapper exit 判成敗；k3 的遲到是**觸發層延遲**，其報告與 verify 均為真交付；daily 12-13 是**自然輪缺失**，不是「有報告的 PARTIAL」；watchdog 本輪雖遲到，報告與 facts 為真交付。

---

## §3 本輪五個關鍵發現

### 3.1 12-13 晚間投遞黑洞：watchdog +887min、daily +877min，同一秒補投

| 事實 | 讀數 | 來源 |
|---|---|---|
| watchdog 排程 | `2026-12-13T10:07:00Z` = 18:07 +08 | DSH `schedule-2d434142…` |
| watchdog 實際遞送 | **`2026-12-14T00:53:48.030Z` = 08:53:48 +08** | 同上 `lastDelivery` |
| watchdog 延遲 | **+14h46m48.03s = 886.8min** | 計算 |
| daily 排程 | `2026-12-13T10:17:00Z` = 18:17 +08 | DSH `schedule-9a8c0290…` |
| daily 實際遞送 | **`2026-12-14T00:53:48.747Z` = 08:53:48 +08** | 同上 |
| daily 延遲 | **+14h36m48.747s = 876.8min** | 計算 |
| 兩者間隔 | **0.717s** | 同一喚醒批 |

⇒ 這不是兩條車道各自「跑得慢」，而是**主機在 12-13 傍晚後休眠，DSH 於 12-14 08:53 喚醒時把兩個 missed occurrence 一併補投**。同一模式已在 12-12 k3（+136min）、12-13 k3（+208min）出現，本輪放大到 14.8h；屬既有 watch `OVERDUE_BATCH_DELIVERY` 的復發（rc 3→4，升 P0），**不新開第二單**。

### 3.2 12-13 daily 自然輪 = MISSING；08:22 那條是人工 preflight，卻記成 `trigger=schtasks`

| 證據 | 讀數 |
|---|---|
| Windows 任務 | 5/5 `Disabled` since `2026-12-09 20:20:47`（audit `apply=true`） |
| wrapper log | `cron-ZP-daily-content.log` 末次 `run end 2026/12/09 18:21:41`；**12-13 無任何 run start** |
| 時間序列 | `08:22:52` preflight BLOCKED → `08:23:20` `scripts/lane-preflight.py` mtime → `08:24:00` `cron-watchdog-alerts.md` 追加 → `08:26:27` commit `5f39471e` |
| 結論 | 12-13 08:22 的 preflight **不可能是 schtasks wrapper 輪**（任務已停用、wrapper 無 log）；它是同一維護批的人工/測試 preflight。`trigger:"schtasks"` 是 **mislabel**，不能當自然輪，也不能據此判 12-13 為 `BLOCKED`。 |

⇒ 12-13 daily 的正確判定是 **MISSING（自然輪 18:17 未執行）**；DSH 把該 occurrence 於 12-14 08:53 補投，補投 session 以 `day=2026-12-14` 起跑（run-context key `08ef69b7bba3b982`），故 12-14 是 **PENDING/RUNNING**，不是「12-13 已完成」。

### 3.3 `lane-status` 08:54 刷新出現新誤判：把「DSH 已投遞」寫成「交付真實」

`lane-status.json` @ `2026-12-14T00:54:35.133Z` 中，daily 的 `days[12-14]` 寫：

- `status: CONTENT_DELIVERED_BUT_BUS_PARTIAL`
- `notes: "DSH delivered 2026-12-14T00:53:48.747Z (delay 877 min) but no report, run-context, lock or bus row found"`
- `problems[0]: "ZP-daily-content 2026-12-14 -> CONTENT_DELIVERED_BUT_BUS_PARTIAL (交付真实但缺 run-context/锁/lane-runs…)"`

但同一秒前後：`run-context-ZP-daily-content.json` 已生成（08:54:34，preflight ok），`lane.lock` 已被 daily 持有（08:54:34）；08:57:03 該 run 更已 staged `src/components/category/CategoryIndustries.tsx`（+10/−9，紙袋白名單目標）。**報告確實未出、run 仍在跑**。錯在把 `lastDelivery` 當成 content delivered；這會讓 12-14 的 need_human／recovery 指向「補總線」而不是「等這輪跑完」，並可能誘發雙跑。生成器口徑需改：**DSH 投遞 = pending/running；完成需 report + (run-context/lock) + bus 行三者之一以上，且不得以 trigger 代替 content**。

### 3.4 push 債口徑糾正：真 ahead = 0，`origin/main` 是陳舊 ref（假 ahead 11）

| 方法 | 讀數 | 判讀 |
|---|---|---|
| `origin/main`（本地 tracking） | `cccf745b`，落後 HEAD **11** | **陳舊**：最後一次 push 記錄 2026-12-11 19:40:39；之後的 push 全走 `origin_ssh` |
| `origin_ssh/main` | **`462f0b87`**，與 HEAD 完全相同；reflog `update by push 2026-12-13 11:00:28` | 真實已推；`rev-list --left-right --count` = **0 0** |
| `ls-remote origin main` | `ssh ... couldn't create signal pipe, Win32 error 5` → 失敗 | 未取得網絡讀數，**不冒充**；以 push reflog 為第二方法 |
| 判定 | **真 push 債 = 0**（12-12 的「ahead 1」與 12-13 的「ahead 11」都是 `origin/main` 假象） | 既有 `LANE_ARTIFACTS_UNPUSHED` 可**閉合**；未跟蹤產物 150 項仍在，屬 repo 衛生，不是未推 commit |

### 3.5 12-13 k3 報告的 `DEEPSEEK_API_KEY` P0 已過期（DSH 腿不需要）

`2026-12-13-ZP-k3-review.md` 的 NEXT ① 要求 K3-admin 修 `scheduled process env` 的 `DEEPSEEK_API_KEY`，理由是 08:22 preflight `wrapper_exit=10`。但：

- `scripts/lane-preflight.py` mtime `2026-12-13 08:23:20`，最後 commit `5f39471e`（08:26:27）已加入 `trigger_runtime` 檢查；
- `2026-12-14 08:54:34` 的 daily preflight 明示：`DSH_SESSION: ... the dsh CLI credential/provider checks are Windows-wrapper-only and are not applicable (declared mode, not a silent skip)`，且 `verdict=ok`；
- 因此 **DSH 腿不以 `DEEPSEEK_API_KEY` 為前置**；該 key 只在「回退 Windows wrapper」時才需要。

⇒ 不要讓 12-14 12:05 的 k3 再重複這個 stale P0；把它改記為 `STALE_CREDENTIAL_BLOCKER` watch（rc 1），並在報告中注明「08:22 的 BLOCKED 是補丁前的人工 preflight，不是 12-13 自然輪，也不是 12-14 的前置」。

---

## §4 交付核驗（B）

| 報告 | 大小 | mtime | VERDICT | CONSUMED | DELIVERED | NEXT | 数据来源 | 判定 |
|---|---:|---|---|---|---|---|---|---|
| `2026-12-13-ZP-k3-review.md` | 15,778 B | 12-13 15:34:34 | PARTIAL | 有 | 有 | 有 | 有 | **真交付**（遲到 +208min，缺總線） |
| `2026-12-12-ZP-daily-content.md` | 25,167 B | 12-12 21:39:56 | PARTIAL | 有 | 有 | 有 | 有 | **真交付**（含 commit `8cf32eaa`，線上已核；缺 bus） |
| `2026-12-12-ZP-blog-deepfix.md` | 14,915 B | 12-13 00:23:18 | PARTIAL | 有 | 有 | 有 | 有 | **真交付**（zh `design-file-specs` 7,068→14,063 字元；缺 bus） |
| `2026-12-11-ZP-weekly-meta.md` | 45,594 B | 12-11 19:31:43 | PARTIAL | 有 | 有 | 有 | 有 | **真交付**（按點；缺 bus） |
| `2026-12-12-ZP-cron-watchdog.md` | 18,490 B | 12-12 18:10:12 | OK（輪） | 有 | 有 | 有 | 有 | 上輪看門狗（按點） |
| `2026-12-13-ZP-daily-content.md` | **1,174 B** | 12-13 08:22:53 | BLOCKED | preflight only | NONE | K3-admin 修 key | 有 | **AUTO-FILL，不是內容報告**（22 行，`dsh was not called`） |

**補充**：`2026-12-12-ZP-k3-review.md` 16,222 B（上輪已核，四欄齊）；12-12 daily 的 `8cf32eaa` 同時含透明貼紙 G1 與 blog 深度復活，已在 `origin_ssh/main`（reflog 12-12 21:35:43）。**未把 12-13 daily 的 AUTO-FILL 當交付**；未把「報告存在」單獨當「已按時」。

---

## §5 `lane-status` 刷新所需事實（C）

本輪**不改寫** `lane-status.json`（它已由 daily preflight 在 08:54 刷新，生成器自行寫入）。以下為下一輪生成器應消費的事實（完整機器版見 facts JSON）：

| 鍵 | 值 |
|---|---|
| `generated_at` | 2026-12-14T00:54:35.133Z（08:54）；bus 177；problems 4；ATTENTION |
| `bus_rows_12_10/11/12/14` | 0／0／0／0 |
| `bus_rows_12_13` | 1（**人工 preflight** 08:22 BLOCKED；自然輪 0） |
| daily 12-13 | **MISSING**（自然輪）；不是 BLOCKED（08:22 是人工 preflight） |
| daily 12-14 | **PENDING/RUNNING**（preflight ok 08:54:34；run-context + lane.lock 在；報告未出） |
| weekly 12-11 | PARTIAL（報告 45,594 B 四欄齊；bus 0） |
| blog 12-12 | PARTIAL（報告 14,915 B 四欄齊；bus 0） |
| k3 12-13 | PARTIAL（報告 15,778 B 四欄齊 + verify；bus 0；+208min） |
| watchdog 12-13 | PARTIAL（本報告 + facts；+887min） |
| 需修正 | 12-14 daily 的 `CONTENT_DELIVERED_BUT_BUS_PARTIAL` 應降為 `PENDING`；勿以 `lastDelivery` 判 content |

---

## §6 自進化回寫（D）— state v12：同一異常只更計數，不重複開單

| signature | 本輪變化 | last_seen | next_check | 說明 |
|---|---|---|---|---|
| `ZP-cron-watchdog\|DSH_ONLY_TRIGGER_OFF_BUS` | open P0，**rc 3→4** | 12-14 09:00 | 12-14 18:17 | 12-10～12-14 仍無 completion bus 行；daily 12-14 preflight 只寫 run-context+lock |
| watch `ZP-cron-watchdog\|OVERDUE_BATCH_DELIVERY` | open，**rc 3→4，P1→P0** | 12-14 09:00 | 12-14 18:07 | +887／+877min 同秒補投；既有單，不新開 |
| watch `ZP-cron-watchdog\|REPO_DIRTY_NONSRC` | open，**rc 5→6** | 12-14 09:00 | 12-14 18:07 | dirty 150／untracked 150／src 0 |
| `ZP-weekly-meta\|DSH_LATE_OFF_BUS` | open P1，**rc 2→3** | 12-14 09:00 | 12-18 19:23 | 12-11 按點但離總線 |
| `ZP-blog-deepfix\|DSH_LATE_OFF_BUS` | open P1，**rc 1→2** | 12-14 09:00 | 12-19 20:17 | 12-12 按點但離總線 |
| `ZP-cron-watchdog\|LANE_STATUS_REFRESH_DEGRADED` | **superseded**（rc 7 停） | 12-14 09:00 | — | 刷新已恢復（08:54 檔案更新）；殘留是語義誤判，拆新單 |
| `ZP-cron-watchdog\|LANE_ARTIFACTS_UNPUSHED` | **closed**（rc 4） | 12-14 09:00 | — | 真 ahead 0（HEAD==origin_ssh/main）；origin/main 陳舊 |
| `ZP-daily-content\|NF-02-WHITELIST` | **closed**（rc 1） | 12-14 09:00 | — | 白名單 3/3 已於 `5f39471e` 落地；紙袋 8 處屬內容任務，非白名單 |
| **新** `ZP-cron-watchdog\|LANE_STATUS_FALSE_POSITIVE_DSH_DELIVERY` | open P1，rc 1 | 12-14 09:00 | 12-14 18:17 | 12-14 daily 被寫成 content delivered；DSH 投遞≠交付 |
| **新** watch `ZP-cron-watchdog\|MANUAL_PREFLIGHT_AS_SCHTASKS` | open P1，rc 1 | 12-14 09:00 | 12-14 18:17 | 12-13 08:22 人工 preflight 記成 schtasks；不得冒充自然輪 |
| **新** watch `ZP-cron-watchdog\|STALE_CREDENTIAL_BLOCKER` | open P1，rc 1 | 12-14 09:00 | 12-14 12:05 | k3 12-13 的 `DEEPSEEK_API_KEY` P0 已被 `5f39471e` 的 DSH 分支取代 |
| `ZP-cron-watchdog\|WRAPPER_EXIT_MASKS_FINALIZE` | open P1（休眠） | 12-09 12:09 | — | Windows 停用期間不暴露；回退前必修 `.cmd` RC 傳遞 |

**未重複開單**：投遞黑洞併入既有 `OVERDUE_BATCH_DELIVERY`（只升 rc/severity）；總線缺口只升 `DSH_ONLY_TRIGGER_OFF_BUS`；push 債是**閉合**既有單；新開三單分別是「生成器語義」「人工輪誤標」「過期憑證前提」三種**不同失敗模式**，不是同一異常重開。state 已升 **v12**（含 `last_round` 2026-12-13、closed 追加、anomalies 更新）。

---

## §7 鎖與倉庫（E，只報告，不代刪）

- **`lane.lock`：存在，且是活鎖（按時間）**——`{"lane":"ZP-daily-content","pid":23320,"acquired_at":"2026-12-14 08:54:34","host":"JEROME"}`，與 `run-context-ZP-daily-content.json` 的 `lock_acquired` 一致，屬 12-14 daily 補投。**pid 存活無法驗證**（本會話 `Get-Process` 對該 pid 與進程列舉均無返回，屬環境限制），故**不判 stale、不代刪、不代搶**；TTL 3600s → `09:54:34`。若屆時仍持鎖且報告已出，按 §0.35.5 由下一輪 preflight 處理。
- **`SESSION_LOCK.md`**：頂部為 2026-12-08 07:15「已釋放」（Kimi Work 人手會話）；未見 12-09 後新持有聲明；**無活躍人工鎖**。本輪未改寫、未代删。
- **git**：HEAD `462f0b87`；`origin_ssh/main` `462f0b87` → **真 ahead 0**；`origin/main` `cccf745b`（陳舊，表面 ahead 11 為假）；**`src/` porcelain：08:58 為 0，08:59 為 1 staged**（`M  src/components/category/CategoryIndustries.tsx`，mtime 08:57:03，+10/−9，由 daily 12-14 補投 staged，**非本輪**）；dirty **150**、untracked **150**（含車道產物與 `tmp0zmksbfc/` 權限警告，未清理）。**本輪零 commit、零 push、零 `git add`**（不為看門狗自身產物觸發 build；§0.25.11 防撞窗口留給下一輪）。

---

## §8 recovery_plan（FAILED／BLOCKED／STALE／P0 復發才給，附證據命令）

| 對象 | action | 原因 | 證據命令 | 重試時機 |
|---|---|---|---|---|
| 12-13 晚間投遞黑洞（P0 復發） | `request_human` | 主機休眠後 08:53 同秒補投 watchdog+daily；非車道空轉 | `node -e "const j=require('C:/Users/Administrator/.dsh/storages/schedule.json');console.log(j.tables.tasks['schedule-2d434142-0b91-4692-88ba-662879f7153e'].lastDelivery)"`；`powercfg /requests` | 觀察 12-14 18:07／18:17 |
| DSH 輪未接總線（P0 復發） | `modify_payload` | 12-10～12-14 completion 0 行；prompt 收尾未呼叫 preflight/lane-git | `python scripts/dsh-lane-bus.py status --lane=ZP-daily-content`；`tail -1 .hermes/logs/lane-runs.jsonl` | 12-14 補投收尾後 |
| `lane-status` 12-14 daily 假陽性（P1） | `modify_payload` | 把 DSH 投遞當 content delivered；實際 run 仍在跑 | `node -e "const j=require('./.hermes/logs/lane-status.json');console.log(j.lanes[0].days.at(-1))"`；`Get-Item .hermes/locks/lane.lock` | 12-14 18:17 前 |
| 過期 `DEEPSEEK_API_KEY` 前提（P1） | `modify_payload` | `5f39471e` 已加 DSH `trigger_runtime`；12-14 preflight ok | `git log -1 -- scripts/lane-preflight.py`；`Select-String .hermes/logs/run-context-ZP-daily-content.json -Pattern trigger_runtime` | 12-14 12:05 k3 |
| weekly／blog 離總線（P1） | `modify_payload` | 兩輪按點、四欄齊，但無 preflight／鎖／bus | `Get-Item .hermes/logs/2026-12-11-ZP-weekly-meta.md`；`python scripts/dsh-lane-bus.py status --lane=ZP-weekly-meta` | 12-18／12-19 |
| `origin/main` 陳舊 ref（P2） | `modify_payload` | 表面 ahead 11，實為 tracking ref 未更新 | `git rev-parse --short HEAD origin_ssh/main origin/main`；`git reflog show origin_ssh/main -3` | 下一 push 窗口 |

**明確不採納**：不 `Enable-ScheduledTask` 回退（DSH 5 條仍 active，會同車道雙跑）；不由看門狗代刪 `lane.lock`；不為看門狗報告單獨 push；不把 12-13 08:22 人工 preflight 寫成自然輪。

---

## §9 本輪邊界（自審）

- 本輪**零 `src/` 寫入、零 `git add`**；採樣後 repo 出現 1 個由 **daily 12-14 補投** staged 的 `src/components/category/CategoryIndustries.tsx`（mtime 08:57:03，+10/−9，非本輪操作，未代撤銷）；零 commit、零 push。
- 未改寫 `lane-runs.jsonl`（仍 177）、`lane-status.json`（仍 08:54 生成版）、他人報告、`cron-watchdog-alerts.md`。
- 未新建／修改任何定時任務；未刪除、未代搶 `lane.lock`；未改 `SESSION_LOCK.md`。
- 產物僅三件：本報告、facts JSON、state v12；均落在 `.hermes/logs/`，可被下一輪直接消費。
