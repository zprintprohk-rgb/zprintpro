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

## 十六、执行后补记（2026-12-24 18:24）：K3.2 三车道自然轮全过、验收器跨运行时加固与 12-25／12-26 门禁拆雷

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

---

## 十七、执行后补记（2026-12-24 19:53）：主链路询盘入口 42 页真值审计、rush 表单 100% 断链实锤与临期／归因门禁卡

> **本轮性质**：D7 冻结期内的**只读主链路承接审计 + 门禁卡编排**。本轮 `src/` 改动 **0 字节**、未单独 push、未消耗 Cloudflare Pages build、未向生产任何接口发送测试 POST。所有结论均来自线上 SSR HTML 实抓、源码逐行核对、GSC page 维度导出 CSV 与主辦方官方頁一手 FetchURL。

### 17.1 为什么本轮去审「询盘入口」而不是再改词页

截至本轮，`zprintpro.com` 的 GSC 点击集中在少数页面（其中 `/zh-hk/services/rush-printing-delivery/` 以 33 点击 / 427 曝光 / 均位 0.0 居全站非首页第一，`/en/comiket-c109/` 以 10 点击 / 305 曝光 / 均位 0.0 居 en 非首页第一）。同时 D7 冻结令禁止现在改可见文案与 title/meta。因此最高边际价值的问题变成：**已经到来的点击，进入落地页后能不能把完整规格交到客服的 WhatsApp／邮箱？**

为此新增只读审计器 `scripts/inquiry-entry-audit.py`（自检 **15/15 PASS**，支持 `--cache-dir` 本地缓存与 `--refresh` 刷新，含静态 zod 表单契约扫描器），样本为 GSC page 28d 三语点击 Top 非首页页 + G2 重点页共 **42 个 URL**（HTML 实抓时间 2026-12-24 19:48:10–19:49:45 本地，复算命中缓存 42/42）。产物落盘 `docs/assets/2026-12-24/inquiry-entry-audit-summary.json`、`inquiry-entry-audit-pages.json` 与 `inquiry-entry-audit-pages.csv`。

### 17.2 实测正面事实与一处自我纠错

**正面事实（可直接采信）**：
- **可用性**：42/42 HTTP 200；18 个 PDP 在 `<main>` 内 **100% 有 WhatsApp 入口**。
- **号码与收件人 0 错配**：全页 WA 链接与 `tel:` 号码 **100% 为 `+86 198 8085 1334`（wa.me `8619880851334`）**，0 个错号页面；解码出的邮箱 **100% 为官方邮箱**（0 个非白名单邮箱）。
- **客户看不到代码变量**：`<main>` 内 WA 预填中 `${...}` / `{{...}}` / `undefined` / `NaN` / `{PRODUCT}` 类未渲染代码占位符 **0 命中**；不少 WA href 尾部虽带 `#src=...` 追踪 fragment，但 `text=` 均在 `#` 之前，**0 个预填被 fragment 截断**（`with_text_in_fragment=0`），此前担心的 `#` 截断预填不成立。
- **PDP 预填结构整体扎实**：18 个 PDP 首条 WA 预填覆盖 7 个询盘结构维度（产品/SKU、数量、尺寸、材质、交货地、交期、稿件）的均值 **4.444**，单页最丰富预填均值 **4.722**；首条分布为 5 维 8 页、4 维 6 页、6 维 2 页、2 维 2 页。标准形态已含 `Quantity`／`Category`／`SKU`／`Delivery location: to be confirmed`／`Expected date: to be confirmed`／`Artwork status: to be confirmed` 填空标签，属于良好的预期管理结构。
- **无 WA 的 Blog 页不是死胡同**：`<main>` 内 WA=0 的 3 篇 Blog（`doujin-circle-printing-guide`、`poster-printing-price-guide` 中繁与英各一）**全部有 `/quote/` 内部报价链接**；42 页中 35 页 `<main>` 内有报价或联系内链。

**自我纠错（审计器 v1 初判被推翻，已在 v2 修正）**：v1 看到线上 HTML 原始 `mailto:` 为 0，曾怀疑「邮件无点击直达」。v2 解码核实：这是 **Cloudflare Email Obfuscation** 在 CDN 层把 `mailto:zprintpro@outlook.com` 改写成了 `/cdn-cgi/l/email-protection#<hex>` 并注入 `email-decode.min.js`（实测首页/联系页 `email-protection` 存在，按首字节 XOR key 解码逐字还原为 `zprintpro@outlook.com`）。因此**邮件点击入口在真实浏览器中可正常唤起邮件客户端**，42/42 页全页均有已核验官方邮箱入口（仅 `<main>` 内为 1/42，其余由页脚卡片与桌面端右侧悬浮橙色邮件药丸承载）。同时桌面端右下悬浮 CTA 由全局 `src/app/[locale]/layout.tsx` 挂载：zh-hk 直接跳 WA，en/ja 的橙色邮件按钮也是 mailto（在后台表单里填名/邮箱点提交则走 `window.location.href = mailto:...` 唤起本地邮件客户端，注释已自承需用户手动点 Send）。

### 17.3 三个真实承接硬伤（按对询盘主链路的伤害排序）

#### 硬伤 1（P0 功能断链）：rush 页内询价表单提交 100% 被后端 schema 拒绝，客户已填资料全丢

- **页面权重**：三语 rush 服务页共用 `RushCtaForm.tsx`，其中 zh-hk rush 是全站非首页点击第一页（33 点击 / 28d）。
- **静态契约实锤**（审计器 `evaluate_form_contract` 输出，未发任何生产 POST）：
  - 前端 `RushCtaForm.tsx` `fetch("/api/quote", ...)` 发送的 JSON 键为 `name, email, phone, product, qty, time, note`（其中 `qty` 还是字符串）；
  - 后端 `src/app/api/quote/route.ts` 的 `QuoteRequestSchema`（zod）10 个必填字段为 `customerEmail, customerName, deadline, material, productName, productSlug, quantity, size, totalPrice, unitPrice`（`quantity` 要求 `int`、另要 `size` 对象与单价总价等）；
  - **两者键名交集为 0**，`z.object().safeParse()` 每次必失败返回 HTTP 400 `{error: 'Invalid request'}`，**根本走不到 Supabase 落库那一步**。
- **三重连带损耗**：① 前端 `catch` 只 `alert("提交失敗，請直接 WhatsApp 我哋…")`，客户刚填的姓名/邮箱/电话/产品/数量/期望时间/备注**全部丢弃**，只能靠客户自己再去 WhatsApp 重打一遍；② 表单里的 `name="company"`（公司）输入框从未被放进提交体（`company_input_dropped_from_payload=true`）；③ 即便修好 zod 字段，`/api/quote` 路由本身也**不触发 Resend 邮件通知**（只写 Supabase `quotes` 表），而 K3 明确所有订单靠 WhatsApp 或邮件确认。
- **对照已验证主通道**：主报价表单 `src/components/quote/QuoteForm.tsx`（挂载于 `/quote/` 与 `/contact/`）走的是「浏览器端 Supabase `quotes` insert → `/api/quote-notify/` Resend 邮件通知（默认发 `zprintpro@outlook.com` 与 `zprintprohk@gmail.com` 双邮箱）→ 成功态给 `generateQuoteSheetLink` 结构化 WA 按钮／异常 catch 自动打开预填 WA 报价单」。**唯一外部不可纯静态确认项**：CF Pages 生产环境变量 `RESEND_API_KEY` 是否已配置（代码注释记录 10-14 曾因 key 未配置返回 200 `skipped` 造成邮件静默断流，修复默认收件人仍需 key 本体生效）——已列入请 K3 后台核对项。
- **已登记卡**：`TASK-20261225-RUSH-FORM-API-CONTRACT-REPAIR`（`SCHEDULED`、`approval_gate_satisfied=false`、`next_check=2026-12-25`，`write_scope` 只锁 **`RushCtaForm.tsx` 单文件**，复用 `QuoteForm.tsx` 的落库+邮件+WA 全字段兜底通道，**不改任何可见 label/按钮/H1/title/meta 一字**）。

#### 硬伤 2（P0 全站性）：共享组件把「技术按钮标签」当产品名塞进客户 WhatsApp 首句与内部询盘库

- **线上实抓范围**：42/42 页全页范围（含 Header/Footer/分类侧栏/首页 HotProducts）均至少出现 2 条伪产品标签预填 WA 链接（`<main>` 内为 4/42 页，位于 /zh-hk/category/red-packets/, /en/category/red-packets/, /ja/category/red-packets/, /ja/category/japan-doujin/）。三语首页 `/zh-hk/`、`/en/`、`/ja/` 实测每页含 **6 条** 标签污染 WA 链接（Header + Mobile Footer + Hot Products）。
- **客户实际将发送的消息原文（线上 href 解码）**：
  - zh：`你好，我想諮詢Site Header WhatsApp CTA的報價。` / `你好，我想諮詢Mobile Footer WhatsApp CTA的報價。` / `你好，我想諮詢Category Sidebar WhatsApp CTA的報價。`
  - en：`Hi, I'd like to inquire about Site Header WhatsApp CTA services.`（及 `Mobile Footer WhatsApp CTA`、`Category Sidebar WhatsApp CTA` 版本）
  - ja：`お世話になっております。…サイトよりMobile Footer WhatsApp CTAのお見積もりをお願いいたします。`（另两种标签同理）
- **源码精确定位（5 个文件、7 处行号）**：`src/components/layout/Header.tsx:302`、`src/components/layout/Footer.tsx:417` 与 `:223`（223 仅在 footer 链接组含 wa.me 时触发，抽样页未触发但一并清理防回归）、`src/components/home/HotProducts.tsx:203`（首页挂载）、`src/components/category/CategorySidebar.tsx:225`、`src/components/WhatsAppFloat.tsx:44,48`（当前未在 `[locale]/layout.tsx` 挂载，清理防未来重挂污染）。
- **双重危害**：① 客户问客服报价的对象是开发标签 `Site Header WhatsApp CTA`，第一眼损害专业信任并增加客服追问成本；② `getWhatsAppLinkProps`（`src/lib/whatsapp.ts:107`）按 `!!ctx.productName` 判定 `hasContext=true`，并写入 Supabase `whatsapp_inquiries` 与 GA/统一事件 `sku=` hash——导致内部归因把大量泛用点击误记成「有具体产品上下文」的询盘。
- **修复后效果已核实**：`src/lib/whatsapp.ts` 默认分支（省略 `productName` 时）本身输出干净文案（zh `你好，我想諮詢印刷的報價。`、en `Hi, I'd like to inquire about printing services.`、ja 对应干净日文），只需删掉上述泛用按钮的伪 `productName`、保留 `source` 即可，客户可见页面文字与 `title/meta/H1` **0 改动**。
- **已登记卡**：`TASK-WA-GENERIC-PREFILL-LABEL-LEAK`（`SCHEDULED`、`next_check=2026-12-25`）。

#### 硬伤 3（P1 临期真值）：C109 距官方开幕仅剩 5 天，首屏仍主打「开幕前 24 小时特急」，且 WA 预填塞英文 slug

- **官方一手事实（本轮 FetchURL 直接读官方页）**：コミケット官方 `C109Info.html` 明载 C109 開催日 **「２０２６年１２月２９日（火）～３１日（木）」**，サークル開場 **10:30–16:00**，会场東京 Big Sight（**東 4～6 ホール因大规模改修工事停用**，サークル实际用東 1～3・7・西 1～2・南 1～2）；同页「C110 の御案内」明载 C110 为 **2027-08-14（土）～08-15（日）**、C110 サークル申込期 **2027 年 2 月左右**。12-24 距 12-29 仅 **5 个日历日**（跨周末与圣诞）。
- **页面自身口径矛盾风险**：三语 C109 页均正确写了 `2026 年 12 月 29-31 日`（这点是对的），但首屏标题/hero 仍主打 `開幕前 24 小時特急` / `開幕前24時間特急` / `24-hour pre-event rush`，而页面自身 FAQ 又写明标准生产 5–7 工作天 + DHL 2–4 天（最快约 7 日、建议 12–14 日）。en 页 FAQ 还有 `24-hour rush works if the file is finished. A one-day flight...` 这类读起来偏满的条件句。虽然并非无条件承诺，但临期买家极易高估「现在下单还能赶在 12-29 前进东京展馆」的概率。
- **WA 预填英文 slug**：三语 C109 页 WA 预填均直接把 slug `doujinshi-printing` 当品名（如日文句 `サイトよりdoujinshi-printingのお見積もり…`），且 7 维结构覆盖为 0，没有问「是否必须会前到馆／可否接受展后交付」这一临期最关键分流问题。
- **流量权重**：`/en/comiket-c109/` 为 en 非首页第一高点击页（10 点击 / 305 曝光 / pos 0.0）；`/ja/comiket-c109/` 4 点击；`/zh-hk/comiket-c109/` 4 点击。
- **给 K3 的清晰二选一（已登记 `TASK-20261228-C109-PREEVENT-EXPECTATION-GATE`）**：
  - **路径 A（推荐，季节真值豁免）**：不动既有 `<title>` 与 H1 主词，只在三语 C109 页首屏加一个纯条件化临期说明块（明确不足 5 天标准生产+国际运输无法保证会前到馆、急件须先 WA 报册数/目的地/最晚到馆时间做可行性确认、赶不上可评估展后补印/后续活动交付），同时把 C109 WA 预填改为人读品名并带上会前必要性问句；上线即记 D7 confounder 重算该页窗口。
  - **路径 B（严守 D7 不改页）**：页面零改动，只出客服 SOP（凡 C109 询盘先人工确认能否赶上设営/开馆，未确认不报会前到馆），页面调整交给会后卡。
  - 原 11-27 过期 `SCHEDULED` 卡 `FIX-20261126-C109-SEASONAL-DIRECT-ANSWER` 已合并关闭为 `CLOSED_SUPERSEDED`，防止车道执行一个月前的旧插入模板。
- **会后常青承接**：`TASK-20270104-C109-POSTEVENT-EVERGREEN-HANDOFF`（`next_check=2027-01-04`，此前只读）——因官方明确 C110 申込在 **2027 年 2 月左右**，1 月中下旬就有 C110 印刷搜索需求；2027-01-04 先做只读盘点与 GSC 词页分析，再由 K3 拍板把既有 C109 URL（不删不改 slug 不乱 301）平稳过渡为「C109 资料 + C110 2027-08-14/15 常青准备入口」，保住 `/en/comiket-c109/` 等已积累的排名资产。

### 17.4 rush 页本地化真相深挖：不只是 6 条 FAQ，而是 7 个组件整页忽略 `locale`

在 k3-review 报告「en rush `<main>` 988 个 CJK 字、6 条中文 FAQ」的基础上，本轮静态逐组件核查把问题定位到了具体源码层：

1. **8 个 Rush 子组件里 7 个接收了 `locale` prop 却在函数体里 0 次使用**（唯一真正按 `locale` 分支的只有 `RushScenarios.tsx`）：`RushHero`、`RushTimeline`、`RushCapacity`、`RushPriceTable`、`RushFaq`、`RushCtaForm`、`RushFloating`。其中 `RushHero.tsx` 的 `<h1>`、eyebrow、lead、trust 列表、按钮文字全部硬编码繁中粤语，导致 **`/en/services/rush-printing-delivery/` 与 `/ja/services/rush-printing-delivery/` 的线上 `<h1>` 都是中文粤语句「即日印刷・即日急件 — 今晚 6 點前落單，聽日中午 12 點前到」**（en `<title>` 与 ja `<title>` 反而是英/日文）。
2. **架构边界已查清（好消息）**：`RushHero.tsx` 是独立组件，只被 `rush-printing-delivery/page.tsx` import；首页同名句来自另一个文件 `src/components/home/HeroBanner.tsx:31` 的轮播 slide。**后续若 K3 单独批准修 en/ja 的 `RushHero`，不会波及首页 Hero 或首页 H1。**
3. **WA 预填病句与埋点语种污染**：`rush-data.ts:3` 的 `RUSH.whatsapp` 是硬编码 `https://wa.me/8619880851334?text=...`，解码为 **`我想詢即日印刷`**（漏「諮」字病句、0 维度、en/ja 页也发中文，且用裸 `<Link href>` 绕过了 `getWhatsAppLinkProps` 统一询盘落库埋点）；`RushHero/RushCtaForm/RushFloating/RushPriceTable` 中共有 **10 处硬编码 `data-locale="zh-hk"`**，使 en/ja 页按钮和表单提交事件的语种全部被记成 `zh-hk`。
4. **底部相关链接块硬编码 `/zh-hk/`**：`rush page.tsx` L189–201 的「最後更新：2026 年 11 月 21 日 · …相關服務」整段在三语页都渲染繁中，5 条链接全指向 `/zh-hk/` 分类（en/ja 买家点相关链接被送回中文站，也是 en `<main>` 988 CJK 的组成部分）。
5. **门禁区隔（已同步进既有卡，未改其 status/next_check）**：
   - `TASK-20261230-RUSH-EN-JA-LOCALE-FAQ-I18N`（12-30 双 D7 门后）保持**只修 FAQ 同源**（`getRushFaqs(locale)` 同时喂 `RushFaq` 与 FAQPage JSON-LD，消除 en/ja schema 中文与可见不一致），不混入其他变量。
   - `TASK-20270106-RUSH-EN-RESIDUAL-BODY-I18N`（FAQ 上线满 7 天后）已把上述 6 个非 FAQ 组件、`data-locale`、病句 WA、底部 `/zh-hk/` 链接块写入 `pre_execution_notes`；同时明确：**en/ja H1 本地化属于 H1 文案变更，不在该正文卡默许范围内，须 K3 另发独立单批批准；zh-hk H1 始终冻结**。另注意 `RushFaq` 手风琴展开 `maxHeight` 固定 240px（`RushFaq.tsx` `maxHeight: open === i ? 240 : 0` 配 CSS `overflow:hidden`），FAQ 本地化后若答案较长需检查小屏是否截断（记为执行时视觉检查点，未实测浏览器 DOM 高度前不下「已截断」结论）。

### 17.5 其他只记录、现在不改的观察

- **PDP 短预填与完整预填并存**：`en/ja product/doujinshi-printing/` 页首条 WA 链接是 `pdp-quote-only` 快速入口，预填只有 `Product/Quantity/SKU`（2 维），而页内另一条主报价计算器 WA 预填有 5 维（含 Category/Delivery location/Expected date/Artwork status）。不是 bug，但快速入口少带 3 个字段意味着客服要多问一轮目的地/交期/稿件；列作 D7 后转化效率候选优化点，本轮不动。
- **HOLD 页 `removable-stickers` H1**：zh-hk 该页 H1 为长宣传句，主词「可移貼紙」靠后；属当前 T1/HOLD 保护资产，冻结不动，仅登记。
- **red-packets 三语 H1 含「11月前就位」**：12-24 已属过季话术；但 ja red-packets GSC 页行 CTR 达 -1.00%（{rp_ja[0]} 点击 / -1 曝光），非紧急，留待 D7 后或 K3 季节真值批准时单变量处理。

### 17.6 竞品 RFQ 决策结构补充对标（只借结构，不抄承诺）

本轮公开对标检索包装 RFQ 页面，得到三点可直接用于 D7 后 G2 `food-boxes`／询价预填增强的结构启发（均在 `write_scope` 之外，本轮不改页）：

| 对标公开样本 | 看到的报价信息结构 | 我方可借用的结构（用我方真值） | 明确不抄的部分 |
|---|---|---|---|
| Hengming Packaging（hengmingpackaging.com） | 询价表单字段极贴合 WhatsApp/邮件线下报价：Box Type、Material、Paper Weight/Thickness、L×W×H+Unit、Printing Colors、Quantity、Destination Country、Finishing，外加 `Need sample` / `Need insert` / `Artwork ready` / `Need design support` 勾选项，并提示「提交后通过 WhatsApp 或 email 发设计稿」 | 我方 G2 包装/纸箱类报价资料清单可按「盒型→尺寸含单位→材质/克重→印刷色数→数量→目的地→工艺→是否需要打样/内衬/设计协助→稿件状态」组织成可勾选的 WhatsApp 预填字段 | 对方交期承诺、客户数与价格锚点一律不搬 |
| Custom Packaging Lane（custompackaginglane.com/short-run-packaging/） | 明确区分「批量规划参考单价」与「小批量 100 件实际单价」，分开解释 MOQ 与单价关系 | 我们报价构成说明应把「大量档单价锚点」与「小批量起印实际报价（含开机/刀模分摊）」拆开写清，避免搜索用户拿 HK$0.xx 锚点质疑小单报价 | 不抄 `$0.xx` 数字与交期天数 |
| Muge / ZHY Packing（公开 RFQ 清单页） | 要求 product size、weight、box style、quantity range、material、finish、insert、target market、artwork status，并建议报价拆分 material/tooling/printing/packing 细项 | 客服报价单模板可在 WhatsApp 报价中把「印刷/纸张、刀模或版费（如有）、后工、包装运输」拆项列出，提升 B2B 专业感与 GEO 可引用性 | 不抄「Trusted by N+」类未核实数字 |

### 17.7 队列与契约同步结果、给 K3 的三项一句话拍板

- **队列对账**：`.hermes/logs/strategy-task-queue.json` 现为 **94 卡**（原 90 卡 + 新增 4 张）；`READY` 状态数仍 **5**，且这 5 张的 `approval_gate_satisfied` **全部为 false**（车道的 daily 内联 C 依然消费不到任何卡，不会撞破 D7）。品牌门童 `brand-guard.js` 扫描该 JSON **0 命中**。深比较断言确认除本节点名卡（4 新卡 + 1 张过期 C109 合并关闭 + 2 张既有 rush i18n 卡仅追加 evidence/pre_execution_notes）外，其余卡逐字节不变。
- **共享契约**：`.hermes/cron-prompts/lane-results-bus-contract.md` 已新增「主链路询盘入口真值审计后的队列同步与车道禁改护栏」，明令车道在冻结期不得顺手改全局 WA 组件 `productName`、`RushCtaForm.tsx` 或 C109 临期页面，也不得向生产表单 API 自发测试 POST。
- **另提请 K3 留意的存量陈旧卡（本轮未改其状态）**：`P0-20261208-RUSH-TRUTH` 仍为 `WAITING_K3`（`next_check=2026-12-15` 已过期），建议 K3 下次复盘时一并确认关闭或改写，避免旧口径误导。

**请 K3 一句话拍板的 3 件事（回复对应编号或名称即可）**：
1. **「批准 WA 预填标签清理」**（推荐立即豁免）：仅改 5 个共享组件 7 处泛用 WA 调用的伪 `productName`（保留 `source`），客户可见文字与 title/meta/H1 零变化，立即消除全站「Site Header WhatsApp CTA」询盘首句污染与 `hasContext` 归因污染。host 在车道空窗单批执行，攒批 push 不单独触发构建。
2. **「批准 rush 表单断链修复」**（推荐立即豁免）：仅改 `RushCtaForm.tsx` 单文件提交逻辑（对齐 `QuoteForm` 的 Supabase + 邮件通知 + 带全资料 WA 兜底），零可见文案变化。另请 K3 顺手在 CF Pages 后台确认 `RESEND_API_KEY` 与 `RESEND_NOTIFY_TO` 已配置（主 `/quote/`、`/contact/` 表单邮件通知依赖此 key）。
3. **C109 临期二选一**：回 **「C109 路径 A」**（豁免 D7 加三语临期可行性说明块 + 人读品名 WA 预填，记 confounder）或 **「C109 路径 B」**（页面不动，只出客服 SOP，页面交给 2027-01-04 会后常青卡）。
（若三项都暂不豁免，全部已排为 `SCHEDULED` 门禁卡，队列与车道会严格在 D7 后按顺序门执行，不会自行偷跑。）

### 17.8 本轮验证与交付索引

- 审计器自检：`python scripts/inquiry-entry-audit.py --selftest` → **15/15 PASS**；缓存复算 `--run`（42/42 命中本地 HTML 缓存、0 重抓）exit 0，结果与首轮 live `--refresh` 一致。
- 队列一致性：Python 脚本逐卡深比较断言（非目标卡 0 变化、两张 rush i18n 卡仅 `evidence`/`pre_execution_notes` 追加）通过；`READY` 计数断言 = 5；`node` 调 `scripts/guards/brand-guard.js` 扫队列 JSON 命中 **0**。
- `src/` 改动 **0**、staged 仅本轮目标非 src 文件、不单独 push。

**数据来源**：GSC page 28d 导出 `docs/assets/2026-12-24/gsc-page-28d.csv`（上游 CSV 首列表头为「热门查询」但值是页面 URL）；42 个 URL 线上 SSR HTML 只读 GET（2026-12-24 19:48:10–19:49:45 Asia/Shanghai，`ZP-TruthAudit/1.0` UA，0 表单 POST）；源码文件 `src/lib/whatsapp.ts`、`src/components/quote/QuoteForm.tsx`、`src/components/services/Rush*.tsx`、`src/components/services/rush-data.ts`、`src/app/api/quote/route.ts`、`src/app/api/quote-notify/route.ts`、`src/app/[locale]/services/rush-printing-delivery/page.tsx`、7 处 WA 调用组件；コミケット官方页 FetchURL（`https://www.comiket.co.jp/info-a/C109/C109Info.html`，Last updated Dec. 4, 2026）；竞品公开站点检索样本（hengmingpackaging.com、custompackaginglane.com、Muge/ZHY 公开 RFQ 页，仅作结构参考）。CTA 点击数不等于询盘或订单；合格询盘、订单与线下收款仍在站外人工链路，无台账处保持 `UNKNOWN`。

---

## 十八、执行后补记（2026-12-24 20:54）：三语技术地基 117 页实测、zh Blog 英文 meta 运行时根因与钱词多 URL 分流全量地图

> **本轮边界**：继续严守 D7 冻结——未收到 K3 对 §十七 三项修复的豁免原话，因此 **`src/` 改动仍为 0、不单独 push、不触发 Cloudflare 构建、不向生产提交任何测试表单**。本轮全部产出为只读测量工具、线上实测证据、门禁后任务卡与车道契约护栏。数据校准日期：2026-12-24。

### 18.1 新增可复用递归能力：`seo-foundation-audit.py`（自检 15/15，带双缓存可秒级复跑）

本轮新增 `scripts/seo-foundation-audit.py`（注意命名刻意避开 `.gitignore` 的 `audit-*.py` 一次性脚本规则，与 `inquiry-entry-audit.py` 一样可正式入库跟踪）：
- **模块 A（钱词路由与多 URL 分流）**：直接消费本地 `gsc-query-page-28d.csv`（请求窗 `2026-11-26..2026-12-23`，`actual_data_end=2026-12-22`），完全复用 `money-keyword-page-map.py` 已核实的口径（同 locale 页面行求和、按 `(-曝光, 位次升序)` 破平局）。交叉核对固定词表：zh126 中有行的 **125/125** 词、en213 中有行的 **106/106** 词，`main_page`／`impressions`／`clicks` 三项 **100% 逐词吻合**（交叉核对结果持久化在 `seo-foundation-summary.json`）。每个目标页附带复用 `cohort-exact-window-retest.py:compute_schedule` 算出的 `d7_eligible_after_no_exemption`（清洁窗口 D7 满 7 个 PT 日后按 lag2 推算的最早就绪日，默认基线 `2027-01-01`）。
- **模块 B（线上技术地基）**：抽取钱词曝光 Top 每语 30 个落地 URL 并集、首页与前期 42 页审计样本，共 **117 个唯一 URL**（全部 HTTP 200），用属性解析器（大小写不敏感、正确区分 `rel=alternate` 与带 `hrefLang` 的 `rel=manifest`）审计 canonical、hreflang 全套互链/回链/目标状态/目标 canonical、`<main>` 内链真实 HTTP 状态（不自动跟随重定向，记录 301/308 的 `Location`）、JSON-LD（FAQ 问题与答案可见性、Product 币种与评分、实体电话与地址）、meta 语种与 title 品牌分层。HTML 缓存与链接状态缓存分离，正式复算全命中缓存仅约 2 秒。

### 18.2 先报硬底盘：技术地基大面积是健康的（避免把健康项当病灶乱改）

| 检查项 | 117 个高流量页实测结果 | 结论 |
|---|---|---|
| HTTP 可用性 | **117/117 HTTP 200**，non-200 种子页 0 | 通过 |
| 自引用 canonical | **117/117** 与自身 URL 一致（0 错配） | 通过 |
| title 品牌分层（zh 不带 ZprintPro、en/ja 不带繁中品牌名） | **0 违规页**（117 页全过） | 通过 |
| hreflang 目标非 200／重定向目标／非 canonical 目标／缺双向回链 | **全部 0 页**（分别检查 243 个唯一 hreflang 目标 URL） | 通过 |
| `<main>` 内链真实 404/410 | **0 个真实死链目标**（覆盖 412 个排除 `/cdn-cgi/` 后的唯一内链目标） | 通过 |
| FAQPage JSON-LD 问题与答案是否在 `<main>` 可见文本中 | 117 页中带 FAQ schema 的页面**问题缺失 0、答案缺失 0**（0 页不一致） | 通过 |
| Product schema 虚假/未核验 `aggregateRating` | **0 页** | 通过（符合数据诚信） |
| JSON-LD 实体电话与地址 | 非白名单电话页 **0**；`Organization`/`LocalBusiness` 的地址 locality 全部只有 `Shenzhen` / region `Guangdong`（无遗留香港观塘地址） | 通过 |

> **审计自纠错记录**：① 初版内链扫描曾报 1 个 404 `https://zprintpro.com/cdn-cgi/l/email-protection`——那是 Cloudflare 邮箱混淆链接去掉 `#` 哈希后的伪路径（真实浏览器由 CF 脚本拦截唤起邮件），排除 `/cdn-cgi/` 后真实内链 404 归零，并补了自检断言；② 初版「缺自语言 hreflang」报了 27 页——核查实际标签发现 en 页用的是合法区域码 `en-US`/`en-GB`/`en-AU`（URL 均指向自身），改为前缀匹配后归零。自检数也从 12 扩充到 **15/15 PASS**。

### 18.3 本轮最大发现：zh-hk 有 25 篇 Blog 的 meta description 是英文，且门童审的根本不是线上那条

**1. 运行时被内联旧字典压制（Node `vm` 精确求值 + 13/13 线上逐字实抓双证）**
- 源头在 `src/app/[locale]/blog/[slug]/page.tsx`：
  - title 的优先序（L834）：`meta?.title?.[locale] || legacyPost?.title || ...`（`blog-posts.ts` 优先）；
  - **description 的优先序（L844）却是**：`legacyPost?.description || jsonEntry?.description || meta?.excerpt?.[locale] || ''`——`legacyPost`（`page.tsx` 内联 `posts` 常量）排第一，**只要它非空，就盖过 `blog-data/zh-hk.json` 里已写好的繁中 description 和 `blog-posts.ts` 的 excerpt**。
- **为什么一直没人发现**：反审门童 #20 只扫 `blog-data/*.json` 的 `description` 字段——对这批 URL，**门童审的字符串不是线上实际输出的字符串**；而且 `page.tsx` 顶部有 `@ts-nocheck`（L841 注释自承），`posts` 字面量内大量重复键在 TS 编译期也不报错（用 Node `vm` 按 JS 运行时求值：`posts['zh-hk']` 原始字面量重复写入很多，运行时只剩 **40 个唯一键**）。
- **波及面与流量代价**：运行时 40 个 zh-hk legacy 键中，**25 个 slug 的 `legacyPost.description` 是英文为主且与 JSON 中文 description 不同**。这 25 个 URL 的页级 GSC 28d 数据（全查询合计，非单查询）为 **3,283 曝光 / 34 点击，混合 CTR 仅 1.04%**。我们先做了 13 篇线上 SSR 实抓（5 篇 117 页审计内 + 8 篇额外补抓），13/13 与英文 legacy 串逐字相等；随后用新入库的一键验收器 `scripts/verify-blog-meta-shadow.mjs`（自检 5/5 PASS）对全部 27 个目标 URL 做线上全量实抓（`--online` 基线模式）：**27/27 HTTP 200、pre-fix `pass_count=0` / `fail_count=27`**——即 25 篇英文 meta 与 2 篇残迹 meta **全部 27 个在产出目标上得到线上确认**，不再只是抽样推定。卡 1 的 `online_verify` 已绑定部署后一键命令 `node scripts/verify-blog-meta-shadow.mjs --online --expect-fixed`（要求 `pass_count=27` 且 exit 0；卡 1 的 `online_verify` 字段本次仅这一处更新并做了断言）。

曝光 Top 12 受影响页面（精确词页对应：这些 URL 承接的 zh-hk 搜索流量直接看到英文 snippet）：

| Blog slug（URL 为 `/zh-hk/blog/<slug>/`） | 28d 点击 | 28d 曝光 | 页 CTR | 页均位 | 对应 JSON description 状态 |
|---|---:|---:|---:|---:|---|
| `poster-printing-guide` | 7 | 974 | 0.72% | 13.63 | 清洁可用 |
| `certificate-printing-guide` | 10 | 420 | 2.38% | 6.3 | 清洁可用 |
| `hong-kong-printing-guide` | 2 | 344 | 0.58% | 19.71 | 清洁可用 |
| `retail-shop-poster-printing-guide` | 0 | 260 | 0.0% | 35.64 | 清洁可用 |
| `sticker-guide` | 0 | 257 | 0.0% | 34.25 | 清洁可用 |
| `mtr-advertising-specs` | 12 | 250 | 4.8% | 8.3 | 清洁可用 |
| `cmyk-guide` | 2 | 198 | 1.01% | 10.4 | 清洁可用 |
| `paper-bag-printing-guide` | 0 | 182 | 0.0% | 39.85 | 清洁可用 |
| `sticker-design` | 0 | 120 | 0.0% | 23.11 | 清洁可用 |
| `restaurant-menu-printing-guide` | 1 | 106 | 0.94% | 14.65 | 清洁可用 |
| `paper-materials` | 0 | 83 | 0.0% | 16.39 | 清洁可用 |
| `wedding-red-packet-printing-guide` | 0 | 28 | 0.0% | 10.07 | **须先修/补 JSON 再切换** |

- 最典型对比：`certificate-printing-guide` 已排在 **pos 6.30**（首屏页一），但输出约 **480 字符长的英文 meta**（`2026 Certificate Printing 8000+ word guide...`）且含 ZprintPro 双品牌字样，在中文 SERP 中被严重截断且与中文标题不搭；`poster-printing-guide` 有 **974 曝光、均位 13.63、CTR 仅 0.72%**，而 `blog-data/zh-hk.json` 里其实早就写好了一段干净繁中 meta（`從A3海報到A0大型海報…`）被英文 legacy 挡住了。

**2. 为什么不能简单把 L844 一行改成 JSON 优先（关键排雷，已写进任务卡防呆）**
- 若一刀切把 `zh-hk` 全部改为 JSON 优先：① 会影响 `en`（6 处覆寫）/`ja`（23 处覆寫）及 `zh-hk` 另外 10 个中文 legacy 覆寫页（扩大到 64 个 URL 的 meta  churn）；② 更危险的是，历史「数字清洗」在 `blog-data` 的 JSON description 里留下了一批**病句残迹**（如把区间上限数字洗掉变成 `100-多個`／`1,000-多個`、把年限洗掉变成 `超過多年`）——目前有些是被英文 legacy 盖住才没露出来，盲目翻转优先级会把 `100-多年件 MOQ`、`超過多年` 直接推上 SERP。
- 本轮同时线上实抓确认：**已有 2 个未被 legacy 覆盖的 zh-hk 页 meta 正在线上暴露清洗残迹**：
  - `/zh-hk/blog/wedding-invitation-envelope-printing-guide/`：meta 含「**100-多個**小批量」；
  - `/zh-hk/blog/cosmetic-card-boxes-gang-run-japan/`：中文 meta 含「**型代不要** … **500-多個**」（日文词混入中文句 + 区间残迹）。
- ja 也有 1 个正在线上暴露的同类 meta：`/ja/blog/cosmetic-card-boxes-gang-run-japan/` 含「**500-多個**小〜大ロット」（注：同句的「型代不要・版代不要」是日文正常「制版费」用语，审计已明确标注不得误删；另 3 个 ja JSON 的 `100-多個` 目前被 legacy 日文盖住未上线，只记录防未来引爆）。

**3. 已登记门禁卡（全部 2027-01-01 检查点、`SCHEDULED`、`approval_gate_satisfied=false`）**
- `TASK-20270101-ZH-BLOG-META-LEGACY-SHADOW-TRUTH`（score 97）：`write_scope` 严格限 2 个文件——① `blog-data/zh-hk.json` **只改点名的 7 个 slug 的 `description`**（5 个被影子覆盖的非干净 JSON 补修干净 + 2 个线上暴露残迹修复，MOQ 未核实就写无具体数字描述，严禁编数字）；② `page.tsx` 的 `getPostData` 只加一个**窄条件**：`locale==='zh-hk'` 且 JSON description 通过清洁检查且 legacy 为英文主导时才用 `jsonEntry.description`，**其余所有情况（含 en/ja 全部）保持原表达式逐字不动**。`approval_gate` 特别写明：**`poster-printing-guide`（12-23 `00e4e6ec`）与 `certificate-printing-guide`（12-23 `469432d1`/`82d59a3c`）在 12-23 刚改过 `content`**（已用 `git show sha~1 vs sha` 逐键反序列化比对证实只有这两篇 content 被改），其清洁后测 PT 窗 `12-24..12-30` 的数据约在 **2027-01-01 才到齐**——若届时尚未完成其 content D7 读数，**本卡首發必须剔除这 2 个 slug**，严禁在 content D7 成熟当天叠加 meta 变量。
- `TASK-20270101-JA-BLOG-META-500DUO-ARTIFACT-FIX`（score 72）：只修 `blog-data/ja.json` 里那 1 个 slug 的 `description` 字段。

### 18.4 内链 301/308 与语种跳转：en/ja 读者点「报价」被送进中文报价页

在 `<main>` 内链状态检查中，0 个真实 404，但抓到 **5 个返回 301/308 的跳转目标**（均已实测其直跳目标返回 HTTP 200）：

| 内链目标原 URL | 状态与 Location | 引用它的页面数与代表来源 | 根因与后果 |
|---|---|---|---|
| `https://zprintpro.com/quote/` | **301 → `/zh-hk/quote/`** | 5 页（含 `/en/blog/comiket-printing-prep-guide/`、`/ja/blog/comiket-printing-prep-guide/`） | `getPostData` L809–812 只自动给 `href="/product/`、`href="/category/` 补 locale 前缀，**不补 `/quote/`** → en/ja 文章里的 `/quote/` 原样输出，英文/日文读者点报价后被 301 送到**中文报价页**，转化漏斗跨语断裂 |
| `https://zprintpro.com/about/` | **301 → `/zh-hk/about/`** | 2 页（zh 文章） | 同上机制，多跳一次且浪费爬虫内链权重 |
| `https://zprintpro.com/services/rush-printing-delivery/` | **301 → `/zh-hk/services/rush-printing-delivery/`** | 1 页（zh 儿童绘本文章） | 无 locale 前缀内链 301 |
| `https://zprintpro.com/zh-hk/product/mesh-banners/` | **308 → `/zh-hk/product/outdoor-vinyl-banners/`** | 1 页（`roll-up-banner-printing-guide`） | 产品旧 slug 残留（JSON 内原字面量为 `href="/product/mesh-banners/"`） |

- **已登记 `TASK-20270101-BLOG-INTERNAL-LINK-LOCALE-PREFIX-DIRECT`**：只改 `blog-data/{en,ja,zh-hk}.json` 中 **5 个点名 slug 的 `content` 里精确的 `href` 字面量**（每条 `old → new` 已逐一在 JSON `content` 中验证存在、新 URL 已实测 200），不改锚文本、不改 `title`/`description`；且已用脚本断言 **与上面 meta 卡的 25 个 slug 集合交集为 0**，两批互不污染。
- **轻量观察（只记录，不建急卡）**：
  - hreflang 语言标签写法分布：全站主流为 `zh-Hant-HK`（112 页），少数为 `zh-HK`（4 页）或 `zh-hk`（1 页，zh-hk C109）；`x-default` 指向 `zh-hk` 的有 114 页，而 C109 三页 `x-default` 指向了 `ja`（3 页）。Google 接受 `zh-HK` 与 `zh-hk` 作 BCP-47 标签，不构成索引阻断；C109 页又在 D7/临期卡保护内，故只记录待 C109 会后卡一并统一，不单独立项。
  - `/ja/guide/flyer-sizes-compared/` 链到 `/ja/guide/flyer-guide`（无尾斜杠）触发 308（`pillar-content.ts` L104 的 `canonical` 字段无尾斜杠，内链生成若直接复用 `canonical` 就会带出 308），仅记录供下次 pillar 链接生成器卫生批参考。
  - `<main>` 内跨 locale 正文链接共 4 页：其中 `en/ja services/rush-printing-delivery/` 底部那 5 条 `/zh-hk/category/` 链接已归入既有 `TASK-20270106-RUSH-EN-RESIDUAL-BODY-I18N` 卡；另 `/zh-hk/blog/restaurant-menu-printing-guide/` 正文有一条指向 `/en/services/catalog-printing-china/` 的跨语种链接（菜牌指南链到英文画册中国服务页，主题相关性弱，列观察）；`/en/blog/calendar-sizes-print-reference/` 链向一篇 zh-hk 月曆文（若未标语言提示读者会跳中文页，列观察）。

### 18.5 GSC 钱词「词 → 页」多 URL 分流与意图路由全景（955 个钱词 / 986 个语言桶）

口径重申：在 3,065 行 `query×page`（2,298 个唯一查询）中剔除含品牌名的导航查询并按钱词修饰词识别后，得到 **955 个钱词、986 个 `(query, url_locale)` 桶**。联合维度子集行不能相加冒充全站 property 总点击。各语言桶分布：

| URL locale | 钱词桶数 | 桶内曝光合计 | 桶内点击合计 | `PROTECT_COMMERCIAL_WINNER` | `ROUTE_FROM_BLOG_OR_FIX_INTENT` | `DIFFERENTIATE_MULTI_URL_INTENT` | `PROTECT_INFO_GUIDE_AND_GEO_BRIDGE` | 其余观察桶 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| zh-hk | 342 | 9672 | 18 | 20 | 21 | 25 | 1 | 275 |
| en | 406 | 1849 | 1 | 30 | 6 | 0 | 10 | 360 |
| ja | 238 | 1660 | 5 | 36 | 0 | 1 | 0 | 201 |

**（1）关键方法论自律：信息型查询排 Blog 是好事，不能硬改成卖货页**
宽钱词正则会匹配到 `best paper for calendar printing`（我们的 Blog 排在 **pos 2.09**）、`paper bag print file requirements`（Blog pos 15.14）这类词——用户搜规格/材质方法就是要看指南，Google 把 Blog 排在前面是**正确匹配**，硬把 Blog 改卖货或把流量强推到 PDP 反而违背搜索意图与 GEO 引用逻辑。因此审计器引入 `query_intent_subtype`：含规格/方法词的分到 `INFO_SPEC`，Blog 居首且 ≤30 位的标为 `PROTECT_INFO_GUIDE_AND_GEO_BRIDGE`（本轮共 **11 桶 / 138 曝光**），动作原则是**保护指南排名 + 保持答案块可引用性 + 正文自然内链承接**；行动类命名也从 `CONSOLIDATE_MULTI_URL_SPLIT` 改为 `DIFFERENTIATE_MULTI_URL_INTENT`（**严禁被理解成合并页面、noindex 或 301**）。

**（2）交易意图 Blog 居首（`ROUTE_FROM_BLOG_OR_FIX_INTENT`，imps≥10）共 27 桶：近首页 16 桶里 12 桶已在固定池，故不重复建卡**
- **近首页（top Blog pos ≤20）16 桶**：zh-hk 10、en 6、ja 0；其中 **12 桶的查询已在 351 固定词集内**（由 `priority-action-queue.json` 与 slot-audit 持续跟踪，避免双套任务互踩），**仅 4 桶为池外新增**（全部是 11–14 次曝光的小流量词）：
  - `急件`（zh-hk，14 曝光）：Blog `rush-printing-hk-guide` pos **9.11** vs rush 服务页 pos **32.0**；`特急印刷`（12 曝光）Blog pos **9.2**——两者属同一 rush 词簇，**已作为证据追加进既有 `TASK-20261230-RUSH-EXACT-QUERY-BRIDGE`**（`next_check=2027-01-01` 不变、`write_scope` 不扩），到期统一评估，不在 rush 服务页 D7 满窗前抢跑。
  - `燙金印刷`（14 曝光）：Blog `foil-stamping-3-applications-2026` pos 11.92 vs `foil-stickers` PDP pos 35.0（烫金工艺与烫金贴纸产品词义不完全等同）；`a3海報印刷`（11 曝光）：`poster-printing-guide` pos 13.88 vs posters 分类 pos 56.0——两者只列观察（见 `gsc-money-query-routing-map.csv`），**不建低信号新卡**。
- **双深位（top URL 位次 >20）的 11 桶**：按主战略既有规则（分流词至少一条主承接行 ≤20 才进 BRIDGE），双深位不急于做桥接改造，先走 DEPTH 内容厚度积累。

近首页 16 桶完整「词 → 实际 top 页 → 商业目标页」对应表：

| 查询词 | URL locale | 桶内曝光 | Google 当前主要给的页面（位次 / 桶内份额） | 对应商业承接页（同桶位次） | 队列归属 |
|---|---|---:|---|---|---|
| `學校印刷` | zh-hk | 111 | `/zh-hk/blog/campus-education-printing-pillar-guide/`（pos 14.12，份额 57.7%） | `/zh-hk/category/educational/`（pos 37.47） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `china catalog printing` | en | 96 | `/en/blog/catalog-printing-china-supplier-guide/`（pos 15.42，份额 84.4%） | `/en/product/catalog-printing/`（pos 26.93） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `食品包裝袋印刷` | zh-hk | 79 | `/zh-hk/blog/food-packaging-printing-guide/`（pos 11.96，份额 59.5%） | `/zh-hk/product/food-boxes/`（pos 43.91） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `catalog printing china` | en | 45 | `/en/blog/catalog-printing-china-supplier-guide/`（pos 16.32，份额 91.1%） | `/en/product/catalog-printing/`（pos 29.5） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `即日急件` | zh-hk | 45 | `/zh-hk/blog/rush-printing-hk-guide/`（pos 12.43，份额 51.1%） | `/zh-hk/services/rush-printing-delivery/`（pos 19.0） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `catalogue printing china` | en | 35 | `/en/blog/catalog-printing-china-supplier-guide/`（pos 17.14，份额 60.0%） | `/en/product/catalog-printing/`（pos 26.93） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `paper bag manufacturer faq` | en | 31 | `/en/blog/paper-bag-buying-guide/`（pos 17.03，份额 96.8%） | `（无商业页曝光）`（pos -） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `即日印刷` | zh-hk | 26 | `/zh-hk/blog/rush-printing-hk-guide/`（pos 10.61，份额 88.5%） | `（无商业页曝光）`（pos -） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `what affects paper bag price` | en | 15 | `/en/blog/paper-bag-buying-guide/`（pos 13.33，份额 100.0%） | `（无商业页曝光）`（pos -） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `證書印刷` | zh-hk | 15 | `/zh-hk/blog/certificate-printing-guide/`（pos 9.62，份额 86.7%） | `/zh-hk/product/certificates/`（pos 23.0） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `急件` | zh-hk | 14 | `/zh-hk/blog/rush-printing-hk-guide/`（pos 9.11，份额 64.3%） | `/zh-hk/services/rush-printing-delivery/`（pos 32.0） | **池外新增观察** |
| `燙金印刷` | zh-hk | 14 | `/zh-hk/blog/foil-stamping-3-applications-2026/`（pos 11.92，份额 85.7%） | `/zh-hk/product/foil-stickers/`（pos 35.0） | **池外新增观察** |
| `同人本印刷` | zh-hk | 12 | `/zh-hk/blog/doujin-circle-printing-guide/`（pos 2.5，份额 66.7%） | `/zh-hk/product/doujinshi-printing/`（pos 7.75） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |
| `特急印刷` | zh-hk | 12 | `/zh-hk/blog/rush-printing-hk-guide/`（pos 9.2，份额 41.7%） | `/zh-hk/product/doujinshi-printing/`（pos 25.6） | **池外新增观察** |
| `a3海報印刷` | zh-hk | 11 | `/zh-hk/blog/poster-printing-guide/`（pos 13.88，份额 72.7%） | `/zh-hk/category/posters/`（pos 56.0） | **池外新增观察** |
| `catalogs printing china` | en | 10 | `/en/blog/catalog-printing-china-supplier-guide/`（pos 19.17，份额 60.0%） | `/en/product/catalog-printing/`（pos 41.75） | 固定池内（既有 BRIDGE/OBSERVE 跟踪） |

**（3）多 URL 曝光分流（`DIFFERENTIATE_MULTI_URL_INTENT`）：zh 25 桶（5,394 曝光）、ja 1 桶（51 曝光）、en 0 桶**
曝光 Top 10（注意：多为**泛类目词同时试分类页与某规格 PDP**，或 Blog 与 PDP 各有匹配，属于 Google 意图测试与站内承接未分工叠加，不等于要合并页面）：

| 查询词 | locale | 桶内曝光 | Top1 URL（份额） | Top2 URL（份额） | 已在固定池 |
|---|---|---:|---|---|---|
| `月曆印刷` | zh-hk | 726 | `/zh-hk/product/custom-calendars/`（47.8%） | `/zh-hk/category/calendars/`（32.9%） | 是 |
| `海報印刷` | zh-hk | 469 | `/zh-hk/product/a2-posters/`（22.4%） | `/zh-hk/blog/poster-printing-guide/`（20.5%） | 是 |
| `包裝盒訂製` | zh-hk | 419 | `/zh-hk/category/packaging/`（53.7%） | `/zh-hk/product/food-boxes/`（21.5%） | 是 |
| `食品包裝印刷` | zh-hk | 416 | `/zh-hk/product/food-boxes/`（51.4%） | `/zh-hk/blog/food-packaging-printing-guide/`（37.5%） | 是 |
| `poster 印刷` | zh-hk | 333 | `/zh-hk/category/posters/`（23.1%） | `/zh-hk/product/a2-posters/`（22.5%） | 是 |
| `宣傳單張印刷` | zh-hk | 300 | `/zh-hk/category/flyers/`（51.0%） | `/zh-hk/product/a4-flyers/`（27.3%） | 是 |
| `貼紙印刷` | zh-hk | 278 | `/zh-hk/category/stickers/`（43.2%） | `/zh-hk/blog/sticker-guide/`（25.2%） | 是 |
| `月歷印刷` | zh-hk | 275 | `/zh-hk/category/calendars/`（41.4%） | `/zh-hk/product/custom-calendars/`（34.2%） | 否 |
| `印刷紙袋` | zh-hk | 262 | `/zh-hk/category/paper-bags/`（42.8%） | `/zh-hk/product/handle-bags/`（25.6%） | 是 |
| `食品包裝訂製` | zh-hk | 220 | `/zh-hk/product/food-boxes/`（54.1%） | `/zh-hk/category/packaging/`（31.8%） | 是 |

正确动作原则（写入 §十路线图原则，本輪不改頁）：① 坚决不合并、不 301、不 noindex；② 先看目标商业页自身的 `query×page` 行位次与 CTR（若 PDP 与分类一高一低且都 ≤30 才考虑意图分工，像 `包裝盒訂製` 是 packaging 分类拿 53.7% 而 food-boxes 拿 21.5%，本质是泛包装词对子类盒型的正常兴趣分布）；③ D7 后单变量只做「锚文本意图对称」——泛类目词内链锚指向分类 hub、具体规格/尺寸/材质词锚指向对应 PDP，观察同一 query 的主承接行是否集中上升。

**（4）跨 locale 曝光分流核查：0 个需要干预的案例**
20 个跨 locale 份额标记样本核查后，主要是两类正常/噪音现象：① **日文汉字词自然流向 ja 页**（如 `教材 印刷`：zh 桶仅 1 曝光、`/ja/` 侧拿 67 曝光；`教科書 印刷`：zh Blog 30 曝光 vs ja 侧 79 曝光——日语也用「教科書」汉字，Google 匹配日文页合理）；② 英文词在 zh URL 上的 1–4 曝光长尾（如 `china catalog printing` 在 en URL 拿 96 曝光、zh URL 仅 3 曝光）。**没有任何一例需要现在改 hreflang、加 301 或改 canonical**，避免了盲目按脚本判语言导致的误修。

### 18.6 队列与契约同步状态、当前全部待 K3 拍板项汇总

- **队列**：`.hermes/logs/strategy-task-queue.json` 现为 **97 卡**（94 + 本轮新增 3 张）；`READY` 仍为 **5** 且其 `approval_gate_satisfied` 全部 **false**。深比较断言确认除 3 张新增卡和 1 张 rush 桥卡仅 `evidence` 追加外，其余卡与 HEAD 逐字节一致；`brand-guard` 扫队列 **0 命中**。
- **共享契约**：`lane-results-bus-contract.md` 已写入本轮队列变更、禁改 `getPostData`/Blog `description` 护栏与「信息词不强推卖货页、多 URL 不合并」纪律。五车道即使到点运行也不会提前碰这些修复。
- **当前完整待 K3 拍板清单（按推荐顺序）**：
  1. **（立即可做，零可见文案变化）**「批准 WA 预填标签清理」：修 §十七 全站 WA 技术标签污染与 `hasContext` 归因污染（`TASK-WA-GENERIC-PREFILL-LABEL-LEAK`）。
  2. **（立即可做，零可见文案变化）**「批准 rush 表单断链修复」：修全站点击第一 rush 页内嵌表单 100% HTTP 400 丢单问题（`TASK-20261225-RUSH-FORM-API-CONTRACT-REPAIR`）；并请顺手在 CF Pages 后台确认 `RESEND_API_KEY` 与 `RESEND_NOTIFY_TO` 已配置（主 `/quote/`、`/contact/` 邮件通知依赖它）。
  3. **（二选一）** C109 临期处理：回「C109 路径 A」（豁免加临期可行性说明 + 人读品名 WA 预填）或「C109 路径 B」（不动页，只出客服 SOP）。
  4. **（默认已排期 2027-01-01，无需现在豁免，除非想提前批）** 本轮 3 张 D7 后卡：zh Blog 25 篇英文 meta 根因修复（注意其中 2 篇 content D7 隔离）、ja 1 篇 `500-多個` meta 修复、5 篇 Blog 内链 locale 直达修复。若不提前豁免，它们在 2027-01-01 门禁满足并经 K3/主控放行后自动进入可执行池，不会提前偷跑。

### 18.7 本轮验证与数据来源

- 自检与交叉验证：`python scripts/seo-foundation-audit.py --selftest` **15/15 PASS**；`--run` 正式跑（首轮 live 抓取 117 页 + 476 个唯一链接状态目标）与缓存复跑均 exit 0，固定词表交叉核对 `all_match=true`（zh 125/125、en 106/106）。
- 元数据根因复核：Node `vm` 对 `posts` 字面量运行时求值与 13 个线上 SSR `<meta name="description">` 逐字比对 13/13 一致；`git show` 反序列化前后 JSON 确认 12-23 仅 `poster-printing-guide` 与 `certificate-printing-guide` 两篇 `content` 被改（其余字段未改）。
- 内链与可达性：所有新内链目标 URL 均以独立 HTTP 请求验证直接返回 **200**；`clean_internal_url` 排除 `/cdn-cgi/` 有自检覆盖。
- 边界与诚信：全程未改 `src/`、未单独 push、未向任何表单 API 发 POST；CTA/曝光/点击不等于询盘或订单。

**数据来源**：GSC Search Analytics API `dimensions=query,page` 本地导出 `docs/assets/2026-12-24/gsc-query-page-28d.csv`（manifest 请求窗 2026-11-26…2026-12-23，`actual_data_end=2026-12-22`，SHA256 `99f464ea…`）与 `gsc-page-28d.csv`（页级 28d）；`fixed-zh126-keyword-page-map.csv`、`fixed-en213-keyword-page-map.csv`、`ja-protective-keyword-page-map.csv`；`priority-action-queue.json`；`scripts/cohort-exact-experiments.json` 与 `scripts/cohort-exact-window-retest.py`；117 个线上 SSR HTML 只读 GET 及 476 个内链/hreflang 目标的只读无重定向跟随状态查询（2026-12-24 20:38–20:46 Asia/Shanghai）；Node `vm` 对 `src/app/[locale]/blog/[slug]/page.tsx` 内联 `posts` 字面量求值；`src/data/blog-data/{zh-hk,en,ja}.json`、`src/data/blog-posts.ts`、`src/data/pillar-content.ts` 源码只读核对。产物文件：`docs/assets/2026-12-24/seo-foundation-summary.json`、`seo-foundation-page-audit.json`、`gsc-money-query-routing-map.csv`、`gsc-money-query-action-queue.csv`、`legacy-blog-meta-override-audit.json`。

---

## 十九、上线执行记录（2026-12-24 21:17）：K3 批准两项修复与 C109 路径 A 一次批量上线、生产验收全过

### 19.1 授权与执行边界（K3 2026-12-24 21:05 原话）

K3 原话明确批准：「批准 WA 预填标签清理 + rush 表单断链修复」，并授权 C109「顺带选一个路径 A 或 B 即可 按最优推荐优先顺序」。host 按推荐择 **路径 A**，三项合并为单一批次执行。全程遵守 `SESSION_LOCK.md` 声明与释放协议、精确 pathspec `git add`（未夹带他人 dirty 文件）、未动任何未批准页面/价格/MOQ/middleware/301/贺卡/checkout。

### 19.2 Git、推送与 Cloudflare 构建配额核算

- **代码 commit**：`8fef4bb23579f214e21f87805b022945a38a0ad5`（短 SHA `8fef4bb2`）`fix(conversion): clean WA prefill tech labels, repair rush form contract, add C109 pre-event notice`，共触及 **7 个 `src/` 文件**（5 个 WA 组件文件、`RushCtaForm.tsx`、C109 `page.tsx`）+ 审计脚本与队列锁文件。
- **一次批量推送**：使用唯一官方入口 `node scripts/safe-push.mjs origin_ssh`（推送前先经 10 分钟防撞门禁，门禁附带的线上 12 段 Blog 检查 PASS 324/324）。本次把本地此前积压的 8 个非 `src` commit 与本 commit 合为一次 push（远端从 `5d196719` 前进到 `8fef4bb2`），**只触发 1 次 Cloudflare Pages build**，避免为 8 个文档提交浪费构建配额。`push-events.jsonl` 记录推送时刻：`2026-12-24 21:10:37 +0800`。
- **构建生效确认**：无需依赖外部状态页——生产实时 HTML（`cf-cache-status=DYNAMIC`）在 **2026-12-24 21:13:24 Asia/Shanghai** 已返回新构建特征（C109 临期说明标记在位、首页 WA 标签链接消失），确认 CF 构建与部署成功。`safe-push` 推送同时自动落盘了 `.hermes/logs/push-events.jsonl`。

### 19.3 三项改动的线上生产探针验收（fail-closed 脚本 exit 0，all_pass=true）

证据文件：`docs/assets/2026-12-24/approved-fixes-live-verification.json`（逐页布尔断言）与 `docs/assets/2026-12-24/post-fix-verification/inquiry-entry-audit-summary.json`（42 页线上全量重抓汇总）。

| 验收对象 | 改前基线 | 上线后实测（生产） | 结论 |
|---|---|---|---|
| **42 页全页 WA 技术标签泄漏** | `wa_full_page_label_leak_page_count = 42`（42/42 页含 `Site Header WhatsApp CTA` 等标签） | **`0`**（0/42 页），泄漏标签字符串集合为 `[]` | PASS（42→0） |
| **WA / 邮箱白名单与归因 `source`** | 手机号全白名单；`source` 标签为 `header-top` 等 | WA 手机号 **100% 仍为 `8619880851334`**，邮箱无非白名单；`header-top`/`footer-mobile`/`hot-products`/`category-sidebar`/`footer` 归因 `source` 全部保留 | PASS |
| **清理后泛用 WA 预填原文（实抓解码）** | `你好，我想諮詢Site Header WhatsApp CTA的報價。` 等技术标签句 | zh：`你好，我想諮詢印刷的報價。\n來源：header-top`；en：`Hi, I'd like to inquire about printing services.\nSource: header-top`；ja：`…サイトより印刷のお見積もりをお願いいたします。…` | PASS（客户首句干净、内部 `hasContext` 不再误判） |
| **PDP 预填维度覆盖** | 首条均值 `4.444`、最丰富均值 `4.722` | **`4.444` / `4.722`（分毫未变）** | PASS（未误伤 PDP 真产品预填） |
| **Rush 表单逻辑与可见 DOM（3 个 rush URL）** | 旧代码 POST `/api/quote` 必 400；表单静态 SSR 标签 | 新代码走 `Supabase quotes`（10 列与 QuoteForm 参考集 100% 相等）+ `/api/quote-notify/` + WA 报价单全字段兜底；线上 3 页 `title/meta/canonical/H1/<main> 可见正文` 与改前**逐字 0 差异**，且 `<form id="quote-form">` SSR HTML **与改前逐字节相等** | PASS（零可见文案变化承诺兑现） |
| **C109 临期说明与 WA 预填（3 个 C109 URL）** | 首屏主打 24h 特急、无临期说明；WA 预填含 slug `doujinshi-printing` | `title`/`meta`/`canonical`/`H1` 与改前完全一致；从改后可见文本剔除新增说明句后与改前**逐字相等**（证明只有这一个新增可见项）；FAQ schema/可见 mm=0；`wa_raw_slug_prefill_page_urls = []`（slug 预填全站样本清零） | PASS |

C109 上线后客户实际将发送的 WA 预填（线上解码原文）：
- zh-hk：`你好，我想諮詢Comiket C109 同人誌印刷的報價。` / `請先確認：是否必須在 12 月 29 日開幕前送達指定地址？若會前到達不可行，可否接受展後交付或部分先行交付？` / `來源：comiket-c109`
- en：`Hi, I'd like to inquire about Comiket C109 Doujinshi Printing services.` / `Please confirm: is delivery to a specific address required before the Dec 29 opening, and would post-event or partial first delivery be acceptable if pre-event arrival is not feasible?`

### 19.4 诚实边界、D7 confounder 登记与后续跟进

1. **Rush 表单端到端投递与邮件落箱闭环（2026-12-25 09:46 已闭环）**：host 脚本始终未向生产发假 POST（不污染 `quotes` 表与客服邮箱）。**K3 于 2026-12-25 09:46 一手确认已在生产邮箱收到数封测试邮件，邮件落箱链路确认畅通（`RESEND_API_KEY` 配置生效）**，此前「请 K3 后台确认邮件 key」的开放待办正式关闭，无需再做邮件测试。队列卡 `TASK-20261225-RUSH-FORM-API-CONTRACT-REPAIR` 的 `result`/`evidence` 已同步该事实。
2. **C109 窗口重算（confounder）**：三语 C109 页在 12-24 被新增可见临期说明，清洁后测 PT 窗口按次一完整 PT 日起算为 **`2026-12-25` 至 `2026-12-31`**（7 个完整 PT 日），lag2 数据最早约 **`2027-01-02`** 到齐；C109 不在 10 个 `cohort-exact-experiments.json` 注册实验内，不影响其他实验的 2027-01-01 复测计划。`TASK-20270104-C109-POSTEVENT-EVERGREEN-HANDOFF`（2027-01-04 只读盘点 C110 常青过渡）照旧。
3. **队列与车道状态**：上述 3 张卡均已转为 **`DONE_DEPLOYED`**（终态，车道不得重做或回滚）。`strategy-task-queue.json` 总卡数仍为 **97**，`READY` 仍为 **5**（`approval_gate_satisfied` 全 false）。共享契约 `lane-results-bus-contract.md` 已写入部署对账块。【**2026-12-25 晨更新**：队列已增至 **100** 卡、`READY` 变为 **6**——唯一 `READY` 且 `approval_gate_satisfied=true` 的是已由 host 预放行、限 `2026-12-26` 起执行的 calendar AEO 卡；其余 5 张旧 `READY` 卡仍 `approval_gate_satisfied=false`，详见 §二十。】
4. **尚未处理、继续守门的既有项**：rush 页 `RUSH.whatsapp` 病句 `我想詢即日印刷`、非 FAQ 组件中文与 en/ja H1 本地化仍严格等 `TASK-20270106-RUSH-EN-RESIDUAL-BODY-I18N` 及 FAQ 12-30 门；zh Blog 25 篇英文 meta 根因卡与 Blog 内链直达卡仍排 **2027-01-01** 门禁（含 content D7 隔离）；12-25（周五）19:23 weekly-meta 自然轮继续按契约预检口径执行。

### 19.5 本轮上线验证汇总

- 本地：`npx tsc --noEmit` 通过；`inquiry-entry-audit.py --selftest` **16/16**（新增 Rush 新通道契约正反对照测试）；`seo-foundation-audit.py --selftest` **15/15**；`verify-blog-meta-shadow.mjs --selftest` **5/5**；`node scripts/check-encoding.js` staged 全 UTF-8 LF；pre-commit 全量反审门童 **0 red**。
- 线上：12 页基线逐字对账 + 3 页 C109 专项断言 + 3 页 rush 表单 DOM 逐字节比对 + 42 页全量 WA 重抓，全部 `all_pass=true`、脚本 exit 0。

**数据来源**：`push-events.jsonl`（`safe-push.mjs` 实际推送记录）、git commit `8fef4bb2`、生产实时 SSR HTML（2026-12-24 21:13:24 起至 21:17 实抓，`cf-cache-status=DYNAMIC`，带 `?cb=` 穿透缓存参数，UA `ZP-TruthAudit/1.0`）、改前基线快照（`SESSION_LOCK` 下 2026-12-24 21:08 前后实抓 12 页并比对）、`docs/assets/2026-12-24/approved-fixes-live-verification.json`、`docs/assets/2026-12-24/post-fix-verification/inquiry-entry-audit-summary.json`。
---

## 二十、晨间执行与递归飞轮护栏补记（2026-12-25）：邮件闭环、K3.2 标准思考核验、词页真值纠偏与下周门禁排程

> 本节是 12-25 晨间非 `src` 巡检与战略推演的落盘记录。核心边界：**本轮 `src/` 零改动、未单独 push**（不浪费 CF 月度构建配额）；所有新增/修订卡默认 `SCHEDULED` + `approval_gate_satisfied=false`，唯 12-26 单篇 Blog AEO 卡由 host 完成合规预放行并锁死执行日期下限。

### 20.1 主链路八环节最新真值与 PM 视角瓶颈判断

K3 已确认：**邮件落箱链路通了（已收到数封测试邮件），后续不再做发信测试。** 至此主链路「搜索／AI 推荐 → 落地页 → 规格与预期管理 → WhatsApp／邮件／报价表单 → 合格询盘 → 人工报价 → 人工确认订单 → 线下收款」的技术入口侧已全部打通：

| 链路环节 | 当前已验证事实 | 剩余瓶颈与负责人 |
|---|---|---|
| 1. 搜索／AI 推荐 | 12-22 `actual_data_end` 下 property 28d 547 点击 / 40,964 展示 / CTR 1.34%；rush 页与 C109 为非首页点击头部页 | 核心带钱大词仍在深位（T4 占比高）；GEO 官方 Generative AI 报告未导出，写 `NO_COMPARABLE_GEO_BASELINE` |
| 2. 落地页 | 117 个高流量承接页技术地基审计全绿（hreflang/canonical/JSON-LD/内链 404/电话地址 0 缺陷） | 钱词多 URL 分流靠「区分意图锚文本」理顺，不合并、不 noindex |
| 3. 规格与预期管理 | C109 临期会前说明已上线（窗口 `12-25..12-31 PT`）；rush i18n FAQ 门控 12-30 | rush 页 `RUSH.whatsapp` 病句 `我想詢即日印刷`、非 FAQ 中文残留与 en/ja 中文 H1 仍严格等 12-30 FAQ 门 → 2027-01-06 正文门（H1 另须 K3 单批批准） |
| 4. WhatsApp／邮件／报价表单 | ① 42 页 WA 技术标签泄漏 **42/42 → 0/42**，手机号仍 100% `8619880851334`，预填归因维度不变；② rush 表单由 100% HTTP 400 修复为 Supabase `quotes` + `/api/quote-notify/` + 全资料 WA 兜底，线上 `<form>` SSR 0 差异；③ **邮件落箱经 K3 一手确认畅通** | 询盘转化链路技术侧已清障；不再发测试 POST。后续看真实自然询盘质量 |
| 5–8. 合格询盘 → 人工报价 → 确认订单 → 线下收款 | 客户报价格式走 WA/邮件/表单带全规格数量交期；支付 checkout/cart/Airwallex 不作成交口径 | 合格询盘数、人工报价时长、订单额与线下收款台账仍无结构化机器表 → 主战略 KPI 报告继续写 `UNKNOWN/待人工台账`，不用 GSC 点击冒充询盘或成交 |

**PM 结论**：昨晚三项修复属于「漏单/污染询盘止血」，它们的价值通过**下一笔真实询盘的首句干净度、字段完整度与报价效率**体现，而不是 GSC 排名或 CTR 的直接跳升。评价昨晚三项效果最早也要等 GSC `actual_data_end >= 2026-12-25`（约 `2026-12-28` 之后），且 C109 清洁后测窗口须满 7 个完整 PT 日（`12-25..12-31`，最早约 `2027-01-02` 数据到齐）。**严禁用今天或今晚抓到的 GSC 去评判昨晚 21:13 才上线的改动。**

### 20.2 五车道触发与 K3.2 Flash「标准思考」配置核验（无需改调度库）

- **模型与思考档位事实**：DSH `desktop/cordis.patch.yml` L34–37 对 `k3d2-flash` 定义的 `reasoningEfforts` 仅有 `low`、`high`、`max` 三档（**不存在 `medium`**）；L94–99 `agent-default-model` 为 `provider=kimi-coding`、`model=k3d2-flash`、`reasoningEffort=low`。12-24 模型切换审计文件明确记载 **`reasoningEffort=low` 即 K3 拍板的「K3.2 Flash 标准思考」**，且 12-24 三轮自然运行（12:05 k3-review、18:07 watchdog、18:17 daily）的 `request/header` 均实测为 `kimi-coding/k3d2-flash/low` 并全部 `VERIFIED_PASS`。结论：**K3 要求的「K3.2 flash 标准思考」已经在五车道生效**，host 未改动 `schedule.json` 存储，Windows `\ZP-*` 五条任务继续保持 `Disabled` 防双跑。
- **夜间运行与调度 SSoT**：12-24 18:17 daily 合法 `NO_OP` 收尾后夜间无车道运行，`lane.lock` 不存在，`src/` 干净。`schedule.json`（`C:\Users\Administrator\.dsh\storages\schedule.json`）5 个 `status=active` 的 rrule 下次触发时刻（Asia/Shanghai）：
  - 今日 **12:05** `ZP-k3-review`、**18:07** `ZP-cron-watchdog`、**18:17** `ZP-daily-content`、**19:23** `ZP-weekly-meta`（周五 rrule，自切 K3.2 后的首次自然周复盘轮，内联 prompt 要求跑 `strategy-feedback.py --period weekly`、不跑 monthly——今天 12-25 是 12 月第 4 个周五）；
  - 明日 **20:17** `ZP-blog-deepfix`（周六 rrule）。

### 20.3 今晚 19:23 weekly-meta 预检结果与 GSC 供给口径

1. **运行环境实测**：车道 Python（`C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe`）`googleapiclient` 正常；用 `.env` 与 `C:\Users\Administrator\gsc-key.json` service account 走本地代理 `127.0.0.1:7890` 实测 GSC API 成功（`query,page` 拉 12-23 单日返回 470 行）。附带发现：车道 Python 的 GA4 Data API 客户端因 `aiohttp` 版本缺 `ClientResponse` 无法 import，但今晚必跑的 `strategy-feedback.py` 纯标准库不调用 GA4，故**非阻断项**，host 未做 pip 环境变更。
2. **GSC 最新可用日期实测（`--dimensions date --end 2026-12-24`）**：
   - `2026-12-20`：27 点击 / 1,576 展示 / CTR 1.71% / 位次 20.61
   - `2026-12-21`：21 / 1,742 / 1.21% / 20.07
   - `2026-12-22`：21 / 1,835 / 1.14% / 20.42
   - **`2026-12-23`：11 / 1,661 / 0.66% / 20.96（当前 `actual_data_end`）**；`12-24` 请求 1 天返回 0 行（尚未发布，属正常 GSC 延迟，不是断供）。
   - 19:23 抓包 `requested_window` 预计 `2026-11-27..2026-12-24`，`actual_data_end` 届时可能为 `12-23` 或推进到 `12-24`，报告必须读 bundle manifest 真值。
3. **固定词表与行动队列生成器预检**：
   - `money-keyword-page-map.py --selftest` **16/16 PASS**（原 14 项 + 新增 2 项 `/guide/` 目标归一化测试），用 `--current 12-24 --previous 12-23 --out .hermes/tmp/...` 隔离完整跑通 exit 0、9 份产物齐全。
   - 已把**严格四步链与顺序原因**写入共享契约：`gsc-three-dimension-bundle.py` → `gsc-query-page-daily.py` → `money-keyword-page-map.py` → `build-priority-action-queue.py`。原因是 `money-keyword-page-map.py` 只*读* `gsc-query-page-manifest.json` 不产它，而 `build-priority-action-queue.py` 强校验该 manifest 的 `csv_sha256` 与磁盘 CSV 一致、且要求 `query-page-analysis-summary.json` 已生成并同窗口。12-24 实际跑通顺序（bundle 12:06:37 → qp-daily 12:07:00）三者 `query×page` SHA 完全一致（`99f464ea…`）。
   - 其余护栏：`strategy-feedback.py` 不加 `--write-queue` 仍写 `learning-candidates.jsonl` 与 `periodic-review-weekly-2026-12-25.md`（先知不判篡改）；P2-5 指纹 dry-run 已是最新 `ZP-OC-2612` no-op；GEO 无官方导出写 `NO_COMPARABLE_GEO_BASELINE`；weekly 最多出 1 个 CTR 提案且不自我批准、不改 title/meta。

### 20.4 三语词→页精确关系复核：字段语义陷阱、308 归一化与 BRIDGE/CTR 取舍

#### （1）字段语义澄清（直接影响「这个词到底改哪个页面」）

`priority-action-queue.json` 中：
- `target_url` = `recommended_primary_page`（规则推荐的目标承接页，部分来自 `EXACT_RECOMMENDATIONS` 硬映射）；
- `main_page_position`（脚本内 `main_position`）与 `main_page_impressions` 属于 **`observed_main_page`（GSC 28d 内该词曝光最高的实际页面）**，**不是 `target_url` 自身的位次**！

这意味着只读 `target_url` + `main_page_position` 会误判「PDP 已经在 15.42 位」。下面用 `gsc-query-page-28d.csv`（12-24 档，SHA `99f464ea…`）逐行还原真实词页对应：

| 查询词（locale） | 28d 词总曝光/点击 | 实测 URL 曝光与自身排名（按曝光降序前 4） | 真实问题诊断与正确承接策略 |
|---|---|---|---|
| `china catalog printing`（en） | 99 imp / 0 clk（跨页加权 pos 17.22） | Blog `catalog-printing-china-supplier-guide`：**81 imp @ 15.42**；PDP `catalog-printing`：15 imp @ **26.93**；zh 服务页 3 imp @ 40.33 | `pqa.target_url` 是 PDP，但 15.42 是 **Blog** 的位次。BRIDGE 正解 = **保留 Blog 排名，在 Blog 补指向 PDP 的规格报价桥**（与 `TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION` 选项①一致），已把原始数据补进该卡 `evidence` |
| `catalog printing china`（en） | 45 imp / 0 clk | Blog：41 imp @ 16.32；PDP：4 imp @ 29.50 | 同上，Blog 主导。另两变体 `catalogue printing china`（35 imp：Blog 21 @ 17.14 / PDP 14 @ 26.93）、`catalogs printing china`（10 imp）同属一簇，统一归入上述一张 catalog 卡，不重复建卡 |
| `食品包裝袋印刷`（zh-hk） | 79 imp / 0 clk | Blog `food-packaging-printing-guide`：**47 imp @ 11.96**；food-boxes PDP：32 imp @ **43.91** | `pqa.target_url` 给了规则推断的 `/zh-hk/category/packaging/`（既不是实测 Blog 也不是 PDP）——已补证据说明不得据此改 packaging 类目页；正解是把 Blog 流量桥到 food-boxes PDP（守既有 G2 顺序门） |
| `食品印刷`（zh-hk，pqa 标 CTR） | 204 imp / 0 clk | food-boxes PDP：109 imp @ **16.91**；Blog `food-packaging-printing-guide`：80 imp @ **8.68（首页）** | Blog 已在首页，**保护 Blog 现有 title/正文排名**，主变量放在 food-boxes PDP 的规格/比价与询价吸引力上；PDP 属 `EXP-1223-FOODBOX-TRUTH-PDP`（S=12-24，满 7 个完整 PT 日 `12-24..12-30`，最早满窗约 2027-01-01），`TASK-20261229-FOOD-PACKAGING-G2-BRIDGE` 门控不变 |
| `戶外貼紙`（zh-hk，BRIDGE） | 446 imp / 0 clk（跨页加权 39.89） | `waterproof-stickers` PDP：151 imp @ **18.29**；`removable-stickers` PDP：132 imp @ **31.31**；category/stickers：66 imp @ 60.85；outdoor-posters：65 imp @ 75.31 | 跨页均值 39.89 被 removable（另一类产品）、深位类目与海报页拖低，但 waterproof PDP 自身已在 **18.29**。不能按跨页均值重写 PDP title，而是做**防水 vs 可移的材质/使用边界区分与错配锚桥** |
| `防水貼紙`（zh-hk，BRIDGE） | 18 imp / 0 clk | `waterproof-stickers` PDP：8 imp @ **15.88**（实测主承接即目标 PDP）；category/stickers：5 imp @ 40.20 | 与上词同目标 PDP，聚成同一页单变量候选，不开第二张重复卡 |
| `doujinshi printing`（en，BRIDGE） | 67 imp / 0 clk | `doujinshi-printing` PDP：**58 imp（86.6%）@ 12.83**；category/japan-doujin：9 imp @ 33.89 | 单一主承接 PDP 干净，无 Blog 抢词。按 MANUAL 口径「优先内链锚与规格相关性，不先改 title」，已建 1 张 `2027-01-01` 门禁卡 |
| `adhesive posters`（en，CTR） | 63 imp / 0 clk | `adhesive-posters` PDP：**63 imp（100%）@ 11.89** | 极干净单承接词，但已被 `TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION` 选项②覆盖（catalog 实验胜后复用规格模块），不另建卡；已补 `evidence` 并修正该卡原 gate「5 个有效日」算术低估（catalog `S=12-22`，清洁 7 日为 `12-22..12-28`，12-31 须以 `cohort-exact-window-retest.py` exit 0 为准） |
| `膠片餐牌` / `膠卡餐牌`（zh-hk，CTR） | 58 imp / 21 imp | 分散于 `pvc-menus`、`laminated-menus`、`menu-buying-guide` 与 category/menus（各 11–15 位） | 三页意图交叉但单簇曝光仅几十次，暂不建独立卡，留 351 池观察，避免低曝光多页互改 |
| `2027 利是封`（zh-hk，BRIDGE） | 17 imp / 0 clk | `cny-2027-red-packet-printing-guide` 17 imp @ **11.82** | 季节指南单一承接但曝光仅 17，守季节窗口观察，不为其破例改 title |

#### （2）纸袋克重词与 `/guide/` 308 路由的源头修复

- **线上实测**：`/en/blog/eco-paper-bag-gsm/` 返回 **308 → `/en/guide/eco-paper-bag-gsm/`**，目标 URL 200 且 canonical 自指。原因是 2026-11-28 K3 拍板的 9 个集群 slug 永久归 `/guide/`（`next.config.js` L63–68 精确 slug 301/308），其渲染正文来自 **`src/data/pillar-content.ts`**（`guide/[slug]/page.tsx` L92–93），**不在 `src/data/blog-data/`**。
- **旧队列隐患**：12-24 `priority-action-queue.json` 中 `paper bag thickness guide`（78 imp）与 `what gsm for paper bags`（25 imp）的 `target_url` 是 `/en/blog/eco-paper-bag-gsm/`（308），`環保材質貼紙` 的 `target_url` 是 `/zh-hk/blog/sticker-materials/`（308）。若车道照 `target_url` 去改 `blog-data/*.json`，**线上页面不会有任何变化**（内容源在 `pillar-content.ts`）。
- **源头根治（非 `src/` 改动）**：
  - `scripts/money-keyword-page-map.py` 新增 `guide_cluster_slugs()`（与 `next.config.js` 完全同口径：读 `pillar-content.ts` 全 slug 减去 3 个 pillar）与 `normalize_target_path()`，只在 `recommended_primary()` 出口归一化推荐目标，**不改 GSC 原始 `observed_main_page`**。
  - `scripts/build-priority-action-queue.py` 的 `target_url` 同步调用归一化（含旧 CSV 兜底），两者自检分别 **16/16 PASS** 与 PASS；在 12-24 数据上模拟 `build_queue` 只有上述 3 个词的 `target_url` 被修正，`action` 分布完全不变（HOLD 23／BRIDGE 18／CTR 14／DEPTH 117／OBSERVE 179），历史快照文件未覆写。
  - 纸袋克重下一篇 AEO 桥接单列 `TASK-20270102-GUIDE-PAPER-BAG-GSM-AEO-BRIDGE`：`write_scope` 直接锁 **`pillar-content.ts` 的 `eco-paper-bag-gsm.content.en`**，`next_check=2027-01-02`（与 12-26 calendar 单篇槽位间隔满 7 天），`approval_gate_satisfied=false`。`paper bag print file requirements`（85 imp，由 `paper-bag-printing-guide` 51 imp @ 15.14 与 `paper-bag-buying-guide` 34 imp @ 12.15 两篇 200 Blog 分流）继续走 351 池 BRIDGE 跟踪与后续单篇选题，不挤占 12-26 槽位。
  - 全量 URL 健康：88 个唯一 `target_url` 除上述 2 个 308 外无死链——首轮 10 并发探针出现的 12 个 `429` 为 CF 限流，按 1.2s 间隔慢速复测 **12/12 全部 HTTP 200**。后续探针一律限速（并发 ≤2 或间隔 ≥1s）。

#### （3）为什么 BRIDGE 18 项／CTR 14 项只新增 3 张卡（克制建卡原则）

按「一个 URL 一个变量」聚类 32 项 BRIDGE/CTR 后，重叠关系如下：
- **已有精确覆盖**：food-boxes（`TASK-20261229-FOOD-PACKAGING-G2-BRIDGE`）、catalog 簇与 `adhesive posters`（`TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION`）、`calendar sizes`（12-26 卡）、`rush`（`TASK-20261230-RUSH-EXACT-QUERY-BRIDGE` 2027-01-01 门）、`certificates`（zh meta 卡等 2027-01-01 门）。
- **存量卡重叠不另建**：`removable-stickers` 已有 `P1-20261208-ZH-REMOVABLE-STICKERS`（仍 `WAITING_K3`，故我们只在 waterproof 新卡的 gate 里写跨页避让，不往 `removable-stickers` 上再压一张冲突卡）；`adhesive-posters`、`roll-up-banners` 已有存量卡。
- **低曝光观察**：17–28 imp 小簇（利是封、`紙袋 香港` 主承接已 pos 9.37 等）不建执行卡。
- **最终只新增 3 张高价值且干净的卡**（全部 `SCHEDULED` + `approval_gate_satisfied=false`）：
  1. `TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE`（464 imp 词簇，`next_check=2026-12-31` 且注明满 7 个清洁 PT 日未到则顺延 `DATA_NOT_YET_COMPLETE`）；
  2. `TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE`（67 imp 单 PDP 主导词，`next_check=2027-01-01`）；
  3. `TASK-20270102-GUIDE-PAPER-BAG-GSM-AEO-BRIDGE`（纸袋克重簇真源卡，`next_check=2027-01-02`）。

### 20.5 12-26 单篇 AEO 卡预放行与明日 blog-deepfix 防撞论证

- **预放行依据（全部实测）**：`calendar-printing-guide` 的 `content` 自 `2026-12-13` commit `5f39471e` 起未变（当前 hash `d73a48c3afdd…` 与 worktree 完全一致，至 12-26 清洁超 12 天，满足 D7）；未出现在 `flywheel-learning-ledger.json`；目标内链 `/en/blog/calendar-sizes-print-reference/` 线上 200 且 canonical 自指；专用护栏 `single-blog-module-guard.js` 自检 **12/12 PASS**。
- **预放行操作与 `READY=6` 口径**：卡状态由 `SCHEDULED` 置为 `READY`、`approval_gate_satisfied=true`，但 **`next_check=2026-12-26` 保留为硬执行日期下限（今天 12-25 任何车道禁止执行）**。队列总卡数 **97 → 100**，`READY` **5 → 6**；唯一 `READY` 且 `approval_gate_satisfied=true` 的就是这张 blog 卡（其余 5 张旧 READY 卡 `approval_gate_satisfied=false` 不变）。
- **为什么今天其他车道不会误执行它**：
  - `daily-content`（今天 18:17）内联 C 明确过滤 `status=READY`、`owner_lane=ZP-daily-content`、`approval_gate_satisfied=true` 三条件，本卡 `owner_lane=ZP-blog-deepfix` 不满足；内联 D 更明确「不得在本車道寫 Blog」。
  - `k3-review`（今天 12:05）内联首行明确「你不改 src，不寫 Blog，不批准 WAITING_K3」。契约已提前写明 `READY=6` 与预放行事实，k3-review/watchdog 不会把它当异常篡改，也不得重做 3 张 `DONE_DEPLOYED` 卡。
- **明日 20:17 `ZP-blog-deepfix` 消歧**：明日内联 prompt 的「A. 自由从示例列表挑一篇 + 必跑 `blog-quality-12-rules-guard` 裸退出码」与既有卡边界存在张力。契约已明确：**12-26 轮本卡是唯一授权目标，覆盖内联 A 示例列表与内联 B 新写选项**，验收门用 `single-blog-module-guard.js` 的 `pre_capture` + `post_verify`（只锁 `content` 字段、不新增 en 段 6/7 之外的 FAIL、必含 `/en/blog/calendar-sizes-print-reference/` 且禁死链 slug），严禁为过段 6 编造客户案例或硬塞 LinkedIn/FDA。若锁冲突或护栏不过则写证据充分的 `NO_OP`，不得换写别的 slug。`gsc-leak-guard.js` 独立脚本已确认存在。

### 20.6 下一阶段按最优推荐优先顺序的执行路线图（飞轮节拍）

| 优先级与时间窗 | 动作 | 门禁与验收口径 | 负责层 |
|---|---|---|---|
| **P0 · 今天 12-25** | 12:05 k3-review、18:07 watchdog、18:17 daily、19:23 weekly 四个 K3.2 自然轮按新契约运行；host 本轮非 `src` 成果本地归档 commit（不单独 push） | 看 `request/header` 模型/档位、`lane-runs.jsonl` 当日终态、当日报告首段五字段与 `lane.lock` 释放；weekly 走通四步 GSC 链并读 `fixed_set_summary`；GEO 写 `NO_COMPARABLE_GEO_BASELINE` | DSH 车道执行，k3-review 独立验收，host 只读跟踪 |
| **P1 · 明天 12-26 20:17** | 执行唯一放行的 `calendar-printing-guide` 单篇 AEO 正文模块卡（只改 `en.json` 一个 `content` 字段 + 单向桥链接） | `single-blog-module-guard.js` post_verify exit 0 + `tsc` 基线不升 + 品牌/泄漏门童 0；上线后非执行者独立线上复探 title/meta 逐字未变、FAQ mm=0 | `ZP-blog-deepfix` 执行 → k3-review 复验 |
| **P2 · 12-30 ～ 2027-01-01** | 10 个注册实验精确清洁 PT 窗口复测（`cohort-exact-window-retest.py --run --all --days 7 --start-mode clean`）；证书 zh TSV meta / en title、food-boxes G2、rush 精确词桥、zh Blog 25 篇英文 meta 与内链 locale 前缀等 `2027-01-01` 门卡集中评审 | exit 0 才可给 `DIRECTION_*`（永不自动 SCALE）；exit 4 一律写 `DATA_NOT_YET_COMPLETE` 顺延。证书 en title 候选文案见 `TASK-20270101-CERT-EN-4DAY-PROOF-TITLE` 卡与契约（当量 56）与 zh meta **仍待 K3 拍板文案**；zh meta 卡须隔离 12-23 改过 content 的两篇文；证书三卡与 `CERT-GENERIC-FAQ-TRUTH` 同 URL 变量互斥，串行须间隔 ≥7 个完整 PT 日或明示耦合 | host/k3-review 汇总证据 → **K3 拍板文案与豁免** → 单批上线 |
| **P3 · 12-29 ～ 2027-01-02** | C109 会后监测与常青过渡准备；rush FAQ 12-30 D7 门；waterproof、doujinshi 新门禁卡按窗到期复核 | C109 清洁 PT 窗 `2026-12-25..12-31` 最早约 `2027-01-02` 满数据；`TASK-20270104-C109-POSTEVENT-EVERGREEN-HANDOFF` 1 月 4 日前只读（C110 2027-08-14～15、2 月左右申込）；rush FAQ 上线后才启动 `2027-01-06` 正文 i18n，H1 另批 | weekly／k3-review 出裁决包，K3 拍板后分批 |
| **持续纪律** | 词页对应一律同时核对 `observed_main_page` 与 `target_url`；探针限速防 429；名片接单层已解禁但展示层/301/贺卡资产未拍板不动；错误话术与编造数字零容忍 | `check-brand-mentions.mjs --strict`、`brand-guard`、`gsc-leak-guard`、tsc、encoding 全过；攒批单次 `safe-push.mjs origin_ssh` | 所有执行层 |

数据来源: `.hermes/logs/lane-runs.jsonl`（截至 2026-12-24 18:17 终态）、`C:/Users/Administrator/.dsh/profiles/desktop/cordis.patch.yml` 与 `C:/Users/Administrator/.dsh/storages/schedule.json`（2026-12-25 09:48 只读快照）、`docs/assets/2026-12-24/gsc-query-page-28d.csv`（3,065 行，SHA-256 `99f464ea24859430ac1c7195d2db93aadcfe3550c88e89b90aa815b4a2e6f769`）、`docs/assets/2026-12-24/priority-action-queue.json`（351 项）、2026-12-25 09:50–09:55 实拉 GSC Search Analytics API（`date` 与 `query,page` 维度，service account + 代理 127.0.0.1:7890）与线上 `curl` 探针实测（88 个唯一 `target_url`）、K3 2026-12-25 09:46 邮件落箱一手确认原话；机器汇总见 `docs/assets/2026-12-25/host-morning-preflight-2026-12-25.json`。K3 已确认收到测试邮件，邮件通道闭环；文中所有 GSC 展示/点击/位次均为自然搜索可见性指标，不等于合格询盘、订单或营收。
### 20.7 K3 11:19 指令切回 DeepSeek Harness 执行层（11:22 在线生效与付费推理 smoke 实证）

- **K3 指令原话（2026-12-25 11:19）**：「5条定时任务车道用Heepseek Harness来执行就它做执行层吧，现在里面有钱，但是几天都没有执行了」。理解：`Heepseek` = DeepSeek Harness（DSH），K3 给 DeepSeek 官方账户充值了，要求 5 条定时任务车道回到 DeepSeek Harness（官方模型）执行层。
- **「几天没有执行」的事实拆解（两种表象叠加，不混淆）**：
  1. 若看 Windows 任务计划程序：`\ZP-k3-review`（上次运行 12-9 12:05）、`\ZP-cron-watchdog`（12-9 18:07）、`\ZP-daily-content`（12-9 18:17）、`\ZP-blog-deepfix`（12-6）、`\ZP-weekly-meta`（12-4）五条全部 `Disabled`，上次运行停在 **12-4～12-9**——这是 12-09 拍板改用 DSH 原生调度后防双跑的预期状态，**继续保持 Disabled，切勿启用造成双跑**。
  2. 真实触发层 DSH 原生调度近期运行史（`lane-runs.jsonl` 206 行账本）：12-21～12-23 DeepSeek 余额耗尽导致多条车道 402 或锁冲突 `BLOCKED`（如 12-23 19:42 补跑 `ZP-daily-content` 在第 37 步 47 次工具调用后 `402 Insufficient Balance` 失败）；12-23 21:20 切 K3.2 Flash 后，12-24 三轮（12:05 k3-review、18:07 watchdog、18:17 daily）全部真实投递并完成（PARTIAL／PARTIAL／NO_OP，`VERIFIED_PASS`）。夜间 18:17 后无排程本就不跑，下一次原定触发是今天 12:05。
- **余额一手实证**：用 DSH 凭据存储中的 `DEEPSEEK_API_KEY` 调官方 `https://api.deepseek.com/user/balance`（未打印 key），返回 **`is_available: true`、`total_balance: "9.97"` CNY、`topped_up_balance: "9.97"`、`granted_balance: "0.00"`**（直连与代理结果一致）。「现在里面有钱」属实，但**余额只有 ¥9.97**，属于偏紧的小额预算。
- **切换操作与四重验证（未重启 DSH、未碰 `schedule.json`）**：
  - 先备份 `cordis.patch.yml` 与 `schedule.json` 到 `.hermes/backups/deepseek-restore-20261225-112218/`。
  - 通过 DSH 本地网关官方 RPC（当前守护端口 `127.0.0.1:63876`）：`settings/describe` 取 revision → `settings/update` 更新 `agent-default-model` 为 **`provider=deepseek-official`、`model=deepseek-flash`、`reasoningEffort=high`**。
  - 模型选择依据：扫描 12-20～12-23 切换前 16 个真实会话日志（多帧 zstd 解码）的 `request/header`，旧配置**全部为 `deepseek-official | deepseek-flash | effort=high`**（无其他 DeepSeek 档位记录），故精确恢复切换前验证过的模型与思考档。
  - 四重一致：① 运行中进程 `agent-default-model` 返回值已切；② 磁盘 `cordis.patch.yml` 的 `agent-default-model` 块已持久化为 `deepseek-official / deepseek-flash / high`；③ `models/catalog` 的 `default` 一致且 `failures=[]`；④ 新建隔离 smoke 会话 `session-b9695725-08b5-4216-9fa3-f84c813562a2` 发最小提示词实测：`request/header` = `{"provider":"deepseek-official","model":"deepseek-flash","reasoningEffort":"high","maxTokens":256000}`，`turn/end` = `{"kind":"completed"}` 无 402（余额前后均 `9.97` 因单次成本低于 0.01 元四舍五入精度）。`lane-preflight.py` 在 `--runtime dsh` 下不做 Windows CLI/env 检查，preflight 不会拦截新模型。
- **防自锁与验收同步（避免切回 DeepSeek 反而被 12-23 旧 402 锁死）**：
  - 新增机器状态文件 `.hermes/logs/dsh-provider-switch-state.json` 记录 `switched_at=2026-12-25T11:22:18+08:00`、新模型三元组、余额 `9.97` 与 smoke 证据。
  - `scripts/lane-status.mjs`：`switched_at` 之前的零余额历史 402 一律归 `retry`（`retry_after_days: 0`），`switched_at` 之后的新 402 才归 `request_human`（立即熔断禁止自动重试烧余额）；`consumers.primary` 改为动态读取当前 `agent-default-model` 不再写死 K3.2。重算后 7 天窗口日级 `recovery_plan.action` 分布为 `modify_payload: 6 / none: 5 / retry: 5`，**`request_human` 为 0**。
  - `scripts/verify-k32-natural-run.mjs`：按投递时间与 `switched_at` 比较自动选期望模型（12-24 K3.2 历史轮复核仍通过，12-25 12:05 起期望 `deepseek-official/deepseek-flash/high`），自检升至 **11/11 PASS**。
  - 共享契约 `§〇.五-2` 顶部、晨间模型快照附注及 weekly 任务卡 `approval_gate` 的旧模型短语均已同步更新。回滚方式：官方 RPC `settings/update` 指回 `kimi-coding / k3d2-flash / low` 或从上述备份目录恢复。

数据来源: DeepSeek 官方 `/user/balance` API（2026-12-25 11:21 实测）、DSH 本地网关 RPC `settings/describe` / `settings/update` / `models/catalog` 返回、隔离 smoke 会话 `session-b9695725-08b5-4216-9fa3-f84c813562a2` 解码日志（`request/header` 与 `turn/end`）、`C:\Users\Administrator\.dsh\sessions\--F-zprintpro-nextjs--\` 下 12-20～12-23 会话多帧 zstd 请求头统计、PowerShell `Get-ScheduledTask -TaskName 'ZP-*'` 实测状态与 LastRunTime、`.hermes/logs/lane-runs.jsonl`（206 行）与重算后的 `lane-status.json`。切换生效时间为 2026-12-25 11:22:18+08:00，今日 12:05 `ZP-k3-review` 将是切回 DeepSeek 后的首个自然定时轮。


### 20.8 五车道实际投递指令统一更新（2026-12-25 11:45 在线生效）

- **K3 11:29 指令**：按 12-20 与本文件最新战略更新五车道定时任务指令。本次同时更新仓库指令源与 DSH 现役任务的内联 prompt，避免“只改文档、实际仍跑旧指令”。五段内联指令统一包含：真实主链路、GSC 固定 zh126／en213／ja12 词集、observed_main_page／target_url 双语义、审批门、冻结期只读、合法 NO_OP、start／finish 总线与 402 熔断。
- **仓库 SSoT**：更新 `harness-independent-review-20261120.md`、`harness-daily-growth-20261120.md`、`harness-weekly-monthly-review-20261120.md`、`harness-blog-single-fix-20261120.md`，新增 `harness-cron-watchdog-20261225.md`，并在 `.hermes/cron-lanes.json` 登记 watchdog prompt。每份以 `DSH_INLINE_START/END` 标记唯一投递段，详细规则保留在标记段之后。
- **实际生效方式**：通过运行中 DSH 的官方 `schedule/view → schedule/edit(patch.prompt) → schedule/view` RPC 更新五个既有 schedule ID；没有直接覆写 `schedule.json`。服务于 11:45:35 回读验证 **5/5 PASS**，prompt SHA-256 与仓库标记段逐一一致。`updatedAt` 仅由服务按正常编辑机制自动推进，未手工指定。
- **排程不变**：k3-review 每日 12:05、watchdog 每日 18:07、daily 每日 18:17、weekly 周五 19:23、blog 周六 20:17；五个 target.create.cwd 均保持 `F:\zprintpro-nextjs`，status 均 active，rrule／scheduledAt／lastDelivery 均未变化。Windows `\ZP-*` 继续 Disabled，未手工 run、未新建任务、未触发构建或 push。
- **旧口径清除**：k3-review／watchdog 改为 DSH delivery＋目标 session 真实 turn 与模型头＋bus＋当日报告对账；daily 以当日 GSC API query×page 为主证据，不再以旧 UI xlsx 为主；weekly 以 GSC KPI 与官方 Generative AI performance／Insights 为 GEO 基线，无官方档写 `NO_COMPARABLE_GEO_BASELINE`；blog 修正旧 23:47，并锁定 12-26 唯一预放行 calendar 卡的单文件、单字段、单变量边界。
- **可重复工具**：`scripts/update-dsh-lane-prompts.py` 默认仅校验与生成计划，`--apply` 才通过官方 RPC 更新；包含五 ID 精确匹配、跨车道 token／反引号／旧口径断言、目标 cwd 检查、optimistic revision、更新前后非 prompt 字段与 lastDelivery 不变性检查。`py_compile`、五段 PREPARE、JSON 解析、diff check 均通过；`cron-prompts-exemption-guard` exit 0，只有既存幽灵台账与 review 过期警告，非本批新增阻断。

数据来源：DSH 官方 RPC 实时返回（2026-12-25 11:45:35）、`docs/assets/2026-12-25/dsh-lane-prompt-update-plan.json`、`dsh-lane-prompt-before.json`、`dsh-lane-prompt-update-verification.json`、五份仓库 prompt 与 `.hermes/cron-lanes.json`。本节只证明指令已经在线更新，不把后续自然轮尚未产生的 delivery、报告或 SEO 成效提前记为完成。
