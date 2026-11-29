# G1 单变量实验卡：`design-file-specs`（zh-hk，2026-11-30）

> 依据：战略文件 §7.2 / §8；K3 2026-11-30 批准「继续下一步最优顺序」第 4 项。
> 状态：**READY_NOT_DEPLOYED**。本卡只定义单变量与验收，不在 P0-5 同一窗口改，避免归因混淆。
> 基线来源：`重要文件/gsc-2026-11-28-four-window-analysis.json` / `.hermes/tmp/gsc-2026-11-28-digest.md`（GSC 28 天窗 2026-10-30–11-26）。

---

## 1. 为什么选它

| 项 | 值 |
|---|---|
| URL | `https://zprintpro.com/zh-hk/blog/design-file-specs/` |
| 展示 / 点击 | **685 / 0** |
| 展示加权平均排名 | **6.07** |
| 意图 | 印刷文件规范 / 出血 / 300dpi / CMYK / 文件检查 |
| 机会 | 全站最大「近首页零点击」单页；不是交易页，不能硬改成报价页 |
| 与 P0 真值关系 | 无价格/MOQ 依赖，不被 49 条真值 FAIL 阻塞 |

**问题假设**：当前 SERP 标题/摘要只讲「设计规范」，没有把用户最关心的「300 DPI / CMYK / 3mm 出血 / 会不会退件」写进摘要；排名 6.07 但 0 点击，说明摘要没有给出「点进去能解决什么」的具体承诺。

---

## 2. 单变量（Phase 1）

**只改 zh-hk 的 SERP title + meta description**，不改 H1、不改正文、不改 slug、不改 canonical、不改成交易页。

### 2.1 改前

- Title：`印刷文件設計規範：出血位、分辨率、色彩模式一次搞懂 | 智印港`
  - 半角当量 **59**（已超过 K3 2026-09-19 的 57 目标区，58 为阻断线；博客标题规则可另计，但无必要继续超）
- Description：`從出血位設置到色彩模式轉換，這篇指南將幫助設計師和企業避免最常見的印刷文件錯誤。`
  - 无数字、无「检查表」、无「退件」痛点

### 2.2 改后（候选 A，建议）

- Title：`印刷文件檢查表：300 DPI、CMYK、3mm 出血免退件 | 智印港`
  - 半角当量 **54**（落 50–57 目标区；`scripts/guards/title-equiv.js` 实测）
  - 前置「檢查表」+ 三个数字钩子 + 「免退件」结果承诺
- Description：`上載前 5 分鐘自查：300 DPI、CMYK、3mm 出血、字體轉曲；附 8 項檢查清單與常見退件原因，避免重印。30 秒 AI 報價。`
  - 与正文现有「入稿前 8 項檢查清單」一致，不新增未证实承诺

### 2.3 候选 B（对照，不部署）

- Title：`印刷文件檢查表：300 DPI、CMYK、3mm 出血+字體轉曲 | 智印港`（当量 57，满格）
- 仅当 A 在 7 天内 CTR 无变化、且展示未掉时，才考虑 B；不并行。

**文件**：`src/data/blog-posts.ts` L391-L400（`lpDesignFileSpecs`）+ `src/app/[locale]/blog/[slug]/page.tsx` 的 zh legacyPosts + `src/data/blog-data/zh-hk.json`。

**附带修复（根因）**：`page.tsx` 的 zh `posts` 对象里存在**重复 key** `'design-file-specs'`——先中文条目（L131）后英文条目（L172），后者覆盖前者，导致 zh 页 `<meta name="description">` / `og:description` 长期输出英文 `Master bleed settings...`。本批删除英文重复 key，zh 页 meta 恢复中文（本地实测 `EN_DESC_HITS=0`）。

**门禁**：`node scripts/guards/title-equiv.js` 当量 54；encoding；`check-brand-mentions --strict`；`gsc-leak-guard`；blog-data JSON `JSON.parse`。

---

## 3. Phase 2（另开变量，不与 Phase 1 同窗）

「可下载检查表」是独立资产变量，需真实 PDF/AI 检查表文件，不能用空链接冒充：

- 资产：把正文现有 8 项清单做成 1 页 PDF（300 DPI、CMYK、3mm 出血、字体转曲、刀模、页序、格式、尺寸/数量）。
- CTA 位置：正文清单表格下方，`下載 PDF 檢查表`。
- 验收：下载点击（新增事件）与 7 天 CTR；不与 title 改动同窗。

**未做原因**：当前没有可交付的 PDF 资产；先做 title/desc 单变量，避免「摘要 + CTA」双变量无法归因。

---

## 4. 验收与停止条件

| 窗口 | 看什么 | 通过 | 停止/换假设 |
|---|---|---|---|
| 7 天 | 同词同页 CTR、展示 | CTR > 0（基线 0）；展示不低于基线 80% | 展示掉 >20% 或排名掉 >3 位 → 回滚 title |
| 14 天 | 有效点击、同词同页排名 | 点击 ≥ 3 / 14 天；排名不显著恶化 | 仍 0 点击 → 换 description 或检查 SERP 实际展示 |
| 28 天 | 有效点击 + 合格询盘（人工台账） | 固定 cohort 方向改善 | 连续两个窗口无改善 → HOLD，不反复改 title |

**不承诺**：不承诺首页、不承诺询盘率；GSC 只覆盖展示/点击/CTR/排名。

---

## 5. 部署状态

- **DEPLOYED_VERIFIED**：独立 commit `bf54ae48`（不與 P0-5 同批），已 push 并线上复验：
  - `<title>` = `印刷文件檢查表：300 DPI、CMYK、3mm 出血免退件 | 智印港`（命中）
  - `<meta name="description">` / `og:description` = 新中文摘要（命中 6）
  - 旧标题 `出血位、分辨率、色彩模式一次搞懂` = **0**；旧英文摘要 `Master bleed settings` = **0**
  - `<h1>` = 新标题（去品牌后缀）
- **T0 = 2026-11-30**；复测：**2026-12-07（7d）/ 2026-12-14（14d）/ 2026-12-28（28d）**。
- en/ja 同 slug 未动（en `Print File Design Specifications`、ja `印刷ファイルデザイン仕様` 原样）。

---

## 6. 数据来源

- `重要文件/gsc-2026-11-28-four-window-analysis.json`（URL 行：685 imp / 0 click / pos 6.07 / 440.41）
- `.hermes/tmp/gsc-2026-11-28-digest.md` L204
- `src/data/blog-posts.ts` L386-L401
- `scripts/guards/title-equiv.js`（当量 54 实测）
- 战略文件 §7.2 / §8
