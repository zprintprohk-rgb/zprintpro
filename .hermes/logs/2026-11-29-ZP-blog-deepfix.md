# 2026-11-29 · ZP-blog-deepfix · 首輪（手動）— food-packaging-printing-guide 深度復活

VERDICT: PARTIAL
CONSUMED: AGENTS.md §0.34/§0.35 · .hermes/cron-prompts/lane-results-bus-contract.md（存在，未逐字重讀；本輪按 §0.35.3 總線口徑） · run-context-ZP-blog-deepfix.json @2026-11-28 20:17 · lane-status.json @2026-11-29 12:35 · flywheel-learning-ledger.json（data_supply=BROKEN_DAY6） · strategy-task-queue.json（READY: FIX-20261030-BLOG-CERT-PHRASES） · .hermes/cron-prompts/blog-money-keyword-queue.json（8 項全 remeasure） · GSC数据/gsc-query-page-28d-freshest-api-2026-11-26.csv · docs/2026-09-08-title-rules-and-deep-blog-standard.md §3.1 · src/data/products.ts L2985-3035 · SESSION_LOCK.md · 2026-11-28-ZP-blog-deepfix.md
DELIVERED: 實質復寫一篇 — `src/data/blog-data/zh-hk.json` `food-packaging-printing-guide`（12,631 → 18,475 字元；新增 5 張表 / 4 個一手資產；修 1 處 H2 承諾錯位、1 處 HTML 結構缺陷、3 處認證口徑、1 處 E-E-A-T 缺件）＋ `.hermes/cron-prompts/blog-money-keyword-queue.json`（新增 `food-packaging-zh-hk` remeasure 書籤，8 → 9 項）＋ 本報告。本地 commit `7ae8271d`。
NEXT: ① 部署（未 push，理由見 §6）→ 部署後 curl 三語/zh 代表頁核對 8 張表渲染與「8 檔標準尺寸」舊標題歸零；② 段6 客戶案例須 008 真實檔案，且 #16 與段6 escape 口徑互斥，需 K3 裁決（§4.3）；③ zh `title` 含「安全認證」+ 描述「食品安全認證」屬 title/meta 批（需 title-v5 + 凍結槽檢查），本輪未動；④ en/ja 同篇仍 7 / 5 段 FAIL，屬另一 bounded 任務（非本輪 zh 之翻譯）；⑤ 7/14/28d 複測：recheck_after 2026-12-13，需 GSC 新檔 + 部署；⑥ `7ae8271d` 誤捆 peer 4 檔，push 前須由 peer 或人確認（§5.3）。
数据来源: GSC数据/gsc-query-page-28d-freshest-api-2026-11-26.csv（28d，2026-10-30..2026-11-26）· src/data/products.ts L2985-3035（PK-003 food-boxes 真值）· .hermes/cron-prompts/blog-money-keyword-queue.json · .hermes/logs/lane-status.json · 本機 gate 輸出（2026-11-29 12:5x）
校准日期: 2026-11-29 13:00

---

## 0. 一句話結論

隊列 8 項全部 `remeasure`（無 READY 新寫項），本輪按新 prompt 的 A 徑做**舊文復活**：選 `zh-hk / food-packaging-printing-guide`（GSC 近首頁 0 點擊、且是全站 blog 中「排名最好但無人點」的一篇，見 §1），補 4 件一手資產、修 3 類缺陷。內容已本地 commit，**未 push**（原因見 §6），故 `production_deploy` / `online_verify` 均不聲稱，判 `PARTIAL` 而非 OK。

## 1. 選題證據（機器事實，非自我播報）

來源：`GSC数据/gsc-query-page-28d-freshest-api-2026-11-26.csv`（query×page join，28d 視窗 2026-10-30..2026-11-26）。

| query | page | imps | clicks | pos | 對照 |
|---|---|---|---|---|---|
| 食品包裝印刷 | /zh-hk/blog/food-packaging-printing-guide/ | 132 | 0 | **7.9** | PDP `/product/food-boxes/` 同詞 136 imps / pos 14.5 / 0 clicks |
| 食品印刷 | 同上 | 89 | 0 | **5.9** | PDP 87 imps / pos 11.4 / 0 clicks |
| 包裝食品 裡印 | 同上 | 37 | 0 | **3.8** | PDP 38 imps / pos 16.6 / 0 clicks |

判讀（刻意保守）：
- 三詞全部 **pos ≤ 7.9 而 clicks = 0**，且 blog 排名**優於**主承接 PDP → 符合 prompt A 徑「近首頁零點擊」，且文章本身就在 prompt 的候選名單內。
- **不**由此推論「內容弱」：0 點擊同樣可以由 SERP 版面／AI 摘要／標題承諾錯位造成；queue policy 亦要求「Page-1 zero-click 需 SERP＋snippet 診斷才可 bounded FIX」，而本項目 `SERP_UNAVAILABLE`。故本輪**不**改 title/meta（見 §7-③），只做與 CTR 無關但可驗證的部分：資產完整度 + 結構缺陷 + 真值口徑。
- 選這篇而非 others 的可比證據：同視窗 blog 高展示低點擊者尚有 poster-printing-guide（100/0 @30.2）、book-buying-guide（123/0 @36.3）、sticker-guide（97/0 @49.1）——三者位置皆 30+（深位），只有本篇在**首頁邊緣**，FIX 的邊際價值最高。

## 2. 真值核對（寫入前，逐項對 products.ts）

`产品 PK-003 / slug: food-boxes`（L2985-3035）：`minQuantity: 100`、`price_range: 'HK$2.5-18/個'`、`basePrice: 2.5`、`specs.material: '350g 食品級白卡／400g 灰底白板；PE 淋膜或 PLA 內層'`、`specs.size: '完全訂製，常見 15×10×5cm 至 25×20×8cm'`、`finishing: '燙金／燙銀、窗口（PET）、局部 UV、覆膜'`、`features: 【免費刀模】天地蓋、書型盒、折疊插口盒結構設計`。

寫入紀律：
- 新表所有數字**只**取自上述欄位；文中既有口徑（3-5 工作天、1 小時打稿、滿 HK$500 順豐、DHL 2-4 天、加急 20%）**沿用不改**，未新增任何數字。
- 原稿「自訂尺寸／異形切割 500 個起」**未**在 products.ts 找到對應欄位（僅在 blog-data 其他篇重複出現）→ 新表**不複述**該數字，改寫「超出範圍或異形結構要先開刀模，開模前出刀模線同白樣（開模時間另計）」。
- 認證類一律條件化（CT-20261113-D1-D6 D6），本輪再清 3 處殘留（§3.3）。

## 3. 交付內容

### 3.1 新增一手資產（4 件，全部可被 AI/採購直接引用）
1. **盒型 × 結構 × 刀模 × 用途表**（7 結構）：天地蓋／插口式彩盒／折疊插口盒（三者標「免費刀模」）／自鎖底／抽屜盒·書型盒／窗貼盒／異形；補紙材口徑句（350g 白卡、400g 灰底白板、PE／PLA 內層、燙金·PET 窗·局部 UV·覆膜）。
2. **8 項印前檢查表**：出血 3mm／CMYK／300 DPI／字體外框／刀模線獨立圖層／食品接觸面不直接印／裡印鏡像／條碼靜區與對比 —— 每項列「常見錯法 → 出事後果」。原稿只有一句「300 DPI、CMYK、3mm 出血、字體外框化」。
3. **QC 五關 + 返工原因表**：檔案預檢 → 數碼打稿（1 小時內）→ 結構白樣／刀模樣 → 首件確認 → 批量抽檢；再配 5 條返工原因（裁切走位／色差／內側沾污遷移／摺位爆色爆膜／窗片起泡）各列成因與預防。
4. **生產同運輸分段表**：段 1 檔案確認（= 交期起算點）／段 2 生產 3-5 工作天／段 3 本地順豐 1-2 天（滿 HK$500 免運）／段 4 跨境 DHL 2-4 天（海運另議）—— 明確寫「3-5 個工作天 ≠ 3-5 日到手」。

### 3.2 修復（3 類）
- **H2 承諾錯位**：原「食品包裝盒型點揀？**8 檔標準尺寸**同結構重點」→ 正文只列 5 種盒型、**零個尺寸**。改為「食品包裝盒型同尺寸點揀？標準盒型、常用尺寸同起訂量一覽」並補真尺寸範圍（15×10×5–25×20×8cm）。這是 AEO 層面的硬傷：標題承諾、正文不兑現。
- **HTML 結構缺陷**：原稿開頭有一個孤兒 `</section>`（無對應開頭）、尾部有一個從未閉合的 `<section>`。修法：GEO 事實卡補上 `<section>` 開合（正好符合 12 段「段8 GEO 知識原子段需獨立 section」），尾部容器 section 改 `div` 並補閉合。核驗：`section 1/1`、`div 7/7`、p/ul/li/table/tr/td/th/h2/h3/details 全平衡。
- **E-E-A-T 缺件**：補真實 LinkedIn（`https://linkedin.com/company/zprintpro`，取自 `OrganizationSchema.tsx` sameAs，非臆造）→ 段7 由 FAIL 轉 PASS。

### 3.3 認證口徑殘留（CT-20261113 D6 續清，本篇 3 處）
- 「指定品項 FSC 認證紙選項**＋國際質量認證＋FDA 級食品接觸材質**」→ 「…、**按國際質量管理體系執行的品質管控**，以及**可按訂單確認的**食品接觸材質」
- FAQ Q2「智印港**可一站式提供**對應檢測報告」→ 「**可按訂單確認**對應的檢測文件」
- 行業段「FDA／EU **雙認證材質**＋可變 QR Code」→ 「**符合 FDA／EU 要求而可按訂單確認的**材質＋可變 QR Code」

### 3.4 編輯方式（可審計）
13 次**定錨式**字串替換（每次斷言 anchor 出現次數 = 1，否則 throw），全程 `JSON.parse` → 改 → `JSON.stringify(obj,null,' ')` 回寫（已先驗證該縮排可 byte-identical 還原原檔，實測 diff 只有目標欄位）。**無整檔重排、無格式化、無編碼轉換**。

## 4. 門禁結果（含被攔兩次，如實登記）

| # | 門 | 結果 | 證據 |
|---|---|---|---|
| 1 | 12 段骨架（zh-hk 本篇） | 10 PASS / **1 FAIL（段6）** / 1 SKIP（段12 需 --online） | 改前 2 FAIL（段6/段7）→ 改後段7 PASS、段6 仍 FAIL |
| 2 | 近重複（char 4-gram Jaccard vs 其餘 100 篇） | PASS | max 0.0836（calendar-printing-guide），門檻 0.35 |
| 3 | 內鏈斷言 | PASS | 15 條 `/zh-hk/` 唯一連結（blog 6 / product 5 / category 2 + 靜態 2），unresolved 0 |
| 4 | JSON / slug / 結構 | PASS | `JSON.parse` ok；slug key 相符；posts 101；tag 全平衡 |
| 5 | FAQ 預檢 | PASS 8 / FAIL 0 | `.hermes/_probe-pb/precheck-faq-format.mjs`（本輪未改 FAQ 文本，屬回歸確認） |
| 6 | `tsc --noEmit` | PASS（exit 0） | 背景作業 pwsh-f2b0b8016b614512 |
| 7 | `check-brand-mentions.mjs --strict` | PASS | A 類 0 命中（掃 376 檔） |
| 8 | `gsc-leak-guard` | PASS（exit 0） | 首兩輪 **被攔**，見 §4.2 |
| 9 | `check-encoding` | PASS | 6 staged 檔全 UTF-8 LF |

### 4.1 未跑（如實聲明）
`blog-quality-12-rules-guard --online`（需部署後 curl）、`verify-deploy`、線上探針 —— 因本輪未 push（§6）。

### 4.2 兩次硬攔與修法（門童確實在運作）
1. 第一次：`🔴 HARD src/data/blog-data/zh-hk.json:115 命中「008 案例庫」`——我把內部案例庫編號寫進客戶可見內容，撞 §0.23.1。改為客戶向措辭。
2. 第二次：同位置 `命中「待校準」`——`gsc-leak-guard` 把「待校準／待校准／待 008」列為內部黑話（L77）。再次改寫。

### 4.3 段6 的真實狀態：兩道門禁互斥（需 K3 裁決，不自主放行）
- 12 段門（段6）**唯一**的「無案例」合格出路是 `pending` 正則：`待 008｜待校準｜待校准｜to be calibrated`（guard L217）；
- `gsc-leak-guard` L77 明令 `待校準｜待校准` 與「008」**不得**出現在客戶可見內容（紅線，K3 2026-09-17 拍板）。
- ⇒ 在拿到**真實** 008 案例（行業＋用量＋結果）之前，本篇段6 **不可能**同時滿足兩道門。依「衝突升級 K3、不自裁」與「不得編造數字」兩條，本輪選擇：保留可讀的「客戶委託情境」段（明寫「具體用量同結果數字以真實客戶檔案為準，核實後補充，唔以估算代替」），**接受段6 FAIL**，不為了讓門變綠而寫「待校準」或編數字。
- 建議 K3 二選一：(a) 給 1 個可公開的真實案例（行業＋用量＋結果），一次補齊段6 並解除本車道此類衝突；(b) 授權在 #16 加白名單短語（例如「案例數據以真實檔案為準」）作為段6 的等價標記。

## 5. 併發 / 鎖 / 跨車道避讓

### 5.1 寫入前雙條件（§0.35.7）
- 條件①：`git status --porcelain -- src/` 12:39 時 3 個 `M`、無 `MM`、無 staged 刪除 → 滿足。
- 條件②：peer 最後 src 寫入 2026-11-28 18:22（>15h）→ 滿足。
- `lane.lock`：**無鎖**（12:39 查，`.hermes/locks/` 空）。
- `SESSION_LOCK.md`：頂部為 11-28 16:4x **已釋放**；本會話於 12:41 追加「持有中」條目（意圖／範圍／TTL／釋放條件），收尾時改為已釋放（§5.4）。

### 5.2 但條件②在寫入過程中失效（重要，如實登記）
12:42 完成寫入後即刻掃描發現 peer 正在活動：`src/app/[locale]/layout.tsx`（12:40:59）、`ProductPageV9.tsx`（12:40:58）、`GalleryV9.tsx`（12:40:56）、`src/data/sku-seo-data.ts`（12:41:36）。
- 同一份 `zh-hk.json` 亦被 peer 動過：`trade-show-banner-printing-guide` 一句「100 套起印」→「起訂量以報價確認」（本輪 commit 前的 diff 可見，非我產生）。
- 影響評估：我的 13 次替換全部定錨在**另一篇文章**的 content 內，peer 的改動位在 `trade-show-banner-printing-guide`，兩者不重疊；寫入採用「讀最新檔→改→即寫」，peer 的該行**完整保留**（已逐篇 diff 比對：只有 food-packaging 與 trade-show 兩篇變動，其餘 99 篇 byte-identical）。
- 未發生破壞，但這正是 §0.35.7 條件②要防的場景：**雙條件在寫入前成立、寫入中失效**。建議：人手會話長寫入應在寫前後各掃一次 mtime。

### 5.3 ⚠️ `7ae8271d` 誤捆 peer 檔案（需人工/peer 確認）
peer 在我 `git add` 前已把 4 檔 stage 進 index，我的 commit 因此一併帶走：
`src/app/[locale]/layout.tsx`、`.../v9/GalleryV9.tsx`、`.../v9/ProductPageV9.tsx`、`src/data/sku-seo-data.ts`、`.hermes/logs/2026-11-29-p0-reconcile-ledger.md`。
- 我**沒有**做 `reset`/`amend` 去拆：peer 正在活動，改寫本地歷史的併發風險高於誤捆本身，且內容無一丟失。
- 後果與處置：這 4 檔不是本輪產物、我未審其正確性 ⇒ **push 前必須由 peer 或人確認**（這是我本輪不 push 的主因之一，§6）。

### 5.4 收尾
`SESSION_LOCK.md` 本會話條目已改「✅ 已釋放（2026-11-29 13:0x）」，寫明交付 commit 與未推狀態。

## 6. 為何不 push（生產部署）

| 檢查 | 事實 | 判定 |
|---|---|---|
| §0.25 30 min 硬下限 | 上次 push `be599117` 12:12，本輪 12:5x | 間隔足夠（可推） |
| §0.25.9 攢批 | ≥1 src 內容交付 + 2 非 docs 檔 | 達標（可推） |
| **但** commit 內含 peer 4 檔未審 | §5.3 | **阻斷**：push 會把 peer 未經我審的 v9 組件改動一起上生產 |
| 併發 | peer 仍在活動 | 不宜搶推 |

⇒ 本輪**只提交本地**。`production_deploy` 不聲稱、`online_verify` 未執行、飛輪帳本不回寫（缺 deploy + verify，按 §7.4 不得進學習）。推動作業留給 peer 收尾後的下一個 ≥30 min 窗口，或由 peer 自行 push。

## 7. 欠賬（下一輪的唯一依據）

1. **部署 + 線上核驗**：push 後 `verify-deploy` → curl `/zh-hk/blog/food-packaging-printing-guide/`，核 8 張表渲染、舊標題「8 檔標準尺寸」歸零、`FAQPage` 生成區存在、`LinkedIn` 錨可點。
2. **段6 真實案例**：見 §4.3，等 K3 二選一。
3. **title/meta（未動，正確地未動）**：`title`「食品包裝印刷完全指南：材質、**安全認證**與設計實務」（46 半角當量，未達 50-57 目標區）＋ `description`「**食品安全認證**到設計實務」—— 既涉 CTR 亦涉認證口徑，須走 title 批（`title-v5-guard` + 凍結槽），且可能與 weekly-meta 撞同一欄位，本輪不搶。
4. **en / ja 同篇**：en 7 段 FAIL（首段 712 字、問句 H2 0/10、無 GEO 原子、內鏈 6<10…）、ja 5 段 FAIL。屬**另一 bounded 任務**：需按各自語言重寫而非翻譯 zh 版（prompt 質量門 3 的「不得三語同構機翻」）。建議列入 queue 為獨立 cluster。
5. **複測窗**：`recheck_after 2026-12-13`；需 GSC 新檔到位（`flywheel.data_supply.status` 仍寫 `BROKEN_DAY6`，但 11-28 三檔 xlsx + 11-26 query×page 已實際存在 → 帳本狀態欄已過期，建議 k3-review 校正，否則每次複測都會被誤判 BLOCKED）。
6. **`data_supply` 狀態與事實不符**：帳本 `latest_xlsx=2026-11-07`，實際 `GSC数据/` 已有 11-28 三檔。此為測量基礎設施層的陳舊欄位，影響所有車道的複測判據（本次以檔案事實優先，未依帳本欄位判 BLOCKED）。

## 8. SOP-10 5 問

| # | 問 | 答 |
|---|---|---|
| 1 | 架構差異？ | 先查 blog-data 實際結構（slug→物件、indent=`' '`）與 page.tsx 渲染路徑，再定編輯法；未假設 MDX/其他格式 |
| 2 | 約束適用範圍？ | 查 CT-20261113-D1-D6 D6 原文（A 刪/B 條件化/C 留）＋ §0.23.1 GSC 紅線；未把「紅線」擴大成「不動 blog」 |
| 3 | 原數據/拍板來源？ | 全部價格/MOQ/材質/尺寸 = products.ts PK-003 欄位；認證 = D6；LinkedIn = OrganizationSchema sameAs。無新增無源數字 |
| 4 | 字段值策略？ | 未觸 certNo/validUntil/issuer；未留聯繫方式變更 |
| 5 | Markdown 渲染？ | 未新增 `[text](url)` 語法，全部沿用既有 HTML `<a>`；未動 parseInlineLinks 路徑 |

## 9. 數據來源

```
数据来源:
- GSC数据/gsc-query-page-28d-freshest-api-2026-11-26.csv（query×page, 28d 2026-10-30..2026-11-26）
  食品包裝印刷 · 132 imps · pos 7.9 · 0 clicks（blog）／136 imps · pos 14.5（PDP）
  食品印刷     ·  89 imps · pos 5.9 · 0 clicks（blog）
  包裝食品 裡印 ·  37 imps · pos 3.8 · 0 clicks（blog）
- src/data/products.ts L2985-3035（PK-003 food-boxes：MOQ 100 / HK$2.5-18 / 350g 白卡·400g 灰底白板 / 15×10×5–25×20×8cm / 免費刀模三結構）
- src/components/insights/HKPrintInquiryIndex/OrganizationSchema.tsx L40（linkedin.com/company/zprintpro）
- .hermes/cron-prompts/blog-money-keyword-queue.json（8 項全 remeasure，selection_policy）
- .hermes/logs/run-context-ZP-blog-deepfix.json（preflight ok / retry_queue 空）
- .hermes/logs/lane-status.json @2026-11-29 12:35
- .hermes/logs/flywheel-learning-ledger.json（data_supply=BROKEN_DAY6，與檔案事實不符，見 §7-6）
- 本機 gate 輸出：blog-quality-12-rules-guard / check-content-guard / gsc-leak-guard / check-brand-mentions --strict / check-encoding / tsc --noEmit（2026-11-29 12:5x）
```

校准声明：本輪**未**產生任何新 GSC 排名/點擊結論；上表 imps/pos 為 11-26 匯出的 28d 視窗讀數，屬 baseline，不是改後效果。`12,631 → 18,475 字元`、`8 張表`、`15 條內鏈`、`Jaccard 0.0836` 皆為本機 gate 實測，非估算。

## 10. 撤回聲明

無。本輪未撤回任何既有報告；未改寫 11-28 報告之結論。
