# query×page 承接审计 · 2026-12-25 (窗口 28d)

- 源: `docs\assets\2026-12-25\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-11-27…2026-12-24
- CSV sha256: `9048148d128546c866f6b3828ba36ee19449f6fda14196e24918cef0e73b53ff`
- 覆盖: 3113 行 / 2335 查询 / 364 页面 / 81 点击 / 23759 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 13, 'INTENDED_HOLDS': 18, 'SPLIT': 5, 'INTENDED_ABSENT': 6, 'NO_DATA': 10}
- BLOG_SWALLOWS = 13 · INTENDED_HOLDS = 18

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 書刊印刷 | /zh-hk/blog/book-buying-guide/ | 43.4 | 130 | /zh-hk/category/books/ | 55.54 |
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 50.75 | 93 | /zh-hk/product/roll-up-banners/ | 68.39 |
| 學校印刷 | /zh-hk/blog/campus-education-printing-pillar-guide/ | 14.01 | 70 | /zh-hk/category/educational/ | 37.47 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 14.17 | 86 | /en/product/catalog-printing/ | 21.87 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 16.48 | 42 | /en/product/catalog-printing/ | 29.5 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 10.81 | 27 | /zh-hk/services/rush-printing-delivery/ | 22.5 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.75 | 12 | /zh-hk/product/certificates/ | 23.0 |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 19.17 | 6 | /en/product/catalog-printing/ | 41.75 |
| sticker printing | /en/blog/sticker-guide/ | 55.8 | 5 | /en/category/stickers/ | 71.33 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.0 | 3 | /ja/product/doujinshi-printing/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | 2 | /ja/category/posters/ | absent |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 15.0 | 1 | /zh-hk/category/books/ | absent |
| certificate printing | /zh-hk/blog/certificate-printing-guide/ | 10.0 | 1 | /en/product/certificates/ | absent |

## 转化页已守住的词（保护）

- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 30.98, imps 225)
- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 37.12, imps 152)
- 貼紙印刷 → /zh-hk/category/stickers/ (pos 45.39, imps 120)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 45.46, imps 128)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 46.16, imps 75)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 34.88, imps 69)
- 摺頁印刷 → /zh-hk/product/folded-leaflets/ (pos 28.94, imps 69)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 38.67, imps 70)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 12.95, imps 61)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 47.94, imps 48)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 12.77, imps 60)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 48.11, imps 28)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 6.63, imps 27)
- 香港印刷 → /zh-hk/ (pos 10.9, imps 20)
- パッケージ印刷 → /ja/category/packaging/ (pos 27.94, imps 16)
- a2 印刷 → /zh-hk/product/a2-posters/ (pos 11.14, imps 7)
- removable stickers → /en/product/removable-stickers/ (pos 30.0, imps 5)
- カタログ印刷 → /ja/product/catalog-printing/ (pos 12.0, imps 3)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 40.0 | 34.0 |
| /zh-hk/services/rush-printing-delivery/ | 24.0 | 19.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 16.0 | 15.0 |
| /en/blog/calendar-sizes-print-reference/ | 12.0 | 9.0 |
| /zh-hk/category/red-packets/ | 12.0 | 4.0 |
| /zh-hk/blog/christmas-card-printing-2026/ | 9.0 | 6.0 |
| /en/ | 8.0 | 5.0 |
| /zh-hk/blog/calendar-sizes-print-reference/ | 8.0 | 4.0 |
| /en/comiket-c109/ | 7.0 | 0.0 |
| /ja/product/small-batch-stickers/ | 7.0 | 4.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
