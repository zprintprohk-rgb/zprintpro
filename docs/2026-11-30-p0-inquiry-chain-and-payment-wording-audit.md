# P0 询盘链路与客户可见支付口径审计（2026-11-30）

> 依据：`重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md` **§0 真实成交模型与北极星重定基**（2026-11-30 覆盖旧假设）。
> 北极星：**每周合格询盘数（locale × landing page × 词簇）**。报价数／确认订单／成交额在无人工台账前一律 `UNKNOWN`。
> 本文只记录**本轮实际改动**与**待批项**；不含排名承诺。

---

## 1. 三代真值对照（代码能力 / 页面口径 / 实际经营）

| 层 | 证据 | 结论 |
|---|---|---|
| 代码能力 | `src/lib/airwallex.ts`、`src/app/api/create-payment-session/route.ts`、`CheckoutClient.tsx`、`cart-context` | 存在完整支付与购物车实现，**但"存在"≠"已启用"** |
| 页面口径（改前） | `payment-methods`：`5 大付款通道`、`線上支付`、`全程在線透明`、`即時到賬，訂單立即進入生產`、`付款後 72 小時內全球交付`；PDP `立即購買` 直入 `/cart` | 把"可扫码收款"写成"在线成交 + 自动投产"，**超出经营事实** |
| 实际经营（K3） | 定制品**未启用在线支付**；订单经 WhatsApp／邮件沟通 → 人工报价 → 人工确认 → 线下收款 | 主链路 = 询盘型，不是支付型 |

**处置原则**：不删 cart／checkout／Airwallex（暂停不删除），只修**客户可见口径**与**承接/归因**。

---

## 2. 逐页面 / 逐文件审计表

| # | 页面 / 文件 | 现状（改前） | 判断 | 处置 |
|---|---|---|---|---|
| 1 | `/payment-methods` meta（三语，L23/29/36） | `5 大付款通道…30 秒報價後可選任一通道付款，72 小時全球交付` | 暗示在线自助成交 | ✅ **本轮改词**：人工报价与确认 → 按确认通道付款 → 收款后安排生产；交期以报价确认 |
| 2 | `/payment-methods` hero subtitle（三语） | `付款後 72 小時內全球交付` | 交付承诺与支付绑定，未核真值 | ✅ **本轮改词** |
| 3 | `/payment-methods` 信任徽章 | `全球 72 小時交付` / `72h Global Delivery` / `72 時間グローバル配送` | 同上 | ✅ **本轮改词** → `交期以報價確認` / `Lead Time at Quote` / `納期は見積もりで確認` |
| 4 | `/payment-methods` 区块标题 | `線上支付` / `Online Channels` / `オンライン決済` | 直接错标 | ✅ **本轮改词** → `付款通道` / `Payment Channels` / `お支払い方法` |
| 5 | `/payment-methods` 区块说明 | `從下單到收錢再到收貨，全程在線透明` | 与事实相反 | ✅ **本轮改词** |
| 6 | `/payment-methods` 通道 bullets | 微信 `即時到賬，訂單立即進入生產`；支付宝 `即時到賬，訂單自動觸發生產` | 承诺自动投产 | ✅ **本轮改词** → `確認收款後安排生產` |
| 7 | `/payment-methods` 流程卡（三语） | `進入生產 → 全球 72 小時交付` | 同上 | ✅ **本轮改词** → 按报价交期交付 |
| 8 | **5 个付款通道本体**（银行电汇／微信／支付宝／PayPal／闪速收款、账号、SWIFT、二维码说明） | 真实可用的**线下/扫码收款方式** | 事实成立，非"在线支付" | 🔒 **保留不动**（仅改框架表述） |
| 9 | `PdpPurchaseButtons` quoteOnly 分支 | 裸 `https://wa.me/8619880851334`（无 `?text=`） | 询盘零上下文，客服要重新问规格 | ✅ **本轮改**：改用 `getWhatsAppLinkProps(locale,{productName,quantity,source:'pdp-quote-only',extra:'SKU: …'})`，带预填 + 点击追踪 |
| 10 | `PdpPurchaseButtons` 购物车/立即購買 | 「立即購買」→ `/cart`，无任何口径说明 | 暗示可在线成交 | ✅ **本轮加一行真实口径**（三语）：`線上結算尚未開通：下單以 WhatsApp 或書面報價確認為準`；按钮与 cart 流程**保留** |
| 11 | `/cart` `CartClient`、`/checkout` `CheckoutClient`、`/order-confirmation` | 结算与支付 UI 完整 | 属"暂停不删除"范围 | 🔒 **保留**；建议下一批在 cart 顶部加同款口径提示（待批） |
| 12 | `help-center` 付款 FAQ | 与 payment-methods 同源表述 | 需与 #1 一致 | ⏳ **待批**：下一批统一改词（本轮未动） |
| 13 | `QuoteForm` 强声明（8 处） | `已服務 15,000+ 企業及品牌`、`Google 評價 4.9★`、`2 小時內回覆報價`、`100+ countries` | **未核真值** | ⏸ **待 K3**：不擅自保留为真实，也不擅自删除（按 §0.3 第 3 条） |
| 14 | 全站裸 `wa.me` 链 | 233 处引用，**213 处无预填**（blog-data 156 / buying-guides 42 / about 6 / 其他 9） | 无上下文 = 低质量询盘 | ⏳ **待批**：下一批做渲染层统一改写（blog 与 buying-guides 各一处渲染器），不逐条改内容 |
| 15 | `src/lib/tracking.ts` | 事件类型仅 9 种，无邮件点击 | 邮件归因缺失 | ✅ **本轮新增** `email-click` + `trackEmailClick()`（additive） |
| 16 | `src/lib/quote-tracking.ts` | WhatsApp / PDP / footer 点击**全部**写入 `quote_requests` 且 `status='new'` → 与询盘同表同状态 | 报表语义错误（点击被当询盘） | ✅ **本轮改**：仅 `source='quote-form'` 写 `status='new'`；其余写 `status='micro_click'`。**历史行不回洗**（见 §4） |

---

## 3. 询盘承接结构（改后）

| 入口 | 承接 | 已传字段 | 缺口 |
|---|---|---|---|
| quote-only PDP | WhatsApp（预填） | 品类名、MOQ 数量、SKU、source | 交货地、期望日期、档案状态 |
| 常规 PDP | 报价/WhatsApp 主 CTA + 购物车（附口径） | 品类、数量（组件内） | 交货地、期望日期 |
| `/quote/` 表单 | 表单 → Supabase + 通知 | 品类、数量、尺寸、材质、工艺、交期、备注、UTM | 档案状态（是否有稿件）字段 |
| `/contact/` | WhatsApp／邮件 | 视页面 | 统一结构化模板 |
| 博客／buying-guides | 裸 wa.me（213 处） | 无 | 全部（下一批渲染层解决） |

**下一批建议（需批准）**：给 QuoteForm 增两个可选字段 `delivery_city`、`expected_date`，并在 WhatsApp 模板固定 6 项（品类／SKU／数量+单位／交货地／期望日期／档案状态），使客服首轮即可报价。

---

## 4. 归因与报表语义（重要）

- **改后**：`quote_requests.status` = `new`（仅报价表单）／`micro_click`（WhatsApp、PDP、footer、sticky 等点击）。
- **历史污染声明**：本 commit 之前的 `quote_requests` 行把 WhatsApp 点击记为 `status='new'`，**与真实询盘混在一起，不能在报表中直接当询盘数**；统计"合格询盘"必须从本 commit 起按 `status='new'` 或人工台账计算，并对历史区间标注 `CONFLATED_BEFORE_2026-11-30`。
- 合格询盘口径（联系方式／品类／数量+单位／交货地，剔除重复与推销）与 30 天去重窗口：**`WAITING_K3`**，未拍板前不作硬规则。

---

## 5. 本轮验证

| 项 | 结果 |
|---|---|
| `npx tsc --noEmit` | **0**（与基线一致） |
| 编码检查 | 见提交前 `check-encoding` 结果 |
| 支付页三语残留扫描 | `線上支付`／`全程在線`／`即時到賬`／`72 小時` = 0 |
| PDP quote-only | 链接含 `?text=` 与 `#src=pdp-quote-only&sku=…&qty=…`（线上抽样待部署后复验） |
| 未删除项 | cart／checkout／Airwallex／`create-payment-session` **零改动** |

---

## 6. 待 K3 拍板（不阻塞本轮）

1. 合格询盘定义与去重窗口（30 天建议）。
2. `cart` / `checkout` 三条路：保留并加口径提示 / 降级为"报价车" / 下线（本轮仅保留）。
3. `QuoteForm` 的 `15,000+ 企業`、`4.9★`、`2 小時內回覆`：撤除 / 改弱表述 / 提供证据保留。
4. 是否批准下一批：blog + buying-guides 渲染层统一改写 213 处裸 `wa.me`（含 `#src=` 归因）。

**数据来源**：`重要文件/…flywheel…md` §0；`src/app/[locale]/payment-methods/page.tsx`；`src/components/product/PdpPurchaseButtons.tsx`；`src/lib/whatsapp.ts`；`src/lib/tracking.ts`；`src/lib/quote-tracking.ts`；`supabase/migrations/008_create_quote_requests.sql`；本轮 `rg` 扫描（233 处 wa.me / 213 裸链）。
