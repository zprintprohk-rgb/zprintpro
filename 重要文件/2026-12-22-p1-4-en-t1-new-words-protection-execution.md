# 2026-12-22 · P1-4 en T1 新进词逐个保护（内链/真值/不改 title）执行记录

> 基准：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` §5 P1-4
> 前置：P1-1（`20ce8387`+`cc8386a6`）、P1-2（`d808f3ed`）、P1-3（`1e0db2cc`）同日已完成。

---

## 1. 结论先行

| 项 | 结果 |
|---|---|
| Commit | `b6dace79`（fix(en-stickers): P1-4；1 文件 +7/−6） |
| Push | `c08950c8..b6dace79` main → main（`scripts/safe-push.mjs`，门童全绿） |
| CF Pages | ✅ `verify-deploy.mjs` PASS — deploy is live（run 157383741481） |
| 线上探针 | ✅ **4/4 PASS**（`.hermes/tmp/verify-p14-en-t1-online-20261222.py`） |
| 类型检查 | `npx tsc --noEmit` exit 0 |

**数据来源**:
- `docs/assets/2026-12-20/en-money-keyword-page-map.csv` × `docs/assets/2026-12-13/en-money-keyword-page-map.csv`（2026-12-20）— T1(≤10) 9→15：新进 8 词、掉出 2 词（见 §2）
- `src/data/products.ts`：stickers 8 SKU minQuantity=10（fruit-food-label-stickers 500）；calendars 4 SKU minQuantity=1 / basePrice_en 0.40（12-22 读数）
- `.hermes/tmp/p14-stickers-category-en.html`（12-22 线上快照）— 可见「50 pcs (digital printing)」「Same-day (digital…)」
- 重要文件/2026-12-20 … strategy.md P1-4（2026-12-20）
- 校准状态：**已校准**（源码断言 + live probe 2026-12-22，commit b6dace79）

---

## 2. T1 变动清单与逐词保护台账

12-13→12-20 `query_weighted_position ≤10`：**T1 9→15**。新进 8 词：

| # | 新进 T1 词（12-20 位次） | 观测承接页 | rec 主承接 | 保护动作 / 状态 |
|---|---|---|---|---|
| 1 | `small batch stickers` (9.00) | `/en/product/small-batch-stickers/` | 同左 | 批 3 已修 A4 阶梯/descEn；本轮复核：title 未动、truth OK、类目链 ×7 ✓ |
| 2 | `c109 doujinshi convention official website` (5.33) | `/en/comiket-c109/` | 同左 | 页面 200；已链 doujinshi-printing PDP ×1 + japan-doujin 类目 ×1；**24h rush 族按 12-20 报告留观**（未改） |
| 3 | `c109 doujinshi` (6.88) | `/en/comiket-c109/` | 同左 | 同上 |
| 4 | `comiket c109` (9.83) | `/en/comiket-c109/` | 同左 | 同上 |
| 5 | `best paper for calendar printing` (2.41) | `/en/blog/calendar-printing-guide/` | `/en/category/calendars/` | 双向链已在（guide→category ×2；category→guide ×5）；**guide 称「from US$1.00/pc / 7-10 business days」与 products basePrice_en 0.40 口径不一致 → 留观待 K3** |
| 6 | `what are the latest custom calendar makers in 2027 and how do they compare?` (3.55) | `/en/blog/calendar-printing-guide/` | 同左 | 同上 |
| 7 | `how do i choose the right size for a wall calendar?` (7.5) | `/en/blog/calendar-printing-guide/` | 同左 | 同上 |
| 8 | `is pvc sticker waterproof` (8.8 / main 7.0) | `/en/guide/sticker-materials/` | `/en/category/stickers/` | **本轮：en stickers 类目补链 → guide（原 0 链）**；guide 称「PVC US$0.11 / synthetic US$0.07」与 basePrice_en 0.32 不一致 → 留观待 K3 |

掉出 T1（2 词，观察，不动）：`perfect bound printing cost for books`、`red packet design 2027`。

---

## 3. 本轮实际改动（`b6dace79`，en `/category/stickers/` 类目页真值对齐 + 内链）

`src/data/category-seo-content.ts`（stickers en 块，全部为可见 FAQ/techSpecs/buyingGuide 字段）：

| 位置 | 修前 | 修后 |
|---|---|---|
| techSpecs `Minimum Order` | `50 pcs (digital printing). 1,000+ recommended for offset (more economical).` | `10 pcs (digital printing). Food-label SKUs from 500 pcs; 1,000+ recommended for offset (more economical).`（对齐 zh「10 張起訂；食品標籤類 500 張起」+ products minQuantity） |
| techSpecs `Turnaround` | `Same-day (digital, 50–500 pcs); Standard 2–3 days (offset); Prototyping same day.` | `Standard 2–3 working days (offset); digital rush timing confirmed at quote against artwork and capacity; proof timing confirmed with order.`（对齐 zh） |
| buyingGuide p1 | `Order from just 50 pieces with same-day digital turnaround — …` | `Order from just 10 pieces, with production timing confirmed at quote — …` |
| FAQ「What is the minimum order for stickers?」 | `50 pcs (digital printing). 1,000+ pcs recommended for offset printing.` | `10 pcs (digital printing). Food-label SKUs from 500 pcs; 1,000+ pcs recommended for offset printing.` |
| FAQ「What is the fastest turnaround for stickers?」 | `Same-day digital printing (50–500 pcs). Standard offset: 2–3 days.` | `Digital rush availability and timing are confirmed at quote against artwork and capacity; standard offset 2–3 working days.` |
| featuredSnippet（数据层） | `…outdoor vinyl stickers 100 pcs MOQ, removable stickers 100 pcs MOQ, 5-7 day production…` | `…outdoor vinyl stickers from 10 pcs, removable stickers from 10 pcs, production timing confirmed at quote…`（对齐 CT-D2 `outdoor_removable_100_moq` 裁决） |
| buyingGuide `links` | 4 链（无 sticker-materials） | +`Waterproof Sticker Materials Guide (PVC vs synthetic paper)` → `/en/guide/sticker-materials/` |

未改：title / H1 / URL / 其他 locale；未动 comiket 24h 族（留观）。

---

## 4. 验证

- `npx tsc --noEmit` exit 0；pre-commit 门童 0 red；编码/繁体通过。
- `verify-deploy.mjs`：CF Pages **success** — PASS（run 157383741481）。
- 线上探针 **4/4 PASS**（`.hermes/tmp/verify-p14-en-t1-online-20261222.py`）：
  1. `50 pcs (digital` 0 命中；`10 pcs (digital printing)`、`Food-label SKUs from 500 pcs` 在场
  2. `Same-day (digital` 0、`Order from just 50 pieces` 0；新 quote-confirmed 两句在场
  3. `/en/guide/sticker-materials/` 链接 + 锚文本在场
  4. `outdoor vinyl stickers 100 pcs MOQ` 0 命中（数据层）

---

## 5. 验收对接（12-20 报告 P1-4）

- 判据「下窗 T1 ≥15 且不丢」：8 个新进 T1 词承接页逐页核验（title 未改、链接可用、真值已对齐）；位次由下个 GSC 窗（7d/14d）复测。
- 观察项（留观，未改，待 K3）：
  1. `/en/comiket-c109/` 正文 24-hour rush 族（12-20 报告已裁定留观，需 K3 确认是否全页收口）；
  2. `/en/blog/calendar-printing-guide/`「from US$1.00/pc / 7-10 business days」vs products.ts basePrice_en 0.40；
  3. `/en/guide/sticker-materials/`「PVC US$0.11 / synthetic US$0.07」vs products.ts basePrice_en 0.32；
  4. `category-seo-content.ts` en educational 仍有「50 pcs (digital printing)」同族 stale（非 T1 词页，下一批）。
