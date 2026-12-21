# query×page 承接审计 · 2026-12-20 (窗口 28d)

- 源: `docs\assets\2026-12-20\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-11-22…2026-12-19
- CSV sha256: `786018fb5f2558b7e854dc6e9f938c7e8b4957e13acc5814b1698bfdd6ae558c`
- 覆盖: 3112 行 / 2361 查询 / 367 页面 / 89 点击 / 23275 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 12, 'INTENDED_HOLDS': 20, 'SPLIT': 4, 'INTENDED_ABSENT': 5, 'NO_DATA': 11}
- BLOG_SWALLOWS = 12 · INTENDED_HOLDS = 20

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 書刊印刷 | /zh-hk/blog/book-buying-guide/ | 38.44 | 125 | /zh-hk/category/books/ | 57.72 |
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 47.75 | 68 | /zh-hk/product/roll-up-banners/ | 71.11 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 15.3 | 98 | /en/product/catalog-printing/ | 29.25 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 16.11 | 45 | /en/product/catalog-printing/ | 32.0 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 10.48 | 23 | /zh-hk/services/rush-printing-delivery/ | absent |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.62 | 13 | /zh-hk/product/certificates/ | 23.0 |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 18.0 | 5 | /en/product/catalog-printing/ | 41.8 |
| sticker printing | /en/blog/sticker-guide/ | 55.8 | 5 | /en/category/stickers/ | 81.0 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 1.5 | 6 | /ja/product/doujinshi-printing/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | 2 | /ja/category/posters/ | absent |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 15.0 | 1 | /zh-hk/category/books/ | absent |
| certificate printing | /zh-hk/blog/certificate-printing-guide/ | 10.0 | 1 | /en/product/certificates/ | absent |

## 转化页已守住的词（保护）

- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 30.97, imps 210)
- 貼紙印刷 → /zh-hk/category/stickers/ (pos 46.18, imps 121)
- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 34.67, imps 157)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 46.44, imps 120)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 47.76, imps 76)
- 摺頁印刷 → /zh-hk/product/folded-leaflets/ (pos 32.02, imps 65)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 35.0, imps 65)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 38.96, imps 80)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 12.69, imps 67)
- 學校印刷 → /zh-hk/category/educational/ (pos 37.02, imps 40)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 12.36, imps 61)
- 禮盒訂製 → /zh-hk/category/packaging/ (pos 47.84, imps 37)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 39.51, imps 41)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 46.0, imps 28)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 7.97, imps 32)
- パッケージ印刷 → /ja/category/packaging/ (pos 29.8, imps 30)
- 香港印刷 → /zh-hk/ (pos 10.83, imps 24)
- a2 印刷 → /zh-hk/product/a2-posters/ (pos 11.14, imps 7)
- カタログ印刷 → /ja/product/catalog-printing/ (pos 16.62, imps 13)
- removable stickers → /en/product/removable-stickers/ (pos 33.0, imps 1)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 31.0 | 25.0 |
| /zh-hk/services/rush-printing-delivery/ | 20.0 | 16.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 12.0 | 12.0 |
| /zh-hk/category/red-packets/ | 10.0 | 2.0 |
| /en/blog/calendar-sizes-print-reference/ | 8.0 | 6.0 |
| /en/ | 7.0 | 4.0 |
| /zh-hk/blog/calendar-sizes-print-reference/ | 7.0 | 4.0 |
| /zh-hk/blog/mtr-advertising-specs/ | 7.0 | 3.0 |
| /ja/product/small-batch-stickers/ | 6.0 | 4.0 |
| /zh-hk/blog/christmas-card-printing-2026/ | 6.0 | 3.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
