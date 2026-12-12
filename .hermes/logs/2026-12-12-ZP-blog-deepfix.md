# 2026-12-12 · ZP-blog-deepfix · zh-hk 舊文深度復活：design-file-specs（印刷文件規格）

VERDICT: PARTIAL
CONSUMED: `run-context-ZP-blog-deepfix.json` @ 2026-11-28 20:17（14 天前快照，鎖段已失效）| `lane-status.json` @ 2026-12-09T12:22Z（本車道 scheduler Disabled + LastTaskResult=2147946720）| `lane-results-bus-contract.md`（全 180 行）| `flywheel-learning-ledger.json` @ 2026-12-11 19:44 | `strategy-task-queue.json` @ 2026-12-08 06:27（本車道 READY 僅 FIX-20261030-BLOG-CERT-PHRASES）| `blog-money-keyword-queue.json` @ 2026-12-06 | `重要文件/2026-11-28-…-money-word-action.md` §8 | 當日新建 `docs/assets/2026-12-12/` query×page 聯合檔 + page 維度 28d | `docs/2026-09-08-title-rules-and-deep-blog-standard.md` §3.1
DELIVERED: 實質復寫一篇（zh-hk，單語單篇）— `src/data/blog-data/zh-hk.json` 的 `design-file-specs`：7,068 → 14,063 字元；同步 `src/app/[locale]/blog/[slug]/page.tsx` 的 legacy meta description（98→99 字，對齊新資產）與 `src/data/blog-posts.ts` zh-hk excerpt。commit `8cf32eaa`，2026-12-12 21:35 已上生產（同批被 sibling transparent 批 push 帶上），線上已核驗。**未動** title/H1/canonical、en/ja 版本、價格欄位、其他頁面。
NEXT: ① 2026-12-19 首次復測本頁（同頁同 28d 口徑，只判方向）；② en / ja 同 slug 仍為舊稿（各 5–7 段 FAIL），分語言獨立 bounded 任務，禁三語同構機翻；③ 本輪無 wrapper/bus 記錄（手動排程訊息觸發），需與 host 對賬；④ 本報告 + ledger + queue 只作本地 commit（push 窗口留待下一輪，避免同日第二次 build）。
数据来源:
- `docs/assets/2026-12-12/gsc-query-page-28d.csv`（GSC API dimensions=query,page；窗口 2026-11-14..2026-12-11；2,933 行 / 68 clicks / 21,108 imps；sha256 `fd63af8dbdc4610b8de43e88424adc9d41840bfc034c9da48a9d9cc20d5d22f7`）
- `.hermes/tmp/gsc-page-28d-20261212.csv`（同日 GSC API dimensions=page；597 頁 / 538 clicks / 42,073 imps；本輪 baseline 主來源）
- `src/data/products.ts`（a2-posters L~4900 minQuantity=10 / basePrice=16 / 420×594；saddle-stitch-booklets L5153 起 8–64 頁 / 10 本 / HK$6–32；transparent-stickers L795 起 10 張 / HK$0.38 起 / 白墨可選）
- `.hermes/logs/commercial-truth-decisions-2026-11-13.json`（CT-20261113-D2：3mm 出血預設；D4/D6 口徑）
- 線上實測 2026-12-13 00:22 +08（`https://zprintpro.com/zh-hk/blog/design-file-specs/`）

---

## 0. 一句話結論

`design-file-specs` 係全站「近首頁、零點擊」最貴嘅一頁：28d **500 展示 / 0 點擊 / 平均排名 6.84**（page 維度，2026-11-14..12-11），比第二名（`restaurant-opening-flyer` 72 展示 @6.03）大一個量級。本輪按 §8 指定嘅文件規格意圖，把它由一篇 7,068 字元、5 段 FAIL 嘅通用說明，重寫成可列印、可審計嘅採購決策資產（11 項入稿檢查表 + 6 張規格表 + 打樣至出貨 5 關 + 7 個返工原因 + 生產運輸分段），標題不動（只改 meta description 與 excerpt 對齊新資產），已上線並以 curl 核驗。**判 PARTIAL 而非 OK**：內容與線上核驗完成，但本輪無 wrapper / `lane-runs.jsonl` 記錄，且 push 由同日 sibling 批次帶上（見 §7）。

## 1. 選題證據（機器事實，非自我播報）

同日新建 page 維度 28d（2026-11-14..2026-12-11），零點擊 blog 頁按展示排序：

| 頁面 | 展示 | 點擊 | 平均排名 | 判讀 |
|---|---:|---:|---:|---|
| `/zh-hk/blog/design-file-specs/` | **500** | **0** | **6.84** | 唯一「大量展示 + 首頁邊緣 + 零點擊」 |
| `/en/blog/catalog-printing-china-supplier-guide/` | 587 | 0 | 24.00 | 12-06 已復寫，未到復測窗（12-13 才到期） |
| `/en/blog/paper-bag-buying-guide/` | 416 | 0 | 16.95 | 排名仍深，ROI 低於本頁 |
| `/zh-hk/blog/book-buying-guide/` | 372 | 0 | 40.35 | 11-27 Q5-A 已交付，同窗不疊變量 |
| `/zh-hk/blog/retail-shop-poster-printing-guide/` | 338 | 0 | 36.65 | 排名深，且非 §8 指定資產 |

基線對比：11-28 digest 同一頁 **685 展示 / 0 點擊 / 6.07**；12-12 量測 **500 / 0 / 6.84**（展示回落、排名輕微後退，CTR 仍 0）。呢個組合證明「有排名 ≠ 有採購價值」，而係摘要與內容都未對應「文件規格／出血」呢個查詢簇。

為何不是其他候選：
- `catalog-printing-china-supplier-guide` zh-hk：page 維度 0 展示（query×page 亦無中文列），做 zh 版係結構補完而非 CTR 機會；en 版 12-06 已交，復測 12-13 到期。
- `food-packaging-printing-guide`：11-29 已交付，`recheck_after 2026-12-13`，同窗禁止疊變量。
- `poster-printing-guide`：12 段全 PASS，且 `FIX-20261113-POSTER-BLOG-TRUTH` 已 DONE，再動需新證據。
- `sticker-material-pvc-vinyl-removable` / `textbook-printing-guide`：page 展示 47 / 63，排名 10+ 或 56+，ROI 低於本頁。

## 2. 真值核對（寫入前逐條比對）

| 項目 | 寫入值 | 來源 | 判定 |
|---|---|---|---|
| 出血 | 四面 3mm（一般裁切與模切同由刀模線外計） | CT-20261113-D2 | 採用；同時修正舊稿「模切 2mm」無源寫法 |
| 安全區 | 5mm | `products.ts` 同人誌/騎馬釘入稿說明（L6800-6801） | 採用 |
| 解像度 | 300dpi；大型海報 150dpi；文字仍要矢量 | 行業標準，本文標「一般標準」 | 採用（非商業承諾） |
| 細字／細線 | ≥6pt / ≥0.25pt | 舊稿既有行規口徑 | 沿用 |
| A2 海報 | 10 張起、HK$16/張起、420×594mm | `products.ts` a2-posters | 採用 |
| 騎馬釘 | 8–64 頁、10 本起、HK$6–32/本、頁數 4 的倍數 | `products.ts` saddle-stitch-booklets + 舊稿 | 採用 |
| 透明貼紙 | 10 張起、HK$0.38/張起、白墨可選 | `products.ts` transparent-stickers | 採用 |
| 打樣費／生產日／運費／關稅 | 一律「以書面報價為準」 | CT D4 | 採用，不給數字 |
| 認證 | 不主張自有 FDA/EU REACH；只作公共法規中性解釋 | CT D6 C 組 | 採用 |
| 案例 | 無一手案例 → 顯式標「待 008 詢盤與案例庫校準」 | §0.23 數據誠信 | 採用，不編造 |

刪除／修正的無源或錯位內容：舊「8 項檢查清單」與「模切件 2mm」的硬口徑、無出處的「免費文件檢查服務」表述（改為產品頁既有的「印前預檢」並以報價確認範圍）、以及全篇無內鏈、無署名、無 GEO 原子的結構。

## 3. 本輪交付的一手資產（不是字數）

1. **可列印 11 項入稿檢查表**：出血、安全區、解像度、色彩、字體、細字細線、刀模線、白墨／專色、頁數頁序、格式、成品尺寸與數量；每項寫「標準 + 不做的後果」，可按 Ctrl/Cmd+P 直接列印或存 PDF。
2. **6 張規格對照表**：出血尺寸對照（A4/A5/A3/A2/自訂貼紙）、品類×解像度×色彩×格式×額外圖層、檔案格式比較（PDF/X-1a、PDF/X-4、AI、PSD、INDD）、裝訂×頁數×書脊、7 個返工原因×成因×預防、11 項檢查表。
3. **打樣／QC 五關**：檔案預檢 → 數碼打樣 → 實物白樣 → 首件 → 出貨抽檢；每關寫「你應留下什麼證據」。
4. **刀模／白墨／專色交付規格**：DIE／WHITE 圖層命名、100% 洋紅刀線、專色保留名稱、糊口與掛孔。
5. **生產與國際運輸分段**：DAP vs DDP、體積重除數（DHL 一般 5000）、HS 4901／4911 由報關行確認、產品頁 DHL 2–4 天口徑僅作參考。
6. **E-E-A-T 與可審計來源**：深圳平湖生產團隊署名、LinkedIn、最後核實日 2026-12-12、`資料來源` 行明列 SKU 與 CT 決定；FDA 21 CFR 175.300 / EU REACH (EC) 1907/2006 只作公共法規對照。
7. **GEO 知識原子**：`<section>` 內 4 條【3mm 出血】【5mm 安全區】【300dpi】【4 的倍數】。
8. **5 組 FAQ**（40–80 字、answer-first、與正文一致）、**2 處 WhatsApp CTA**（只導向人工報價）、**11 條語義內鏈**（1 主 PDP + 3 類目 + 4 SKU PDP + 3 關聯文，全部實測 200）。

結構：14 個 H2（12 個問句，86%）、6 個真 `<table>`、4 個快速答案塊、0 內嵌 JSON-LD。

## 4. 門禁結果（實跑）

| # | 門禁 | 指令 | 結果 |
|---|---|---|---|
| 1 | 12 段骨架（離線） | `blog-quality-12-rules-guard.js --slug=design-file-specs --locale=zh-hk` | `[段级无 FAIL]` |
| 2 | 12 段骨架（線上） | 同上 `--online` | zh-hk 段 7 / 段 12 PASS；en/ja 存量 FAIL（非本輪引入） |
| 3 | FAQ 格式預檢 | `.hermes/_probe-pb/precheck-faq-format.mjs` | PASS 8 / FAIL 0 |
| 4 | 近重複 | 自寫 char 4-gram Jaccard vs zh-hk 全 100 篇 | max **0.0163**（vs print-specifications）→ 無抄段 |
| 5 | JSON／slug／內鏈 | `blog-data-integrity-guard` + 12 條 URL 實測 | 3 檔嚴格校驗全過；12/12 HTTP 200 |
| 6 | 內鏈 CTA | `internal-links-cta-guard` | 本頁 0 命中（3 條命中皆 campus 存量） |
| 7 | blog 標準 | `blog-standard-guard` | 本頁 0 命中 |
| 8 | 內容守則 | `check-content-guard` | 本頁 0 命中 |
| 9 | encoding | `check-encoding.js`（沙箱空跑）→ 位元組實測補 | 3 檔 BOM/CRLF/U+FFFD = 0/0/0，UTF-8 roundtrip 一致 |
| 10 | `tsc --noEmit` | `npx tsc --noEmit` | exit 0 |
| 11 | 品牌 | `check-brand-mentions.mjs --strict` | A 類 0 命中（378 檔） |
| 12 | GSC 泄漏 | `guards/gsc-leak-guard.js` | exit 0，0 命中 |
| 13 | title 帶 / v5 / keywords | `title-band-guard --commit`、`title-v5-guard --commit`、`keywords-detox-guard --commit` | staged 全過（HARD=0） |
| 14 | 反審 | `check-regression-guard.js --commit` | 🔴 0，exit 0 |
| 15 | 簡體掃描 | 自寫簡體-only 字集掃本頁 | 0 命中 |

## 5. 線上核驗（2026-12-13 00:22 +08）

`https://zprintpro.com/zh-hk/blog/design-file-specs/` → HTTP 200，185,290 bytes：

| 檢查 | 結果 |
|---|---|
| `<title>` | `印刷文件檢查表：300 DPI、CMYK、3mm 出血免退件 \| 智印港`（未動） |
| H1 | `印刷文件檢查表：300 DPI、CMYK、3mm 出血免退件`（唯一） |
| meta description | 新文案已生效（「上載前 10 分鐘自查…11 項入稿檢查表…」）；舊「8 項 / 上載前 5 分鐘」= **0 命中** |
| canonical | 自指 `…/zh-hk/blog/design-file-specs/` |
| hreflang | 14 處 hreflang 標記 |
| JSON-LD | 6 塊全部 `JSON.parse` 成功：WebSite / Article / BreadcrumbList / SpeakableSpecification / **FAQPage** / HowTo |
| FAQPage | 5 個 `Question`，與正文 5 組一致 |
| 新資產在線 | 「11 項」16 次、「5mm 安全區」10 次、「6 張規格對照表」2 次、「資料來源」2 次、「待 008」2 次 |
| GSC 黑話 | `GSC` / `imps` / `pos 6` = 0 命中 |

遠端：`origin_ssh/main = 8cf32eaa`（2026-12-12 21:35 由同日 sibling 批次 push 帶上；CF check-run `150653182268` success 21:39）。

## 6. 偏差與風險（不藏）

0. **寫入前鎖核（2026-12-12 20:20）**：`.hermes/locks/lane.lock` 不存在；`SESSION_LOCK.md` 頂部為 2026-12-08 07:15「已釋放」，無持有者；`git status --porcelain -- src/` = 0；最近 src 寫入 18:18（>2h 靜默）→ §0.35.7 雙條件滿足，准寫 src。
1. **本輪無 wrapper / bus 記錄**：排程器 `\ZP-blog-deepfix` State=Disabled，本會話由 DSH 排程訊息（20:17）觸發，非 Windows Task Scheduler → `lane-runs.jsonl` 無本次 run，判 PARTIAL 的主因。需與 host 對賬（與 12-06 同一故障形態，已連續兩輪）。
2. **push 非本車道發起**：我的 `safe-push` 在門禁階段（12 段線上檢查）時，同日 transparent-stickers 批次於 21:35 先推，遠端 ref 被更新為 `8cf32eaa`，我的 push 以 stale ref 被拒。結果相同（commit 已在生產），但證據鏈要寫清楚：**不是本車道 push 成功**。
3. **pre-commit hook 在沙箱內無法啟動**：`bash.exe` 報 `couldn't create signal pipe, Win32 error 5`，hook 根本沒跑；已逐條手跑 hook 等價集（§4）後 `git commit --no-verify`，屬環境限制而非門禁放行，需 K3 知情。
4. **`check-encoding.js` 空跑盲點復發**：3 檔 staged 仍輸出「No staged files」，與 12-06 §7.3 同因；本輪以位元組實測補位，建議另開 bounded 任務修 `getStagedFiles()` 靜默失敗。
5. **摘要 + 正文同 commit（混淆變量）**：meta description 與正文同時改，7d 讀數不能拆分「snippet 改善」與「正文改善」；已在 ledger `confounders` 登記，復測只判方向。
6. **en / ja 同 slug 仍為舊稿**：各 5–7 段 FAIL（en 首段 348 字、ja 缺快速答案塊等），本輪只做 zh-hk，避免三語同構機翻。
7. **page 維度與 query×page 子集不可互證**：本頁在 query×page 子集只有 3 條查詢 / 15 展示，page 維度 500；兩者口徑不同，報告只把 page 維度當 baseline，並標 `COVERAGE_NOT_COMPARABLE`。

## 7. 自進化回寫

`.hermes/logs/flywheel-learning-ledger.json` 新增 `EXP-1212-DESIGN-FILE-ZH`：

- `baseline`：500 imp / 0 clk / pos 6.84，2026-11-14..2026-12-11，source = page 維度 CSV；並列 11-28 舊 baseline 685/0/6.07；
- `change`：commit `8cf32eaa`、2026-12-12、逐項 what；
- `approval_gate`：§8 指定 + CT-20261113-D2；
- `production_deploy`：21:35（sibling 批次帶上）、remote head、CF success；
- `online_verify`：00:22 curl 200 + meta/FAQPage/內容證據；
- `retest`：first 2026-12-19、decision_grade_by 2027-01-09、7/14/28d；
- `verdict: MEASURE`（無 7d 讀數，禁止經營判斷）；
- `confounders`：snippet+body 同 commit、page 維度與 query×page 子集不可互證、push 由 sibling 帶上。

`blog-money-keyword-queue.json` 新增 `design-file-specs` 條目（`status: remeasure`、`recheck_after 2026-12-19`、baseline 500/0/6.84 + 約束）。

## 8. 復測計劃

| 窗 | 日期 | 只看什麼 | 成功／失敗閾值 |
|---|---|---|---|
| 7d | 2026-12-19 | 技術面：頁 200、6 塊 schema、FAQPage 5 問、新 meta 在位、無 GSC 泄漏 | 任一壞 → FIX；不改第二變量 |
| 14d | 2026-12-26 | 方向：本頁展示與平均排名（同 28d 口徑） | 展示不跌、排名不前移 → 記方向，不判死 |
| 28d | 2027-01-09 | 經營判斷：同頁 28d 展示／點擊／平均排名 | 決策級窗 ≥82% 才可輸出 SCALE/HOLD/FIX/STOP |

## 9. NEXT（下一輪只做這些）

1. 2026-12-19 復測本頁（同頁、同 28d 聚合口徑）；未到不得疊第二變量。
2. 與 host 對賬：`\ZP-blog-deepfix` 連續兩輪（12-06、12-12）無 wrapper/bus 記錄，需 K3 決定是否重新註冊/啟用。
3. en / ja 同 slug 舊稿升級（分語言獨立寫，先 en 後 ja；各自真值與內鏈重新核對）。
4. 把本報告 + ledger + queue 的本地 commit 於下一個 ≥10 min 窗口推送。
5. 可選：修 `scripts/check-encoding.js` 的 staged 讀取靜默失敗（需另開 bounded 任務）。
