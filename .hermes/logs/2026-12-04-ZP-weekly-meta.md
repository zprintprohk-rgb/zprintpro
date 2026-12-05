# 2026-12-04 ZP-weekly-meta 週復盤 ＋ 12 月首個週五月度資源復盤（NO_NEW_GSC_WINDOW · 全項 HOLD · 調度 dsh FAILED 升級）

VERDICT: PARTIAL
CONSUMED: `.hermes/logs/run-context-ZP-weekly-meta.json` @ 2026-11-27 19:23（**已過期 7 天**，preflight 未於本日執行）｜`.hermes/logs/lane-status.json` @ 2026-12-02 18:07（bus 168 條，verdict=ATTENTION，problems=5）｜`.hermes/cron-prompts/lane-results-bus-contract.md` §一–§八｜`.hermes/logs/periodic-review-weekly-2026-12-04.json/.md`（12 runs；腳本 19:5x 生成）｜`.hermes/logs/periodic-review-monthly-2026-12-04.json/.md`（73 runs）｜`.hermes/logs/flywheel-learning-ledger.json`（updated_at 2026-11-30 12:20，只讀）｜`.hermes/logs/strategy-task-queue.json`（70 tasks，只讀）｜`重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md`（含 11-30 北極星重定基）｜`GSC数据/24小时|7天|28天…2026-11-28.xlsx`｜`GSC数据/gsc-query-page-28d-freshest-api-2026-11-26.csv`｜`GSC数据/gsc-query-page-28d-end1123-api-2026-11-26.csv`｜`重要文件/gsc-2026-11-28-four-window-analysis.json`（只讀）｜`.hermes/logs/2026-11-27-ZP-weekly-meta.md`＋`…-gsc-fix-decision.json`｜`.hermes/logs/2026-12-01-ZP-k3-review.md`＋`independent-verify-2026-12-01.json`｜`.hermes/logs/2026-11-28-ZP-k3-review.md`｜`.hermes/logs/2026-11-28-ZP-blog-deepfix.md`｜`.hermes/logs/geo-probe-2026-11-27.json`｜`.hermes/geo/geo-ai-probe-2026-11/summary-s2.md`｜live fetch 2026-12-04：zh-hk food blog、en small-batch PDP（HTTP 200）
DELIVERED: `.hermes/logs/2026-12-04-ZP-weekly-meta.md`、`.hermes/logs/2026-12-04-ZP-weekly-meta-hold-state.json`；腳本產物 `.hermes/logs/periodic-review-weekly-2026-12-04.json/.md`、`.hermes/logs/periodic-review-monthly-2026-12-04.json/.md`（零 `src/` 寫入、零共享隊列/賬本/看板改寫、零標題改動、零 push）
NEXT: 2026-12-07 起首個 7d 技術讀數（11-27 手工批需 data day ≥12-04；11-30 G1 需 data day ≥12-07）；2026-12-11 下一週五輪重讀新導出，若 data day ≥12-01 才做 11-08 批首個 28d 經營判決；K3-admin 先修 dsh headless 憑證；ops 補 12-04 GSC 導出與完整 query×page（分頁）。
數據來源: 結果總線（`lane-runs.jsonl` 169 條，weekly 6 條）｜`lane-status.json` 2026-12-02｜`periodic-review-weekly|monthly-2026-12-04`（`strategy-feedback.py`，DSH runtime python，非 PATH 上的 hermes venv）｜GSC 11-28 三檔（data day 11-26，openpyxl 圖表/國家/查詢三法復算）｜GSC query×page 11-26（2,274 行，與 28d 檔不對賬）｜git log 2026-11-28..12-04（HEAD=origin/main=`9b15b3a3`，ahead 0）｜11-27/11-28 weekly、11-28/12-01 k3、11-28 blog-deepfix 報告｜live HTTP 200 兩頁。完整清單見 §10；無估算、無編造、未用轉化/訂單數據。

---

## 0. 結論（三行）

1. **不是「恢復」，也不是「崩盤」：是「質量未回、窗口未到」。** 28d 為 **544 點擊／33,312 展示／CTR 1.63%／加權位次 18.32**；與 11-25 檔（544／32,483／1.675%／18.13）相比點擊 0 增長、展示 +829（+2.6%）、CTR −0.04pp、位次退 0.19；與 10-30 質量基線（496／21,127／2.35%／13.56）相比展示 +57.7%、點擊 +9.7%、CTR −0.72pp、位次退 4.76。**展示擴張、點擊質量仍弱。**
2. **今天最關鍵的事實是「判決窗缺失」，不是「判決結果」。** 最新 GSC 導出仍是 **2026-11-28（data day 2026-11-26）**，沒有 12-01..12-04 的新導出；ledger `window_math` 原定 **2026-12-04 = 28d 82.1%** 的 11-08 批經營判決行**無數據可讀**。因此 11-08 批、11-18 food desc 批、11-27 手工批、11-30 G1 批**全部 HOLD**，不是 SCALE、不是 STOP、不是「無變化」。
3. **生產側本週大量真值批已 push，但獨立核驗仍 FAIL；調度側已惡化到需人工。** 11-28 k3 對 11-27 批判 PARTIAL（SB 車價 $0.55 vs 表 $0.60、doujin 10/10 FAIL）；12-01 k3 再判 paper-bags 正文 **14 處 100 MOQ**、doujin **8 處殘基全 FAIL**；12-01 18:20 daily、12-02 12:05 k3、12-02 18:17 daily 三次 `dsh_exit=1`，daily 同因連續 2 次已到 **dead_letter 候選**，12-03/12-04 無任何 run 記錄，需 K3-admin 修 headless 憑證。

> **VERDICT 釋義**：`PARTIAL` ＝ 週復盤、月度段、GSC 四窗、query×page 完整性判定、AEO 實測、GEO 狀態、調度診斷均已交付；但 **28d 經營判決窗不存在**、**CTR/snippet 提案按規則 HOLD（0 個）**、**GEO 12/12 無可比基線**、**生產變更的獨立核驗仍 FAIL**。不是 OK，也不是空轉。

---

## 1. STEP 0 · 總線消費、冪等與本輪入口

### 1.1 入口事實：Windows 輪未啟動，本輪是手動會話

| 項 | 事實 | 本輪處置 |
|---|---|---|
| Windows `ZP-weekly-meta` | 排程 Next `2026-12-04 19:23`，但 19:47 時 `.hermes/locks/lane.lock` **不存在**、`run-context` 仍為 **11-27 19:23**、`cron-ZP-weekly-meta.log` 最後一行是 **11-27 19:32** | 判 **SCHEDULER_NO_RUN_TODAY**；本輪由 DSH 定時消息入口手動執行，**不冒充自然輪成功** |
| `preflight` | 未執行；無鎖、無本日 run-context | 不調用寫操作前檢查；本輪**零 src 寫入**，只寫本車道日誌 |
| `previous_run`（以總線為準） | `ZP-weekly-meta-20261127T193209-1272`：**PARTIAL**、pushed=true、report 在盤 | 繼承其 NEXT；不重做 11-27 DELIVERED |
| `retry_queue`（11-27 context） | 11-20 FAILED 已於 11-27 閉合為「機械失敗×業務等價」；`suppressed_retry_queue=[]` | 不重提 9 文件、不改總線 |
| 冪等鍵 | 11-27 key `5d9d752c5405e3f0` 已消費；本日手動會話未生成新 key | 新產物按日期命名；下輪 preflight 會生成新 key，不與本輪衝突 |
| 腳本執行 | `python`（PATH 上的 hermes venv）報 `uv trampoline failed`；改用 **DSH runtime python** 成功 | 屬執行環境事實，不把腳本失敗寫成業務 BLOCKED |
| 反饋器 | weekly：12 runs、attention=0、new_tasks=0、learning=0；monthly：73 runs、attention=0、new_tasks=0、learning=0 | 只消費腳本結論；月度資源段另行以 GSC 證據補，不改腳本判定 |

> 總線完整性觀察（新記）：`lane-status.json` 生成於 **12-02 18:07**，早於同日 18:17 的 daily 實跑；`run-context` 更早至 11-27。**三層（排程器／總線／當日報告）本日沒有同步點**，所以 §8 只用「總線＋報告＋日誌」三方對賬，不用 mtime、不用 wrapper=0。

### 1.2 本週跨界避讓

- 本輪只讀共享總線、賬本、隊列、看板；**未改寫** `lane-runs.jsonl`、`lane-status.json`、`strategy-task-queue.json`、`flywheel-learning-ledger.json`、`coordination-board.json`。
- `strategy-task-queue.json` 由腳本以 `--write-queue` 執行後**無變更**（mtime 仍 11-28 20:20，new_tasks=0），不構成共享寫入。
- 工作樹存在他人未提交變更（`lane-status`、`coordination-board`、`run-context-*`、`public/sitemap-image.xml` 等）；本輪**未 add、未 commit、未 push**。

---

## 2. 週復盤四欄（窗口 2026-11-28..2026-12-04）

### 2.1 生產變更（只列有 commit／部署／線上證據的批次）

| 日期 | 批次（唯一意圖） | 主 URL／面 | commit | 部署證據 | 獨立核驗 | 判定 |
|---|---|---|---|---|---|---|
| 11-28 | Q7–Q21 真值／承接大批判（place-cards SKU 補位、價格符號、MOQ/交期、港鐵站撤下、guide 301 回歸、blog 免運/FSC/48h 條件化） | 三語 PDP／類目／blog | 代表 `bdfe8544`、`3a0eaf7d`、`0e3c25d2`、`51e33bf8`、`ec714edf`（20+ src commit） | 已 push（HEAD 祖先） | 11-28 k3：49 條斷言分簇 PASS/FAIL；SB 車價與 doujin 仍 FAIL | **DEPLOYED / 線上 PARTIAL** |
| 11-28 | `ZP-blog-deepfix` BATCH 6：三語 blog 認證聲明 24 處／29 編輯 | 三語 `blog-data/*.json` | `bbfcd8eb`（3 src files） | 已 push；lane 自報 PARTIAL | 無 node/pwsh 門禁、無獨立線上核驗 | **DEPLOYED / 未核** |
| 11-29 | food-packaging 深度復活（一手資產 4 件、12 段 2 FAIL 清零） | `/zh-hk|en|ja/blog/food-packaging-printing-guide/` | `7ae8271d`（5 src files） | 已 push；今日 live 200，首屏直答完整 | 12-01 k3 未列 FAIL；**無獨立 PASS 記錄** | **DEPLOYED / 內容 PASS（首屏）** |
| 11-30 | P0-4 詢盤承接 2.0：354 條裸 `wa.me` 預填＋`micro_click` 分離＋QuoteForm 補交貨地/期望日期/檔案狀態 | 全站內容 CTA、QuoteForm | `bc8b604d`（6 src files） | 已 push（後續批次帶上） | 12-01 k3 未給整體 PASS；表單送達未獨立核 | **DEPLOYED / 未核** |
| 11-30 | P0-5 真值收口：72h／QuoteForm 15,000+·4.9★／cart 未開通提示／en SB 同價 0.45–0.60／sticker chrome | 三語 chrome、PDP、cart | `c575d8d6`（28 src files）、`627b3f63`、`9627a379`、`ebb86f65` | 已 push；生產者 5/5；CF success（報告） | 12-01 k3：paper-bags 正文 **14 處 FAIL**；doujin 8 處 FAIL | **DEPLOYED / 線上 PARTIAL** |
| 11-30 | Q22 紙袋 MOQ 100→10（標題／CSV／鏡像）＋即日上限 1,000＋傳單標準 2 天 | 紙袋類目／PDP／seo.ts | `ab1840ca`（11 src）、`2605ca63`、`5f0deda6`、`7cf02780` | 已 push；三語 title PASS（12-01 k3 3/3） | **正文 14 處仍 100**（zh 5/en 4/ja 5）＋FAQ「100-250」 | **DEPLOYED / 標題 PASS、正文 FAIL** |
| 11-30 | G1 單變量：design-file-specs zh-hk title/desc（300DPI·CMYK·3mm 出血） | `/zh-hk/blog/design-file-specs/` | `bf54ae48`（3 src） | CF check run `141478337048`=success，deployed `2026-11-29T20:11:01Z` | 7d 需 data day ≥12-04；**0 天暴露** | **DEPLOYED / HOLD** |
| 12-01 | 只交付 k3 報告與 independent-verify JSON | 全站 47 條 | `9b15b3a3`（docs only） | 已 push | 10 PASS／32 FAIL／5 PENDING（層 1）；13/24（層 2） | **PARTIAL** |
| 12-02–12-04 | **無 src 生產變更**；daily/k3 連續 dsh 失敗 | — | 無 | 無 | 無 | **NO_PRODUCTION** |

> 邊界：表中「已 push」不等於「已獨立證明線上正確」。11-30 的 P0 批多為生產者自測 5/5；12-01 k3 的 FAIL 才是獨立證據。**不把 commit 數、文件數、報告數當驗收**。

### 2.2 測量報告（移動窗；只讀數，不判勝負）

**全站四窗（GSC 11-28 導出，data day 11-26；openpyxl 圖表／國家／查詢三法復算一致）**

| 窗 | 點擊 | 展示 | CTR | 加權位次 | 對比上一檔（11-25 導出） | 判讀 |
|---|---:|---:|---:|---:|---|---|
| 24h | 16 | 1,204 | 1.330% | 21.11 | 11-25：25／1,138／2.197%／17.67 | 單日噪聲，不作趨勢 |
| 7d（11-19..11-26） | 127 | 10,253 | 1.239% | 25.37 | 130／10,102／1.287%／24.74 | 點擊 −3、展示 +151、CTR −0.048pp、位次退 0.63；**重疊 5 天** |
| 28d（10-29..11-26） | 544 | 33,312 | 1.633% | 18.32 | 544／32,483／1.675%／18.13 | 點擊 0、展示 +829（+2.6%）、CTR −0.042pp、位次退 0.19；**重疊 24 天** |
| 10-30 質量基線 | 496 | 21,127 | 2.35% | 13.56 | — | 展示 +57.7%、點擊 +9.7%、CTR −0.72pp、位次退 4.76 |

**三市場（28d／7d；展示加權位次）**

| 市場 | 28d 點擊／展示／CTR／位次 | 7d 點擊／展示／CTR／位次 | 讀法 |
|---|---|---|---|
| 中國香港 | 398／17,346／2.294%／15.10 | 97／4,493／2.16%／18.34 | 第一主戰場：73.2% 點擊、52.1% 展示；7d 位次略退 |
| 日本 | 48／4,485／1.070%／23.78 | 7／1,111／0.63%／23.14 | 8.8% 點擊、13.5% 展示；7d 點擊效率弱 |
| 美國 | 24／5,825／0.412%／30.22 | 2／3,187／0.063%／42.08 | **7d 展示 = 28d 美國的 54.7%，但 7d 僅 2 點擊、位次 42.08**；屬展示膨脹，不是需求質量 |

> 美國 7d 展示 3,187 占全站 7d 的 31.1%，而點擊只占 1.6%。同期 en 頁面 7d 合計 **3,837 展示／18 點擊／CTR 0.47%／位次 37.90**。這與 11-20 起 D→E 段「展示升、位次退、CTR 腰斬」同型；**不得記到任何單頁 title/desc 頭上**。

**`食品包裝印刷`（query 級；滾動窗，非同窗）**

| 指標 | 11-25 導出（data 11-23） | 11-28 導出（data 11-26） | 變化 |
|---|---:|---:|---:|
| 28d 展示／點擊／位次 | 156／0／9.28 | **167／0／9.78** | 展示 +11、位次退 0.50、點擊仍 0 |
| 7d 展示／點擊／位次 | 58／0／11.59 | **60／0／13.77** | 展示 +2、位次退 2.18、點擊仍 0 |

> 7d 已覆蓋變更後 8 天（11-19..11-26），技術上「乾淨 7d」；但 **28d 只有 8/28（28.6%）**，且缺 SERP snippet 證據 → 只能 HOLD，不能因 0 點擊改 title。

**query×page 完整性（本輪新發現，重要）**

| 項 | 數值 | 判定 |
|---|---:|---|
| CSV 行數 | 2,274 | — |
| CSV 展示合計 | 18,335 | 僅 28d 檔 33,312 的 **55.0%** |
| CSV 點擊合計 | 63 | 僅 28d 檔 544 的 **11.6%** |
| 結論 | **CANNIBALIZATION_NOT_MEASURABLE** | 不是同窗完整 join；頁面份額只能 **DIRECTIONAL_ONLY** |

方向性示例（**不是判決**）：

- `食品包裝印刷`：3 URL，合計 283 展示（僅覆蓋部分）——PDP `food-boxes` 136@14.5（48.1%）、blog `food-packaging-printing-guide` 132@7.9（46.6%）、類目 15@38.3（5.3%）。**PDP 與 blog 幾乎五五分流**，與 11-27 的 90d join（blog 51%／PDP 37.7%）不同；在完整 join 缺失前，不能把 blog 當唯一主承接。
- `海報印刷`：9 URL，top 份額僅 21.6%；`印海報`：8 URL，top 17.0%；`貼紙印刷`：6 URL，top 28.0%；`書刊印刷`：4 URL，top 32.0%。**同詞多頁分流是結構性形態**，但缺完整 join，不做 301/canonical/合併預判。

**窗口數學（data day 11-26 為準）**

| 批次 | 部署日 | 變更後天數 | 7d 100%？ | 28d ≥82%？ | 判定 |
|---|---|---:|---|---|---|
| 11-08 批（8 個 EXP） | 11-08 | 18/28 = **64.3%** | 是 | **否** | HOLD；12-04 82.1% 行**無導出** |
| 11-18 food desc | 11-18 | 8/7（7d 已滿） | 是 | 8/28 = **28.6%** | 7d 只做方向；28d HOLD |
| 11-27/28 手工批 Q1/Q2/Q4/Q5-A/Q6/Q7（Q7 於 11-28 01:05） | 11-27–11-28 | **0** | 否 | 否 | HOLD；7d 門**未開始**，不得判 FAIL |
| 11-30 G1 design-file-specs | 11-30 | **0** | 否 | 否 | HOLD；7d 最早 12-07 |
| 12-01 以後 | 無 src | 0 | — | — | NO_PRODUCTION |

### 2.3 PARTIAL 跟進（只處理 NEXT，不重做 DELIVERED）

| 來源 | 已交付（不重做） | 本輪處理 | 狀態 |
|---|---|---|---|
| weekly 11-27 NEXT-1 | 食品 7d 讀數條件（data day ≥11-25） | 已讀：60／0／13.77；只作方向 | **DONE** |
| weekly 11-27 NEXT-2 | 11-28 k3 獨立復探 11-27 七個 commit | 11-28 k3 PARTIAL：SB 表 10 pcs=$0.60 vs 車價 $0.55；doujin 10/10 FAIL | **PARTIAL** |
| weekly 11-27 NEXT-3 | blog-deepfix 11-28 自然輪 | 實跑 PARTIAL；BATCH 6 三語；正文深處仍有殘留；無 node/pwsh 門禁 | **PARTIAL** |
| weekly 11-27 NEXT-4 | 12-04 月度段＋11-08 批 28d 判決 | 月度段已生成；**28d 判決行無數據**（最新 data day 11-26） | **PARTIAL（窗缺失）** |
| weekly 11-27 NEXT-5 | 不改 food desc／title、不做三 URL 合併 | 已遵守：title/desc 未動、無 src 寫入 | **DONE** |
| weekly 11-27 NEXT-6 | 把 `retest_gate_2026_11_27` 追加進 ledger | 賬本仍無此 key（updated_at 11-30，最後 gate 11-25） | **OPEN（未合入）** |
| k3 12-01 | 47 條層 1＋37 條層 2 獨立核驗 | 10 PASS／32 FAIL／5 PENDING；paper-bags 正文 14 FAIL、doujin 8 FAIL | **PARTIAL → 升級** |
| daily/k3 12-01–12-02 | 三次 dsh exit=1 的 failure.md | 12-03/12-04 無 run；見 §8 | **DEAD_LETTER 候選** |

### 2.4 學習止損（每個到期實驗給 SCALE／HOLD／FIX／STOP）

| 實驗／批次 | 證據 | 判定 | 理由 |
|---|---|---|---|
| `EXP-FOODBOX-OPP01` | 167／0／9.78；7d 60／0／13.77；QP 3 URL 分流；SERP snippet 缺 | **HOLD** | 7d 技術乾淨但 0 點擊；28d 僅 28.6%；缺同窗 join＋snippet；不疊第二變量 |
| `EXP-1108-SMALLBATCH-SNIPPET` | 無 snippet 變更；真值修復非判決窗 | **HOLD** | 14d 未滿；避免把真值修復誤當 CTR 實驗 |
| `EXP-GEO-S1` | 12 問無固定引擎原文／citation URL | **HOLD（BLOCKED／NO_COMPARABLE_BASELINE）** | 無可比基線；不以普通 WebSearch 替代 |
| `EXP-1130-G1-DESIGN-FILE-SPECS` | 11-30 部署；data day 11-26 = 0 天 | **HOLD** | 7d 門 12-07；首個可讀導出約 12-10；不得提前讀 |
| 11-08 批 8 個 EXP | 28d 64.3% | **HOLD** | 未達 82% 判決門；不 SCALE、不 STOP 刪頁 |
| 11-27/28 手工批 Q1/Q2/Q4/Q5-A/Q6/Q7 | 0 天暴露 | **HOLD** | 7d 門未開始；不是 FAIL（不能把「沒數據」當「失敗」） |
| 全站 11-20 突移 | 7d 展示 31% 集中在美國、CTR 0.06% | **MEASURE** | 未歸因共變量；不派內容、不判 STOP |
| doujin 殘基 | 12-01 k3：8/8 FAIL（¥7,500/注文、24h、DHL 2-4） | **FIX** | 真值／承諾矛盾，owner=daily；不是本車道改 |
| paper-bags 正文 | 12-01 k3：14 處 100 MOQ | **FIX** | 標題與正文自相矛盾；owner=daily＋host 白名單 |

- 本輪 **無 SCALE、無 STOP 刪頁／noindex、無新長文、無標題改動**。
- **STOP 不等於自動刪頁**：此處 STOP 只針對「做法」（停止加文章、停止批量改 title、停止把 FAQ schema 當富結果槓桿），不針對任何既有頁面。

---

## 3. 北極星與漏斗口徑（按 AGENTS §0.37 ＋ 11-30 重定基）

| 漏斗層 | 本輪可得 | 不得誤稱 |
|---|---|---|
| 搜索可見性 | 同詞同頁展示、點擊、CTR、位次（28d／7d，data day 11-26） | 詢盤、訂單、營收 |
| 意向微轉化 | WhatsApp 點擊、郵件點擊、報價表單開始：**本輪未採集／不接入**（§0.37 關閉 GA4/008/訂單在線接入） | 已聯繫、真實詢盤、合格詢盤 |
| 表單提交 | 未做「落庫＋通知送達」雙向核驗 | 前端 success 事件 |
| **合格詢盤（主北極星）** | **UNKNOWN／待補**（無人工台賬；不得用 WA 點擊或表單行估算） | 所有 WA 點擊、所有表單行、所有郵件點擊 |
| 商務結果 | 人工報價／人工確認訂單／成交額：**UNKNOWN／待補** | checkout／cart／Airwallex 成功 |

- **主指標**：每週合格詢盤數（locale × landing page × 詞簇）。本輪無人工台賬 → **UNKNOWN**，不估算、不補空。
- **驅動指標**：GSC 展示／點擊／CTR／同詞同頁位次。本輪以 28d 為主、7d 為方向、24h 僅噪聲。
- **明確排除**：checkout／cart／Airwallex 不得計入成交；WhatsApp／email／quote form 點擊只算意向微轉化。

---

## 4. CTR／snippet 提案（最多一個；本輪 0 個，HOLD）

**裁決：HOLD，不發提案。** 候選仍只有 `食品包裝印刷 → /zh-hk/blog/food-packaging-printing-guide/`，但六項前置只滿足 3 項：

| 前置 | 現狀 | 是否滿足 |
|---|---|---|
| G1/G2 且真值已清 | G1，位次 9.78；`products.ts` PK-003：100 起／HK$2.5 起 | ✅ |
| 同窗口 query×page | CSV 僅覆蓋 55% 展示／12% 點擊；PDP 136 vs blog 132 幾近五五 | ❌ **CANNIBALIZATION_NOT_MEASURABLE** |
| SERP 快照（同窗） | 最後真實快照 **11-19**（15 天前）；11-27 SERP fetch 失敗 | ❌ |
| Google 實際 title／snippet | **未取得**（11-19 只記標題與自然第 4，無 snippet 正文） | ❌ |
| 當前 title／description | title：`食品包裝印刷完全指南：材質、安全、法規與設計實務 \| 智印港`；desc（excerpt）：100 個起／HK$2.5 起／3-5 天／30 秒報價 | ✅ |
| 首屏採購信息 | 今日 live 200：100 個起、HK$2.5/個起、3-5 工作天、1 小時打稿、300DPI/CMYK/3mm、順豐/DHL 均在首屏 | ✅ |

- 上輪 P-c 的 before/after 與當量 55 仍然有效，但**未部署、未解凍、未重新提案**；不得把「提案存在」寫成「已批准」。
- 同頁同窗不得雙改：11-18 desc 仍在 28d 窗內（28.6%）；title 改動會使歸因作廢。
- 下一個可提案時點：**完整同窗 query×page＋新 SERP/snippet＋K3 解凍 title** 三者同時具備；否則繼續 HOLD。

---

## 5. GEO 固定 12 問（固定引擎；本輪 0/12 可比）

**狀態：12/12 `NO_COMPARABLE_BASELINE`。** 本車道仍無固定引擎（Google AI Overviews／Perplexity／Bing Copilot）的瀏覽器或探針執行面；普通 WebSearch 明確**不得**替代 GEO。今日只做了普通 HTTP live fetch（AEO 用），**沒有**把 fetch 文字當 GEO 答案。

| # | locale | 問題（固定集原文摘要） | 狀態 |
|---|---|---|---|
| 1 | zh-hk | 香港少量 A1／A2 海報即日印刷，落單前要確認甚麼？ | NO_COMPARABLE_BASELINE |
| 2 | zh-hk | 可移貼紙、透明貼紙和防水貼紙應該怎樣按用途選？ | NO_COMPARABLE_BASELINE |
| 3 | zh-hk | 2027 利是封訂製需要甚麼規格、文件和交期資料？ | NO_COMPARABLE_BASELINE |
| 4 | zh-hk | 宣傳單張與摺頁印刷，尺寸、紙張和數量怎樣影響報價？ | NO_COMPARABLE_BASELINE |
| 5 | en | What should I compare when choosing small batch sticker printing from China? | NO_COMPARABLE_BASELINE |
| 6 | en | How do I evaluate a catalog printing China supplier, including proofing, MOQ and delivery? | NO_COMPARABLE_BASELINE |
| 7 | en | What file and material details matter for removable or clear stickers? | NO_COMPARABLE_BASELINE |
| 8 | en | What should a 2027 custom red packet quotation include? | NO_COMPARABLE_BASELINE |
| 9 | ja | ステッカー印刷を小ロットで発注する際、素材・枚数・納期を何で比較すべきですか？ | NO_COMPARABLE_BASELINE |
| 10 | ja | 同人誌・中綴じ冊子の小ロット印刷で確認すべき仕様は何ですか？ | NO_COMPARABLE_BASELINE |
| 11 | ja | クラフト紙パッケージ印刷を中国から発注する際の確認点は何ですか？ | NO_COMPARABLE_BASELINE |
| 12 | ja | A1／A2 ポスターの短納期印刷で、入稿前に何を確認すべきですか？ | NO_COMPARABLE_BASELINE |

- `0/12` **不是引用率 0**，是「沒有可比基線」；不得寫成「AI 不引用本站」。
- 相鄰證據（**不屬這 12 問、不算 GEO 基線**）：`.hermes/geo/geo-ai-probe-2026-11/summary-s2.md` 的 7 簇 × 雙跑（11-20..11-26）已完成；C1 食品包裝 3/3 跑出現答案層、AIO 1/3；C4 紙袋 11-26 雙跑進首屏 #10。**citation URL 仍為 PARTIAL**，且問題集不同，不能替代固定 12 問。
- 機器記錄：沿用 `.hermes/logs/geo-probe-2026-11-27.json` 的 12 問原文與狀態；本輪無新增可比答案。

---

## 6. AEO 首屏檢查（三語；FAQ 不當富結果槓桿）

| Locale／頁 | 首屏是否直接回答五問 | 實測 | 判定 |
|---|---|---|---|
| zh-hk `/blog/food-packaging-printing-guide/` | 價錢、起印、交期、文件、打樣／配送 **5/5** | 首段即「100 個起印、HK$2.5 起/個、3-5 工作天、1 小時免費數碼打稿」；文件規格 300DPI/CMYK/3mm/字體外框；順豐滿 HK$500 免運、DHL 2-4 天 | **PASS（首屏）** |
| en `/product/small-batch-stickers/` | MOQ 10、價 US$0.45 紙／US$0.60 膠、proof、files、shipping **5/5** | 首屏 direct answer 已把紙／膠分價說清；300DPI/CMYK/3mm；free digital proof；US$99+ 免運 | **PASS（首屏）／頁內有 FIX** |
| ja `/product/doujinshi-printing/` | 承諾與單位仍矛盾 | 12-01 k3：¥7,500/注文、10 注文、24h、DHL 2-4 等 **8 條殘基全 FAIL** | **FAIL（繼承 12-01）** |

**AEO 觀察（不新增 schema 提案）**

- FAQ 富結果已不是槓桿（11-28 主文件 §9）；本輪**不**以 FAQ 數量、schema 數量作 KPI，也不新增 FAQPage 只為富結果。
- Schema 與可見文本：`src/app/[locale]/product/[slug]/page.tsx` L243–252 由 `generateFAQSchema(allFaqs)` 生成，`src/data/product-faqs.ts` L874 註明「可見 FAQ 手風琴與 FAQPage JSON-LD 同源」。**源碼層一致**；但因 web_fetch 只回文字、不回 `<head>`，**本輪未做 Rich Results Test／live DOM 驗證**，不寫「schema 已驗證」。
- en SB 頁有**兩組 FAQ 區塊**、MOQ 問題重複 3 次（答覆價格口徑略有差異）；屬 AEO 品質缺陷，**FIX 候選**（owner=daily），本車道不改。
- en SB 頁同時出現「10 pcs MOQ／US$0.45 per pc」與「10 sheets (MOQ)／HK$89 per sheet」兩套計價單位；首屏已清楚，但頁內深處仍易混淆 → **FIX 候選**。

---

## 7. MONTHLY_RESOURCE_REVIEW（2026-12 首個週五）

> 本段是執行層以 GSC 證據對月度資源的**提案**，不改腳本判定、不新增隊列、不自批。月度腳本本次輸出：73 runs、attention=0、new_tasks=0、learning=0；其 task decision 表與每週同構（44 DONE→STOP、6 BLOCKED_INFRA→FIX），本段不重複粘貼。

### 7.1 三市場總盤（28d／7d）

| 市場 | 28d 點擊 | 28d 展示 | 28d CTR | 28d 位次 | 7d 點擊 | 7d 展示 | 7d CTR | 7d 位次 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 香港 | 398 | 17,346 | 2.294% | 15.10 | 97 | 4,493 | 2.16% | 18.34 |
| 日本 | 48 | 4,485 | 1.070% | 23.78 | 7 | 1,111 | 0.63% | 23.14 |
| 美國 | 24 | 5,825 | 0.412% | 30.22 | 2 | 3,187 | 0.063% | 42.08 |

- 香港仍是第一主戰場（73.2% 點擊）；日本點擊份額（8.8%）高於美國（4.4%），但美國展示份額（17.5%）遠高於點擊份額 → **美國是「展示進來、點擊沒進來」的質量問題，不是「內容不夠多」**。
- 美國 7d 展示占 28d 美國的 54.7%，CTR 0.063%、位次 42.08；在完整同窗 query×page 出來前，**不把美國展示增長記為勝利**。

### 7.2 詞簇盤（28d，僅精確可見查詢行；不是全量需求）

| 市場 | 詞簇 | 28d 展示 | 28d 點擊 | CTR | 結構讀法 | 下月動作 |
|---|---|---:|---:|---:|---|---|
| zh-hk | stickers | 555 | 0 | 0% | 類目／PDP／blog 多頁分流；6 URL top 28% | HOLD（等真值），G2 承接 |
| zh-hk | books | 494 | 0 | 0% | 書刊 4 URL top 32%；blog 主承接 | HOLD，60 天重構 |
| zh-hk | packaging | 494 | 0 | 0% | food 167／食品印刷 104／訂製 65；PDP+blog 五五 | HOLD（snippet 缺） |
| zh-hk | flyers | 363 | 0 | 0% | 宣傳單張 142@45.27；摺頁改善至 17.86 | HOLD，類目重構 |
| zh-hk | posters | 337 | 0 | 0% | 海報 198@28.46；印海報 133@27.94；9 URL 分流 | HOLD，60 天重構 |
| zh-hk | calendars | 274 | 0 | 0% | 月曆 194@22.40；PDP 47%／類目 32% | HOLD（季節末＋真值） |
| zh-hk | company | 183 | 4 | 2.19% | 印刷公司 blog 87% vs 首頁 13% | HOLD（Q4 7d 未開始） |
| zh-hk | rush | 52 | 1 | 1.92% | 即日 52@9.37 | HOLD（P0-RUSH 真值） |
| en | catalog | 215 | 0 | 0% | catalog PDP 頁面 726@37.21；china catalog 125@16.40 | FIX（MOQ 10/100）後 HOLD |
| en | smallbatch | 83 | 0 | 0% | PDP 首屏清楚；頁內 sheet/pc 單位仍有衝突 | FIX 單位，HOLD 7d |
| en | posters | 41 | 0 | 0% | A2 37.78 退 | HOLD，跨 locale 核查 |
| ja | doujin | 126 | 0 | 0% | コミケ 111@30.09；C109 頁 672@9.61 | **FIX 殘基**，季節窗 |
| ja | packaging | 94 | 0 | 0% | パッケージ 83@35.69 | HOLD，60 天 |
| ja | textbooks | 78 | 0 | 0% | 教材 78@45.04 | HOLD，60 天 |
| ja | stickers | 44 | 0 | 0% | 小ロット 44@8.32 | HOLD（日元／免運真值） |

> 口徑警告：以上是「精確查詢名可見行合計」，不是全量簇（GSC 隱私抽樣＋top-1000 限制）。**缺行 ≠ 0 需求**；不得把 cluster sum 當市場規模。

### 7.3 下月資源配比（提案，非實測）

| 市場 | 工作量配比 | 分配理由 | 以「什麼」驗收（不用文章數／字數／報告數） |
|---|---:|---|---|
| zh-hk | **60%** | 73.2% 點擊、52.1% 展示；P0 真值與 G1 都最集中 | 同詞同頁 CTR／有效點擊；正文與 title 真值一致；合格詢盤（待台賬） |
| en | **25%** | 17.5% 展示但 4.4% 點擊；先修質量再擴量 | 美國同詞同頁位次／CTR；en 頁首屏 5 問；無中文殘留 |
| ja | **15%** | 8.8% 點擊、13.5% 展示；季節窗（コミケ／年賀狀） | 8 處 doujin 殘基 0；日元／免運一致；同詞同頁位次 |

- 工作性質配比：**70% 真值／一致性修復，30% 單變量測量**。不把 70% 再投到新文章。
- 這是**提案**，需 K3 拍板；執行層不自行改隊列優先級。

### 7.4 下月 STOP／HOLD／FIX 清單

**STOP（停止做法，不是刪頁）**

1. 停止新增長文／新頁：無證據顯示篇數能帶來合格詢盤；文章數、字數、報告數不作驗收。
2. 停止批量改 title／description：只保留「單頁、單變量、有證據、已解凍」的批。
3. 停止把展示增長當勝利；停止用 24h／單日噪聲判趨勢。
4. 停止以 FAQ schema／schema 數量當富結果槓桿。
5. 停止對有展示的頁做 301／canonical 合併（缺完整 join）。
6. 停止把 WA／email／quote form 點擊當詢盤或成交。
7. 停止用 partial query×page 做內耗／合併判決。

**HOLD（等窗口／等證據）**

- 11-08 批 28d（64.3% < 82%）；11-18 food desc 28d（28.6%）。
- 11-27 手工批 Q1/Q2/Q4/Q5-A/Q6/Q7（0 天暴露；7d 門未開始）。
- 11-30 G1 design-file-specs（7d 門 12-07；首個可讀導出約 12-10）。
- 食品包裝 snippet（缺 SERP/snippet／同窗 join／title 解凍）。
- en catalog、en smallbatch、ja small-lot、可移／透明貼紙（真值或窗口未清）。
- GEO 12 問（無固定引擎）。
- 海報／傳單／書刊／包裝盒／喜帖等深位簇（60 天重構，不靠 title）。

**FIX（P0，owner 不限本車道）**

1. paper-bags 正文 14 處 100 MOQ ＋ FAQ「100-250」→ 10（三語）。
2. doujin 8 條殘基（¥7,500/注文、10 注文、24h、DHL 2-4 無條件）。
3. en small-batch 頁內「10 pcs／US$0.45」vs「10 sheets／HK$89」單位衝突；重複 FAQ 區塊。
4. ja saddle-stitch 三價並置（¥258／¥23／¥358）。
5. GSC 12-04 導出＋完整 query×page（分頁）；現表 55%／12% 不可用。
6. dsh headless 憑證（12-01/12-02 三次 exit=1；12-03/04 無 run）。
7. ledger `data_supply` 陳舊（BROKEN_DAY6／11-07）＋ `retest_gate_2026_11_27` 未合入。
8. `lane-git-commit.py` 白名單缺 `category-seo-content.ts` 等（daily 11-30 PARTIAL 根因）。

### 7.5 季節窗口（2027）

| 窗口 | 時間 | 現有資產／GSC | 處置 |
|---|---|---|---|
| 2027 利是封（農曆新年前） | 12 月–1 月落單 | `foil-red-packets`；利是封印刷 60 展示／0 點擊／位次 25.88 | HOLD：先核價／MOQ／交期，不急改 title |
| 2027 月曆 | 旺季 9–11 月已過 | `custom-calendars` 429 展示／6 點擊；月曆 194／0／22.40 | FIX 價格／數量真值；不再擴內容 |
| 日本年賀狀 | 12 月中下旬截單（以日本郵便公告為準） | `nengajo-2027` 頁存在；GSC「2027年賀状」缺當前基線 | HOLD：真值＋頁面完整性先過 |
| コミケ C109（冬季） | 12 月底 | `comiket-c109` 672 展示／4 點擊／位次 9.61；コミケ 111／0／30.09 | **FIX doujin 殘基優先**；部署後 7d 復測 |
| 農曆新年食品包裝 | 12 月–1 月 | food-boxes 頁 728 展示／4 點擊；query 167／0／9.78 | HOLD：等 snippet 證據，不擴頁 |

> 季節日期是運營窗口，不是排名保證；具體截單以運營／物流確認，不用估算日期。

### 7.6 既有任務合併（只提案，不改隊列）

- 隊列 70 tasks：**44 DONE**（腳本給 STOP，屬終態）、**6 BLOCKED_INFRA**（重複的 FIX-WEEKLY 基礎設施卡＋OPS-20261028-DSH-CREDENTIAL）、**5 READY**（owner 為 daily/blog/manual-executor，不是本車道）、**5 WAITING_K3**、**4 SCHEDULED**、2 DONE_DEPLOYED、1 CLOSED_BY_K3 等。
- 合併建議：① 6 張 BLOCKED_INFRA 收斂為 1 張 `OPS-20261028-DSH-CREDENTIAL`（同一根因：headless 憑證／白名單）；② 44 DONE 從活躍視圖歸檔；③ 5 READY 保持原 owner，不由 weekly 代跑；④ 本輪 script new_tasks=0，**不新增任務**。
- 執行層**不自行**把 WAITING_K3 改成 READY，也不改寫 shared queue。

### 7.7 月度驗收口徑

- 不以「文章數／字數／報告數／schema 數／WA 點擊」驗收。
- 以「同詞同頁有效點擊與 CTR＋首屏 5 問＋真值一致＋（有台賬時）合格詢盤」驗收。
- 28d 未達 82% 前，只允許 HOLD／FIX，不允許 SCALE／STOP 經營判決。

---

## 8. 調度與運行四方對賬（不看 mtime、不信 wrapper=0）

| 車道 | 排程器（lane-status 12-02 18:07） | 總線／日誌 | 判定 |
|---|---|---|---|
| ZP-weekly-meta | Last 11-27 19:23／Result 0／Next 12-04 19:23 | 12-04 無 run 記錄、無 lock、log 止於 11-27 | **SCHEDULER_NO_RUN_TODAY**（本輪手動入口） |
| ZP-daily-content | Last 12-01 18:17／Result 1 | 12-01 FAILED、12-02 18:17 FAILED（dsh_exit=1）；12-03/04 無記錄 | **FAILED ×2 → dead_letter 候選** |
| ZP-k3-review | Last 12-02 12:05／Result 1 | 12-02 FAILED（dsh_exit=1）；12-03/04 無記錄 | **FAILED ×1＋2 日無 run → request_human** |
| ZP-blog-deepfix | Last 11-28 20:17／Result 0／Next 12-05 20:17 | 11-28 PARTIAL、pushed；11-29 報告在盤 | **PARTIAL；12-05 自然輪待跑** |
| ZP-cron-watchdog | Last 12-02 18:07／Result 267009（0x41301 執行中） | 12-03/04 無新 alert | **PENDING（不判成功）** |

- `lane-status.json` 本身已 **STALE（2 天）**；`run-context` 7 天未刷新。**preflight 本日未跑**，所以不能用它證明今天任何車道健康。
- daily 同一原因（dsh_exit=1）連續 2 次（12-01、12-02），按契約 §7.4／狀態機已到 **dead_letter 候選**；k3 1 次失敗＋12-03/04 無 run，按 `request_human` 升級。**不得原樣重試第三次**。
- `Get-ScheduledTask` 在本會話被拒（非管理員），排程器事實以 `lane-status` 快照＋日誌為準，不冒充即時查詢。

### 8.1 request_human（可直接粘貼）

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\repair-dsh-scheduler-credential.ps1
```

```powershell
Get-ScheduledTask -TaskName ZP-weekly-meta,ZP-daily-content,ZP-k3-review,ZP-blog-deepfix,ZP-cron-watchdog | Get-ScheduledTaskInfo
```

- 第 1 條：修 headless 憑證／模型執行（12-01、12-02×2 三次 exit=1；12-03/04 無 run）。
- 第 2 條：管理員核對 `LastTaskResult` 與 Next；不要把 `Result=0` 當成功。
- GSC 導出（owner：ops／K3）：

```powershell
python scripts\fetch_gsc_data.py --dimensions query,page --days 28 --end 2026-12-03 --out "GSC数据\gsc-query-page-28d-end1203-2026-12-04.csv"
```

  > 拉完必須驗證 `sum(clicks)` 與 28d 檔的 544 同量級；現表 63 點擊＝不可用。另需補 12-04 的 24h/7d/28d xlsx 三檔。

---

## 9. SOP-10 5 問門禁 ＋ 雙方法復算

- [x] **1. 架構差異？** 已核：xlsx 是「三站點匯總」；query×page 是 API 拉的 **部分** join（55% 展示／12% 點擊），不是 xlsx 的同窗明細；blog title/desc 來源是 `blog-posts.ts`（L460/L465），不是 `seo.ts`。本輪不改任何 src。
- [x] **2. 約束適用範圍？** title 凍結面未解凍；11-27 只解凍 A1 的 D2 批；food blog title 不在授權內。本輪零 title／desc 改動。
- [x] **3. 原數據／拍板來源？** 所有數字出自 11-28 三檔、11-26 query×page、11-27/11-28/12-01 報告、git log；無估算、無編造、無訂單／轉化推斷。
- [x] **4. 字段值策略？** 不涉 certNo／validUntil／issuer；不新增認證、退款、客戶數、評分聲明。
- [x] **5. Markdown 渲染？** 本文件為內部日誌，不進 user-facing 渲染；無 `[text](url)` 客戶可見段落。

**雙方法／口徑**

1. **GSC 全站**：openpyxl 圖表逐日合計 vs 國家表合計 vs 11-28 主文件（544／33,312／1.63%／18.32）→ 三法一致。
2. **query×page**：CSV 合計（18,335／63）vs 28d xlsx（33,312／544）→ **不一致**；判 `CANNIBALIZATION_NOT_MEASURABLE`，不採用份額做決策。
3. **窗口數學**：11-08→11-26 = 18 天（64.3%）；11-18→11-26 = 8 天（28.6%）；11-27→11-26 = 0 天。與 ledger `window_math` 的 12-04=82.1% 行一致（該行需 12-04 導出，實際不存在）。
4. **生產變更**：git log／show（HEAD=origin，ahead 0）vs 11-28 k3、12-01 k3 報告 → 部署存在、獨立核驗 FAIL 並存，故寫「DEPLOYED / 線上 PARTIAL」。

---

## 10. 數據來源 / 校準 / 撤回

```
數據來源:
- 結果總線: .hermes/logs/lane-runs.jsonl (169 條; weekly 6 條; 最後 weekly 2026-11-27 PARTIAL; 12-01/12-02 三次 dsh_exit=1)
- 全車道對賬: .hermes/logs/lane-status.json @ 2026-12-02 18:07 (bus 168, verdict ATTENTION, problems 5)
- 入口上下文: .hermes/logs/run-context-ZP-weekly-meta.json @ 2026-11-27 19:23 (STALE; preflight 未跑)
- 週/月復盤: .hermes/logs/periodic-review-weekly-2026-12-04.{json,md} (12 runs) / periodic-review-monthly-2026-12-04.{json,md} (73 runs)
- GSC: GSC数据/24小时|7天|28天三站点汇总数据…2026-11-28.xlsx (data day 2026-11-26; 544/33,312/1.633%/18.32; 7d 127/10,253/1.239%/25.37)
- GSC query×page: GSC数据/gsc-query-page-28d-freshest-api-2026-11-26.csv (2,274 行; 18,335 展示/63 點擊; 與 28d 檔不對賬)
- 前序報告: .hermes/logs/2026-11-27-ZP-weekly-meta.md + …-gsc-fix-decision.json; 2026-11-28-ZP-k3-review.md; 2026-11-28-ZP-blog-deepfix.md; 2026-12-01-ZP-k3-review.md + independent-verify-2026-12-01.json
- 戰略: 重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md (含 2026-11-30 北極星重定基)
- 賬本/隊列: .hermes/logs/flywheel-learning-ledger.json (updated_at 2026-11-30 12:20; data_supply 陳舊) / .hermes/logs/strategy-task-queue.json (70 tasks)
- GEO: .hermes/logs/geo-probe-2026-11-27.json (12 問); .hermes/geo/geo-ai-probe-2026-11/summary-s2.md (7 簇雙跑, 11-20..11-26)
- 真值: src/data/products.ts PK-003 (100 / HK$2.5 / HK$2.5-18); src/data/blog-posts.ts L460/L465
- 線上: live fetch 2026-12-04 https://zprintpro.com/zh-hk/blog/food-packaging-printing-guide/ (HTTP 200; 首屏 5 問; title 未變) / https://zprintpro.com/en/product/small-batch-stickers/ (HTTP 200; 首屏 5 問; 頁內 sheet/pc 單位衝突)
- 生產: git log 2026-11-28..12-04 (HEAD=origin/main=9b15b3a3, ahead 0); 代表 commit bf54ae48/bc8b604d/c575d8d6/ab1840ca/7ae8271d/bbfcd8eb
- 校準狀態: 🔴 未達判決級 — GSC 最新 data day 11-26（8 天齡）；無 12-04 導出；query×page 部分；SERP/snippet 缺；GEO 無可比基線；11-30 生產多為生產者自測、12-01 k3 仍 FAIL
- 撤回/更正: ① 11-27 曾計劃「12-04 做 11-08 批 28d 82.1% 判決」→ 本輪確認該導出不存在，判決行 **MISSING**，不是「無變化」；② 11-28 主文件的 query×page 份額只可作方向，**不可作內耗/合併判決**（本輪新增完整性復算）；③ ledger `data_supply=BROKEN_DAY6/latest 11-07` 為陳舊欄位，本輪不以它為當前供給事實
```

---

## 11. NEXT（下一輪只做這些）

1. **2026-12-05 20:17** `ZP-blog-deepfix` 自然輪：先修 blog 正文殘留；本車道不代跑。
2. **2026-12-07** 首個 7d 技術讀數：11-27 手工批需 data day ≥12-04（首個可讀導出約 12-07）；11-30 G1 需 data day ≥12-07（首個可讀導出約 12-10）。**只驗技術與早方向**，不判 CTR 成敗。
3. **2026-12-11 週五輪**：重讀新 GSC 導出；若 data day ≥12-01，才做 **11-08 批首個 28d 經營判決**（82% 門）；若仍無新導出，繼續 HOLD 並把 data_supply 列為 P0。
4. **K3-admin**：修 dsh headless 憑證（12-01/12-02 三次 exit=1）；未修前，daily/k3 的 FAILED 不視為內容失敗。
5. **ops**：補 12-04 三檔 xlsx ＋ 完整 query×page（分頁）；驗證 `sum(clicks)` 與 28d 檔同量級。
6. **owner=daily**：paper-bags 正文 14 處、doujin 8 殘基、en SB 單位／重複 FAQ、ja saddle-stitch 三價；本車道只提案，不改。
7. **本車道**：不改 food desc／title；不發 CTR 提案；不批量改 title；不寫賬本／隊列；不新增 cron。

---

*Generated by ZP-weekly-meta at 2026-12-04 19:5x (+08:00), manual DSH scheduled entry (Windows wrapper did not run). 本報告＋1 個 JSON＋2 組 period-review 為本輪唯一寫入；零 `src/`、零共享總線/賬本/隊列/看板改寫、零 push。*
