# query×page 承接审计 · 2026-12-26 (窗口 28d)

- 源: `docs\assets\2026-12-26\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-11-28…2026-12-25
- CSV sha256: `faad2cddb542b96c5053b971b1cae2c337b97cc4b7a18dc7d1c8e6ed2dafaf86`
- 覆盖: 3118 行 / 2345 查询 / 362 页面 / 79 点击 / 23878 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 12, 'INTENDED_HOLDS': 19, 'SPLIT': 5, 'INTENDED_ABSENT': 6, 'NO_DATA': 10}
- BLOG_SWALLOWS = 12 · INTENDED_HOLDS = 19

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 52.38 | 92 | /zh-hk/product/roll-up-banners/ | 68.08 |
| 學校印刷 | /zh-hk/blog/campus-education-printing-pillar-guide/ | 14.04 | 76 | /zh-hk/category/educational/ | 37.33 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 13.46 | 83 | /en/product/catalog-printing/ | 21.82 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 15.83 | 41 | /en/product/catalog-printing/ | 33.33 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 10.7 | 30 | /zh-hk/services/rush-printing-delivery/ | 22.5 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.75 | 12 | /zh-hk/product/certificates/ | 23.0 |
| sticker printing | /en/blog/sticker-guide/ | 58.83 | 6 | /en/category/stickers/ | 67.25 |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 19.17 | 6 | /en/product/catalog-printing/ | 41.75 |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | 2 | /ja/category/posters/ | absent |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.5 | 2 | /ja/product/doujinshi-printing/ | absent |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 15.0 | 1 | /zh-hk/category/books/ | absent |
| certificate printing | /zh-hk/blog/certificate-printing-guide/ | 10.0 | 1 | /en/product/certificates/ | absent |

## 转化页已守住的词（保护）

- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 30.42, imps 220)
- 書刊印刷 → /zh-hk/category/books/ (pos 54.91, imps 133)
- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 37.91, imps 150)
- 貼紙印刷 → /zh-hk/category/stickers/ (pos 44.76, imps 116)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 45.67, imps 129)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 45.46, imps 74)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 34.8, imps 71)
- 摺頁印刷 → /zh-hk/product/folded-leaflets/ (pos 28.77, imps 69)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 37.97, imps 72)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 47.67, imps 51)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 13.11, imps 63)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 12.36, imps 66)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 48.86, imps 28)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 6.65, imps 26)
- 香港印刷 → /zh-hk/ (pos 11.16, imps 19)
- a2 印刷 → /zh-hk/product/a2-posters/ (pos 11.14, imps 7)
- パッケージ印刷 → /ja/category/packaging/ (pos 25.67, imps 12)
- removable stickers → /en/product/removable-stickers/ (pos 30.0, imps 5)
- カタログ印刷 → /ja/product/catalog-printing/ (pos 7.0, imps 1)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 40.0 | 34.0 |
| /zh-hk/services/rush-printing-delivery/ | 24.0 | 19.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 16.0 | 15.0 |
| /en/blog/calendar-sizes-print-reference/ | 13.0 | 10.0 |
| /zh-hk/category/red-packets/ | 12.0 | 4.0 |
| /zh-hk/blog/christmas-card-printing-2026/ | 9.0 | 6.0 |
| /en/ | 8.0 | 5.0 |
| /ja/product/small-batch-stickers/ | 8.0 | 5.0 |
| /zh-hk/blog/calendar-sizes-print-reference/ | 8.0 | 4.0 |
| /zh-hk/blog/mtr-advertising-specs/ | 8.0 | 4.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
