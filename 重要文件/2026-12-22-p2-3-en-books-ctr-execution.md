# 2026-12-22 · P2-3 en books CTR 转化工程（broken meta template + H1 100+/MOQ 10 + category MOQ truth）

> 基准：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` §5 P2-3
> 前置：P2-1 第一批已验收（d1f45c30 + bf941b3c，线上探针 3/3 PASS）。
> ⚠️ 本文件于 2026-12-22 12:36 UTC 重建于 C: 工作区（原 F: 文件在磁盘 I/O 故障中被零填充）；恢复 F: 后请复制回 `F:/zprintpro-nextjs/重要文件/`。

## 1. 结论先行

| 项 | 结果 |
|---|---|
| Commits | `960f30b8`（books 6 PDP + category MOQ truth）+ `9e3aef2f`（category metadata 真源 lib/seo.ts）+ `3d57624d`（同模板族其余 23 个 en SKU desc + 13 H1 100+） |
| Push | `960f30b8..3d57624d` 全部已推（12:21:55Z / 12:32:43Z，`scripts/safe-push.mjs` 门童全绿） |
| CF Pages | ✅ 已上线（live probe 核验） |
| 线上探针 | ✅ **8/8 PASS**（`.hermes/tmp/verify-p23-books-online-20261222.py`）+ 模板族 27 SKU 复核 **27/27 PASS** |
| 类型检查 / 守卫 | `npx tsc --noEmit` exit 0；title-v5 HARD=0（books 6 新槽 hard[] warn[]，equiv 51-57）；meta-description-guard 0 命中 |

**数据来源**:
- `docs/assets/2026-12-20/en-money-keyword-page-map.csv` — topic=books 87 行 / 1,048 imps / 0 clicks；`en-category-opportunity-summary.csv` books 246 visible queries / 1,342 imps / 0 clicks / weighted pos 47.42
- `src/data/products.ts` 真值：7 SKU minQuantity 10；basePrice_en saddle 1.84 / perfect 4.60 / hardcover 13.80 / spiral 2.76 / catalog 4.60 / exercise 1.84 / textbooks 9.20
- `.hermes/tmp/p23/*.html`（12-22 线上快照）— 6 PDP broken meta、3 PDP H1 100+、en category/books 可见 "From 1 Copy" ×3 / "From 50 Copies"
- `src/lib/seo.ts:626`（category metadata 线上真源）vs `category-conversion-blocks.ts`（死副本）
- 校准状态：**已校准**（源码 commit 960f30b8/9e3aef2f/3d57624d + live probe 2026-12-22 8/8 & 27/27）

## 2. en books 词族侦察（12-20 数据）

页面分布（topic=books，87 行 / 1,048 imps / 0 clicks）：
- /en/blog/catalog-printing-china-supplier-guide/ 13 行 282 imps（china catalog printing 122@18.0）— Blog 吞噬
- /en/product/catalog-printing/ 26 行 260 imps（wholesale/bulk/for sale 族 @22-73）
- /en/product/textbooks/ 11 行 188 imps（export ... education books printing @84-99）
- /en/product/perfect-bound-books/ 8 行 71 imps（perfect bound printing wholesaler 10@16.1）
- /en/category/books/ 10 行 65 imps；/en/category/educational/ 5 行 57；spiral-notebooks 6 行 51；saddle-stitch-booklets 4 行 33；blog book-buying-guide 2 行 19；hardcover-books 1 行 14（hardcover yearbook printing wholesaler 14@10.9）；blog saddle guide 1 行 8

CTR 诊断：
1. **24 个 en SKU meta desc 残缺模板** `Custom X from ZprintPro the US. ... Free US shipping over $100, DHL Express | Free Design` — 残句 + 错误免邮门槛 $100（全站真值 $99+）；books 族 6 PDP 中招（catalog 已于 P1-3 修）。
2. **H1「100+」与 MOQ 10 矛盾**：perfect-bound / hardcover / spiral H1=100+；hardcover/spiral 还错标 `Perfect Bound`。
3. **en category/books metadata 源错位**：线上 title/meta 来自 `src/lib/seo.ts:626`，`category-conversion-blocks.ts` books:en 是死副本（曾写 `from $1.20`）。
4. **en category/books 页内 MOQ 三套并存**：`From 1 Copy` ×3 / `1 copy minimum` / `From 50 Copies`（h2）vs 10-copy MOQ / products.ts minQuantity 10。
5. **textbooks en FAQ 写 $100 免邮**（同页顶部 $99+）。
6. **其余 13 个 en SKU H1「100+」** 与真值 minQuantity 10（vehicle-wraps 1）冲突（非 books 同根因）。

## 3. 改了什么

### 3.1 books 族 6 PDP（`960f30b8`，CSV → `csv-to-sku-seo.mjs --apply --allow-drift`）

| slug | title（equiv） | meta desc（chars） | H1 |
|---|---|---|---|
| saddle-stitch-booklets | `Saddle Stitch Booklet Printing | 10 MOQ $1.84 | ZprintPro`（57） | `Saddle stitch booklet printing from $1.84/book, 10 MOQ. Wholesale, A4/A5, 8-64 pages, 128-157gsm, free proof, DHL 2-4 days, free US shipping $99+.`（146） | `Saddle Stitch Booklet Printing from 10 Copies | ZprintPro` |
| perfect-bound-books | `Perfect Bound Book Printing | 10 MOQ $4.60 | ZprintPro`（54） | `Perfect bound book printing from $4.60/book, 10 MOQ. Wholesale, 48-400 pages, 157-200gsm, A4/A5, free proof, DHL 2-4 days, free US shipping $99+.`（145） | `Perfect Bound Book Printing from 10 Copies | ZprintPro` |
| hardcover-books | `Hardcover Book Printing | 10 MOQ $13.80 | ZprintPro`（51） | `Hardcover book printing from $13.80/book, 10 MOQ. Wholesale, 2.5mm grey board, foil stamping, ribbon bookmark, free proof, DHL 2-4 days, $99+ free US ship.`（155） | `Hardcover Book Printing from 10 Copies | ZprintPro` |
| spiral-notebooks | `Spiral Notebook Printing | 10 MOQ $2.76 | ZprintPro`（51） | `Spiral notebook printing from $2.76/book, 10 MOQ. Wholesale, A5/B5, 80-100gsm, YO ring/spiral, 4-colour, free proof, DHL 2-4 days, $99+ free US ship.`（149） | `Spiral Notebook Printing from 10 Copies | ZprintPro` |
| exercise-books | `School Exercise Book Printing | 10 MOQ $1.84 | ZprintPro`（56） | `School exercise book printing from $1.84/book, 10 MOQ. Wholesale, A4/A5, 80-100gsm, ruled/grid/blank, saddle-stitched, free proof, DHL 2-4 days, $99+ ship.`（155） | `Exercise Books from 10 Copies | Saddle-Stitched | ZprintPro` |
| textbooks | `Textbook Printing | Perfect Bound | 10 MOQ | ZprintPro`（54，未改） | `Wholesale textbook printing from $9.20/book, 10 MOQ. A4/B5, 80-100gsm wood-free, perfect bound or saddle stitch, ISBN/barcode, free proof, DHL 2-4 days.`（152） | `Textbooks 10+ | Perfect Bound | ZprintPro`（未改） |

### 3.2 en category/books（`960f30b8` + `9e3aef2f`）

- `src/lib/seo.ts:626` title → `Custom Book Printing | 10 MOQ from $1.84 | ZprintPro`（equiv 52）
- `src/lib/seo.ts` description → `Custom book printing from $1.84/book, 10 MOQ. Saddle stitch, perfect bound, hardcover & spiral, 8-400 pages. Free proof, DHL 2-4 days, free US shipping $99+.`（157）
- keywords 前置 `book printing,custom book printing`
- `category/[slug]/page.tsx` books en H1 → `Custom Book Printing Free Shipping $99+ · 10 MOQ Saddle Stitch, Perfect Bound & Hardcover · USA`
- `category-conversion-blocks.ts` books:en（死副本同步）→ 与 seo.ts 对齐（消除 $1.20）
- `category-seo-content.ts` books en 正文：`From 50 Copies`→`From 10 Copies`；`From 1 Copy`→`From 10 Copies`；`1 copy minimum`→`10 copies minimum`；`Minimum Order: 1 copy`→`10 copies`；FAQ `1 copy`→`10 copies`；Hardcover `10+ year durability`→`Premium archival feel`
- `products-content.ts` textbooks en FAQ：`over $100`→`over $99`

### 3.3 同模板族其余 23 个 en SKU（`3d57624d`）

- desc 重写 23 行：broken template 18（white/gift/handle/large-bags, a4/a5/double-sided/thick/eco/school-flyers, pvc/laminated/hardcover/drink-menus, outdoor-vinyl/roll-up/adhesive/vehicle-wraps, business/colored/large/pearl-envelopes）+ 同页 MOQ/门槛冲突 5（die-cut-stickers、gift-bags、handle-bags、large-bags、a4-flyers）→ 统一 `from $price / Min MOQ / 规格 / free proof / DHL 2-4 days / $99+ free US ship`，141-160 chars。
- `$100` → `$99` 再 3 行：mailer-boxes、rigid-boxes、embossed-red-packets。
- H1 100+ → 真 MOQ 13 行：10+（white-card-bags、a5/a4/double-sided/thick-paper/eco/school-flyers、die-cut/foil-stickers、gift/handle/large-bags）；1+（vehicle-wraps）。
- 未改：title / 其他 locale / URL / body。

## 4. 验证

- 本地：`npx tsc --noEmit` exit 0；title-v5 guard HARD=0（books 6 新槽 hard[] warn[]，equiv 51-57）；meta-description-guard 0 命中；CSV→TS 生成器断言 A-E PASS（key 84 守恒）。
- 线上（12-22 12:35 UTC）：**8/8 PASS** — saddle/perfect/hardcover/spiral/exercise/textbooks 六 PDP title·meta·H1 均新值且 `ZprintPro the US`/`$100`/`100+` 归零；category/books title=`Custom Book Printing | 10 MOQ from $1.84 | ZprintPro`、可见文本 `From 10 Copies` 在场且 `From 1 Copy`/`From 50 Copies`/`1 copy` 归零；textbooks FAQ $99 在场。
- 模板族其余 27 个 en SKU 复核 **27/27 PASS**（无 `ZprintPro the US` / `$100` 残留；13 个 H1 `100+` 归零）。
- 已知存量（非本批）：`price-truth guard` HARD 2 —— `catalog-printing` 最小声称 1 < 真值 10（源头 `product-faqs.ts:1095` "digital orders start at 1 copy"，与 D4 MOQ 10 冲突，GUARD-DEBT）与 `fruit-food-label-stickers` 存量。

## 5. 下一步（按 12-20 战略序）

- P2-1 下一批（第一批已验收）：① 海報族单一主承接；② 三 hub 价格梯度模块；③ 对比表竞品无源数字复核。
- P2-4 GEO 引用监控通道；P2-5 指纹轮换接入 monthly-matrix；P1-5 ja 12-27 复测门。
- 存量转下一批真值卫生：`product-faqs.ts:1095` catalog "1 copy" vs D4 MOQ 10。
