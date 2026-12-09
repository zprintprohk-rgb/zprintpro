# query×page 承接审计 · 2026-12-09 (窗口 28d)

- 源: `docs\assets\2026-12-09\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-11-11…2026-12-08
- CSV sha256: `8309a3835f831d9aeeeb64838cb42ea284f41f3494991f2b44be794ba54da704`
- 覆盖: 2844 行 / 2170 查询 / 346 页面 / 69 点击 / 21020 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 12, 'INTENDED_HOLDS': 19, 'SPLIT': 5, 'INTENDED_ABSENT': 3, 'NO_DATA': 13}
- BLOG_SWALLOWS = 12 · INTENDED_HOLDS = 19

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 書刊印刷 | /zh-hk/blog/book-buying-guide/ | 36.33 | 123 | /zh-hk/category/books/ | 56.97 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 15.29 | 85 | /en/product/catalog-printing/ | 28.31 |
| 摺頁印刷 | /zh-hk/blog/folded-leaflet-printing-guide/ | 25.55 | 60 | /zh-hk/product/folded-leaflets/ | 37.83 |
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 42.95 | 41 | /zh-hk/product/roll-up-banners/ | 71.85 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 9.81 | 31 | /zh-hk/services/rush-printing-delivery/ | 57.0 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 15.45 | 29 | /en/product/catalog-printing/ | 24.83 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.57 | 14 | /zh-hk/product/certificates/ | 19.2 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.75 | 12 | /ja/product/doujinshi-printing/ | absent |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 26.6 | 5 | /en/product/catalog-printing/ | 34.5 |
| sticker printing | /en/blog/sticker-guide/ | 52.33 | 3 | /en/category/stickers/ | 91.0 |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 20.5 | 2 | /zh-hk/category/books/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | 2 | /ja/category/posters/ | absent |

## 转化页已守住的词（保护）

- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 32.35, imps 157)
- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 42.33, imps 88)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 54.14, imps 74)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 48.36, imps 112)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 38.02, imps 89)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 11.64, imps 84)
- 學校印刷 → /zh-hk/category/educational/ (pos 30.77, imps 43)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 35.13, imps 52)
- パッケージ印刷 → /ja/category/packaging/ (pos 33.56, imps 71)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 11.32, imps 57)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 53.62, imps 32)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 37.74, imps 39)
- 禮盒訂製 → /zh-hk/category/packaging/ (pos 52.64, imps 14)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 6.93, imps 29)
- 香港印刷 → /zh-hk/ (pos 10.86, imps 22)
- カタログ印刷 → /ja/product/catalog-printing/ (pos 13.47, imps 19)
- a2 印刷 → /zh-hk/product/a2-posters/ (pos 7.45, imps 11)
- a2印刷 → /zh-hk/product/a2-posters/ (pos 1.0, imps 2)
- certificate printing → /en/product/certificates/ (pos 38.0, imps 1)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 4.0 | 4.0 |
| /ja/product/small-batch-stickers/ | 2.0 | 1.0 |
| /zh-hk/blog/childrens-picture-book-printing-guide/ | 2.0 | 0.0 |
| /zh-hk/blog/christmas-card-printing-2026/ | 2.0 | 0.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 2.0 | 2.0 |
| /zh-hk/blog/mtr-advertising-specs/ | 2.0 | 0.0 |
| /zh-hk/product/business-envelopes/ | 2.0 | 2.0 |
| /zh-hk/services/rush-printing-delivery/ | 2.0 | 2.0 |
| /en/blog/calendar-sizes-print-reference/ | 1.0 | 0.0 |
| /en/blog/calendar-sizes-print-reference/?_x_tr_sl=en&_x_tr_tl=th&_x_tr_hl=th&_x_tr_pto=sge | 1.0 | 1.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
