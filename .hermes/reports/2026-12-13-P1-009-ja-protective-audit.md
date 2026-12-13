# ZP-20261213-P1-009 ja 保护性观察审计

> 只读审计：未改内容、未提发布/扩量方案、未做机械翻译、未跑 git、未改 src/。
> 窗口 2026-11-14..2026-12-11；数据源 `docs/assets/2026-12-12/gsc-query-page-28d.csv`（UTF-8，2,933 数据行）。

## 结论

- ja 口径复算：498 行 / 473 查询 / 74 页 / 3 点击 / 2,848 展示 / 加权排名 **31.4117**，与任务卡 baseline 完全一致。
- 保护词 >=10 展示共 **73 条**；四指定词全部 0 点击，教材簇集中在 textbooks PDP，中綴じ在 saddle PDP，紙袋 強度落在已重定向到 guide 的 blog slug。
- `{PRODUCT_NAME}` = **0**（grep/python/node 三法一致）；`{locale}` 85 处是渲染期替换，非用户可见残留；模板修复属信任卫生，**不作排名改善归因**。
- 残留语言缺陷仍在：简中字符 raw 56 / 去噪后 user-facing **16**；繁中字形泄漏 **403** 处。
- 真值核对 24 项：MATCH 5 / **MISMATCH 8** / NO_SOURCE 11；线上 3/3 HTTP 200，**INVALID 0**。
- D3 口径有冲突：引用 SSoT 里 D3 = en_small_batch_stickers，ja 无 D3 记录（详见文末）。K3 裁决前 ja 不得扩量。

## 保护词现状表

| 查询 | 展示 | 点击 | 加权排名 | 观察主页（最高展示） | 类型 |
|---|---:|---:|---:|---|---|
| 教材 印刷製本 | 81 | 0 | 39.6573 | /ja/product/textbooks/ (53)；/ja/blog/textbook-printing-guide/ (28) | PDP + Blog |
| 教材 テキスト印刷 | 70 | 0 | 47.8400 | /ja/product/textbooks/ (70) | PDP |
| 中綴じ 冊子印刷 | 28 | 0 | 59.9600 | /ja/product/saddle-stitch-booklets/ (28) | PDP |
| 紙袋 強度 | 11 | 0 | 10.0000 | /ja/blog/eco-paper-bag-gsm/ (11) → 线上重定向到 /ja/guide/eco-paper-bag-gsm/ | Blog→Guide |
| コミケ 印刷 | 83 | 0 | 35.7212 | /ja/blog/comiket-printing-prep-guide/ | Blog |
| パッケージ印刷 | 63 | 0 | 32.6700 | /ja/category/packaging/ | category |
| 教科書 印刷 | 56 | 0 | 38.9509 | /ja/product/textbooks/ | PDP |
| ラベル 印刷 小ロット | 55 | 0 | 9.2011 | /ja/product/small-batch-stickers/ | PDP |
| カレンダー サイズ | 53 | 0 | 27.3000 | /ja/blog/calendar-sizes-print-reference/ | Blog |
| 両面カラー印刷 | 53 | 0 | 37.4700 | /ja/product/double-sided-flyers/ | PDP |
| 中綴じ 少部数 | 53 | 0 | 43.0200 | /ja/product/saddle-stitch-booklets/ | PDP |
| 壁掛けカレンダーサイズ | 52 | 0 | 18.8500 | /ja/blog/calendar-sizes-print-reference/ | Blog |
| 教材 印刷 製本 | 46 | 0 | 39.8217 | /ja/product/textbooks/ | PDP |
| カタログ 印刷 | 43 | 0 | 34.7000 | /ja/product/catalog-printing/ | PDP |

其余 59 条 >=10 展示查询（10–32 展示）全量见 JSON `queries.all_ge_10`；查询级加权排名按 ja 行 `sum(position*impressions)/sum(impressions)` 计算，已剔除落到 zh-hk 页的行。

## 残留缺陷

- `{PRODUCT_NAME}`：grep tool 0 / python 0 / node 0，**一致**；src/data 63 个文件全覆盖。
- 其余 `{...}`：python 85 / node 85，全部为 `{locale}`，位于 `src/data/pillar-content.ts`；由 `src/app/[locale]/guide/[slug]/page.tsx:95` 与 `blog/[slug]/page.tsx:863` 渲染时替换，**用户可见残留 = 0**，不构成模板缺陷。
- 简中字符：raw 56（python=node），剔除注释、搜索别名、zh-hk 字段及「双」（日文可用）后 **16 处**，分布 products-content 8 / category-seo 3 / blog-ja 2 / buying-guides 1 / pillar 1 / faq-ja 1。
- 例：`products-content.ts:2336`「独特的质感」；`:9739`「マット紙内页」；`:11136`「繁忙期产能」；`blog-data/ja.json:297`「自動車…车」；`faq/ja.json:60`「特价フロー」。
- 繁中字形泄漏：403 处（學/證/寫/價/橫/畢/國…），例 `products.ts:5237`「學術論文集・文學作品集」、`products-content.ts:11041`「紙質比較」、`:11069`「寫真品質」。
- 货币/MOQ 断句：`category-seo-content.ts:941`「1冊から」、`:1018`「50 冊 MOQ」均与 products.ts moq=10 矛盾；`products-content.ts:11104` 日本页写「HK$500 以上で送料無料」；`:11177` 日本页写「$99 以上で米国向け送料無料」。
- 双方法结论：**一致**（python 与 node 对 0 / 85 / 56 三项完全相同；grep tool 对 PRODUCT_NAME 亦为 0）。

## 真值阻断清单 (D3)

| ID | 表面 | ja 声明 | 真值（SSoT） | 判定 |
|---|---|---|---|---|
| TB-06 | textbooks PDP 首屏 | 単価 ¥100-1000；同屏又写 ¥1,288 | products.ts:6016 basePrice_ja=1288 | **MISMATCH（TOP）** |
| TB-07 | books 类目 saddle 卡 | ¥23.00/冊、一括 ¥3,580 | products.ts:5176 basePrice_ja=258 | MISMATCH |
| TB-08 | books 类目 perfect 卡 | ¥17.00/冊、一括 ¥6,160 | products.ts:5257 basePrice_ja=644 | MISMATCH |
| TB-09 | books 类目 hardcover 卡 | ¥800-4800 | products.ts:5338 basePrice_ja=1932 | MISMATCH |
| TB-10 | books 类目优势/规格/FAQ | 1冊から（デジタル） | books 全 SKU minQuantity=10 | MISMATCH |
| TB-11 | books 类目 market FAQ | 50 冊 MOQ | books 全 SKU minQuantity=10 | MISMATCH |
| TB-12 | textbooks 线上 FAQ / sku body | 本文157g・表紙250g | products.ts:6008 80–100g / 200g | MISMATCH |
| TB-13 | textbooks 线上 FAQ / sku body | 中綴じ8–64、無線64超 | products-content.ts:11061-11063 8–32 / 48+ | MISMATCH |
| TB-14 | 全 PDP 模板 | 送料無料 全国配送 | 两个真值源均无运费规则 | NO_SOURCE |
| TB-15 | 全 PDP 模板 | 品質不良は無料再印刷・全額返金 | 无退款政策记录 | NO_SOURCE |
| TB-16 | Why ZprintPro 模板 | 15年以上の実績 | 无来源；D6 要求删除无源统计 | NO_SOURCE |
| TB-17 | 全 PDP 模板 | ISO認証 / FSC認証紙 | 无证书文件；CERTIFICATION 规则一票否决 | NO_SOURCE |

全量 24 项见 JSON：MATCH 5（textbooks 价/MOQ、catalog 644、spiral 386、books FAQ 644/1932+10冊）；MISMATCH 8；NO_SOURCE 11（含即日 24h、3–5 営業日、DHL 2–4 vs 3–5、$99 米国免邮、95% 準時率、紙袋 1–2/3–5/5–8kg 承重、無料サンプル）。
D3 映射：任务称 D3 为 ja 无源声明；但引用 SSoT 的 **D3 = en_small_batch_stickers**，ja 对应的是 **D5（ja_education_campus_c109）+ D6（legacy_blog_claims，含 ja）**，不存在 ja 专属 D3 记录。本报告按任务口径映射 D3，同时标记 **D3-ID-COLLISION**，等 K3 确认裁决 ID；裁决前不提出任何取值。

## 线上核验

| URL | HTTP | {PRODUCT_NAME} | 价格/MOQ/承诺核对 |
|---|---|---|---|
| /ja/product/textbooks/ | 200 | 0 | ¥1,288 与 MOQ 10 = MATCH；¥100-1000、157g/250g、送料無料、15年、ISO、即日 = MISMATCH/NO_SOURCE |
| /ja/category/books/ | 200 | 0 | catalog 644、spiral 386、FAQ 644/1932 = MATCH；saddle 23、perfect 17、hardcover 800-4800、1冊/50冊 = MISMATCH |
| /ja/blog/eco-paper-bag-gsm/ | 200（重定向→/ja/guide/eco-paper-bag-gsm/） | 0 | 无价格/MOQ；GSM 承重与 FSC = NO_SOURCE |

web_fetch 三次均成功，INVALID = 0。补充：python urllib 直连返回 403、curl 返回 000（站点反爬/边缘拦截），属工具侧阻断，**不构成页面失败，也未按 0 计**。textbooks/books 两页正文被工具截断，但首屏/价格块/FAQ 已返回，未见 `{PRODUCT_NAME}`。

## 数据来源与命令

- GSC：`docs/assets/2026-12-12/gsc-query-page-28d.csv`（window 2026-11-14..2026-12-11），python csv 聚合；**本步未联网**。
- 真值：`src/data/products.ts`（basePrice_ja / minQuantity / specs）与 `.hermes/logs/commercial-truth-decisions-2026-11-13.json`（D1–D6、CERTIFICATION/REFUNDS/FULFILMENT 规则）。
- 复算命令：`$env:PYTHONIOENCODING="utf-8"; python -`（csv.DictReader；加权排名 = sum(pos*imps)/sum(imps)）；node 独立复算 `{PRODUCT_NAME}=0 / {locale}=85 / simp=56`。
- 线上：`web_fetch` 三次（textbooks、category/books、blog/eco-paper-bag-gsm）；slug 由 CSV + products.ts + pillar-content.ts 交叉确认为 `eco-paper-bag-gsm`，线上 blog 路径重定向到 guide。
- 模板修复：cccf745b 仅按信任卫生记录；本审计无排名因果声明、无取值建议、无扩量提案。
