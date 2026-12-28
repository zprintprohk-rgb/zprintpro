# query×page 承接审计 · 2026-12-28 (窗口 28d)

- 源: `docs\assets\2026-12-28\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-11-30…2026-12-27
- CSV sha256: `9c25c1be37900868d34c7fafaa800a6478c7b9c27ee3645dddffc49562b50c6f`
- 覆盖: 3167 行 / 2380 查询 / 361 页面 / 77 点击 / 24528 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 11, 'INTENDED_HOLDS': 20, 'SPLIT': 4, 'INTENDED_ABSENT': 6, 'NO_DATA': 11}
- BLOG_SWALLOWS = 11 · INTENDED_HOLDS = 20

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 52.3 | 103 | /zh-hk/product/roll-up-banners/ | 67.54 |
| 學校印刷 | /zh-hk/blog/campus-education-printing-pillar-guide/ | 13.96 | 91 | /zh-hk/category/educational/ | 37.75 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 13.46 | 83 | /en/product/catalog-printing/ | 20.62 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 15.83 | 41 | /en/product/catalog-printing/ | 22.14 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 10.73 | 30 | /zh-hk/services/rush-printing-delivery/ | 22.5 |
| sticker printing | /en/blog/sticker-guide/ | 46.6 | 10 | /en/category/stickers/ | 67.0 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.6 | 10 | /zh-hk/product/certificates/ | 23.0 |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 17.8 | 5 | /en/product/catalog-printing/ | 41.75 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.5 | 2 | /ja/product/doujinshi-printing/ | absent |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 15.0 | 1 | /zh-hk/category/books/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 17.0 | 1 | /ja/category/posters/ | absent |

## 转化页已守住的词（保护）

- 海報印刷 → /zh-hk/category/posters/ (pos 44.75, imps 87)
- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 30.07, imps 225)
- 書刊印刷 → /zh-hk/category/books/ (pos 53.88, imps 133)
- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 40.04, imps 146)
- 貼紙印刷 → /zh-hk/category/stickers/ (pos 44.11, imps 116)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 45.31, imps 129)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 45.56, imps 75)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 34.27, imps 73)
- 摺頁印刷 → /zh-hk/product/folded-leaflets/ (pos 28.42, imps 69)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 36.67, imps 72)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 49.17, imps 54)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 13.22, imps 65)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 12.9, imps 71)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 48.86, imps 28)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 6.58, imps 26)
- 香港印刷 → /zh-hk/ (pos 11.16, imps 19)
- a2 印刷 → /zh-hk/product/a2-posters/ (pos 11.33, imps 6)
- パッケージ印刷 → /ja/category/packaging/ (pos 26.8, imps 10)
- removable stickers → /en/product/removable-stickers/ (pos 30.0, imps 5)
- certificate printing → /en/product/certificates/ (pos 23.5, imps 2)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 40.0 | 34.0 |
| /zh-hk/services/rush-printing-delivery/ | 25.0 | 20.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 16.0 | 15.0 |
| /en/blog/calendar-sizes-print-reference/ | 13.0 | 10.0 |
| /zh-hk/category/red-packets/ | 12.0 | 4.0 |
| /en/comiket-c109/ | 10.0 | 0.0 |
| /zh-hk/blog/christmas-card-printing-2026/ | 10.0 | 7.0 |
| /zh-hk/blog/mtr-advertising-specs/ | 9.0 | 4.0 |
| /en/ | 8.0 | 5.0 |
| /ja/product/small-batch-stickers/ | 8.0 | 5.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
