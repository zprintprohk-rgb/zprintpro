# PDP `og:title` 错位根因修复包 + 12-30 下午 K3 拍板执行回执

> 生成时间：2026-12-30 下午（K3 15:44「按最优推荐执行，同时最好是 PDP 做主承接页」拍板后）
> 队列/账本一致性：已更新 `strategy-task-queue.json`（均保留证据与历史 `k3_decision_brief`，关闭项标 `CLOSED_BY_K3` 写明 K3 拍板依据）。

---

## 一、本轮按 K3 拍板已执行并验收上线的内容

### 1. `removable=A-拆步` 第 1 步：removable PDP 真值源去绝对化（已上线，DOM 验收 3/3 PASS）
- 卡片：`P1-20261208-ZH-REMOVABLE-STICKERS`。
- 提交与部署：commit **`625facece175d690b34e1bd8681999c2b3d143bf`**，经 `safe-push.mjs origin_ssh` 一次合并推送（`8eb20204..625facec`，连同之前本地未推的 W1 验收文档与 k3 午间 GSC 数据一并带出，只触发 1 次构建），Cloudflare Pages **`success`**（`runs/163119885839`）。
- 精确范围（3 行净变更）：
  - `src/data/products.ts` 仅 `removable-stickers` 一个 SKU 的 `description` / `descriptionEn` / `descriptionJa` / `description_zh` 与 `features[0]`；
  - 同步改 `src/data/product-specs-i18n.ts` 中 `SPEC_I18N` 对应唯一映射键的 `zh-hk`/`en`/`ja` 值（该键全 `src/` 仅 `removable-stickers` 引用，且原英文也写了 `clean removal without residue` 绝对词，一并改成条件边界表述）。
- 为什么真改首屏又不碰 H1/title/meta：源码核实 `page.tsx:166` 合并 `products.ts` 后，`ProductPageV9.tsx:504` 在 H1 正下方直接渲染 `productDescription = getProductDescription(...)`（即 `products.ts` 的 `description*`）；而 `<title>`/meta 来自 `sku-seo-data.ts`，`<h1>` 来自 `sku-seo-data.ts` 的 `h1`（`page.tsx:180-183`）。实测证明四者完全独立。
- 本地门禁：`tsc --noEmit` exit 0、`check-brand-mentions --strict` 0 命中、`check-encoding --fix` 通过、pre-commit 门童 0 red。
- 线上真实 DOM 验收（剥离 `<script>` 排除 RSC Flight 数据块后断言，`docs/assets/2026-12-30/removable-step1-live-verification.json`）：
  - 三语 removable PDP 的 `<title>`、`<h1>`、`meta description`、`og:title` 与改动前基线 **100% 不变**（证明未混入未获批的 `og` 模板包）；
  - H1 正下方首屏正文 `<p>` 三语逐字等于新条件化文案（去除「移除後不留殘膠 / leaves no residue / 剥がしても残りません」）；
  - 三语 features 第一条 `<li>` 精确等于新本地化文本，en/ja 真实 DOM 无中文键回退。
- **如实说明尚未清理的残留范围**（不在本步批准内，未擅自扩改）：
  1. removable 的 `<title>`/`<h1>`/meta description 里仍有「無殘膠 / No Residue / 不殘膠」（尤其 zh `<h1>` 取自 `sku-seo-data.h1`，本身是一句很长的旧描述句）。按单变量规则须另立 title/H1/meta 卡（走 TSV 源头 + 50–57 当量门禁 + 单独 K3 逐字批准）。
  2. `products-content.ts` 的 `longDescription` 及内嵌 FAQ 中仍有旧绝对句（线上实测 en 页仍有 `peel off cleanly without residue`、`up to 90 days without residue` 等）。建议另立真值清理卡或在后续 Step 2 之前优先排。
  3. W1（今早 09:00 上线）改的共享 `stickersFAQs` 2 条 FAQ 和防水→可移内链对本页构成已登记 `confounder`。
  - 当前卡状态：`SCHEDULED`、**`approval_gate_satisfied=false`**、`next_check=2027-01-06`（剩余部分未经再次批准绝不自动执行）。

### 2. 12:05 k3 自然窗与首批单实验 D7 读数核对（K3 明确要求核对项）
- **12-05 自然轮事实**：投递延迟 +5.9s，模型头 `deepseek-flash/high`，零 402，`turn/end=completed`，bus 12:05:10 start → 12:11:32 finish `PARTIAL`（因还有未满窗实验），已释锁。k3 独立复探 W1 的 10 个 URL 也为 **10/10 PASS**（第二方独立确认）。
- **k3 73 个非 src 交付文件**已由 host 经 `host-lane-finalize.py --apply` 收口提交为 `719e2c33`，并随 `625facec` 推到了远端。
- **GSC 最新包**：`actual_data_end=2026-12-28`（窗口 `12-02..12-29`），query×page 3,173 行 / 76 点击 / 24,995 曝光（SHA `7e2d8d00…`）。固定集 T1 合计 **31→31**（zh 19→20、en 10→9、ja 2→2），均为低曝光边界抖动，OBSERVE 不 SCALE。
- **首个满 7 天 D7 读数**：`EXP-1222-EN-CATALOG-PDP`（`/en/product/catalog-printing/`）**满 7/7 完整后测 PT 日，`decision=DIRECTION_IMPROVING`**：
  - page 层加权位次 **21.1452 → 16.4775（改善 −4.67）**，曝光 **62 → 178**；点击 0→0（CTR 0%）。
  - 同词同页交集 12 对：交集加权位次 22.75→13.40，方向计数 9 improved / 2 degraded / 1 flat；pair churn 丢失曝光占比 8.93%，`routing_loss_signal=false`。
  - **必须如实保留的限制**：脚本明确标 `decision_grade_direction_only=true`、`scale_allowed=false`、`requires_k3_signoff_for_any_scale=true`；卡注册表自带的 `multi_variable_confounders` 写明**该批当时 title/meta 与正文/采购字段是同批变化（多变量）**，且 `watch_queries` 里主词 `china catalog printing` 在 PDP 的小样本行位次是 13.0→17.25（pre 仅 1 曝光）——所以「整页改善」是方向信号，**不是 SCALE 许可，更不是询盘增长证明**。
- **其余 9 个实验**：目前 5–6/7 天未满窗。下一批可单跑节点：`EXP-1222-CALENDAR-PDP` 需 `actual_data_end>=2026-12-29`（预计 12-31 12:05 GSC 刷新后）；其余 8 个均需 `>=2026-12-30`（预计 2027-01-01 12:05 GSC 刷新后）。已给只读卡写 `host_note_2026_12_30_pm`，提示车道用**不带 `--all`** 的 `--experiment` 逐批放行已达标实验，不要因其他未满窗实验把成熟实验继续卡在整体 exit 4。

### 3. 其余 4 张卡的拍板落账结果（队列已改，均未越权放行代码）
| 卡 | 队列现状 | 结果 |
|---|---|---|
| WP2 `TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE` | `status=SCHEDULED`（保持非 READY 防车道抢跑）、`approval_gate_satisfied=true`（已记录 K3 批准 B 逐字稿）、`next_check=2027-01-01` | 完全对齐「PDP 主承接」。**未今天跑**：卡日期门 01-01 才到，且要避开下面全局 `og` 修复的混杂（建议顺序见下）。 |
| `P0-20261208-RUSH-TRUTH` | `status=SCHEDULED`、`approval_gate_satisfied=false`、`next_check=2027-01-01` | 已记录 K3 批准方向 A（保守条件化真值）。**今天不改 rush 服务页**：`EXP-1222-RUSH-SVC` 目前仅 5/7 天（预读数位次 9.55→15.39 处于混杂观察中），必须等 `actual_data_end>=2026-12-30` 单实验读数后＋确认逐字 HTML 再执行。 |
| `P1-20261208-ZH-CERTIFICATES` | `CLOSED_BY_K3`、`gate=false` | 按推荐 B 关闭旧双 URL 卡，不混改 Blog 保护资产。K3 的 PDP 主承接偏好已记入队列顶层 `k3_directives_2026_12_30`：证书若未来要 PDP 取代 Blog 做 `證書印刷` 主承接，须另立保护 Blog 高位行的桥接迁移方案再拍板。 |
| `P1-20261208-ZH-HOME-HKPRINT` | `CLOSED_BY_K3`、`gate=false` | 按推荐 B 首页不动、关闭卡。 |

---

## 二、`en small-batch` 只读 CTR 诊断结论（为什么找到 PDP `og:title` 根因）

1. **承接页确认**：两个词 Google 当前实际主承接就是目标 PDP `/en/product/small-batch-stickers/`（`small batch stickers` PDP 50 imp @8.36；`small batch sticker printing` PDP 23 imp @7.22，12-30 包 `actual_data_end=12-28`），符合 K3「PDP 做主承接」的现状，不需要换 URL。
2. **GSC 官方美国 country 数据（排除国家均值稀释）**：窗口 `2026-12-02..12-28`、`dataState=final`：
   - `small batch stickers` 美国：`pos=8.50`、50 曝光、0 点击（全球 51 曝光中 50 在美国）。
   - `small batch sticker printing` 美国：`pos=7.28`、18 曝光、0 点击。
   - 整页在美国合计：93 曝光、0 点击、加权 pos 10.08。
3. **小样本诚实判断（二项分布精确计算）**：真实 CTR 若为 2%–3%，50 次曝光恰好 0 点击的概率分别是 **36.42% / 21.81%**；整页 93 次曝光 0 点击在 2% CTR 下也有 **15.28%** 概率。所以「0 点击」在现有样本量下**尚不足以单独证明 CTR 异常崩溃**，不足以支持冒失改动双全局 HOLD 词的 title/description。
4. **但线上发现了一个确定的模板级技术缺陷**：
   - `GSC URL Inspection API`（官方只读，`siteUrl=sc-domain:zprintpro.com`）实测该页 `verdict=PASS`、`INDEXING_ALLOWED`、`lastCrawlTime=2026-12-25T01:54:54Z`（最近有重新抓取，不是长期未抓取死页）。
   - 线上 HTML 三套标题同时存在且互相不一致：
     - `<title>` = `Small Batch Stickers from $0.45 | 10pcs | ZprintPro`
     - `og:title` = **`Small Batch Stickers / Label Printing | Waterproof & Die-Cut Labels | 智印港`**（英文页挂中文品牌「智印港」）
     - `twitter:title` = `ZprintPro | Custom Printing Service Online`（全站通用兜底）
   - 而 WebSearch 索引代理返回的本页标题恰好是 `Small Batch Stickers / Label Printing | Waterproof & Die-Cut Labels | 智印港`——**与 `og:title` 一字不差**（注意 WebSearch 快照是索引代理，非实时 Google 截图，但作为与 `og:title` 完全一致的旁证很有力）。这说明 Google 在 SERP title link 上很可能采纳了 `og:title` 而非精心优化的 `<title>`。

---

## 三、重大根因：252 个 PDP 的 `og:title`/`og:description`/`twitter` 模板级错位（待你拍板修复）

### 1. 根因（代码行级实锤）
- `src/lib/seo.ts:985`：`generateProductMetadata` 里写死 `openGraph.title = `${name} | ${siteConfig.name}``（`siteConfig.name` 是中文默认品牌 `智印港`），且 `openGraph.description` 用 `baseDesc.slice(0, 100)` 硬切拼接（线上实测切出 `...shoFree design help...` 断句乱码）；函数末尾**根本不返回 `twitter` 字段**（`seo.ts:970–1009`）。
- `src/app/[locale]/product/[slug]/page.tsx:121–138`：命中 `skuSeo`（或 `coreSeo`）时，用 `...metadata` 展开并只覆盖顶层 `title`、`description`，**漏了同步 `openGraph.title` / `openGraph.description` 和 `twitter`**。
- **受影响范围实测**：`sku-seo-data.ts` 共 **84 个 SKU × 3 语言 = 252 个 locale URL**。线上抽查 4 个不同语言 PDP 全部复现：
  - `/en/product/catalog-printing/`：`<title>` 为 `China Catalog Printing Supplier | 10 MOQ $4.6 | ZprintPro`，`og:title` 却是 `Custom Bulk Catalog Printing ... | 智印港`；
  - `/en/product/doujinshi-printing/`：`og:title` = `Doujinshi Printing | 智印港`；
  - `/ja/product/doujinshi-printing/`：`<title>` 结尾是 `ZprintPro`，`og:title` 结尾却是 `智印港`！
- **这同时伤害三件事**：
  1. en/ja SERP 可能展示 `智印港`（破坏「en/ja = ZprintPro 单品牌」口径并拉低点击信任）；
  2. 你团队辛苦按 50–57 当量打磨的 `sku-seo` title 在 SERP 上被 `og:title` 的旧 `nameEn` 盖过；
  3. 社媒/AI 引用卡片（`og`/`twitter`）与页面标题不一致。

### 2. 逐字修复补丁（已在隔离全仓源码副本上通过真实 `tsc` 编译 exit 0）
- 机器可读精确新旧块：`docs/assets/2026-12-30/pdp-og-metadata-mismatch-fix-pack.json`（`old_block_exact` 与 `new_block_verified` 逐字对应，`new_block` SHA256 = `6c952b61…`）。
- **只改 1 个文件 1 个函数块**：`src/app/[locale]/product/[slug]/page.tsx` 的 `generateMetadata`。
- **绝对不动 `<title>` 与 `<meta name="description">`**（用 `baseTitleStr`/`baseDescriptionStr` 保持原优先级 `skuSeo > coreSeo > rushDescriptions > metadata` 逐字节相等）；只把 `openGraph.title`、`openGraph.description`、`twitter.title`、`twitter.description` 对齐到同一解析结果，并设 `openGraph.siteName`（zh=`智印港`、en/ja=`ZprintPro`），`openGraph.images` 与 canonical/hreflang 原样保留。沙盒迭代中 tsc 抓出的 `null` 联合类型问题已修正并复跑至 **exit 0**。

### 3. 为什么不今天立刻跑它，以及和 WP2 doujin 的最佳先后次序（请 K3 拍板）
这是影响 252 个 URL 的模板级耦合元数据变更，而 `og:title` 是 Google SERP 标题候选来源之一：
- **保护未读数的 8 个 D7 实验**：证书 zh/en PDP（`EXP-1223-CERT-PDP-*`）与食品盒 PDP 等仍在观察窗内，`og:title` 同步会改这些 PDP 的 `og:title`。若在 01-01 中午实验读数前上线，可能给最后 8 个 D7 窗引入新混杂。
- **保护 WP2 doujin B 的归因**：doujin PDP 自己的 `og:title` 现在也是 `Doujinshi Printing | 智印港`——若 doujin B 上线后再改全局 `og:title`，doujin 的 D7 效果就会和标题摘要变化混在一起。
- **我推荐的最优顺序**（如果你批准 `og` 包，我就严格按此排队执行，不抢跑）：
  1. **12-31 12:05 后**：k3 对 `EXP-1222-CALENDAR-PDP`（若 `actual_data_end>=2026-12-29`）单实验读数。
  2. **01-01 12:05 k3 刷新 GSC 后**（机器门槛 `actual_data_end>=2026-12-30`）：对剩余 8 个实验跑 `--experiment` D7 读数（若个别仍未满 `actual_data_end`，先对已达标实验放行或经 K3 明确豁免对应实验后再动 `page.tsx`，避免污染）。同时 18:07 watchdog、18:17 daily 自然运行。
  3. **Batch A（`og` 元数据同步）**：在剩余实验 D7 保护解除后的**独立 src 批次**上线（预计 01-01 晚或 01-02），单独 commit + 一次 `safe-push` + 12 个 PDP 基线探针验收（断言 `<title>`/meta 不变、`og:title == <title>`、en/ja 无中文品牌）。登记为 `coupled_metadata_repair`。
  4. **Batch B（WP2 doujin B）**：在 Batch A 之后**隔开至少一个清洁间隔（建议 ≥48h，预计 01-03/01-04）** 由 host 单批执行已批准的 doujin B 逐字稿。这样 doujin B 在已经修好品牌 `og` 的干净页面上跑自己的规格模块实验，归因最纯。
  - 备选：若你希望 doujin B 先上，则 doujin B 于 01-01 后先上、`og` 修复推迟到 doujin D7 之后（缺点：`智印港` 英文 SERP 品牌错位要多挂一周，且 doujin B 的点击增长会吃旧 `og:title` 的亏）。**我仍然推荐上面的 A→B 顺序**。

### 4. 顺带查到但不混入本包的独立问题：`og:image` 404
`src/lib/seo.ts:991` 把 `openGraph.images` 固定拼成 `${siteConfig.url}/images/products/${slug}.webp`。线上 `doujinshi-printing` 和 `small-batch-stickers` 的 `<meta property="og:image">` 实测就是这个地址，且 HTTP HEAD 实测返回 **404 Not Found**（社媒/部分 AI 卡片抓不到缩略图）。已按单变量纪律**不混入**上面的 `og:title` 补丁，建议后续另立一张小卡用页面已有的 `getProductMainImage(product, locale)` 同源真实图片 URL 替换（走 K3 单独批准）。

---

## 四、K3 拍板回复格式

如果你同意 `og` 模板修复包和上面的 **A（`og`）→ B（doujin）** 排队顺序，直接回复：
`批准 PDP og 修复包（P0-META-OG-PDP-TITLE-SYNC-20261230）按 A→B 顺序排队执行`

- 在你回复前：`page.tsx` 一行都不会改（队列跟踪卡 `QUALITY-20270101-PDP-OG-METADATA-SYNC` 保持 `SCHEDULED`、`approval_gate_satisfied=false`）。
- 若你对最后 8 个实验有「接受提前截断观察窗立即修 `og`」的拍板，也须你明确说出「豁免剩余 8 实验 D7 立即修 og」——否则我默认按上面的保护顺序执行。

数据来源：`page.tsx` / `seo.ts` 源码实读、隔离沙盒 `tsc --noEmit` 全仓编译结果（`docs/assets/2026-12-30/pdp-og-fix-sandbox-tsc-result.json`）、GSC Search Analytics API `country` 维度实测（`docs/assets/2026-12-30/en-smallbatch-us-country-gsc-readonly.json`）、GSC URL Inspection API 实测、`docs/assets/2026-12-30/w1-live-verification.json`、`.hermes/reports/exact-retest-2026-12-30/EXP-1222-EN-CATALOG-PDP.json`、`docs/assets/2026-12-30/removable-step1-live-verification.json`。校准日期：2026-12-30，校准状态：已校准。
