# 2026-12-11 ZP-weekly-meta 週復盤（DSH 正式觸發層首個週五輪 · 28d 判決窗首次可讀、但被站級移動污染 · 0 SCALE／14 HOLD／1 FIX／0 STOP · CTR 提案 HOLD · GEO 12/12 無可比基線）

VERDICT: PARTIAL
CONSUMED: `.hermes/cron-prompts/lane-results-bus-contract.md`（§一–§九全文）｜`.hermes/logs/run-context-ZP-weekly-meta.json` @ **2026-11-27 19:23**（**過期 14 天**；本輪無 preflight、無 lane key）｜`.hermes/logs/lane-status.json` @ **2026-12-09 20:22**（bus 176 條；verdict=`ATTENTION`；problems=7；**stale 2 天**）｜`.hermes/logs/flywheel-learning-ledger.json` @ updated_at 2026-12-06（本輪先讀後寫，見 DELIVERED）｜`.hermes/logs/strategy-task-queue.json` @ 2026-12-08（75 卡，只讀）｜`重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md`（含 11-30 北極星重定基，全文分節讀）｜`GSC数据/*2026-12-06.xlsx`（21 份：三站汇总 24h/7d/28d × 香港/美国/日本 × 关键词/网页）｜`docs/assets/2026-12-10/{gsc-query-page-28d.csv, gsc-query-page-manifest.json, slot-audit-28d.json, slot-audit-digest.md}`｜`.hermes/logs/periodic-review-weekly-2026-12-11.json/.md`（本輪腳本生成）｜`.hermes/logs/2026-12-11-ZP-k3-review.md`＋`2026-12-11-ZP-daily-content.md`（今日兄弟車道，只讀）｜`.hermes/logs/geo-probe-2026-11-27.json`（本 lane 凍結 12 問原文）｜`.hermes/geo/geo-ai-probe-2026-11/summary-s2.md`／`summary-s3.md`（只作背景）｜live 2026-12-11：`/en/product/small-batch-stickers/`、`/zh-hk/product/food-boxes/`（HTTP 200）
DELIVERED: `.hermes/logs/2026-12-11-ZP-weekly-meta.md`（本文件）｜`.hermes/logs/periodic-review-weekly-2026-12-11.json`＋`.md`（`strategy-feedback.py --period weekly --date 2026-12-11 --write-queue`，runs=7／attention=0／new_tasks=0／learning=0）｜`.hermes/logs/geo-probe-2026-12-11.json`（12 問全 `NO_COMPARABLE_BASELINE`）｜`.hermes/logs/flywheel-learning-ledger.json`（新增 `retest_gate_2026_12_11` 15 項讀數、`data_supply` 現況、`update_log` 一條）。**零 `src/` 寫入、零標題/描述改動、零 `strategy-task-queue`／`coordination-board`／`lane-status`／`lane-runs`／`learning-candidates` 改寫、零 push、零刪頁/noindex。**
NEXT: ①（host，P0）把 DSH 5 條車道接回結果總線（收尾跑 `lane-preflight.py`＋`lane-git-commit.py`；`lane-status.mjs`／`cron-watchdog.py` 的 scheduler 腿改讀 DSH），否則每輪週五都缺四方證據；②（gsc/daily，P0）補 12-12 起每日導出，並讓 query×page 聯合檔與 28d Excel **同 data day**（現時差 5 天，份額與位次不能同表判讀）；③（daily＋K3，P0）清 en small-batch 的 HK$ 報價引擎階梯表與「10-sheet minimum」口徑（本週唯一 CTR 候選被它卡住）；④（daily，P1）清 zh food-boxes「1 小時打稿」vs FAQ「2 小時打稿」同頁衝突；⑤（K3，P1）D1／D2／D3 三項真值拍板（poster 三套價／paper-bags 10 vs 100／ja 無源聲明）；⑥（host/K3-admin，P1）白名單補 `CategoryIndustries.tsx`／`CategoryPillarContent.tsx`／`QuoteCalculator.tsx`；⑦（blog，P1）清 en catalog guide 5 處客戶可見內部引用；⑧ 12-18 同詞同頁 28d 複測（data day ≥ 12-11）。
数据来源: 觸發層＝`.hermes/logs/trigger-switch-dsh-20261201-audit.json`（apply=true 2026-12-09 20:20:51，before 5 Ready → after 5 Disabled）＋今日 k3 §1 四方對賬；運行面＝`lane-runs.jsonl` 176 條（**無 12-10／12-11 行**）＋`cron-ZP-weekly-meta.log` 末次 11-27 19:32＋`run-context` 11-27（stale）＋本會話為 DSH schedule 2026-12-11 19:23 遞送（Windows 任務 Disabled 是 12-09 拍板的設計，非故障）｜GSC＝`GSC数据/*2026-12-06.xlsx` 21 份，導出 2026-12-06 14:22:59 +08，窗 24h `12-05T12:00..12-06T11:00`／7d `11-28..12-04`／28d `11-07..12-04`，**雙方法**：法 A = `2026-12-11-gsc-recount.json` 圖表 sheet 逐日求和，法 B = 本輪 openpyxl 3.1.5 對同一圖表 sheet 獨立重算（clicks／impressions／CTR=clicks/imps／加權位次=Σ(pos×imps)/Σimps），**3/3 窗 × 4/4 指標逐位一致**；市場＝國家/地區 sheet 與三市場 workbook 圖表 row 兩法一致（HK 406／18,889、US 24／6,144、JP 41／4,807）；詞級＝三站汇总 **查詢數** sheet（top-1000，覆蓋 15,971／36,379 = 43.9% 展示，只作同詞跨檔比較）｜query×page＝`docs/assets/2026-12-10/`（API，窗 **11-12..12-09**，sha256 `c92a7b8f…12b909`，2,816 行／2,147 詞／343 頁／65 點擊／20,316 展示，`COVERAGE_NOT_COMPARABLE`）｜線上＝本輪 `web_fetch` 2 URL（HTTP 200，可見文本實讀）｜排除：**未接入 GA4／008／訂單**（K3 §0.37 已關閉；GA4 落地頁 session 只屬流量，不作歸因）。

> **VERDICT 釋義**：`PARTIAL` ＝ 本輪四欄復盤、北極星口徑、28d 判決窗讀數、query×page 承接審計、CTR 前置審查、AEO 兩頁實讀、GEO 狀態、自進化 15 項判定、下週資源分配均已交付，且腳本產物齊全；但 ① 本輪**無 preflight／無 lane-runs 行／無 host commit**（DSH-only 未接總線），四方證據鏈不完整；② 最新 GSC 導出已 **124.0h**（>72h 門），12-07..12-11 五次導出全缺；③ CTR 提案因真值＋SERP 雙缺只能 HOLD；④ GEO 無固定引擎面。不是 OK（缺四方證據），也不是空轉（有可複算的判決窗讀數與機器產物）。

---

## 0. 結論（八條）

1. **本輪是 DSH 接手後的第一個週五輪，但「跑起來」≠「進總線」。** Windows 5 條 `\ZP-*` 自 **2026-12-09 20:20:47**（audit `apply=true` 20:20:51，5 份 XML 已備份）起 `Disabled`，是 K3 拍板的正式切換，DSH 5 條 schedule active；可是 DSH 輪仍**無 preflight、無 `lane.lock`、無 `lane-runs` 行、無 host commit**（今日 k3 §1/B1、今日 daily §1 同判）。`lane-status.json` 因此仍停在 **12-09 20:22**，本輪 `run-context` 仍停在 **11-27**。**不把 Disabled 當故障，也不把 DSH 遞送當四方驗收。**

2. **28d 經營判決窗首次真正可讀——但讀出來的不是「某頁有效/無效」，而是「站級移動」。** 首個 28d 窗 = **2026-11-07..12-04**（data day 12-04，導出 12-06）；11-08 批變更後天數 **27/28 = 96.4% ≥ 82% 門**，技術上可做經營判讀。判讀結果：全站 28d **542 點擊／36,379 展示／CTR 1.4899%／加權位次 19.54**，對比 11-25 檔（544／33,312／1.633%／18.32）＝**展示 +9.2%、點擊 −2、CTR −0.143pp、位次退 1.22**；22 個可比帶錢詞中 **17 個位次後退、5 個改善、0 個持平**，且**點擊合計 0**。這種「展示升、位次齊退、CTR 齊跌」的廣度（zh／en／ja 同步）不可能由任何單頁 title／price 造成，時間上落於 **2026-11-24 December core update** 窗內。→ **本輪不對任何單頁做 SCALE，也不做 STOP。**

3. **11-08「類目為主承接」的決定 30 天後未收斂，這是本週唯一可執行的 FIX。** 12-10 聯合檔（窗 11-12..12-09）顯示 `海報印刷` = **SPLIT**：`/zh-hk/product/a2-posters/` 24.1% @31.26、`poster-printing-guide` 20.5% @37.28、`retail-shop-poster-printing-guide` 18.9% @47.73、**目標 `/zh-hk/category/posters/` 僅 14.3% @60.97**。ledger 對本項原設「若無當前 query×page join 則默認 HOLD」——**該條件已解除**（join 已存在），故給 **FIX（條件式：待 K3 D1 海報三套價拍板；只做已拍板 SPLIT 的 PDP→hub 自然回鏈，不動 title／不做 301／canonical）**。同型：`貼紙印刷` SPLIT（PDP 31.2% > 類目 28.4% > blog 25.9%）、`書刊印刷` BLOG_SWALLOWS（blog 39.4% @36.44 vs 類目 36.0% @56.23）——**都不是「換 URL」能解的，是類目頁採購競爭力問題。**

4. **CTR／snippet 提案：0 個，HOLD。** 唯一候選 en `small batch sticker printing`＋`small batch stickers`（G1，28+37 展示 @7.18/9.00，0 點擊，承接 `INTENDED_HOLDS`）。六項前置嚴格只滿足 2 項（join 只算部分，窗差 5 天）：缺 **SERP 快照**、缺 **Google 實際 title／snippet**，且本輪 live 實讀發現**真值未清**——EN PDP 上仍掛「Small-Batch Sticker Unit Price Gradient (Real Quote-Engine Rates)」**HK$ 階梯表**（HK$38 起／HK$89 per sheet／"10 sheets (MOQ)"），與全頁「10 pcs per design」口徑並存。**真值不清就不准動 snippet**，否則等於把矛盾推到 SERP。

5. **AEO：兩頁首屏都能直接回答五問，但「能答」≠「可核驗」。** zh-hk food-boxes 首屏：100 個起／HK$2.5–18/個／3-5 天／300DPI·CMYK·3mm 出血／免費打樣＋滿 HK$500 免運；en small-batch 首屏：10 pcs／US$0.45 起（vinyl 10 pcs $0.60）／打稿與交期以報價確認／檔案規格／DHL 與樣品條件。**但兩頁各有一處客戶可見自相矛盾**：food-boxes「1 小時免費打稿」（出現 2 次）vs FAQ「免費 2 小時打稿」；en SB「Same-Day Delivery｜Rush 24h Available」徽章 vs 正文「1–2 business days」。FAQ 不是富結果槓桿，schema 必須與可見文本一致——在矛盾清掉前，**不得**以 FAQ／schema 數量當交付。

6. **GEO：12/12 `NO_COMPARABLE_BASELINE`。** 本會話無固定引擎面（Google AI Overviews／Perplexity／Bing Copilot），2026-12-11 Google SERP fetch 再次 `TypeError: fetch failed`（與 11-27 同型）。S2／S3（11-24、11-26）是最近可比背景，**但問題集不同（kit C1–C7 + Q08–Q12）、時段不同**，不得冒充本週讀數，也不得寫成「AI 不引用本站」。

7. **腳本層暴露一個會影響下週判讀的供給缺陷。** `strategy-feedback.py` 的 GSC handoff 取到 **`gsc-daily-anomaly-2026-11-21.json`**（20 天前）與 `gsc-2026-11-19-money-keyword-delta.json`（data day 11-16），因為 anomaly 檔在 11-21 後就停了；同時 `lane-status` stale 讓 `attention_lanes` 判 0（**是 stale 保護，不是「車道都健康」**）。→ 本報告不採信腳本的 GSC 段，改以 12-06 三檔＋12-10 聯合檔自建測量層；此缺陷列 **P0 pipeline FIX**（owner：gsc/daily＋host）。

8. **本週對交付鏈的淨發現：src 有真交付，但獨立核驗與部署狀態落後。** 12-06 起 5 個 src 批已上線（catalog guide／GA4 CSP＋query×page 管線／四 SPLIT hub 直答條＋books 主詞／rush 頁紙袋 MOQ），但今日 `cccf745b`（ja `{PRODUCT_NAME}` 9 頁）**只在本地**（HEAD 領先 `origin_ssh/main` **2 個 commit**、領先 `origin/main` **5 個**）；紙袋 8 處 `100`、blog 5 處內部引用、3 條白名單仍開著。**不把 local commit 當上線。**

---

## 1. STEP 0 · 總線消費、冪等與本輪入口

### 1.1 入口事實

| 項 | 事實 | 本輪處置 |
|---|---|---|
| 觸發 | 本會話由 **DSH schedule 2026-12-11 19:23** 遞送；Windows `ZP-weekly-meta` State=Disabled、Last=`2026-12-04 19:53`、Result=`2147946720`（歷史失敗值，不再變動） | 以 DSH 遞送為觸發證據；**不冒充 Windows 自然輪成功** |
| preflight | **未執行**：`.hermes/locks/lane.lock` 不存在、`run-context` 仍 11-27 19:23、無 12-11 `run-context` | 不寫 `key_consumed`、不偽造冪等鍵；報告按日期命名 |
| `previous_run` | 12-04 weekly 報告 PARTIAL（`2026-12-04-ZP-weekly-meta.md`）；總線最後 weekly 記錄為 **11-27 PARTIAL**（pushed=true） | 繼承其 NEXT；**不重做** 11-27／12-04 已交付項 |
| `retry_queue` | 11-20 九文件 FAILED 已於 11-27 閉合；`suppressed_retry_queue=[]` | 不重派、不改總線 |
| 腳本入口 | PATH 上的 `python` 是壞的 uv trampoline（`entity not found`）；改用 `C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe` 成功 | 屬執行環境事實，不記業務 BLOCKED（與 12-04 同處理） |
| 反饋器 | weekly：**runs=7／verdicts PARTIAL 4·BLOCKED 1·FAILED 2／attention=0／new_tasks=0／learning=0**；`--write-queue` 執行後 **queue 檔零變更**（sha256 未變） | 只消費腳本結論；GSC 段因輸入 stale 另建（§2.2） |
| 兄弟車道（今日） | `ZP-k3-review` PARTIAL（12:06，2 個 log 檔、零 src）；`ZP-daily-content` PARTIAL（18:21，`products-content.ts` 9 行 ja 模板變數，local commit） | 只讀；**零路徑重疊**，本輪不碰 `src/` |

### 1.2 跨界避讓與寫入邊界

- 本輪只寫：本報告、`periodic-review-weekly-2026-12-11.*`（腳本）、`geo-probe-2026-12-11.json`、`flywheel-learning-ledger.json`（僅 `retest_gate_2026_12_11`＋`data_supply` 現況＋`update_log`）。
- **不寫**：`src/`、`blog-data/`、`strategy-task-queue.json`（sha256 未變）、`coordination-board.json`、`lane-status.*`、`lane-runs.jsonl`、`learning-candidates.jsonl`、他人報告。
- 工作樹存在他人未提交變更（`lane-status`、`coordination-board` 相關、`public/sitemap-image.xml`、`SESSION_LOCK.md` 等）；本輪**未 add、未 commit、未 push**。
- 人工鎖：`SESSION_LOCK.md` 頂部為 **2026-12-08 07:15 已釋放**；`lane.lock` 不存在；本輪 `src/` porcelain 為空 → 雙條件滿足（但本輪無需寫 src）。

---

## 2. A · 週復盤四欄（窗 2026-12-05..2026-12-11）

### 2.1 生產變更（只列有 commit／部署／線上證據的批次）

| 日期 | 批次（唯一意圖） | 面 | commit | 部署證據 | 獨立核驗 | 判定 |
|---|---|---|---|---|---|---|
| 12-06 | en catalog supplier guide 深度復活（供應商審計 10 問、頁數×裝訂表、印前清單、QC 閘、運費拆分；刪無源折扣/128gsm/假案例） | `/en/blog/catalog-printing-china-supplier-guide/` | `48664710` | 已 push（`origin/main` 祖先） | ledger `EXP-1206`：12-06 09:43 live PASS（200／title／H1／desc／canonical／Article+FAQ+Breadcrumb+HowTo／舊 15-30%·128gsm 0 命中） | **DEPLOYED / 線上 PASS** |
| 12-07 | GA4 採集根因修復（CSP `script-src`／`connect-src` 缺 GTM 與 GA）＋每日管線接入 GA4 落地頁（best-effort） | 全站 head／`scripts/` | `e9d933e5`、`c2bdc476` | 已 push | 12-10 digest 已見 GA4 自然落地頁 Top10（流量口徑） | **DEPLOYED / 未獨立核驗** |
| 12-07 | query×page 打通＋PDP 優先承接審計＋憑據安全落鑰 | `scripts/`、`docs/assets/` | `b8bc1e4f` | 已 push | 12-09／12-10 manifest `status=OK` 可復現 | **DEPLOYED / 產物可復算** |
| 12-08 | 四 SPLIT hub（posters／stickers／calendars／packaging，zh-hk）首屏直答條＋money terms 綁定＋books 類目主詞（57→55 當量） | 4 個 zh-hk hub | `87753d70`、`b2595edd`、`f84e9db9`、`5641cc47` | 已 push | 12-08 人手會話 12 URL 生產探針全 PASS（首屏直答條在 hero 圖之前） | **DEPLOYED / 線上 PASS（自報＋人手探針）** |
| 12-09 | rush 服務頁首屏紙袋 MOQ `100→10`（單變數，消除同頁三處口徑衝突） | `/zh-hk/services/rush-printing-delivery/` | `374a0f22` | **已 push（經 `origin_ssh` 臨時 ssh:443）**；`origin/main` 尚落後 5 個 commit | 12-09 文件記錄：線上紙袋「10 個起」zh/en/ja 各 5/1/1 處、「100 個起」0；CF deploy 首次失敗經 retry 恢復 | **DEPLOYED / 線上 PASS；`origin` 遠端落後，屬同步債** |
| 12-09 | 觸發層切換 Windows→DSH（非內容變更） | 5 條 `\ZP-*` | —（audit JSON） | audit `apply=true` 20:20:51；XML `<Enabled>false</Enabled>`；5 XML 備份 | 12-10 watchdog `schedule_list` 5 active | **DONE（設計態）** |
| 12-11 | ja `{PRODUCT_NAME}` 未渲染模板變數 9 頁（9 SKU 各 1 句） | `src/data/products-content.ts` | `cccf745b` | **只在本地**（領先 `origin_ssh/main` 2、`origin/main` 5） | 今日 daily 自報 grep 9→0；**無線上探針** | **LOCAL_ONLY / 未部署** |

> 邊界：`已 push` ≠ `已獨立證明線上正確`；`local commit` ≠ 上線。本週**無新增文章、無 title 批量改動**（books 主詞 1 處屬已拍板規則修正）。

### 2.2 測量報告（移動窗；只讀數，不判單頁勝負）

**全站三窗（GSC 12-06 導出，data day 12-04；圖表 sheet 雙方法 3/3 一致）**

| 窗 | 點擊 | 展示 | CTR | 加權位次 | 對比上次可得（11-28 導出，data day 11-26） | 讀法 |
|---|---:|---:|---:|---:|---|---|
| 24h（12-05T12:00..12-06T11:00） | 16 | 1,211 | 1.3212% | 22.6448 | 16／1,204／1.3289%／21.1145 | 單日噪聲，不作趨勢 |
| 7d（11-28..12-04） | 135 | 9,740 | 1.3860% | 19.8065 | 127／10,253／1.2387%／25.3679 | 點擊 +8、展示 −513、CTR +0.147pp、位次改善 5.56（**窗只前移 8 天，重疊 0 天**） |
| 28d（11-07..12-04） | 542 | 36,379 | 1.4899% | 19.5437 | 544／33,312／1.6330%／18.3190 | 點擊 −2、展示 **+3,067（+9.2%）**、CTR **−0.143pp**、位次 **退 1.22**（重疊 20/28 天，非獨立樣本） |
| 10-30 質量基線 | 496 | 21,127 | 2.35% | 13.56 | — | 展示 **+72.2%**、點擊 +9.3%、CTR **−0.86pp**、位次 **退 5.98** |

**三市場 28d（國家/地區 sheet 與三市場 workbook 兩法一致）**

| 市場 | 點擊 | 展示 | CTR | 加權位次 | 較 11-25 檔（位次） | 讀法 |
|---|---:|---:|---:|---:|---|---|
| 中國香港 | 406 | 18,889 | 2.1494% | 17.143 | 15.10 → **退 2.04** | 74.9% 點擊、51.9% 展示；主戰場位次在退 |
| 美國 | 24 | 6,144 | 0.3906% | 29.7746 | 30.22 → 改善 0.45 | 展示 6,144 但只 24 點擊；**不是需求質量** |
| 日本 | 41 | 4,807 | 0.8529% | 22.5738 | 23.78 → 改善 1.21 | 點擊 −7（48→41），效率仍弱 |
| 其他市場 | 71 | 6,539 | 1.0859% | — | — | 542−471／36,379−29,840，與國家表對賬一致 |

**帶錢詞 28d（查詢數 sheet，全國家；11-25 vs 12-04，滾動窗重疊 20/28 天 → 只判方向）**

| 詞 | 11-25 展示／點擊／位次 | 12-04 展示／點擊／位次 | 位次變化 | query×page 承接（11-12..12-09） |
|---|---:|---:|---:|---|
| 海報印刷 | 198／0／28.46 | 249／0／34.01 | **+5.55 退** | SPLIT（類目 14.3% @60.97） |
| 印海報 | 133／0／27.94 | 166／0／35.35 | **+7.41 退** | 同上分流 |
| 宣傳單張 | 142／0／45.27 | 135／0／48.98 | +3.71 退 | INTENDED_HOLDS（類目 66.9% @48.34） |
| 食品包裝印刷 | 167／0／9.78 | **209／0／11.44** | +1.66 退 | SPLIT（PDP／blog 分流，G1 最大零點擊詞） |
| 貼紙印刷 | 252／0／30.15 | 289／0／34.68 | +4.53 退 | SPLIT（PDP 31.2%／類目 28.4%／blog 25.9%） |
| 月曆印刷 | 194／0／22.40 | 272／0／27.13 | +4.73 退 | SPLIT（PDP 55%／類目 38.3%） |
| 紙袋印刷 | 125／0／22.46 | 216／0／30.83 | **+8.37 退** | —（未入 52 帶錢詞判定表） |
| 書刊印刷 | 168／0／38.71 | 188／0／40.97 | +2.26 退 | BLOG_SWALLOWS（blog 39.4% @36.44） |
| 即日印刷 | 52／1／9.37 | 35／0／9.86 | +0.49 退 | BLOG_SWALLOWS（blog 84.8% @9.82 vs 服務頁 3% @57.0） |
| 喜帖印刷 | 51／0／40.98 | 43／0／39.65 | −1.33 改善 | INTENDED_HOLDS（92.3% @36.86） |
| small batch stickers | 63／0／14.98 | 37／0／9.00 | **−5.98 改善** | INTENDED_HOLDS |
| コミケ 印刷 | 111／0／30.09 | 92／0／35.01 | +4.92 退 | —（ja 未入表） |

> 22 個可比詞：**17 退／5 改善／0 持平，點擊合計 0**。改面的 5 個是「喜帖 −1.33、透明貼紙 −0.34、small batch stickers −5.98、教材 −3.64、パッケージ −1.64」。**廣度與同步性指向站級移動，不指向任何單頁。**

**兩個口徑陷阱（本輪新記，直接影響下週能否判讀）**

| 陷阱 | 實測 | 規則 |
|---|---|---|
| `网页` sheet 合計 **554 點擊／41,748 展示**，比圖表 sheet 的 542／36,379 **多 12 點擊、5,369 展示（+14.8%）**；601 行無重複 URL | 兩個 sheet 不對賬 | **不得用 `网页` sheet 合計當 property 總量**；頁級份額只用同一 join 內部計算 |
| `查询数` sheet 合計 **70 點擊／15,971 展示**，只覆蓋 property 的 **43.9% 展示**（top-1000 截斷） | 詞級數字不是全量 | 詞級只做「同詞跨檔比較」；**不得**算「該詞占全站 X%」 |
| 12-10 join 窗 **11-12..12-09** vs Excel 28d 窗 **11-07..12-04** | 兩個窗差 5 天 | 份額與位次**不同表**混算；join 判承接形態（DIRECTIONAL），Excel 判位次方向 |

### 2.3 PARTIAL 跟進（只處理 NEXT，不重做 DELIVERED）

| 來源 | 上輪 NEXT | 本輪處理 | 狀態 |
|---|---|---|---|
| weekly 12-04 N1 | 12-07 起首個 7d 技術讀數；data day ≥ 12-04 | data day 12-04 已到，7d 窗（11-28..12-04）成立；本輪只讀全站與帶錢詞，不逐卡重讀（避與 daily/blog 重複） | **DONE（全站層）／逐卡 OPEN** |
| weekly 12-04 N2 | 12-11 若 data day ≥ 12-01 才做 11-08 批首個 28d 經營判決 | data day 12-04 ≥ 12-01 → **已做**（§8）；結論為「窗到、歸因被站級移動破壞」 | **DONE** |
| weekly 12-04 N3 | K3-admin 修 dsh headless 憑證 | dsh 已可跑（本會話即證據）；12-09 起 DSH 為正式觸發層 | **DONE** |
| weekly 12-04 N4 | ops 補 12-04 GSC 導出與完整 query×page（分頁） | GSC 工作簿 12-06 已到（21 份）；query×page API 檔 **12-07..12-10 都有**（`docs/assets/2026-12-07..10`） | **PARTIAL**：GSC 工作簿 12-07..12-11 五次導出全缺（124h） |
| weekly 12-04 N5 | 全項 HOLD，不疊第二變量 | 已遵守：**零 title／desc 改動、零 src** | **DONE** |
| k3 12-11 T1 | host：DSH 5 條接回總線 | 本輪再次證實缺口（無 bus 行／無 host commit） | **OPEN（P0）** |
| k3 12-11 T2 | blog：清 en catalog guide 5 處內部引用 | 未動（非本車道） | **OPEN** |
| k3 12-11 T3 | host/K3-admin：白名單補 3 條 | 未動 | **OPEN** |
| daily 12-11 N1 | 白名單 3 條（紙袋 8 處 100、舊號 1 處） | 未動；本輪列入 blocker 與資源分配 | **OPEN** |
| ledger 11-27 `retest_gate` | 12-04 週報曾指「`retest_gate_2026_11_27` 未合入」 | 本輪已寫 `retest_gate_2026_12_11`（含 11-27 後續讀數的當前值），**不補造歷史 gate** | **DONE（當前 gate）** |

### 2.4 學習止損（摘要；逐項見 §8）

| 判定 | 數量 | 含義 |
|---|---:|---|
| SCALE | **0** | 無任何實驗有「連續兩窗改善＋無 confounder」 |
| HOLD | **14** | 窗未到、或歸因被站級移動／confounder 破壞、或缺真值／SERP |
| FIX | **1** | `EXP-1108-POSTER-PRIMARY-URL`：主承接 30 天未收斂（條件式，待 D1） |
| STOP | **0** | 無實驗達到「假設已死」的乾淨證據；**且 STOP 不等於刪頁／noindex** |
| MEASURE | 0（併入 HOLD） | 純測量項（貼紙第三窗、books 雙頁）維持測量，不派變量 |

- 本輪**無新文章、無字數目標、無報告數 KPI**；不以產出量替代效果。
- **止損的具體對象**：① 站級位次後退期內派 title/snippet 單變量（0 派）；② 以 FAQ／schema 數量當 AEO 槓桿（0 派）；③ 對 SPLIT 詞直接換 URL／canonical（0 派）；④ 為「補展示」新增近義頁（0 派）。

---

## 3. B · 北極星與漏斗口徑（按 11-30 重定基）

| 漏斗層 | 本輪可得 | 不得誤稱 |
|---|---|---|
| 搜索可見性 | 同詞同頁展示／點擊／CTR／加權位次（28d data day 12-04；7d 11-28..12-04；24h 噪聲） | 詢盤、訂單、營收 |
| 意向微轉化 | WhatsApp／email／quote form 點擊：**本輪未採集**（§0.37 關閉在線接入；GA4 只有 session 落地頁，非事件） | 已聯繫、真實詢盤、合格詢盤 |
| 表單提交 | 未做「落庫＋通知送達」雙向核驗 | 前端 success 事件 |
| **合格詢盤（主北極星）** | **UNKNOWN／待補**（無人工台賬；不得用 WA 點擊或表單行估算） | 所有 WA 點擊、所有表單行 |
| 商務結果 | 人工報價／人工確認訂單／成交額：**UNKNOWN／待補** | checkout／cart／Airwallex 成功（站上仍提示「線上結算尚未開通」） |

- 主指標口徑不變：**每週合格詢盤數（locale × landing page × 詞簇）**；GSC 四項只是驅動指標。
- 本輪**零**詢盤／訂單／成交數字；任何「本週詢盤 X」都不存在，不補空。
- 12-10 digest 的 GA4 自然落地頁 Top10（如 `/zh-hk/` 6 sessions、`/zh-hk/blog/doujin-circle-printing-guide/` 5 sessions）**只屬流量**，不進漏斗、不作歸因。

---

## 4. C · CTR／snippet 提案（最多一個；本輪 0 個，HOLD）

**裁決：HOLD，不發提案。** 唯一候選 = **en `small batch sticker printing` / `small batch stickers` → `/en/product/small-batch-stickers/`**（G1 兩詞合計 65 展示 @7.18／9.00，0 點擊，承接 `INTENDED_HOLDS`）。

| 前置（六項） | 現狀 | 滿足 |
|---|---|---|
| G1/G2 且真值已清 | G1 成立；但 **EN 頁仍有 HK$ 報價引擎階梯表**（HK$38 起／HK$89 per sheet／"10 sheets (MOQ)"）與「10 pcs per design」並存 → **真值未清** | ❌ |
| 同窗口 query×page | 12-10 join（11-12..12-09）有；但與 28d Excel 窗（11-07..12-04）**差 5 天**，非嚴格同窗 | ⚠️ 部分 |
| SERP 快照（同窗） | **無**；本輪 Google SERP fetch 失敗（`TypeError: fetch failed`）；最後真實快照 11-19（22 天前，且屬食品包裝詞） | ❌ |
| Google 實際 title／snippet | **未取得** | ❌ |
| 當前 title／description | title：`Small Batch Stickers from $0.45 \| 10pcs \| ZprintPro`；H1：`Small Batch Stickers 10+ \| No Setup \| ZprintPro`；首屏直答：10 pcs、US$0.45/pc（vinyl 10 pcs $0.60、50 pcs $0.55）、打稿與交期以報價確認 | ✅ |
| 首屏採購信息 | 10 pcs／US$0.45 起／打稿＋樣品條件／DHL 條件／檔案 300DPI·CMYK·3mm | ✅ |

- 嚴格滿足 **2 項**（當前 title／首屏採購信息），join 只算**部分**（窗差 5 天）；其餘 3 項缺。**同頁同窗不得雙改**：12-08 起 G1 批仍在 28d 窗內，任何 title 改動會使歸因作廢。
- 下一個可提案時點（三者同時）：**真值口徑清（幣種／每張 vs 每枚）＋ 同窗 query×page ＋ 新 SERP/snippet**。
- 本輪**沒有**把候選寫成任務卡，也沒有改 title／desc。

---

## 5. D · GEO 固定 12 問（zh-hk 4／en 4／ja 4）

**狀態：12/12 `NO_COMPARABLE_BASELINE`**（機器證據 `.hermes/logs/geo-probe-2026-12-11.json`）。

| # | locale | 固定問題（原文） | 狀態 |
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

- **原因**：本會話無固定引擎面；2026-12-11 Google SERP fetch 再次失敗（與 11-27 同型）；普通 `web_search` 明文不得替代。
- **`0/12` 不是「引用率 0」**，是「沒有可比基線」；不得寫成「AI 不引用本站」，也不得據此開內容任務。
- **背景（不算本週基線）**：S2 七簇雙跑（11-20..11-26）C1 食品包裝 3/3 跑有答案層、AIO 1/3；C4 紙袋 11-26 雙跑進首屏 #10；ja C5/C6/C7 八跑零。問題集是 kit C1–C7＋Q08–Q12，與本表 12 問不同 → 不冒充、不換算。
- **citation URL 仍 PARTIAL**（S1 只取 source chip）；下輪仍要求「同引擎、同 12 問、完整答案原文＋引用域名＋citation URL」四件齊才可判讀。

---

## 6. E · AEO 首屏檢查（本輪實讀 2 頁，HTTP 200）

| 五問 | zh-hk `/product/food-boxes/` | en `/product/small-batch-stickers/` |
|---|---|---|
| 多少錢 | ✅ 首屏「HK$2.5–18/個起」＋「HK$2.50 × 100 = HK$250」 | ✅ 首屏「from US$0.45/pc」＋直答「vinyl 10 pcs $0.60／50 pcs $0.55」 |
| 多少起印 | ✅ 100 個起（標題、首屏、FAQ、規格四處一致） | ⚠️ 主口徑「10 pcs per design」一致，但 HK$ 階梯表寫「10 sheets (MOQ)」＝張 vs 枚混用 |
| 何時完成 | ⚠️ 首屏「3-5 天交貨」與「交期以報價確認」並存；**打稿時效衝突**：正文「1 小時免費打稿」×2 vs FAQ「免費 2 小時打稿」 | ⚠️ 徽章「Same-Day Delivery｜Rush 24h」vs 正文「1–2 business days」 |
| 需要什麼文件 | ✅ 300DPI／CMYK／3mm 出血／外框字體 | ✅ AI/PDF/PNG 300DPI、CMYK、3mm bleed、outlined fonts |
| 打樣與配送 | ✅ 免費數碼打樣（時效以報價確認）／滿 HK$500 免運／順豐 1-2 日／DHL 條件句；但「DHL 全球 2-4 天」仍以無條件句式出現在徽章 | ✅ 免費數碼打樣（實物樣品按報價）／DHL 條件句；「Free US shipping $99+」與「Free DHL Express worldwide on qualifying orders」條件不同但皆條件化 |

**本輪 AEO 判定：PARTIAL。**
1. **首屏直答結構已到位**：兩頁都能在首屏用「價／量／期／檔／樣運」回答，不必滾到 FAQ。這是 11-28 以來四 hub 直答條批的延續效果。
2. **但同頁真值矛盾仍在客戶可見面**（打稿 1h vs 2h；Same-Day vs 1–2 days；HK$ 階梯表 vs 10 pcs）。**schema 必須與可見文本一致**——在矛盾清掉前，任何 FAQ／schema 增量都不算 AEO 進展。
3. **FAQ 不當富結果槓桿**：`搜索结果呈现` sheet 顯示 `产品摘要` 28d **195 點擊／14,280 展示／位次 34.24**，而 `商家信息` 只有 2 點擊／4 展示——**產品摘要仍是最大曝光面且位次很差**，靠 FAQ 富結果不會改變這一點。
4. **本輪未驗 JSON-LD／canonical／hreflang**：文字 fetch 不含 `<script>` 與 `<head>`；12-11 k3 同樣只做可見文本。此項記 `NOT_VERIFIED_THIS_RUN`，不寫成 PASS。
5. **ja 面不納入本輪 PASS**：今日 daily 在 `/ja/product/small-batch-stickers/` 實見未渲染模板變數（`本サービスの {PRODUCT_NAME} は、…`，HTTP 200），修復 `cccf745b` **只在本地未部署**；12-11 k3 亦記錄 ja 頁其餘中文殘留待核。→ ja AEO 首屏判 `BLOCKED_BY_LOCAL_ONLY`，不以 zh/en 的 PASS 代替。

---

## 7. F · 月度資源復盤（本輪不適用）

- 2026-12 首個週五是 **12-04**，月度段已在 `2026-12-04-ZP-weekly-meta.md` §7 `MONTHLY_RESOURCE_REVIEW` 交付（三市場總盤、詞簇盤、下月 STOP/HOLD/FIX、季節窗、任務合併）。
- **12-11 是第二個週五** → 本輪不重跑 `--period monthly`，不加 `MONTHLY_RESOURCE_REVIEW` 段，避免用同一批證據重複出一份「月度」結論。
- 下一個月度窗：**2027-01-01（週五）**；屆時才做三市場詞簇資源重分配、下月 STOP/HOLD/FIX、季節窗與任務合併。

---

## 8. G · 自進化：到期實驗逐項判定（15 項）

> 判決門：7d 只驗技術；14d 看方向；28d ≥82% 變更後天數才做經營判斷。本輪 11-08 批 28d 達 **96.4%** → 可判讀，但**站級移動使單頁歸因失效**（見 §0-2）。

| 實驗 | 讀數（11-25 → 12-04，全國家 28d） | 判定 | 理由／下一步 |
|---|---|---|---|
| `EXP-1108-FLYERS-CLUSTER` | 宣傳單張 142/0/45.27 → **135/0/48.98** | **HOLD** | 位次退 3.71；價格真值不可回滾、不構成 CTR 實驗；無已批下一變量 |
| `EXP-1108-POSTER-PRIMARY-URL` | 海報 198/0/28.46 → **249/0/34.01**；印海報 133/27.94 → **166/35.35**；join = SPLIT（類目 14.3% @60.97） | **FIX（條件式）** | 30 天未收斂；只做已拍板 SPLIT 的 PDP→hub 自然回鏈＋分工提示；**待 D1**，不動 title／canonical／301 |
| `EXP-1108-WEDDING-PRIMARY-URL` | 喜帖 51/0/40.98 → **43/0/39.65** | **HOLD** | 承接 92.3% 集中、位次微升 1.33，但 36.86 深位、樣本 43 |
| `EXP-1108-JA-DOUJINSHI-UNIT` | コミケ 111/0/30.09 → **92/0/35.01** | **HOLD** | C109（12-29..31）窗未到；11-21 同變量族再改一頁成 confounder |
| `EXP-1108-JA-TEXTBOOK-PRICE` | 教材 78/0/45.04 → **85/0/41.40** | **HOLD** | 單窗回升 3.64，仍 41.40 深位；需連續兩窗 |
| `EXP-1108-EN-A2-POSTER` | a2 poster 41/0/37.78 → **52/0/43.02** | **HOLD** | en A2 與 zh-hk 錯頁承接未解；多批同窗，不可歸因 |
| `EXP-1109-CATALOG-EN-H1` | china catalog printing 125/0/16.40 → **119/0/17.09** | **HOLD** | 位次基本持平（+0.69）；12-06 已另開內容批，不疊變量 |
| `EXP-1109-CATALOG-DESC` | 本輪未取同詞行 | **HOLD** | `NO_CURRENT_BASELINE`；缺行記 `NO_VISIBLE_QUERY_ROW_NOT_ZERO`，不推論 |
| `EXP-1108-SMALLBATCH-SNIPPET` | 28/0/7.18；small batch stickers 37/0/**9.00**（改善 5.98） | **HOLD** | 唯一 CTR 候選；真值未清（HK$ 階梯表）＋無 SERP → 六項前置嚴格只 2 項（join 部分） |
| `EXP-STICKER-THIRD-WINDOW` | 貼紙 252/0/30.15 → **289/0/34.68** | **HOLD** | 純測量、無變更；pos ≤30 門未達且退 4.53；不動 title |
| `EXP-BOOKS-DUAL-PAGE` | 書刊 168/0/38.71 → **188/0/40.97**；印書 95/0/36.04；join BLOG_SWALLOWS | **HOLD** | blog 39.4% 壓過類目 36.0%，雙頁皆深位；301／canonical 仍禁 |
| `EXP-FOODBOX-OPP01` | 食品 167/0/9.78 → **209/0/11.44** | **HOLD** | G1 最大零點擊詞但位次退 1.66；P-a/P-b/P-c 待 K3 |
| `EXP-GEO-S1` | 無固定引擎原文／citation URL | **HOLD** | `NO_COMPARABLE_BASELINE`；不以 web_search 替代 |
| `EXP-1130-G1-DESIGN-FILE-SPECS` | page 618/0/6.53（11-26：685/6.07） | **HOLD** | 7d 門要求 data day ≥ 12-07，本檔 12-04 未到；詞級該詞不在 top-1000 |
| `EXP-1206-CATALOG-EN-SUPPLIER` | 首測窗 12-13 未到 | **HOLD（未到期）** | 12-06 部署線上核驗 PASS 已記；不重做、不提前讀 |

- **0 SCALE**：無「連續兩窗改善＋無 confounder」。
- **1 FIX**：poster 主承接；**條件式**，D1 未拍板前實質不可執行。
- **0 STOP**：沒有任何實驗的「假設已死」被乾淨證據證成；**STOP 若未來出現，也不等於自動刪頁／noindex／301**。

---

## 9. 下週（12-14..12-18）資源分配（本輪核心交付）

> 分配原則是「先把測量與真值修到可判讀，再談排名」。本段是**提案**，不自批、不改隊列、不派未批准任務。**「權重」是相對分配（3 最高），不是工時承諾，也不是 ROI 估算。**

| 優先 | 權重 | 具體動作 | owner | 為什麼是現在 |
|---|---:|---|---|---|
| **P0** | 3 | DSH 收尾接 `lane-preflight.py` + `lane-git-commit.py`；`lane-status.mjs`／watchdog scheduler 腿改讀 DSH | host | 沒有它，每輪週五都缺四方證據（本輪即缺） |
| **P0** | 2 | 12-12 起每日導出；query×page 與 28d Excel **同 data day** | gsc/daily | 現時兩檔差 5 天，份額與位次不能同表判讀 |
| **P0** | 2 | en SB：HK$ 階梯表改 USD／改「per sheet vs per pc」口徑；清「10 sheets (MOQ)」 | daily（幣種與口徑需 K3 一句確認） | 它是唯一 G1 CTR 候選，也是 P0-EN-ST-003 舊帳 |
| **P1** | 1 | zh food-boxes：「1 小時打稿」×2 與 FAQ「2 小時打稿」對齊 | daily | 同頁客戶可見矛盾，比任何 snippet 改動優先 |
| **P1** | 2 | 4 個 SPLIT hub 的 PDP→hub 自然回鏈＋分工提示（已於 12-08 拍板類別） | daily | 承接分流是結構問題，不是標題問題 |
| **P1** | 1 | blog：清 en catalog guide 5 處客戶可見內部引用 | blog-deepfix | 12-11 k3 已判 FAIL，屬內容衛生 |
| **P1** | 1 | 白名單補 3 條（紙袋 8 處 `100`、`QuoteCalculator.tsx:232`） | host/K3-admin | 唯一擋住紙袋收口的結構條件 |
| **P2** | — | D1／D2／D3 三項拍板 | K3 | FIX 與多個 truth 批的前置 |
| **P2** | 1 | 12-18 同詞同頁 28d 複測（data day ≥ 12-11） | weekly | 首個「非 core update 高峰」的乾淨窗 |
| **0** | 0 | **不做**：新文章、批量 title、為補展示建近義頁、FAQ/schema 增量、對 SPLIT 詞換 URL | — | 本輪證據不支持任何一項 |

- 若 12-18 窗仍是「展示升、位次齊退」，則下週資源**不再**投在 title／內容，改投「類目頁採購競爭力」（盒型/數量/價格/交期四件套＋內鏈），並把 GEO 探針作為唯一新增測量項。

---

## 10. Blocker 與 WAITING_K3

| # | 項 | 證據 | 解除方 |
|---|---|---|---|
| B1 | DSH-only 輪不進總線（無 preflight／bus／host commit） | 本輪、12-10/12-11 k3、今日 daily 同判 | host |
| B2 | GSC **工作簿**導出 124h（>72h），12-07..12-11 五次全缺（query×page API 檔 12-07..12-10 有，不能代替工作簿三窗） | `gsc-2026-12-11-recount.json` freshness | K3／ops 導出 |
| B3 | query×page 與 28d Excel 不同窗（差 5 天） | 12-10 manifest vs 12-06 workbook 過濾器 | gsc/daily |
| B4 | 腳本 GSC handoff 取到 11-21 anomaly（20 天前） | `periodic-review-weekly-2026-12-11.json.evidence_handoffs.gsc.source` | gsc/daily＋host（anomaly 檔 11-21 後停產） |
| B5 | 白名單缺 3 條 → 紙袋 8 處 `100`、舊號 1 處 | 12-11 k3 §2.1／§2.3；`lane-git-commit.py` L47-68 | host/K3-admin |
| B6 | 無 SERP 快照／Google 實際 snippet | 本輪 fetch 失敗；最後真實快照 11-19 | 任何具瀏覽器面的車道 |
| D1 | posters 三套價（首屏 A2 6-9／A1 10-16 批量價 vs 卡片 16／29-45 vs 規格 16／20） | 12-11 k3 §2.3 | K3 |
| D2 | paper-bags 10 vs 100（industry/pillar 8 處） | 12-11 k3 §2.1 | K3 |
| D3 | ja 無源聲明＋doujin `24h 特急` | 12-11 k3 §6 | K3 |

---

## 11. SOP-10 5 問門禁 ＋ 雙方法復算

- [x] **架構差異**：先查 `git log 12-04..12-11` 與 `origin_ssh/main`／`origin/main` 分歧，才判斷「哪些已上線」；`374a0f22` 在 `origin_ssh/main` 而非 `origin/main`，屬遠端同步債，不是未部署。
- [x] **約束適用範圍**：write_scope 僅 `.hermes/logs/`；未改 `src/`、隊列、看板、總線、歷史報告、白名單。
- [x] **原數據／拍板來源**：價格、MOQ、門檻全部指向 `products.ts`／`lane-git-commit.py`／K3 拍板紀錄；無自造 baseline、無「約／預計」。
- [x] **字段值策略**：未寫 certNo／validUntil／issuer；D1–D3 標「需 K3 確認」。
- [x] **Markdown 渲染**：內部日誌，不進 user-facing。

**雙方法／雙源（本輪實際做的）**

1. **全站三窗**：圖表 sheet 逐日求和（法 A＝`gsc-2026-12-11-recount.json`）↔ openpyxl 對同一 sheet 獨立重算（法 B），**3/3 窗 × 4/4 指標逐位一致**。
2. **市場三檔**：國家/地區 sheet ↔ 三市場 workbook 圖表 row，HK 406/18,889、US 24/6,144、JP 41/4,807 **完全一致**。
3. **詞級口徑**：先用香港 workbook 過濾版查 `印刷文件規範／出血／300dpi` → 0 命中；改用三站汇总全國家 sheet 才見 `design-file-specs` page 618/6.53。**若只做第一種，會誤判「詞消失」**——此為 §0.23.2 三閘門的實例。
4. **網頁 sheet 對賬**：554/41,748 ≠ 542/36,379（+14.8%）→ 判定兩 sheet 不同源，**禁止混算**；詞級 sheet 只覆蓋 43.9% 展示 → 只做同詞比較。
5. **承接判定**：12-10 manifest（2,816 行／65 點擊／20,316 展示，sha256 固定）↔ slot-audit digest 表格 ↔ 原始 CSV 行，三處一致；`COVERAGE_NOT_COMPARABLE` 不換算覆蓋率。
6. **上線狀態**：`git branch -r --contains` ↔ `git log origin/main..HEAD` ↔ 12-09 部署記錄 ↔ 12-11 live fetch，四源對「哪些已上線」一致；`cccf745b` 判定 LOCAL_ONLY。
7. **AEO 矛盾**：live 文本字串計數（1 小時 ×2 vs 2 小時 ×1；Same-Day ×1 vs 1–2 days ×2）↔ 頁面段落上下文實讀，兩法一致。

---

## 12. 邊界與未驗證

- **未跑**：tsc／encoding／build／門童／title-v5／verify-deploy（本輪零 src，無部署）。
- **未做**：任何頁面改寫；`strategy-task-queue` 狀態改寫；`coordination-board`／`lane-status`／`lane-runs` 手工補行；白名單修改；`learning-candidates.jsonl` 寫入（無四件齊樣本）。
- **未驗**：JSON-LD／canonical／hreflang（文字 fetch 不含 head／script）；GA4 事件（`wa_click`／`email_click`）是否存在與計數；表單落庫與通知送達。
- **GSC**：12-11 無新檔；12-06 檔只作「最近可得」，不當今日讀數；28d 判決只用於 11-08 批，且已標「站級移動污染」。
- **跨車道**：本輪只新建／改寫 5 個 `.hermes/logs/` 檔案（報告、periodic-review json/md、geo JSON、賬本）；未觸碰 12-07..12-11 任何他方報告與 12-09 C1 產物。
- **同步債**：`origin/main` 落後 5 個 commit（`81930a39`／`374a0f22`／`a8963055`／`076fe37f`／`cccf745b`），`origin_ssh/main` 落後 2 個；本輪不 push（§0.25.11 十鐘防撞＋DSH 輪無 host 收尾）。

---

## 13. 數據來源（完整）

```
數據來源:
- 觸發層: .hermes/logs/trigger-switch-dsh-20261201-audit.json (apply=true, 2026-12-09 20:20:51; 5 Ready -> 5 Disabled; 5 XML backup) + 2026-12-11 ZP-k3-review §1 四方對賬
- 運行面: .hermes/logs/lane-runs.jsonl (176 條; 無 2026-12-10/11 行) + cron-ZP-weekly-meta.log (末次 11-27 19:32) + run-context-ZP-weekly-meta.json (2026-11-27, stale) + lane-status.json (2026-12-09 20:22, ATTENTION, problems=7)
- 反饋器: scripts/strategy-feedback.py --period weekly --date 2026-12-11 --repo F:\zprintpro-nextjs --write-queue
  => .hermes/logs/periodic-review-weekly-2026-12-11.json/.md (runs=7; PARTIAL 4 / BLOCKED 1 / FAILED 2; attention=0 因 status_stale; new_tasks=0; learning=0; queue 檔 sha256 未變)
- GSC: GSC数据/*2026-12-06.xlsx (21 份; 導出 2026-12-06 14:22:59+08; 24h 12-05T12:00..12-06T11:00 / 7d 11-28..12-04 / 28d 11-07..12-04)
  法A: .hermes/logs/2026-12-11-gsc-recount.json (圖表 sheet 逐日求和)
  法B: 本輪 Python 3.12.10 + openpyxl 3.1.5 對同一圖表 sheet 獨立重算 (3/3 窗 x 4/4 指標逐位一致)
- 市場: 28天三站点汇总 国家/地区 sheet + 香港/美国/日本 28天 workbook 圖表 row (兩法一致)
- 詞級: 28天三站点汇总 查询数 sheet (top-1000; 15,971/36,379 = 43.9% 展示) + 网页 sheet (601 行; 合計 554/41,748 與圖表不對賬, 已排除作總量)
  可復算: .hermes/tmp-weekly-1211-site-rows.py -> .hermes/tmp-weekly-1211-site-rows.json (24 詞 + 9 頁; 全國家 28d; missing=0; 同檔內含 chart/query/page 三處合計)
- 對照檔: 重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md §4 (11-25 檔詞級)
- query×page: docs/assets/2026-12-10/{gsc-query-page-manifest.json, gsc-query-page-28d.csv, slot-audit-28d.json, slot-audit-digest.md}
  (API; 窗 11-12..12-09; sha256 c92a7b8fe7d5e2ad7d23b4d73bfe59bc72787fedcbbeff7eb8fae5cd6912b909; 2,816 行/2,147 詞/343 頁/65 點擊/20,316 展示; COVERAGE_NOT_COMPARABLE)
- 帶錢詞分層: .hermes/logs/2026-12-11-money-word-layers.json (G1 54/29clk/1,197imp/43 zero; G2 40/1/1,557/39; G3 75/1/2,540/74; G4 138/2/4,615/137)
- 賬本: .hermes/logs/flywheel-learning-ledger.json (window_math / experiments / data_supply / update_log; 本輪新增 retest_gate_2026_12_11)
- 隊列: .hermes/logs/strategy-task-queue.json (75 卡; 只讀; 未改狀態)
- 兄弟車道: .hermes/logs/2026-12-11-ZP-k3-review.md (+ independent-verify-2026-12-11.json) / 2026-12-11-ZP-daily-content.md
- GEO: .hermes/logs/geo-probe-2026-12-11.json (12/12 NO_COMPARABLE_BASELINE) + .hermes/geo/geo-ai-probe-2026-11/summary-s2.md / summary-s3.md (背景, 不同問題集)
- 線上: 2026-12-11 web_fetch /en/product/small-batch-stickers/ (200) + /zh-hk/product/food-boxes/ (200); Google SERP fetch = FAILED (TypeError: fetch failed)
- 代碼/白名單: scripts/lane-git-commit.py L47-68; git log 12-04..12-11; git branch -r --contains 374a0f22
- 校準狀態: 🟡 部分校準 — 全站三窗與市場雙法一致; query×page 單源(COVERAGE_NOT_COMPARABLE); 詞級單源(top-1000 截斷); AEO 雙讀; 未做全站 tsc/build/門童
- 撤回/更正: 不使用 periodic-review 內 gsc handoff (gsc-daily-anomaly-2026-11-21) 作本輪 GSC 依據; 不用 dilution_table 12-04=82.1% 行, 改按 data day 12-04 自算 27/28=96.4%; 不把 網頁 sheet 合計當 property 總量
- 未接入: GA4 事件 / 008 / 訂單 (K3 §0.37 已關閉; 未請求)
```

---

*Generated by ZP-weekly-meta lane at 2026-12-11 19:45 (+08:00), DSH schedule delivery (Windows `\ZP-*` disabled by design since 2026-12-09 20:20:47). 本輪寫入：本報告、`periodic-review-weekly-2026-12-11.*`、`geo-probe-2026-12-11.json`、`flywheel-learning-ledger.json`（`retest_gate_2026_12_11`／`data_supply`／`update_log`）。零 src、零 title、零 push。*
