# 2026-12-07 query×page 打通 + PDP 优先飞轮（重点词必须落在能下单的页）

> 角色：ZprintPro 首席 SEO/AEO/GEO 数据分析师批 · 数据日：2026-12-06 导出（28d 窗 11-09~12-06）+ GSC API 实时 query×page
> 核心结论：**曝光 +30.5% 而点击 -2%、CTR 1.99%→1.49%** —— 不是排名崩盘，是「曝光涨、承接差、词被 blog 抢」三件事叠加。今天第一次拿到**逐词逐页**对应关系，可以按证据修，而不是猜。

## 一、数据证据（双方法核对）

| 口径 | 11-19 导出 | 12-06 导出 | 变化 |
|---|---|---|---|
| 28d 点击 | 554 | **542** | −2.2% |
| 28d 曝光 | 27,879 | **36,379** | **+30.5%** |
| 28d CTR | 1.99% | **1.49%** | −0.50pp |
| 7d 点击 | 130 | 135 | +3.8% |
| 7d 曝光 | 8,283 | 9,740 | +17.6% |

- 分市场 28d：香港 406 clk / 18,889 imp（CTR 2.15%）· 日本 41 / 4,807（0.85%）· 美国 24 / 6,144（0.39%）。
- **query×page 联接**（本次新建）：GSC API `dimensions=query,page`，28d 共 **2,729 行 / 65 次点击 / 20,589 次曝光**（仅含有点击或展示的 query×page 组合，不等于全站总量）。
- 双方法：① API 实时拉取（本次）② 12-06 Excel 导出（三站点 28d 542/36,379）——总量口径一致（API 子集），可互证。

## 二、词×页审计结果（64 个带钱词 × 应承接页）

判定口径：`INTENDED_HOLDS`=转化页守住；`BLOG_SWALLOWS`=blog 页在带钱词上压过转化页；`SPLIT`=品类/PDP 分裂；`INTENDED_ABSENT`=应有承接页无展示；`NO_DATA`=28d 无行。

**总计：BLOG_SWALLOWS 12 · INTENDED_HOLDS 18 · SPLIT 6 · INTENDED_ABSENT 3 · NO_DATA 13**

### 2.1 BLOG_SWALLOWS（P0：blog 抢了能下单的页的词）

| 词 | 实际 top 页 | pos | 应有承接页 | 承接页 pos |
|---|---|---|---|---|
| 書刊印刷 | /zh-hk/blog/book-buying-guide/ | 36.46 | /zh-hk/category/books/ | 57.85 |
| china catalog printing | /en/blog/catalog-printing-china-supplier-guide/ | 15.55 | /en/product/catalog-printing/ | 27.73 |
| 摺頁印刷 | /zh-hk/blog/folded-leaflet-printing-guide/ | 23.48 | /zh-hk/product/folded-leaflets/ | 38.86 |
| 易拉架印刷 | /zh-hk/blog/roll-up-banner-printing-guide/ | 41.37 | /zh-hk/product/roll-up-banners/ | 67.55 |
| **即日印刷** | **/zh-hk/blog/rush-printing-hk-guide/** | **9.67（页一）** | /zh-hk/services/rush-printing-delivery/ | **57.0（无明价）** |
| catalog printing china | /en/blog/catalog-printing-china-supplier-guide/ | 16.45 | /en/product/catalog-printing/ | 20.67 |
| **證書印刷** | /zh-hk/blog/certificate-printing-guide/ | **9.54（页一）** | /zh-hk/product/certificates/ | 19.2 |
| 同人誌印刷 | /zh-hk/blog/doujin-circle-printing-guide/ | 2.82 | ja/product/doujinshi-printing（zh 查询无承接） | absent |
| catalogs printing china | /en/blog/catalog-printing-china-supplier-guide/ | 31.0 | /en/product/catalog-printing/ | 26.75 |
| sticker printing | /en/blog/sticker-guide/ | 48.5 | /en/category/stickers/ | 91.0 |
| 書籍印刷 | /zh-hk/blog/book-buying-guide/ | 20.5 | /zh-hk/category/books/ | absent |
| ポスター印刷 | /ja/blog/poster-buying-guide/ | 14.0 | /ja/category/posters/ | absent |

根因三件（按影响排序）：
1. **blog 标题直接写带钱词 + 价格钩子**（例：「即日急件印刷全攻略：邊度最快？幾錢？幾點截單？」「證書印刷完整攻略」「書籍印刷選購完全指南」）→ 标题匹配度高于 PDP。
2. **转化页首屏没有直答**：即日服务页线上**无 HK$ 明价**（curl 实抓）；PDP 缺「起印量/起价/交期/报价入口」四件套。
3. **内链与权威**：blog 内容更长、内链更多；PDP 缺 FAQPage/结构化问答，AEO 面弱。

### 2.2 SPLIT（P1：品类 hub 与 PDP 互抢）

| 词 | top 页 | pos | 应有主承接 | 主承接 pos |
|---|---|---|---|---|
| 海報印刷 | /zh-hk/product/a2-posters/ | 30.68 | /zh-hk/category/posters/ | 61.46 |
| 貼紙印刷 | /zh-hk/product/small-batch-stickers/ | 29.72 | /zh-hk/category/stickers/ | 41.04 |
| 月曆印刷 | /zh-hk/product/custom-calendars/ | 20.22 | /zh-hk/category/calendars/ | 42.82 |
| 印書 | /zh-hk/product/catalog-printing/ | 39.75 | /zh-hk/category/books/ | 57.33 |
| 包裝盒印刷 | /zh-hk/product/food-boxes/ | 26.2 | /zh-hk/category/packaging/ | 62.0 |
| 禮盒訂製 | /zh-hk/product/food-boxes/ | 44.83 | /zh-hk/category/packaging/ | 52.62 |

### 2.3 INTENDED_HOLDS（保护，不动）

宣傳單張印刷/宣傳單張（category/flyers 30.86）· 包裝盒訂製/紙盒印刷/紙盒訂製（category/packaging）· 可移貼紙（removable-stickers pdP 11.28）· 學校印刷（category/educational 30.19）· 利是封印刷（red-packets 35.08）· パッケージ印刷（ja category 33.55）· doujinshi printing（en PDP 11.46）· 教材 印刷 製本（ja textbooks 54.5）· small batch sticker printing（en PDP **7.1**）· 香港印刷（home 11.43）· カタログ印刷（ja PDP 13.47）· a2印刷/a2 印刷（a2-posters **1.0/3.67**）· certificate printing（en PDP 38）· 喜帖印刷（wedding-invitations 38.05）。

## 三、PDP 优先纪律（本批确立，写进队列）

1. **一个带钱词 = 一个转化主 URL**（PDP 或品类 hub），blog 只能是决策支持页。
2. **顺序不可倒**：先强化 PDP（首屏直答 / FAQPage / 内链 / title-H1 词覆盖）→ 等 PDP 上线 7d → 再对 blog 标题去价格钩子。**禁止先削 blog 再补 PDP**（会丢现有排名且无人接手）。
3. **不删 blog、不做 blog→PDP canonical/301**：blog 是内容资产与 AEO 引用源；只做「去目标 + 锚文本内链 + PDP 强化」。
4. **blog 首屏 + 文末各一处**精确锚文本（= 带钱词）指向转化主 URL，并给「30 秒 AI 報價」CTA。
5. **PDP 首 150 字四件套**：起印量 / 起价（已拍板真值）/ 交期 / 报价入口；FAQPage 与可见 FAQ 同文。
6. **SPLIT 收敛**：大词主承接 = 品类 hub（海報/貼紙/月曆/包裝/書刊）；PDP 收敛为长尾承接并内链回 hub。

## 四、已交付的自动化（本次落地）

| 组件 | 路径 | 作用 |
|---|---|---|
| query×page 抓取 | `scripts/fetch_gsc_data.py --dimensions query,page` | GSC API 逐词逐页；代理自动探测（7892→7890） |
| 每日管线 | `scripts/gsc-query-page-daily.py` | 抓取 → 审计 → 日期化 CSV/JSON + digest.md；缺代理/缺档时干净退出（NO_PROXY/NO_CURRENT_BATCH），不污染车道 |
| 承接审计 | `scripts/gsc-query-page-slot-audit.py` | 64 带钱词 × 应承接页判定（BLOG_SWALLOWS/SPLIT/HOLDS/ABSENT/NO_DATA） |
| 修复队列 | `.hermes/logs/pdp-first-fix-queue-20261207.json` | 9 条任务（P0 即日印刷/書刊印刷 … P2 同人跨语）供 daily/weekly 车道消费 |
| 首次产物 | `docs/assets/2026-12-07/gsc-query-page-28d.csv` · `slot-audit-28d.json` · `slot-audit-digest.md` | 本报告证据底座 |

## 五、安全落钥（K3 三步，密钥永不入库）

**已具备**：GSC SA `zprintpro-gsc-reader@project-11bc79ef-5c9f-4c89-be1.iam.gserviceaccount.com`，key 在 `C:\Users\Administrator\gsc-key.json`（仓外）。

**新增 GA4（你已下载的 key）**：
1. **放仓外**：`C:\Users\Administrator\secrets\ga4-key.json`（新建 `secrets` 目录；**不要**放进 `F:\zprintpro-nextjs` 内任何位置）。
2. **写 .env（已 gitignore）**：
   ```
   GA4_KEY_FILE=C:\Users\Administrator\secrets\ga4-key.json
   GA4_PROPERTY_ID=<数字媒体资源ID>   # 不是 G-XXXX 衡量 ID
   ```
3. **授权两处（缺一 API 就 403）**：
   - GSC：Search Console → 设置 → 用户和权限 → 添加用户 → 填 key JSON 里的 `client_email` → 完全/受限
   - GA4：管理 → 媒体资源访问权限 → 添加同一 `client_email` → 查看者
4. **验证**：
   ```
   python scripts/verify_gsc_auth.py
   python scripts/fetch-ga4-landing-pages.py --days 7 --dry-run
   ```
5. **机器兜底（已生效，实测）**：
   - `.gitignore`：`gsc-key*.json / ga4-key*.json / *-service-account*.json / service-account*.json / *-sa.json / secrets/`
   - 门童 `scripts/guards/secret-leak-guard.js`：staged 内容含 `"type":"service_account"` / `PRIVATE KEY` / Google API key / Airwallex / CF token → **commit 硬拦**（已挂 pre-commit 2️⃣.4，实测强拦通过）
   - 即使 `git add -f` 强塞，门童也会拦；唯一绕过 `--no-verify` 需 K3 拍板

**GA4 边界（§0.37 仍生效）**：GA4 只接「落地页 × 自然流量」用于 SEO 承接判断；**不接订单/询盘/转化归因**，不进拍板队列。

### 5.1 GA4 实际状态（2026-12-07 20:xx 实测，含根因）

| 项 | 实测 | 结论 |
|---|---|---|
| 属性 537725675「ZPrintPro Website」 | createTime **2026-05-14**（非新建） | 是老属性，数据非从零开始 |
| 数据流 | `properties/537725675/dataStreams/14877028345`，measurementId **G-1MXWVY30XV**，defaultUri https://zprintpro.com | 与线上站点上报的 **G-1MXWVY30XV 完全一致** |
| 30 天数据量 | 仅 14 个有数据日期 / 合计 ~16 sessions（1–2/天） | 与 GSC 28d 542 点击严重不匹配 |
| **根因** | 站点 CSP `script-src` 无 `googletagmanager.com`、`connect-src` 无 `google-analytics.com`（只放行 plausible.io） | **GA4 全被 CSP 拦截**，gtag 脚本永远加载不了 |
| 修复 | `src/middleware.ts` CSP 增加 googletagmanager + google-analytics/region1/analytics.google.com/stats.g.doubleclick.net；Plausible 并存 | 2026-12-07 20:15 push `e9d933e5`，20:22 线上头已验证生效 |
| 验证方法 | K3 用浏览器打开 zprintpro.com → GA4 → 报告 → 实时，应看到 1 个活跃用户；标准报告 T+1 出数 | 实时 API 当前 0（无人浏览，属正常） |

> 结论：GA4「配置」本身没问题（属性/数据流/ID/SA 权限全对），问题在**站点 CSP 把 GA4 封死了**。修复上线后数据开始正常累积；此前 30 天数据不可用于判断。
> 另：同页还有 Plausible 在跑（CSP 放行 plausible.io），两套并存不冲突；若只要一套，后续可择一关闭。

## 六、下一步执行顺序（按优先级）

1. **P0 即日印刷**：服务页首屏直答 + FAQPage（用 A7/B6 已拍板真值）+ blog 首屏/文末锚内链；7d 后对 blog title 去价格钩子（WAITING_K3）。
2. **P0 書刊印刷**：books hub 直答 + blog 锚内链；印書/書籍印刷/書刊印刷 三词统一主承接。
3. **P1**：摺頁印刷 / 證書印刷 / 易拉架印刷 / en catalog / ja ポスター。
4. **P1 SPLIT 收敛**（K3 确认主承接后执行）。
5. **每周复跑审计**：`node scripts/lane-status.mjs` + `python scripts/gsc-query-page-daily.py`；成功判据 `BLOG_SWALLOWS 12→≤3`、`INTENDED_HOLDS 18→≥26`、23 词平均位次改善 ≥2 位、28d CTR ≥1.8%。

> 数据来源：GSC API（sc-domain:zprintpro.com，query+page，28d，2026-11-09~12-06）；`GSC数据/*2026-12-06*.xlsx`（三站点 28d 542 clk / 36,379 imp）；`docs/assets/2026-12-07/*`。校准日期 2026-12-07。
