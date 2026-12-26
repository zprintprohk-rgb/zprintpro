# 2026-12-26 Batch-R2：第一波只读基线、既有卡解析与比较组预注册（只读 / docs-only）

> 来源战略：`重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md` §8.1–8.5 / §12 / §19（Batch-R2）
> 数据源：`docs/assets/2026-12-26/gsc-query-page-28d.csv`（sha `faad2cddb542b96c5053b971b1cae2c337b97cc4b7a18dc7d1c8e6ed2dafaf86`，GSC 28d 请求窗 2026-11-28..2026-12-25，actual_data_end 2026-12-24，effective 2026-11-28..2026-12-24，27 个数据日）
> 边界：全部为只读 / DRAFT_READ_ONLY；零 `src/`、零 queue 状态、零 SERP 抓取、零 push。SERP 记录待合规 SERP 捕获后补（v2 禁止自动化 Google scraping）。

## 1. 既有卡解析（去重结论）

| 工作包 | 既有卡 ID | 状态 | gate | next_check | owner |
|---|---|---|---|---|---|
| WP1-ZH-FOOD-SPEC-RFQ | `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE` | SCHEDULED | False | 2027-01-01 | ZP-daily-content |
| WP2-EN-DOUJIN-SPEC-ANCHOR | `TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE` | SCHEDULED | False | 2027-01-01 | ZP-daily-content |
| WP3-EN-CATALOG-BLOG-RFQ-BRIDGE | `TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION` | SCHEDULED | None | 2026-12-31 | ZP-k3-review |
| WP4-EN-ADHESIVE-SPEC-RFQ | `（无独立卡；条件依赖 catalog 路径 A）` | CONDITIONAL_NO_SEPARATE_CARD | None | None | None |

- WP1：v2 §8.1 指定的「队列 priority_rank 22 的 food G2 桥卡」= `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE`（唯一卡，不得另开同 URL 卡）。
- WP2：v2 说「精确卡 ID 当前未确认，执行前解析」→ 本轮解析为 `TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE`（2027-01-01 门）。另 `FIX-20261126-DOUJIN-SEMANTIC-FIX` 为语义缺陷修复卡（非排名实验），D7 冻结期内不得与排名卡混批。
- WP3：`TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION`（owner ZP-k3-review，next 2026-12-31）。路径 A = 保 Blog 加 RFQ 桥，PDP 只作落点不改正文。
- WP4：无独立卡。其 write_scope ② 显示 catalog 卡会把已验收的「采购规格清单」模块复用到 adhesive-posters → **存在学习依赖，保留 A→B**，不能独立过门。

## 2. 四卡 12-26 基线（逐词 query×page，全部来自 12-26 CSV）

### WP1-ZH-FOOD-SPEC-RFQ — `/zh-hk/product/food-boxes/`（observed main `/zh-hk/product/food-boxes/`）

| query | 组 | 词总曝光 | 词总点击 | CTR | 分行（页 曝光 @位次） |
|---|---|---:|---:|---:|---|
| `食品包裝印刷` | primary | 425 | 0 | 0.0% | /zh-hk/product/food-boxes/ 215 @13.78; /zh-hk/blog/food-packaging-printing-guide/ 157 @7.68; /zh-hk/category/packaging/ 53 @74.94 |
| `食品印刷` | secondary | 211 | 1 | 0.4739% | /zh-hk/product/food-boxes/ 111 @16.70; /zh-hk/blog/food-packaging-printing-guide/ 83 @8.82; /zh-hk/category/menus/ 7 @83.29; /zh-hk/product/fruit-food-label-stickers/ 7 @10.29; /zh-hk/category/packaging/ 3 @65.00 |
| `食品包裝訂製` | secondary | 225 | 0 | 0.0% | /zh-hk/product/food-boxes/ 118 @19.82; /zh-hk/category/packaging/ 72 @31.33; /zh-hk/blog/food-packaging-printing-guide/ 35 @28.69 |
| `包裝食品 裡印` | protected | 104 | 0 | 0.0% | /zh-hk/product/food-boxes/ 48 @3.40; /zh-hk/blog/food-packaging-printing-guide/ 44 @3.82; /zh-hk/product/fruit-food-label-stickers/ 9 @80.00; /zh-hk/product/kraft-paper-packaging-box/ 2 @9.50; /zh-hk/blog/baby-food-packaging-box-printing-guide/ 1 @48.00 |
| `食品包裝袋印刷` | route_guardrail | 86 | 0 | 0.0% | /zh-hk/blog/food-packaging-printing-guide/ 50 @12.46; /zh-hk/product/food-boxes/ 36 @42.92 |

- 比较 URL（未改比较组，2–5 个）：`/zh-hk/blog/food-packaging-printing-guide/`、`/zh-hk/category/packaging/`、`/zh-hk/product/kraft-paper-packaging-box/`、`/zh-hk/product/fruit-food-label-stickers/`
  - `/zh-hk/blog/food-packaging-printing-guide/`：同簇 Blog；本卡只改 PDP 时 Blog 不动（若未来另卡改 Blog 须移出比较组）
  - `/zh-hk/category/packaging/`：同品类 category；本卡不改
  - `/zh-hk/product/kraft-paper-packaging-box/`：同包装簇 sibling PDP；本卡不改
  - `/zh-hk/product/fruit-food-label-stickers/`：在 食品印刷 查询行出现但非目标 PDP；本卡不改
- 切片：NOT_AVAILABLE_IN_2026-12-26_EXPORT (csv has only query,page,clicks,impressions,ctr,position; country/device/search_type must be pulled from same-slice export at execution; never infer)
- 窗口：baseline = GSC 28d effective 2026-11-28..2026-12-24 (27 data days, actual_data_end 2026-12-24); post window = equal-length complete PT days after deploy; D7/D14/D28 are observation nodes, not causal gates
- MDE 草稿：pre-register at execution from baseline noise: baseline primary 425 imp / 0 clicks (PDP row 215 @13.78); zero-click baseline makes proportional CTR MDE undefined → early direction signal = PDP topmost position improves ≥2.0 and PDP row clicks ≥1 in two independent equal-length PT windows; formal outcome still query×page clicks/imps/CTR/topmost_position
- 五态：SCALE | HOLD | FIX | STOP | INCONCLUSIVE per v2 §12.3: SCALE requires two independent windows same direction + comparison group not moving equally + protection intact + truth/inquiry quality no regression + human signoff; D28 never auto-SCALE
- 混杂：2026-12-30 D7 freeze lift / other deploy；food-packaging Blog separate card (if created) = cross-URL confounder；Chinese New Year / year-end season；price/MOQ truth change；SERP/algorithm update
- SERP：PENDING_APPROVED_SERP_CAPTURE (v2 禁止自动化 Google scraping；需合规人工/授权 SERP 记录)

### WP2-EN-DOUJIN-SPEC-ANCHOR — `/en/product/doujinshi-printing/`（observed main `/en/product/doujinshi-printing/`）

| query | 组 | 词总曝光 | 词总点击 | CTR | 分行（页 曝光 @位次） |
|---|---|---:|---:|---:|---|
| `doujinshi printing` | primary | 76 | 0 | 0.0% | /en/product/doujinshi-printing/ 66 @12.36; /en/category/japan-doujin/ 10 @30.70 |
| `doujin printing` | protected | 5 | 0 | 0.0% | /en/product/doujinshi-printing/ 5 @7.60 |
| `c109 doujin` | protected | 76 | 3 | 3.9474% | /en/comiket-c109/ 76 @5.49 |
| `c109 doujinshi` | protected | 18 | 3 | 16.6667% | /en/comiket-c109/ 18 @6.72 |

- 比较 URL（未改比较组，2–5 个）：`/en/category/japan-doujin/`、`/en/product/perfect-bound-books/`、`/en/product/saddle-stitch-booklets/`、`/en/blog/doujin-circle-printing-guide/`
  - `/en/category/japan-doujin/`：同簇 category；仅当本卡选 B（只改 PDP）时不改；若选 A 改本页则必须移出比较组
  - `/en/product/perfect-bound-books/`：附近装订类 PDP（未改）
  - `/en/product/saddle-stitch-booklets/`：附近小册子 PDP（未改）
  - `/en/blog/doujin-circle-printing-guide/`：同域同人相关 Blog（未改）
- 切片：NOT_AVAILABLE_IN_2026-12-26_EXPORT (csv has only query,page,clicks,impressions,ctr,position; country/device/search_type must be pulled from same-slice export at execution; never infer)
- 窗口：baseline = GSC 28d effective 2026-11-28..2026-12-24 (27 data days, actual_data_end 2026-12-24); post window = equal-length complete PT days after deploy; D7/D14/D28 are observation nodes, not causal gates
- MDE 草稿：baseline primary 76 imp / 0 clicks (PDP row 66 @12.36); early signal = PDP position into ≤10 sustained and clicks ≥1 in two independent equal-length PT windows; formal outcome = query×page clicks/imps/CTR/topmost_position
- 五态：SCALE | HOLD | FIX | STOP | INCONCLUSIVE per v2 §12.3: SCALE requires two independent windows same direction + comparison group not moving equally + protection intact + truth/inquiry quality no regression + human signoff; D28 never auto-SCALE
- 混杂：C109 event traffic (isolated, not merged)；D7 freeze lift；year-end season；price/MOQ truth change；SERP/algorithm update
- SERP：PENDING_APPROVED_SERP_CAPTURE (v2 禁止自动化 Google scraping；需合规人工/授权 SERP 记录)

### WP3-EN-CATALOG-BLOG-RFQ-BRIDGE — `/en/product/catalog-printing/`（observed main `/en/blog/catalog-printing-china-supplier-guide/`）

| query | 组 | 词总曝光 | 词总点击 | CTR | 分行（页 曝光 @位次） |
|---|---|---:|---:|---:|---|
| `china catalog printing` | primary | 96 | 0 | 0.0% | /en/blog/catalog-printing-china-supplier-guide/ 83 @13.46; /en/product/catalog-printing/ 11 @21.82; /zh-hk/services/catalog-printing-china/ 2 @39.50 |
| `catalog printing china` | secondary | 44 | 0 | 0.0% | /en/blog/catalog-printing-china-supplier-guide/ 41 @15.83; /en/product/catalog-printing/ 3 @33.33 |
| `catalogue printing china` | secondary | 34 | 0 | 0.0% | /en/blog/catalog-printing-china-supplier-guide/ 21 @17.14; /en/product/catalog-printing/ 13 @27.46 |
| `catalogs printing china` | secondary | 10 | 0 | 0.0% | /en/blog/catalog-printing-china-supplier-guide/ 6 @19.17; /en/product/catalog-printing/ 4 @41.75 |
| `bulk catalog printing` | protected | 31 | 0 | 0.0% | /en/product/catalog-printing/ 31 @23.71 |
| `wholesale catalog printing` | protected | 25 | 0 | 0.0% | /en/product/catalog-printing/ 25 @26.88 |

- 比较 URL（未改比较组，2–5 个）：`/en/product/catalog-printing/`、`/en/category/books/`、`/en/product/perfect-bound-books/`、`/en/blog/flyer-printing-guide/`
  - `/en/product/catalog-printing/`：桥接落点 PDP；本轮非正文改写目标（若未来轮改 PDP 须重新登记比较组）
  - `/en/category/books/`：同印品类 category（未改）
  - `/en/product/perfect-bound-books/`：同印品 sibling PDP（未改）
  - `/en/blog/flyer-printing-guide/`：同站 en 长文 Blog（未改，作季节对照）
- 切片：NOT_AVAILABLE_IN_2026-12-26_EXPORT (csv has only query,page,clicks,impressions,ctr,position; country/device/search_type must be pulled from same-slice export at execution; never infer)
- 窗口：baseline = GSC 28d effective 2026-11-28..2026-12-24 (27 data days, actual_data_end 2026-12-24); post window = equal-length complete PT days after deploy; D7/D14/D28 are observation nodes, not causal gates
- MDE 草稿：baseline primary 96 imp / 0 clicks (Blog row 83 @13.46; PDP 11 @21.82); primary outcome = Blog row query×page position/clicks; bridge click = secondary only (never an order); early signal = Blog position into ≤10 or clicks ≥1 in two windows
- 五态：SCALE | HOLD | FIX | STOP | INCONCLUSIVE per v2 §12.3: SCALE requires two independent windows same direction + comparison group not moving equally + protection intact + truth/inquiry quality no regression + human signoff; D28 never auto-SCALE
- 混杂：PDP title/body not changed；catalogue/catalogs spelling variants not separate pages；D7 freeze lift；holiday season；SERP/algorithm update
- SERP：PENDING_APPROVED_SERP_CAPTURE (v2 禁止自动化 Google scraping；需合规人工/授权 SERP 记录)

### WP4-EN-ADHESIVE-SPEC-RFQ — `/en/product/adhesive-posters/`（observed main `/en/product/adhesive-posters/`）

| query | 组 | 词总曝光 | 词总点击 | CTR | 分行（页 曝光 @位次） |
|---|---|---:|---:|---:|---|
| `adhesive posters` | primary | 64 | 0 | 0.0% | /en/product/adhesive-posters/ 64 @11.14 |
| `self adhesive poster printing` | secondary | 15 | 0 | 0.0% | /en/product/adhesive-posters/ 15 @17.53 |
| `adhesive poster print` | secondary | 11 | 0 | 0.0% | /en/product/adhesive-posters/ 11 @15.55 |
| `adhesive poster printing` | secondary | 16 | 0 | 0.0% | /en/product/adhesive-posters/ 16 @30.88 |
| `peel and stick posters wholesale` | secondary | 49 | 0 | 0.0% | /en/product/adhesive-posters/ 49 @42.04 |

- 比较 URL（未改比较组，2–5 个）：`/en/product/a2-posters/`、`/en/product/outdoor-posters/`、`/en/category/posters/`
  - `/en/product/a2-posters/`：同 category posters sibling PDP（未改）
  - `/en/product/outdoor-posters/`：同 category posters sibling PDP（未改）
  - `/en/category/posters/`：同 category（未改）
- 切片：NOT_AVAILABLE_IN_2026-12-26_EXPORT (csv has only query,page,clicks,impressions,ctr,position; country/device/search_type must be pulled from same-slice export at execution; never infer)
- 窗口：baseline = GSC 28d effective 2026-11-28..2026-12-24 (27 data days, actual_data_end 2026-12-24); post window = equal-length complete PT days after deploy; D7/D14/D28 are observation nodes, not causal gates
- MDE 草稿：baseline primary 64 imp / 0 clicks (PDP 64 @11.14); 位次接近首页，clicks/CTR 为重要结果指标；early signal = position ≤10 sustained + clicks ≥1 in two independent windows
- 五态：SCALE | HOLD | FIX | STOP | INCONCLUSIVE per v2 §12.3: SCALE requires two independent windows same direction + comparison group not moving equally + protection intact + truth/inquiry quality no regression + human signoff; D28 never auto-SCALE
- 混杂：catalog module reuse (A→B dependency)；D7 freeze lift；year-end season；price/MOQ truth change；SERP/algorithm update
- 依赖判定：**LEARNING_DEPENDENCY_ON_CATALOG_PATH_A (保留 A→B)** — TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION write_scope ②: 若 PDP 行已进 ≤20 → 把同类「采购规格清单」模块单变量复用到 adhesive-posters PDP；即 adhesive 复用 catalog 的已验收模块；后果：adhesive 不能独立过门；必须等 catalog 路径 A 达预定学习门后方可开卡；不得把 catalog 效果算给 adhesive
- SERP：PENDING_APPROVED_SERP_CAPTURE (v2 禁止自动化 Google scraping；需合规人工/授权 SERP 记录)

## 3. ja WP5（7 词，只读保护）

| query | 目标页 | 簇 | v2 基线 |
|---|---|---|---|
| `ラベル 印刷 小ロット` | `/ja/product/small-batch-stickers/` | small-batch | 64 @8.05 / 68 |
| `ステッカー印刷 小ロット ロゴ` | `/ja/product/small-batch-stickers/` | small-batch | 19 @10.16 / 19 |
| `型抜きステッカー` | `/ja/product/die-cut-stickers/` | die-cut | 20 @7.55 / 20 |
| `透明ステッカー` | `/ja/product/transparent-stickers/` | transparent | 18 @2.17 / 18 |
| `食品パッケージ 製作` | `/ja/product/food-boxes/` | food-boxes | 17 @6.65 / 17 |
| `パッケージ 印刷 食品` | `/ja/product/food-boxes/` | food-boxes | 16 @5.06 / 16 |
| `防水ステッカー` | `/ja/product/waterproof-stickers/` | waterproof | 31 @14.00 / 31 |

- 状态：DRAFT_READ_ONLY_PROTECT_ONLY；SERP：PENDING_APPROVED_SERP_CAPTURE (same-country / same-device)
- 备注：本批只做保护与只读基线；不先改 title；中文质量修复未完成前不另开日语排名实验

## 4. 与 12-25 v2 战略基线的差异（窗口滚动，非因果）

- 12-25 战略用 GSC 12-25 包（actual_data_end 12-23）；本包用 12-26 新包（actual_data_end 12-24）。数字随窗口滚动小幅变化，属正常：
  - 食品包裝印刷：417→425 imp；PDP 213 @13.80→215 @13.78
  - doujinshi printing：70→76 imp；PDP 60 @12.77→66 @12.36
  - china catalog printing：101→96 imp；Blog 86 @14.17→83 @13.46；PDP 15 @21.87→11 @21.82
  - adhesive posters：64→64 imp；PDP 11.80→11.14
- 后续所有 D7/D14 复测以「执行时点的 actual_data_end」为准，不与本基线混窗比较。

## 5. 本批机器证据

- `docs/assets/2026-12-26/batch-r2-baseline-pack.json`（四卡 + wp5 全量基线、比较组、切片、MDE、五态）
- `docs/assets/2026-12-26/batch-r2-baseline-rows.csv`（20 条 query 扁平表）
- `docs/assets/2026-12-26/build_batch_r2_baseline.py`（生成器，数据更新重跑）
- `docs/assets/2026-12-26/batch-r2-summary.json`
- 前批：`docs/2026-12-26-batch-r1-dynamic-pool-intent-review-and-protection-mapping.md`

## 6. 仍待完成（需合规源或授权）

- [ ] SERP 记录：WP1 food / WP2 doujin / WP3 catalog / WP4 adhesive / WP5 ja 5 簇的同国家同设备实际 SERP（需合规人工或授权 SERP 数据；本批不做自动化 Google scraping）。
- [ ] 切片补齐：country / device / search_type 三维（当前 query×page 导出无此维；执行前从同切片导出补齐）。
- [ ] 一切 `src/` 改动仍受 D7 冻结门（12-30 前不改实验页）与 K3 授权约束。
