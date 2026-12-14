# 2026-12-14 · D2 关闭（K3 确认 Q22 有效）· 纸袋 MOQ 100 → 10 全站可见面收口

VERDICT: PARTIAL
CONSUMED: K3 2026-12-14 回复「按建议执行」（对 12-14 夜间接续报告 §6 的建议：确认 Q22 有效 → 关闭 D2 → 剩余 6 处可清）| K3 2026-11-30 Q22「纸袋 10 个起」| `src/data/products.ts` 纸袋 6/6 `minQuantity: 10` | `.hermes/reports/2026-12-13-P0-004-residual-audit.json`（64 处源清单）| `2026-12-14-ZP-k3-review.md`（live 6 处，zh 3/en 2/ja 1）| `.hermes/logs/commercial-truth-decisions-2026-12-14.json`
DELIVERED: commit `0c1afbc8`（17 文件，+155/−46）· 纸袋 MOQ 100→10 收口 40 处（3 语可见面：组件 / 采购资产 / 物料表 / FAQ / PDP 正文 / 标题 / Header / services 卡 / ja price-table）· `CT-20261214-D2-CLOSED` 决策档 · queue 卡 `FIX-20261214-PAPERBAG-MOQ-Q22-ALIGN`(DONE) · ledger `EXP-1214-PAPERBAGS-MOQ-ALIGN` · 契约 §〇之三 真值表
NEXT: ① sku-seo-data 纸袋条目（改 `zprintpro-sku-seo-data.csv` + `node scripts/csv-to-sku-seo.mjs --apply`，SOP-5）② blog-data 31 处 + blog-posts.ts 纸袋 100-MOQ（博客车道）③ 12-15 D7（只 MEASURE）④ 12-15 12:05 k3 / 18:07 watchdog 是 DSH 收尾修好后的第一次自然轮

数据来源:
- 真值：K3 2026-11-30 Q22（`.hermes/logs/2026-11-30-ZP-daily-content.md`）、`src/data/products.ts` 纸袋 6 SKU `minQuantity: 10`、K3 2026-12-14「按建议执行」→ `.hermes/logs/commercial-truth-decisions-2026-12-14.json`
- 处数：`.hermes/reports/2026-12-13-P0-004-residual-audit.json`（64 处基线）+ 本批逐处编辑；复核扫描 `.hermes/tmp/scan_paperbag_moq.py`
- 部署：`origin_ssh/main` = `0c1afbc8`；CF Pages check-run 见 GitHub run 151650900900

---

## 1. 裁决（K3 2026-12-14）

「按建议执行」= 接受建议：**确认 Q22 仍有效 → 关闭 D2 → 剩余 6 处可清**。
⇒ 纸袋 MOQ 真值 = **10**（6 个纸袋 SKU，三语一致）。100 / 250 等仅作数量/价格阶梯或有误，不得再当「待拍板」。
记录：`CT-20261214-D2-CLOSED`。

## 2. 本批对齐（单变量：纸袋「最低起订量」语义）

| 文件 | 处 | 变化 |
|---|---:|---|
| `src/data/procurement-assets.ts` | 3+1 | 纸袋数量档 100 個起 / MOQ 100 pcs / 100 個から → 10（+ 注释） |
| `src/data/category-conversion-blocks.ts` | 4+1 | 物料表 4 行常用批量 100/250 → 10；FAQ「白卡紙袋同銅版紙袋約 250 個起」→「紙袋全部 10 個起」 |
| `src/components/CategoryPillarContent.tsx` | 1 | MOQ 卡新增 `paper-bags` 分支（stickers 10 / **paper-bags 10** / 其余品类仍 100） |
| `src/components/category/CategorySharpHooks.tsx` | 9 | 纸袋 3 场景（服飾/婚慶/烘焙）× 3 语：100/50 → 10 |
| `src/lib/h1-builder.ts` | 2 | paper-bags 默认钩子 `100個起` / `100枚から` → `10個起` / `10枚から` |
| `src/data/category-seo-content.ts` | 3 | en price bands：kraft/white card/gift bags 100 pcs → 10 pcs |
| `src/data/products-content.ts` | 12 | en 9 处 `100-bag MOQ` → `10-bag MOQ`；ja 3 处 `100 枚からご注文可能` → `10 枚から` |
| `src/data/product-faqs.ts` | 3 | en：from 100 units → 10；White card / Gift bags 100 MOQ → 10 |
| `src/data/buying-guides.ts` | 2 | zh/ja 纸袋 FAQ「100 個起訂 / 100 個から」→ 10 |
| `src/components/layout/Header.tsx` | 1 | kraft-paper-bags featured desc「100個起訂」→ 10 |
| `src/app/[locale]/services/page.tsx` | 1 | 纸袋服务卡 meta 三语 100 → 10 |
| `src/app/[locale]/product/[slug]/page.tsx` | 1 | 纸袋指南卡标题三语 100 → 10 |
| `src/data/price-tables/ja/paper-bags.json` | 1 | 描述「100個から」→ 10（zh/en 已是 10） |

**未动**（避免越界）：其他品类的 100 MOQ（包裝盒/信封/利是封…）、数量阶梯 500/1,000/2,000/3,000/5,000、任何价格、title 长度规则、canonical/路由。

## 3. 校验（实跑）

- `check-encoding.js`（17 个 staged 文件全 UTF-8 LF）→ exit 0
- `npx tsc --noEmit` → exit 0
- `gsc-leak-guard` → 0；`check-brand-mentions --strict` → A 类 0；`blog-data-integrity-guard` → 3 檔过
- pre-commit：反审门童 v1 全过 / 5 道门童 0 red / DoD / Encoding / Simplified Chinese 通过
- 复核扫描 `.hermes/tmp/scan_paperbag_moq.py`：剩余命中 = sku-seo-data 5（纸袋条目，待 CSV 重生成）+ blog-data（跳过，待博客车道）+ 其他品类误报（packaging/envelopes/red-packets，合法 100）

## 4. 部署与线上复核

- `origin_ssh/main` = `0c1afbc8`（20:43 推送）
- `node scripts/verify-deploy.mjs 0c1afbc8` → **CF Pages success**（20:47:13，run 151650900900）
- 线上三语 `/zh-hk|en|ja/category/paper-bags/` 逐页计数（20:47，HTTP 200）：
  - zh `100 個起` / `100個起` / `100 張起印` / `100張起印` = **0**
  - en `MOQ 100` / `100 MOQ` / `From 100 pcs` / `100 pcs minimum` / `100-bag MOQ` / `100-piece minimum` = **0**
  - ja `100枚から` / `100 個から` / `100 個からご注文可能` = **0**
- 说明：这是生产者自探（SELF_PROBE_PASS），**独立验收仍须 ZP-k3-review**；且仅证明「纸袋类目页可见面的 MOQ 100 已清零」，不等于 SKU SEO 数据 / 博客正文 / 其他页面已清零（见 §5）。

## 5. 剩余（不夹带）

1. **sku-seo-data.ts 纸袋条目**：属派生文件（SOP-5）。`description` 的 `100-MOQ | Free Design | 10 MOQ` 自相矛盾、`body` 的 `Pricing is transparent: 100-piece minimum` → 必须改 `zprintpro-sku-seo-data.csv` 再跑 `node scripts/csv-to-sku-seo.mjs --apply`。**不在本批手搓**。
2. **blog-data/*.json 31 处 + `src/data/blog-posts.ts`**：文章正文/摘要里的纸袋 100-MOQ 表述（含「1,000+補貨」「100-500 價格表」等需逐句判定的句子）→ 博客车道，一篇一跑。
3. 以上补完后用同一扫描重跑复核；届时纸袋 100-MOQ 可见面应为 0。
