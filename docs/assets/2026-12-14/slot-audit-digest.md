# query×page 承接审计 · 2026-12-14 (窗口 28d)

- 源: `docs\assets\2026-12-14\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-11-16…2026-12-13
- CSV sha256: `84fc22723d27d0c22966b6abdc93875c1e2b48a6a017297fc26e434f99ac2e5d`
- 覆盖: 3020 行 / 2284 查询 / 352 页面 / 70 点击 / 22028 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 12, 'INTENDED_HOLDS': 18, 'SPLIT': 5, 'INTENDED_ABSENT': 4, 'NO_DATA': 13}
- BLOG_SWALLOWS = 12 · INTENDED_HOLDS = 18

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 書刊印刷 | /zh-hk/blog/book-buying-guide/ | 36.76 | 120 | /zh-hk/category/books/ | 54.19 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 15.45 | 99 | /en/product/catalog-printing/ | 32.58 |
| 摺頁印刷 | /zh-hk/blog/folded-leaflet-printing-guide/ | 27.4 | 63 | /zh-hk/product/folded-leaflets/ | 32.67 |
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 45.04 | 50 | /zh-hk/product/roll-up-banners/ | 72.76 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 16.08 | 37 | /en/product/catalog-printing/ | 29.25 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 9.86 | 29 | /zh-hk/services/rush-printing-delivery/ | 57.0 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.07 | 15 | /zh-hk/product/certificates/ | 20.67 |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 26.6 | 5 | /en/product/catalog-printing/ | 34.5 |
| sticker printing | /en/blog/sticker-guide/ | 55.8 | 5 | /en/category/stickers/ | 81.0 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 1.71 | 7 | /ja/product/doujinshi-printing/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | 2 | /ja/category/posters/ | absent |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 15.0 | 1 | /zh-hk/category/books/ | absent |

## 转化页已守住的词（保护）

- 貼紙印刷 → /zh-hk/category/stickers/ (pos 44.27, imps 127)
- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 35.07, imps 137)
- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 34.14, imps 152)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 48.7, imps 112)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 51.97, imps 75)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 37.9, imps 90)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 12.79, imps 72)
- 學校印刷 → /zh-hk/category/educational/ (pos 33.34, imps 47)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 36.05, imps 56)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 11.45, imps 64)
- パッケージ印刷 → /ja/category/packaging/ (pos 32.92, imps 60)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 35.86, imps 43)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 51.07, imps 29)
- 禮盒訂製 → /zh-hk/category/packaging/ (pos 50.52, imps 23)
- 香港印刷 → /zh-hk/ (pos 11.72, imps 29)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 6.96, imps 27)
- カタログ印刷 → /ja/product/catalog-printing/ (pos 13.47, imps 19)
- a2 印刷 → /zh-hk/product/a2-posters/ (pos 8.89, imps 9)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 12.0 | 11.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 8.0 | 8.0 |
| /zh-hk/services/rush-printing-delivery/ | 8.0 | 5.0 |
| /zh-hk/category/red-packets/ | 6.0 | 1.0 |
| /en/blog/calendar-sizes-print-reference/ | 4.0 | 3.0 |
| /zh-hk/blog/certificate-printing-guide/ | 4.0 | 3.0 |
| /zh-hk/blog/mtr-advertising-specs/ | 4.0 | 1.0 |
| /zh-hk/product/business-envelopes/ | 4.0 | 3.0 |
| /en/ | 3.0 | 3.0 |
| /ja/product/small-batch-stickers/ | 3.0 | 2.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
