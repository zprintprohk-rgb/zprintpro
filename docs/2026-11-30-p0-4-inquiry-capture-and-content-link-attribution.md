# P0-4 询盘承接 2.0 与内容链接归因（2026-11-30）

> 依据：`重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md` **§0 真实成交模型与北极星重定基** + `docs/2026-11-30-p0-inquiry-chain-and-payment-wording-audit.md`。
> 北极星不变：**每周合格询盘数（locale × landing page × 词簇）**。本批不增加询盘，只让「点击 → 微转化 → 表单 → 首轮可报价」这条链**可归因、可核对**。
> 状态：**本地代码 + 本地验收完成；commit 待窗口；未 push、未上线**（§0.25 30 min 硬下限 + 每日 1 次非紧急 push 纪律）。

---

## 0. 一句话裁决

P0 前三项（支付口径、PDP 预填、归因语义）之后，链路还剩两个断点：**博客/指南正文的 354 条 WhatsApp 链接点击在 Supabase 里完全不可见**，以及**报价表单缺「交貨地」这个合格询盘四要素之一**。本批把这两个断点补上，并首次用线上探针证明 `quote-notify` 与 `quote_requests.status='micro_click'` 在真实数据库/真实发信服务上均可用。

这不是 SEO 内容批，是**度量与承接批**：不承诺排名、不承诺询盘增长；它让后续 G1/G2 实验第一次具备「同词同页 → 点击 → 微转化 → 合格询盘」的可核对链条。

---

## 1. 为什么是这一步（严格按 P0 顺序）

战略文件 §0.3 的 P0 顺序是：① 真值与口径审计 → ② 三语询盘承接小批 → ③ **送达与归因核验** → ④ 恢复 G1/G2 实验。

| P0 | 状态（本批前） | 本批处置 |
|---|---|---|
| ① 支付口径审计 | ✅ 已上线（5/5） | 不动 |
| ② 承接小批 | 🟡 PDP quote-only 已预填；**blog/guide 354 条裸链未解决** | ✅ 渲染层统一改写 |
| ③ 送达与归因 | 🟡 status 已分层；**未实测送达；内容点击未入库** | ✅ 线上探针 + 点击入库 + 表单字段 |
| ④ G1/G2 实验 | ⛔ 未启动 | 仍不启动（见 §6） |

**为什么不是现在就做 G1：** 11-29 k3-review 对同一 12 URL 的 58 条断言复探为 **9 PASS / 49 FAIL，0 条翻转**（en small-batch 10 pcs `$0.60` vs 计算器 `$0.55×10`、ja doujin `¥7,500` 与价格表并置、sticker 品类 `From 50 pcs` / `2.3 days` / `15,000+`、首页 hero `/zh-hk/zh-hk/` 等）。在这些自相矛盾未清前改 title/snippet，只会把「摘要假设」叠加在「真值冲突」上，无法解释结果。先修链路，再谈实验。

---

## 2. 本批改了什么

### 2.1 A｜内容链接渲染层统一改写（不碰 JSON 内容）

新增 `src/lib/whatsapp-content.ts`，在 `blog/[slug]` 与 `guide/[slug]` 两处渲染点统一处理：

- 裸 `https://wa.me/8619880851334` → 自动补 `?text=`，预填 **文章/指南主题 + 来源**（三语模板）；
- 已带 `?text=` 的 7 条 → 尊重原预填，只补 `#src=`；
- 所有命中链接补 `data-zp-content-link="1"`、`data-cf-source`、`data-zp-topic`；
- **幂等**：已处理的标签再次渲染不会叠加参数；纯字符串函数，无 DOM / 无 Supabase / 可在 edge 使用。

覆盖基线（`rg` 双方法核对）：

| 来源 | `<a href>` 链接 | 其中已有 `?text=` | 本批补全 |
|---|---:|---:|---:|
| `blog-data/zh-hk.json` | 104 | — | 104 |
| `blog-data/en.json` | 104 | — | 104 |
| `blog-data/ja.json` | 104 | — | 104 |
| `data/buying-guides.ts` | 42 | — | 42 |
| **合计** | **354** | **7** | **347 补预填 + 354 补 src** |

> 口径说明：P0 审计写的「213 处裸链」是旧扫描口径的**低估**。按 `<a href>` 计为 354 条；按字符串 `wa.me/8619880851334` 计为 365 条（差额 11 条为非 `<a>` 提及，如纯文本/注释）。本报告以 354 条可点击锚点为准。

### 2.2 B｜内容点击归因入库（补最后一个盲区）

`TrackingEvents` 全局点击监听新增：

- 从 `#src=` / `data-cf-source` 取真实来源，CF 事件不再一律 `unknown`；
- 仅对 `data-zp-content-link="1"` 的链接写 `quote_requests`（`status='micro_click'`），**避免与组件级 CTA 已有的 `trackQuoteRequestFromWhatsApp` 双计**；
- 记录 `productName = 文章主题`、`message = content-link:<source>`，报表可按文章/指南拆分微转化。

改后语义：`quote-form` → `new`（唯一询盘口径）；组件 CTA 与内容链接 → `micro_click`（意向层）；历史行仍须标 `CONFLATED_BEFORE_2026-11-30`。

### 2.3 C｜报价表单补齐合格询盘四要素

`QuoteForm` 三语新增三个**选填**字段，不增加提交门槛：

| 字段 | 作用 | zh / en / ja |
|---|---|---|
| 交貨地 | 合格询盘四要素之一（联系方式/品类/数量+单位/交貨地） | 交貨地 / Delivery City / 納品先 |
| 期望日期 | 报价优先级与交期确认 | 期望收貨日期 / Expected Delivery Date / 納品希望日 |
| 檔案狀態 | 首轮判断能否直接排产 | 已有印刷檔 / 需要設計 / 只有參考圖 |

三字段全部并入 `message`、`quotes.design_notes`、`quote_requests.message` 与 `quote-notify` 邮件（邮件新增三行），客服首轮即可报价，不再二次追问。

### 2.4 D｜送达链路实测（本批新增证据）

| 探针 | 结果 | 含义 |
|---|---|---|
| `GET /api/quote-notify/` | **405** | 路由在线、只接受 POST |
| `POST` + honeypot `website` | **200 `{"ok":true,"skipped":"bot"}`** | 安全守卫生效，未发信 |
| `POST` 正常字段（标记 `[P0 TEST - IGNORE]`） | **200 `{"ok":true}`** | **RESEND_API_KEY 已配置，Resend 接受发信**（不等于已进收件箱，但排除了 9/16–10/14 的「key 缺失静默跳过」形态） |
| `quote_requests` anon INSERT，`status='micro_click'` | **HTTP 201** | RLS 允许匿名插入，`micro_click` 无 CHECK 约束阻断（此前只改代码未验库） |

> 副作用披露：① 发出一封主题含 `[P0 TEST - IGNORE]` 的测试询盘邮件到默认双收件箱；② `quote_requests` 留 1 行 `source='p0-4-verification'`、`message='P0-4 ATTRIBUTION TEST 2026-11-30 - IGNORE'` 的测试行，**不计入询盘**，建议 K3 在后台删除或忽略。

---

## 3. 逐文件清单

| # | 文件 | 改动 | 风险控制 |
|---|---|---|---|
| 1 | `src/lib/whatsapp-content.ts`（新） | 渲染层改写器 + 幂等 + 统计函数 | 纯函数，无副作用；19/19 单测 |
| 2 | `src/app/[locale]/blog/[slug]/page.tsx` | 引入并应用改写器（source=`blog-<slug>`，topic=post.title） | 只改 `__html` 入参，不改数据/路由 |
| 3 | `src/app/[locale]/guide/[slug]/page.tsx` | 同上（source=`guide-<slug>`） | 同上 |
| 4 | `src/components/analytics/TrackingEvents.tsx` | 点击来源解析 + 内容链接写 `micro_click` | 仅 `data-zp-content-link` 触发，防双计 |
| 5 | `src/components/quote/QuoteForm.tsx` | 3 字段（schema/defaults/UI/三语标签/提交并入 message/通知透传/通知结果不再静默） | 全选填；不动强声明与成功页文案 |
| 6 | `src/app/api/quote-notify/route.ts` | 新增 delivery/expected/artwork 三行；全字段 HTML 转义 | 向后兼容（缺字段显示未填） |
| 7 | `docs/2026-11-30-p0-4-inquiry-capture-and-content-link-attribution.md` | 本报告 | — |
| 8 | `.hermes/logs/2026-11-29-p0-reconcile-ledger.md` | §6.7 台账 | — |

**未动（纪律）**：`cart` / `checkout` / Airwallex / `create-payment-session` 零改动；全站 `72 小時全球交付` 18 处、`QuoteForm` 的 `15,000+ / 4.9★ / 2 小時` 强声明、价格/MOQ/交期真值、`blog-data/*.json` 正文、middleware/redirect/sitemap 均未动。

---

## 4. 验收证据

### 4.1 本地（2026-11-30 03:0x–03:2x）

| 项 | 结果 |
|---|---|
| `node node_modules/typescript/bin/tsc --noEmit` | **0** |
| `npx next build` | **Compiled successfully；5/5 静态页；exit 0** |
| 改写器单测（真实三语 blog-data） | **19/19 PASS**：链接数不变、0 裸链、每条有 `src`、二次渲染不变、已有预填不重复 |
| 词童 encoding / `check-brand-mentions --strict` / `gsc-leak-guard` / `check-content-guard` | 全部 exit 0（品牌 A 类 0 命中） |
| 本地 dev 渲染 `/zh-hk|en|ja/blog/design-file-specs/` | 200；`data-zp-content-link`=1；裸链=0 |
| 本地 dev 渲染 `/zh-hk|en/blog/greeting-card-buying-guide/` | 200；预填主题=贺卡指南标题；`#src=blog-...` |
| 本地 dev 渲染 `/zh-hk|en|ja/contact/`（headless DOM） | 三语三字段各 1；`fileStatus` select=1 |

**样本（zh-hk / blog/design-file-specs）**：装饰后 href 的 `text` 解码为
`你好，我想諮詢「印刷文件設計規範：出血位、分辨率、色彩模式一次搞懂」的報價。\n來源：blog-design-file-specs`，并以 `#src=blog-design-file-specs` 结尾。

### 4.2 线上（已推送并复验 4/4 PASS）

推送 `b15016f2`（2026-11-30 03:10），CF Pages check-run **completed / success @ 2026-11-29T19:49:37Z（03:49 +08）**。复验：

| # | 探针 | 结果 |
|---|---|---|
| 1 | `/zh-hk/blog/design-file-specs/` | 200；`data-zp-content-link`=1；裸链=0；`#src=blog-design-file-specs` |
| 2 | `/en|ja/blog/greeting-card-buying-guide/` | 200；`data-zp-content-link`=1；裸链=0；预填主题=指南标题 |
| 3 | `/en/contact/` 构建 chunk | `Delivery City / Destination` 命中（客户端挂载后渲染三字段） |
| 4 | 跟踪 handler / 归因 | 部署 chunk 含 `zpContentLink|content-link:`；`quote_requests` anon INSERT `status='micro_click'` 实测 **HTTP 201** |

**样本（线上 zh-hk / blog/design-file-specs）**：`?text=` 解码 =
`你好，我想諮詢「印刷文件設計規範：出血位、分辨率、色彩模式一次搞懂」的報價。\n來源：blog-design-file-specs`，并以 `#src=blog-design-file-specs` 结尾。

> 送达：K3 已确认测试邮件 `[P0 TEST - IGNORE]` **已进收件箱**；`/api/quote-notify/` 正常字段返回 `{"ok":true}`，排除 9/16–10/14 的 key 缺失静默跳过形态。

### 4.3 部署状态

**已部署**：`b15016f2` → CF Pages success（见 §4.2）。上线后未再改 P0-4 代码；后续 P0-5 为独立 commit `c575d8d6`。

---

## 5. 对北极星与报表的实际影响

| 漏斗层 | 改前 | 改后 |
|---|---|---|
| 内容页 WhatsApp 点击 | 只有 CF beacon 事件，Supabase 无行 | 写入 `quote_requests`（micro_click，带 locale/页面/文章主题/来源） |
| 报价表单 | 缺交貨地，合格询盘判定需人工补问 | 首轮即含交貨地/期望日期/檔案狀態 |
| 通知邮件 | 失败静默；key 缺失不可见 | 结果可定位；邮件含三新字段 |
| 询盘数 | 仍只能由 `quote-form` + 人工台账得出 | 不变；**micro_click 不得计入询盘** |

**仍然不能说的话**：本批不产生「询盘增长 X%」「转化率 Y%」结论。合格询盘定义/去重窗口仍是 `WAITING_K3`（建议 30 天同联系方式同品类去重），报价数/确认订单/成交额仍为 `UNKNOWN / 待补`。

---

## 6. 仍未解决 / 阻塞

### 6.1 需 K3 一句话裁决（本批按住不动）

1. **全站 72 小時全球交付**（~18 处：layout OG / seo.ts / schema / services / GeoFooterText 等）：按品类拆分，还是统一改「交期以報價確認」。
2. **QuoteForm 强声明**：`15,000+ 企業`、`Google 4.9★`、`2 小時內回覆`、`100+ countries`：撤除 / 改弱 / 提供证据保留。
3. **cart / checkout 去留**：保留并加口径提示 / 降级为「报价车」/ 下线。

### 6.2 49 条真值 FAIL（G1 的硬前提）

11-29 独立复探的 49 条 FAIL 中，至少以下属**页面自相矛盾**，可用 `products.ts / price-tables` 单一真值收口，不需要新商业拍板：

- en small-batch：表格 `10 pcs $0.60` vs 计算器 `$0.55×10=$5.50`；`1-2 working day` 无条件；
- sticker 品类：`From 50 pcs` / `2.3 days` / `15,000+` 与 PDP 10 MOQ 冲突；标题 `US$0.32` 与 PDP 价格冲突；
- ja doujin：`¥7,500`、`10 注文`、`DHL 2-4日`、`3-7営業日` 与价格/交期并置；繁中 bullet；
- en catalog：`Most products 50-100` vs 10 MOQ；中文规格 bullet；`4 hours`；
- 首页：hero CTA `/zh-hk/zh-hk/...`、`15,000+ 客戶`、`DHL 全球 5-7 天`、`24h 急件`、`印刷印刷`、品牌重复（`智印港 ZprintPro`，contact title 亦同）。

> 这批属 P0 真值收口，建议下一批按「en small-batch → sticker 品类 → ja doujin → 首页 chrome」顺序做，每页一批、逐页线上复探。

### 6.3 观察项（不在本批修）

- `QuoteForm` 的 `socialProof`/`trustItems` 仍含 15,000+/4.9★/2 小時，等 K3 裁决；
- 顶部/底部 CTA 的 `siteConfig` 品牌拼接导致部分页面 title 出现「智印港 ZprintPro」双品牌，属全站模板问题，需单独评估；
- `/guide/sticker-guide/` 正文无 `wa.me`，本批改写器对该页 0 命中（属正常，不伪造覆盖）。

---

## 7. 下一步最优推荐（按优先级）

1. **本批推送 + 线上 4 项复验**（下一个 ≥30 min 且不违反每日 1 次非紧急 push 的窗口）。
2. **P0 真值收口第一批：en small-batch stickers**（唯一变量：首屏/表格/计算器同价；`1-2 working day` 加条件）。这是 G1「small batch sticker printing」pos 6.25 的直接前提，且不需要新 K3 拍板。
3. **P0 真值收口第二批：sticker 品类 chrome + 首页 chrome**（`From 50 pcs`/`2.3 days`/`15,000+`/`US$0.32`；`/zh-hk/zh-hk/`、`15,000+`、`DHL 5-7`、`24h`、`印刷印刷`、双品牌）。首页是「香港印刷 / 印刷公司」主承接，属 G2 而非 G1，但错误 CTA 会直接漏询盘。
4. **第一个 G1 单变量实验：`design-file-specs`**（685 imp / 0 click / pos 6.07，全站最大单页 CTR 机会）。只改摘要与可下载检查表 CTA，不改成交易页；7 天看 CTR，14 天看有效点击，28 天决定 HOLD/FIX/STOP。
5. **食品包裝印刷（167 imp / 0 click / pos 9.78）**：待食品接触合规声明与价格/MOQ 真值确认后再开，不与 `design-file-specs` 同窗改。

---

## 8. 数据来源

- 战略：`重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md` §0/§0.3/§7/§8；`docs/2026-11-30-p0-inquiry-chain-and-payment-wording-audit.md`。
- 调度：`.hermes/logs/lane-runs.jsonl`（截至 11-29 18:21）；`.hermes/logs/lane-status.json`（11-29 18:07）；`.hermes/logs/2026-11-29-ZP-k3-review.md`（9 PASS / 49 FAIL）；`2026-11-29-ZP-daily-content.md`、`2026-11-29-ZP-blog-deepfix.md`、`2026-11-29-ZP-cron-watchdog.md`。
- GSC：`重要文件/gsc-2026-11-28-four-window-analysis.json`、`gsc-2026-11-28-money-keyword-baseline-delta.csv`、`gsc-2026-11-28-focus-query-page-observed.csv`（窗 2026-10-30–11-26；缺行 ≠ 0）。
- 代码/线上：`src/lib/whatsapp-content.ts`、`src/app/[locale]/blog/[slug]/page.tsx`、`src/app/[locale]/guide/[slug]/page.tsx`、`src/components/analytics/TrackingEvents.tsx`、`src/components/quote/QuoteForm.tsx`、`src/app/api/quote-notify/route.ts`、`supabase/migrations/001/008`。
- 探针：2026-11-30 03:0x 本会话 `Invoke-WebRequest` 对 `https://zprintpro.com/api/quote-notify/`（GET/POST/honeypot/正常字段）；`quote_requests` anon INSERT（201）；本地 dev `localhost:3100` 渲染 + Chrome headless DOM。
