# 2026-12-22 · P2-1 下一批（P2-1b）· zh 海報族單一主承接 + hub 價格階梯 + 對比表真值複核

> 基準：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` §5 P2-1（「单一主承接 + 规格对比表 + 价格梯度 + FAQPage + hub-spoke 内链——整页竞争力，不是写满标题」）
> 前置：`重要文件/2026-12-22-p2-1-zh-bigword-hub-evidence-hygiene-execution.md` §5（下一批 ①②③）

---

## 1. 结论先行

| 项 | 结果 |
|---|---|
| Commit | `1f75458`（fix(hubs): P2-1b zh poster-family single-main-receiver + hub price ladder + comparison truth；6 文件 +126/−18） |
| Push | ✅ `546f8ef..a8d253c`（13:11:18Z）→ `a8d253c..690946f`（13:21:44Z）→ `690946f0..0dbdb735`（2026-12-23 04:26Z，从 F 盘 safe-push）main → main |
| 类型检查 | `node node_modules/typescript/bin/tsc --noEmit` exit 0 |
| 门童 | pre-commit 0 red（🔴0 / 🟠 shadow / 🟡 shadow）；blog-data-integrity 3 JSON PASS；title-v5 HARD=0（既有 WARN 4） |
| 线上 | ✅ CF Pages `0dbdb735` success（2026-12-23 04:28:26Z）；最終探針 **6/6 PASS**（posters/stickers/flyers 價格階梯、stickers 對比表、retail 博客真值、錨文本歸一、posters 對比表真值全 PASS） |

**数据来源**:
- `.hermes/logs/commercial-truth-decisions-2026-11-13.json` — **CT-D1**（posters：DELETE unsourced statistics and weathering-life guarantees）· **CT-D2**（stickers_and_flyers：competitor/unverified claims 复核；flyer_turnaround CONDITIONAL）
- `src/data/products.ts` — a2-posters `minQuantity=10`；a1-posters `minQuantity=1`；posters SKUs（a2/a1/outdoor/display/art/adhesive；无 A3/A0 独立 SKU）
- `src/lib/price-data.generated.ts`（`PRICE_TABLE_MAP`，由 `src/data/price-tables/*.json` 生成）— a2-posters `configs[0]` 10/20/50/100/200/300 张合计 HK$160/230/450/561/608/656；a1-posters `configs[0]` 1/3/5/7/10/20/50/100/200 张合计 HK$45/116/167/213/290/580/1450/2900/5800；a5-flyers `configs[0]` 10→5000 张合计 HK$80…686
- `docs/assets/2026-12-20/zh-hk-money-keyword-page-map.csv` — 海報族 12-20 展示/承接拆分（a2-posters 127 / poster-printing-guide 104 / retail-shop-poster 87 / category/posters 83）
- 校准状态：源码已校准（commit `1f75458`）；线上探针待 CF build 后复核

---

## 2. 改了什么

### 2.1 ② 三 hub 價格階梯模組（海報／貼紙／傳單）

新增 `src/app/[locale]/category/[slug]/v9/HubPriceLadder.tsx`，并在 `CategoryPageV9.tsx` 的 FAQ 之前以 `locale === 'zh-hk'` 門控掛載（不影響 en/ja；不影響其他品類）：

- 資料源：`PRICE_TABLE_MAP`（server-safe 生成的 `price-data.generated.ts`），只取**指定 SKU + 指定 config（defaultConfigIndex）**的 tiers；
- 海報 hub：`a2-posters`（A2 · 銅版紙 · 157g · 單面）+ `a1-posters`（A1 · PP/環保海報 Yupo · 單面 · 噴繪成品）；
- 傳單 hub：`a5-flyers`（A5 210×148mm 157g 啞粉紙 雙面彩色）；
- 每行顯示「數量 / 總價（HK$）/ 平均每件（總價 ÷ 數量）」；底部註明「最終價格、交期及急件安排以即時報價確認為準」，且列明其他尺寸/材質按各 SKU 規格即時報價；
- **貼紙 hub（後續補齊）**：`waterproof-stickers` config 0（105×148 數碼標籤 · HP Indigo 6K），與線上 PDP `/zh-hk/product/waterproof-stickers/`「Price Ladder」同一價表、同一配置口徑（10 張 HK$7.10/張 → 1,000 張 HK$0.42/張，整批 HK$419）；階梯下方註明「上表為指定配置（105×148 數碼標籤）之參考階梯價；其他尺寸／材質／異形按各 SKU 即時報價」。不與其他尺寸價格混算（CT-D2 sheet_vs_piece_units）。
- **未加 a4-flyers**：其 tiers 在 300 張=HK$712 > 500 張=HK$522（非單調），屬價表數據疑點，跳過不展示（已記錄待查）。

### 2.2 ① 海報族「單一主承接」：錨文本歸一（不改 canonical）

- 目標主承接 = `/zh-hk/category/posters/`（12-20 GSC：海報印刷 508 imps 分散 a2-posters PDP 127@33.5 / poster-printing-guide 104@38.0 / retail-shop 87@48.3 / category/posters 83@52.5）。
- 錨文本由非精確詞改為**精確錢詞「海報印刷」**：
  - `poster-printing-guide`、`poster-size-guide`、`poster-printing-price-guide`：`>海報印刷類目</a>` → `>海報印刷</a>`；
  - `sku-seo-data.ts` a2-posters / a1-posters body：`[海報印刷類目](/zh-hk/category/posters/)` → `[海報印刷](/zh-hk/category/posters/)`（body 為 TS 權威域，直接改）；
  - `retail-shop-poster-printing-guide`：原本兩個指向 category/posters 的弱錨文本「精品店海報印刷」「訂製海報 SKU」→ 合併/改為上下文精確錨「海報印刷」。
- 其他順帶同詞替換：`design-file-specs` / `rush-printing-hk-guide` / `folded-leaflet-printing-guide` 內同類 `海報印刷類目` 錨文本（同一替換，全 zh-hk 0 殘留）。
- **未改**：canonical（`product-seo.ts` a2-posters canonical 維持 `/zh-hk/category/posters/`）、URL、title/H1、其他 locale。

### 2.2b 同族真值：posters hub 材質對比表對齊 SKU 真值（`031e73d`）

對照 `products.ts` truth（CT-D1 `legacy_bulk_prices`：只保留 SKU+規格+數量綁定價）：

| 位置 | 修前 | 修後 |
|---|---|---|
| 第 1 行材質 | 銅版紙海報（128g） | 銅版紙海報（157g）（a2-posters 規格為 157g 銅版紙） |
| 第 2 行 PP 合成紙 | A2 約 HK$12-18/張；1 張起印，10 張起批量優惠 | 合成紙／PP 海報；A2 HK$16 起/張（按稿面規格報價）；1 張起印（按尺寸及材質報價）（對齊 outdoor-posters HK$16-55/張） |
| 第 3 行 PVC 440g | A2 約 HK$20-35/張 | PVC／PET 戶外海報；A2 HK$16 起/張（視材質及稿面報價） |

### 2.3 ③ 對比表競品無源數字複核（stickers）

`category-conversion-blocks.ts` stickers zh-hk comparisonTable：

| 行 | 修前 | 修後 |
|---|---|---|
| 最少起印量 | 網上自助平台 `500-1000 張起` / 實體印刷店 `1000 張以上` | `起印門檻較高（視平台而定）` / `起印門檻視店舖而定` |
| 交貨時間 | 網上平台 `5-7 個工作天` / 實體 `3-5 個工作天` / 智印港 `常規 2-3 天出貨` | `交期以平台排期為準` / `交期以店舖排期為準` / `常規 2-3 天（以報價確認為準）` |
| 材質選擇 | 網上平台 `基本 2-3 款` / 實體 `款式有限` / 智印港 `9 款以上（…）` | `標準化材質選項（視平台而定）` / `材質選項視店舖而定` / `多款材質（PVC/透明/啞銀/燙金/UV 等，以現有 SKU 為準）` |

保留 note「以上為市場常見情況參考，實際視乎個別商戶而定」。

### 2.4 同族真值清理：retail-shop-poster-printing-guide zh-hk（87 imps 海報族承接頁）

在錨文本歸一的同時，清掉同頁經深掃確認的無源/矛盾聲明（`blog-data/zh-hk.json` + `blog-posts.ts` zh excerpt）：

| 類別 | 修前 | 修後 |
|---|---|---|
| 無源統計 | 「香港零售管理協會 2026 年數據顯示…三大視覺接觸點合計貢獻 42% 銷售轉化」 | 改為定性「店內海報同數位看板、社交平台視覺互相配合…」 |
| 無源設計比率 | 「IG 拍照分享率提升 3x」「掃碼轉化率比純文案高 8x」 | 改為定性用途描述 |
| 無源折扣/急件費 | 「200 張以上可享 8 折優惠」「急件 24 小時加 30% 費用」 | `大批量可按數量查階梯價，實際折扣以報價確認為準`；急件安排以報價確認為準 |
| MOQ 矛盾 | A2 `首批 50 張起`；A1 `首批 30 張起`；最低 `10 張起` | A2 `10 張起`；A1 `1 張起（噴繪成品）`；其他尺寸指向類目 |
| 幻影尺寸 | A3/A0 列為產品線；表列「A0 大背板」 | 移除 A0 row；尺寸章節收為 A2/A1 + 其他尺寸（藝術/背膠 A4 至 A0）見 category/posters；商業模式表 A0→「大型背板」 |
| 無源單價 | 光粉 HK$3-8 / 啞粉 HK$5-15 / 相紙 HK$10-25 / PP HK$8-20 / 帆布 HK$50-200 每張 | 改「實際單價按規格報價」 |
| 耐候年限 | 「可撐 2-3 個月檔期」 | `實際耐候期視材質、環境與保養而定（以報價確認為準）` |
| 交期 | 「3-5 個工作天快交付」「標準 3-5 個工作天」「順豐本地可同日取貨」 | 交期/急件/配送安排以報價確認為準 |

blog-posts.ts 的 zh-hk excerpt 同步改為新口徑（en/ja excerpt 未動，留待 P2-3 en / ja 批次）。

---

## 3. 未做/下列批

- **a4-flyers 階梯**：`300 張 HK$712 > 500 張 HK$522` 數據疑點，待查；本批只展示 a5。
- **en/ja 對應頁**：P2-1 範圍為 zh-hk；en/ja 留待後續 locale 批次。
- 其他 P2 項：P2-4 GEO 引用監控、P2-5 指紋輪換接入 monthly-matrix、P1-5 ja 12-27 復測門。
- 既有未決：CT-D1 `posters a1_offset=KEEP HK$20` 與引擎 45 衝突記錄仍待 K3 複核。

---

## 4. 驗證狀態

- 本地：`tsc --noEmit` exit 0；pre-commit 門童 0 red；blog-data JSON 嚴格校驗 3/3 PASS；encoding/繁體 PASS。
- 線上（最終）：`0dbdb735` CF success（04:28:26Z）；`verify-p21b-hubs-online-20261222.py` **6/6 PASS**（含 stickers 階梯、posters 對比表 `A2 HK$16 起/張（按稿面規格報價）` 在場、舊無源價 0 命中）；P2-5 頁腳探針 **3/3 PASS**。
- 追補 `6d0c169`：HubPriceLadder 新增 `stickers: waterproof-stickers`（與線上 PDP 同價表同配置）；本地 tsc exit 0；pre-commit 門童 0 red。


### 4.1 後續（13:25Z 驗證後）

- `690946f` CF success（13:25:26Z）；`verify-p21b`：stickers ladder / flyers ladder / stickers comparison / retail blog / anchor 全 PASS；posters ladder 的 HK$160/HK$5.61/HK$1,450 等 PASS，唯本輪新增「posters 對比表」斷言因 `031e73d` 未推而 3 項 FAIL。
- P2-5 頁腳探針同步 **3/3 PASS**（zh-hk / en / ja 均含 `ZP-OC-2612`、`ZP-OC-2610` 0 命中）。

### 4.2 最終驗收（2026-12-23 04:28Z）

- `0dbdb735`（F 盤推送，含 `031e73d` + docs）CF Pages success 04:28:26Z。
- P2-1b 線上探針 **6/6 PASS**；P2-5（指紋 ZP-OC-2612 三語頁腳）**3/3 PASS**。
- 驗收狀態：**✅ 已驗收**（P2-1 第一批 + follow-up 2 + P2-1b + 貼紙階梯 + posters 對比表；下一步待 K3 拍板項見 `重要文件/2026-12-22-k3-pending-decisions-pack.md`）。
