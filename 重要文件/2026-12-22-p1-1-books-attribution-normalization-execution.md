# 2026-12-22 · P1-1 書刊印刷承接歸一执行记录（category/books 交易化修复 + 双向内链）

> 基准：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` §5 P1-1
> 前置：P0-1 / P0-4 已于本日批 3（`c585f1bf`）收口；P0-3 于 12-20 收口；P0-2 / P0-5 为 host 动作待 K3（见 `2026-12-22-p0-1-p0-4-batch3-truth-hygiene-execution.md` §7）。

---

## 1. 结论先行

| 项 | 结果 |
|---|---|
| Commits | `20ce8387`（主批 4 文件）+ `cc8386a6`（follow-up：schema strip markdown） |
| Push | `b8ebe707..20ce8387..cc8386a6`（`scripts/safe-push.mjs`，门童全绿） |
| CF Pages | 线上生效（探针 5/5 PASS；`verify-deploy` 构建期间遇 GitHub API 403 rate-limit，改由 live probe 确认） |
| 线上探针 | ✅ **5/5 PASS**（`.hermes/tmp/verify-p11-books-online-20261222.py`） |
| 类型检查 | `npx tsc --noEmit` exit 0 |

**数据来源**:
- `docs/assets/2026-12-20/zh-hk-money-keyword-page-map.csv`（2026-12-20）— 書刊印刷 299 imps / blog `book-buying-guide` 125@38.44 主承接 / `/zh-hk/category/books/` 116@57.72；books 主题 10 行中 8 行 rec=`category/books`，5 行 BLOG_SWALLOWS
- `.hermes/tmp/books-zh.html`（12-22 线上快照）— `&lt;a` 命中 3 处（HTML anchor 被转义显示）；quickAnswer 截断 1 条
- `src/data/products.ts` minQuantity books 相关 SKU 10（未改）
- 重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md P1-1
- 校准状态：**已校准**（源码断言 + live probe 2026-12-22，commit 20ce8387 / cc8386a6）

---

## 2. 查到的真实问题（先证后改）

| # | 问题 | 证据 | 影响 |
|---|---|---|---|
| 1 | category/books 首屏 quickAnswers 内 3 处 HTML `<a href=…>` 被 `parseInlineLinks` 当纯文本渲染（页面显示 `&lt;a href=&quot;…`） | 12-22 线上快照 `&lt;a` ×3 | 首屏「直接答案卡」是交易化核心区块 → 直接受损；同时污染 FAQPage JSON-LD answer text |
| 2 | quickAnswer「印書最少要印幾多本？有冇批量優惠？」句子截断（结尾孤立「；」） | 快照 + 源串 | 读起来是半句，削弱首屏完整性 |
| 3 | books zh-hk H1「香港小冊子印刷 —…」不含主词「書刊印刷」 | `page.tsx` customH1Map | H1 未含主关键词（§5 规则）；money query 書刊印刷 299 imps |
| 4 | category/books 的 v9 选指南区只有 fallback 链接（`print-specifications-reference-guide-2026`），**无** `book-buying-guide` 回链 | 12-22 线上 anchor 扫描 | category ↔ blog 双向内链缺一半（吞流 blog 无回链） |
| 5 | blog `book-buying-guide` 只在正文中段链接 category/books 一次，**首屏无**链接 | 源内容检查 | Blog 强、category 深位（P1-1 主因）→ 把首屏可点回链补齐 |

> 交易化既有资产已核实存在（未改）：五款書刊「材質/工藝/適用場景/起訂量/價格」价格比较表、10 本起 MOQ、骑馬釘/膠裝/精裝 FAQ 10 条 + FAQPage schema（23 答案）+ HowTo + CollectionPage。

---

## 3. 改了什么

| 文件 | 位置 | 修前 | 修后 |
|---|---|---|---|
| `category-conversion-blocks.ts` | books zh-hk quickAnswers ×2 + newFaqs ×1 | `<a href=\"/zh-hk/product/perfect-bound-books/\">無線膠裝書 HK$16-80/本</a>` | `[無線膠裝書 HK$16-80/本](/zh-hk/product/perfect-bound-books/)`（parseInlineLinks 正确渲染为链接） |
| 同上 | quickAnswer「印書最少要印幾多本？…」 | `…劃一 10 本起印（數碼）；"`（截断） | `…劃一 10 本起印（數碼）；以騎馬釘小冊子為例，100 本有 85 折、500 本 7 折。學校教材、補習社練習冊批量單，WhatsApp 攞分層報價。`（对齐同页 newFaqs 口径） |
| `category/[slug]/page.tsx` | books zh-hk H1 | `香港小冊子印刷 — 騎馬釘 / 膠裝書 / 精裝書 / 螺旋裝 / 兒童繪本` | `香港書刊印刷 — 騎馬釘小冊子 / 膠裝書 / 精裝書 / 螺旋裝 / 兒童繪本` |
| `category-seo-content.ts` | books zh-hk `buyingGuide.links` | 缺省（走 fallback） | 新增 3 链：`書刊印刷選購完全指南…`（`/zh-hk/blog/book-buying-guide/`）、`騎馬釘小冊子印刷指南`（`/zh-hk/blog/saddle-stitch-booklet-printing-guide/`）、`學校印刷・證書`（`/zh-hk/category/educational/`） |
| `buying-guides.ts` | blog `book-buying-guide` zh 首屏 amber 框 | 只有价格句 | 追加：`完整裝訂規格、起訂量同即時報價，見 <a href="/zh-hk/category/books/">書刊印刷類目頁</a>。` |
| `category/[slug]/page.tsx`（follow-up） | FAQPage JSON-LD answer text | quickAnswers 的 `[label](url)` 直接进 `acceptedAnswer.text` | 新增 `stripInlineMd()`：`[label](url)` → `label`；`quickFaqs` + `extraFaqs` 均过（DOM 渲染不变） |

---

## 4. 验证

### 4.1 本地
- `npx tsc --noEmit` exit 0；pre-commit 门童 0 red；编码/繁体检查通过。

### 4.2 线上探针（`.hermes/tmp/verify-p11-books-online-20261222.py`）→ **5/5 PASS**
- PASS category/books zh: `&lt;a` 0；quickAnswer 答案内真实 `<a …href="/zh-hk/product/perfect-bound-books/" …>無線膠裝書 HK$16-80/本</a>` 渲染；补全句在场
- PASS category/books zh: H1 含「香港書刊印刷」+「騎馬釘小冊子 / 膠裝書 / 精裝書」
- PASS category/books zh: → `/zh-hk/blog/book-buying-guide/` 链接与「書刊印刷選購完全指南」在场
- PASS blog `book-buying-guide` zh: 首屏 amber 框内 `<a href="/zh-hk/category/books/">書刊印刷類目頁</a>`；页面指向 category/books 链接 ≥2
- PASS category/books zh: FAQPage JSON-LD 23 条答案均无 `](` / `&lt;` 残留（纯文本）

---

## 5. 验收对接（12-20 报告 P1-1）

- 判据「category/books 获得 books 词族行」：本轮完成结构侧全部可做项（H1 主词 + 首屏交易化区块修复 + 双向内链 + schema 卫生）；排名/行数需下个 GSC 窗（7d/14d）观察，**不承诺进首页**（12-13 战略 §19 纪律）。
- 观察指标：query×page 中 `observed_main_page=/zh-hk/category/books/` 的 books 词族行数；`書刊印刷`/`印書`/`膠裝書印刷` 的主承接是否从 blog 迁向 category。下一个测点：12-27 周窗 / 1-03 周窗。

---

## 6. 下一步（按 12-20 P1 序）

- **P1-2**：即日印刷承接转移（services 页拿回即日印刷词族）—— 已侦察：services 页已含价格表/FAQ6/场景/时间轴 + 3 JSON-LD；blog rush guide 已链 services ×3（锚=即日印刷）；**站点数据层目前仅 buying-guides 3 处链到 services 页，5 个相关类目页 0 链** → 待做（下一批）。
- **P1-3**：en catalog PDP 强化（catalog-printing PDP 补采购字段）—— 待做。
- **P1-4 / P1-5**：en T1 新进 6 词保护；ja 3 跌出词 12-27 复测门 —— 待做。
