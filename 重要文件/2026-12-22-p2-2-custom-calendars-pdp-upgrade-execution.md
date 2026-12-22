# 2026-12-22 · P2-2 月曆印刷 PDP 升级（custom-calendars, zh-hk）执行记录

> 基准：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` §5 P2-2「月曆印刷 PDP 升级第一候选（曝光 +42% 位次不动）」
> 前置：P1-1…P1-4 同日完成（P1-5 为 12-27 复测门）。

---

## 1. 结论先行

| 项 | 结果 |
|---|---|
| Commit | `b7382405`（fix(calendars): P2-2；4 文件 +10/−7） |
| Push | `7a1e9ca1..b7382405` main → main（`scripts/safe-push.mjs`，门童全绿） |
| CF Pages | ✅ `verify-deploy.mjs` PASS — deploy is live（run 157563412343） |
| 线上探针 | ✅ **6/6 PASS**（`.hermes/tmp/verify-p22-calendar-online-20261222.py`） |
| 类型检查 / 守卫 | `npx tsc --noEmit` exit 0；title-v5 guard：custom-calendars zh 新槽 `equiv 54`、`hard:[]`、`warn:[]` |

**数据来源**:
- `docs/assets/2026-12-20/zh-hk-money-keyword-page-map.csv`（2026-12-20）：
  - 月曆印刷 667 imps / 位次 31.92 / 主承接 `/zh-hk/product/custom-calendars/` 348@20.54（第二 `/zh-hk/category/calendars/` 230@42.53；blog 72@47.76）
  - 月曆訂製 223 imps / 36.79 / 主承接 custom-calendars 156@29.18
  - 訂制月曆 105 imps / 37.78 / 主承接 custom-calendars 72@27.26；印月曆 16 imps / 21.38
- `src/data/products.ts` CL-003 custom-calendars：minQuantity 1 / price_range HK$3-8/本 / basePrice_en 0.40（12-22 读数）
- `src/data/category-conversion-blocks.ts` calendars zh newFaqs：「數碼印刷標準 3-5 日，柯式 5-7 日，急件 2-3 日（數碼）…11-12 月旺季工廠排期會拉長到 7-10 日」
- `.hermes/tmp/customcal-zh.html`（12-22 线上快照）
- 校准状态：**已校准**（源码断言 + live probe 2026-12-22，commit b7382405）

---

## 2. 现状诊断（先证后改）

| 观察 | 事实 |
|---|---|
| 主词错位 | GSC 量最大词是 `月曆印刷`（667 imps）/ `月曆訂製`（223），但 PDP `<title>` =「定製年曆｜企業禮品…」、H1 =「訂製年曆印刷 —…」、meta desc 以「智印港訂製年曆」开头——**标题层完全不含「月曆印刷／月曆訂製」**（body 只出现数次） |
| 交期三口径并存 | 同 PDP：产品 FAQ「標準 7-10 個工作天」×2 + 详情长文「標準 7-10 個工作天交貨」 vs sku body / category conversion「數碼 3-5 個工作天、柯式 5-7 天」vs 顶部直答「交期與打稿時效以報價確認」 |
| hub-spoke 缺链 | PDP 只链到 category/calendars（3 处）与姊妹 SKU；**不链任何月曆指南/尺寸参考 blog**（calendar-sizes-print-reference / 2027-calendar-printing-complete-guide / calendar-printing-guide 均 0 链） |
| 内容深度 | PDP visible ~5.4k 字（vs catalog PDP 17k），交易化字段有（价格/MOQ/材质/工艺表/FAQPage/HowTo/直答块）但主词与交期不一致 |

---

## 3. 改了什么（`b7382405`）

### 3.1 CSV（zh-hk, custom-calendars）→ `csv-to-sku-seo.mjs --apply --allow-drift` 重生成

| 字段 | 修前 | 修后 |
|---|---|---|
| `SEO标题(ZH)` | `定製年曆 \| 企業禮品 多款式 \| 1本起 HK$3起 \| 智印港`（equiv 50） | `月曆印刷・月曆訂製 \| 1本起 HK$3起 座枱曆 掛曆 \| 智印港`（**equiv 54**；主词前置 + GSC 实证长尾 `月曆訂製` + 工艺词 座枱曆/掛曆 + 数字钩子 1本起 HK$3起 + 品牌） |
| `SEO描述(ZH)` | 「智印港訂製年曆：十二個月十二個版面…」 | `月曆印刷・月曆訂製 2027：座枱曆／掛曆／月曆卡，1 本起印、HK$3-8/本，250-300g 藝術紙或銅版紙，燙金、局部 UV、金屬圈後加工可選，支援可變數據，免費排版；滿 HK$500 港九新界順豐免運，30 秒 AI 報價，交期以報價確認。` |
| `H1标题(ZH)` | `訂製年曆印刷 — 十二版面 企業LOGO 燙金可選，1 本起印` | `月曆印刷・月曆訂製 — 座枱曆 / 掛曆 / 月曆卡 十二版面，企業LOGO 燙金可選，1 本起印` |

> 生成器 drift 闸按预期触发（仅 custom-calendars zh title = 有意改动）→ `--allow-drift` 应用；断言 A-E PASS；key 84 守恒；字节变化 1 块。

### 3.2 交期口径统一（products-content.ts + product-faqs.ts，zh-hk）

| 位置 | 修前 | 修后 |
|---|---|---|
| `product-faqs.ts` custom-calendars「定製年曆幾多錢？」 | `…HK$3-8/本；標準 7-10 個工作天（十二版面或燙金可變數據另計）。` | `…HK$3-8/本；數碼印刷標準 3-5 個工作天、柯式 5-7 個工作天（11-12 月旺季排期或延長，實際交期以報價確認為準）。` |
| 同上「定製年曆幾耐交貨？」 | `標準 7-10 個工作天；Q4 旺季建議提前 3-4 週落單，急件可加急處理。` | `數碼印刷標準 3-5 個工作天、柯式 5-7 個工作天；Q4 旺季建議提前 3-4 週落單，實際交期以報價確認為準。` |
| `products-content.ts` custom-calendars zh longDescription「本地客戶與訂製經驗」 | `…標準 7-10 個工作天交貨，FSC 認證環保紙材。` | `…數碼 3-5 個工作天、柯式 5-7 個工作天（11-12 月旺季排期或延長，實際交期以報價確認）；FSC 認證紙材可選（落單時註明）。` |

（对齐同 SKU sku body「數碼 3-5 個工作天、柯式 5-7 天交貨」与 category conversion zh 口径；`7-10` 只保留为旺季延长情形。）

### 3.3 hub-spoke 内链（custom-calendars zh longDescription，FAQ h3 之前新增）

新增 `月曆印刷指南與尺寸參考` 段（4 条 vetted 200 内链）：
- `/zh-hk/blog/calendar-sizes-print-reference/`（月曆尺寸印刷對照）
- `/zh-hk/blog/2027-calendar-printing-complete-guide/`（2027 月曆印刷完整指南）
- `/zh-hk/blog/calendar-printing-guide/`（月曆印刷指南）
- `/zh-hk/category/calendars/`（月曆印刷類目）

---

## 4. 验证

- `npx tsc --noEmit` exit 0；pre-commit 门童 0 red；编码/繁体通过。
- `title-v5-guard`：HARD=0；custom-calendars zh 槽 `equiv 54 / hard[] / warn[]`。
- `csv-to-sku-seo.mjs --apply --allow-drift`：断言 A-E PASS；key 84 守恒；字节变化 1 块。
- `verify-deploy.mjs`：`CF Pages: success` — PASS（run 157563412343）。
- 线上探针 **6/6 PASS**（`.hermes/tmp/verify-p22-calendar-online-20261222.py`）：
  1. title `月曆印刷・月曆訂製 | 1本起 HK$3起 座枱曆 掛曆 | 智印港`
  2. meta desc 以 `月曆印刷・月曆訂製 2027：…` 开头
  3. H1 `月曆印刷・月曆訂製 — 座枱曆 / 掛曆 / 月曆卡 十二版面…`
  4. FAQ + 长文新交期口径在场
  5. `標準 7-10 個工作天` 在 PDP 0 命中
  6. 指南 hub-spoke 段与 3 条 blog 链接 + category 链接在场

---

## 5. 验收对接（12-20 报告 P2-2）

- 「月曆印刷 PDP 升级第一候选」：本轮完成主词/h1/meta 对齐 + 交期口径合一 + 指南 hub-spoke（结构侧）；排名/CTR 需 7d/14d GSC 窗观察（月曆旺季曝光 667→ 高位，不承诺即时进首页）。
- 观察指标：`月曆印刷` / `月曆訂製` / `訂制月曆` 的 `observed_main_page=custom-calendars` 位次与 CTR；PDP `main_position` 20.54（12-20）。

---

## 6. 观察项（未改，待下一批 / K3）

- **category/calendars** 的 `metaDescription`（conversion block zh）称「掛曆HK$18起、檯曆HK$9起、年曆卡HK$3起」vs `quickAnswers`「一律 HK$3-8/本起」/ products price_range HK$3-8 —— 同页两套价，属 P2-1 类 IA 整理项。
- 月曆类 FAQ「柯式大批量 500 本起」vs blog「柯式 300 本起」—— 柯式门槛口径待核。
- 其余 calendar SKU（wall/desk/mini/photo-frame）的 product-faqs 仍写「標準 7-10 個工作天」—— 同族，本轮只动 custom-calendars PDP（P2-2 标的），余下留待下一批统一。
- P2 剩余：P2-1（zh 大词信息架构重构）、P2-3（en books CTR）、P2-4（GEO 引用监控）、P2-5（指纹轮换接入 monthly-matrix）。
