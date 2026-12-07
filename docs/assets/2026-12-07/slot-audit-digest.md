# query×page 承接审计 · 2026-12-07 (窗口 28d)

- 源: `docs\assets\2026-12-07\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 判定: {'BLOG_SWALLOWS': 12, 'INTENDED_HOLDS': 18, 'SPLIT': 6, 'INTENDED_ABSENT': 3, 'NO_DATA': 13}
- BLOG_SWALLOWS = 12 · INTENDED_HOLDS = 18

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 書刊印刷 | /zh-hk/blog/book-buying-guide/ | 36.46 | 120 | /zh-hk/category/books/ | 57.85 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 15.55 | 86 | /en/product/catalog-printing/ | 27.73 |
| 摺頁印刷 | /zh-hk/blog/folded-leaflet-printing-guide/ | 23.48 | 60 | /zh-hk/product/folded-leaflets/ | 38.86 |
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 41.37 | 38 | /zh-hk/product/roll-up-banners/ | 67.55 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 9.67 | 33 | /zh-hk/services/rush-printing-delivery/ | 57.0 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 16.45 | 29 | /en/product/catalog-printing/ | 20.67 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.54 | 13 | /zh-hk/product/certificates/ | 19.2 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.82 | 11 | /ja/product/doujinshi-printing/ | absent |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 31.0 | 5 | /en/product/catalog-printing/ | 26.75 |
| sticker printing | /en/blog/sticker-guide/ | 48.5 | 2 | /en/category/stickers/ | 91.0 |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 20.5 | 2 | /zh-hk/category/books/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | 2 | /ja/category/posters/ | absent |

## 转化页已守住的词（保护）

- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 30.86, imps 156)
- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 42.13, imps 86)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 47.54, imps 112)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 53.75, imps 69)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 39.36, imps 83)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 11.28, imps 83)
- 學校印刷 → /zh-hk/category/educational/ (pos 30.19, imps 47)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 35.08, imps 49)
- パッケージ印刷 → /ja/category/packaging/ (pos 33.55, imps 75)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 11.46, imps 63)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 54.5, imps 32)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 38.05, imps 40)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 7.1, imps 29)
- 香港印刷 → /zh-hk/ (pos 11.43, imps 21)
- カタログ印刷 → /ja/product/catalog-printing/ (pos 13.47, imps 19)
- a2 印刷 → /zh-hk/product/a2-posters/ (pos 3.67, imps 6)
- a2印刷 → /zh-hk/product/a2-posters/ (pos 1.0, imps 2)
- certificate printing → /en/product/certificates/ (pos 38.0, imps 1)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /en/blog/calendar-sizes-print-reference/?_x_tr_sl=en&_x_tr_tl=th&_x_tr_hl=th&_x_tr_pto=sge | 1.0 | 1.0 |
| /en/category/japan-doujin/?_x_tr_sl=en&_x_tr_tl=ja&_x_tr_hl=ja&_x_tr_pto=sc | 1.0 | 0.0 |
| /en/product/waterproof-stickers/ | 1.0 | 1.0 |
| /zh-hk/product/desk-calendars/ | 1.0 | 0.0 |

> 纪律: BLOG_SWALLOWS 的词只做「blog 去目标 + 内链指 PDP + PDP 强化」三件套；不得删 blog、不得 canonical 到 PDP。
