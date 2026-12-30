# WP2 doujin 逐字稿（待批草稿）与 5 张 WAITING_K3 拍板速览（2026-12-30）

> 状态：全部内容为 **`DRAFT_PROPOSED_NOT_APPROVED` / 供 K3 拍板决策**。本文件不构成代码执行批准；队列中相关卡 `status` 仍为 `SCHEDULED`（gate=false）或 `WAITING_K3`（gate=null），未擅自提升 `approval_gate_satisfied`。
> 主战略依据：`重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md`（v2 §6 三层保护、§8.2 WP2、§8.6 WIP/耦合、§11.2 CTR 纪律、§7.4 P0 隔离）。

---

## 一、WP2 doujinshi PDP 冲首页：选 A 还是 B？

### 1. 最新 GSC 词页事实（12-29 包，`actual_data_end=2026-12-27`，窗口 `12-01..12-27`）

- **主冲词 `doujinshi printing`**：词总 **86 曝光 / 0 点击 / 跨页位次 16.20**；其中 `/en/product/doujinshi-printing/` **独占 72 曝光（83.7%）@12.75**，`/en/category/japan-doujin/` 仅 14 曝光 @33.93。属于**单主承接 PDP 的第 2 页顶部词**（PDP 自身已在 12.75，非恶性分流）。
- **保护词 `doujin printing`**：5 曝光全部在 PDP 上，主行 **@7.60**（已在首页 T1），同时列入 v2 §6.2 第 13 项实验级保护名单。改本 PDP 时必须预注册保护它，**绝不能把它的排名改丢**。
- **同簇全局 HOLD `c109 doujin`**：主承接为 `/en/comiket-c109/`（83 曝光 / 3 点击 @6.00，v2 §6.1 HOLD #2）；`c109 doujinshi` 主承接也是 C109 页（26 曝光 / 4 点击 @6.62）。WP2 **绝不碰 C109 任何文件、不抢 `c109` 意图、不写会场自取（venue pickup）承诺**。

### 2. 推荐路径 B 优于 A 的 3 个事实理由

| 对比项 | A：给 category 或指南页加 1 处内链 | **B（推荐）：PDP 正文补规格—报价确认微模块** |
|---|---|---|
| 变量与 URL 数 | 跨 URL 变量（被加链页 + 目标 PDP 两页耦合，v2 §8.6 必须登记为耦合实验） | **1 文件 / 1 字段 / 1 URL / 1 语言**，零跨 URL 链接 |
| 源页强度 | `/en/category/japan-doujin/` 对该词仅 14 曝光 @33.93，内链权重与相关性弱 | 直接强化主承接 PDP 自身的规格相关性（买家与爬虫都在 PDP 看规格） |
| 当前内容缺口（源码实证） | 内链只改锚文本/链接位置，补不了 PDP 规格缺口 | `page.tsx` 第 166 行 `productsContent` 覆盖了 `products.ts` 的 `longDescriptionEn`；线上 Specifications 表只有 3 行（材质/尺寸/印刷方式），**`products.ts` 已核实的装订页数区间（8–64 页骑马钉 / 65+ 页胶装）、内页 90g 道林纸克重、数量档、出血安全边距与 5–7 工作日标准生产交期没有在线上正文渲染出来**。补齐缺口信息增益真实且符合 v2 §13 证据资产原则 |
| 上线可见性 | 需核 category 正文模板 | `ProductPageV9.tsx` 用原生 `<details>` 渲染全部 `<h3>` 段（非首段折叠但内容 100% 在 SSR HTML 内），不改共享组件、零跨 SKU 模板外溢 |

### 3. 逐字稿 B 全文（仅改 `src/data/products-content.ts` → `doujinshi-printing` → `longDescriptionEn`）

插入位置：把 `<h3>Rush Production Before Comiket</h3>` 这一个唯一锚点（在该 `longDescriptionEn` 内出现次数已验证 = 1）替换为「下面整段 HTML + 两个换行 + 原锚点」。**严禁全文全局替换**（防误伤其他 SKU），严禁改 `longDescription`（zh）或 `longDescriptionJa`（ja）。**注意不能去改 `products.ts` 里同名旧字段**（它被 `products-content.ts` 覆盖，改了线上不生效）。

机器可读逐字稿与断言脚本配置：[wp2-doujin-option-b-verbatim-draft.json](../assets/2026-12-30/wp2-doujin-option-b-verbatim-draft.json)（标签配对自检 0 错误、0 CJK、0 内链、0 绝对承诺词、内存补丁模拟已通过）。

```html
<h3>Binding, Page Count and Quote Checklist for Doujin Orders</h3>
<p>Accurate doujinshi pricing depends on more than trim size alone. Page count, binding method, paper weight and interior colour mode all affect production setup and unit cost. Use the verified options below to specify your book, then confirm the final specification and total price in a formal quote before placing the order.</p>
<table>
  <thead><tr><th>Specification item</th><th>Verified options for this SKU (DJ-001)</th><th>What to confirm before quoting</th></tr></thead>
  <tbody>
    <tr><td>Trim size</td><td>A5 (148×210mm) or B5 (182×257mm); A4 available as an option</td><td>Confirm whether the page count includes the cover or interior pages only</td></tr>
    <tr><td>Paper and colour</td><td>Standard configuration: 90gsm woodfree (uncoated) interior with 90gsm coated cover; standard is full-colour cover with monochrome interior, and a full-colour interior upgrade is available</td><td>State monochrome or full-colour interior pages and the total page count per book</td></tr>
    <tr><td>Print method</td><td>Cover: offset 4-colour; interior: digital or offset printing depending on quantity</td><td>Provide quantity and whether pages are text-heavy or full-bleed illustrations</td></tr>
    <tr><td>Binding and page range</td><td>Saddle stitch for 8–64 pages; perfect binding for 65+ pages</td><td>Confirm binding choice by page count; perfect-bound spine text is checked on the cover file</td></tr>
    <tr><td>Quantity</td><td>MOQ 10 books; quantity tiers listed in this SKU's configuration are 10, 50, 100 and 500</td><td>This SKU is quote-based: unit price and total price are confirmed on the formal quote</td></tr>
    <tr><td>File setup and margins</td><td>PDF / Illustrator / Photoshop files, CMYK colour mode, 300 DPI or above; 3mm bleed, 5mm safe margin from trim and 5mm binding margin for saddle stitch</td><td>Outline fonts in the PDF and prepare separate cover and interior files if applicable</td></tr>
    <tr><td>Production and shipping</td><td>Standard production reference is 5–7 business days, confirmed per specification and production schedule; DHL Express shipping</td><td>Production lead time and courier transit time are confirmed separately on the formal quote; state event deadlines up front</td></tr>
  </tbody>
</table>
<p>To get a quote in one round via the WhatsApp button or the quote form on this page, send: total page count (and whether the cover is included), trim size (A5, B5 or A4), interior colour (monochrome or full colour), binding (saddle stitch or perfect binding), quantity, delivery country and postal code (or full delivery address), required delivery date, and file status (print-ready PDF or files needing a pre-print check). Artwork checks, production lead time and delivery schedule are confirmed in writing before you confirm the order.</p>
```

### 4. 真值映射与保护清单（预注册，v2 §6.4 硬门）

- **真值来源**：全部数值逐一对照 `src/data/products.ts` `DJ-001`（`specs` 6766–6771、`minQuantity: 10` 6721、`quoteOnly: true` 6722、`variables.quantities` 6783–6788、`turnaround` 6723、内嵌英文长文 6810–6819）及 `longDescriptionEn` 既有 FAQ（文件格式 CMYK/300DPI）。未写折扣百分比（虽然 `variables` 有 discount 字段，但该 SKU `quoteOnly=true`，避免前端阶梯价与报价不一致）、未写 FSC 字样（非必要不增认证表述）、未写具体数字天数门到门时效（生产天数与快递时效分开，以报价确认为准）。
- **`queries_protected`**：
  1. `doujin printing`（v2 #13，PDP 主行 5 曝光 @7.60）——护栏规则：主行跌出 ≤10.5 或主承接页偏离 PDP 即触发保护复核，优先停止/回滚本变量。
  2. `c109 doujin`（全局 HOLD #2，主承接 `/en/comiket-c109/` 83 曝光 @6.00）与 `c109 doujinshi`（C109 26 曝光 @6.62）——主承接必须保持 C109 页。
  3. 低样本 1 曝光行（`doujin manga` @2.0、`komik doujin` @1.0 等）仅列观察，不为其改文案。
- **执行前提（K3 拍板后）**：
  1. K3 明确回复批准 **B**（或改选 A）；未批准前 `approval_gate_satisfied=false`、不改代码。
  2. 按卡自身 `approval_gate` 要求，**与 01-01 第 1 批（证书 meta/title）、第 2 批（rush 门控）错批独立执行**。建议最早放在你拍板后的独立清洁窗口（例如 01-01 晚或 01-02 上午 host 单批，前提是当日其他车道无同簇改动）。
  3. 开工前核 `lane.lock` 不存在、`SESSION_LOCK.md` 释放；完成后跑 `npx tsc --noEmit --incremental false` + `check-brand-mentions.mjs --strict` + guards，一次 `safe-push.mjs origin_ssh` 上线；线上复探 en/zh/ja 三页（确认 en 有新 `<h3>`，zh/ja 与 title/meta/H1 零变化），再单独记录等长 PT 窗 D7/D14/D28 观察（非满窗不 SCALE）。

---

## 二、5 张 `WAITING_K3` 卡拍板速览（已同步写入各卡 `host_decision_update_2026_12_30` 字段，原 `k3_decision_brief` 保留未覆盖）

以下 GSC 数字均来自 12-29 最新包（窗口 `2026-12-01..12-27`）。与 12-27 旧 brief 不同的地方在于：今天已查清 v2 三层 HOLD 名单、在跑精确实验互斥与 W1（12-30 上线）带来的共享混杂。

### 1. `P0-20261208-RUSH-TRUTH` — `/zh-hk/services/rush-printing-delivery/`
- **最新主行事实**：`即日印刷`（35 曝光 0 点击）主承接是 **Blog `rush-printing-hk-guide/`（30 曝光 @10.73）**，rush 服务页只有 2 曝光 @22.50；`即日急件`（35 曝光 0 点击）主承接也是 Blog（19 曝光 @9.26）和首页（12 曝光 @10.58）。
- **冲突/保护**：服务页本身在 `EXP-1222-RUSH-SVC` 观察窗内，需 `actual_data_end>=2026-12-30`（lag2 下预计 2027-01-01 12:05 后）才满 7 个完整后测 PT 日。
- **怎么选（K3 回复 `rush=` 即可）**：
  - `rush=A-延后`（**推荐**）：批准保守条件化真值口径（只写已核实条件，不写未核实的 11:00/18:00/A4≤200 固定硬承诺，仅改服务页可见模块、不动 title/H1），但**执行排到 01-01 rush 实验 D7 复测完成后**。
  - `rush=B`：K3 先向工厂逐项确认截单/数量/自取参数，再按确认值出逐字稿。

### 2. `P1-20261208-EN-SMALLBATCH-NEARP1` — `/en/product/small-batch-stickers/`
- **最新主行事实**：`small batch stickers` 主行 PDP **51 曝光 @8.27**、`small batch sticker printing` 主行 PDP **25 曝光 @6.80** —— **两个核心词都已经在首页（T1）**，问题不是没进首页，而是曝光在涨却 0 点击（CTR 问题）。且这两个词**都是 v2 §6.1 第一层 20 个全局 HOLD（#4 和 #9）**！
- **混杂**：本 PDP 属 stickers 类目，W1（12-30）已改共享 `stickersFAQs` 的 2 条 FAQ（含 FAQ schema）。
- **怎么选（回复 `smallbatch=` 即可）**：
  - `smallbatch=只读CTR诊断`（**强烈推荐**，替代原 A）：只批准只读美国 SERP/国家切片 CTR 诊断（v2 §11.2：HOLD 词不改 title/meta，先看摘要、搜索功能与国家分布）。**剥离原 brief A 捆绑的 `FIX-20261125-SMALLBATCH-WORDING-RESIDUAL`**（该卡改 `product-faqs.ts`、`pillar-content.ts`、`ProductPageV9.tsx` 等多个跨 URL 共享文件，破坏单变量并叠加多个 HOLD 簇混杂），暂不改 description/首屏。
  - `smallbatch=B`：指定 description 或首屏二选一并给真值数值，另出逐字稿（不推荐在双 HOLD 且 W1 刚上线时直接做）。

### 3. `P1-20261208-ZH-REMOVABLE-STICKERS` — `/zh-hk/product/removable-stickers/`
- **最新主行事实**：`可移貼紙` 主行 PDP **64 曝光 @13.44**（词总 91 曝光 0 点击，第 2 页顶；另有 Blog `sticker-material-pvc-vinyl-removable/` 7 曝光 @7.57）；`戶外可移貼紙` 主行 PDP **25 曝光 @8.92**（v2 §6.2 保护 #2）。
- **真值与混杂**：线上 title 与 `products.ts` 真值源自带「無殘膠 / no residue」绝对承诺；W1（12-30）刚给本 PDP 叠加了共享 FAQ 变更与 waterproof 内链。
- **怎么选（回复 `removable=` 即可）**：
  - `removable=A-拆步`（**推荐**）：先单批只做**真值源 `products.ts` 去绝对化质量修复**（改为风险边界表述：「可移除背膠；殘膠情況視表面、張貼時間與移除方式，按訂單確認」）；**title/H1 中的「無殘膠」另立一张 50–57 当量标题卡，绝不与正文同批混改**；正文规格模块再排干净窗（预注册保护 `戶外可移貼紙` @8.92）。
  - `removable=B`：暂只改正文（不含绝对词），`products.ts` 真值源原措辞另议。

### 4. `P1-20261208-ZH-CERTIFICATES` — `/zh-hk/product/certificates/`
- **最新主行事实**：`證書印刷` 主承接是 **Blog `/zh-hk/blog/certificate-printing-guide/`（9 曝光 @9.44，v2 保护 #6）**，PDP 只有 2 曝光 @23.00。更要命的是：全局 HOLD `證書紙`（40 曝光 1 点击，Blog @8.62）和 `證書紙材質`（19 曝光，Blog @3.05）**主承接也全是这篇 Blog**！
- **冲突**：原卡 `write_scope` 同时改 PDP 正文 + Blog 精准内链（跨 URL 双变量，且 Blog 上全是保护词）；同时撞 `EXP-1223-CERT-PDP-ZH` 与 `EXP-1223-CERT-PDP-EN` 未满窗实验、12-30 的 `TASK-20261230-CERT-GENERIC-FAQ-TRUTH`、01-01 的证书 zh meta / en title 卡。
- **怎么选（回复 `cert=` 即可）**：
  - `cert=B-关旧卡`（**推荐**）：关闭这张旧卡，证书簇统一按「01-01 证书实验 D7 读数完成 → 你批准后的单变量（zh meta / en title 或 FAQ 真值卡）严格串行」推进，Blog 保护资产不动。
  - `cert=A-延后收窄`：保留旧卡但收窄为 PDP 单 URL（删掉 Blog 内链 scope），推迟到证书实验 D7 与 FAQ/meta 卡之后错批串行。

### 5. `P1-20261208-ZH-HOME-HKPRINT` — `/zh-hk/` 首页
- **最新主行事实**：`香港印刷` 主承接 `/zh-hk/` 自身（19 曝光 @11.16）；同时首页还背着 `banner 即日`（v2 §6.2 保护 #19，@9.00）和 `即日急件`（12 曝光 @10.58）等行。
- **风险**：首页是多品类总入口，牵一发动多词；title 受冻结保护，单改一句正文对把 `香港印刷` 从 11.16 推进前 10 的证据很弱。
- **怎么选（回复 `home=` 即可）**：
  - `home=B`（**推荐**）：首页保持不动，关闭/暂缓本卡，把 WIP 容量留给证据更清晰的独立 SKU PDP（如 doujin WP2）。
  - `home=A`：仅批准单句「深圳实体/跨境配送与交期以报价确认为准」边界校准（不动 title/H1、不动首屏价格锚点与已守住模块）。

---

## 三、K3 一键拍板回复格式（示例）

你可以直接复制并改成你的选择发回，例如：
`批准 W1 后的 WP2 选 B（或暂不批）；5 张卡：rush=A-延后、smallbatch=只读CTR诊断、removable=A-拆步、cert=B-关旧卡、home=B`

- 在你回复前：doujin 逐字稿与 5 张卡全部保持原 `status` 与 `approval_gate_satisfied` 不变；即使明天卡片 `next_check` 到期，车道也不会执行 `gate=false` / `WAITING_K3` 卡（内联 prompt 与 preflight 已强制校验）。
- 收到你的拍板后：属质量真值修复的按你批准的范围单独成包；属排名实验的按错批纪律、清洁 PT 窗与 `queries_protected` 预注册后由 host 在沙箱外执行并做线上探针验收。

数据来源：`docs/assets/2026-12-29/gsc-query-page-28d.csv`（`actual_data_end=2026-12-27`，SHA `e69839af…`）、`docs/assets/2026-12-25/next-stage-exact-keyword-page-cohorts.json`（HOLD_ALL）、v2 战略 §6/§8/§11、`.hermes/logs/strategy-task-queue.json`、`src/data/products.ts`（DJ-001）与 `src/data/products-content.ts` 及 `page.tsx` / `ProductPageV9.tsx` 源码实读。校准日期：2026-12-30，校准状态：已校准。
