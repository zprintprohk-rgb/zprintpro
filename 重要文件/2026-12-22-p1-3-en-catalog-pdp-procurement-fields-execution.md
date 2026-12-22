# 2026-12-22 · P1-3 en catalog PDP 强化（采购字段：规格/批量阶梯/交期/supplier 首屏）执行记录

> 基准：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` §5 P1-3
> 前置：P1-1（books 承接归一，`20ce8387`+`cc8386a6`）、P1-2（rush 承接，`d808f3ed`）同日本轮已完成。

---

## 1. 结论先行

| 项 | 结果 |
|---|---|
| Commit | `1e0db2cc`（fix(catalog): P1-3；5 文件 +19/−14） |
| Push | `ab3e2ce8..1e0db2cc` main → main（`scripts/safe-push.mjs`，门童全绿） |
| CF Pages | ✅ `verify-deploy.mjs` PASS — deploy is live（run 157372593812） |
| 线上探针 | ✅ **6/6 PASS**（`.hermes/tmp/verify-p13-catalog-online-20261222.py`） |
| 类型检查 / 守卫 | `npx tsc --noEmit` exit 0；title-v5 guard：catalog-printing en 新槽 hard[] warn[]，equiv 57（band 50-57） |

**数据来源**:
- `docs/assets/2026-12-20/en-money-keyword-page-map.csv`（2026-12-20）：`china catalog printing` 122 imps pos 18.04（主承接 blog `catalog-printing-china-supplier-guide` 98@15.30，PDP `catalog-printing` 24@29.25）；`catalog printing china` 50 imps 17.7（blog 45@16.11 vs PDP 5@32.00）；rec 主承接 = `/en/product/catalog-printing/`
- `.hermes/tmp/catpdp-en.html`（12-22 线上快照）— 首屏无 supplier/china；MOQ 行 "offsetpc"；Turnaround "48 hours (HK local)" ×2
- `src/data/products.ts` BK-001 catalog-printing：minQuantity 10、basePrice_en 4.6、price_range HK$2.8-1000/本（12-22 读数）
- 重要文件/2026-12-20 … strategy.md P1-3（2026-12-20）
- 校准状态：**已校准**（源码断言 + live probe 2026-12-22，commit 1e0db2cc）

---

## 2. 现状诊断（先证后改）

| 观察 | 事实 |
|---|---|
| 博客吞流 | `china catalog printing` 主承接为 `/en/blog/catalog-printing-china-supplier-guide/`（title「China Catalogue Printing Supplier Guide 2026」）98@15.30；PDP 仅 24@29.25；`catalog printing china` blog 45@16.11 vs PDP 5@32.00 |
| PDP 首屏 supplier 缺失 | 12-22 live：`supplier` 在首屏仅见于 breadcrumb/product name（H1 = "Catalog Printing 10+ \| ZprintPro"；meta desc "Custom catalog printing from ZprintPro the US…" 且语法错误）；body 里 `china catalog printing` 只是 1 处指向 blog 的链接 |
| PDP 批量阶梯只有一句笼统话 | direct answer：`unit price drops at 100/500/1000+ tiers`，无结构化档位 |
| 真值矛盾 1 | Size/MOQ 表 Turnaround 写 `48 hours (HK local)`（×2）vs 全站口径 lead time confirmed at quote |
| 真值/展示 bug | `Minimum order` 行输出 `From 10 copies (digital) · 100+ cheaper on offsetpc`（MOQ_DISPLAY 短句后误拼 `displayUnit`，数码线书刊 PDP 全族受影响） |

---

## 3. 改了什么（`1e0db2cc`）

### 3.1 catalog-printing EN 首屏（CSV 源头 → `csv-to-sku-seo.mjs --apply --allow-drift` 重生成）

| 字段 | 修前 | 修后 |
|---|---|---|
| `SEO标题(EN)` | `Catalog Printing \| 10 MOQ $4.60 \| Free Ship \| ZprintPro`（equiv 55） | `China Catalog Printing Supplier \| 10 MOQ $4.6 \| ZprintPro`（**equiv 57**，50-57 带内，title-v5 hard[] warn[]） |
| `SEO描述(EN)` | `Custom catalog printing from ZprintPro the US. Saddle-Stitched, 4-color CMYK. 10-piece MOQ. Free US shipping over $100, DHL Express \| Free Design` | `China catalog printing supplier: bulk catalogs from 10 copies, US$4.60/book. A4/A5, 157–200gsm, saddle-stitch or perfect bound. Free layout + proof, 30s quote.`（159 chars） |
| `H1标题(EN)` | `Catalog Printing 10+ \| ZprintPro` | `China Catalog Printing Supplier 10+ \| ZprintPro` |

> 生成器 drift 闸按预期触发（en title CSV≠ts）→ 已核实仅 catalog-printing en title 一处为本次有意改动，用 `--allow-drift` 应用；断言 A-E PASS，key 84 守恒，字节级变化 1 块（catalog-printing）。

### 3.2 PDP 直接答案块（`ProductPageV9.tsx` catalog-printing en）

修前：`Bulk catalog printing from 10 copies, from US$4.6 per book — unit price drops at 100/500/1000+ tiers, final quote in 30 seconds. …`
修后：
> **China catalog printing supplier — bulk catalog printing from 10 copies, from US$4.6 per book** — quantity tiers: **10-99 copies digital, 100+ offset-eligible, 500 / 1,000+ volume tiers**; exact unit price in a 30-second quote. A4 (210×297mm) or A5 (148×210mm), 157-200gsm coated or matte inner pages with 200-250gsm covers, four-color offset (digital for short runs); saddle-stitch (8-64 pages), perfect bound, wire or case binding. Free layout and design mockup; **files PDF/AI, 300 DPI, CMYK, 3mm bleed, fonts outlined**; proof and lead time confirmed at quote, DHL 2-4 day worldwide delivery.

（所有数字/规格来源：products.ts BK-001 + 同 SKU longDescriptionEn 表 + sitewide 文件规格 specRows；无新编数字。）

### 3.3 MOQ 行 unit bug 修复（`ProductPageV9.tsx` metaRows）

- 修前：`v.replace('{q}', moqForDisplay)` → 数码线书刊 `MOQ_DISPLAY`（整句）后再拼 `displayUnit` → `…cheaper on offsetpc`
- 修后：`isDigitalBook ? v.replace('{q}' + displayUnit, moqForDisplay) : v.replace('{q}', moqForDisplay)` → 数码线书刊只显示整句（zh「10 本起印（數碼）· 100 本以上柯式更經濟」/ en「From 10 copies (digital) · 100+ cheaper on offset」/ ja），其余 SKU 原样。

### 3.4 其他采购字段

| 文件 | 位置 | 修前 → 修后 |
|---|---|---|
| `products.ts` | catalog descriptionEn | 加 `China catalog printing supplier:` 开头；清掉重复的 `Ideal for …` 半句；加 `lead time confirmed at quote` |
| `products-content.ts` | catalog longDescriptionEn intro | `ZprintPro catalog printing services are designed for businesses…` → `As a China catalog printing supplier, ZprintPro helps businesses…` |
| 同上 | Size, Format & MOQ Table Turnaround ×2 | `48 hours (HK local)` → `confirmed at quote` |
| 同上 | 表后新增段 | `Quantity tiers: 10-99 copies print digitally (from $4.60/book); 100+ copies qualify for offset printing with a lower unit cost; 500 and 1,000+ copies are quoted as volume tiers. Exact unit price and lead time are confirmed in the 30-second quote.` |
| `sku-seo-data.ts` | catalog en body（ts-domain） | 加 `**Procurement specifications:** A4 (210×297mm) or A5 (148×210mm) (8.5×11 in also available); inner pages 157–200gsm coated art or matte paper, cover 200–250gsm; saddle-stitch for 8–64 pages, perfect bound for thicker booklets; files PDF or AI at 300 DPI, CMYK, 3mm bleed, fonts outlined. Quantity tiers: 10–99 copies digital, 100+ offset-eligible, 500 / 1,000+ volume tiers — exact unit price and lead time confirmed at quote.` |

---

## 4. 验证

### 4.1 本地
- `npx tsc --noEmit` exit 0
- `node scripts/guards/title-v5-guard.js`：HARD=0；catalog-printing en 槽 `equiv 57`、`hard:[]`、`warn:[]`
- `csv-to-sku-seo.mjs --apply --allow-drift`：断言 A-E PASS；key 84 守恒；字节级变化 1 块
- pre-commit 门童 0 red

### 4.2 CF Pages
- `verify-deploy.mjs`：`CF Pages: success` — PASS，run `157372593812`

### 4.3 线上探针（`.hermes/tmp/verify-p13-catalog-online-20261222.py`）→ **6/6 PASS**
- PASS title `China Catalog Printing Supplier | 10 MOQ $4.6 | ZprintPro`
- PASS meta desc `China catalog printing supplier: bulk catalogs from 10 copies, US$4.60/book…`
- PASS H1 `China Catalog Printing Supplier 10+`
- PASS direct answer：supplier 句 + 批量阶梯 + `saddle-stitch (8-64 pages)` + `files PDF/AI, 300 DPI, CMYK, 3mm bleed, fonts outlined`
- PASS MOQ 行：`offsetpc` 0 命中；`cheaper on offset` 在场
- PASS `48 hours (HK local)` 0 命中；`Quantity tiers: 10-99 copies print digitally…` 与 `Procurement specifications: A4 (210×297mm)…` 在场

---

## 5. 验收对接（12-20 报告 P1-3）

- 判据「catalog 词族 PDP 进可见行」：本轮补齐 PDP 首屏采购字段（supplier/china 词、规格、批量阶梯、交期口径统一、文件规格）+ 修 MOQ 展示 bug；排名/行数变化需 7d/14d GSC 窗观察，**不承诺即时排名**。
- 观察指标：`china catalog printing` / `catalog printing china` / `catalog printing supplier` 等 catalog 词族中 `observed_main_page=/en/product/catalog-printing/` 的行数与位次。
- 备注：blog `catalog-printing-china-supplier-guide` 未改、不删（12-13 裁决：不删 Blog / 不做 canonical 合并）。

---

## 6. 下一步（按 12-20 P1 序）

- **P1-4**：en T1 新进词逐个保护（内链/真值/不改 title）—— 已侦察 12-20 T1(≤10) 相对 12-13 新进：`small batch stickers`、`c109 doujinshi convention official website`、`c109 doujinshi`、`comiket c109`（→/en/comiket-c109/）、`best paper for calendar printing`、`what are the latest custom calendar makers in 2027 and how do they compare?`、`how do i choose the right size for a wall calendar?`（→/en/blog/calendar-printing-guide/）、`is pvc sticker waterproof`（→/en/guide/sticker-materials/）；另有 2 词掉出 T1 需观察。
- **P1-5**：ja 3 跌出词 12-27 复测门（紙袋 強度 / チラシ 即日 / 中 綴じ 冊子 印刷 激安）。
