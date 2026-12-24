# ZprintPro 三语带钱词复盘与递归 SEO／AEO／GEO 首页飞轮增强战略（2026-12-24）

> **角色**：ZprintPro 首席 SEO／AEO／GEO 数据战略分析师 × 产品经理 × 项目负责人。
> **承接文件**：12-13 三语带钱词主报告与 zh-hk 126／en 213／ja 12 冻结词表、en 16 品类摘要；12-20 与 12-23 首页飞轮战略；12-24 AutoClaw／DSH 执行审计。
> **唯一经营主链路**：`搜索／AI 推荐 → 落地页 → 规格与预期管理 → WhatsApp／邮件／报价表单 → 合格询盘 → 人工报价 → 人工确认订单 → 线下收款`。
> **数据来源（强制行）**：GSC Search Analytics API `dimensions=query,page`，`docs/assets/2026-12-24/gsc-query-page-28d.csv`；DSH `lane-runs.jsonl`／`lane-status.json`／`dsh-run-*.json` 与会话证据；AutoClaw2 近三日执行审计；本报告列出的 Google 官方文档与竞品公开页面。
> **校准时间**：主分析 2026-12-24 10:36；12:05 自然轮后复核至 **12:26**（Asia/Shanghai）。query×page CSV 首抓 09:44、12:06 由 K3.2 自然轮幂等重抓（SHA 相同），28 天请求窗 **2026-11-26…2026-12-23**；同日三维 bundle 的 property 日期维与 CSV 最后日期共同证明 **actual_data_end = 2026-12-22**，与请求末日分开报告。
> **边界**：本轮 `src/` 改动为 **0**；仍在批次 A／B 的 D7 冻结期，不提前修改 title／meta／H1／结构变量，不改 W1 支付正文、W2 未拍价格、301、贺卡资产或调度时间。报告建议不等于执行授权。

---

## 一、总裁决：下一阶段不是“多发内容”，而是“保护首页资产、推进近首页词、修复采购承接”

1. **真实流量盘仍小，不能把曝光当订单。** 当前 query×page 联合子集只有 **84 点击／23,377 曝光／CTR 0.3593%／加权位次 31.8195**。 zh-hk 贡献 65 点击，en 13，ja 6；这些数字不含完整 property 匿名查询，也不是全站总盘。
2. **固定词集首页数为 zh-hk 20／126、en 11／213、ja 3／12。** 相比上一包，zh 21→20、en 11→11、ja 3→3。 zh 唯一变动是 `海報印刷即日` 跨页 9.63→11.51，但 same-day-flyers PDP 自身 9.25→9.21，仍在首页且微升，裁决 **HOLD**，不是目标页掉首页。
3. **en 的 26.0266 加权位次存在明显分母效应。** 固定 213 词中 **107 词 NO_ROW**，可见词只有 106；不能把它解释为整组排名大涨。NO_ROW 不等于零需求，也不进入 T1。
4. **最近的首页增量在 G2，不在泛行业大词。** zh 的食品包裝、可移／戶外／防水貼紙，en 的 doujinshi、adhesive posters、China catalog、纸袋规格问答，是现实优先项；月曆、海報、書刊、ja 教材仍是深位整页工程。
5. **Blog 不是敌人。** 食品包装 Blog 自身 7.82、证书 Blog 9.62、rush Blog 10.61，说明答案页已有搜索资产。正确动作是保留答案意图并建立规格报价桥；不删 Blog、不把 Blog canonical 到 PDP。
6. **en 的有效搜索台阶已经清晰**：`small batch` → `doujinshi printing`／`adhesive posters` → `china catalog printing`／`catalog printing china` → 规格问答 → bulk／wholesale。泛 `custom boxes`、`poster printing` 等短期不作为首页承诺目标。
7. **K3.2 Flash 首个 k3-review 自然轮已五证据验收通过（VERIFIED_PASS）。** 12:05:01.971 投递至 `session-24295761-90a6-4455-a3f6-9bd37bb0a513`，投递后请求头为 `kimi-coding／k3d2-flash／low`，12:16:01 总线收尾 `PARTIAL`（真实交付，非 AUTO-FILL），当日报告完整，锁已释放。它验证了模型与执行链可用，但其报告也揭示新的真值与口径待办，不能把 PARTIAL 解读为全站问题清零。
8. **飞轮必须增加“分析不等于授权”的机器闸。** 新增 351 项优先级队列：23 HOLD、18 BRIDGE、14 CTR、117 DEPTH、179 OBSERVE；每项带证据、目标页、可执行日期和复测日，但统一标记 `ANALYSIS_ONLY_NOT_EXECUTION_APPROVAL`。
9. **GEO 回到官方第一方度量。** Google 仍以核心 SEO、索引与独特非商品化内容为地基；不需要 llms.txt、特殊 AI schema、机械 chunking 或为每个 query fan-out 变体造页。GSC Generative AI 报告与传统 query×page 排名表不能相加或互替。[Google AI features](kimi-cite://web?url=https%3A%2F%2Fdevelopers.google.com%2Fsearch%2Fdocs%2Fappearance%2Fai-features "citation") [Google spam policies](kimi-cite://web?url=https%3A%2F%2Fdevelopers.google.com%2Fsearch%2Fdocs%2Fessentials%2Fspam-policies "citation")
10. **30／60 天目标用可验证台阶表达**：先保护既有 T1，再增加固定词集 T1／T2、改善同词同页 CTR 与位次，最后把验证过的规格报价模块复制到同构品类。任何“保证首页”“已带来询盘订单”的说法都没有证据支持。

![固定词集首页词数与可见性](../docs/assets/2026-12-24/01-fixed-cohort-t1-and-visibility.png)

---

## 二、执行复盘：AutoClaw、旧 DSH 与 K3.2 Flash 必须分开记账

### 2.1 近三日执行事实

| 执行层 | 已核实事实 | 结果与断点 | 本轮处置 |
|---|---|---|---|
| AutoClaw2 | 近三日 46 个 run：19 completed、17 merged、9 failed、1 stopped；近三日无启用中的定时任务 | 失败含 zai 402／403、DeepSeek 402、context exceeded；部分 P0／P1／P2 页面批次已真实交付并入远端 | 不重跑旧 `.zwork/k3_fix_apply*.py`；避免在超大旧上下文上继续叠加 |
| DSH 12-22 | k3-review PARTIAL；daily 等仍有旧 DeepSeek 通道问题 | 不是 K3.2 自然轮 | 历史事实保留，不改写为成功 |
| DSH 12-23 | k3-review PARTIAL；daily 在 47 次工具调用后 402 FAILED | 切换发生在 21:20 后，因此当天没有 K3.2 自然定时轮 | 只对当前轮真实额度错误熔断，历史 DeepSeek 402 不再让新模型自锁 |
| K3.2 Flash 隔离测试 | 请求证据为 `provider=kimi-coding`、`model=k3d2-flash`、`reasoningEffort=low`，正常完成 | 只证明隔离调用链可行 | **不得冒充自然轮验收** |
| K3.2 Flash k3-review 自然首跑 | 12-24 12:05 实际投递，12:16:01 finish | 五证据 `VERIFIED_PASS`（VERDICT PARTIAL，属合法完整交付） | 已落地只读验收器并补契约；下一观察窗 18:07 watchdog／18:17 daily |

### 2.2 自然轮验收标准

只有以下五项同时成立，才可写“自然轮完整通过”：

1. 新会话请求头确为 `kimi-coding／k3d2-flash／low`；
2. `lane-runs.jsonl` 有当日真实 run 终态，且不是 AUTO-FILL；
3. 当日 `<YYYY-MM-DD>-<lane>.md` 报告存在，含 VERDICT／CONSUMED／DELIVERED／NEXT；
4. 调度记录 `lastDelivery` 与本轮对应；
5. 收尾后 `.hermes/locks/lane.lock` 释放，技术交付与排名效果分开记录。

---

## 三、GSC 统一口径：总点击、CTR、平均排名与固定词集分开看

### 3.1 数据边界

- 原始文件 SHA-256：`99f464ea24859430ac1c7195d2db93aadcfe3550c88e89b90aa815b4a2e6f769`。
- 这是 **28 天滚动 query×page 联合维度可见子集**，不是单日或 property 总量。12-06／12:06 同日三维 bundle 补齐后，property 日期维为 27 个有效日（2026-11-26…**2026-12-22**，actual_data_end=12-22），请求窗仍写至 12-23；query×page 本身无日期列，因此用同日 property 有效数据窗作为整体保守截止口径。property／page／query×page 三套数据不互算覆盖率。
- CTR＝`sum(clicks) / sum(impressions)`；位次＝`sum(position × impressions) / sum(impressions)`，不是行平均。
- 同一查询要同时报告 `query_weighted_position`（跨页）与 `main_position`（某承接页自身行）；手工搜索只是单点快照，不替代 GSC。[GSC 指标说明](kimi-cite://web?url=https%3A%2F%2Fsupport.google.com%2Fwebmasters%2Fanswer%2F7042828%3Fhl%3Den "citation")

### 3.2 三语联合子集

| locale | 行／查询／页 | 点击 | 曝光 | CTR | 曝光加权位次 |
|---|---|---:|---:|---:|---:|
| zh-hk | 1,551／969／170 | 65 | 16,074 | 0.4044% | 32.6084 |
| en | 984／884／111 | 13 | 4,228 | 0.3075% | 25.9505 |
| ja | 529／501／82 | 6 | 3,074 | 0.1952% | 35.7762 |
| **合计（含非三语路径余量）** | **3,065／2,298／364** | **84** | **23,377** | **0.3593%** | **31.8195** |

### 3.3 固定词集：锁定分母后再比较

| 固定词集 | T1≤10 | T2 11–20 | T3 21–50 | T4>50 | NO_ROW | 点击 | 曝光 | CTR | 加权位次 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| zh-hk 126 | 20 | 20 | 66 | 19 | 1 | 15 | 12,208 | 0.1229% | 35.5462 |
| en 213 | 11 | 33 | 53 | 9 | 107 | 3 | 2,057 | 0.1458% | 26.0266（分母受限） |
| ja 12 | 3 | 1 | 4 | 4 | 0 | 0 | 401 | 0% | 44.3679 |

固定 T1 四窗轨迹：zh-hk **24→20→21→20**；en **9→10→11→11**；ja **1→3→3→3**。相邻 28 天窗高度重叠，只作描述，不作单日改版因果。

Slot audit 52 词：`BLOG_SWALLOWS 13／INTENDED_HOLDS 18／SPLIT 5／INTENDED_ABSENT 6／NO_DATA 10`。它是分流诊断，不是页面删除清单。

---

## 四、zh-hk：行业大词、带钱词与精确词页关系

完整 126 词见 [fixed-zh126-keyword-page-map.csv](../docs/assets/2026-12-24/fixed-zh126-keyword-page-map.csv)。下表“位次”均为 28 天跨页曝光加权值；“主行”是该观测承接页自身行。

| 关键词 | 曝光／点击 | 跨页位次 | 观测主承接与主行位次 | 裁决与下一动作 |
|---|---:|---:|---|---|
| 月曆印刷 | 726／0 | 33.46 | `/zh-hk/product/custom-calendars/` 22.37 | DEPTH；P2-2 等 D7，PDP／hub 主次不能凭规则脱离实测 |
| 海報印刷 | 469／0 | 42.79 | `/zh-hk/product/a2-posters/` 34.72 | DEPTH；海报 hub 批次等 D7，不叠标题变量 |
| 書刊印刷 | 329／1 | 50.92 | `/zh-hk/blog/book-buying-guide/` 41.88 | DEPTH；整簇权重与一手工艺证据，非 Blog 抢首页 |
| 包裝盒訂製 | 419／0 | 33.66 | `/zh-hk/category/packaging/` 31.06 | DEPTH；规格、打样与采购清单整页建设 |
| 紙袋印刷 | 377／0 | 34.58 | `/zh-hk/category/paper-bags/` 30.94 | DEPTH；hub 与 PDP 按材质／用途分工 |
| 宣傳單張印刷 | 300／0 | 44.67 | `/zh-hk/category/flyers/` 36.52 | DEPTH；不以一次 title 修改替代整页竞争力 |
| **食品包裝印刷** | **416／0** | **18.25** | PDP `/product/food-boxes/` **13.67**；Blog **7.82** | **BRIDGE 首选**；已有 3 条 Blog→PDP 链接，D7 后做采购／比价桥，不继续堆链接数 |
| **可移貼紙** | **93／0** | **17.82** | `/product/removable-stickers/` **12.98** | **BRIDGE**；D7 后内链锚与规格相关性，不先改 title |
| **戶外貼紙** | **446／0** | **39.89** | `/product/waterproof-stickers/` **18.29** | **BRIDGE**；可移、户外海报等错配页稀释，先做锚对称 |
| 防水貼紙 | 18／0 | 33.45 | waterproof PDP **15.88** | BRIDGE；按 PDP 自身行判断，不按跨页深位重写标题 |
| 即日印刷 | 26／0 | 10.42 | rush Blog **10.61** | BRIDGE；保留答案页并桥接 rush 服务页 |
| 證書印刷 | 15／0 | 11.40 | certificate Blog **9.62**；PDP 23.00 | CTR；D7 后才处理证书 TSV meta 单变量 |
| 海報印刷即日 | 39／1 | 11.51 | same-day-flyers PDP **9.21** | **HOLD**；跨页跌出 T1，但目标页仍在首页 |
| 透明貼紙印刷 | 5／0 | 5.80 | transparent PDP **5.25** | HOLD 但低曝光，不做 SCALE |
| 學校印刷 | 111／0 | 22.97 | campus Blog **14.12** | 信息意图桥接物料包与批量询价，不强改交易页 |

**PM 结论**：`月曆／海報／書刊` 合计曝光高但位次深，不能用“再写一篇 Blog”解决；`食品包裝／戶外貼紙` 的跨页与主行背离，证明词页路由和采购桥比标题微调更值钱。

![G2 曝光与位次机会矩阵](../docs/assets/2026-12-24/02-g2-impression-position-matrix.png)

---

## 五、en：真实搜索习惯、16 品类与重点词页排名

### 5.1 en 语言站搜索习惯（不是美国国家维度）

1. **小批量／试单**：`small batch stickers`、`small batch sticker printing` 已首页，是应保护的资产。
2. **明确品类与使用场景**：`doujinshi printing`、`adhesive posters`、`exercise book printing` 比泛 `printing` 更有可见承接。
3. **供应来源与跨境采购**：`china catalog printing` 与 `catalog printing china` 两种词序都真实存在，应在同一强页自然覆盖，不建词序门页。
4. **批量／批发**：bulk／wholesale 词需要数量阶梯、打样、量产、运输与报价输入，不是简单在标题塞 wholesale。
5. **规格与避坑问答**：calendar sizes、纸袋文件要求／克重／进口 FAQ 有高曝光近首页行，是 AEO 与采购桥的直接入口。
6. **泛行业大词未突破**：`custom boxes`、`poster printing` 等无可见行不等于零需求；`a2 poster printing` 65 曝光 @47.34、`kraft paper bags wholesale` 41 @58.27，均属深位工程。

### 5.2 en 16 个现有品类机会摘要

完整表：[en-category-opportunity-summary.csv](../docs/assets/2026-12-24/en-category-opportunity-summary.csv)。`visible_queries` 是主题聚类可见词，`mapped_queries_in_map` 才是带钱 map 词数，二者不混用。

| 品类 | 可见词／入 map | 点击 | 曝光 | 加权位次 | 主承接／头部机会 | 资源裁决 |
|---|---:|---:|---:|---:|---|---|
| paper-bags | 43／19 | 0 | 543 | 26.09 | kraft-paper-bags；文件／克重／进口问答 | AEO 桥＋规格报价，优先 |
| flyers | 97／9 | 0 | 243 | 26.14 | double-sided-flyers | 规格页提质，不押泛词 |
| stickers | 86／14 | 0 | 294 | 25.22 | small-batch-stickers | T1 HOLD＋近首页扩展 |
| packaging | 21／2 | 0 | 37 | 10.65 | kraft-paper-packaging-box | 小样本观察，不因均值 SCALE |
| posters | 94／17 | 0 | 554 | 34.08 | a2-posters；adhesive posters | adhesive 优先，a2 深修 |
| banners | 12／0 | 0 | 23 | 20.74 | category/banners | 低曝光观察，不造新页 |
| books | 83／23 | 0 | 488 | 22.71 | catalog-printing；China catalog | D7 后采购桥，优先 |
| menus | 29／3 | 0 | 75 | 36.00 | laminated-menus | 深位维护，非首批 |
| envelopes | 42／2 | 0 | 73 | 28.60 | colored-envelopes | 深位维护 |
| calendars | 99／26 | 0 | 565 | 27.61 | calendars；calendar sizes | 先解决双指南主次与 CTR |
| red-packets | 1／0 | 0 | 1 | 9.00 | category/red-packets | 仅 1 曝光，OBSERVE |
| educational | 10／4 | 0 | 114 | 31.85 | exercise-books | 规格与装订证据，30／60 天 |
| greeting-cards | 3／0 | 0 | 3 | 32.00 | category/greeting-cards | 维持既有资产，不改名片展示层 |
| wedding-invitations | 2／2 | 0 | 48 | 50.32 | category/wedding-invitations | 深位，不短期承诺 |
| place-cards | 0／0 | — | — | — | category/place-cards | NO_ROW≠零需求，不造 doorway |
| japan-doujin | 12／7 | 6 | 198 | 9.48 | doujinshi-printing | 常青词与 C109 活动词分开；PDP BRIDGE |

### 5.3 en 重点词页作战表

完整 213 词：[fixed-en213-keyword-page-map.csv](../docs/assets/2026-12-24/fixed-en213-keyword-page-map.csv)。

| 查询 | 曝光／点击 | 跨页位次 | 观测主承接与主行位次 | 动作 |
|---|---:|---:|---|---|
| small batch stickers | 53／0 | 8.75 | small-batch-stickers PDP 7.96 | **HOLD**，不改 title／meta |
| small batch sticker printing | 29／0 | 8.42 | 同 PDP 8.11 | **HOLD** |
| china catalog printing | 96／0 | 17.22 | supplier Blog 15.42；catalog PDP 26.93 | **BRIDGE**，保留供应商指南并强化采购桥 |
| catalog printing china | 45／0 | 17.49 | supplier Blog 16.32；PDP 29.50 | **BRIDGE** |
| doujinshi printing | 67／0 | 15.66 | doujinshi PDP **12.83** | **BRIDGE**，内链锚与规格相关性优先 |
| adhesive posters | 63／0 | 11.89 | adhesive PDP **11.89** | **CTR**，首屏答案、使用环境与询价输入 |
| calendar sizes | 82／0 | 27.86 | 主指南 15.48；尺寸参考文 43.69 | **BRIDGE**，一次只改一篇，理顺主次 |
| paper bag print file requirements | 85／0 | 13.94 | printing Blog 15.14；buying Blog 12.15 | **BRIDGE**，确定唯一主答案页并桥接报价参数 |
| paper bag thickness guide | 78／0 | 14.19 | 克重指南 16.56；另有 14.00／10.06 行 | CTR＋主次收拢，不批量造新内容 |
| importing paper bags faq | 43／0 | 12.72 | buying Blog 12.94 | CTR，保留一手进口问答并连规格报价 |
| exercise book printing | 75／0 | 29.68 | exercise-books PDP 29.85 | DEPTH，纸张／装订／贸易条款证据 |
| a2 poster printing | 65／0 | 47.34 | a2 PDP 48.06 | DEPTH |
| kraft paper bags wholesale | 41／0 | 58.27 | kraft-paper-bags PDP 58.27 | DEPTH |
| double sided flyer printing | 14／0 | 31.57 | double-sided-flyers PDP 31.57 | DEPTH |
| bulk desk calendars | 12／0 | 10.50 | desk-calendars PDP 10.50 | 近首页低曝光，观察后不贸然改标题 |

---

## 六、ja：固定 12 保护词逐词复盘

完整表：[ja-protective-keyword-page-map.csv](../docs/assets/2026-12-24/ja-protective-keyword-page-map.csv)。

| 查询 | 曝光 | 跨页位次 | 观测主承接／主行位次 | 裁决 |
|---|---:|---:|---|---|
| 環境配慮素材 紙袋 | 21 | 9.57 | eco-paper-bags／9.57 | HOLD |
| 環境配慮 紙袋 | 8 | 5.62 | eco-paper-bags／5.62 | HOLD，低曝光不 SCALE |
| 中 綴じ 冊子 印刷 激安 | 4 | 7.75 | saddle-stitch-booklets／7.75 | **OBSERVE**，仅 4 曝光 |
| チラシ 即日 | 6 | 15.50 | same-day-flyers／15.20 | 低曝光观察 |
| 教材 テキスト印刷 | 91 | 52.45 | textbooks／49.29 | DEPTH |
| 教材 印刷製本 | 83 | 38.62 | textbooks／47.88；Blog 14.48 | DEPTH，Blog 可桥接但不替代整页重构 |
| 教材 印刷 | 67 | 38.97 | textbooks／38.97 | DEPTH |
| 教材 印刷 製本 | 38 | 40.31 | textbooks／48.48；Blog 14.00 | DEPTH |
| 中綴じ 冊子印刷 | 33 | 66.03 | saddle-stitch-booklets／66.03 | DEPTH |
| 教材 製本 | 28 | 63.39 | textbooks／63.39 | DEPTH |
| 中綴じ 冊子 | 19 | 64.95 | saddle-stitch-booklets／64.95 | DEPTH |
| 紙袋 強度 | 3 | 37.33 | eco-paper-bag-gsm guide／37.33 | 低曝光 OBSERVE，不改标题 |

ja 资源顺序：保护 eco-paper-bags 两个真实首页词；即日 flyer 与低价骑马钉长尾只观察；教材／中綴じ裸词走尺寸、页数、用纸、装订、部数、校样、纳期的整页竞争力工程，不以 4 次曝光的长尾首页推断全品类突破。

---

## 七、Blog 三分型与 CTR 机会：先修点击理由，再谈扩内容

| 类型 | 实测例子 | 正确动作 | 禁止 |
|---|---|---|---|
| 首页／近首页答案页 | 食品包装 Blog 7.82；证书 Blog 9.62；rush Blog 10.61；China catalog Blog 15.42 | 首屏给规格速查、采购输入与 WhatsApp／邮件／报价入口，桥到 PDP／服务页 | 不删、不 canonical 到 PDP、不强改硬交易标题 |
| 全簇深位 | 書刊印刷 Blog 41.88、PDP／hub 更深；ja 教材多词 38–66 | 30／60 天独特工艺资产、内链与权重建设 | 不把“Blog 吞流”误写成它抢了首页 |
| 信息意图合理承接 | calendar sizes、纸袋文件／克重／进口 FAQ、学校印刷 | 保留答案意图，增加可下载速查与询价参数模板 | 不为每个问答变体造薄页 |

**CTR 优先级**：纸袋文件要求 85@13.94、calendar sizes 主指南自身 15.48、纸袋克重 78@14.19、进口 FAQ 43@12.72、adhesive posters 63@11.89，均已具备“有曝光＋近首页”的诊断价值。低曝光 T1 的 0 点击不能简单归因为标题失败；先核查询意图、snippet 与首屏信息是否一致，再每页每轮只改一个变量。

---

## 八、竞品与官方规则：只借鉴决策结构，不抄商业承诺

| 赛道 | 公开对标 | 可借鉴的信息架构 | 我方落地约束 |
|---|---|---|---|
| 香港贴纸 | [PrintingBanana](kimi-cite://web?url=https%3A%2F%2Fprintingbanana.com%2Fsticker_set "citation") | 承贴表面、使用环境、材质／胶水、白墨、刀线与 WhatsApp 传稿报价 | 价格、MOQ、交期只用我方真值；未拍 `$0.05/$0.32` 不动 |
| 包装 | [BMPACK](kimi-cite://web?url=https%3A%2F%2Fbmpack.com%2F "citation") | 结构、材质样、打样、数量与行业用途；报价资料清单 | 打样费、刀模费、天数未核实则写报价确认 |
| en 书刊 | [China Best Printing](kimi-cite://web?url=https%3A%2F%2Fwww.chinabestprinting.com%2Fbook-printing%2F "citation") [Yader Print](kimi-cite://web?url=https%3A%2F%2Fyaderprint.com%2Fproducts%2Fbook-printing%2F "citation") | 尺寸／页数／纸张／装订／数量／目的地输入，文件预检→打样→量产→运输节点 | 不抄对方 MOQ 与价格；P1-3 先过 D7 再横向复制 |
| en 贴纸 | [VistaPrint](kimi-cite://web?url=https%3A%2F%2Fwww.vistaprint.com%2Flabels-stickers%2Fcustom-stickers "citation") | proof→批准后生产→shipping 三段预期管理 | 竞品时限不写成我方保证 |
| ja 印刷 | [Lowcost Print](kimi-cite://web?url=https%3A%2F%2Fwww.lowcost-print.com%2F "citation") [Printpac](kimi-cite://web?url=https%3A%2F%2Fprintpac.co.jp%2Fcontents%2Flineup%2Fondemand_nakatoji%2F "citation") | 尺寸／页数／用纸／装订／部数／校样／纳期 | 日方促销与交期不照搬， ja 教材先补整页采购决策能力 |

官方规则转化为五条执行纪律：

1. **SEO 是 GEO 地基**：可索引、snippet eligible、独特信息增量优先，没有独立“AI 魔法标签”。
2. **不批量造门页**：不为尺寸×材质×城市×词序组合生成低增量页面；scaled content／doorway abuse 的红线针对操纵排名的低价值规模化页面，不是禁止一切自动化。[Google spam policies](kimi-cite://web?url=https%3A%2F%2Fdevelopers.google.com%2Fsearch%2Fdocs%2Fessentials%2Fspam-policies "citation")
3. **GEO 独立报表**：GSC Generative AI performance 提供 clicks／impressions／CTR，维度 Pages／Countries／Dates／Devices，可导出；不与逐词位次相加。[GSC Generative AI report](kimi-cite://web?url=https%3A%2F%2Fsupport.google.com%2Fwebmasters%2Fanswer%2F16984139%3Fhl%3Den "citation")
4. **IndexNow 只负责通知**：可加速支持引擎发现 URL 变更，不保证索引或排名；Google 排名只认同窗 GSC。[IndexNow FAQ](kimi-cite://web?url=https%3A%2F%2Fwww.indexnow.org%2Ffaq "citation")
5. **一手资产优先**：刀模／出血速查、纸张与用途决策、打样签样节点、装订页数与爬移、急件三时钟、跨境报价输入，比泛改 FAQ 更有搜索与 AI 引用价值。

---

## 九、真实主链路 8 环：每环只验收自己能证明的事实

| 环节 | 当前主要问题 | 下一轮杠杆 | 可接受证据 |
|---|---|---|---|
| ① 搜索／AI 推荐 | 固定 T1 少、深位大词多、NO_ROW 分母变化 | 固定词集、G2 优先、官方 GEO 报表 | GSC 点击／曝光／CTR／位次；AI 报告独立 |
| ② 落地页 | PDP／hub／Blog 分流，en 泛词弱 | 一词一主承接，双位次裁决，保留合理 Blog | query→actual URL→target URL→action |
| ③ 规格与预期 | 采购输入与打样／生产／运输节点不够直观 | 规格速查、报价资料清单、真值边界 | 线上可见正文、schema↔可见一致、无编造承诺 |
| ④ 询盘入口 | 有点击理由但未必然形成规格完整询盘 | CTA 预填尺寸／数量／材质／工艺／交货日 | 入口可到达与预填正确；**CTA 点击不是询盘** |
| ⑤ 合格询盘 | 站外人工判定，本包无台账 | 提高规格完整度 | 无台账写 UNKNOWN，不由站内事件推断 |
| ⑥ 人工报价 | 来回补资料成本 | 报价参数模板与打样边界 | 人工记录，本站不虚构 |
| ⑦ 人工确认订单 | 站外确认 | 预期一致、条款清晰 | 人工确认，不由支付页访问推断 |
| ⑧ 线下收款 | 真实终态在站外 | W1 文案待拍后对齐 | 真实收款记录；不由按钮或支付页访问推断 |

![真实主链路与递归学习飞轮](../docs/assets/2026-12-24/03-main-chain-recursive-flywheel.png)

---

## 十、最优执行顺序与 30／60 天路线图

### 10.1 已排期的最近动作

| 日期／门禁 | 最优动作 | 明确不做 |
|---|---|---|
| **12-24** | k3-review 自然轮五证据已 `VERIFIED_PASS`；其 T1 数据口径非 src 修复已完成；18:07／18:17 继续观察 watchdog／daily 自然轮 | 不提前改 T2／T3 的 `src/`；不把后续未到点车道写成成功 |
| **12-25 weekly** | 抓新包，固定 126／213／12、ja 固定 12 行、官方 GEO／GSC 基线、队列 SHA／actual_data_end 核验 | 不拿动态词集 T1 或旧 xlsx 冒充现状 |
| **12-26** | 已到期的证书卡做 ALREADY_VERIFIED_LIVE 幂等关闭；AEO 每周最多一篇单变量 | 不重复改已上线证书正文 |
| **12-29／12-30（仅日历检查点）** | 批次 A／B 只读复测检查：记录 `actual_data_end` 与完整后测 PT 日数；跑 `cohort-exact-window-retest.py` | **日历 D7 ≠ 满 7 个完整 PT 后测日**；未 exit 0 只写 `DATA_NOT_YET_COMPLETE`（详见 §十五） |
| **D7 后第 1 批** | 证书 TSV meta 与 en `4-Day Proof` title 分别做单变量；TSV 源头修改再生成，过当量门 | 不手搓派生 TS，不顺带改正文；同 URL 不与 T2 FAQ 批未声明混批 |
| **D7 后第 2 批** | en rush CJK i18n 与 zh rush 精确词桥（zh 词桥 `next_check` 已调 `2027-01-01` 满窗门） | 不改 rush title，不硬承诺时效；rush 服务页满窗前不在 Blog 抢改「即日印刷」桥 |
| **D7 后第 3 批** | food-boxes G2 采购／比价桥（`next_check` 已调 `2027-01-01` 且须满窗 exit 0） | 不再以“已有 3 条链接还要加链接”为任务；不 12-29 抢先叠加第三变量 |
| **D7 后第 4 批** | 戶外／可移貼紙锚对称；doujinshi／adhesive／China catalog 按队列逐页推进 | 不跨页同时改多个变量 |
| **2027-01-05 起** | 书刊、月曆、海报、ja 教材等 DEPTH 30／60 天工程；只复制已验证模块 | 不承诺靠单行标题短期进首页 |

### 10.2 30 天（至 2027-01-22）

- 目标：自然调度证据链稳定；固定词集复测无口径漂移；完成 4 个优先批次的单变量实验；形成食品包装、rush、证书、en 规格问答的可复测样本。
- 先行指标：目标 PDP 自身行由 11–20 向 ≤10 移动；T2 词数、同词同页 CTR、有效采购入口可到达性。
- 约束：D7 看技术与早期方向，D14 看趋势，D28 才做较稳经营判断；冻结页不因短期波动反复改。

### 10.3 60 天（至 2027-02-21）

- 仅当某模块在 D14／D28 同窗复测成立，才复制到 1–2 个同构品类。
- 深位簇以 T3→T2、目标页自身位次和高质量曝光为先行目标，不强行设“全部首页”。
- GEO 有官方导出后按 Pages／Countries／Dates／Devices 复盘；没有则持续写 `NO_COMPARABLE_BASELINE`，不拿普通 SERP 冒充 AI 推荐。

### 10.4 SCALE／HOLD／FIX／STOP

| 决策 | 条件 | 动作 |
|---|---|---|
| SCALE | 同词同页在 D14／D28 均达到预定门槛，曝光／点击无异常塌缩，且 k3-review 签核 | 复制模块到最多 1–2 个同构页；执行器不得自批 SCALE |
| HOLD | 当前 T1、上线未满 D7、低曝光或变量混杂 | 不改 title／meta／H1；small-batch、透明貼紙、海報即日主行属此类 |
| FIX | 近首页高曝光 0 点击、跨页与主行显著背离、规格／意图错配 | 一次只修内链／首屏／规格之一，重新计时 |
| STOP | 机械 mm 组合造页、fan-out 门页、无源价格／MOQ／交期、把 CTA 当询盘、把 IndexNow 当排名证据 | 停止投入或停止错误解释；STOP 不等于删页／noindex |

---

## 十一、递归自进化已落地：从“写报告”升级为“可消费、可复算、可阻断”的机器闭环

1. **共享契约 §7 已更新**：五车道消费队列前必须核对窗口、actual_data_end、SHA；双位次并读；冻结期只读；每页每轮一个变量；报告回写 query／target_url／action／evidence／eligible_after／next_retest。
2. **行动队列已生成**：351 个固定词逐项分类，23 HOLD／18 BRIDGE／14 CTR／117 DEPTH／179 OBSERVE。低曝光即使首页也只 OBSERVE；分流词只有至少一条主承接行 ≤20 才进入 BRIDGE，避免月曆／海报等双深位词误入近首页池；跨页 T1 且主行也 T1（或官方 INTENDED_HOLDS）先保护，避免把双首页资产误排为桥接改造。
3. **数据窗口技术债二次修复并 fail-closed**：初版只把硬编码改为读 qxp manifest 的 `requested_window.end_date`，仍把请求末日误当 actual。经 K3.2 自然轮复核后已改为读同日 `gsc-bundle-manifest.json` 的 property `actual_data_end`，并交叉验证 property CSV 最后日期与 SHA；`source_window/requested_end_date` 保留请求窗 `…12-23`，`actual_data_end` 为 `2026-12-22`。缺 bundle 直接报错，不回退。
4. **防误执行**：队列权威字段固定为 `ANALYSIS_ONLY_NOT_EXECUTION_APPROVAL`；BRIDGE／CTR／DEPTH 仍受 D7／K3／冻结门控。
5. **GEO 与业务事实隔离**：官方 AI 报告、传统 GSC、技术上线、询盘订单分别验收；IndexNow 只作通知；无人工台账就写 UNKNOWN。
6. **图表与数据同源**：三张图由队列与固定词集 JSON 生成；doujinshi 为 BRIDGE 蓝点，adhesive 为 CTR 金点，标签错位已修正并目视复核。

机器产物：

- [priority-action-queue.json](../docs/assets/2026-12-24/priority-action-queue.json)
- [independent-gsc-recount.json](../docs/assets/2026-12-24/independent-gsc-recount.json)
- [build-priority-action-queue.py](../scripts/build-priority-action-queue.py)
- [lane-results-bus-contract.md](../.hermes/cron-prompts/lane-results-bus-contract.md)

---

## 十二、K3 待拍／待操作项（不阻塞本轮已完成的分析与编排）

1. **GSC UI 导出**：确认并导出 Generative AI performance／Insights，更新 24h／7d／28d xlsx 到 `GSC数据/`；代码不能替代后台点击。
2. **W1 支付措辞**：推荐 A，只把可见文案对齐“人工报价确认→按确认方式线下付款”，保留 checkout／cart／Airwallex 代码。
3. **W2 数值真值**：waterproof `$0.32` vs `$0.05`、a1_offset、月曆价格区间仍需明确数值；执行层不代填。
4. **遗留管理员清理**：`\ZprintPro-CronWatchdog-2125` 需管理员按既有脚本清理；五条 Windows `\ZP-*` 继续 Disabled。
5. **品牌混淆域名**：可先整理公开被动证据包供法务评估，不在客户可见页面点名竞品或混淆站。

---

## 十三、最终验证与交付索引

### 13.1 本轮实测结果

| 检查 | 结果 |
|---|---|
| `build-priority-action-queue.py --selftest` 及正式重算 | PASS；actual_data_end 取自 property 有效数据截止（12-22）并与 CSV 末日／SHA 一致，缺 bundle fail-closed；351 唯一词保留 |
| Python `py_compile`（队列／图表脚本） | PASS |
| `dsh-lane-bus.py selftest` | **10/10 PASS**，隔离目录，不碰生产锁 |
| `money-keyword-page-map.py --selftest` | **14/14 PASS** |
| `npx tsc --noEmit` | exit 0 |
| `check-brand-mentions.mjs --strict` | A 类 0 命中 PASS |
| `rule-translation-guard.js` | 0 命中，3 条 SHA-256 绑定一致 |
| `node --check scripts/lane-status.mjs` | PASS |
| 4 份核心 JSON 解析 | PASS |
| `verify-k32-natural-run.mjs --selftest` 与正式验收 | 自检 5/5 PASS；12:05 k3-review 正式验收 exit 0、`VERIFIED_PASS` |
| `git diff -- src/` 与 staged `src/` | 均为空，本轮页面源码改动 **0** |

本轮无 `src/` 改动，因此不额外运行构建、不单独 push 触发 Cloudflare Pages build；本地精确归档后，待有正常源码批次或车道 push 时按 `safe-push.mjs origin_ssh` 顺带推送。

### 13.2 三语完整词页表

- zh-hk 126：[fixed-zh126-keyword-page-map.csv](../docs/assets/2026-12-24/fixed-zh126-keyword-page-map.csv)
- en 213：[fixed-en213-keyword-page-map.csv](../docs/assets/2026-12-24/fixed-en213-keyword-page-map.csv)
- ja 12：[ja-protective-keyword-page-map.csv](../docs/assets/2026-12-24/ja-protective-keyword-page-map.csv)
- en 16 品类：[en-category-opportunity-summary.csv](../docs/assets/2026-12-24/en-category-opportunity-summary.csv)
- 原始联合子集：[gsc-query-page-28d.csv](../docs/assets/2026-12-24/gsc-query-page-28d.csv)

---

## 十四、执行后补记（2026-12-24 12:22）：K3.2 首自然轮通过与其驱动的递归修正

1. **自然轮事实**：`ZP-k3-review` 在 12:05 真实触发，`kimi-coding/k3d2-flash/low` 请求头核验通过，12:16:01 完成 `PARTIAL` 闭环；验收器退出码 0（`VERIFIED_PASS`）。详见 [12-24 自然轮与递归门禁执行审计](2026-12-24-k32-first-natural-run-and-recursive-gate-audit.md) 与 [机器验收 JSON](../docs/assets/2026-12-24/k32-natural-run-k3-review-verification.json)。
2. **K3 独立验收的业务价值立即兑现**：它抓出了 host 队列脚本把请求窗 12-23 误写为 `actual_data_end` 的错误。本项非 src T1 已由 host 当场修复并复算通过，契约已写幂等 `ALREADY_DONE`，今晚 daily 不得重做。
3. **G2 队列额外修正**：5 个跨页与主行均 T1 的词从 BRIDGE 回到 HOLD；最终分布保持 **23 HOLD／18 BRIDGE／14 CTR／117 DEPTH／179 OBSERVE**。
4. **内联 prompt 冲突已用共享契约覆盖**：旧 xlsx 不触发 k3 自锁；Blog 示例候选中的冻结页不可写；K3 报告 T3 也纳入消费范围。
5. **后续任务已排队但绝不提前执行**：任务队列总数 85→88，`READY` 仍 5 不变，原有 85 卡均未被改状态。
   - `TASK-20261230-CERT-GENERIC-FAQ-TRUTH`（SCHEDULED）：已收敛为两个文件的 certificates-only 条件（2 条专属 FAQ 保留、8 条 general FAQ 与 school orderFlow 仅在此页关闭）；只读证据见 [cert-faq-d7-prep-audit.json](../docs/assets/2026-12-24/cert-faq-d7-prep-audit.json)。
   - `TASK-20261230-RUSH-EN-JA-LOCALE-FAQ-I18N`（SCHEDULED）：第一阶段只做 per-locale FAQ 同一数组驱动 schema 与可见，不原样恢复旧硬时效，不混入整页正文翻译。
   - `TASK-20270106-RUSH-EN-RESIDUAL-BODY-I18N`（SCHEDULED）：须 FAQ 批上线满 7 天、探针 PASS 且 K3／主控核準后才可升级，按最小组件范围处理其余 CJK。
6. **下一观察窗口**：今天 18:07 `ZP-cron-watchdog` 与 18:17 `ZP-daily-content` 是它们各自的首个 K3.2 自然轮。届时逐条运行验收器；daily 的非 src T1 应幂等 `ALREADY_DONE`，其余 src 仍受 12-30 冻结门约束。

> **最终一句话**：K3.2 已证明能通过自然调度真实验收并反向抓出策略执行错误；下一阶段让它持续干这种“证据闭环＋独立挑错”的活，把页面改动严格留到过门后的最小单变量批次。

---

## 十五、执行后补记（2026-12-24 13:01）：D7 复测时间口径纠偏、精确非重叠窗口引擎上线与队列门禁重排

> **数据来源（§0.23）**：`.hermes/logs/push-events.jsonl`、`git log/merge-base/show` 提交血缘、`git rev-parse`；GitHub REST `repos/zprintprohk-rgb/zprintpro/commits/<sha>/check-runs`（Cloudflare Pages `completed_at`）；GSC Search Analytics API 实时 `dimensions=['date']`（12-24 13:00 拉取，`api_latest_date=2026-12-22`）与按页面 `equals` 过滤拉取的 `date,page`、`date,query,page` 原始行；`zprintpro-sku-seo-data.csv`（TAB 分隔 TSV）与 `src/data/products.ts`、`src/data/products-content.ts`；生产环境 `ZP-TruthAudit/1.0` UA 实抓 HTML。校准时间：2026-12-24 13:01（Asia/Shanghai）。

### 15.1 查出的结构性口径错误：「12-22 批次」并非都在 12-22 上线，且 GSC 按太平洋时间切日

1. **7 个 src 提交延迟到 12-23 中午才首次推送**：`9e3aef2f`、`3d57624d`、`e9384fae`、`1f754584`、`6d0c1695`、`4dacb377`、`031e73dc`（含 P2-1b 海报单一主承接、hub 价格阶梯与对比表、P2-3 后续 27 个 en SKU 的 sku-seo 模板修正）在 12-22 20:22–21:23 本地 commit，但经 `git merge-base --is-ancestor` 对全部 push 事件逐条核对，最早包含它们的 push 是 **`0dbdb735`（2026-12-23T04:26:06Z = 12-23 12:26:06 +08）**，CF Pages success `2026-12-23T04:28:26Z`（12-23 12:28:26 +08）。
2. **T2 批对多页发生二次触碰**：`00e4e6ec` 随 `e87581ad` 于 **2026-12-23T12:09:55Z（20:09:55 +08）** CF 上线成功，除 rush `page.tsx` 外，还改了类目页 `page.tsx` 的 `stripInlineMd`（影响 books/posters 等类目 FAQ schema）、`calendarsContent` FAQ、en stickers 中文材质、`food-boxes` FAQ/body 等。证书批 `469432d1`/`82d59a3c`（`5d196719`）于 **12-23 20:59:42 +08** CF success。
3. **GSC `date` 维度按 Pacific Time 切日**：12 月 PST = UTC-8，比北京时间（UTC+8）**晚 16 小时**。换算 PT 后：
   - `1e0db2cc`（catalog PDP）CF 完成 `2026-12-22T04:53:48Z` = **PT 12-21 20:53:48**（上海已是 12-22 中午），故首个完整 PT 后测日为 **12-22**（若误按上海日历日取 12-23，会把首个完整日推迟 1 天）。
   - `b7382405`（custom-calendars PDP）CF 完成 `2026-12-22T10:25:09Z` = PT `12-22 02:25:09` → 首个完整 PT 日 **12-23**，第 7 个完整 PT 后测日 = **12-29**。
   - 绝大多数被 12-23 晚 T2 二次触碰的页面（rush service、books hub、posters hub、en stickers hub、food-boxes）清洁起点 `S = 12-24 PT`，7 个完整 PT 后测日 = **12-24…12-30**。按 12-24 实测滞后 2 天（请求到 12-23、`actual_data_end=12-22`）推算，GSC `actual_data_end` 到 12-30 的最早上海日历日约为 **2027-01-01**（lag3 则顺延至 01-02；推算非承诺，只认执行当日 API 实测值）。因此在日历 12-29/12-30 当天直接做「D7 判定」通常只有 **4–6 个完整后测 PT 日**。
4. **旧引擎的两处结构性局限**（非代码 bug，是测量设计局限）：`same-query-same-page-cohort.py` 默认 baseline 是 `docs/assets/<deployed_date>/gsc-query-page-28d.csv`（滚动 28d 窗，与当前档重叠约 21–26 天），且只比较 pre/post 交集词对，会漏掉页面全量点击/曝光变化；它也允许 `--data-end` 覆盖。新引擎不改动旧脚本（保持既有自检 8/8 通过），而是独立补齐精确口径。

### 15.2 已落地的递归测量能力：`cohort-exact-window-retest.py`（非 `src`，冻结期合规）

- **注册表**：[cohort-exact-experiments.json](../scripts/cohort-exact-experiments.json)，内置 **10 个实验**（rush 服务页、custom-calendars PDP、calendars hub、zh books hub、延迟推送 posters hub、en stickers hub、en catalog PDP、zh/en certificates PDP 分开、food-boxes PDP），每个实验带精确 `cf_completed_at_utc`、push 证据、`kind=batch/later_overlap`、目标 URL（全部实测 HTTP 200）、`watch_queries` 与 `confounders`。
- **脚本**：[cohort-exact-window-retest.py](../scripts/cohort-exact-window-retest.py)，纯标准库 PT/PST/PDT 换算（不依赖 Windows `tzdata` 包，兼容 Python 3.12 车道解释器）。
  - 窗口强制：pre `[S-N, S-1]` 与 post `[S, S+N-1]` **等长、首尾相接、零重叠**；完整性由 API 实测 `actual_data_end`（与本地同日 bundle 交叉取保守 min）判定，而非看目标页是否有某天的行（页面某天 0 曝光时 API 无该行是正常的，不误判 incomplete；但若 property 全局 `date` 序列缺某天则判 `INVALID`）。
  - 双指标层并读：① `date,page` 全查询页级指标（不受查询匿名化缺行影响，逐 URL + 合并加权位次/CTR）；② `date,query,page` 交集对位次方向 + 等长窗下的 `lost_pairs` 展示质量比与显著对消失比（>20% 出 `CHECK_ROUTING_LOSS`）；另单列 `watch_queries`（单边无行标 `NO_VISIBLE_PAIR_IN_ONE_WINDOW_NOT_ZERO_DEMAND`，不当作 0 需求）。
  - 双方法复算（按 pair 聚合 vs 按行直算）不一致即 exit 3 `INVALID`；永不输出 `SCALE`。
- **退出码 fail-closed 实测**：
  - 自检 **`--selftest` 20/20 PASS**（含 DST 边界、UTC→PT 跨日、`clean` vs `batch` 起点、伪造 `--data-end` 拦截、partial 即使加 `--allow-partial` 也绝不输出方向、页面单日缺行不误判、property 日期缺口判 INVALID 等）。
  - 真实 GSC API 跑全部 10 实验（命令 `python scripts/cohort-exact-window-retest.py --run --all --days 7`）：API 实测 `actual_data_end=2026-12-22` 与本地 bundle 一致；**9 个实验当前完整后测 PT 日为 0 天、仅 en catalog PDP 为 1/7 天**，全部 `MEASURE_INCOMPLETE_WINDOW`，**退出码 = 4**（符合预期 fail-closed）。单实验 `--allow-partial` 退出码 0 验证通过，且 `decision` 仍为 `MEASURE_INCOMPLETE_WINDOW`。
  - 证据文件：[exact-d7-retest-plan.json](../docs/assets/2026-12-24/exact-d7-retest-plan.json)、[exact-retest-1224-failclosed-evidence.json](../docs/assets/2026-12-24/exact-retest-1224-failclosed-evidence.json)；原始 pre/post CSV 与逐实验 JSON 保留在本地 `.hermes/reports/exact-retest-2026-12-24/`。

### 15.3 队列幂等与门禁重排（host 权限内非 `src` 操作；总卡 88→90，`READY` 恒为 5）

| 任务卡 | 变更前 | 变更后（2026-12-24 host） | 理由与机器门禁 |
|---|---|---|---|
| `TASK-20261226-CERT-GUIDE-TRUTH-AND-MOQ-ALIGN` | `SCHEDULED` / next_check 12-26 | **`DONE`（`ALREADY_VERIFIED_LIVE`）** | host 12-24 独立实抓：Blog 7 个无源比例/价格串 0 命中、PDP 锚「證書印刷產品頁（規格、10 張起訂與報價）」1 处在位、H1=1、MOQ=10；实际 12-23 已上线。证据 `docs/assets/2026-12-24/cert-guide-already-live-host-verify.json`；12-26 禁止重复覆写 |
| `TASK-20261223-VERIFY-T1T2-AND-1215-1222-D7` | `SCHEDULED` / next_check 12-23（已过期） | 仍 `SCHEDULED`，`next_check=2026-12-29` 只读检查点，`approval_gate_satisfied=false` | T1/T2 线上验收已由 k3 12-24 完成；剩余复测改用 `cohort-exact-window-retest.py`，exit 4 只写 `DATA_NOT_YET_COMPLETE` |
| `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE` | `SCHEDULED` / next_check 12-29 | 仍 `SCHEDULED`，`next_check=2027-01-01` | food-boxes 12-23 20:09 再改 FAQ/body（S=12-24 PT，第 7 天 12-30 才完）；且 §10.1 规定它属第 3 批，不得在 12-29 抢先叠加第三变量 |
| `TASK-20261230-RUSH-EXACT-QUERY-BRIDGE` | `SCHEDULED` / next_check 12-30 | 仍 `SCHEDULED`，`next_check=2027-01-01` | 12-30 改 Blog「即日印刷」锚会污染 P1-2 服务页承接实验（`EXP-1222-RUSH-SVC` 第 7 个完整 PT 后测日 12-30 才结束）；须满窗 exit 0 或 K3 书面豁免 |
| `TASK-20261226-AEO-SPEC-CTR-CALENDAR-PAPERBAG` | 原 scope 写「双向分工锚文本」且 slug 写 `calendar-sizes-reference` | 仍 `SCHEDULED` / 12-26，**只改 `en.json` 的 `calendar-printing-guide` 一键**正文模块 + 单向链到正确 slug **`calendar-sizes-print-reference`** | 原 slug 在 `en.json` 不存在（照写会造死链）；双向改两文违反「每周一篇单变量」。12-24 qxp 复核主行即 guide（46 曝光@15.48），次行 sizes-print-reference（36@43.69）。不动 blog title/meta 字段 |
| 新增 `TASK-20270101-CERT-ZH-TSV-META-SINGLE-VAR` | 无（§10.1 有方向、队列无卡） | `SCHEDULED`、`approval_gate_satisfied=false`、next_check `2027-01-01`、owner `ZP-weekly-meta` | 只改 TSV（TAB 分隔）`SEO描述(ZH)` 列 → `node scripts/csv-to-sku-seo.mjs` dry-run 再 `--apply`；候选文案 92 非空字符（对齐 `200g–250g 水印紙或棉質紙`、A4/A3、交期报价确认）**待 K3 拍板** |
| 新增 `TASK-20270101-CERT-EN-4DAY-PROOF-TITLE` | 无 | `SCHEDULED`、`approval_gate_satisfied=false`、next_check `2027-01-01`、owner `ZP-weekly-meta` | 只改 TSV `SEO标题(EN)`；候选 `Certificate Printing \| 10 MOQ $2.76 \| Custom \| ZprintPro` 经 `title-equiv.js` 实测当量 **56 = OK**（备选 `Custom Certificates…Quote…` = 54 OK）**待 K3 拍板**；**严禁同批改 en meta**（`SEO描述(EN)` 的 `4-hour proof`/`2-4 days` 另批处理） |

- **其余 83 张原有卡经脚本逐张深比较完全未变**；`READY` 保持 5 张不动；所有更新/新增 `SCHEDULED` 卡显式 `approval_gate_satisfied=false`。
- **证书同 URL 变量互斥（防隐性混杂）**：T2 卡 `TASK-20261230-CERT-GENERIC-FAQ-TRUTH` 与两张新证书 meta/title 卡都作用在同一证书 URL 上。共享契约已写明：未声明不得同一 push 合并上线后宣称单变量；host/K3 必须显式选「串行且间隔 ≥7 个完整 PT 日」或「明示 `coupled_multi_variable` 只判方向」。en title 批还要求 en meta 零改动。

### 15.4 共享契约与本轮验证

- `.hermes/cron-prompts/lane-results-bus-contract.md` §7 已新增完整规则段：PT 切日与延迟推送事实、精确复测命令与解释器回退、exit 0/4/3/2 处置、禁伪造 `--data-end`、队列变更明细与证书同 URL 互斥、TSV TAB 分隔与生成器纪律。
- 已通过验证：新引擎 `--selftest` **20/20**、Python 3.12 `py_compile`、真实 GSC API 全量运行 exit 4 与 `--allow-partial` exit 0（decision 不变向）、`same-query-same-page-cohort.py --selftest` **8/8**、`build-priority-action-queue.py --selftest` PASS、`verify-k32-natural-run.mjs --selftest` **5/5**、`rule-translation-guard.js` 0 命中 SHA 一致、`check-brand-mentions.mjs --strict` A 类 0、队列深比较断言通过。
- 本轮 **`src/` 改动仍为 0**，不单独 push、不触发 Cloudflare Pages build；本地精确 pathspec commit 归档。
- 今日剩余观察窗不变：**18:07 `ZP-cron-watchdog`、18:17 `ZP-daily-content`** 首个 K3.2 Flash 自然轮，到点后运行 `node scripts/verify-k32-natural-run.mjs --date=2026-12-24 --lane=<车道>`；daily 的非 src T1（队列 `actual_data_end`）应幂等写 `ALREADY_DONE`。


---

## 十六、执行后补记（2026-12-24 2026-12-24 18:24）：K3.2 三车道自然轮全过、验收器跨运行时加固与 12-25／12-26 门禁拆雷

> **数据来源（§0.23）**：DSH `schedule.json` 投递记录与目标会话 `request/header` 日志；`.hermes/logs/lane-runs.jsonl` 真实终态行；`.hermes/logs/2026-12-24-ZP-k3-review.md`、`2026-12-24-ZP-cron-watchdog.md`、`2026-12-24-ZP-daily-content.md`；`scripts/verify-k32-natural-run.mjs` 实跑结果；`src/data/blog-data/en.json`／`src/data/products.ts` 只读源码核对；`ZP-TruthAudit/1.0` UA 线上实抓。校准时间：2026-12-24 18:24（Asia/Shanghai）。

### 16.1 今日 K3.2 Flash 已触发的三条自然车道全部 `VERIFIED_PASS`（exit 0）

| 车道 | 投递 / 实际窗口 | 模型头（投递后 request/header） | 总线终态（非 AUTO-FILL） | 报告与锁 | 裁决 |
|---|---|---|---|---|---|
| `ZP-k3-review` | 计划 12:05，投递 `04:05:01.971Z` | `kimi-coding` / `k3d2-flash` / `low` | `ZP-k3-review-20261224T121601-24796`，12:05:06→12:16:01，`PARTIAL` | 报告四字段齐、非 AUTO-FILL；锁已释放 | **VERIFIED_PASS**（产物 `k32-natural-run-k3-review-verification.json`） |
| `ZP-cron-watchdog` | 计划 18:07，投递 `10:07:00.245Z`（+0.245s） | `kimi-coding` / `k3d2-flash` / `low` | `ZP-cron-watchdog-20261224T180926-32272`，18:07:05→18:09:26，`PARTIAL` | 报告四字段齐；**比 daily 早逾 7 分钟释锁**，未发生锁竞争 | **VERIFIED_PASS**（产物 `k32-natural-run-watchdog-verification.json`） |
| `ZP-daily-content` | 计划 18:17，投递 `10:17:00.195Z`（+0.195s） | `kimi-coding` / `k3d2-flash` / `low` | `ZP-daily-content-20261224T181922-11404`，18:17:11→18:19:22，`NO_OP`（state=completed，`key_consumed=true`） | 报告四字段齐；`lane.lock` 正常释放 | **VERIFIED_PASS**（产物 `k32-natural-run-daily-verification.json`） |

- **daily `NO_OP` 是高质量合法闭环，不是未干活**：当前队列 `READY` 共 5 张，但 `approval_gate_satisfied=true` 且 `owner_lane=ZP-daily-content` 的卡为 **0 张**（4 张涉 12-30 D7 冻结，1 张资产卡已线上 `ALREADY_VERIFIED_LIVE`）；k3 派来的非 src T1（`actual_data_end` 口径）已由 host 在 12:2x 修好，daily 只读复核 `priority-action-queue.actual_data_end=2026-12-22` 正确后按幂等语义跳过，其余 T2/T3 与 12-26 卡均守 `SCHEDULED` 门控。它只追加了本车道 ledger 记录与只读证据 JSON，未 commit、未 push、零 `src/` 改动。
- 三份验收 JSON 均已由最新版验收器复跑刷新并确认退出码 0。下一观察窗为 **12-25 18:07 watchdog / 18:17 daily / 19:23 weekly**。

### 16.2 验收器自身三处缺陷修复（含车道旧版 Node 的 zstd 解压回退）

1. **watchdog 误报 `NOT_DUE_TODAY`**：`verify-k32-natural-run.mjs` 原先只查 `.hermes/cron-lanes.json` 的 `lanes[]`，而 watchdog 定义在顶层 `watchdog` 对象里（`start="18:07"`），且 `dshLaneIndex` 的 `next_scheduled_at_local` 为 null。18:18 首次调用时 watchdog 明明已完成却报 `NOT_DUE_TODAY`。已兼容 `lanes[]` 与顶层 `watchdog`（并加通用 `task` 匹配回退）。
2. **共享锁跨车道误判**：18:17 daily 接手后 `lane.lock` 归 `ZP-daily-content` 持有，旧逻辑 `!lock` 会把已完成 watchdog 误判为未释放锁。现改为：锁被**其他车道**合法持有（`lock.lane !== 本车道`）→ `lock_release.ok=true` 并记 `lock_note=lock_now_held_by_other_lane:<lane>`；锁仍属本车道或持锁方不可读/未知 → `ok=false`；本车道自锁在宽限期内仍持有 → 状态 `RUNNING_OR_AWAITING_REPORT`（exit 3）而非 `FAILED`。
3. **车道 shell 旧 Node 不支持 `zlib.zstdDecompressSync`**：daily 报告第 1 节明确记录它在车道内跑验收器时遇到该 API 缺失导致 **exit 2 ERROR**（宿主机 node v24.21.0 支持，故宿主机一直正常）。已在脚本内新增自动回退：当当前运行时缺 `zlib.zstdDecompressSync` 时，按候选列表探测具备该 API 的真实 Node 二进制（含 `KIMI_DESKTOP_RUNTIME_NODE` 与 `Kimi.exe`，以 `ELECTRON_RUN_AS_NODE=1` 调起），把所有 zstd 帧打包后交给**单个外部子进程**批量解压并按帧校验，避免逐帧起进程拖慢；支持 `ZP_K32_VERIFY_NODE` 环境变量指定二进制。
- 自检从 5 项扩至 **10/10 PASS**（新增：自锁宽限内判 RUNNING、watchdog 顶层 start + 他人持锁通过、watchdog 自身锁过期仍持判 FAIL、未知持锁方不误判释放、外部 Node 多帧真实解压回环测试）。

### 16.3 12-25 weekly（19:23）预检结果（已写入共享契约）

- **映射脚本可用**：`money-keyword-page-map.py --current 12-24 --previous 12-23 --out <隔离临时目录>` 实测 exit 0 生成 9 个文件；`fixed_set_summary` 精确字段名为 `T1_le10` 等，试跑仍得 zh 20/126、en 11/213、ja 3/12（分母不变）。脚本 `--selftest` 14/14 PASS。
- **`strategy-feedback.py` 副作用预警**：源码 L809–L855 证明，即使不加 `--write-queue`，它也会 merge 写入 `learning-candidates.jsonl` 并生成 `periodic-review-weekly-<date>.md`。契约已提前告知 k3/watchdog：12-25 weekly 跑完后 `learning-candidates.jsonl` 由 0 变非空属**预期脚本产物**，不得误判为篡改学习台账；候选仍非 SCALE 批准。
- **12-25 不是月度首周五**：2026-12-25 是 12 月第 4 个周五（2027 年 1 月首周五为 2027-01-01），不跑 monthly 模式。P2-5 指纹 dry-run 实测 `ZP-OC-2612` 已是当月档（`no-op`），12-25 weekly 不得再派 `--apply`。GEO 按契约 §6 官方 Generative AI 文件优先、无则一行 `NO_COMPARABLE_BASELINE`（并纠正 weekly `.md` §5 把 Insights `query groups` 与 performance 维度混写的小瑕疵，统一以 §6 拆分口径为准）。

### 16.4 12-26 日历单篇 AEO 卡：提前拆掉「12 段门童逼改三语」雷区

- **实测坑**：`blog-quality-12-rules-guard.js --slug=calendar-printing-guide` 会扫 en/ja/zh-hk **三语 36 段**；现状共 **5 个存量 FAIL**（三语段 7 缺 `LinkedIn`/`FDA`、en/ja 段 6 无客户案例）。加 `--baseline` 后基线文件为 0 条，报「5 条新增 FAIL」并 **exit 1**。而 12-26 卡原本只允许改英文一篇的小模块——若周六 blog 车道照内联「必跑 blog-quality-12-rules-guard」执行裸退出码门禁，就会被卡死或被逼着改三篇文章、硬塞 FDA/LinkedIn 甚至编造客户案例（直接污染冻结与单变量纪律）。
- **新护栏 `scripts/guards/single-blog-module-guard.js`（自检 12/12 PASS）**：以开工 `--capture` 的 per-slug SHA-256 快照对比，只放行 `en/calendar-printing-guide` 一条目变化、条目内**仅 `content` 字段**可变；12 段检查通过只读 `require(...).run({slug})` 对比目标 locale 段号，**只拦「新增 FAIL 段号」**，存量段 6/7 如实登记不阻断；另强制目标内链存在、死链 slug `calendar-sizes-reference` 不出现在 href 中。
- **内容真值与基线事实**（已写入队列卡 `guard_commands` / `verified_specs_source` 与契约）：
  - 可引用的尺寸/材质唯一来源 = `products.ts` 的 `specs`：`wall-calendars` A3(297×420mm)/A4(210×297mm) + 250–300g；`desk-calendars` A5(148×210mm)/A4(210×297mm) + 200–250g；`custom-calendars` A3/A4 或客製 + 250–300g。尺寸数字与克重不得改写。
  - `/en/blog/calendar-sizes-print-reference/` 实测 HTTP 200 且 canonical 自指；当前 `calendar-printing-guide` 正文**尚未链接它**（新增这条分工链接是真缺口），而原文已有 **28 个 href**（含 custom/wall/desk PDP 链接），故不额外堆 PDP 链接。
  - 当前 en `description` 含 `7-10 day lead time` 字样（记录为后续观察项），本卡锁死 `title`/`description` 不动，绝不夹带改 meta。host 预置基线快照：`docs/assets/2026-12-24/calendar-aeo-prebaseline.json`。
  - 本卡仍 `SCHEDULED`（`next_check=2026-12-26`、`approval_gate_satisfied=false`），车道不得自提 READY，须 host/主控或最新 k3-review bounded T 卡按契约放行。队列其余 **89 张卡相对 HEAD 完全未变**，`READY` 仍 **5**。

### 16.5 本轮验证与边界

- 已通过：`verify-k32-natural-run.mjs --selftest` **10/10** 且三车道正式验收 exit 0；`single-blog-module-guard.js --selftest` **12/12**；`money-keyword-page-map.py --selftest` **14/14** 与隔离目录实跑 exit 0；`rule-translation-guard.js` 0 命中 SHA 一致；`check-brand-mentions.mjs --strict` A 类 0；队列深比较断言（仅目标卡变化、`READY=5`）通过。
- 本轮（晚班）同样 **`src/` 改动为 0**，不单独 push、不消耗 Cloudflare Pages build；不夹带其他车道留下的未提交 CSV/manifest/日志变动。
