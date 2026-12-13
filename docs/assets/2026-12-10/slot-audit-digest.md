# query×page 承接审计 · 2026-12-10 (窗口 28d)

- 源: `docs\assets\2026-12-10\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-11-12…2026-12-09
- CSV sha256: `c92a7b8fe7d5e2ad7d23b4d73bfe59bc72787fedcbbeff7eb8fae5cd6912b909`
- 覆盖: 2816 行 / 2147 查询 / 343 页面 / 65 点击 / 20316 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 12, 'INTENDED_HOLDS': 19, 'SPLIT': 5, 'INTENDED_ABSENT': 3, 'NO_DATA': 13}
- BLOG_SWALLOWS = 12 · INTENDED_HOLDS = 19

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 書刊印刷 | /zh-hk/blog/book-buying-guide/ | 36.44 | 117 | /zh-hk/category/books/ | 56.23 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 15.39 | 83 | /en/product/catalog-printing/ | 31.0 |
| 摺頁印刷 | /zh-hk/blog/folded-leaflet-printing-guide/ | 26.32 | 57 | /zh-hk/product/folded-leaflets/ | 37.83 |
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 43.38 | 40 | /zh-hk/product/roll-up-banners/ | 71.85 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 15.45 | 29 | /en/product/catalog-printing/ | 24.83 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 9.82 | 28 | /zh-hk/services/rush-printing-delivery/ | 57.0 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.46 | 13 | /zh-hk/product/certificates/ | 20.0 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.75 | 12 | /ja/product/doujinshi-printing/ | absent |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 26.6 | 5 | /en/product/catalog-printing/ | 34.5 |
| sticker printing | /en/blog/sticker-guide/ | 52.33 | 3 | /en/category/stickers/ | 91.0 |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 20.5 | 2 | /zh-hk/category/books/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | 2 | /ja/category/posters/ | absent |

## 转化页已守住的词（保护）

- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 32.82, imps 150)
- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 42.26, imps 85)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 54.67, imps 70)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 48.34, imps 107)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 38.45, imps 86)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 11.99, imps 79)
- 學校印刷 → /zh-hk/category/educational/ (pos 30.93, imps 40)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 35.36, imps 50)
- パッケージ印刷 → /ja/category/packaging/ (pos 33.09, imps 66)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 11.5, imps 56)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 53.74, imps 31)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 36.86, imps 36)
- 禮盒訂製 → /zh-hk/category/packaging/ (pos 52.64, imps 14)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 6.96, imps 26)
- 香港印刷 → /zh-hk/ (pos 10.55, imps 20)
- カタログ印刷 → /ja/product/catalog-printing/ (pos 13.47, imps 19)
- a2 印刷 → /zh-hk/product/a2-posters/ (pos 7.45, imps 11)
- a2印刷 → /zh-hk/product/a2-posters/ (pos 1.0, imps 2)
- certificate printing → /en/product/certificates/ (pos 38.0, imps 1)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 6.0 | 6.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 5.0 | 5.0 |
| /zh-hk/services/rush-printing-delivery/ | 4.0 | 4.0 |
| /zh-hk/blog/christmas-card-printing-2026/ | 3.0 | 1.0 |
| /zh-hk/product/business-envelopes/ | 3.0 | 2.0 |
| /en/blog/calendar-sizes-print-reference/ | 2.0 | 1.0 |
| /ja/product/small-batch-stickers/ | 2.0 | 1.0 |
| /zh-hk/blog/catalog-printing-guide/ | 2.0 | 1.0 |
| /zh-hk/blog/certificate-printing-guide/ | 2.0 | 2.0 |
| /zh-hk/blog/childrens-picture-book-printing-guide/ | 2.0 | 0.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
