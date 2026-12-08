# query×page 承接审计 · 2026-12-08 (窗口 28d)

- 源: `docs\assets\2026-12-08\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-11-10…2026-12-07
- CSV sha256: `82f38259233736d975fbf3b019511a918a51a51706c2353c259e2703bd3ef41a`
- 覆盖: 2697 行 / 2054 查询 / 339 页面 / 65 点击 / 20009 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 12, 'INTENDED_HOLDS': 18, 'SPLIT': 6, 'INTENDED_ABSENT': 3, 'NO_DATA': 13}
- BLOG_SWALLOWS = 12 · INTENDED_HOLDS = 18

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 書刊印刷 | /zh-hk/blog/book-buying-guide/ | 36.46 | 117 | /zh-hk/category/books/ | 57.54 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 15.55 | 86 | /en/product/catalog-printing/ | 28.0 |
| 摺頁印刷 | /zh-hk/blog/folded-leaflet-printing-guide/ | 24.02 | 58 | /zh-hk/product/folded-leaflets/ | 38.86 |
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 41.76 | 37 | /zh-hk/product/roll-up-banners/ | 74.0 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 9.74 | 31 | /zh-hk/services/rush-printing-delivery/ | 57.0 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 15.54 | 28 | /en/product/catalog-printing/ | 21.4 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.54 | 13 | /zh-hk/product/certificates/ | 19.2 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.82 | 11 | /ja/product/doujinshi-printing/ | absent |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 29.5 | 4 | /en/product/catalog-printing/ | 30.67 |
| sticker printing | /en/blog/sticker-guide/ | 48.5 | 2 | /en/category/stickers/ | 91.0 |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 20.5 | 2 | /zh-hk/category/books/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | 2 | /ja/category/posters/ | absent |

## 转化页已守住的词（保护）

- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 31.1, imps 153)
- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 41.9, imps 84)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 47.98, imps 106)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 53.96, imps 67)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 39.36, imps 83)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 11.35, imps 82)
- 學校印刷 → /zh-hk/category/educational/ (pos 30.19, imps 47)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 35.19, imps 48)
- パッケージ印刷 → /ja/category/packaging/ (pos 33.72, imps 69)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 11.52, imps 62)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 54.26, imps 31)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 37.29, imps 38)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 6.96, imps 28)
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
| /en/product/a2-posters/ | 1.0 | 0.0 |
| /en/product/foil-red-packets/ | 1.0 | 1.0 |
| /en/product/waterproof-stickers/ | 1.0 | 1.0 |
| /zh-hk/ | 1.0 | 1.0 |
| /zh-hk/blog/wedding-table-card-printing-guide/ | 1.0 | 1.0 |
| /zh-hk/product/desk-calendars/ | 1.0 | 0.0 |
| /zh-hk/product/foil-wedding-invitations/ | 1.0 | 1.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
