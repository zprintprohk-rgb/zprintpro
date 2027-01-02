# query×page 承接审计 · 2027-01-02 (窗口 28d)

- 源: `docs\assets\2027-01-02\gsc-query-page-28d.csv`  (GSC API dimensions=query,page)
- 实际请求窗口: 2026-12-05…2027-01-01
- CSV sha256: `0200cef2784c387f874cec9e13bebd4f7e948d4d49448bf0c2d0666dcfd9b1d2`
- 覆盖: 3206 行 / 2433 查询 / 369 页面 / 80 点击 / 25873 展示
- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率
- 判定: {'BLOG_SWALLOWS': 10, 'INTENDED_HOLDS': 19, 'SPLIT': 5, 'INTENDED_ABSENT': 6, 'NO_DATA': 12}
- BLOG_SWALLOWS = 10 · INTENDED_HOLDS = 19

## BLOG 压过转化页的带钱词（P0 修复）

| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |
|---|---|---|---|---|---|
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 52.07 | 123 | /zh-hk/product/roll-up-banners/ | 66.07 |
| 學校印刷 | /zh-hk/blog/campus-education-printing-pillar-guide/ | 13.98 | 124 | /zh-hk/category/educational/ | 38.7 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 14.95 | 65 | /en/product/catalog-printing/ | 14.54 |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 17.37 | 30 | /en/product/catalog-printing/ | 17.8 |
| 即日印刷 | /zh-hk/blog/rush-printing-hk-guide/ | 10.85 | 27 | /zh-hk/services/rush-printing-delivery/ | 22.5 |
| sticker printing | /en/blog/sticker-guide/ | 46.6 | 10 | /en/category/stickers/ | 67.0 |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 22.0 | 5 | /en/product/catalog-printing/ | 36.8 |
| 證書印刷 | /zh-hk/blog/certificate-printing-guide/ | 9.0 | 5 | /zh-hk/product/certificates/ | 16.0 |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 15.0 | 1 | /zh-hk/category/books/ | absent |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.0 | 1 | /ja/product/doujinshi-printing/ | absent |

## 转化页已守住的词（保护）

- 包裝盒訂製 → /zh-hk/category/packaging/ (pos 29.38, imps 220)
- 海報印刷 → /zh-hk/category/posters/ (pos 40.94, imps 80)
- 宣傳單張印刷 → /zh-hk/category/flyers/ (pos 45.04, imps 134)
- 書刊印刷 → /zh-hk/category/books/ (pos 47.94, imps 142)
- 宣傳單張 → /zh-hk/category/flyers/ (pos 44.89, imps 130)
- 紙盒印刷 → /zh-hk/category/packaging/ (pos 43.1, imps 69)
- 貼紙印刷 → /zh-hk/category/stickers/ (pos 42.43, imps 107)
- 利是封印刷 → /zh-hk/category/red-packets/ (pos 34.07, imps 75)
- 摺頁印刷 → /zh-hk/product/folded-leaflets/ (pos 26.67, imps 69)
- 喜帖印刷 → /zh-hk/category/wedding-invitations/ (pos 53.05, imps 60)
- 紙盒訂製 → /zh-hk/category/packaging/ (pos 35.17, imps 65)
- 可移貼紙 → /zh-hk/product/removable-stickers/ (pos 13.99, imps 68)
- doujinshi printing → /en/product/doujinshi-printing/ (pos 12.28, imps 69)
- 教材 印刷 製本 → /ja/product/textbooks/ (pos 53.04, imps 28)
- small batch sticker printing → /en/product/small-batch-stickers/ (pos 9.52, imps 25)
- 香港印刷 → /zh-hk/ (pos 13.0, imps 19)
- removable stickers → /en/product/removable-stickers/ (pos 28.83, imps 6)
- certificate printing → /en/product/certificates/ (pos 33.0, imps 4)
- パッケージ印刷 → /ja/category/packaging/ (pos 24.6, imps 5)

## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）

| 落地页 | sessions | engaged |
|---|---|---|
| /zh-hk/ | 52.0 | 45.0 |
| /zh-hk/services/rush-printing-delivery/ | 26.0 | 21.0 |
| /zh-hk/blog/doujin-circle-printing-guide/ | 22.0 | 20.0 |
| /en/blog/calendar-sizes-print-reference/ | 17.0 | 11.0 |
| /en/comiket-c109/ | 16.0 | 3.0 |
| /zh-hk/category/red-packets/ | 14.0 | 6.0 |
| /zh-hk/nengajo-2027/ | 11.0 | 3.0 |
| /zh-hk/blog/christmas-card-printing-2026/ | 10.0 | 7.0 |
| /zh-hk/blog/new-year-card-printing-2027-guide/ | 10.0 | 9.0 |
| /ja/blog/comiket-printing-prep-guide/ | 9.0 | 7.0 |

> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。
