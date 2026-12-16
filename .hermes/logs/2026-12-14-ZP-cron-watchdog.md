# 2026-12-14 ZP-cron-watchdog — 本輪按點（+0.35s，非補投）· 五實體四方對賬：k3 12-14 交付成立（+13m23s、四欄+verify 齊）但無 preflight/鎖/總線；daily 12-13 晚補投已真實交付（`c72d37b7` 已推）卻無報告／無 bus／鎖泄漏 9h+；`lane-status` 08:54 快照已 stale

VERDICT: **PARTIAL（本輪看門狗輪：按點交付，報告／事實／狀態三件成立）／ATTENTION（車隊）**。逐條 = **ZP-daily-content PARTIAL**（12-13 自然輪到期時 MISSING → 12-14 08:53 補投，真實交付但無當日報告、無 bus 完成行、`lane.lock` 泄漏；12-14 18:17 尚未到點 = **PENDING**）· **ZP-weekly-meta PARTIAL**（12-11 真實交付、離總線；下次 12-18）· **ZP-blog-deepfix PARTIAL**（12-12 真實交付、離總線；下次 12-19）· **ZP-k3-review PARTIAL**（12-14 12:18 交付、報告+verify 四欄齊、離總線）· **ZP-cron-watchdog PARTIAL**（本輪 +0.35s 按點；腳本告警腿自 12-09 停擺）。

CONSUMED: `AGENTS.md` §0.35（L63-120：判據鐵律／已知坑／鎖協議）| `.hermes/cron-lanes.json`（4 條執行車道 + watchdog；`ZP-gsc-feedback`／`ZP-monthly-matrix` 已列 legacy）| `.hermes/logs/lane-runs.jsonl`（**177 條**；12-10／11／12／14 = **0 行**，12-13 僅 1 條 08:22 preflight BLOCKED）| `.hermes/logs/lane-status.json` @ **2026-12-14T00:54:35.133Z（08:54:35，bus 177，ATTENTION，problems 4）**——由 daily 補投 preflight 刷新，非本輪改寫 | `.hermes/logs/run-context-ZP-daily-content.json` @ **12-14 08:54:34**（preflight ok，key `08ef69b7bba3b982`，day 2026-12-14，lock acquired pid 23320）| 其餘 run-context：k3 12-09 12:05:25／weekly 11-27 19:23:01／blog 11-28 20:17:00（全 stale）| 五份 wrapper 日誌末次 `run end` 實讀（daily `12/09 18:21:41 exit=0`、k3 `12/09 12:09:41 exit=0`、weekly `11/27 19:32:09 exit=0`、blog `11/28 20:22:58 exit=0`、watchdog `12/09 18:07:40 exit=1`）| 報告逐份實讀：`2026-12-14-ZP-k3-review.md` 15,857 B @12:19:21、`independent-verify-2026-12-14.json` 2,550 B @12:19:26、`2026-12-13-ZP-daily-content.md` 1,174 B @08:22:53（AUTO-FILL）、`2026-12-13-ZP-k3-review.md` 15,778 B @15:34:34、`2026-12-13-ZP-cron-watchdog.md` 26,125 B @12-14 08:59、`2026-12-11-ZP-weekly-meta.md` 45,594 B、`2026-12-12-ZP-blog-deepfix.md` 14,915 B @12-13 00:23:18 | DSH `C:\Users\Administrator\.dsh\storages\schedule.json`（五實體 + watchdog 的 `lastDelivery.scheduledAt/deliveredAt` 逐條 UTF-8 實讀）| 12-14 產物：`2026-12-14-gsc-recount.json` 2,424 B @08:58:03、`2026-12-14-money-word-layers.json` 5,166 B @08:57:58 | `重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md` §12（L409-426：五車道職責、四方證據、失敗也寫報告）| 上一輪 `ZP-cron-watchdog-state.json` v12（anomalies 17／watch_items 6／closed 17；本輪升 v13 → 18／6／18）| `.hermes/locks/lane.lock`（**存在**：ZP-daily-content pid 23320 @08:54:34，`Get-Process 23320` 無進程 = 孤兒）| `SESSION_LOCK.md` 頂部（12-08 07:15 已釋放，無持有中）| git：`HEAD`／`origin_ssh/main`／`origin/main`／`rev-list`／`status --porcelain`。

DELIVERED: `.hermes/logs/2026-12-14-ZP-cron-watchdog.md`（本文件）· `.hermes/logs/2026-12-14-ZP-cron-watchdog-facts.json`（機器可讀四方事實，供 `lane-status` 生成器與下一輪消費）· `.hermes/logs/ZP-cron-watchdog-state.json` **v13**（復發計數／last_seen／next_check／evidence 更新；閉合 1 單、新增 1 單）。**本輪零 `src/` 寫入、零 `git add`、零 commit、零 push；未改寫 `lane-runs.jsonl`／`lane-status.json`／他人報告；未代刪或代搶 `lane.lock`（只報告）；未新建／修改任何定時任務；未把「DSH 已投遞」當「內容已交付」。**

NEXT: ①（**host，P0**）DSH 收尾仍未回總線：bus 177、12-10～12-14 completion **0 行**；12-14 daily 補投是**第一條**寫了 run-context + 持鎖的 DSH 腿，仍缺 finalize（報告／bus／解鎖）。應把「寫當日報告 → `lane-git-commit.py`／`dsh-lane-bus.py finish` → release lock」接回 lane prompt 收尾，令 DSH 腿自足。②（**daily 18:17，P0**）12-14 18:17 尚未到點（採樣 18:07–18:09），**不得雙跑**；`lane.lock` 已 9h14m（TTL 3600s，09:54:34 過期）且 pid 23320 已死，屬**孤兒鎖**，按 §0.35.5 由 18:17 preflight 判陳舊接管——**看門狗不代刪**；本輪已完成內容（`c72d37b7` 紙袋 CategoryIndustries 三語卡 100→10、GSC recount、money-word layers），下輪只補報告四欄 + 剩餘紙袋 6 處（k3 12-14 §2 已定位），不重做已交付。③（**生成器，P1**）`lane-status` 08:54 快照已 stale：k3 12-14 仍寫 `PENDING`／`report=null`，實際報告 12:19 已落盤；daily 12-14 仍寫 `CONTENT_DELIVERED_BUT_BUS_PARTIAL`＋need_human「交付真实」，但 `report=null`——**DSH lastDelivery 只等於觸發**。下輪刷新請按本檔 §6 預期值驗收，勿用 `--no-sched`（會造出假 MISSING）。④（**k3 12-15，P1**）12-14 已交付（+13m23s、四欄齊、verify JSON 存在），下輪只補 preflight/鎖/bus，不重做驗收；另 stale premise 已自糾（credential gate 改列 Windows-rollback P1），**不要**再當 DSH P0。⑤（**weekly 12-18／blog 12-19，P1**）兩條均按點 +0.6s／+0.3s、報告四欄齊，只欠總線；到期輪補收尾。⑥（**鎖，P2**）`SESSION_LOCK.md` 無 12-08 後人工持有；`lane.lock` 孤兒屬 daily，僅報告。⑦（**文檔債，P2**）`AGENTS.md` §0.35.1 仍寫「Windows 是唯一真觸發層」，實際 12-09 20:20:47 起 DSH 為唯一觸發層（audit `apply=true`）；本輪不改 AGENTS，只記債。⑧（**正向，P2**）12-13 的 +887／+877min 積壓補投**未復發**：本輪 watchdog +0.35s 按點、k3 +13m23s 單條遲到非積壓；watch 12-15 18:07 是否維持。

数据来源: 觸發層 = DSH `schedule.json` 五實體 `lastDelivery`（watchdog `schedule-2d434142…`：`10:07:00.000Z`→`10:07:00.351Z`，+0.351s；daily `schedule-9a8c0290…`：`12-13T10:17Z`→`12-14T00:53:48.747Z`，+876.8min，next `12-14T10:17Z`；k3 `schedule-a06b8b25…`：`12-14T04:05Z`→`04:18:23.540Z`，+13m23.5s；weekly `+0.606s`；blog `+0.291s`）· Windows 腿 = `Get-ScheduledTask -TaskName 'ZP-*'` **拒绝访问**（非提升），故 **LastRun/LastTaskResult 本輪未讀到、不編造**；其 Disabled 狀態取 `trigger-switch-dsh-20261201-audit.json`（`apply=true`，2026-12-09 20:20:51）+ `lane-status.trigger_layers` · 運行面 = `lane-runs.jsonl` 177 條（按日實數：12-08=2／12-09=2／12-10=0／12-11=0／12-12=0／12-13=1／12-14=0）+ 五份 wrapper 日誌末次 `run end`（OEM 解碼實讀）+ `run-context` 內容 · 交付面 = 七份報告逐份實讀（大小／mtime／首段四欄）· 12-14 內容交付 = commit `c72d37b7` @09:06（單檔 `CategoryIndustries.tsx`；`HEAD==origin_ssh/main`、`rev-list --left-right --count` = `0 0` = 已推）+ 兩份 GSC 產物 · 鎖 = `.hermes/locks/lane.lock` 實讀 + `Get-Process -Id 23320` 無結果 + `SESSION_LOCK.md` 頂部 · git = HEAD `c72d37b7`／`origin_ssh/main` `c72d37b7`／`origin/main` `cccf745b`（陳舊 tracking ref，ahead 11 為假讀數）；porcelain 157 行、`src/` 0 行、staged 0 行 · **無估算、無補造數字；未做排名／CTR／詢盤結論（K3 §0.37 已關閉 GA4/008/訂單接入）；未把 mtime／自我播報／wrapper exit=0 單獨當成功。** 機器可讀版 = `.hermes/logs/2026-12-14-ZP-cron-watchdog-facts.json`。

> **判定釋義**：`PARTIAL（本輪）` = 18:07 occurrence 由 DSH 按點投遞（+0.35s，非 12-13 那種 +887min 補投），四方對賬、事實檔、狀態檔三件落盤；但車隊無一條同時具備「按點 + 總線完成行 + 當日報告」三件，故車隊 `ATTENTION`。**不是**「車隊 OK」；**不是**「daily 12-14 已成功」（18:17 未到點）；**不是**「daily 12-13 被 key 擋死」（08:22 那條是人工 preflight，credential gate 對 DSH 腿不適用，12-14 preflight 已 `ok`）；**不是**「k3 12-14 缺交付」（報告 + verify JSON 都在，缺的是總線）。

---

## §1 口徑先校正：4 條執行車道 + 1 監督；DSH 是實際觸發層

`cron-lanes.json` 現有 **4 條執行車道**（daily-content／weekly-meta／blog-deepfix／k3-review）+ watchdog；`ZP-gsc-feedback` 與 `ZP-monthly-matrix` 已於 2026-11-23 分別併入 daily 與 weekly，列 legacy。歷史 prompt 仍寫「五車道」，本報告沿用「五實體」但不再把兩條退役車道當在跑。

| 實體 | 排程（Asia/Shanghai） | 本輪角色 |
|---|---|---|
| ZP-daily-content | 每日 18:17 | 內容／真值／帶錢詞 |
| ZP-weekly-meta | 週五 19:23 | 週復盤／月度首週五 |
| ZP-blog-deepfix | 週六 20:17 | 深度 Blog |
| ZP-k3-review | 每日 12:05 | 獨立驗收／次日派單 |
| ZP-cron-watchdog | 每日 18:07 | 四方對賬／告警（本輪） |

**觸發層事實**：DSH 五條全 `active`；Windows `\ZP-*` 自 2026-12-09 20:20:47 起 `Disabled`（K3 12-09 拍板的正式切換，audit `apply=true`，**不是故障、不得並行 Enable**）。本輪 `Get-ScheduledTask` **拒绝访问**，故 Windows 的 `LastRun/LastTaskResult` 未讀到——**不用舊快照冒充本輪讀數**，觸發事實一律取 DSH `lastDelivery`。`AGENTS.md` §0.35.1 仍寫「Windows 是唯一真觸發層」，屬**文檔落後於 12-09 切換**，記 P2 債，本輪不改 AGENTS。

**本輪是否自然輪**：是。`schedule-2d434142…` 的 `lastDelivery` 由 DSH 在 `2026-12-14T10:07:00.351Z` 自動投遞（非手動開啟、非補跑腳本），+0.351s 按點。**不是自然輪的兩件事**：① 12-13 08:22 preflight（人工，被誤記 `trigger=schtasks`，見 §3.4）；② 12-13 08:24 `cron-watchdog-alerts.md` 追加（腳本腿手動/測試批，非 18:07 自然輪）。

---

## §2 四方對賬（A）

> 四方 = ① 觸發層（本輪取 DSH `lastDelivery/scheduledAt`；Windows 腿拒絕訪問，未讀）② wrapper `run start`／`dsh exit`／`run end` ③ `lane-runs.jsonl` 當期行 ④ 當期報告存在且首段四欄齊。**mtime、自我播報、wrapper exit=0 均不得單獨作成功證據。**

| 實體 | ① 觸發層（DSH） | ② wrapper | ③ lane-runs | ④ 當期報告 | 判定 |
|---|---|---|---|---|---|
| **ZP-daily-content** | `12-13 18:17` → **`12-14 08:53:48.747`（+876.8min）**；next **`12-14 18:17`（未到點）** | 無 12-13/14 run；末次 `12/09 18:21:41 exit=0` | 12-13/14 **completion 0 行**；12-13 僅人工 preflight 1 條 | 12-13 只有 1,174 B AUTO-FILL BLOCKED；**無 12-13 內容報告**；12-14 **無** `2026-12-14-ZP-daily-content.md`（18:09 實查 False） | **PARTIAL**（12-13 到期 MISSING → 補投真實交付但契約不全）／12-14 **PENDING** |
| **ZP-weekly-meta** | `12-11 19:23:00.606`（**+0.6s**）；next `12-18 19:23` | 無 run；末次 `11/27 19:32:09 exit=0` | 12-11 **0 行** | `2026-12-11-ZP-weekly-meta.md` **45,594 B @19:31:43**，四欄+來源齊 | **PARTIAL**（缺總線；本週輪完成） |
| **ZP-blog-deepfix** | `12-12 20:17:00.291`（**+0.3s**）；next `12-19 20:17` | 無 run；末次 `11/28 20:22:58 exit=0` | 12-12 **0 行** | `2026-12-12-ZP-blog-deepfix.md` **14,915 B @12-13 00:23:18**，四欄+來源齊 | **PARTIAL**（缺總線；本輪完成） |
| **ZP-k3-review** | `12-14 12:05` → **`12:18:23.540`（+13m23.5s）**；next `12-15 12:05` | 無 run；末次 `12/09 12:09:41 exit=0` | 12-14 **0 行**（bus 仍 177） | `2026-12-14-ZP-k3-review.md` **15,857 B @12:19:21** 四欄+來源齊 + `independent-verify-2026-12-14.json` **2,550 B @12:19:26**（自報 DELIVERED 已核實存在） | **PARTIAL**（真交付、單條遲到、缺 preflight/鎖/總線） |
| **ZP-cron-watchdog** | **`12-14 18:07:00.351`（+0.351s 按點）**；next `12-15 18:07` | 腳本腿未跑；末次 `12/09 18:07:40 exit=1` | 腳本/prompt 型，不寫 bus | 本文件 + facts JSON（18:09） | **PARTIAL**（按點交付；腳本告警腿停擺另記） |

**k3 12-14 的「真交付」不只靠自報**：`independent-verify-2026-12-14.json` 已實查存在（2,550 B，12:19:26，晚報告 5 秒），且報告首段 `c72d37b7` 與 `HEAD` 一致；但該輪**無** run-context 刷新、**無** `lane.lock`、**無** bus 行，且 12:18 投遞時距 12:05 已 +13m23s——**按點≠準點，交付≠閉環**。

---

## §3 逐條判定與 recovery_plan（B/C）

### §3.1 ZP-daily-content — PARTIAL（12-13 補投真實交付，契約不全）／12-14 18:17 PENDING

**事實**：12-13 18:17 到期時 **零**投遞、零 wrapper、零 bus（Windows 已 Disabled、主機休眠）→ 12-14 08:53:48 補投；08:54:34 preflight `ok`（key `08ef69b7bba3b982`），**寫 run-context + 搶 `lane.lock`（pid 23320）**；08:57:58／08:58:03 產出 `money-word-layers`／`gsc-recount`；08:57:03 staged `CategoryIndustries.tsx`；**09:06 commit `c72d37b7`（單檔，紙袋三語行業卡 100→10），`HEAD==origin_ssh/main`、ahead 0** → **內容真的交付並上線了**。但 **沒有** `2026-12-13-ZP-daily-content.md` 或 `2026-12-14-ZP-daily-content.md`、**沒有** bus completion 行、**沒有**解鎖（見 §4）。

**判定**：不是 `MISSING`（有真實交付），也不是 `OK`（四件缺二）；`PARTIAL`。12-14 18:17 到點前，今日輪 `PENDING`。

- `recovery_plan.action = modify_payload`
- `reason`：DSH prompt 收尾缺 finalize；不是內容失敗，也不是憑證失敗（12-14 preflight `trigger_runtime` 已 `ok`，明示 credential checks 為 Windows-wrapper-only）。
- `evidence`：
  - `tail -1 .hermes/logs/lane-runs.jsonl`
  - `ls .hermes/logs/2026-12-14-ZP-daily-content.md`
  - `git log -1 --stat c72d37b7`
  - `cat .hermes/locks/lane.lock`
- `retry_after_days = 0`（下一輪 18:17 補收尾 + 處理 k3 12-14 §2 剩餘紙袋 6 處；**不重做**已交付）

### §3.2 ZP-k3-review — PARTIAL（12-14 交付成立，缺總線）

**事實**：12:18:23 投遞（+13m23.5s，單條遲到非積壓），12:19:21 報告 15,857 B 四欄齊，12:19:26 verify JSON 齊。`lane-runs` 仍 177、無 12-14 行；`run-context-ZP-k3-review.json` 仍停在 **12-09 12:05:25**；無 `lane.lock` 取得記錄。

**判定**：`PARTIAL`。內容面 k3 本輪已自糾 12-13 的 stale premise（credential gate 降為 Windows-rollback P1），**下一輪不得再把它當 DSH P0**。

- `recovery_plan.action = modify_payload`
- `reason`：只補收尾（preflight → 報告 → bus），不重做 12-14 驗收。
- `evidence`：`python scripts/lane-preflight.py --lane ZP-k3-review`；`ls -l .hermes/logs/2026-12-14-ZP-k3-review.md .hermes/logs/independent-verify-2026-12-14.json`；`tail -1 .hermes/logs/lane-runs.jsonl`
- `retry_after_days = 0`

### §3.3 ZP-weekly-meta（12-11）／ZP-blog-deepfix（12-12）— PARTIAL，今日不到期

兩條均**按點投遞**（+0.606s／+0.291s）、**報告四欄+來源齊**（45,594 B／14,915 B）、**bus 各 0 行**、**wrapper 無 run**。今日 12-14 為週一，兩條均不到期（next 12-18／12-19）。

- `recovery_plan.action = modify_payload`；`evidence`：`python scripts/dsh-lane-bus.py status --lane=ZP-weekly-meta`（同構 `--lane=ZP-blog-deepfix`）；`retry_after_days = null`（到期輪補收尾）

### §3.4 總線完整性異常（P1，非車道失敗）

- **`MANUAL_PREFLIGHT_AS_SCHTASKS`（復發 1，無新樣本）**：`lane-runs` 第 177 行 `trigger=schtasks` / `phase=preflight` / `wrapper_exit=10` / `2026-12-13 08:22:52`，但 Windows 任務自 12-09 20:20:47 已 Disabled、wrapper 日誌無 12-13 記錄 → **人工/測試 preflight 被記成 schtasks**，並被 `lane-status` 當成 12-13 daily 當日終態（`BLOCKED`）。本輪 **0 新樣本**（bus 仍 177），不增計數。
- **`DSH_ONLY_TRIGGER_OFF_BUS`（復發 4 → 5）**：DSH 五輪持續產報告但 `completion` 行 0；12-14 daily 補投首次做到 run-context + 鎖，仍未 finalize。`action = modify_payload`，owner = host / scripts owner。
- **`LANE_STATUS_FALSE_POSITIVE_DSH_DELIVERY`（復發 1 → 2）**：08:54 快照把「DSH 已投遞」寫成 `CONTENT_DELIVERED_BUT_BUS_PARTIAL`＋「交付真实」，而 `report=null`；同時 k3 12-14 仍 `PENDING` 而其報告 12:19 已落盤 → 快照既**語義錯**又**已 stale**。
- **`WRAPPER_EXIT_MASKS_FINALIZE`（無新樣本）**：12-10 起無 wrapper 輪，缺陷只在 `-Rollback` 回退路徑生效；保持 open 不增計數。
- **`SCRIPT_LEG_DEAD`（watchdog 自身，P2）**：`cron-ZP-cron-watchdog.log` 末次 `watchdog run end 2026/12/09 18:07:40 exit=1`；腳本告警腿自切換後停擺，本 prompt 輪替代。**不得**為此重啟 Windows 任務（會與 DSH 雙跑）。

---

## §4 鎖檢查（E：只報告，不代刪）

| 鎖 | 事實 | 判定 | 處置 |
|---|---|---|---|
| `.hermes/locks/lane.lock` | `lane=ZP-daily-content`、`pid=23320`、`acquired_at=2026-12-14 08:54:34`、`host=JEROME`；`Get-Process -Id 23320` **無進程**；本輪採樣 18:09 → 已持 **9h14m**，TTL 3600s（09:54:34）早過期 | **STALE / 孤兒**（12-14 daily 補投 finalize 未跑） | **只報告**。按 §0.35.5，18:17 daily preflight 遇 >3600s 陳舊可自行接管；看門狗**不代刪、不代搶**。若 18:17 後仍見此鎖且無新報告，下一輪再升級為 P0。 |
| `SESSION_LOCK.md` | 頂部 = `✅ 已释放 — 2026-12-08 07:15`；無 12-08 後「🔒 持有中」 | 無人工持有 | 不涉及；本輪只寫 `.hermes/logs/`，不寫 `src/`，不觸發 §0.35.7 雙條件 |

> 反例（今日正向）：daily 12-14 補投**是在持鎖下寫 `src/`**（08:54:34 取鎖 → 08:57:03 stage），與 `ZP-blog-deepfix|SRC_WRITE_WITHOUT_LOCK`（12-06 無鎖寫 blog）相反；該單維持 open、不增計數，但可作下輪證明鎖協議可執行。

---

## §5 自進化（D：復發計數／不重複開單）

`ZP-cron-watchdog-state.json` → **v13**（`updated_at=2026-12-14T18:09+08:00`）。

| 簽名 | 動作 | recurrence | last_seen | 依據 |
|---|---|---:|---|---|
| `ZP-cron-watchdog\|DSH_ONLY_TRIGGER_OFF_BUS` | 復發 +1（4→5） | 5 | 2026-12-14 18:09 | k3 12-14 無 preflight/鎖/bus；daily 補投只寫 run-context+鎖 |
| `ZP-cron-watchdog\|LANE_STATUS_FALSE_POSITIVE_DSH_DELIVERY` | 復發 +1（1→2） | 2 | 2026-12-14 18:09 | 08:54 快照 `report=null` 卻寫「交付真实」；k3 12-14 仍 PENDING |
| `ZP-cron-watchdog\|REPO_DIRTY_NONSRC` | 復發 +1（6→7） | 7 | 2026-12-14 18:09 | porcelain 157／`src/` 0／staged 0 |
| `ZP-cron-watchdog\|OVERDUE_BATCH_DELIVERY` | 無新積壓，計數不增 | 4 | 2026-12-14 08:53 | 本輪 watchdog +0.35s、k3 +13m23s（單條）→ 非批次 |
| `ZP-cron-watchdog\|MANUAL_PREFLIGHT_AS_SCHTASKS` | 無新樣本 | 1 | 2026-12-14 09:00 | bus 仍 177 |
| `ZP-daily-content\|LANE_LOCK_LEAKED_AFTER_ROUND` | **新增 1 單** | 1 | 2026-12-14 18:09 | `lane.lock` 孤兒 9h14m（pid 死、TTL 過期、無報告） |
| `ZP-cron-watchdog\|STALE_CREDENTIAL_BLOCKER` | **閉合** | 1 | 2026-12-14 12:19 | k3 12-14 已自糾（改列 Windows-rollback P1），DSH 腿 P0 未復發 |
| `ZP-weekly-meta\|DSH_LATE_OFF_BUS` | 保持 open（next 12-18） | 3 | 2026-12-14 09:00 | 今日不到期 |
| `ZP-blog-deepfix\|DSH_LATE_OFF_BUS` | 保持 open（next 12-19） | 2 | 2026-12-14 09:00 | 今日不到期 |
| `ZP-blog-deepfix\|SRC_WRITE_WITHOUT_LOCK` | 保持 open（無新樣本） | 1 | 2026-12-06 09:45 | 今日 daily 反而持鎖寫 src |
| `ZP-cron-watchdog\|WRAPPER_EXIT_MASKS_FINALIZE` | 保持 open（無 wrapper 輪） | 1 | 2026-12-09 12:09 | Windows Disabled |

**未重複開單**：12-13 的 `+887/+877min 補投` 併入 `OVERDUE_BATCH_DELIVERY`（watch item）；12-13 的 `daily 自然輪 MISSING` 併入同簽名 + `DSH_ONLY_TRIGGER_OFF_BUS`；紙袋殘留屬內容面，歸 daily NEXT，不在看門狗重開 ticket。

---

## §6 `lane-status` 所需事實（供下一輪生成器／preflight 驗收）

現檔 = `lane-status.json` @ `2026-12-14T00:54:35.133Z`（bus 177／ATTENTION／problems 4），**由 daily 12-14 補投 preflight 生成，非本輪**。以本檔事實，正確值應為：

| lane | 12-14 day 應為 | 現檔值 | 差異原因 |
|---|---|---|---|
| ZP-daily-content | `PARTIAL`（12-13 補投真實交付、無報告/總線/解鎖）＋ 12-14 18:17 `PENDING` | `CONTENT_DELIVERED_BUT_BUS_PARTIAL`（`report=null`） | 生成器把 DSH `lastDelivery` 當內容交付 |
| ZP-k3-review | `PARTIAL`（報告 + verify 已存在） | `PENDING`（`report=null`） | 快照 08:54 早於報告 12:19 |
| ZP-weekly-meta | `PARTIAL`（12-11） | `CONTENT_DELIVERED_BUT_BUS_PARTIAL` | 今日不到期；語義同類 |
| ZP-blog-deepfix | `PARTIAL`（12-12） | `CONTENT_DELIVERED_BUT_BUS_PARTIAL` | 今日不到期；語義同類 |
| ZP-cron-watchdog | `PARTIAL`（本輪按點，腳本腿停擺） | `scheduler: null` | watchdog 無獨立 status 條目 |

**刷新注意**：只用能讀 DSH 的進程（preflight 腿）刷新；**勿** `--no-sched`（12-10/11/12 無 bus 行，會造出假 `MISSING`）；刷新後若 daily 12-14 18:17 仍在飛，應記 `PENDING/RUNNING`，不得記「交付真实」。

---

## §7 本輪不做的事（邊界聲明）

1. 不改 `src/`、不寫 Blog、不改 title／價格／MOQ／交期真值（內容屬 daily 腿）。
2. 不跑 `lane-preflight.py`（會搶 `lane.lock`，直接破壞 18:17 自然輪）。
3. 不刪／不搶任何鎖（含孤兒 `lane.lock`）；不代刪他人變更。
4. 不建立／修改／啟用任何定時任務；不重啟 Windows `\ZP-*`。
5. 不改寫 `lane-runs.jsonl`／`lane-status.json`／既有報告；本輪只新增自身三件產物。
6. 不把「DSH 已投遞」「mtime 新鮮」「wrapper exit=0」「報告自報」單獨當成功。

---

*本文件與 `2026-12-14-ZP-cron-watchdog-facts.json`、`ZP-cron-watchdog-state.json` v13 同批落盤；無 commit、無 push（看門狗產物不單獨佔用 build 配額，隨下一輪車道 push 帶出）。*
