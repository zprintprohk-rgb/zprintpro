# 2026-11-30 无在线支付战略重定基

- **VERDICT：COMPLETED（文档层）**——纠正真实成交模型与北极星；近 3 日有效工作不推倒、不回滚。
- **CONSUMED：**K3 2026-11-30 最新经营指令、两份无在线支付对话附件、11-28 主战略、11-29 P0 ledger 与车道日志、lane-status／cron 结果总线、11-28 GSC 三份结果文件，以及 WhatsApp／quote tracking／QuoteForm／PDP CTA／checkout／payment-methods 代码。
- **DELIVERED：**更新 `重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md`，在文首加入「2026-11-30 真实成交模型与北极星重定基」；保留旧正文为历史记录，冲突时以新章节为准。
- **NEXT：**待 K3 批准后，执行 P0 询盘链路与客户可见支付口径审计＋三语 CTA／预填／归因小批；不擅自删除支付、购物车或 checkout。

## 经营事实

定制品当前没有启用在线支付。真实链路为：搜索／AI 推荐 → 落地页 → 规格与预期管理 → WhatsApp／邮件／报价表单 → 合格询盘 → 人工报价 → 人工确认订单 → 线下收款。代码有 Airwallex、checkout、购物车，不等于经营上已启用在线支付。

## 保留／升级／降级

- **保留：**价格、MOQ、交期、免运真值收口；pillar `/guide/` 恢复；GSC 双方法复算；food-packaging 深度文章；调度结果总线。
- **升级为 P0：**三语 WhatsApp／邮件／表单承接，品类／SKU／数量／交货地／期望日期／档案状态采集与预填；表单真实送达；人工确认合格询盘及归因。
- **降级：**「防止在线成交亏损」改为「防止错误预期、报价返工与低质量询盘」。购物车／估算器若保留仍须价一致，但不能作为成交证据。
- **暂停而非删除：**纯支付集成、支付成功率与支付漏斗优化。
- **独立修复：**lane 白名单导致的交付缺失属于自动化交付链问题，不是撤销 SEO 工作的理由。

## 北极星与口径

新北极星为 **每周合格询盘数**，按 locale／landing page／词簇分组。GSC 展示、点击、CTR、排名为驱动指标；WA 与邮件点击为微转化，不等于询盘；表单 success 只有数据库及通知双向核验后才计提交成功。报价、确认订单、成交额仅在 K3 或人工台账提供真实汇总后统计，当前 `UNKNOWN / 待补`。

合格询盘与 30 天同品类去重为建议口径，标记 `WAITING_K3`，未写成已生效规则。旧「12-08 有效点击 ≥18／周」撤作硬目标，仅保留观察。

## 边界与未执行

- 当前读取到的最新车道结果截至 11-29；未声称 11-30 已运行。
- 未查 Supabase 真实数据或通知服务实际送达，未把代码存在当成数据存在。
- 未核验 QuoteForm 的 2 小时、15,000+、100+ 国家、4.9★ 等声明，只列入下一真值批。
- 本轮未改业务代码、未 commit、未 push、未占 SESSION_LOCK、未触碰 lane.lock。

## 数据来源

K3 2026-11-30 指令；附件《无在线支付 → 风险重评级 + 下一步最》《没有支持在线支付的，是通过whatsap》；主战略文件；`.hermes/logs/2026-11-29-p0-reconcile-ledger.md`、11-29 各车道日志、`lane-status.md`、`cron-execution-report.md`、`cron-watchdog-alerts.md`；`src/lib/whatsapp.ts`、`src/lib/quote-tracking.ts`、`src/lib/tracking.ts`、`src/components/quote/QuoteForm.tsx`、`src/components/product/PdpPurchaseButtons.tsx`、`src/app/[locale]/checkout/CheckoutClient.tsx`、`src/app/[locale]/payment-methods/page.tsx`；`重要文件/gsc-2026-11-28-four-window-analysis.json`、`gsc-2026-11-28-money-keyword-baseline-delta.csv`、`gsc-2026-11-28-focus-query-page-observed.csv`。
