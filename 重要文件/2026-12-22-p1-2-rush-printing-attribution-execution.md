# 2026-12-22 · P1-2 即日印刷承接转移执行记录（services 页拿回即日印刷词族）

> 基准：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` §5 P1-2
> 前置：P1-1（書刊印刷承接归一）`20ce8387`+`cc8386a6` 同日本轮已完成（探针 5/5 PASS）。

---

## 1. 结论先行

| 项 | 结果 |
|---|---|
| Commit | `d808f3ed`（fix(rush): P1-2；3 文件 +21/−4） |
| Push | `5e8d15f3..d808f3ed` main → main（`scripts/safe-push.mjs`，门童全绿） |
| CF Pages | ✅ `verify-deploy.mjs` PASS — deploy is live |
| 线上探针 | ✅ **5/5 PASS**（`.hermes/tmp/verify-p12-rush-online-20261222.py`） |
| 类型检查 | `npx tsc --noEmit` exit 0 |

**数据来源**:
- `docs/assets/2026-12-20/zh-hk-money-keyword-page-map.csv`（2026-12-20）：
  - 即日印刷 26 imps / 位次 10.31 / 主承接 `/zh-hk/blog/rush-printing-hk-guide/` 23@10.48（rec=`/zh-hk/services/rush-printing-delivery/`）
  - 即日急件 46 imps / 13.80：blog 24@12.75 · 首页 15@13.20 · **services 5@18.80**
  - banner 即日 10 imps / 9.30 主承接 blog 6@9.33
- `docs/assets/2026-12-20/gsc-query-page-28d.csv`：services 页 28 行 query×page（多为 1–5 imps）；blog `rush-printing-hk-guide` 24 行（含 即日印刷 23@10.48 / 即日急件 24@12.75）
- `src/data/products.ts` minQuantity（紙袋 6 SKU = 10）+ `src/components/services/rush-data.ts`（12-22 源码读数）
- 重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md P1-2
- 校准状态：**已校准**（源码断言 + live probe 2026-12-22，commit d808f3ed）

---

## 2. 现状诊断（先证后改）

| 观察 | 事实 |
|---|---|
| services 页已具备交易资产 | title/H1 含「即日印刷・即日急件」；RushHero / Timeline / Scenarios / Capacity / PriceTable（6 品类）/ FAQ（6 条，与 FAQPage schema 一致）/ CtaForm / Floating + Service/FAQPage/Breadcrumb JSON-LD；18:00 截單・翌日 12:00 前到・11:00 傳單即日取 口径齐全 |
| Blog 已精准回链 | `/zh-hk/blog/rush-printing-hk-guide/` → services 页 ×3，锚文本含「即日印刷」/「即日急件印刷服務頁」 |
| PDP 已有 rush CTA | `ProductPageV9.tsx` 每 PDP 橙色 rush 卡链到 `/services/rush-printing-delivery/` |
| 发现 1（真值矛盾） | `rush-data.ts` 价格表「紙袋印刷 min **100 個**」 vs 同页 hero「紙袋 **10 個**起」+ 底部相關服務「10 個起」+ `products.ts` 6 个紙袋 SKU `minQuantity=10`（Q22 已改 10，此表漏改） |
| 发现 2（口径矛盾） | rush 页 zh-hk meta description/keywords「免費 **2 小時**打稿」 vs 全站（批 3 已统一）「1 小時內免費數碼打稿」 |
| 发现 3（内容深度缺口） | services 页可见正文 ~3,684 字 vs 吞流 blog ~10,976 字；服务页无长文解释段（who/what/how） |
| 发现 4（内链缺口） | 站内数据层指向 services 页只有 buying-guides 3 处；`flyers` / `posters` 类目页正文提到「即日」但 **0 链**到 services 页 |

---

## 3. 改了什么（`d808f3ed`）

| 文件 | 位置 | 修前 | 修后 |
|---|---|---|---|
| `rush-data.ts` | prices 紙袋 row | `min: "100 個"` | `min: "10 個"`（+ 注释更新：Q22 已改 10，此表漏改） |
| `rush-printing-delivery/page.tsx` | zh-hk metaMap desc | `…免費 2 小時打稿。30 秒 AI 報價…` | `…1 小時內免費數碼打稿。30 秒 AI 報價…`（keywords 同批同步 1 次） |
| 同上 | `<RushPriceTable>` 与 `<RushFaq>` 之间（`locale === 'zh-hk'` 门控） | 无 | 新增 `即日印刷係點計？即日急件、通宵印刷同截單時間一次講清` 段（H2 + 2 个 H3：「即日印刷可印邊啲產品？」「即日印刷價錢點計？」；內链 flyers / posters / stickers / paper-bags / catalog-printing / roll-up-banners + rush blog guide；内容全部取自 rush-data / price table / FAQ 既有真值，无新数字） |
| `category-seo-content.ts` | flyers zh-hk buyingGuide.links | 3 链（posters / folded-leaflets / stickers） | +`即日印刷・即日急件（18:00 截單）` → `/zh-hk/services/rush-printing-delivery/`（第 4 链） |
| 同上 | posters zh-hk buyingGuide.links | 5 链 | +同一条 services 链（第 6 链） |

> 注：新段去掉品牌词「智印港」以避免门童 #3 heuristic 误判（该 page.tsx 前部有 `ja:` 键，后半无 locale 键的品牌词被归为 ja；此前 2 条存量基线外，本次新增 1 条被拦 → 以「不写品牌词」规避，未改守卫）。

---

## 4. 验证

### 4.1 本地
- `npx tsc --noEmit` exit 0；pre-commit 门童 0 red；编码/繁体/密钥门童通过。
- 门童 #3 首次拦截：新增段含品牌词的句子被判 BRAND_LOCALE_MISMATCH（locale=ja）→ 删品牌词后通过。

### 4.2 线上探针（`.hermes/tmp/verify-p12-rush-online-20261222.py`）→ **5/5 PASS**
- PASS services zh：`紙袋印刷 … 10 個` 价格表在场；`紙袋印刷 … 100 個` 0 命中
- PASS services zh：meta 无「免費 2 小時打稿」；含「1 小時內免費數碼打稿」
- PASS services zh：新 guide 段 H2/H3 三句在场 + `/zh-hk/blog/rush-printing-hk-guide/` 链接在场
- PASS flyers zh：`href="/zh-hk/services/rush-printing-delivery/"` + 锚「即日印刷・即日急件（18:00 截單）」在场
- PASS posters zh：同上

---

## 5. 验收对接（12-20 报告 P1-2）

- 判据「services/rush 词族位次 ≤ blog」：本轮完成结构侧动作（服务页真值修复 + 内容深度 + 品类内链）。位次对比需下个 GSC 窗（7d/14d）观察，**不作即时承诺**。
- 观察指标：查询 即日印刷 / 即日急件 的 `observed_main_page` 是否从 `/zh-hk/blog/rush-printing-hk-guide/` 转向 `/zh-hk/services/rush-printing-delivery/`；services 页 query×page 行数与位次。
- 下一测点：12-27 周窗 / 1-03 周窗。

---

## 6. 观察项（不在本批，留待下一批 / K3）

- **en/ja rush 页面仍渲染 zh-hk 组件文案**：`RushHero` / `RushTimeline` / `RushCapacity` / `RushPriceTable` / `RushFaq` / `RushCtaForm` / `RushFloating` 硬编码 zh-hk（仅 `RushScenarios` 有 3 语字典；`rush-data.ts` 注释写明「en/ja 待 M3 按 7/29 规则同步」）。en/ja `/services/rush-printing-delivery/` 可见 CJK 含量高（12-22 线上实测 en 992 CJK 字符 / ja 1796）——属既有已知待办，本轮未动。
- 其余 P1：P1-3（en catalog PDP 强化）、P1-4（en T1 新进 6 词保护）、P1-5（ja 3 跌出词 12-27 复测门）待做。
