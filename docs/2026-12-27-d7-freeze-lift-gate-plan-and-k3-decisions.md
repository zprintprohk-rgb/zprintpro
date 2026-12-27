# 2026-12-27 D7 冻结解除（12-30）门禁计划 + K3 待拍板清单

> 状态快照：远端 main = `5235bdab`（2026-12-27 17:21:38 +08 CF success）；`TASK-20261226-AEO-SPEC-CTR-CALENDAR-PAPERBAG` 已 DONE_DEPLOYED
> 下一关键时点：12-30 冻结解除；12-28 12:05 k3-review 自然窗（迟到后补跑）；12-28 18:17 daily；2027-01-02 20:17 blog（只做幂等核验，不重做）。

## 一、12-29 ~ 01-02 到期卡（queue 实读，status=SCHEDULED/READY）

| next_check | 卡 | status | gate | owner | target |
|---|---|---|---|---|---|
| 2026-12-29 | `TASK-20261223-VERIFY-T1T2-AND-1215-1222-D7` | SCHEDULED | False | ZP-k3-review | 独立验收本批 T1/T2 + 12-22 P1-2…P2-5 批次到期复测（D7 窗） |
| 2026-12-30 | `TASK-20261230-CERT-GENERIC-FAQ-TRUTH` | SCHEDULED | False | ZP-daily-content | 仅对 certificates 切断 educational 泛用 FAQ 兜底并隐藏 school 6 步 conversion 块；保留 2 条证书专属 FAQ 与 MOQ 1 |
| 2026-12-30 | `TASK-20261230-RUSH-EN-JA-LOCALE-FAQ-I18N` | SCHEDULED | False | ZP-daily-content | 第一阶段只修 en/ja rush FAQ：建立 per-locale 同一 FAQ 数组，同时驱动 RushFaq 可见组件与 FAQPage schema；整页其余 CJK 另 |
| 2026-12-31 | `TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION` | SCHEDULED | None | ZP-k3-review | en catalog China 簇 P1-3 PDP 改版 D7 后裁决，决定是否复制规格模块到 exercise-books / adhesive-posters |
| 2026-12-31 | `TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE` | SCHEDULED | False | ZP-daily-content | /zh-hk/product/waterproof-stickers/ 戶外貼紙／防水貼紙 词页分工与规格差异桥（单 URL 单变量） |
| 2027-01-01 | `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE` | SCHEDULED | False | ZP-daily-content | 食品包裝印刷 G2 冲首页：Blog 桥接 + food-boxes PDP 采购规格比价卡 |
| 2027-01-01 | `TASK-20261230-RUSH-EXACT-QUERY-BRIDGE` | SCHEDULED | False | ZP-blog-deepfix | 即日印刷（10.42）与即日急件（13.80）：rush Blog 指南与 rush 服务页精确词桥接 |
| 2027-01-01 | `TASK-20270101-CERT-ZH-TSV-META-SINGLE-VAR` | SCHEDULED | False | ZP-weekly-meta | 證書印刷 certificates zh meta description 单变量对齐已上线纸材/交期真值（TSV 源头修改再生成） |
| 2027-01-01 | `TASK-20270101-CERT-EN-4DAY-PROOF-TITLE` | SCHEDULED | False | ZP-weekly-meta | certificates en <title> 去硬承诺 4-Day Proof 单变量（50–57 半角当量，58 硬拦） |
| 2027-01-01 | `TASK-20270101-ZH-BLOG-META-LEGACY-SHADOW-TRUTH` | SCHEDULED | False | ZP-daily-content | 讓 25 個中文 Blog URL 的線上 meta description 由目前錯配的英文 legacy 文案改為受控的繁體中文文案（優先採用已存在且通過清潔檢查的 blog- |
| 2027-01-01 | `TASK-20270101-JA-BLOG-META-500DUO-ARTIFACT-FIX` | SCHEDULED | False | ZP-daily-content | 修正 https://zprintpro.com/ja/blog/cosmetic-card-boxes-gang-run-japan/ 線上 meta description 中 |
| 2027-01-01 | `TASK-20270101-BLOG-INTERNAL-LINK-LOCALE-PREFIX-DIRECT` | SCHEDULED | False | ZP-daily-content | 把 5 篇 Blog 正文 content 中的無 locale 前綴 /quote/、/about/、/services/rush-printing-delivery/ 舊鏈接改 |
| 2027-01-01 | `TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE` | SCHEDULED | False | ZP-daily-content | /en/product/doujinshi-printing/ doujinshi printing 内链锚与规格相关性桥（不改 title/meta/H1） |
| 2027-01-02 | `TASK-20270102-GUIDE-PAPER-BAG-GSM-AEO-BRIDGE` | SCHEDULED | False | ZP-blog-deepfix | /en/guide/eco-paper-bag-gsm/ 克重首屏直答与规格选型桥（真源 src/data/pillar-content.ts，非 blog-data） |

## 二、D7 冻结解除后建议执行顺序（v2 §8/§9/§19）

1. **12-30 起 P0 质量修复**（需 K3 复核后放行，非自动）：
   - `FIX-20261030-BLOG-CERT-PHRASES`（READY, gate=None）：12-24 已标 SKIPPED_DUE_TO_D7_FREEZE_WINDOW，须 K3 复核后执行；
   - `FIX-20261125-SMALLBATCH-WORDING-RESIDUAL`（READY, gate=None）：同上，small-batch T1 HOLD 8.75 保护中。
2. **12-30 起 scheduled 卡**（按 next_check 顺序，仍受 gate/clean window 约束）：
   - 12-30 `TASK-20261230-CERT-GENERIC-FAQ-TRUTH`、`TASK-20261230-RUSH-EN-JA-LOCALE-FAQ-I18N`；
   - 12-31 `TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION`（k3-review）、`TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE`（含今日审计点名的绝对承诺修复）；
   - 2027-01-01 `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE`、`TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE`、`TASK-20261230-RUSH-EXACT-QUERY-BRIDGE` 等。
3. **冻结解除后先做一件事**：对各卡开工前刷新 query×page 基线（12-24→最新），确认 D7 观察窗从 2026-12-27 17:21 重新起算（日历卡 D7 = 2027-01-03）。

## 三、K3 待拍板（按优先级）

| # | 决策 | 选项/建议 | 阻塞 |
|---|---|---|---|
| 1 | W1 支付可见措辞 | 推荐 A：只改可见词、明示在线结算未开通，绝不删 checkout/cart/Airwallex | 阻断 W1 相关卡 |
| 2 | W2 价格真值 | en category/stickers `From $0.05` vs products.ts `0.32`；A1 柯式 HK$20 vs HK$45 需指明 | 阻断价格类卡 |
| 3 | **新产品真值表述**（今日审计新发现）：removable 的「無殘膠/不留殘膠/no residue」在 products.ts 真值源自身也写了；sku-seo-data 等 11 个文件+博客扩散 | 建议：K3 拍板同意改真值源措辞为风险边界表述，再按卡改 sku-seo-data（回 CSV 源头）与其他文件 | 阻断 12-31 waterproof 卡与 removable 相关卡 |
| 4 | pet-food 修复包（7 项，见 `docs/2026-12-27-batch-r3-quality-truth-audits.md`） | 等 12-30 冻结解除 + K3 授权后按卡执行 | 阻断 P0-C |
| 5 | 12-27 15:50 挂起的 blog 会话 approval | 可拒绝或忽略（该卡已 host 接管并上线，不再需要） | 仅清理 |
