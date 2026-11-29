# G1 候选卡：en `small batch sticker printing`（2026-11-30，WAITING_WINDOW）

> 依据：战略文件 §7.2 第 4 行（en small-batch → en PDP）+ K3 2026-11-30「下一个 G1 候选」。
> 状态：**WAITING_WINDOW**。P0-5 真值已上线，但按单变量纪律，**等 `design-file-specs` 的 7 天结果（2026-12-07）后再决定是否部署**，不与它同窗。
> 基线：GSC 28 天窗 2026-10-30–11-26，`gsc-2026-11-28-four-window-analysis.json`。

---

## 1. 基线（两个词必须分开判读）

| 查询 | 展示 | 点击 | 位置 | 角色 |
|---|---:|---:|---:|---|
| `small batch sticker printing` | **20** | **0** | **6.25** | 本卡 G1 目标（近首页、低展示） |
| `small batch stickers` | 63 | 0 | 14.98 | 同簇 G2，不在本卡同窗改 |

> n=20 低于 `n<30` 纪律：7 天只能作方向预警，**14/28 天**才做判读。不能把两个拼写当同一实验。

---

## 2. 当前页与问题假设

- URL：`https://zprintpro.com/en/product/small-batch-stickers/`
- 当前 title（CSV/线上一致）：
  `Small Batch Stickers from $0.45 | 10pcs | ZprintPro`（半角当量 **51**）
- 当前 description：
  `Custom small batch stickers from 10 pcs at $0.45/pc (A4 paper/kraft sheet; vinyl and foil priced higher). No setup fees. Waterproof PVC / BOPP / coated paper, ...`
- 问题假设：目标查询是 **`small batch sticker printing`**（含 `printing`），当前 title 只有 `Stickers`，没有 exact phrase；在 pos 6.25 的零点击中，标题与查询的词面错位是一个可检验原因。

---

## 3. 单变量（Title only）

**只改 EN SEO title**，description / H1 / 首屏 / 价格不动（P0-5 已把真值统一，改了会混变量）。

### 候选 A（建议）

`Small Batch Sticker Printing $0.45+ | 10 Pcs | ZprintPro`

- 半角当量 **56**（目标区 50–57，`title-equiv.js` 实测）
- 含 exact query `Small Batch Sticker Printing`
- `$0.45+` 表示 from（10 pcs 纸/Kraft $0.45；Vinyl $0.60），比裸 `$0.45` 不误导
- `10 Pcs` 对齐 MOQ 10

### 候选 B（对照，不并行）

`Small Batch Sticker Printing $0.45 | 10 Pcs | ZprintPro`（当量 55，价格无 `+`，更短但可能被读成统一价）

**文件**：`zprintpro-sku-seo-data.csv` 的 `SEO标题(EN)` 行（slug `small-batch-stickers`）→ `node scripts/csv-to-sku-seo.mjs --apply` → `src/data/sku-seo-data.ts`。
**门禁**：`node scripts/guards/title-v5-guard.js`（HARD=0）、`title-equiv.js` 当量 56、encoding、brand、gsc-leak。

---

## 4. 部署窗口与验收

| 项 | 规则 |
|---|---|
| 最早部署 | **2026-12-07**（design-file-specs 7 天读数完成）后，独立 commit |
| 不同窗 | 不与 design-file-specs、食品包裝、品类 H1 批同窗 |
| 7 天 | 只作方向：展示不低于 20×80%=16；CTR 是否 >0 |
| 14 天 | 有效点击 ≥2、位置不显著恶化（不超 +3） |
| 28 天 | 与 `small batch stickers` 分开判读；固定 cohort 方向改善才 HOLD/SCALE |
| 停止 | 展示掉 >20% 或位置掉 >3 → 回滚 title；连续两个窗口无变化 → 换 description，不反复改 title |

**不承诺**：不承诺首页、不承诺询盘率；GSC 只覆盖展示/点击/CTR/排名。

---

## 5. 数据来源

- `重要文件/gsc-2026-11-28-four-window-analysis.json`（`small batch sticker printing` 20 imp / 0 clk / 6.25；`small batch stickers` 63 / 0 / 14.98）
- `zprintpro-sku-seo-data.csv`（slug `small-batch-stickers` 当前 EN title/desc）
- `src/data/products.ts` ST-004（minQuantity 10 / basePrice_en 0.45）
- `docs/2026-11-30-p0-5-truth-batch-1-72h-quoteform-cart-sticker-home.md`（真值已上线）
- `scripts/guards/title-equiv.js`（候选 A 当量 56 实测）
