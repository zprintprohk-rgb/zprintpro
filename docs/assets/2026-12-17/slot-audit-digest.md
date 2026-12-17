# query×page 承接审计 · 2026-12-17 (窗口 28d)

- 源: `docs\assets\2026-12-17\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-11-19…2026-12-16
- CSV sha256: `73b01e744bda4a065f76782d6cd81a37f8ad16ed4c2f4ea44312ca915808caff`
- 覆盖: 3073 行 / 2350 查询 / 354 页面 / 78 点击 / 22576 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 11, 'INTENDED_HOLDS': 19, 'SPLIT': 4, 'INTENDED_ABSENT': 4, 'NO_DATA': 14}
- BLOG_SWALLOWS = 11 · INTENDED_HOLDS = 19

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 書刊印刷 | /zh-hk/blog/book-buying-guide/ | 36.99 | 123 | /zh-hk/category/books/ | 56.17 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 15.29 | 85 | /en/product/catalog-printing/ | 31.28 |
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 45.71 | 51 | /zh-hk/product/roll-up-banners/ | 72.87 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 16.08 | 38 | /en/product/catalog-printing/ | 37.25 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 10.29 | 24 | /zh-hk/services/rush-printing-delivery/ | 57.0 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.07 | 15 | /zh-hk/product/certificates/ | 20.67 |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 18.0 | 5 | /en/product/catalog-printing/ | 41.8 |
| sticker printing | /en/blog/sticker-guide/ | 55.8 | 5 | /en/category/stickers/ | 81.0 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 1.5 | 6 | /ja/product/doujinshi-printing/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | 2 | /ja/category/posters/ | absent |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 15.0 | 1 | /zh-hk/category/books/ | absent |

## 转化页已守住的词（保护）

- 貼紙印刷 → /zh-hk/category/stickers/ (pos 45.17, imps 132)
- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 32.54, imps 180)
- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 34.33, imps 156)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 47.63, imps 115)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 50.59, imps 75)
- 摺頁印刷 → /zh-hk/product/folded-leaflets/ (pos 32.02, imps 64)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 38.89, imps 84)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 35.16, imps 62)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 13.12, imps 59)
- 學校印刷 → /zh-hk/category/educational/ (pos 36.63, imps 43)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 11.88, imps 58)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 38.61, imps 44)
- 禮盒訂製 → /zh-hk/category/packaging/ (pos 48.89, imps 27)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 47.71, imps 28)
- パッケージ印刷 → /ja/category/packaging/ (pos 29.72, imps 36)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 8.27, imps 30)
- 香港印刷 → /zh-hk/ (pos 11.74, imps 27)
- a2 印刷 → /zh-hk/product/a2-posters/ (pos 9.88, imps 8)
- カタログ印刷 → /ja/product/catalog-printing/ (pos 15.0, imps 15)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 26.0 | 22.0 |
| /zh-hk/services/rush-printing-delivery/ | 17.0 | 13.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 10.0 | 10.0 |
| /zh-hk/category/red-packets/ | 10.0 | 2.0 |
| /en/ | 7.0 | 4.0 |
| /en/blog/calendar-sizes-print-reference/ | 6.0 | 4.0 |
| /ja/product/small-batch-stickers/ | 6.0 | 4.0 |
| /zh-hk/blog/poster-printing-guide/ | 6.0 | 1.0 |
| /zh-hk/blog/calendar-sizes-print-reference/ | 5.0 | 3.0 |
| /zh-hk/blog/certificate-printing-guide/ | 4.0 | 3.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
