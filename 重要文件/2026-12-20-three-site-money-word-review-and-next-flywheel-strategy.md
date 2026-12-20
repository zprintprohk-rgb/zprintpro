# ZprintPro 三语站点带钱词复盘与下一阶段飞轮战略（12-20）

> 报告日期：2026-12-20（周六）
> 角色视角：首席 SEO／AEO／GEO 数据战略分析师 × PM × 项目负责人
> 对标文件：`重要文件/2026-12-13-three-site-money-keyword-ranking-and-next-stage-strategy.md`（四交付件：主报告 + zh 126 词 + en 213 词 + en 16 品类 + ja 12 保护词）
> 主数据窗：**2026-11-22…2026-12-19**（28 天，query×page 联合档 3,112 行，12-20 09:41 生成）；对照窗：11-14…12-11（12-13 版）
> 真实经营链路：`搜索／AI 推荐 → 落地页 → 规格与预期管理 → WhatsApp／邮件／报价表单 → 合格询盘 → 人工报价 → 人工确认订单 → 线下收款`
> KPI 口径（§0.37）：点击次数 / 总曝光 / 平均点击率 / 平均排名 + 带钱词首页词数 + 关键词行数；不接 GA4／008／订单。

---

## 0. 执行摘要（十条总裁决）

1. **数据供给主故障已修复（5 步闭环第一实例）**。12-19 当日 GSC fetch 全线失败（`fetch_gsc_data.py` 在 GBK 控制台打印 emoji/CJK 触发 UnicodeEncodeError → manifest `BLOCKED_DATA_SUPPLY`）。已按 5 步循环归因→重构（模块级 `sys.stdout.reconfigure(utf-8, errors='replace')`）→回归（import+emoji+dry-run 全过），12-20 bundle 一次成功：**3,112 行 / 89 点击 / 23,275 曝光**，窗口 11-22…12-19 完整。
2. **DSH 车道近 5 日"全 PARTIAL"不等于空转**：weekly 12-18 轮补抓三维 bundle + 7d 同源对照 + 16 项自进化 reads（0 SCALE/15 HOLD/1 conditional FIX）；blog-deepfix 12-19 轮实质复写 zh-hk `sticker-material-pvc-vinyl-removable`（净 +395 字符、13 条内链，`a385a092` 已 push + CF `0d6ff55a` success + 线上核验 PASS）。PARTIAL 的一致成因是三件欠账：xlsx 三窗仍 12-06（72h 门 BREACHED）、GEO 固定 12 问 12/12 `NO_COMPARABLE_BASELINE`、docs-only commit 未 push。
3. **D1/D3 批 2 已收口**：12-19 探针 5 项 FAIL 全部归因到源头（另有 1 项 SVG 误报、1 项判据修正），批 2 8 处编辑（posters meta 三语 A1 陈旧价对齐引擎真值 45 HKD／$3.70／¥580、a1 PDP 柯式/Offset HK$20 幻影行删除、en 50-poster 叙述改 1-poster 真值、ja 材质清单机械直译改正）→ `f95b11eb` 已 push 并上生产（CF success）；批 2.5 后探针 v2.3 **12/12 PASS**。
4. **三 locale 点击全部上升（7 天滚动窗方向）**：zh-hk 55→72（+31%）、en 10→12、ja 3→5；CTR 三语全升（zh 0.419%→0.476%）。这是方向信号，不作因果声明。
5. **en 侧结构性改善是本周最大亮点**：213 词分带 T1（位次≤10）**9→15**、T4（>50）**79→64**——大量词从深位迁向近首页；`small batch stickers` 10.70→**9.00 进首页**（small-batch PDP 承接正确）；`china catalog printing` 19.67→18.04 进 T2（仍由 Blog 承接，PDP 弱）。
6. **zh-hk 大词仍在 40-50 深位、多数微退**：海報印刷 43.1→43.5、貼紙印刷 44.5→45.0、書刊印刷 48.1→49.4、宣傳單張印刷 40.7→44.1。分带 T1 24→20、T2 15→22（词从首页滑向 11-20 带）。结论不变：**zh 的第一问题是深位大词的整页竞争力与承接分裂，不是缺文章**。
7. **zh 三处 Blog 吞流已定位到词页级**：書刊印刷→`/blog/book-buying-guide/`（pos 49.4，intended `/category/books/`）、證書印刷→`/blog/certificate-printing-guide/`（pos 11.4）、即日印刷→`/blog/rush-printing-hk-guide/`（pos 10.3，intended `/services/rush-printing-delivery/`）。这三处是 30/60 天信息架构重构的最高杠杆。
8. **ja 保护词 8/12 仍在可见行、2 词进首页**：環境配慮素材 紙袋 10.75→**9.6**、環境配慮 紙袋 13.8→**8.3**（均进 T1）；教材族 37-49 / 中綴じ族 62-63 微退；3 词（紙袋 強度 10.0、チラシ 即日 10.30、中 綴じ 冊子 印刷 激安 45.42）跌出可见行，1 新词（冊子印刷 中綴じ 63.6）进入；ja 聚合 5 点击/3,021 曝光/CTR 0.166%（全升）。**行动：12-27 复测门**，连续两窗全失才升级。
9. **cohort 复测全落盘**：EXP-1212-TRANSPARENT D7 首测 16 对（2 improved/2 degraded，MEASURE）、EXP-1212-DESIGN-FILE-ZH D7 3 对（0/0，MEASURE）、EXP-1208-HUB-4 D14 前哨 61 对（21/14，改善方向）。均未到 SCALE 签核（只有 k3-review 车道可签）。
10. **push 通道单点风险再现**：12-20 GitHub SSH 22/443 + HTTPS git 端点同时 Connection reset（api.github.com 正常），约 40 分钟后恢复。weekly 车道 docs-only commit 因此滞留本地。建议：车道报告 push 失败时按 AGENTS.md §0.25.11 走备用通道（ssh.github.com:443）并留本地待推，不重试硬闯。

---

## 1. Harness 近 5 日执行日志与定时任务结果（12-15…12-19）

### 1.1 触发层与总线

`lane-runs.jsonl` 累计 196 条；近 5 日 18 条 run 记录，五车道全按 DSH schedule 触发（k3-review 12:05 / watchdog 18:07 / daily-content 18:17 / weekly-meta 周五 19:23 / blog-deepfix 周六 20:17），无 MISSING/STALE/FAILED。

### 1.2 车道逐条结果

| 车道 | 最近轮 | verdict | 实质交付 | 欠账 |
|---|---|---|---|---|
| ZP-k3-review | 12-19 12:06 | PARTIAL | 每日出报告 | — |
| ZP-cron-watchdog | 12-19 19:10 | PARTIAL | 四方对账正常 | — |
| ZP-daily-content | 12-19 18:17→19:20 | BLOCKED×2→NO_OP | 0 内容卡（无新一手证据时正确不硬写） | **18:07 watchdog 持锁撞车**：preflight_exit=10 两次 |
| ZP-weekly-meta | 12-18 19:29 | PARTIAL | 三维 bundle 补抓 OK、7d 对照、16 reads、GEO 12 问落盘 | docs-only commit 未 push；xlsx 三窗 12-06 |
| ZP-blog-deepfix | 12-19 20:17 | PARTIAL | sticker-material zh 复写已上生产（线上 PASS） | en/ja 同 slug 未动（独立任务）；D7 待 12-26 |

### 1.3 12-19 数据供给故障与修复（5 步闭环）

1. **执行与评估**：`gsc-query-page-daily.py --date 2026-12-19` → `fetch_gsc_data.py` 打印 auth config 时 GBK `UnicodeEncodeError` → manifest `status=BLOCKED_DATA_SUPPLY`；blog-deepfix 当轮降级用 12-18 档（没有冒充当日读数——纪律正确）。
2. **错误归因**：Windows 控制台/管道默认 GBK；脚本含 emoji（`❌` U+274C）与 CJK 输出；调用方（lane wrapper / cron / 人手 Git Bash）均未设 `PYTHONIOENCODING` → 单点崩溃烧掉整个 fetch。
3. **制定策略**：在脚本入口模块级固化 UTF-8 + 降级替换，任何调用方免环境变量。
4. **代码重构**：`scripts/fetch_gsc_data.py` import sys 后插入 15 行 reconfigure 守卫（`errors='replace'` 双保险，永不崩）。
5. **回归验证**：import 后 `sys.stdout.encoding=utf-8`；emoji 打印 exit=0；`--days 7 --dry-run` exit=0；随后全量 28d fetch 一次成功（12-20 bundle OK）。

### 1.4 定时任务指令进化（本批同步）

- weekly 车道 W-WORDMAP（词表固定化）已于 12-18 首跑并交付（12-18 版词页表）；12-20 起每周五 19:23 车道执行（prompt STEP W-WORDMAP 已入）。
- `fetch_gsc_data.py` 编码守卫入仓后，daily/weekly/k3-review 三条依赖 GSC 供给的车道同时受益。

---

## 2. D1/D3 收口：两批全部落地（执行层闭环）

### 2.1 批 1（12-18，b8349ede + 821d51b0，已上生产）

posters zh meta/title、doujin zh/ja title 特急化、comiket desc、products.ts PO-002 basePrice 20→29、ja 无源声明清理（5,000社×12 / 30%UP×10 / 15年以上×4）、stickers FAQ HK$200-350 无源价移除、weekly 车道词表固定化。CF success（12-19 复验 run 155123044956）。

### 2.2 批 2（12-20，f95b11eb，已上生产 CF success）

12-19 探针 5 FAIL 全部归因到源头并修复（8 处编辑，§12 三件套断言 10/10，tsc 0 error）：

| # | FAIL | 根因 | 修复 |
|---|---|---|---|
| 1 | zh posters meta 缺新真值 | 渲染源是 `seo.ts:490` 而非 conversion-blocks（修错了文件层） | seo.ts zh meta `A1 1 張起印 HK$20→45 起/張` |
| 2 | ja posters `6-9`×2 | SVG path 数据误报（非内容） | 探针判据移除 |
| 3 | ja stickers 光沢パウダー×4 | 同文件另一条材质 FAQ（L518）；「光粉/啞粉」机械直译 | → `光沢コート、マットコート`（对齐 zh 光粉/啞粉、en gloss/matte） |
| 4 | ja contact 缺長年の印刷経験 | 信任区无渲染面（源码 trustYears 已改，改动生效；探针查了不存在的渲染位） | 探针判据修正（源码级+build 已核） |
| 5 | a1 PDP HK$20×4 | PDP 长文块「柯式/Offset A1 由 HK$20 起」幻影产品线（引擎只有噴繪 A1） | zh/en 幻影行删除 + en 两处 50-poster 叙述改 1-poster 真值（引擎 1 張起） |

**遗留（已记录不扩面）**：outdoor/display/adhesive 3 个 en SKU 块的 `50-poster minimum, 25% off at 250+, 35% off at 1,000+` 无源折扣族 → 下一批真值对齐（同族于本批删除的 30%/40% 阶梯）。

### 2.3 批 2.5（12-20，328ef32b + 9f6d9aa8）——探针复跑暴露的最后两处

探针 v2 首轮 8/11 暴露两处残余（均归因后修复）：

1. **规格卡「參考價」A1 HK$20**（`category-seo-content.ts:3363`）——D1「首屏三套价」的**第三套**（批 1 修了 meta/quickAnswers/FAQ、批 2 修了 seo.ts meta，规格卡是漏网的第三个面）→ `A2 157g 銅版紙 HK$16 起/張，A1 HK$45 起/張`。至此 posters zh 首屏三套价全部对齐引擎真值（45 HKD）。
2. **comiket zh desc 漏改**——批 1 裁决原文是「comiket desc 24h→特急対応（要見積確認）」，实施时只改了 ja desc（L23），zh desc（L35）漏改，12-19 探针被 ja 文本 PASS 掩盖 → 补齐为「開幕前特急可議（要報價確認）」+ L4 真值口径注释同步。

**Scope 纪律记录**：comiket 特设页 sub×3 / qa×3 / 正文表格与 FAQ 的「24 小時特急」族（13 处，含 en "24-hour rush"）**未在 12-13 审计范围，留观**（同「信任徽章特急24時間対応」处置）；如 K3 确认 doujin 族 24h 承诺需全页收口，属下一个有界批。

### 2.4 验收探针 v2.3 — **12/12 PASS**

12 检查项（按 locale 分列 + meta 级断言收窄 + 2 个 URL 修正：comiket 特设页真实路径 `/zh-hk/comiket-c109/` 非 `/blog/` 前缀；ja trust badge 正确页 small-batch PDP）。批 2.5 上线（`9f6d9aa8`，CF success run 156033186181）后全量复跑：**12/12 PASS**：
- D1 posters 三语 meta（zh HK$16/HK$45、en $3.70、ja ¥580）/ a1 PDP 幻影行 0 / en 50-poster 叙述 0
- D3 stickers ja 光沢パウダー 0 + 光沢コート 1 / zh-en quickanswer
- doujin zh/ja title 特急 / ja trust badge 長年の実績 / comiket zh+ja desc（meta description 级）

---

## 3. GSC 七天同口径复盘（12-13 版 vs 12-20 版）

### 3.1 三 locale 总量（query×page 联合维度子集，禁与 property/page 混算）

| locale | 点击 | 曝光 | 子集 CTR | 曝光加权位次* |
|---|---:|---:|---:|---:|
| zh-hk | 55→**72**（+31%） | 13,128→15,117（+15.1%） | 0.419%→**0.476%** | 31.05→31.73（微退 0.69） |
| en | 10→**12** | 5,130→5,136 | 0.195%→**0.234%** | 36.06→**32.85（进 3.21）** |
| ja | 3→**5** | 2,848→3,021 | 0.105%→**0.166%** | 31.41→33.59（退 2.18） |

词表行数同窗对照：zh-hk 136→134、en 221→195、ja 9→10（map_rows，经 `--current 12-20` 重算）；query×page 子集行 12-20 总量 = zh 1,432 + en 1,157 + ja 522。en 的位次改善（36.06→32.85）与 T1 扩容（9→15）是同向最硬的两个信号。

### 3.2 zh-hk 126 词：分带与大词（12-13 → 12-20）

分带：T1(≤10) **24→20**、T2(11-20) **15→22**、T3(21-50) 75→77、T4(>50) 12→15。

| 词 | 12-13 位次 | 12-20 位次 | 曝光 | 主承接（12-20 观测） | 裁决 |
|---|---:|---:|---:|---|---|
| 月曆印刷 | 31.76 | 31.92 | 470→**667** | /product/custom-calendars/ | 承接正确，曝光强增 |
| a2 印刷 | 9.78 | 13.08 | 18→13 | /product/a2-posters/ | ⚠ 滑出首页，保护 |
| 透明貼紙印刷 | 5.50 | **5.12** | 14→8 | /product/transparent-stickers/ | 稳守首页 |
| 即日印刷 | 12.48 | **10.31** | 35→26 | /blog/rush-printing-hk-guide/ | 进 T1 但**Blog 吞流** |
| 證書印刷 | 11.37 | 11.40 | 19→15 | /blog/certificate-printing-guide/ | 近首页，Blog 吞流 |
| 包裝盒印刷 | 41.89 | 40.98 | 178→200 | /product/food-boxes/ | 微进 |
| 紙盒印刷 | 45.58 | 43.72 | 159→181 | /category/packaging/ | 进 |
| 海報印刷 | 43.11 | 43.53 | 520→508 | /product/a2-posters/ | 深位持平（D1 真值已修） |
| 印海報 | 38.77 | 38.88 | 427→416 | /product/a2-posters/ | 深位持平 |
| 貼紙印刷 | 44.47 | 45.05 | 390→316 | /category/stickers/ | 微退（D3 真值已修） |
| 宣傳單張印刷 | 40.72 | 44.12 | 247→287 | /category/flyers/ | 退 |
| 書刊印刷 | 48.12 | 49.41 | 286→299 | /blog/book-buying-guide/ | 退 + **Blog 吞流** |
| 紙袋印刷 | 31.17 | 33.51 | 348→389 | /category/paper-bags/ | 退（D2 已收口 MOQ） |
| 利是封印刷 | 42.10 | 44.17 | 83→116 | /category/red-packets/ | 退，季前曝光增 |

**裁决**：①大词深位族（40-50）与承接分裂并存——先做承接归一与整页竞争力，不是加文章；②a2 印刷滑出首页是本周唯一 T1→T2 损失，下窗保护观察；③月曆印刷曝光 +42% 而位次不动——旺季量放大正好暴露整页竞争力缺口，是 30 天 PDP 升级的第一候选。

### 3.3 en 213 词：结构性改善 + 承接核对

分带：T1 **9→15**、T2 37→36、T3 88→80、T4 **79→64**。

| 词 | 12-13 | 12-20 | 承接 | 裁决 |
|---|---:|---:|---|---|
| small batch stickers | 10.70 | **9.00** | /product/small-batch-stickers/ | **进首页**，承接正确 |
| small batch sticker printing | 6.75 | 8.24 | 同上 | 首页内微退，保护 |
| china catalog printing | 19.67 | 18.04 | /blog/catalog-printing-china-supplier-guide/ | 进 T2，**Blog 承接、PDP 弱** |
| catalog printing china | 17.52 | 17.69 | 同上 | 持平 |
| doujinshi printing | 13.75 | 14.32 | /product/doujinshi-printing/ | 微退，PDP 承接正确 |

**16 品类可见词分布（12-13 摘要 × 12-20 复核）**：books 274 词 / posters 93 / calendars 90 / stickers 79 / flyers 75 / paper-bags 48 / educational 45 / menus 18 / packaging 14 / envelopes 14 / banners 8 / japan-doujin 7 / red-packets 6 / greeting-cards 2 / wedding-invitations 2 / place-cards 0（NO_VISIBLE_QUERY_ROW_NOT_ZERO）。en 普遍"展示大、点击≈0"（books 274 词 0 点击）——en 的主问题仍是**可见词的 CTR 转化**（title/description 与采购意图词匹配），其次才是扩词。

**en 用户搜索习惯实证**（12-13 报告结论被 12-20 数据再确认）：`small batch` / `bulk` / `cheap` / `printing china` / `supplier` / `sizes` / `file requirements` / `FAQ` 八族采购限定词主导可见词；en 是语言站而非美国过滤（无 country×page，禁写"美国用户如此搜索"）。

### 3.4 ja 保护词（12-13 基线 → 12-20，表 `ja-protective-keyword-page-map.csv`）

| 词 | 12-13 | 12-20 | 曝光 | 承接 | 裁决 |
|---|---:|---:|---:|---|---|
| 環境配慮素材 紙袋 | 10.75 | **9.6** | 20→20 | /ja/product/eco-paper-bags/ | **进 T1** |
| 環境配慮 紙袋 | 13.8 | **8.3** | 15→10 | 同上 | **进 T1** |
| 教材 印刷製本 | 39.65 | 38.32 | 81→83 | /ja/product/textbooks/ | 微进 |
| 教材 印刷 製本 | 39.82 | 38.18 | 46→37 | 同上 | 微进 |
| 教材 印刷 | 35.65 | 37.74 | 17→50 | 同上 | 微退但曝光 ×3 |
| 教材 テキスト印刷 | 47.84 | 48.94 | 70→98 | 同上 | 持平 |
| 教材 製本 | 47.14 | 62.78 | 14→23 | 同上 | 退 |
| 中綴じ 冊子印刷 | 59.96 | 63.09 | 28→32 | /ja/product/saddle-stitch-booklets/ | 持平深位 |
| 中綴じ 冊子 | 60.0 | 62.07 | 13→15 | 同上 | 持平深位 |
| 紙袋 強度 | 10.0 | NO_ROW | 11→— | — | 跌出（低展示） |
| チラシ 即日 | 10.30 | NO_ROW | 10→— | — | 跌出（低展示） |
| 中 綴じ 冊子 印刷 激安 | 45.42 | NO_ROW | 12→— | — | 跌出（低展示） |
| 冊子印刷 中綴じ（新） | — | 63.6 | 10 | /ja/product/saddle-stitch-booklets/ | 新词 |

**裁决**：ja 保护词并没有"全失"（8/12 在行，2 词进首页）；跌出 3 词全部是曝光 10-12 的低展示词（§0.37 方差纪律）。**行动：12-27 复测门**，连续两窗 NO_ROW 才升级。

### 3.5 实验复测（同词同页 cohort，data end 12-19）

| 实验 | D7/D14 | 对数 | improved/degraded | 判定 |
|---|---|---:|---|---|
| EXP-1212-TRANSPARENT | D7 首测（12-19 到期，今日补） | 16 | 2/2 | MEASURE（中性） |
| EXP-1212-DESIGN-FILE-ZH | D7 首测（同上） | 3 | 0/0 | MEASURE（中性） |
| EXP-1208-HUB-4 | D14 前哨（正式 12-22） | 61 | **21/14** | 改善方向，等 D14 |
| EXP-1219-STICKER-MATERIAL-ZH | 登记于 12-19 | D7=12-26 | — | MEASURE |

---

## 4. 词页对应与主链路裁决（落地页层）

主链路逐环现状与最大杠杆：

1. **搜索/AI 推荐 → 落地页**：zh 大词 40-50 深位 + en 展示大点击小——两站的主要损失都在这一环的 CTR（title/description 匹配度）与位次（整页竞争力）。
2. **落地页 → 规格与预期管理**：真值矛盾是本环主敌。已修：posters 三语 A1 价（引擎 45/$3.70/¥580）、a1 幻影产品线、stickers 无源 HK$200-350、ja 材质直译、50-poster 叙述。**待修（weekly NEXT ①②③，P0）**：en small-batch HK$ 阶梯 vs 10 pcs 口径并存；zh food-boxes「1 小時內免費打稿」×3 vs FAQ「2 小時」+「3-5 工作天」vs「以報價確認」+「免費刀模」vs「按報價確認」；zh transparent「5-7 vs 3-5 vs 以報價確認」；zh removable meta「100 張起」vs 全站「10 張起」。
3. **规格预期 → WhatsApp/邮件/表单**：12-15 三语 WA 6 栏预填已上线（K3 核验 PASS）——本环已通，暂不加变量。
4. **询盘 → 报价 → 订单**：线下人工（§0.37 红线，不接数据、不估算）。

**BLOG_SWALLOWS 12 处**（12-20 digest）最高杠杆 3 处已列 §0-7；处置原则维持 12-13 裁决：**不删 Blog、不做 canonical 合并**，用「Blog 精准回链 + intended 页承接强化」双向引流。

---

## 5. 下一阶段飞轮策略（30/60 天行动包）

### P0（本周内，daily/weekly 车道有界任务）

| # | 动作 | 车道 | 验收判据 |
|---|---|---|---|
| P0-1 | 真值卫生剩余 4 页收口（§4-2 清单） | daily | 线上探针 0 矛盾（同 D1/D3 探针模式） |
| P0-2 | daily/watchdog 错峰（18:17 撞 18:07 持锁两次 BLOCKED） | host | 下轮 daily preflight_exit=0 一次过 |
| P0-3 | 批 2 探针 v2 复跑至 11/11 | 本会话 | CF success 后探针全 PASS |
| P0-4 | outdoor/display/adhesive 50-poster 无源折扣族真值对齐 | daily | 引擎真值或删，0 无源折扣残留 |
| P0-5 | xlsx 三窗供给修复（72h 门 BREACHED 自 12-06） | host/weekly | 24h/7d/28d xlsx 全部 ≤72h |

### P1（2 周内）

| # | 动作 | 为什么 | 验收 |
|---|---|---|---|
| P1-1 | 書刊印刷承接归一：category/books 交易化（规格表/价格梯度/MOQ/FAQ）+ blog→category 双向内链 | blog pos 49.4 吞流、category 无行——类目页是正确承接 | category/books 获得 books 词族行 |
| P1-2 | 即日印刷承接转移：services 页拿回即日印刷词族（blog pos 10.3 是 12-15 WA 预填后的既有流量） | blog 承接交易词天花板低 | services/rush 词族位次 ≤ blog |
| P1-3 | en catalog PDP 强化：catalog-printing PDP 补采购字段（规格/批量阶梯/交期/supplier 词首屏） | blog 18.04 承接、PDP 更深——交易意图落 PDP | catalog 词族 PDP 进可见行 |
| P1-4 | en T1 新进 6 词逐个保护（内链/真值/不改 title） | T1 9→15 来之不易 | 下窗 T1 ≥15 且不丢 |
| P1-5 | ja 3 个跌出词（紙袋 強度 / チラシ 即日 / 中 綴じ 冊子 印刷 激安）12-27 复测门 | 曝光 10-12 低展示方差，不判死 | 连续两窗 NO_ROW 才升级 |

### P2（30-60 天，系统性）

| # | 动作 | 对标 |
|---|---|---|
| P2-1 | zh 大词信息架构重构（海報/印海報/貼紙印刷/宣傳單張）：单一主承接 + 规格对比表 + 价格梯度 + FAQPage + hub-spoke 内链——**整页竞争力，不是写满标题** | 12-13 战略 §0.2 30/60 天行 |
| P2-2 | 月曆印刷 PDP 升级第一候选（曝光 +42% 位次不动） | §3.2 |
| P2-3 | en CTR 转化工程：books 274 词 0 点击——title/description 与采购意图词族对齐（§0.29 分层布局，逐词 3 筛选） | §3.3 |
| P2-4 | GEO 引用监控通道落地：固定 12 问 + 固定引擎面（Google AIO/Perplexity/Bing Copilot）每周记录 citation_domains/urls，消除 NO_COMPARABLE_BASELINE | weekly 12-18 §8 |
| P2-5 | 指纹轮换接入 monthly-matrix（抄站战争 §0.38-1） | AGENTS.md |

### 飞轮定义（闭环判据）

```
GSC 供给（每日 OK）→ 词页表（每周 W-WORDMAP 固定化）→ 真值卫生（探针 0 矛盾）
→ 承接归一（blog 吞流处置）→ 实验登记（cohort D7/D14）→ k3-review SCALE 签核
→ 下一窗复盘（同口径对照）——每周一圈，禁止跨口径比较与因果跳步
```

---

## 6. 数据来源与校准

```
数据来源:
- docs/assets/2026-12-20/gsc-query-page-28d.csv + manifest（窗口 11-22…12-19，sha256 786018fb…，status OK，2026-12-20 09:41 生成）
- docs/assets/2026-12-20/{zh-hk,en,ja}-money-keyword-page-map.csv + query-page-analysis-summary.json（money-keyword-page-map.py --current 12-20 --previous 12-18）
- 重要文件/2026-12-13/ 四交付件（12-13 基线：zh 1,299 行 / en 1,134 / ja 498）
- docs/assets/2026-12-18/gsc-bundle-manifest.json（weekly 车道 12-18 补抓，data end 12-16）
- .hermes/logs/lane-runs.jsonl（196 行）+ lane-status.json（12-20 跑，ATTENTION problems=2）
- .hermes/logs/2026-12-18-ZP-weekly-meta.md / 2026-12-19-ZP-blog-deepfix.md（车道报告原文）
- .hermes/reports/2026-12-20-cohort-EXP-1212-{TRANSPARENT,DESIGN-FILE-ZH}.json + 2026-12-20-cohort-EXP-1208-HUB-4.json（--data-end 2026-12-19）
- scripts/fetch_gsc_data.py 编码修复（本批 f95b11eb 同仓）+ 12-20 回归记录（本报告 §1.3）
校准状态: 已校准（12-20 词页表与 12-13 版同口径逐词对照；双方法 = money-keyword-page-map.py 输出 + 本会话 Python csv 独立重读，位次/曝光一致）
边界声明: 滚动窗 7 天移位对比只作方向参考；无 country×page；en 词族 NO_ROW 写 NO_VISIBLE_QUERY_ROW_NOT_ZERO 不写 0；无人工台账；无 AI 引用率；不接 GA4/008/订单（§0.37）
```

---

## 7. 本轮执行清单（commit/产物）

| 项 | 值 |
|---|---|
| 批 2 commit | `f95b11eb`（src 3 文件 8 处，门童 21 全绿） |
| 批 2.5 commit | `328ef32b`（规格卡 A1 45）+ `9f6d9aa8`（comiket zh desc 补齐） |
| 编码修复 commit | 同 f95b11eb 批内 `scripts/fetch_gsc_data.py` |
| push | `a385a092..f95b11eb`（12-20，safe-push；GitHub 通道 reset 40 分钟后恢复）→ 批 2.5 `f95b11eb..9f6d9aa8` 已推（防撞窗后） |
| CF Pages | 批 2: success run 156029316278；批 2.5: success run 156033186181 — **探针 v2.3 12/12 PASS** |
| 12-20 GSC bundle | docs/assets/2026-12-20/（11 文件：三维 CSV/manifest/slot-audit/三语词页表/summary） |
| cohort 产物 | .hermes/reports/2026-12-20-cohort-*.json ×3 |
| 探针脚本 v2 | .hermes/tmp/verify-d1d3-v2-1220.py（判据修正版） |
| 批 2 脚本 | .hermes/tmp/d1d3-batch2-20261220.py（幂等+断言+备份 .hermes/tmp/batch2-backup-20261220/） |
