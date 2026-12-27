# 2026-12-27 Batch-R3：质量/真值只读审计（P0-C pet-food · P0-B waterproof/removable · D4 月曆矩阵）

> 来源战略：`重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md` §7.2/§7.3/§9.1/§9.5/§19（Batch-R3）
> 数据源：`docs/assets/2026-12-26/gsc-query-page-28d.csv`（sha `faad2cdd…f86`，actual_data_end 2026-12-24）+ `src/data/products.ts` 真值字段 + `src/data/blog-data/{zh-hk,en,ja}.json` 现行内容
> 边界：只读审计 + 修复包预注册。**零 src 改动**；修复 = `quality_repair_package`，受 12-30 D7 冻结门、K3 授权与卡流程约束；blog 车道当前持有 en.json（日曆卡执行中），P0-C 涉 pet-food 条目不冲突但仍属冻结面。

## 1. P0-C：pet-food-sticker-printing-guide 三语审计

- PDP 真值（fruit-food-label-stickers）：basePrice 0.22 / minQuantity **500** / material「食品級 BOPP／PE／PLA；大豆油墨」
- 门童证据：`check-brand-mentions.mjs --strict` A 类 0 命中（Siegwerk 不在品牌清单 → §0.23 人工判定仍适用）

### zh-hk（2728 字符）

- **zh-hk-MD-TABLE**（high）blog renderer has no markdown-table converter; clients see raw pipe rows
  - 证据：`| 目的地 | 標準 | 特快 | ⏎ |--------|------|------|`
- **zh-hk-BROKEN-SLASH**（high）orphan '/ EU LFGB' — likely stripped cert name left half-sentence
  - 证据：`A：要求印刷商提供 / EU LFGB 認證油墨證書，並確認標籤只貼喺包裝外層（Outer Surface）。如需直接`
- **zh-hk-UNSOURCED-CLAIMS**（high）§0.23/§0.36.2: no verifiable source; certify claims must become order-confirmation wording or be removed
  - 主张：[{"type": "third_party_ink_brand", "count": 1}, {"type": "certification_assertion", "count": 3}, {"type": "unsourced_survey_number", "count": 2}, {"type": "fsc_product_claim", "count": 1}]
- **zh-hk-MOQ-MISMATCH**（high）逐 SKU 对照：「標準防水貼紙 500 張起」与 fruit-food-label-stickers PDP minQuantity=500 一致；「模切貼紙 100 張起」与 die-cut-stickers PDP minQuantity=10 不一致；「定制形狀 1,000 張起」无对应 SKU 真值。修复须逐条对齐 products.ts 或删除，不得批量猜改
  - 证据：`起印量方面，模切貼紙 100 張起，標準防水貼紙 500 張起，定制形狀 1,000 張起。100 張模切 log`
  - 证据：`DA / EU LFGB 認證大豆油墨，500 張起印，4 色，1 專色印刷，順豐速遞香港 1-2 工作天，DHL 全球 7-10`

### en（5769 字符）

- **en-MD-TABLE**（high）blog renderer has no markdown-table converter; clients see raw pipe rows
  - 证据：`| Destination | Standard | Express | ⏎ |-------------|--------`
- **en-BROKEN-SLASH**（high）orphan '/ EU LFGB' — likely stripped cert name left half-sentence
  - 证据：`A: Require your printer to provide / EU LFGB ink Certification, and confirm labels a`
- **en-MALFORMED-H2**（medium）
  - 证据：`<h2>2026 Pet Food Market Trends . Three trends shape pet food packaging in 2026:`
- **en-UNSOURCED-CLAIMS**（high）§0.23/§0.36.2: no verifiable source; certify claims must become order-confirmation wording or be removed
  - 主张：[{"type": "third_party_ink_brand", "count": 1}, {"type": "certification_assertion", "count": 2}, {"type": "unsourced_survey_number", "count": 1}, {"type": "unsourced_market_stat", "count": 1}, {"type": "regulatory_citation_unverified", "count": 2}, {"type": "fsc_product_claim", "count": 1}]
- **en-MOQ-MISMATCH**（high）逐 SKU 对照：「標準防水貼紙 500 張起」与 fruit-food-label-stickers PDP minQuantity=500 一致；「模切貼紙 100 張起」与 die-cut-stickers PDP minQuantity=10 不一致；「定制形狀 1,000 張起」无对应 SKU 真值。修复须逐条对齐 products.ts 或删除，不得批量猜改
  - 证据：`MOQs: die-cut 100 pieces, standard waterproof 500 pieces, custom`
  - 证据：`shape 1,000 pieces. 100 die-cut logo stickers ~US$0.25-0.4`

### ja（3100 字符）

- **ja-MD-TABLE**（high）blog renderer has no markdown-table converter; clients see raw pipe rows
  - 证据：`| 仕向地 | 標準 | 速達 | ⏎ |--------|------|------|`
- **ja-UNSOURCED-CLAIMS**（high）§0.23/§0.36.2: no verifiable source; certify claims must become order-confirmation wording or be removed
  - 主张：[{"type": "third_party_ink_brand", "count": 1}, {"type": "regulatory_citation_unverified", "count": 1}, {"type": "fsc_product_claim", "count": 1}]

### P0-C 修复包预注册（待门后执行）

1. 3 处字面 Markdown 表格（3 语各 1 组）→ 改为 HTML `<table>`（渲染层现有约定）。
2. 断头句「提供 / EU LFGB…」→ 整句重写为订单确认措辞（如「油墨合规证书按订单要求提供」），不得只删词。
3. Siegwerk 第三方品牌 → 撤除品牌名，改「进口环保大豆油墨」（同 §0.31 门童 CRED 口径）。
4. FDA/LFGB/BPA/FSC 直接认证断言 → 改「按订单确认/要求提供证书」句式；「兩款都過到 FDA…」类直接断言删除。
5. 无来源数字（25% 主人 / US$140 billion / EFSA 引用）→ 删除或替换为自身白名单数据（per §0.28.8.2）。
6. MOQ 逐条对齐：「模切貼紙 100 張起」→ die-cut-stickers PDP 真值 10；「定制形狀 1,000 張起」无 SKU 真值 → 删；「500 張起」与 fruit-food-label 真值 500 一致可保留。
7. en 畸形 H2（`Trends . Three…`）→ 重写标题结构；meta/title 不动（§7.3 单独逐字稿另批）。

## 2. P0-B：waterproof / removable 真值审计

### removable-stickers（basePrice 0.45 / minQuantity 10 / material「PP 合成紙／PET 透明膜；可移膠」）

- **REM-ABS-RESIDUE**（high）：移除後不留殘膠 / no residue（zh ×3、en ×2、ja ×1 处） — 修法：改为风险边界表述（表面/时间/移除条件按订单确认），逐句重写不整批替换
- **REM-SUPERLATIVE**（medium）：「最X/best」类表述 ×2（en/zh） — 修法：撤除或改为可验证描述

### waterproof-stickers（basePrice 0.22 / minQuantity 10 / material「PVC 防水／PP 合成紙；可覆啞膜或光膜」）

- **WP-DURABILITY-UNQUALIFIED**（medium）：「防水防曬耐磨，適合戶外使用」未限定寿命/条件（zh 1 处主描述，en/ja 同步） — 修法：户外寿命按真值并加使用边界（表面/时长/订单确认）；不写无来源年限

- 与既有卡关系：`TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE`（SCHEDULED, gate=false, next 12-31）write_scope 已含「禁写『绝不残胶』类绝对承诺」——本审计把现行违规定位到句，供卡片执行时逐句重写。
- 实验边界：第二波 A 只能在 P0 线上验收后另开干净 PT 窗；保护词 `戶外可移貼紙` 26@8.81。

## 3. D4：月曆页型分工矩阵（只读预注册）

| query | 词总曝光 | 主行（页 曝光@位次） |
|---|---:|---|
| `月曆印刷` | 764 | /zh-hk/product/custom-calendars/ 341 @23.03; /zh-hk/category/calendars/ 245 @40.07; /zh-hk/blog/calendar-printing-guide/ 139 @44.95; /zh-hk/blog/corporate-calendar-customization-2027/ 32 @70.03 |
| `月曆訂製` | 318 | /zh-hk/product/custom-calendars/ 191 @28.89; /zh-hk/category/calendars/ 73 @48.36; /zh-hk/blog/corporate-calendar-customization-2027/ 45 @55.87; /zh-hk/blog/calendar-printing-guide/ 9 @62.00 |
| `訂做月曆` | 0 |  |
| `月曆` | 3 | /zh-hk/category/calendars/ 3 @77.67 |

- 漂移：12-25 基线 PDP 346@22.62 → 12-26 341@23.03；category 241@40.26 → 245@40.07（窗口滚动，结构未变）
- 首页资产：/zh-hk/blog/2027-monthly-calendar-printing-timetable/ 7 imp @8.29（唯一月曆词首页行）
- 决策状态：D4 = 先 SERP 复核后 K3 终裁（v2 §9.5）；SERP 待合规源；本矩阵只预注册页型分工

| 页型 | 角色 | 约束 |
|---|---|---|
| PDP custom-calendars | 主词主承接（月曆印刷/月曆訂製 PDP 行） | PDP/category 不同轮改（v2 §9.5 硬保护） |
| category/calendars | 泛词与品类导航 | 不同轮改 |
| blog calendar-printing-guide | 信息词与答案资产 | 月曆尺寸/大小 Blog 为硬保护词 |
| blog 2027 timetable | 时效/档期词（首页行 @8.29） | D7 冻结，9/15 类硬截止语言季资产 |

## 4. 机器证据

- `docs/assets/2026-12-27/batch-r3-p0c-pet-food-truth-audit.json` / `batch-r3-p0b-waterproof-removable-truth-audit.json` / `batch-r3-d4-calendar-page-type-matrix.json` / `batch-r3-summary.json`
- 生成器：`docs/assets/2026-12-27/build_batch_r3_audits.py`（数据更新重跑）
- 前批：`docs/2026-12-26-batch-r1-dynamic-pool-intent-review-and-protection-mapping.md`、`docs/2026-12-26-batch-r2-baseline-and-comparison-prereg.md`