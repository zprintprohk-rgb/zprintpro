# P0-5 商业真值收口第一批：72h 拆分 / QuoteForm 声明 / cart 提示 / en small-batch / 品类与首页 chrome（2026-11-30）

> 依据：战略文件 §0（真实成交模型）+ §0.3 P0 顺序；K3 2026-11-30 三项裁决（72h 按品类拆、QuoteForm 无证据先撤、cart 保留并加提示）。
> 北极星不变：每周合格询盘数。本批只修**客户可见真值**，不承诺排名、不新增页面、不改价格表源头。
> 状态：已 push `c575d8d6`，CF Pages 部署完成，**线上 5/5 PASS**（见 §4.1）。

---

## 0. 一句话裁决

P0-4 把「点击 → 微转化 → 表单」接通后，P0-5 处理**客户第一眼看到的商业承诺**：全站 72h 不再无条件、QuoteForm 不再挂无证据的 15,000+/4.9★、cart 保留但说清「线上结算未开通」、en small-batch 同页价格与交期统一、sticker 品类与首页 chrome 的旧数字/双 locale/错字清掉。

---

## 1. K3 三项裁决的落地

### 1.1 全站 72h：按品类拆，保留「符合条件」表述

| 位置 | 改前 | 改后 |
|---|---|---|
| `layout.tsx` OG（三语） | 全球 72 小時交貨 / Global 72h Delivery / グローバル 72 時間配送 | 全球交付 · 交期以報價確認 / Global Delivery, Lead Time at Quote / グローバル配送・納期は見積もりで確認 |
| `seo.ts` 首页 description（zh/ja/en） | 72小時快速交貨 / 72-hour international delivery / 72時間国際配送 | 交期以報價確認 / lead time confirmed at quote / 納期は見積もりで確認 |
| `schema-extensions.ts` 工艺步骤（zh/ja/en） | 72 小時全球送達 / 72-hour delivery / 72時間 | 交期以報價確認 / lead time confirmed at quote / 納期は見積もりで確認 |
| `Footer.tsx` companyDesc（三语，全站每页） | 72小時全球交付 / delivered globally in 72 hours / 72時間でグローバル配送 | 交期以報價確認 / lead time confirmed at quote / 納期は見積もりで確認 |
| `GeoFooterText.tsx`（三语，全站每页） | 72 小時全球交付承諾 / 72-hour global delivery commitment / 72 時間グローバル配送 | 交期以報價確認 / lead time confirmed at quote / 配送納期は見積もりで確認 |
| `contact/page.tsx`（三语 trust + meta） | 72h 全球配送 / 72h global delivery / 72時間グローバル配送 | 全球配送 · 交期以報價確認 / Global delivery · lead time at quote / グローバル配送・納期は見積もりで確認 |
| `services/page.tsx`（meta/卡片/徽章/服务卡） | 72小時出貨 / 72h turnaround / 72時間出荷 | 「符合條件的品類最快 72 小時出貨」+ 交期以報價確認；不符合条件的品类不写 72h |
| 教科书正文（`products-content.ts` ×3 + `product-templates/textbooks.html`） | 72 小時全球交付 / 72-hour global delivery / 72 時間世界配送 | 交期以報價確認 / lead time confirmed at quote / 納期は見積もりで確認 |
| `HeroBanner` en 牛皮纸袋 slide | DHL Express 72h | DHL Express (lead time at quote) |

**保留**：`services` 的「72 小時出貨（符合條件品類）」标题仍保留 72 字樣，但正文与卡片明确「符合條件的品類最快…交期以報價確認」，不再作为全站无条件承诺。博客正文里真实的即日/急件案例（18:00 截单 → 翌日 12:00）未动。

### 1.2 QuoteForm：无证据声明撤除，2 小時保留

| 项 | 改前 | 改后 |
|---|---|---|
| zh socialProof | 已服務 15,000+ 企業及品牌｜Google 評價 4.9★ | 免費報價・無隱藏收費｜PDF/AI 檔案免費預檢 |
| en socialProof | Trusted by 15,000+ businesses in 100+ countries \| 4.9★ on Google | Free quote, no hidden fees \| Free PDF/AI file pre-check |
| ja socialProof | 世界100カ国以上・15,000社以上の実績｜Google評価4.9★ | 無料見積・追加料金なし｜PDF/AIデータ無料チェック |
| 2 小時回覆 | 保留 | K3 裁决「客服排班能保证可保留」→ 本轮保留原承诺，未改弱 |
| trustItems | 15+ 年 / DHL 2-4 天等 | 未动（15+ 年属 K3 8/19 已拍板真值；DHL 为运输选项） |

### 1.3 cart / checkout：保留，顶部加口径提示

- 未删任何 cart/checkout/Airwallex 代码。
- `CartClient` 顶部新增三语提示：
  - zh：`線上結算尚未開通：下單以 WhatsApp 或書面報價確認為準。`
  - en：`Online checkout is not yet enabled: orders are confirmed via WhatsApp or a written quotation.`
  - ja：`オンライン決済は未開通です。ご注文は WhatsApp または書面のお見積もりで確定します。`
- 按钮与 `/checkout` 流程保留，仅改客户预期。

---

## 2. P0-5 第一批：en small-batch stickers 同价与交期

### 2.1 唯一真值（以 PDP 同页价格表为准）

| 数量 | Paper/Kraft | Vinyl | Holographic/Foil |
|---:|---:|---:|---:|
| 10 pcs | **US$0.45** | **US$0.60** | US$0.90 |
| 50 pcs | US$0.40 | US$0.55 | US$0.85 |
| 100 pcs | US$0.30 | US$0.42 | US$0.65 |
| 500 pcs | US$0.22 | US$0.30 | US$0.48 |
| 1,000 pcs | US$0.18 | US$0.24 | US$0.40 |

### 2.2 修复

| 位置 | 改前 | 改后 |
|---|---|---|
| `pricing.ts` `INDEPENDENT_PRICES['small-batch-stickers'].en` | min 0.55 / max 1.10 | **min 0.45 / max 0.90**（10 pcs 纸/烫金档） |
| `pricing.ts` `convertToFromPrice` | en 强制后缀 `(50+)`（11-27 D1 只改标签不改价） | **删除 (50+) 后缀**；from 价 = 10 pcs 纸 $0.45，不再被误读为 50 起 |
| `ProductPageV9` direct answer | `from US$0.55 per sticker at base tier`；`1-2 working day turnaround`（无条件） | `from US$0.45/pc on paper or kraft and US$0.60/pc on vinyl at 10 pcs (50 pcs: $0.40 / $0.55)`；`Typically 1–2 business days after artwork approval, confirmed at quote` |
| FAQ schema（`product-faqs.ts`） | 已写 $0.60 vinyl / $0.55 50pcs / paper $0.45 | 与本表一致，未动 |

**验证（本地 SSR）**：`US$0.55/pc (50+)` = 0；`US$0.45/pc` = 10；`US$0.60/pc` = 2；`1-2 working day` = 0；`1–2 business days after artwork approval` = 2。

---

## 3. P0-5 第二批：sticker 品类 + 首页 chrome

| 位置 | 改前 | 改后 |
|---|---|---|
| sticker 品类 H1（en） | `Free Shipping · 10 MOQ...`（无条件免运） | `Free Shipping $99+ · 10 MOQ...` |
| sticker 品类 content | `2. Ultra-Low MOQ, From 50 pcs` / `50 pcs minimum` | `From 10 pcs` / `10 pcs minimum` |
| sticker 品类 meta（en） | `from US$0.32/pc` | `from US$0.45/pc on paper or kraft (vinyl from US$0.60)` |
| sticker 品类 title（en） | `Small Batch Sticker Printing US$0.32` | `US$0.45` |
| sticker 品类 FAQ/stat（en） | `2-3 days` / `2.3 days` / `2.3 days` | `1-2 business days (digital, quote-confirmed)` / `3-5 working days (standard)` |
| `CategoryPillarContent` stickers 卡 | `50 個起印` / `From 50 pcs` | `10 個起印` / `From 10 pcs` |
| 首页 hero CTA（zh/en/ja） | slide href 已带 locale，外层再拼 localePrefix → `/zh-hk/zh-hk/...` | 三语 slide href 去 locale 前缀 → `/zh-hk/services/...` 单前缀 |
| 首页 `StatsBar` | `15,000+ 客戶` / `99.5% 準時` / `4.9/5` | `10 張 起印量` / `ISO 12647-2 色彩管理` / `30 秒 AI 報價` |
| `WhyChooseUs` | `15,000+ 客戶的` / `99.5% 準時率` | `全球客戶的` / `按報價交期` |
| `HotProducts`/`CategorySidebar` | `已有 15,000+ 客戶` | `小批量起印・香港及全球交付` |
| `EmailSubscribePopup` | `加入 15,000+ 全球客戶` / ja `全国送料 0 円` | 订阅印刷指南 / `送料は見積もりで確認` |
| `MobileValueStrip` | `一張起印` / `Low MOQ from 100 pcs` / `最快 24 小時` | `10 張起印` / `from 10 pcs` / `最快 24 小時（指定品類）` |
| 首页 `印刷印刷` alt ×2 | `香港磁吸翻蓋禮盒印刷印刷` / `香港A4傳單印刷印刷` | 渲染层 `getProductImageAlt` 统一 `replace(/印刷印刷/g,'印刷')`（源 CSV 待下批按 SOP-5 重生成） |
| `contact` ja title | `無料お見積もり · 30秒返信 \| 智印港 ZprintPro` | `… \| ZprintPro`（去双品牌） |
| `contact` ja trust | `15,000人以上のお客様` | `世界各地のお客様` |

**验证（本地 SSR）**：
- `/zh-hk/`：`15,000`=0、`印刷印刷`=0、`zh-hk/zh-hk`=0、`99.5`=0、`4.9/5`=0；hero href = `/zh-hk/services/rush-printing-delivery/`。
- `/ja/contact/`：`15,000`=0、`智印港 ZprintPro`=0、`72時間`=0、`納期は見積もりで確認`=13。
- `/en/contact/`：`72h`=0、`15,000`=0、`lead time confirmed at quote`=11。
- `/zh-hk/services/`：`72 小時出貨`=4（全部带「符合條件品類」条件），`交期以報價確認`=22。
- `/zh-hk/payment-methods/`：`安全結算`=0、`72 小時`=0、`人工報價與確認`=6。

---

## 4. 验收

| 项 | 结果 |
|---|---|
| `npx tsc --noEmit` | **0** |
| `npx next build` | **Compiled successfully；全部路由；exit 0** |
| 品牌门禁 `check-brand-mentions --strict` | A 类 0 命中 |
| GSC 泄漏门禁 | 0 命中 |
| 本地 SSR 抽验 | 见 §3 数字 |
| 编码 | 提交前 staging 后跑 encoding guard（UTF-8 LF） |

### 4.1 线上复验（5/5 PASS，CF 部署后）

| # | 页面 | 结果 |
|---|---|---|
| 1 | `/en/product/small-batch-stickers/` | `US$0.55/pc (50+)`=**0**、`1-2 working day`=**0**、`US$0.45/pc`=10 |
| 2 | `/zh-hk/` | `15,000`=**0**、`印刷印刷`=**0**、`zh-hk/zh-hk`=**0**、`99.5`=**0**、`4.9/5`=**0** |
| 3 | `/en/category/stickers/` | `US$0.32`=**0**、`From 50 pcs`=**0**、`2.3 days`=**0**、`US$0.45`=18 |
| 4 | `/zh-hk/services/` | `72 小時出貨`=4（全部「符合條件品類」条件句）、`交期以報價確認`=22 |
| 5 | cart 三语 | 部署 chunk 命中 zh `線上結算尚未開通` / en `Online checkout is not yet enabled` / ja `オンライン決済は未開通` |

---

## 5. 未做 / 仍阻塞

1. **G1 `design-file-specs` 单变量**：本批未动 title/摘要；已另开独立 commit `bf54ae48` 部署并线上复验（新 title/中文 desc 命中、旧 title=0、旧英文摘要=0），T0=2026-11-30，7/14/28 天复测 12-07 / 12-14 / 12-28。
2. **食品包裝印刷**：仍等食品接触合规与价格/MOQ 真值确认，不与本批同窗。
3. **blog-data 内 17 处 `15,000`**（zh 11 / en 2 / ja 4）：属历史文章正文，未逐条改；下批按文章级处理，避免一次性大 diff。
4. **`sku-seo-data.ts` 源 CSV 的 alt 重复词**：渲染层已收口；源 CSV 按 SOP-5 重生成留待下批（禁手改生成文件）。
5. **其他品类 H1 的 `Free Shipping`**（纸袋/catalog/菜单/海报等）：仍为无条件写法，本批只修 stickers；下批统一为 `$99+` 或条件句。
6. **QuoteForm `2 小時`**：按 K3 裁决保留；若后续客服排班变化，需同步改 success/trust 文案。

---

## 6. 数据来源

- K3 2026-11-30 三项裁决原文（本会话）。
- 战略文件 §0/§0.3；P0-4 报告 `docs/2026-11-30-p0-4-inquiry-capture-and-content-link-attribution.md`。
- 真值：`src/data/products.ts` ST-004、`src/data/products-content.ts` small-batch 价格表、`src/lib/pricing.ts`、`src/app/[locale]/product/[slug]/v9/ProductPageV9.tsx`、`src/data/product-faqs.ts`。
- 验收：本地 `next build` + `tsc` + SSR 抓取（localhost:3100，2026-11-30 03:4x–04:0x）；线上 P0-4 部署 check-run `completed/success @ 2026-11-29T19:49:37Z`。
