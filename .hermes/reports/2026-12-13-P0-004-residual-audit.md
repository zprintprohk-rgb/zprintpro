# ZP-20261213-P0-004 — 紙袋舊 MOQ 殘量復算 + allowlist 驗證（只讀審計）

- 生成時間：2026-12-13 08:23 (+08:00)｜倉庫 `F:/zprintpro-nextjs`｜分支 `main`｜起始 HEAD `5fc3cba6`
- 範圍：只讀。零 `src/` 寫入、零商業真值改動、除兩份報告外零寫入、無 git 動作（僅起始一次 `rev-parse`/`log` 讀 HEAD）。
- 不提出任何新 MOQ / 新價格；所有條目只標註「被 D2 阻斷」。

## 0. 結論

1. **12-12 車道「8 個殘量（zh-hk 5 / en 2 / ja 3）」不可復現**：該寫法自身算術不一致（5+2+3=10≠8）；全量復算為 **zh-hk 10 / en 38 / ja 16 = 64 處**（另 3 處邊界項）。差異來自口徑（12-12 只覆蓋單篇文章的 CTA 級字串），非內容消失。
2. 殘量分佈：`products-content.ts` 12、`sku-seo-data.ts` 9、`product-faqs.ts` 2、`category-seo-content.ts` 1、`blog-data/*.json` 31、兩個分類組件 9。
3. `products.ts` 紙袋 6 個 SKU 全為 **10**（L1371/1372/1564/1659 等），是 D2 的現行真值；0 處紙袋 MOQ-100 → 衝突全部落在內容層。
4. 線上 6 頁全部 HTTP 200、INVALID_RESPONSE = **0**；線上實見 11 處 100-MOQ（en 產品頁 7、zh-hk 分類頁 2、ja 分類頁 2）。
5. allowlist 三路徑 **今日全部 SELECTED**（`lane-git-commit.py` L61-63，精確路徑匹配），但該檔在本次審計中途 08:21:04 被 P0-006 重寫；08:20:40 的舊版（449 行、19 條）確實缺這三條 → 12-12 指控為「已過期」而非「錯」。
6. 分類組件缺口與殘量直接相關：`CategoryIndustries.tsx` 的紙袋產業卡就是 zh-hk/ja 線上「100 個起 / 100枚から」的來源，該檔此前不在白名單 → lane 無法提交修復。

## 1. 計數口徑（可復現）

**1 item = 1 處顧客可見字串，其中「紙袋類產品」（牛皮/白卡/禮品/環保/手挽/大號紙袋、紙袋、クラフト紙袋、ギフトバッグ）是被陳述的主語，且 MOQ 下界為 100**（含範圍 `100-500`、標題、CTA、表格 MOQ 欄）。

明確排除（皆已逐條判讀，非自動放行）：`100%`、`100g/100gsm`、`100 國家/countries`、`100 swatches`、純價格分欄標籤（`100 張`/`100 pcs` 價格欄）、比較句（`cheaper than 100-piece runs`）、試單建議（`100-piece test`）、100 屬於非紙袋產品（信封/利是封/盒/海報）。

## 2. 雙方法復算（AGENTS.md §0.23.2）

| 方法 | 機制 | 總數 | 分locale |
|---|---|---|---|
| A | grep 工具逐檔取行 + read 判讀（`src/data/*.ts`）；blog JSON 因每篇 content 是單行巨型字串，改用「全量 100 傾印 + 逐段判讀」 | 64 | 10 / 38 / 16 |
| B | Node 距離掃描：句/行內 `100` 與 MOQ 詞距離 ≤80 字元且同行/同句有紙袋詞；另以 `(?<![\d,.])100(?![\d,.%])` 邊界規則二次掃 | 64 | 10 / 38 / 16 |

- **agree = true**（最終一致）。但 B 的**原始候選只有 48**：句子切分器把 HTML 表格格切開，紙袋名與 `100-500` 落在不同片段，漏掉 16 處表格/標題/CTA。此為**測量口徑錯誤**（§0.23.2 閘門 1），不是內容差異；改用「表格列/標題可感知」重讀後兩法收斂於 64。
- 零命中檔（非「零需求」，而是該檔確實無紙袋 MOQ-100）：`products.ts`、`products-content.ts`(zh-hk)、`sku-seo-data.ts`(zh-hk+ja 紙袋區塊 L314-529)、`product-faqs.ts`(zh-hk+ja)、`category-seo-content.ts`(paper-bags 段 L3599-3940 三語)。

## 3. 逐項映射（64 項，owner 縮寫：UI=分類組件 / SKU=SKU 數據 / CAT=品類內容 / CT=blog 內容）

| locale | file:line | 原文（節錄） | owner | 阻斷 |
|---|---|---|---|---|
| zh-hk | CategoryIndustries.tsx:180 / :198 | `100 個起 · FSC 認證` / `100 個起 · 多色可選` | UI | D2 |
| zh-hk | CategoryPillarContent.tsx:139 | `100 張起印・無開版費`（非 sticker 分類一律渲染） | UI | D2 |
| zh-hk | blog-data/zh-hk.json:124 ×4 | H2`100 個起`＋2 列 `起訂量 100-500`＋`100 張起印牛皮紙購物袋`＋`100 張起印`CTA | CT | D2 |
| zh-hk | blog-data/zh-hk.json:690 ×2 | `24 個 SKU 起印量係 100——紙袋…` / `起訂量 100 時每個 HK$3–8` | CT | D2 |
| en | CategoryIndustries.tsx:181 / :199 | `From 100 · FSC-certified` / `From 100 · multiple colors` | UI | D2 |
| en | CategoryPillarContent.tsx:139 | `From 100 pcs · No setup fees` | UI | D2 |
| en | products-content.ts:2985,3035,3309,3359,3574,3624,3815,3865,4056 | `100-bag MOQ …`（kraft 2／gift 2／eco 2／handle 2／large 1） | SKU | D2 |
| en | sku-seo-data.ts:333,369,405,477,513 | `Pricing is transparent: 100-piece minimum` | SKU | D2 |
| en | sku-seo-data.ts:402,474,510 | `100-MOQ ... | Free Design | 10 MOQ`（同一字串自相矛盾） | SKU | D2 |
| en | sku-seo-data.ts:441 | `100-piece minimum from US$1.84 per bag`（title/desc 仍 10 MOQ） | SKU | D2 |
| en | product-faqs.ts:479 / :1627 | `from 100 units minimum` / `Gift bags start at 100 MOQ` | CAT | D2 |
| en | category-seo-content.ts:283 | `kraft paper bags 100 pcs … white card bags 100 pcs … gift bags 100 pcs` | CAT | D2 |
| en | blog-data/en.json:104 ×7 | `No Minimum / 100 MOQ`、`start at 100 pieces`、2 列 `100-500`、`US$1.84/pc at 100-piece MOQ`、`order 100-piece MOQ`、CTA`100-piece MOQ` | CT | D2 |
| en | blog-data/en.json:281 ×2 / :487 / :541 ×2 / :623 / :672 | `gift bags at 100 MOQ`×2、`paper bags with 100-MOQ`、`Paper bags 100 MOQ`×2、`PB-003 Gift Bag … 100 MOQ`、`24 SKUs use a 100-piece minimum` | CT | D2 |
| ja | CategoryIndustries.tsx:182 / :200 | `100枚から・FSC認証` / `100枚から・マルチカラー` | UI | D2 |
| ja | CategoryPillarContent.tsx:139 | `100枚から・版代ゼロ` | UI | D2 |
| ja | products-content.ts:3643,3884,4125 | `100 枚からご注文可能 …`（eco／handle／large） | SKU | D2 |
| ja | blog-data/ja.json:112 ×4 | 2 列 `100-500`、`100 枚 MOQ クラフト手提げ袋`、CTA`100 枚 MOQ` | CT | D2 |
| ja | blog-data/ja.json:281 ×2 / :498 / :624 / :673 ×2 | `ギフトバッグを 100 個から`×2、`引出物袋 100 枚から`、`PB-003 ギフトバッグ … 100 個〜`、`最小ロット 100 個`、`ともに MOQ 100` | CT | D2 |

**邊界項 3 條（不計入 64，計入則 zh-hk 11 / en 40 / ja 16）**：`category-seo-content.ts:198`（zh-hk，食品包裝 FAQ，主語是「紙質食品包裝」）、`:305`（en 同題）、`product-faqs.ts:339`（en 同題；zh-hk:338 已改「起印量按盒型而定」、ja:340 已是 10 個）。三者均為 D2 阻斷。

## 4. 線上核查（6 URL，全部 HTTP 200，INVALID_RESPONSE = 0）

| URL | 結果 | 片段（≤120 字元） |
|---|---|---|
| `/zh-hk/category/paper-bags/` | FOUND ×2 | `服飾品牌購物袋 · 白卡/牛皮紙 … 100 個起 · FSC 認證`；`婚禮回禮袋 · 訂製設計 … 100 個起 · 多色可選` |
| `/en/category/paper-bags/` | 0 可見（**NOT_ZERO**） | 回傳文字在 `In`（Industries 段前）被截斷；源碼 CategoryIndustries.tsx:181/199 有 `From 100` |
| `/ja/category/paper-bags/` | FOUND ×2 | `アパレルブランドショッパー … 100枚から・FSC認証`；`ウェディングギフトバッグ … 100枚から・マルチカラー` |
| `/zh-hk/product/kraft-paper-bags/` | 0 可見 | 全頁 `10 個起`／`最低訂購量10個`／`MOQ 10`（`信封 100 張起`屬信封，排除） |
| `/en/product/kraft-paper-bags/` | FOUND ×7 | `100-bag MOQ`×3、`100-piece minimum`×2、`100 bags`（FAQ 最小量）、`from 100 units minimum`；同頁 title 仍 `10 MOQ` → 同頁自相矛盾 |
| `/ja/product/kraft-paper-bags/` | 0 可見 | 全頁 `10 個から`／`最小注文数10個`；`100 個・100 枚以上のご注文で全国配送`＝免運門檻，非 MOQ |

## 5. allowlist 三路徑判定（`scripts/lane-git-commit.py`）

| 組件 | 真實路徑 | 今日判定 |
|---|---|---|
| CategoryIndustries | `src/components/category/CategoryIndustries.tsx` | **SELECTED**（L61 精確條目） |
| CategoryPillarContent | `src/components/CategoryPillarContent.tsx`（**不在 category/ 下**） | **SELECTED**（L62） |
| QuoteCalculator | `src/components/quote/QuoteCalculator.tsx` | **SELECTED**（L63） |

- 現行匹配規則（L102-114）：**以 `/` 結尾的條目才是目錄前綴，其餘為精確全路徑**；`startswith(file_entry)` 已在 2026-12-13 硬化移除。自測 positives L124-126 即這三條；negatives L128-137 驗證 `.bak`/`Extra.tsx`/`Legacy.tsx` 不會被前綴帶入（實測 `CategoryIndustries.tsx.bak => NOT_SELECTED`）。
- 時間線：本次審計 08:20:40 首讀為 449 行、19 條白名單、三條皆無 → 12-12 指控當時成立；08:21:04 該檔被 P0-006 重寫為 22 條 → 判定翻轉為「已覆蓋」。**結論具時效性，以 08:23 版本為準。**

## 6. 四條背景聲明覆核

| 聲明 | 覆核 |
|---|---|
| 紙袋殘量 8 個（5/2/3） | ❌ 不可復現：算術自相矛盾，全量復算 64（10/38/16） |
| en 目錄文章 5 條內部編輯連結 | ✅ 成立：`catalog-printing-china-supplier-guide`，`/en/blog/` 連結 5 條（catalog-printing-guide／paper-materials／print-specifications-reference-guide-2026／design-file-specs／photo-book-printing-guide），全 `/en/` 連結 12 |
| allowlist 缺三組件 | ⏳ 曾成立（08:20 前），08:21 起已被 P0-006 覆蓋 → 今日 SELECTED |
| D1／D2／D3 仍開 | ✅ 本審計 64 條全部由 **D2**（紙袋 MOQ 10 vs 100）阻斷；D1（海報三價）、D3（ja 無源頭主張）不在本次掃描面，未動 |

## 7. 數據來源

- 檔案：`src/data/products.ts`（L134/1371/1372/1564/1659）· `src/data/products-content.ts` · `src/data/sku-seo-data.ts` · `src/data/product-faqs.ts` · `src/data/category-seo-content.ts` · `src/data/blog-data/{zh-hk,en,ja}.json` · `src/components/category/CategoryIndustries.tsx` · `src/components/CategoryPillarContent.tsx`（→ `src/app/[locale]/category/[slug]/page.tsx:494` 渲染） · `src/components/quote/QuoteCalculator.tsx` · `scripts/lane-git-commit.py`（mtime 2026-12-13 08:21:04，24649 B）
- URL：`https://zprintpro.com/{zh-hk,en,ja}/category/paper-bags/` · `https://zprintpro.com/{zh-hk,en,ja}/product/kraft-paper-bags/`（全部 HTTP 200，2026-12-13 08:2x，單次抓取；en 分類頁回傳被截斷）
- 指令（可重跑）：
  1. `node -e` 句級掃描：`BAG ∧ PH` 且距離 ≤80（PH = `100-piece minimum|100 MOQ|100-MOQ|100 個起|100 枚から|MOQ…100`），並用 `(?<![\d,.])100(?![\d,.%])` 排除 `100%`/`1000`
  2. `node -e` 逐行掃描 `products.ts`/`products-content.ts`/`category-seo-content.ts`/`product-faqs.ts`/`sku-seo-data.ts`，輸出 `file:line + ±55 字元`，再人工判讀紙袋主語
  3. `node -e` 解析 `ALLOWED_PATHS` 並以「目錄前綴 / 精確路徑」規則測 `CategoryIndustries.tsx`、`CategoryPillarContent.tsx`、`QuoteCalculator.tsx`、`.bak` 四例（結果 SELECTED/SELECTED/SELECTED/NOT_SELECTED）
  4. `node -e` 計 `catalog-printing-china-supplier-guide` 的 `href="/en/blog/` 出現次數（=5）
  5. grep 工具：`ALLOWED_PATHS|startswith`、`100 個起|100 pcs MOQ|MOQ 100`、`紙袋|paper bag|クラフト紙袋`、`CategoryPillarContent`
- 數據來源行（AGENTS.md §0.23）：以上檔案行號與 node 指令輸出；線上數字為 2026-12-13 單次抓取，非 GSC 後台數據。
