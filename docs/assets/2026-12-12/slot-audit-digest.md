# query×page 承接审计 · 2026-12-12 (窗口 28d)

- 源: `docs\assets\2026-12-12\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-11-14…2026-12-11
- CSV sha256: `fd63af8dbdc4610b8de43e88424adc9d41840bfc034c9da48a9d9cc20d5d22f7`
- 覆盖: 2933 行 / 2247 查询 / 352 页面 / 68 点击 / 21108 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 12, 'INTENDED_HOLDS': 20, 'SPLIT': 4, 'INTENDED_ABSENT': 4, 'NO_DATA': 12}
- BLOG_SWALLOWS = 12 · INTENDED_HOLDS = 20

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 書刊印刷 | /zh-hk/blog/book-buying-guide/ | 36.6 | 118 | /zh-hk/category/books/ | 54.4 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 15.54 | 93 | /en/product/catalog-printing/ | 31.0 |
| 摺頁印刷 | /zh-hk/blog/folded-leaflet-printing-guide/ | 27.35 | 62 | /zh-hk/product/folded-leaflets/ | 34.84 |
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 46.88 | 43 | /zh-hk/product/roll-up-banners/ | 70.65 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 9.79 | 29 | /zh-hk/services/rush-printing-delivery/ | 57.0 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 15.96 | 28 | /en/product/catalog-printing/ | 24.83 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.07 | 15 | /zh-hk/product/certificates/ | 20.0 |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 26.6 | 5 | /en/product/catalog-printing/ | 34.5 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 1.71 | 7 | /ja/product/doujinshi-printing/ | absent |
| sticker printing | /en/blog/sticker-guide/ | 53.75 | 4 | /en/category/stickers/ | 81.0 |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 20.5 | 2 | /zh-hk/category/books/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | 2 | /ja/category/posters/ | absent |

## 转化页已守住的词（保护）

- 貼紙印刷 → /zh-hk/category/stickers/ (pos 42.94, imps 124)
- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 33.49, imps 148)
- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 42.63, imps 93)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 48.44, imps 108)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 54.72, imps 71)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 38.51, imps 91)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 12.57, imps 75)
- 學校印刷 → /zh-hk/category/educational/ (pos 32.46, imps 46)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 36.48, imps 54)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 11.7, imps 66)
- パッケージ印刷 → /ja/category/packaging/ (pos 32.67, imps 63)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 52.35, imps 31)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 35.33, imps 42)
- 禮盒訂製 → /zh-hk/category/packaging/ (pos 53.93, imps 15)
- 香港印刷 → /zh-hk/ (pos 12.26, imps 27)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 6.75, imps 28)
- a2 印刷 → /zh-hk/product/a2-posters/ (pos 8.09, imps 11)
- カタログ印刷 → /ja/product/catalog-printing/ (pos 13.47, imps 19)
- a2印刷 → /zh-hk/product/a2-posters/ (pos 1.0, imps 2)
- certificate printing → /en/product/certificates/ (pos 38.0, imps 1)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 9.0 | 8.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 8.0 | 8.0 |
| /zh-hk/services/rush-printing-delivery/ | 7.0 | 4.0 |
| /zh-hk/category/red-packets/ | 6.0 | 1.0 |
| /en/blog/calendar-sizes-print-reference/ | 4.0 | 3.0 |
| /zh-hk/blog/certificate-printing-guide/ | 4.0 | 3.0 |
| /zh-hk/blog/mtr-advertising-specs/ | 4.0 | 1.0 |
| /zh-hk/blog/childrens-picture-book-printing-guide/ | 3.0 | 1.0 |
| /zh-hk/blog/christmas-card-printing-2026/ | 3.0 | 1.0 |
| /zh-hk/product/business-envelopes/ | 3.0 | 2.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
