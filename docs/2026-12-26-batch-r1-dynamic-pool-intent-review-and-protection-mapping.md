# 2026-12-26 Batch-R1：动态池 48 项意图复核 + 21 项保护注册映射（只读 / docs-only）

> 来源战略：`重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md` §5.2 / §6.2 / §8.5 / §9 / §19（Batch-R1）
> 证据 CSV：`docs/assets/2026-12-25/independent-evaluation-dynamic-g1-g2-outside-fixed.csv`（48 行）、`docs/assets/2026-12-25/independent-evaluation-experiment-protection-registry.csv`（21 行）；source_csv_sha256 `9048148d128546c866f6b3828ba36ee19449f6fda14196e24918cef0e73b53ff`（12-25 GSC query×page 28d）
> 边界：48 项是**候选**，不是 48 个带钱词；品牌／活动／支付／信息／错位意图不得计入「产品钱词首页增长」。本轮只读 + docs-only，零 `src/`、零 queue 状态、零 schedule、零 push。

## 1. 48 项意图复核结果（六类意图 + 待核）

| 意图分桶 | 数量 | 说明 |
|---|---:|---|
| 产品商业 | 28 | 产品购买/定制/供应/规格，可进入产品钱词候选池 |
| 品牌 | 4 | 品牌词/品牌变体，只保护品牌路由，不与非品牌获客混算 |
| 活动 | 7 | C109 / nengajo 季节活动，保护信息新鲜度，不硬转产品词 |
| 支付 | 2 | Alipay 支付词，排除出产品钱词优先级 |
| 信息 | 5 | 答案/尺寸/研究类，保答案资产，不硬改销售标题 |
| 错位 | 1 | 疑似错位意图，只诊断不强化销售文案 |
| 待核 | 1 | query 语义待 SERP 复核，暂不进入产品钱词优先 |
| **合计** | **48** | |

### 1.1 产品商业 28 项（可进产品钱词候选池）

| # | locale | query | 主承接页 | 主行位次 | 主行曝光 | 簇 | 优先级 |
|---:|---|---|---|---:|---:|---|---|
| 6 | ja | `ラベル 印刷 小ロット` | `/ja/product/small-batch-stickers/` | 8.05 | 64 | small-batch-stickers-ja | P0-ja |
| 8 | zh-hk | `禮物紙袋邊度買` | `/zh-hk/product/gift-bags/` | 6.20 | 15 | paper-bags-gift-bags | P1-protect |
| 13 | ja | `型抜きステッカー` | `/ja/product/die-cut-stickers/` | 7.55 | 20 | die-cut-stickers-ja | P0-ja |
| 14 | ja | `ステッカー印刷 小ロット ロゴ` | `/ja/product/small-batch-stickers/` | 10.16 | 19 | small-batch-stickers-ja | P0-ja |
| 15 | ja | `透明ステッカー` | `/ja/product/transparent-stickers/` | 2.17 | 18 | transparent-stickers-ja | P0-ja |
| 17 | ja | `食品パッケージ 製作` | `/ja/product/food-boxes/` | 6.65 | 17 | food-boxes-ja | P0-ja |
| 18 | zh-hk | `畢業紀念冊香港` | `/zh-hk/product/graduation-yearbook/` | 4.64 | 14 | graduation-yearbook-zh | P1-protect |
| 20 | ja | `パッケージ 印刷 食品` | `/ja/product/food-boxes/` | 5.06 | 16 | food-boxes-ja | P0-ja |
| 21 | ja | `シール印刷 小ロット 安い` | `/ja/category/stickers/` | 1.00 | 11 | stickers-category-ja | P0-ja |
| 22 | zh-hk | `香港紙袋` | `/zh-hk/product/large-bags/` | 7.10 | 10 | paper-bags-zh | P1-protect |
| 23 | en | `food grade boxes supplier` | `/en/product/food-boxes/` | 6.50 | 14 | food-boxes-en | P0-en |
| 24 | zh-hk | `旺角 印 poster` | `/zh-hk/blog/retail-shop-poster-printing-guide/` | 4.18 | 11 | posters-zh-blog | P1-protect |
| 25 | zh-hk | `畢業特刊` | `/zh-hk/product/graduation-yearbook/` | 1.08 | 13 | graduation-yearbook-zh | P1-protect |
| 27 | ja | `ロールラベル` | `/ja/product/roll-stickers/` | 3.09 | 11 | roll-stickers-ja | P0-ja |
| 28 | ja | `中綴じ 印刷 激安` | `/ja/product/saddle-stitch-booklets/` | 6.27 | 11 | saddle-stitch-ja | P1-protect |
| 31 | zh-hk | `燙金貼紙` | `/zh-hk/product/foil-stickers/` | 8.91 | 11 | foil-stickers-zh | P1-protect |
| 32 | ja | `中 綴じ 印刷 激安` | `/ja/product/saddle-stitch-booklets/` | 6.60 | 10 | saddle-stitch-ja | P1-protect |
| 33 | ja | `大型封筒` | `/ja/product/large-envelopes/` | 2.40 | 10 | large-envelopes-ja | P1-protect |
| 35 | ja | `防水ステッカー` | `/ja/product/waterproof-stickers/` | 14.00 | 31 | waterproof-stickers-ja | P1-ja-g2 |
| 38 | zh-hk | `印喜帖推薦` | `/zh-hk/category/wedding-invitations/` | 14.44 | 16 | wedding-invitations-zh | P1-protect |
| 39 | zh-hk | `戶外海報` | `/zh-hk/product/outdoor-posters/` | 12.06 | 16 | outdoor-posters-zh | P1-protect |
| 41 | zh-hk | `香港印刷` | `/zh-hk/` | 10.90 | 20 | home-industry-broad | P0-protect |
| 42 | zh-hk | `可移貼` | `/zh-hk/product/removable-stickers/` | 13.46 | 13 | removable-stickers-zh | P1-protect |
| 43 | zh-hk | `易 拉架` | `/zh-hk/blog/roll-up-banner-printing-guide/` | 10.92 | 12 | roll-up-banner-zh-blog | P1-protect |
| 44 | ja | `大判封筒` | `/ja/product/large-envelopes/` | 15.00 | 13 | large-envelopes-ja | P1-protect |
| 45 | zh-hk | `燙金印刷` | `/zh-hk/blog/foil-stamping-3-applications-2026/` | 11.91 | 11 | foil-stamping-zh-blog | P1-protect |
| 46 | ja | `化粧品パッケージ` | `/ja/product/cosmetic-boxes/` | 15.42 | 12 | cosmetic-boxes-ja | P1-protect |
| 47 | ja | `ラミネート メニュー表 プリント` | `/ja/product/laminated-menus/` | 12.00 | 10 | laminated-menus-ja | P1-protect |

### 1.2 非产品商业 20 项（不计入产品钱词成果）

| # | locale | query | 桶 | 主承接页 | 主行位次 | 主行曝光 | 首步 |
|---:|---|---|---|---|---|---:|---:|---|
| 1 | zh-hk | `c109` | 活动 | `/zh-hk/comiket-c109/` | 9.39 | 464 | 保护活动页与信息新鲜度，不并入产品钱词 |
| 2 | zh-hk | `c109 日期` | 活动 | `/zh-hk/comiket-c109/` | 10.49 | 173 | 与 C109 同页保护 |
| 3 | zh-hk | `智印港` | 品牌 | `/zh-hk/` | 1.13 | 23 | 保护品牌路由，不与非品牌获客混算 |
| 4 | en | `flash collect alipay` | 支付 | `/en/payment-methods/` | 7.03 | 90 | 排除出产品钱词优先级 |
| 5 | en | `zprintpro` | 品牌 | `/en/` | 5.37 | 19 | 保护品牌路由 |
| 7 | en | `alipay flash collect` | 支付 | `/en/payment-methods/` | 7.50 | 48 | 排除出产品钱词优先级 |
| 9 | en | `nengajo cards 2027` | 活动 | `/en/nengajo-2027/` | 8.38 | 24 | 保护季节页，单独计季节指标 |
| 10 | en | `c109 doujinshi convention official website` | 活动 | `/en/comiket-c109/` | 4.87 | 23 | 保护信息准确性，不硬转产品词 |
| 11 | en | `nengajo 2027` | 活动 | `/en/nengajo-2027/` | 9.61 | 23 | 同 #9 季节页保护 |
| 12 | en | `best paper for calendar printing` | 信息 | `/en/blog/calendar-printing-guide/` | 2.09 | 22 | 保答案资产，评估自然规格报价桥 |
| 16 | en | `c109 doujinshi` | 活动 | `/en/comiket-c109/` | 6.71 | 17 | 保护活动资产，与 doujin PDP 分开测量 |
| 19 | en | `buy custom book reports` | 错位 | `/en/product/perfect-bound-books/` | 1.00 | 16 | 不强化销售文案；先查为何获得曝光 |
| 26 | en | `what are the latest custom calendar makers in 2027 and how do they compare?` | 信息 | `/en/blog/calendar-printing-guide/` | 3.55 | 11 | 不编造比较名单；保答案与真实选择标准 |
| 29 | ja | `卓上カレンダーとは` | 信息 | `/ja/product/desk-calendars/` | 1.00 | 11 | 核信息意图，不把 PDP 硬改销售标题 |
| 30 | zh-hk | `c109日期` | 活动 | `/zh-hk/comiket-c109/` | 9.73 | 11 | 与 C109 词同页保护 |
| 34 | en | `zprint` | 品牌 | `/en/` | 10.98 | 43 | 只保护品牌路由，不做非品牌成果 |
| 36 | en | `a5 flyer size` | 信息 | `/en/guide/flyer-sizes-compared/` | 10.70 | 20 | 保答案页，评估自然商业桥 |
| 37 | en | `z print` | 品牌 | `/en/` | 12.55 | 22 | 同 #34 品牌路由保护 |
| 40 | zh-hk | `環保電子訂製` | 待核 | `/zh-hk/product/eco-flyers/` | 14.85 | 13 | 先核 query 含义与页面匹配，不直接优化 |
| 48 | zh-hk | `月曆 尺寸` | 信息 | `/zh-hk/blog/calendar-sizes-print-reference/` | 12.50 | 10 | 保护尺寸 Blog，纳入 D4 页型矩阵 |

## 2. 21 项实验级保护注册 → 候选卡映射（14 张簇级卡）

> 规则：21 项不是全站永久冻结；**任何改动同 URL／同簇的卡必须把命中项写入 `queries_protected`**，并预注册基线、切片、波动带与回滚条件。

| 卡 ID | 范围 | 保护词（`queries_protected`） | 映射类型 |
|---|---|---|---|
| `CARD-FOOD-ZH` | zh-hk food-boxes 规格/FAQ 包（WP1） | `包裝食品 裡印` | same_url |
| `CARD-REMOVABLE-ZH` | zh-hk removable stickers（第二波 A，未开卡） | `戶外可移貼紙` | same_url |
| `CARD-MENUS-ZH` | zh-hk pvc-menus | `膠片餐牌` | same_url |
| `CARD-PAPERBAG-JA` | ja eco-paper-bags | `環境配慮素材 紙袋`、`環境配慮 紙袋` | same_url |
| `CARD-PAPERBAG-ZH` | zh-hk kraft-paper-bags | `紙袋 香港` | same_url |
| `CARD-CERTIFICATES-ZH` | zh-hk certificates（Blog 主行 + PDP 目标） | `證書印刷` | cross_url_cluster |
| `CARD-BOOKS-EN` | en books（Blog 主行 + category 目标） | `is it worth paying for expedited book printing or should i just plan ahead?`、`perfect bound book printing wholesaler` | cross_url_cluster, same_url |
| `CARD-POSTERS-ZH` | zh-hk posters 簇（art-posters） | `海報印刷一張`、`outdoor poster`、`a1海報` | same_url |
| `CARD-BANNERS-ZH` | zh-hk banners 簇（roll-up Blog） | `澳門易拉架size`、`banner 即日` | cross_url_cluster, same_url |
| `CARD-FLYERS-EN` | en flyers 簇（flyer-sizes-compared cluster + category） | `flyers – a4, a5, a6`、`a4 flyer` | cross_url_cluster, same_url |
| `CARD-DOUJIN-EN` | en doujinshi-printing | `doujin printing` | same_url |
| `CARD-CALENDAR-EN` | en calendar 簇（Blog 主行） | `what is the standard size of a calendar?`、`how do i choose the right size wall calendar for my space?` | same_url |
| `CARD-BOOKS-JA` | ja saddle-stitch-booklets | `中 綴じ 冊子 印刷 激安` | same_url |
| `CARD-STICKERS-EN` | en stickers 簇（die-cut-stickers） | `cheap die cut stickers with unique custom shapes.` | same_url |

### 2.1 21 项逐条映射表

| # | locale | query | 动作 | 主承接页 @位次 | 目标页 | 卡 ID | 映射 |
|---:|---|---|---|---|---|---|---|
| 1 | zh-hk | `包裝食品 裡印` | CTR | `/zh-hk/product/food-boxes/` @3.48 | `/zh-hk/product/food-boxes/` | `CARD-FOOD-ZH` | same_url |
| 2 | zh-hk | `戶外可移貼紙` | CTR | `/zh-hk/product/removable-stickers/` @8.81 | `/zh-hk/product/removable-stickers/` | `CARD-REMOVABLE-ZH` | same_url |
| 3 | zh-hk | `膠片餐牌` | CTR | `/zh-hk/product/pvc-menus/` @9.77 | `/zh-hk/product/pvc-menus/` | `CARD-MENUS-ZH` | same_url |
| 4 | ja | `環境配慮素材 紙袋` | CTR | `/ja/product/eco-paper-bags/` @10.43 | `/ja/product/eco-paper-bags/` | `CARD-PAPERBAG-JA` | same_url |
| 5 | zh-hk | `紙袋 香港` | CTR | `/zh-hk/product/kraft-paper-bags/` @9.56 | `/zh-hk/product/kraft-paper-bags/` | `CARD-PAPERBAG-ZH` | same_url |
| 6 | zh-hk | `證書印刷` | CTR | `/zh-hk/blog/certificate-printing-guide/` @9.75 | `/zh-hk/product/certificates/` | `CARD-CERTIFICATES-ZH` | cross_url_cluster |
| 7 | ja | `環境配慮 紙袋` | OBSERVE | `/ja/product/eco-paper-bags/` @5.33 | `/ja/product/eco-paper-bags/` | `CARD-PAPERBAG-JA` | same_url |
| 8 | en | `is it worth paying for expedited book printing or should i just plan ahead?` | OBSERVE | `/en/blog/book-buying-guide/` @6.88 | `/en/category/books/` | `CARD-BOOKS-EN` | cross_url_cluster |
| 9 | zh-hk | `海報印刷一張` | DEPTH | `/zh-hk/product/art-posters/` @1.62 | `/zh-hk/product/art-posters/` | `CARD-POSTERS-ZH` | same_url |
| 10 | zh-hk | `澳門易拉架size` | OBSERVE | `/zh-hk/blog/roll-up-banner-printing-guide/` @10.50 | `/zh-hk/blog/roll-up-banner-printing-guide/` | `CARD-BANNERS-ZH` | same_url |
| 11 | zh-hk | `outdoor poster` | OBSERVE | `/zh-hk/product/outdoor-posters/` @6.29 | `/zh-hk/product/outdoor-posters/` | `CARD-POSTERS-ZH` | same_url |
| 12 | en | `flyers – a4, a5, a6` | OBSERVE | `/en/blog/flyer-sizes-compared/` @5.83 | `/en/category/flyers/` | `CARD-FLYERS-EN` | cross_url_cluster |
| 13 | en | `doujin printing` | OBSERVE | `/en/product/doujinshi-printing/` @7.60 | `/en/product/doujinshi-printing/` | `CARD-DOUJIN-EN` | same_url |
| 14 | en | `perfect bound book printing wholesaler` | OBSERVE | `/en/product/perfect-bound-books/` @10.40 | `/en/product/perfect-bound-books/` | `CARD-BOOKS-EN` | same_url |
| 15 | en | `what is the standard size of a calendar?` | OBSERVE | `/en/blog/calendar-printing-guide/` @2.20 | `/en/blog/calendar-printing-guide/` | `CARD-CALENDAR-EN` | same_url |
| 16 | ja | `中 綴じ 冊子 印刷 激安` | OBSERVE | `/ja/product/saddle-stitch-booklets/` @7.60 | `/ja/product/saddle-stitch-booklets/` | `CARD-BOOKS-JA` | same_url |
| 17 | zh-hk | `a1海報` | OBSERVE | `/zh-hk/product/a1-posters/` @1.00 | `/zh-hk/product/a1-posters/` | `CARD-POSTERS-ZH` | same_url |
| 18 | en | `a4 flyer` | OBSERVE | `/en/product/a4-flyers/` @9.00 | `/en/product/a4-flyers/` | `CARD-FLYERS-EN` | same_url |
| 19 | zh-hk | `banner 即日` | OBSERVE | `/zh-hk/` @9.00 | `/zh-hk/category/banners/` | `CARD-BANNERS-ZH` | cross_url_cluster |
| 20 | en | `how do i choose the right size wall calendar for my space?` | OBSERVE | `/en/blog/calendar-printing-guide/` @8.00 | `/en/blog/calendar-printing-guide/` | `CARD-CALENDAR-EN` | same_url |
| 21 | en | `cheap die cut stickers with unique custom shapes.` | OBSERVE | `/en/product/die-cut-stickers/` @5.00 | `/en/product/die-cut-stickers/` | `CARD-STICKERS-EN` | same_url |

## 3. ja 7 个重点商业词（v2 §8.5 WP5）

| query | 目标页 | 簇 | 基线（主行曝光 @位次 / 词总） | 只读动作 |
|---|---|---|---|---|
| `ラベル 印刷 小ロット` | `/ja/product/small-batch-stickers/` | small-batch | 64 @8.05 / 68 | 同国家/设备记录 title link、snippet、搜索功能、前十页型；核小批量、logo、材料与报价输入匹配 |
| `ステッカー印刷 小ロット ロゴ` | `/ja/product/small-batch-stickers/` | small-batch | 19 @10.16 / 19 | 与小ロット词同页归簇，不拆两张冲突卡 |
| `型抜きステッカー` | `/ja/product/die-cut-stickers/` | die-cut | 20 @7.55 / 20 | 保护首页行，查刀模/形状/文件说明与实际摘要 |
| `透明ステッカー` | `/ja/product/transparent-stickers/` | transparent | 18 @2.17 / 18 | 高位零点击先查搜索功能、意图与实际摘要；不因 0 点击直接重写标题 |
| `食品パッケージ 製作` | `/ja/product/food-boxes/` | food-boxes | 17 @6.65 / 17 | 与 #20 组成 ja 食品包装保护/诊断簇，核真实规格与摘要 |
| `パッケージ 印刷 食品` | `/ja/product/food-boxes/` | food-boxes | 16 @5.06 / 16 | 同 ja 食品包装保护簇；不把中文食品包装文案直译为日语；不造认证 |
| `防水ステッカー` | `/ja/product/waterproof-stickers/` | waterproof | 31 @14.00 / 31 | 与中文 waterproof 共用真值来源，独立记录日语 SERP；中文质量修复未完成前不另开日语排名实验 |

## 4. 2 个特殊词（Batch-R1 点名）

| query | locale | 目标页 | 复核桶 | 诊断类型 | 说明 |
|---|---|---|---|---|---|
| `food grade boxes supplier` | en | `/en/product/food-boxes/` | 产品商业 | en 商业池补入 | 保护＋SERP 诊断 |
| `buy custom book reports` | en | `/en/product/perfect-bound-books/` | 错位(疑似) | 错位诊断 | 不强化销售文案；先查为何获得曝光 |

## 5. 资产与渲染源校验（卡片前置门）

- 48 个动态候选主承接页：**全部存在**（渲染源：products.ts / blog-data / buying-guides.ts / pillar-content.ts cluster / 静态路由）
- 21 项保护涉及的 主承接页 + 目标页：**全部存在**
- 卡片草稿占位词检查：**0 个占位符**（`<自动合并完整注册表命中项>` 等未出现）；每张卡 `queries_protected` 均有实际保护词
- 渲染源注册计数：products 83 / categories 16 / blog-data zh-hk 101 en 102 ja 101 / buying-guides 10 / cluster 12
- 机器证据：`docs/assets/2026-12-26/batch-r1-render-source-registry.json`、`batch-r1-intent-review-48.json/.csv`、`batch-r1-protection-mapping-21.json`、`batch-r1-summary.json`
- 生成器：`docs/assets/2026-12-26/build_batch_r1_registry.py`（数据更新重跑，不手改输出）

## 6. 与 12-26 k3-review GSC 更新的对账备注

- 12-26 GSC 新包（actual_data_end=2026-12-24）固定集 T1：zh-hk 19→18（`outdoor poster` 7→6 imps，6.29→15.00 边界位移，非页面掉首页）、en 11 持平、ja 2 持平。
- 该 `outdoor poster` 同时是 21 项保护 #11（`/zh-hk/product/outdoor-posters/` 6.29 @ 7 imps）；后续任何触碰该 URL 的卡必须把它列入 `queries_protected`，且不得把边界波动写成转化下滑。
- 48 项池与固定集分开统计；动态池跨窗成员可变，不拿来算固定集 T1 增量。

## 7. 下一步（Batch-R2 只读 SERP 与执行卡）

- 按 v2 §19 Batch-R2：food（zh/en）／doujin（en/ja）／catalog／adhesive／ja 5 簇 完成同国家/设备 SERP 记录、比较 URL 预注册与切片。
- 本批不对任何页面做修改；所有卡仍以 DRAFT_READ_ONLY 状态存在，等 K3 授权与门禁（多数 `eligible_after` 12-30 或更晚）。
