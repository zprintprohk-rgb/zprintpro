# 2026-12-22 · P0-1 + P0-4 批 3 真值卫生执行记录（4 页收口 + 50-poster 族）

> 基准：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md`（最新，取代 12-13 战略文件）
> 本轮按该报告 §5 P0 表「最优推荐优先顺序」推进：P0-3 已于 12-20 收口（探针 12/12 PASS），本轮执行 **P0-1（4 页真值卫生收口）+ P0-4（50-poster 无源折扣族）合批**。
> 状态：`src/` 已 commit + push → CF Pages **PASS / live**（run 157053905428）→ 线上探针 **11/11 PASS**（见 §5）。

---

## 1. 结论先行

| 项 | 结果 |
|---|---|
| Commit | `c585f1bf`（fix(truth): P0-1 + P0-4 batch3） |
| Push | `e779526e..c585f1bf` main → main（`scripts/safe-push.mjs`，门童全绿） |
| 改动面 | 6 文件（5 × `src/data/*.ts` + `zprintpro-sku-seo-data.csv`），+67 / −79 |
| 源码断言 | `.hermes/tmp/verify-batch3-src-20261222.py` **39 PASS / 0 FAIL**；`npx tsc --noEmit` exit 0 |
| CF Pages | ✅ `verify-deploy.mjs` PASS — deploy is live（run `157053905428`） |
| 线上探针 | ✅ **11/11 PASS**（`.hermes/tmp/verify-batch3-online-20261222.py`，2026-12-22） |

**数据来源**:
- `.hermes/logs/commercial-truth-decisions-2026-11-13.json` — CT-D2 / CT-D3 / CT-D6（2026-12-22 读数）
- `src/data/products.ts` — minQuantity 真值：food-boxes 100 / transparent-stickers 10 / removable-stickers 10 / small-batch-stickers 10 / outdoor-posters 1 / display-posters 1 / adhesive-posters 1（2026-12-22 读数）
- 重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md — §4-2 NEXT ② + §5 P0-1/P0-4（2026-12-20）
- `.hermes/tmp/weekly-2026-12-18-live/aeo-extract.json` — 12-18 线上快照（矛盾词基线计数）
- 校准状态：**已校准**（2026-12-22 源码断言 + 线上探针，commit c585f1bf）

---

## 2. 修了什么（逐页）

### 2.1 en small-batch — A4 HK$ 阶梯 vs 10 pcs 口径（CT-D3）

| 位置 | 修前 | 修后 |
|---|---|---|
| `products-content.ts` small-batch `longDescriptionEn` | `<h3>Small-Batch Sticker Unit Price Gradient (Real Quote-Engine Rates)</h3>` + A4-sheet HK$38 阶梯表（10 sheets HK$89/sheet…）+ "How to read it… MOQ is 10 stickers per design" | **整段删除**（CT-D3：en = 10 stickers/pcs per design USD 口径；zh A4-sheet 产品 KEEP_SEPARATE 不继承） |
| 同块 L2016 | "A 10-sticker sheet-based start supports boutique iteration." | "A 10-sticker-per-design start supports boutique iteration." |
| `products.ts` small-batch `descriptionEn` | "Minimum A4 size order, no bulk inventory pressure. …" | "From just 10 stickers per design, no bulk inventory pressure. …" |
| `product-faqs.ts` small-batch en FAQ | "10 pcs (A4-sheet pricing; a 10-pc run is proofing grade…" | "10 pcs per design (a 10-pc run is proofing grade…" |

### 2.2 50-poster 族（en outdoor / display / adhesive，P0-4）

引擎/产品真值：三 SKU `minQuantity=1`（`products.ts`）；折扣 25%/35% 无 SKU+数量绑定来源（CT-D6）；3-5 天为无条件承诺（CT-D2/D6 → quote-confirm）。

| 位置 | 修前 | 修后 |
|---|---|---|
| 三块 `Why Choose` li ×3 | `<li><strong>Low MOQ with Volume Discount:</strong> 50-poster minimum, 25% off at 250+, 35% off at 1,000+.</li>` | `<li><strong>Low MOQ:</strong> From 1 poster — volume pricing confirmed at quote.</li>` |
| outdoor 引言 | "50-poster MOQ, 3-5 day production, custom sizes up to A0." | "1-poster MOQ, production timing confirmed at quote, custom sizes up to A0." |
| display 引言 | "50-poster MOQ for standard sizes, custom MOQ varies." | "1-poster MOQ for standard sizes; custom sizes quoted per spec." |
| adhesive 引言 | "50-poster MOQ, 3-5 day production." | "1-poster MOQ, production timing confirmed at quote." |
| 三块 Use Cases 叙述 | "our 50-poster minimum …" ×3 | "our 1-poster minimum …" ×3（display 句同步去掉 "and fast production"） |

### 2.3 zh food-boxes（+ 同页 en/ja 一致性）

| 位置 | 修前 | 修后 |
|---|---|---|
| `category-seo-content.ts` packaging 胶袋 FAQ（zh/en/ja） | "免費 2 小時打稿" / "free 2-hour proof" / "10 個から、無料 2 時間校正" | "1 小時內免費數碼打稿" / "free digital proof within 1 hour" / "100 個から、1 時間以内に無料デジタル校正"（MOQ 同步 100） |
| `product-faqs.ts` L338-340 同款 FAQ | 同上 | 同上 |
| `products.ts` food-boxes `description` | "…3-5天交貨。適配行業…" | "…交期以報價確認。適配行業…" |
| `products.ts` food-boxes `features` | `【免費刀模】天地蓋、書型盒、折疊插口盒結構設計` | `【結構設計】天地蓋、書型盒、折疊插口盒結構設計（刀模費用按報價確認）`（与 10-28 详情段口径一致） |
| `product-faqs.ts` 共用 packaging 打样 FAQ（zh/en） | "確認樣板後3-5個工作天可批量生產。" / "Bulk production takes 3-5 working days after sample approval, with 2-4 day DHL / FedEx delivery to the US." | "確認樣板後生產交期以報價確認。" / "Bulk production timing after sample approval and delivery are confirmed at quote." |
| `sku-seo-data.ts` food-boxes body（zh/en/ja） | 3-5 個工作天 / 3-5 business days / 3-5営業日、24 小時打稿、24時間校正 ×3 处 | 生產交期以報價確認 / production timing confirmed at quote / 生産・納期は見積時に確認；急件 "檔期與附加費按報價確認" |
| CSV food-boxes desc（zh/ja） | "3-5 個工作天出貨" / "3-5営業日で出荷" | "生產交期以報價確認" / "納期は見積時に確認" |

### 2.4 zh transparent-stickers（+ 同页 en/ja）

| 位置 | 修前 | 修后 |
|---|---|---|
| CSV transparent desc（zh/ja） | "5-7 個工作天交貨" / "5-7営業日発送" | "生產交期以報價確認" / "納期は見積時に確認" |
| `product-faqs.ts` transparent FAQ ×2（zh/en/ja） | "檔案確認後標準 3-5 個工作天"、"標準 3-5 個工作天；…" 等 | "生產交期以報價確認" / lead time confirmed at quote / 納期は見積時に確認 |
| `sku-seo-data.ts` transparent body（zh/en/ja） | 5-7 個工作天 / 5-7 business days / 5-7営業日 + 24h/2-day rush | 生產交期以報價確認 / confirmed at quote / 見積時に確認（3 语同页一致） |
| `products-content.ts` transparent en 块 | "100-sticker MOQ" ×2、"100 stickers." FAQ、3-5 business days FAQ、unsourced 15/25/35% 阶梯 | "10-sticker MOQ"、"10 stickers per design"；生产/加急 timing → confirmed at quote；阶梯改 "volume pricing confirmed at quote" |
| CSV transparent `H1(EN)` | "Transparent Stickers 100+ \| ZprintPro" | "Transparent Stickers 10+ \| ZprintPro"（与 title 10 MOQ / minQuantity 10 一致） |

### 2.5 zh removable-stickers（+ 同页 en/ja）

| 位置 | 修前 | 修后 |
|---|---|---|
| CSV removable desc zh | "可移貼紙/不殘膠貼紙 100 張起。…3-5 個工作天交貨" | "可移貼紙/不殘膠貼紙 10 張起。…生產交期以報價確認"（title 10個起 / minQuantity 10） |
| CSV removable desc en | "100-MOQ, 90-day removal" | "10-MOQ per design, 90-day removal" |
| CSV removable H1 en | "Removable Stickers 100+ \| No Residue \| ZprintPro" | "Removable Stickers 10+ \| No Residue \| ZprintPro" |
| CSV removable desc ja | "100枚〜、3-5営業日で全国配送。" | "10枚〜、納期は見積時に確認、全国配送対応。" |
| `sku-seo-data.ts` removable body（zh/en/ja） | 3-5 個工作天 / 100-piece minimum / 100 stickers minimum / 100 枚から ×3 / 3-5 営業日 / 45-48h 急件 | 10 張/10 pcs/10 枚 truth；timing → 以報價確認 / confirmed at quote / 見積時に確認；"50 枚まで" 改 "別途ご相談" |
| `products-content.ts` removable en/ja 块 | "100-sticker MOQ, with same-day…" li、MOQ 100 枚、標準納期 5-7 営業日、特急 2-3 営業日、500 枚 (+15%) 阶梯、当日デジタル色校正 | 10-sticker/10 枚；timing/discount/proof → confirmed at quote / お見積り時に確認 |
| `product-faqs.ts` removable FAQ ×2（zh/en/ja） | "標準 3-5 個工作天" / "常規 3-5 個工作天" 等 | "生產交期以報價確認" / lead time confirmed at quote / 納期は見積時に確認 |

---

## 3. 裁决依据（CT 台账原文要点）

- **CT-D2**（stickers_and_flyers, zh-hk）：`outdoor_removable_100_moq` = DELETE_OR_REPLACE（"Remove unsupported category-wide 100; use the matching removable/outdoor SKU value"）；`proof_production_transport` = CONDITIONAL（"remove unconditional same-day, 2-3/5-7-day and same-day-proof promises"）。
- **CT-D3**（en_small_batch_stickers）：`moq` = 10 stickers/pcs per design；`from_price` = USD 0.55（spec/quantity 限定）；`zh_a4_sheet_product` = KEEP_SEPARATE（zh HK$38-120/A4 保留，en 不继承）。
- **CT-D6**（legacy_blog_claims）：`prices_discounts_moq` = 只保 SKU+规格+数量绑定价格，无源折扣删除。

---

## ⚠️ 4. CT-D1 冲突提醒（需 K3 复核，不静默覆盖）

- CT-D1（11-13 台账）`a1_offset` = **KEEP base_price_hkd 20**（evidence: "K3 2026-10-30 three-product-line decision"）；`a1_inkjet_substrate` KEEP 45-56。
- 但 12-13 / 12-20 两轮报告的 D1 裁决 & 12-20 批 2（`f95b11eb`）按「引擎真值」把 zh/en/ja posters meta 的 A1 价对齐为 **HK$45 / $3.70 / ¥580**（`src/lib/price-data.generated.ts` 只有噴繪 A1，无柯式 A1 config），并删 a1 PDP「柯式/Offset A1 HK$20」幻影行。
- 冲突口径：CT-D1 说柯式 A1 HK$20 = KEEP（K3 10-30 三产品线拍板），本轮及批 2 的修法 = 以引擎为准（引用 K3 12-18 授权执行）。
- **提醒 K3**：① 若工厂确有柯式 A1（≈20 元档）→ 正确修法是**引擎补档**而非删文案，需 K3 确认；② 若确认无柯式 A1 档 → 请更新 CT 台账 `a1_offset` 为 DELETE/RETIRE 以消除双口径。在此之前本轮不改动引擎/不再回滚批 2 定价。

---

## 5. 验证

### 5.1 本地/源码

- `node scripts/check-encoding.js`（钩子内）+ `npx tsc --noEmit` → exit 0（基线 0）
- pre-commit 反审门童：0 red / orange/yellow 全 shadow 不拦
- `scripts/csv-to-sku-seo.mjs`（增量合并生成器）断言 A-E PASS：key 84 守恒、ts-only 逐字保留、字节级变化 3 块（food-boxes / removable-stickers / transparent-stickers）
- `.hermes/tmp/verify-batch3-src-20261222.py`：全部 PASS（0 FAIL）

### 5.2 CF Pages

- `node scripts/verify-deploy.mjs`（c585f1b）→ **PASS — deploy is live**（run `157053905428`）

### 5.3 线上探针（`.hermes/tmp/verify-batch3-online-20261222.py`，11 项）

- **11/11 PASS**（2026-12-22，首轮 zh transparent 命中旧边缘缓存 10/11，复跑稳定后 11/11）：
  - PASS en small-batch A4 block gone
  - PASS zh food-boxes 2h/3-5/刀模 cleared
  - PASS ja food-boxes 3-5 cleared
  - PASS zh transparent 5-7/3-5 cleared
  - PASS en transparent 100-sticker cleared
  - PASS zh removable 100 張 cleared
  - PASS en removable 100 MOQ cleared
  - PASS ja removable 100 MOQ cleared
  - PASS en outdoor-posters 1-poster truth
  - PASS en display-posters 1-poster truth
  - PASS en adhesive-posters 1-poster truth

---

## 6. P0 表状态（12-20 报告 §5）

| # | 动作 | 状态 |
|---|---|---|
| P0-1 | 真值卫生剩余 4 页收口 | ✅ 本轮完成（commit c585f1bf） |
| P0-2 | daily/watchdog 错峰 | ⏳ host 动作（需改 DSH schedule；C 盘写入按 §0.26.0 需 K3 同意，见 §7） |
| P0-3 | 批 2 探针 v2 复跑至 12/12 | ✅ 12-20 已收口（12/12 PASS） |
| P0-4 | 50-poster 无源折扣族真值对齐 | ✅ 本轮完成 |
| P0-5 | xlsx 三窗供给修复 | ⏳ host 动作（GSC 工作簿导出为 K3/ops GSC UI 动作，见 §7） |

---

## 7. P0-2 / P0-5 host 动作（待 K3；附精确建议）

### P0-5 xlsx 三窗（72h 门 BREACHED 自 12-06）
- 现状：`GSC数据/` 最新工作簿导出 `2026-12-06 14:22`（24h/7d/28d × 三站 × 关键词/网页 = 21 个 xlsx）。
- 事实：这批 xlsx 为 **GSC UI 工作簿导出**（12-09..12-21 全缺）；API 侧 12-20 bundle 已新鲜（`scripts/fetch_gsc_data.py` 12-20 成功，3,112 行/89 点击/23,275 曝光，窗 11-22..12-19，sha256 786018fb…）。
- 结论：API 档**不能代替**工作簿三窗（12-11 weekly 已裁决：xlsx 文件新鲜 ≠ API 平面新鲜，两者口径不同）。需 **K3 在 GSC UI 导出 24h / 7d / 28d 工作簿**（或授权我们按 GSC UI 模板从 API 生成同构 xlsx 并标注来源为 API）。
- 建议：K3 导出后放 `GSC数据/`（保持现有命名 `<地区><窗口>关键词/网页数据…-<日期>.xlsx` + 三站点汇总），72h 门自动转绿。

### P0-2 daily/watchdog 错峰
- 现状（DSH schedule 五实体，`C:\Users\Administrator\.dsh\storages\schedule.json` 只读确认）：watchdog `BYHOUR=18;BYMINUTE=7`，daily `BYHOUR=18;BYMINUTE=17`（同 Asia/Shanghai），间隔 10 min；watchdog 单轮持锁可达数分钟（12-20 23:43:18→23:46:43，且曾 2 次致 daily preflight exit=10 BLOCKED）。
- 建议（二选一，host/DSH 侧改 rrule）：
  1. **watchdog 后移**：`BYHOUR=19;BYMINUTE=7`（保留 daily 18:17）→ 两 lane 相隔 50 min，watchdog 仍能审完 daily 当轮产物；
  2. 或 daily 提前到 17:37、watchdog 保持 18:07。
- 说明：该修改落在 `C:\Users\Administrator\.dsh\`（C 盘写入按 §0.26.0 需 K3 同意），本轮未动，留待 K3 执行或授权。

---

## 8. 观察项（留待下一批，不在本轮扩面）

- `category-conversion-blocks.ts:191` 流程步骤 "廠房直接印刷，平均 2.3 日出貨"（无来源平均值，CT-D2 statistics 族）—— 渲染在多个贴纸 PDP。
- `products-content.ts` waterproof-stickers en 块仍为 "100-sticker MOQ"（与同 SKU title「10個起印」潜在不一致）—— 待核对 minQuantity/标题真值后同族处理。
- `en` small-batch 相关产品卡片 `CategoryPillarContent.tsx:158` "5-7 天交期" 等全局徽标（不限本 4 页）。
