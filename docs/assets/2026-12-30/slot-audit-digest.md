# query×page 承接审计 · 2026-12-30 (窗口 28d)

- 源: `docs\assets\2026-12-30\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-12-02…2026-12-29
- CSV sha256: `7e2d8d0094c25cf4235e4046211725314b57ac28408bb274a99fb7365c8652bf`
- 覆盖: 3173 行 / 2387 查询 / 364 页面 / 76 点击 / 24995 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 10, 'INTENDED_HOLDS': 19, 'SPLIT': 5, 'INTENDED_ABSENT': 6, 'NO_DATA': 12}
- BLOG_SWALLOWS = 10 · INTENDED_HOLDS = 19

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 52.4 | 116 | /zh-hk/product/roll-up-banners/ | 66.47 |
| 學校印刷 | /zh-hk/blog/campus-education-printing-pillar-guide/ | 13.92 | 101 | /zh-hk/category/educational/ | 38.29 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 13.44 | 77 | /en/product/catalog-printing/ | 18.45 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 16.19 | 32 | /en/product/catalog-printing/ | 20.25 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 10.72 | 29 | /zh-hk/services/rush-printing-delivery/ | 22.5 |
| sticker printing | /en/blog/sticker-guide/ | 46.6 | 10 | /en/category/stickers/ | 67.0 |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 22.0 | 5 | /en/product/catalog-printing/ | 36.8 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.29 | 7 | /zh-hk/product/certificates/ | 23.0 |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 15.0 | 1 | /zh-hk/category/books/ | absent |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.0 | 1 | /ja/product/doujinshi-printing/ | absent |

## 转化页已守住的词（保护）

- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 29.79, imps 227)
- 海報印刷 → /zh-hk/category/posters/ (pos 42.48, imps 87)
- 書刊印刷 → /zh-hk/category/books/ (pos 51.28, imps 139)
- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 42.54, imps 139)
- 貼紙印刷 → /zh-hk/category/stickers/ (pos 44.12, imps 111)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 45.09, imps 128)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 43.05, imps 73)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 34.38, imps 74)
- 摺頁印刷 → /zh-hk/product/folded-leaflets/ (pos 27.6, imps 68)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 36.17, imps 71)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 50.3, imps 57)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 13.6, imps 68)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 12.68, imps 69)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 50.54, imps 28)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 7.22, imps 23)
- 香港印刷 → /zh-hk/ (pos 11.16, imps 19)
- パッケージ印刷 → /ja/category/packaging/ (pos 26.38, imps 8)
- removable stickers → /en/product/removable-stickers/ (pos 28.83, imps 6)
- certificate printing → /en/product/certificates/ (pos 25.67, imps 3)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 44.0 | 37.0 |
| /zh-hk/services/rush-printing-delivery/ | 25.0 | 20.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 17.0 | 15.0 |
| /en/blog/calendar-sizes-print-reference/ | 14.0 | 11.0 |
| /zh-hk/category/red-packets/ | 13.0 | 5.0 |
| /en/comiket-c109/ | 12.0 | 2.0 |
| /zh-hk/blog/christmas-card-printing-2026/ | 10.0 | 7.0 |
| /zh-hk/blog/calendar-sizes-print-reference/ | 9.0 | 4.0 |
| /zh-hk/blog/mtr-advertising-specs/ | 9.0 | 4.0 |
| /zh-hk/blog/new-year-card-printing-2027-guide/ | 9.0 | 8.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
