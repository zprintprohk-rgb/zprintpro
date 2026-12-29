# query×page 承接审计 · 2026-12-29 (窗口 28d)

- 源: `docs\assets\2026-12-29\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-12-01…2026-12-28
- CSV sha256: `e69839afe8f3e86bc0c396ff94bf0867f0297e697a081b714a73fb1c5a27ec71`
- 覆盖: 3175 行 / 2391 查询 / 363 页面 / 76 点击 / 24728 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 10, 'INTENDED_HOLDS': 19, 'SPLIT': 5, 'INTENDED_ABSENT': 6, 'NO_DATA': 12}
- BLOG_SWALLOWS = 10 · INTENDED_HOLDS = 19

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 52.45 | 109 | /zh-hk/product/roll-up-banners/ | 67.01 |
| 學校印刷 | /zh-hk/blog/campus-education-printing-pillar-guide/ | 13.97 | 94 | /zh-hk/category/educational/ | 38.2 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 13.41 | 79 | /en/product/catalog-printing/ | 20.58 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 16.19 | 32 | /en/product/catalog-printing/ | 20.25 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 10.73 | 30 | /zh-hk/services/rush-printing-delivery/ | 22.5 |
| sticker printing | /en/blog/sticker-guide/ | 46.6 | 10 | /en/category/stickers/ | 67.0 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.44 | 9 | /zh-hk/product/certificates/ | 23.0 |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 18.25 | 4 | /en/product/catalog-printing/ | 41.75 |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 15.0 | 1 | /zh-hk/category/books/ | absent |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.0 | 1 | /ja/product/doujinshi-printing/ | absent |

## 转化页已守住的词（保护）

- 海報印刷 → /zh-hk/category/posters/ (pos 43.67, imps 87)
- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 29.93, imps 227)
- 書刊印刷 → /zh-hk/category/books/ (pos 52.66, imps 137)
- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 41.29, imps 142)
- 貼紙印刷 → /zh-hk/category/stickers/ (pos 43.98, imps 114)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 45.15, imps 128)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 44.54, imps 74)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 34.33, imps 72)
- 摺頁印刷 → /zh-hk/product/folded-leaflets/ (pos 28.29, imps 69)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 36.55, imps 71)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 49.66, imps 56)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 13.44, imps 64)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 12.75, imps 72)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 49.39, imps 28)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 6.8, imps 25)
- 香港印刷 → /zh-hk/ (pos 11.16, imps 19)
- パッケージ印刷 → /ja/category/packaging/ (pos 26.38, imps 8)
- removable stickers → /en/product/removable-stickers/ (pos 28.83, imps 6)
- certificate printing → /en/product/certificates/ (pos 23.5, imps 2)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 41.0 | 34.0 |
| /zh-hk/services/rush-printing-delivery/ | 25.0 | 20.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 16.0 | 15.0 |
| /en/blog/calendar-sizes-print-reference/ | 13.0 | 10.0 |
| /en/comiket-c109/ | 12.0 | 2.0 |
| /zh-hk/category/red-packets/ | 12.0 | 4.0 |
| /zh-hk/blog/christmas-card-printing-2026/ | 10.0 | 7.0 |
| /zh-hk/blog/calendar-sizes-print-reference/ | 9.0 | 4.0 |
| /zh-hk/blog/mtr-advertising-specs/ | 9.0 | 4.0 |
| /en/ | 8.0 | 5.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
