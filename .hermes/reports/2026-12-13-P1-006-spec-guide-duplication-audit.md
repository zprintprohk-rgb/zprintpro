# ZP-20261213-P1-006 · 英文规格意图簇重复审计 + 有界整合计划

- 任务: ZP-20261213-P1-006(只读审计: 无内容修改 / 无 301 / 无 canonical / 无 git / 无 src 写入) · 2026-12-13 · F:\zprintpro-nextjs (main)
- 范围: C1–C4, 5 个内容资产 + 1 个 301 URL(共 6 个观测 URL); 机器可读版 = 同名 `.json`
- 数据: `docs/assets/2026-12-13/gsc-query-page-28d.csv`(窗口请求 2026-11-15..2026-12-12, **实际数据止 2026-12-10**)

## 结论

1. **C2 可收敛, C1/C3/C4 不可收敛。** 仅 C2 存在真正答题的资产(`paper-bag-printing-guide`: 6 条印前规格 + 拒稿分因 + 预检步骤);C1/C3/C4 的"替代覆盖"均 **NOT_PROVEN** → 一律 **MERGE_ONLY**, 不 301、不改 canonical。
2. **C1 表面 3 个资产, 实际 2 个。** `/en/blog/eco-paper-bag-gsm/` 已由 next.config.js 301 → `/en/guide/eco-paper-bag-gsm/`(2026-11-28 集群规则, slug 由 pillar-content.ts 生成);其 47 次展示是未重抓存量, 不是第三个资产。
3. **机制性重复:** 纸袋两篇博客 5/6 个段落同源(buying-guide 是 printing-guide 的压缩改写);GSM 指南 7 个 H2 中 2 个是全站模板段(同一句在 pillar-content.ts 出现 9 次 / 7 次)。
4. **真值不一致才是收敛障碍:** 纸袋 MOQ = 10/100/500/1,000 四种说法并存;日历价 US$0.40 vs US$1.00;桌历 150×180/200×230 vs A5/A4, 共 11 个阻断项。**本轮不产生任何 URL 级动作**, 建议只落在"补/挪哪段、加哪条内链", 可直接交 12-20..12-26 批次机械执行。

## 逐簇对照表

| 簇 | 查询 | 页面 | 展示 | 点击 | 位置 |
|---|---|---|---|---|---|
| C1 | paper bag thickness guide | /en/blog/eco-paper-bag-gsm/ (**301 → guide**) | 47 | 0 | 16.70 |
| C1 | paper bag thickness guide | /en/blog/paper-bag-buying-guide/ | 22 | 0 | 12.73 |
| C1 | paper bag thickness guide | /en/guide/eco-paper-bag-gsm/ | 25 | 0 | 14.72 |
| C2 | paper bag print file requirements | /en/blog/paper-bag-buying-guide/ | 44 | 0 | 14.02 |
| C2 | paper bag print file requirements | /en/blog/paper-bag-printing-guide/ | 14 | 0 | 13.14 |
| C3 | importing paper bags faq | /en/blog/paper-bag-buying-guide/ | 58 | 0 | 13.40 |
| C3 | importing paper bags faq | /en/blog/paper-bag-printing-guide/ | 6 | 0 | 12.67 |
| C4 | calendar sizes | /en/blog/calendar-printing-guide/ | 30 | 0 | 16.13 |
| C4 | calendar sizes | /en/blog/calendar-sizes-print-reference/ | 35 | 0 | 45.26 |

加权位置 = Σ(位置×展示)/Σ展示:
- C1 (94 展示): (16.70×47 + 12.73×22 + 14.72×25) / 94 = (784.90 + 280.06 + 368.00) / 94 = 1432.96/94 = **15.24**
- C2 (58 展示): (14.02×44 + 13.14×14) / 58 = (616.88 + 183.96) / 58 = 800.84/58 = **13.81**
- C3 (64 展示): (13.40×58 + 12.67×6) / 64 = (777.20 + 76.02) / 64 = 853.22/64 = **13.33**
- C4 (65 展示): (16.13×30 + 45.26×35) / 65 = (483.90 + 1584.10) / 65 = 2068.00/65 = **31.82**

## 唯一证据 vs 重复证据

| 簇 | 唯一证据 | 重复证据 |
|---|---|---|
| C1(6 项) | GSM→承重矩阵(120-150=1-2kg / 160-180=3-5kg / 190-250=5-8kg)、薄纸印刷约束、FSC+大豆油墨实践、克重配纸种、`FSC 溢价 10-20%`(唯一但不可验, C1-B2)、kraft-vs-card 一句话问答 | 材料表/尺寸表/手挽表/工艺表/2026 趋势 = buying-guide 与 printing-guide 同源;GSM 指南 2 段为全站模板(9×/7×) |
| C2(5 项) | 全在 printing-guide: 3mm 出血+22×30→22.6×30.6 算例、3-5mm 安全区、300/600DPI、CMYK、PDF/X-1a+字体嵌入、61% 缺出血拒稿分因、Illustrator/Acrobat 预检路径、免费刀模 | buying-guide 零文件规格证据(0 处 bleed/DPI/CMYK), 仅靠标题相符吃 44 次展示 = 相关性错配 |
| C3(4 项) | 全在 printing-guide: PBOM vs SOS、EU PPWR、中国工厂价表(含 EU export 行)、报关交期框架 | buying-guide 零进口证据(无 HS/发票/Incoterms/关税), 却吃掉 58 次展示 |
| C4(13 项) | sizes 参考: 6 格式 mm 主表、100×150 日历卡、定制尺寸政策、按视距 DPI、数量阶梯表、HK$3-8 价带、分地址发货;printing-guide: 装订×格式、8/15-10/15 排期、12 个月版面当广告位、行业需求、无设计稿 FAQ、UK/US/AU 配送 | 纸重/装订表、价格、MOQ 两边重复且互相矛盾(桌历 A5 vs 150×180;US$1.00 vs US$0.40;offset 300+ vs 50-300) |

## 推荐主资产与理由

- **C1 主 = `/en/guide/eco-paper-bag-gsm/`**: 唯一以厚度为主题者(slug/标题/H2 三个克重段);已是 /guide/ 唯一 canonical;是 guide 非产品页。位置 14.72 比 buying-guide 的 12.73 落后 2.0 位, 但后者零 GSM 证据(其排名来自 2025 年分类枢纽链接, 非答案质量), 不能当权威。
- **C2 主 = `/en/blog/paper-bag-printing-guide/`**: 唯一真正答题者(规格+算例+拒稿分因+预检);2,308 词 / 15 标题 / 19 条内链实例(11 个唯一目标), 纸袋簇内连接度最高。
- **C3 主 = `/en/blog/paper-bag-printing-guide/`**: 唯一有进口证据(2 条 Q&A + 工厂价表);58 次展示落在零进口内容的页面上 = 覆盖缺口, 非内容重叠。
- **C4 主 = `/en/blog/calendar-sizes-print-reference/`**: 唯一尺寸型资产(3 表含 6 格式 mm 主表 + 6 条尺寸 FAQ + 定制政策 + 视距 DPI);反证已记录 —— 位置 45.26 远差于 16.13, 且 src 内引用 7 次 vs 26 次, 缺内链支撑, 合并后必须补链。

## 其他资产的 bounded 处置

| 资产 | 动作 | 边界(只做这些) |
|---|---|---|
| /en/guide/eco-paper-bag-gsm/ | MERGE_IN | 加 products.ts 的克重×纸种表(kraft 120-200g / white card 200-300g);加 FAQ(what gsm / 3kg 用几克);用克重证据替换 2 段模板文;出链 printing-guide + buying-guide。**不得**引入 FSC 10-20% |
| /en/blog/paper-bag-buying-guide/ | KEEP_AS_SUMMARY + 1 内链 | 从 H3 "1. How to Choose Paper Bag Material" 链到 GSM 指南;不并入材料/尺寸表(与 printing-guide 重复);不动 "100 pieces" 那句 |
| /en/blog/eco-paper-bag-gsm/ | NO_ACTION | 301 已在线;不加新 301、不改 canonical、不删页 |
| /en/blog/paper-bag-printing-guide/ | MERGE_IN(C2/C3, 只挪不改事实) | 两个 FAQ 块合一;PBOM/SOS 与 PPWR 抬到独立 H2 "Importing paper bags — FAQ";不加 HS/关税/Incoterms |
| /en/blog/calendar-sizes-print-reference/ | MERGE_IN | 尺寸表与 products.ts 对齐(或取 K3 认可口径);加 inch/cm + 300DPI 像素列(公式写明);补 category/calendars 与 printing-guide 入链 |
| /en/blog/calendar-printing-guide/ | KEEP_AS_SUMMARY + LINK | 保留印刷/季节/成本权威;尺寸段压成 2 行 + 链到 sizes 参考;**不得**把 US$1.00 / offset 300+ 并入 sizes 参考 |
| /en/product/wall-calendars/ · /en/product/desk-calendars/ | NO_ACTION | 产品页是尺寸真值源, 不得为迁就博客表而改 |

## 真值阻断

| ID | 事实 | 冲突证据 | 级别 |
|---|---|---|---|
| C1-B1 | 纸袋 MOQ | products.ts minQuantity=10(5 个纸袋 SKU, 描述"10 個起") / buying-guide "100 pieces" / printing-guide "500" 与 "100" 并存 / 价表 100-500、500、1,000 / handle-bags 数量档从 100 起 | **D2** |
| C1-B2 | FSC 溢价 10-20% | 仅 buying-guide 一处;products.ts eco-paper-bags 8HKD vs kraft 8HKD, 不支撑 | **D2** |
| C1-B3 | 牛皮纸克重上限 200 vs 250 | products.ts kraft "120–200g 級";GSM 指南标题 "120g-250g" 并称 190-250 高端段 | **D2** |
| C1-B4 | 纸袋成品尺寸组 | 内容 200×250×80 / 280×350×100 / 350×450×120 / 450×550×150 vs products.ts 180×230×80 / 250×300×100 / 320×400×120 | **D2** |
| C2-B1 | 同页 MOQ 两个答案 | printing-guide "500 pieces" 与 "100 pieces" 同页 | **D2** |
| C2-B2 | 外部统计引用 | "per PrintingBag 2026"、"Healey Packaging 98% / 22-61%" 仓库内不可验 | **D1** |
| C3-B1 | EU PPWR 句 | "...(PPWR), in for from February 2025, requires that all paper..." 句子破损且未核 | **D1** |
| C3-B2 | 进口成本/量 | 5,000-50,000 MOQ、US$0.02-0.05/pc 无源头 | **D2** |
| C4-B1 | 日历尺寸组 | sizes 参考 150×180/200×230 + A2 + 100×150 日历卡 vs products.ts A5/A4 + A3/A4 + 无卡片 SKU vs printing-guide A5 | **D2** |
| C4-B2 | 日历价格 | sizes 参考 US$0.40 / HK$3-8 = products.ts basePrice_en 0.40 vs printing-guide "From US$1.00/pc"(标题+描述+正文×2) | **D2** |
| C4-B3 | offset 门槛 | printing-guide "offset 300+" vs sizes 参考 "50-300 offset kicks in" | **D2** |

处置口径: D1/D2/D3 全部阻塞"写值", 只允许搬运既有句子; **MOQ 10 vs 内容 100 绝不由本轮静默选值**(brief 的"64 处 100"在本簇以 MOQ 正则未复现: printing-guide 7 处、buying-guide 1 处、GSM 指南 0 处;仅全库 en.json 未限定范围才 283 处)。

## 数据来源与命令

- **GSC**: `docs/assets/2026-12-13/gsc-query-page-28d.csv`(UTF-8-BOM, 2,893 数据行;列 热门查询/页面/点击次数/展示/点击率(%)/排名);窗口请求 2026-11-15..2026-12-12, **实际止 2026-12-10**。
- **内容源**: `src/data/blog-data/en.json`(printing-guide / calendar-printing-guide / calendar-sizes-print-reference)、`src/data/buying-guides.ts`(paper-bag-buying-guide, date 2025-01-15)、`src/data/pillar-content.ts`(ecoPaperBagGsmCluster, date 2026-05-13 / lastUpdated 2026-05-14)。
- **真值源**: `src/data/products.ts`(minQuantity / basePrice / basePrice_en / variables.sizes / variables.quantities / specs.material / specs.size);**路由与 301**: `next.config.js` buildGuideRedirects()、`src/app/[locale]/guide/[slug]/page.tsx`(canonical 锁 /guide/)、`src/app/[locale]/blog/[slug]/page.tsx`。
- **命令**: `$env:PYTHONIOENCODING="utf-8"` + 固定解释器 `C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe`;csv.DictReader(encoding='utf-8-sig') 取四查询行 → Σ(位置×展示)/Σ展示 复算;heading/table/FAQ/link 由 en HTML 正则统计;MOQ/价格由 products.ts 字段直读。
- **与 brief 差异(不掩盖)**: C2 brief 59 展示/13.86 → CSV **58/13.81**;C4 brief 66/32.13 → CSV **65/31.82**;C3 brief 称"1 个 en blog" → CSV 实为 2 个页面;C1(94/15.24)、C3(64/13.33)一致。以 CSV 为准。
- **未做**: 无网络探针(301 仅代码级确认, 未测线上 HTTP 状态);除本报告与同名 JSON 外零写入;未运行任何 git 命令。

---

## 7. 整合裁决（执行层复核，2026-12-13 11:0x；不改本审计原始结论，只补裁决）

### 7.1 三项硬事实由执行层独立复验

| 复验项 | 方法 | 结果 |
|---|---|---|
| C1 的 `/en/blog/eco-paper-bag-gsm/` 是否真已收拢 | 线上跟随重定向（经 127.0.0.1:7890） | **确认**：`/en/blog/eco-paper-bag-gsm/` → 最终落 `/en/guide/eco-paper-bag-gsm/`（HTTP 200）。故 47 次展示是**未重抓存量**，不是第三个可合并资产；本审计「MERGE_ONLY 到 guide」成立 |
| C1–C4 展示/位次 | `csv.DictReader(utf-8-sig)` 独立复算 Σ(pos×imp)/Σimp | C1 94/15.24、C2 **58/13.81**、C3 64/13.33、C4 **65/31.82** —— 与审计逐项一致（brief 的 59 / 66 以 CSV 为准） |
| C1–C4 观察主承接 | 同上，按展示取最大页 | C1 blog-eco 47（已 301）→ 实际存活主 = guide 25；C2 buying-guide 44、C3 buying-guide 58、C4 sizes-reference 35 |

### 7.2 一处方向修正：C3「importing paper bags faq」的主承接

审计建议 C3 主承接为 `paper-bag-printing-guide`。执行层裁决**改为 buying-guide**，理由：

1. 该查询 64 展示里 **58 落在 `/en/blog/paper-bag-buying-guide/`**（位次 13.40），printing-guide 仅 6；
2. 唯一证据（进口 Q&A 4 项）本身就在 buying-guide —— 把答题资产搬到弱页，等于自己丢掉正在排名的载体（战略 §6 形态 D 明确：选一个权威指南，**不等于**选展示最少的那页）；
3. 因此 C3 的正确动作是 **MERGE_ONLY 进 buying-guide**（补 HS/关税/Incoterms 缺口），printing-guide 只作交叉链接。**禁 canonical、禁 301、禁删页**（replacement coverage 仍 NOT_PROVEN）。

### 7.3 其余三簇维持审计结论

- **C1**：merge-only 进 `/en/guide/eco-paper-bag-gsm/`；`/en/blog/` 版已 301，其展示将自然衰减，**不得**当第三资产再优化。
- **C2**：`paper-bag-printing-guide` 作 file-requirements 权威（唯一 5 项文件规格证据），但**必须**从 buying-guide（握 44 展示）加一条精准描述性链接；无 canonical、无 301。
- **C4**：`calendar-sizes-print-reference` 作权威（35@45.26）；printing-guide 保留摘要 + 链接；**禁止**把 US$1.00 / offset 300+ 并进去。

### 7.4 不变的真值闸门

任何合并都**不得**动：纸袋 MOQ（products.ts=10 vs 内容 100，D2 未决）、桌历尺寸/价格（D1/D3）、FSC 溢价 10–20%、kraft 200 vs 250gsm、PPWR 破损句、不可验证的外部统计。
**本裁决只定「合并到哪一页」，不定任何商业数字；执行批（12-20…12-26）须逐簇一轮一页。**
