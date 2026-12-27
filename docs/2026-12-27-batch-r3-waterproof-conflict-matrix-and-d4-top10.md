# 2026-12-27 Batch-R3 补全：waterproof/removable 冲突矩阵 + 批准稿草案 · D4 月曆 top 页型

> 来源战略：`重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md` §19 Batch-R3（waterproof 项 / 月曆项）
> 数据源：`docs/assets/2026-12-26/gsc-query-page-28d.csv`（sha `faad2cdd…f86`，actual_data_end 2026-12-24）+ `src/data/products.ts` 真值 + `src/data/sku-seo-data.ts` 等 7 个数据文件 + `src/data/blog-data/*.json`
> 边界：只读审计；修复受 12-30 D7 冻结 + K3 授权约束；本轮不修改任何 src。

## 1. 真值字段（products.ts）

### waterproof-stickers
- basePrice: 0.22
- basePrice_en: 0.32
- basePrice_ja: 41
- minQuantity: 10
- price_range: HK$0.22-1.0/張
- material: PVC 防水／PP 合成紙；可覆啞膜或光膜
- features_durability: 戶外短期耐候（无年限数字）
- turnaround: 5-7 天交期，DHL 全球 2-4 天（description）

### removable-stickers
- basePrice: 0.45
- basePrice_en: 0.37
- basePrice_ja: 46
- minQuantity: 10
- price_range: HK$0.45-1.60/張
- material: PP 合成紙／PET 透明膜；可移膠
- features_reusable: 3–5 次重貼（24 小時初黏測試）
- turnaround: 打樣時效以報價確認為準
- truth_contains_absolute_claim: products.ts name/title_zh/description/features 仍写「無殘膠/不留殘膠/leaves no residue」→ 真值源本身需 K3 拍板改措辞

## 2. 冲突矩阵

| ID | 严重度 | 声明 | 位置 | 真值对照 | 修法方向 |
|---|---|---|---|---|---|
| WP-DURABILITY-YEARS | high | 戶外 3 年不褪色 / 室內 5 年 / 3-5 年 / 5-7 年 / 80°C 洗碗機循環 | sku-seo-data(zh/en/ja desc+body), products-content.ts(3年×22), category-seo-content.ts, product-faqs.ts, blog z | products.ts 无年限声明，仅 features『戶外短期耐候』→ 冲突 | 删除全部年限与 80°C 洗碗机表述，改『短期戶外耐候；戶外使用邊界按材質與訂單確認』 |
| RM-ABSOLUTE-RESIDUE | high | 「無殘膠 / 不留殘膠 / no residue」绝对承诺 | products.ts(自身) + sku-seo-data(title/h1/name/body) + products-content.ts + product-faqs.ts + product-specs-i18 | products.ts 自身含该表述；v2 §9.1 与 TASK-20261231 write_scope 明文禁写『绝不残胶』类绝对承诺 → 需 K3 拍板改真值源措辞 | 改风险边界措辞：『可移除背膠；殘膠風險視表面、張貼時間與移除方式，按訂單確認』；title/H1/name 同步处理（属 SEO 字段变更，需单独逐字稿） |
| RM-MATERIAL-MISMATCH | high | sku-seo-data removable body 材质写 PVC 防水/可移 BOPP 透明 2.6mil/銅版紙 70磅 + 食品級膠水 | sku-seo-data(zh body), en desc『Vinyl or PP』, ja desc『防水 PVC/コート/透明』 | products.ts specs: PP 合成紙／PET 透明膜；可移膠 → 材质列表冲突; 『食品級膠水』无来源 | 材质列表按 products.ts specs 重写；删除『食品級膠水/間接食品接觸』或改按訂單確認 |
| RM-REMOVAL-90DAY | medium | en desc『90-day removal』 | sku-seo-data en description | products.ts 无此参数 → 无来源 | 删除 90-day 声明或按订单确认表述 |
| PRICE-MOQ-CONSISTENT | info | 价格/MOQ 与真值一致 | sku-seo title zh HK$0.22起 / 10張起, en $0.32 10 MOQ, ja ¥41 10枚; removable HK$0.45起 10張, en $0.37, ja ¥46 | products.ts basePrice 0.22/0.45, basePrice_en 0.32/0.37, basePrice_ja 41/46, minQuantity 10 → 全部一致 | 无需改价；后续修改不得触碰这些数字 |
| TURNAROUND-PARTIAL | medium | 交期：waterproof sku-seo『5-7 個工作天』vs products desc『5-7 天交期』一致；removable sku-seo『交期以報價確認』vs products title『時效以報價確認 | sku-seo-data, products.ts | 无冲突；但 products-content/category 等文件另有不同交期表述需开工时逐处核（未列入本轮扫描） | 执行卡开工时对 removable/waterproof 全字段做交期一致性复核 |

## 3. 各文件命中计数（只读 grep）

| 文件 | 命中 |
|---|---|
| `src/data/products.ts` | {"無殘膠": 2, "不留殘膠": 3, "no residue": 2, "3 年": 1} |
| `src/data/sku-seo-data.ts` | {"無殘膠": 8, "不留殘膠": 3, "no residue": 1, "3 年": 10, "3-5 年": 9, "5-7 年": 4, "80°C": 2, "洗碗機": 1, "食品級膠水": 10, "3.4 mil": 12, "2.6 mil": 12} |
| `src/data/category-seo-content.ts` | {"不留殘膠": 2, "no residue": 2, "3 年": 4, "3-5 年": 1} |
| `src/data/pillar-content.ts` | {"無殘膠": 1} |
| `src/data/product-faqs.ts` | {"不留殘膠": 1, "3-5 年": 1, "5-7 年": 1} |
| `src/data/products-content.ts` | {"不留殘膠": 6, "no residue": 3, "3 年": 22, "3-5 年": 2} |
| `src/data/product-specs-i18n.ts` | {"不留殘膠": 2} |
| `src/data/print-method-policy.ts` | {"無殘膠": 1} |
| `src/data/blog-data/zh-hk.json (content 汇总)` | {"無殘膠": 1, "不留殘膠": 3, "3 年": 48, "3-5 年": 14, "5-7 年": 11, "80°C": 5, "洗碗機": 4} |
| `src/data/blog-data/en.json (content 汇总)` | {"no residue": 4, "80°C": 5} |
| `src/data/blog-data/ja.json (content 汇总)` | {"3 年": 49, "3-5 年": 15, "5-7 年": 11, "80°C": 5} |

## 4. 批准稿草案（待 K3 拍板后按卡执行）

- **绝对承诺（removable）**：「無殘膠／不留殘膠／no residue」→「可移除背膠；殘膠風險視表面、張貼時間與移除方式，按訂單確認」。title/H1/name 属 SEO 字段 → 单独逐字稿另批（§7.3 同口径）。
- **耐久年限（waterproof/removable）**：删除 3 年／3-5 年／5-7 年／80°C 洗碗機；改「PVC 防水面材 + 覆膜；戶外使用邊界按材質與訂單確認」。
- **材质列表（removable）**：按 products.ts specs 统一为「PP 合成紙／PET 透明膜；可移膠」；撤除 PVC 3.4mil / BOPP 2.6mil / 銅版紙 70 磅 / 「食品級膠水」。
- **en 90-day removal**：删除（无真值）。
- **价格/MOQ**：不改（0.22/0.45 · 10 · en 0.32/0.37 · ja 41/46 与真值一致）；后续任何修改不得触碰。
- **真值源 products.ts 自身含「無殘膠」**：需 K3 拍板是否先改真值源措辞（建议改），再按卡改 sku-seo-data 与其它文件（SOP-5：sku-seo-data 派生字段回 CSV 源头重生成）。

## 5. D4 月曆：12-26 实际 top 页型（126 个 calendar 相关 query 聚合）

| 排名 | 页 | 曝光 | 点击 | 加权位次 | 页型 |
|---:|---|---:|---:|---:|---|
| 1 | `/zh-hk/product/custom-calendars/` | 618 | 0 | 25.55 | PDP |
| 2 | `/zh-hk/category/calendars/` | 357 | 1 | 43.25 | category |
| 3 | `/en/blog/calendar-sizes-print-reference/` | 277 | 0 | 40.47 | en Blog |
| 4 | `/en/blog/calendar-printing-guide/` | 262 | 0 | 15.71 | en Blog（本次改） |
| 5 | `/zh-hk/blog/calendar-printing-guide/` | 155 | 0 | 45.84 | zh Blog |
| 6 | `/zh-hk/blog/corporate-calendar-customization-2027/` | 104 | 0 | 60.9 | zh Blog |
| 7 | `/zh-hk/blog/calendar-sizes-print-reference/` | 51 | 2 | 7.35 | zh Blog（首页行） |
| 8 | `/en/product/desk-calendars/` | 31 | 0 | 20.1 | PDP |
| 9 | `/zh-hk/product/desk-calendars/` | 16 | 0 | 55.81 | PDP |
| 10 | `/zh-hk/blog/2027-monthly-calendar-printing-timetable/` | 13 | 0 | 15.16 | zh Blog |
| 11 | `/en/product/custom-calendars/` | 7 | 0 | 15.57 | PDP |
| 12 | `/ja/product/custom-calendars/` | 5 | 0 | 84.6 | PDP |

- 观察：月曆词簇 126 个 query 中，最大承接是 PDP custom-calendars 618 imp @25.55、category 357 @43.25；en 尺寸指南 Blog 277 @40.47、en 日曆 guide 262 @15.71（本次部署新增尺寸模块，D7 观察起点 2027-01-03）；zh 尺寸 Blog 51 imp 2 clicks @7.35 是首页行。
- D4 仍为「先 SERP 复核后 K3 终裁」；SERP 待合规源；本轮只提供页型事实，不改任何页面。
