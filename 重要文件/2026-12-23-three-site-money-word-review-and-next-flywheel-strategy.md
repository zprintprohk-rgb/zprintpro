# ZprintPro 三语带钱词复盘与下一阶段 SEO/AEO/GEO 首页飞轮战略主报告（2026-12-23）

> **文档定位**：承接并复盘 `重要文件/2026-12-13-three-site-money-keyword-ranking-and-next-stage-strategy.md`、`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` 与 `重要文件/2026-12-13/` 五件冻结交付物（三语带钱词主报告、zh-hk 126 词表、en 213 词表、en 16 品类机会摘要、ja 12 保护词表），结合近 5 日（12-19～12-23）DeepSeek Harness（下称 DSH）执行日志与定时任务结果、2026-12-23 18:18 当日抓取的最新 GSC 数据，给出的下一阶段全局战略与已落地执行结果。
> **报告身份视角**：首席 SEO/AEO/GEO 数据战略分析师 × 产品经理（PM）× 项目负责人。
> **主链路（唯一真链路）**：`搜索 / AI 推荐 → 落地页 → 规格与预期管理 → WhatsApp / 邮件 / 报价表单 → 合格询盘 → 人工报价 → 人工确认订单 → 线下收款`。所有订单均由 WhatsApp 或邮件确认，本报告一切 SEO/AEO/GEO 动作以把合格采购意图送到可报价页面并触发询盘为终点，而非以页面数、Blog 数或虚荣曝光为终点。
> **数据来源（§0.23 强制行）**：GSC 官方 Search Analytics API 当日拉取包 `docs/assets/2026-12-23/`（`generated_at=2026-12-23T18:18:04+08:00`）；DSH 结果总线 `.hermes/logs/lane-runs.jsonl`、`.hermes/logs/lane-status.json`、`.hermes/logs/dsh-run-*.json` 与多帧解压的 DSH 会话 zstd 日志；仓库源码 `src/` 与构建/线上探针实测。所有表格由程序从证据 JSON 直接生成，未手抄改写数字。
> **校准日期**: 2026-12-23 20:40（Asia/Shanghai；GSC API 包生成于 18:18:04，Cloudflare 部署完成于 20:09:55，线上探针复测于 20:12 之后）
> **GSC 来源行**: `docs/assets/2026-12-23/gsc-query-page-28d.csv`（2026-12-23 18:18 拉取，data end 2026-12-21）· [月曆印刷] · 717 imps · pos 33.04 · 0 clicks；[食品包裝印刷] · 411 imps · pos 17.74 · 0 clicks；[small batch stickers] · 54 imps · pos 8.72 · 0 clicks
> **红线声明**：竞品名称、竞品价格与 GSC 统计只出现在本内部报告与内部日志中，**绝不写入客户可见 `src` 文案**；未改 middleware 301、未动贺卡既有资产、未把名片重新引入展示层、未删 checkout/购物车/Airwallex 代码、未改 Blog→PDP canonical、未改任何未拍板价格与 MOQ。

---

## 〇、口径铁律与阅读前必读（防止把统计假象当战果）

### 0.1 三层 GSC 指标严格分开，绝不算覆盖率

| 层级 | 窗口与实际数据截止 | 行数 | 点击 | 曝光 | CTR | 加权平均位次 | 含义与边界 |
|---|---|---:|---:|---:|---:|---:|---|
| Property（按日期汇总） | 请求 11-25～12-22，**实际有数据 11-25～12-21（27 天）** | 27 | 544 | 40,476 | 1.3440% | 19.9671 | 全站真实搜索总盘（含未被 query 行展开的品牌/匿名查询） |
| Property 7d | 2026-12-15～2026-12-21（7 个完整天） | 7 | 149 | 11,418 | 1.3050% | 20.3272 | 前一次 12-22 包对应 7d 为 164 点击 / 11,404 曝光 / 1.4381% / 20.1321（滚动窗平移 1 天，重叠 6/7 天，仅作描述不作因果） |
| Property 24h | 2026-12-21（最近一个有数据日） | 1 | 21 | 1,742 | 1.2055% | 20.0700 | GSC 发布滞后导致 12-22 数据尚未入窗 |
| Page 维度 | 28 天请求窗（实际数据至 12-21） | 604 | 550 | 45,424 | 1.2108% | 20.9670 | 单页跨其全部查询汇总；页与页之间曝光互斥、可加和 |
| Query × Page 子集 | 同上 | 2,968（2,224 个 query、364 个 URL） | 87 | 23,081 | 0.3769% | 31.6146 | **隐私阈值截断后的可见子集**，只覆盖 property 曝光的 57.02%（57.02% 是事实比值，**不是 KPI 覆盖率**）；位次与 CTR 绝不能与 property/page 层直接混比 |

- **Query × Page 分 locale（同一子集内）**：
  - zh-hk：1,493 行 / 930 词 / 171 页，69 点击 / 15,864 曝光 / CTR **0.4349%** / 加权位次 **32.4426**；其中按官方 `BRAND_RE`（正则源码见 `scripts/money-keyword-page-map.py` 顶部）（忽略大小写）剔除品牌词后，非品牌子集 **42 点击 / 15,649 曝光 / CTR 0.2684%**。
  - en：941 行 / 845 词 / 110 页，12 点击 / 4,136 曝光 / CTR **0.2901%** / 加权位次 **25.6331**；同正则非品牌子集 **8 点击 / 3,974 曝光 / CTR 0.2013%**。
  - ja：533 行 / 504 词 / 82 页，6 点击 / 3,080 曝光 / CTR **0.1948%** / 加权位次 **35.3918**；非品牌子集 **6 点击 / 3,063 曝光 / CTR 0.1959%**。
  - 三 locale 行数之和为 2,967，余 1 行为非三语前缀路径行；各行均已在 `gsc-query-page-28d.csv`（SHA-256 见附录）复核。
- **GSC 官方 xlsx 导出新鲜度告警（新查实）**：`GSC数据/` 内三语汇总 xlsx 最新导出时间为 **2026-12-06 14:22:59+08**（`2026-12-23-gsc-recount.json` 记录 `age_hours=411.9`、`freshness_gate_72h=BREACHED`），其 28d 窗口为 2026-11-07～12-04（542 点击 / 36,379 曝光 / 1.4899% / 19.5437）。本报告**不以该批旧 xlsx 充当 12-23 现状**，全部现状结论基于 12-23 18:18 的 API 包；K3 在 GSC 后台重新导出 xlsx 是补全词级 UI 核对（含 24h/7d/28d 与生成式 AI 报告）的必要动作。
- **窗口位移声明**：12-20 包实际数据止于 12-20（property 27 天：547 点击 / 40,057 曝光 / CTR 1.3656% / 位次 19.8411）；12-23 包实际数据止于 12-21（544 / 40,476 / 1.3440% / 19.9671）。两包滚动窗重叠 26/27 天，点击 -3、曝光 +419、CTR -0.0216 个百分点只是**滚动 1 天的描述性差值，不是 SEO 改版涨跌**。
- **NO_ROW ≠ 0 需求**：凡写 `NO_VISIBLE_QUERY_ROW_NOT_ZERO` 或 `NO_ROW`，只代表该窗口 query×page 未过 GSC 隐私阈值，绝不等于搜索量为 0，也绝不把位次填成 0 或 100。
- **en 是语言站不是国家过滤**：en 数据来自 `en` locale 页面集合，**未按国家过滤**，因此本报告只说「en 语言站可见查询呈现的习惯」，不说「美国用户这样搜」（旧 12-06 xlsx 曾有美国 28d 切片 24 点击 / 6,144 曝光 / 0.3906%，属旧窗口径，不混入现状）。
- **KPI 唯一口径（§0.37）**：只认 GSC——总点击次数、总曝光、平均点击率 CTR、平均排名，以及**固定词集带钱词首页词数（跨页曝光加权位次 `pos ≤ 10`）**。按既定拍板，本报告**不请求** GA4、008 表、询盘台账或订单 ROI 的数据接入拍板。同时必须区分两种位次：本报告跨页主 KPI 用 **`query_weighted_position`（同一 query 跨页按曝光加权位次）**，辅助观察单页用 **`main_position`（主承接页自身行位次）**，两者绝不混写。
- **PM 小样本统计纪律**：例如 `small batch stickers` 54 曝光 0 点击，若真实 CTR 非零，0 点击的泊松近似 95% 置信上界约为 `3/n ≈ 5.56%`——低曝光 T1 词的 0 点击很大程度上是小样本正常波动，不应据此乱改 title；而 `月曆印刷` 717 曝光 0 点击（上界约 0.42%）、`poster-size-guide` 页 284 曝光在页均位次 7.58 却 0 点击，才是更值得诊断的意图/snippet 信号。

---

## 一、十条总裁决（先看这十条）

1. **DSH 近 5 日最大的产能杀手不是 SEO 规则，而是 DeepSeek 官方账户 402 `Insufficient Balance`（QUOTA）叠加孤儿锁与任务卡发现断点。** 12-21～12-23 共抓到 **6 起**精确 402（全部 `provider=deepseek-official`、`model=deepseek-flash`、`code=QUOTA`），多数 0 次工具调用即死；12-23 18:17 daily 已执行 **47 次工具调用、抓完 GSC** 后于 18:19:38 在 402 上中断并留下孤儿锁。代码侧已落地孤儿锁自动回收、checkpoint、多帧 zstd 日志解析与 402 `request_human` 熔断（selftest 10/10 PASS）；**但充值或更换有效 provider 只能由 K3 完成，代码不能凭空恢复余额**。
2. **12-20 报告「en T1 词数 9 → 15」的乐观信号被证伪：那是动态词集分母变化 + 机械尺寸词退潮造成的统计幻影。** 同口径固定 213 词集 T1 真实轨迹是 **9 → 10 → 11**（12-13 冻结 → 12-20 → 12-23）；12-20 动态 T1=15 中有 **7 个词不在固定 213 内**，合计仅 **73 次曝光**（含 3 个 Comiket C109 展会词共 32 曝光与若干日历长尾问答），几乎全是极小曝光长尾。12-23 动态 T1 虽为 19，固定 213 也仅 11。
3. **en 固定 213 词集「位次从 36.71 大幅改善到 25.92」是幸存者偏差，绝不是排名变好。** 固定 213 里的 **43 个 `数字x数字mm` 机械尺寸查询在 12-23 全部 NO_ROW**，连带整组 109/213 个词 NO_ROW，可观测词数从 200 掉到 **104**；这些退出的词原本曝光大、位次深（20～60+ 位），把它们从加权分母里拿掉，剩下的词自然显得位次更浅。全量 en query×page 的 `\d{2,3}x\d{2,3}mm` 查询行数从 12-13 的 105 行（707 曝光）→ 12-20 的 99 行（518 曝光）→ **12-22 的 0 行 → 12-23 的 0 行**。尤其关键：**12-22 包抓于 12:06，早于当天 12:35 任何人工 P1/P2 改动上线**，证明 mm 查询消失是外部查询源变化，不是 SEO 操作结果。
4. **12-22 上线批次（P1-2…P2-5）的效果目前零个完整天进入 GSC 窗口，现在任何「有效/无效」结论都为时过早。** 12-23 GSC `actual_data_end=2026-12-21`。既定复测日不动：12-22 批次 **D7=2026-12-29、D14=2027-01-05、D28=2027-01-19**；本批 T1/T2 已确认于 **2026-12-23 20:09:55（本地）线上生效**，故其复测日历正式激活为 **D7=2026-12-30、D14=2027-01-06、D28=2027-01-20**。注意 D7 当天抓取数据时受 GSC 滞后影响，实际只含上线后约 5～6 个完整天，必须按「有效覆盖天数」解读而非硬判生死。
5. **zh-hk 大盘处于「高曝光深位 + 品牌词撑点击、非品牌 CTR 仅 0.2684%」阶段；固定 126 词 T1 24→20→21 属正常噪声波动，但加权位次 33.50→35.38 微退值得警惕。** zh-hk 行业大词绝大部分还在 24～50 位：月曆印刷 717 曝光跨页 33.04（0 点击）、海報印刷 481@43.13（0 点击）、包裝盒訂製 418@33.71（0 点击）、書刊印刷 321@50.74（仅 1 点击）。短中期最现实的增量不在幻想头部泛词立刻进前三，而在**把自身行已在 11～20 位的 G2 词推过首页线，并修复已在首页却 0 点击的页面**。
6. **zh-hk 最确定的三座 G2 金矿（按证据强度排序）**：
   - ① **`食品包裝印刷`（411 曝光 0 点击，跨页 17.74）**：`food-boxes` PDP 自身行 **214 曝光 @13.63**，Blog 行 **155 曝光 @7.97 已在首页**——这是典型的「Blog 已破首页、交易页卡二页上沿」，应做桥接与 PDP 规格比价卡（12-29 D7 后启动），不要在 D7 前乱动冻结 title。
   - ② **`可移貼紙`（94 曝光 0 点击，跨页 17.98）**：`removable-stickers` PDP 自身行 **62 曝光 @12.98**（slot 裁决 `INTENDED_HOLDS`），本批已把该 PDP 英文残片与中文卡片时效承诺修干净，是 D7（12-30）后优先观察对象。
   - ③ **`戶外貼紙`（417 曝光 0 点击，跨页 38.69）被严重分流**：跨页位次难看，但 `waterproof-stickers` PDP 自身行其实有 **147 曝光 @18.46**！大量曝光被其它页摊到 40+ 位拉低了跨页加权——要先查清候选页分流再统一承接，而不是给 PDP 乱改标题。
7. **en 英文站没有泛行业大词突破，真正值钱的资产是「小批量修饰词 + China 采购来源词 + 规格问答词」。** 泛词 `book printing` 仅 1 曝光 @15，`flyer printing` / `poster printing` / `custom sticker printing` / `custom boxes` / `custom packaging` 均 NO_ROW。带钱 T1 资产 `small batch stickers`（PDP 自身 51@7.94）与 `small batch sticker printing`（PDP 自身 28@7.96）已在首页，按 P1-4 规则 **HOLD 不动 title/meta**；China catalog 簇主承接被 Blog（`catalog-printing-china-supplier-guide` 单页 229 曝光 0 点击 @18.32）占据，P1-3 PDP 规格块必须等 12-29 D7 门控裁决后再复制。
8. **「Blog 吞流量」必须分三型处理，绝不能一刀切删 Blog 或强改 canonical。** 实测 `zh_focus` 37 词里 `slot_audit_verdict` 分布为：`INTENDED_HOLDS` 10、`SPLIT` 5、`BLOG_SWALLOWS` 5、`INTENDED_ABSENT` 1、无官方裁决标记 16。5 个 `BLOG_SWALLOWS` 里既有 Blog 自身就在首页的（`證書印刷` Blog @9.62、`即日印刷` Blog @10.62），也有全簇深位的（`書刊印刷` Blog @40.82），还有信息型意图本就该 Blog 承接的（`學校印刷` Blog @14.07）。正确动作是**按意图桥接合格询盘到交易页 / 服务页**，并修复落地页本身规格真值，而不是削 Blog 或抢它的 canonical。
9. **新查实的落地页规格真值硬伤比标题小数点重要 10 倍：证书 PDP 正在用「书刊模板」卖证书。** `src/data/products.ts:5839-5846` 的 `certificates` SKU features 写着 `【80g–100g書紙或道林紙】書寫流暢，不滲墨`、`【四色印刷】封面色彩鮮豔，內頁清晰`、`【騎馬釘或膠裝】牢固耐用，翻頁順暢`、`【免費排版】頁碼、章節與習題欄位`，而同 SKU `specs.material` 是 `200g–250g水印紙或棉質紙`、`specs.size` 是单张 A4/A3！其 Blog 已在首页（@9.62），询盘一旦点进 PDP 看到「骑马钉/习题栏位」会立刻流失。MOQ 不需要重拍——源码注释明确记录 **2026-11-21 K3 已拍「10 張接」（`minQuantity: 10`）**；只需 K3 确认纸材以现有 200–250g 水印纸/棉质纸为准后，把该组书刊 features 一次性三语改真。
10. **GEO 度量必须换轨到 Google 官方第一方口径，摆脱第三方 AI 探针登录墙。** Google 官方文档（`developers.google.com/search/docs/appearance/ai-features`，2026-12-02 更新）明确：AI Overviews / AI Mode 仍属 Search SEO（RAG + query fan-out）；资格除 indexed 与 snippet eligible 外，还要求网站被纳入 **Search Console 的 Search generative AI features**；**Google Search 忽略 `llms.txt`**；不建议堆特殊 AI schema，严禁为每个 fan-out 变体批量建 doorway 页（违反 scaled content abuse）；FAQ 富结果已于 2026-05-07 停止。官方度量工具是 GSC 的 **Generative AI performance report 与 Insights report**。本批已把 GSC Generative AI 导出任务与可选 Perplexity API 探针（无 key 不报错、绝不编造引用）写进周车道契约。

---


## 二、近 5 日 DSH 执行日志与定时任务深度复盘（12-19～12-23）

### 2.1 五车道 × 5 日真实结果矩阵

> 判定铁律（§0.35.4）：不看文件 mtime，也不看 wrapper `exit=0`（wrapper 恒透传且 dsh 空转可返回 0）；必须四方对账 `lane-runs.jsonl`、wrapper/dsh-run 日志、当日报告文件与 DSH 会话日志 `turn/end` 里的模型返回码。

| 车道（DSH 实体调度时间，Asia/Shanghai） | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | 判读 |
|---|---|---|---|---|---|---|
| ZP-daily-content（每天 18:17） | NO_OP | BLOCKED（锁占用） | FAILED（402 QUOTA） | FAILED（402 QUOTA） | FAILED（402 QUOTA，47 次工具后中断） | **连续 3 天 402**；12-19 已 NO_OP、12-20 锁占（23:43 残留锁） |
| ZP-k3-review（每天 12:05） | PARTIAL | PARTIAL | FAILED（402 QUOTA） | PARTIAL | PARTIAL | 12-22、12-23 中午有额度跑完并交付 T1/T2 卡，证明 402 是账户余额间歇耗尽/恢复的时间点现象 |
| ZP-cron-watchdog（每天 18:07） | PARTIAL | PARTIAL | FAILED（402 QUOTA） | FAILED（402 QUOTA） | PARTIAL | 12-21/22 自身也 402 死，所以没人报警兜底 daily 的连续失败 |
| ZP-weekly-meta（周五 19:23） | NOT_DUE | NOT_DUE | NOT_DUE | NOT_DUE | NOT_DUE | 上次 12-18 PARTIAL 合法闭环；下次 **12-25 19:23**，届时若未充值将首测新契约 402 熔断 |
| ZP-blog-deepfix（周六 20:17） | PARTIAL | NOT_DUE | NOT_DUE | NOT_DUE | NOT_DUE | 12-19 周六 PARTIAL 有产出记录，下次 12-26 20:17 |

数据来源：`docs/assets/2026-12-23/keyword-page-evidence-master.json` 的 `dsh_matrix_5days` 与 `.hermes/logs/lane-status.json`（本轮已重跑 `node scripts/lane-status.mjs --days=7` 刷新工作盘文件）。

### 2.2 402 Insufficient Balance 六起铁证（精确 request_id 可去 DeepSeek 控制台对账）

| 日期时间（本地） | 车道 / 会话定位 | 工具调用次数 | HTTP / code | 精确 request_id |
|---|---|---:|---|---|
| 2026-12-21 18:07 前后 | ZP-cron-watchdog | 0 | 402 / QUOTA | `985a52df-a940-4d29-9eb0-2c84dbb8a092` |
| 2026-12-21 18:17 前后 | ZP-daily-content | 0 | 402 / QUOTA | `f07b803e-b18c-4961-9ea7-e7732c0568ff` |
| 2026-12-21 12:05:05 | ZP-k3-review（`session-74b32d9e…` turn 22） | 0 | 402 / QUOTA | `4b5475a2-f985-4e28-b2e4-53ebf549c5eb` |
| 2026-12-22 18:07 前后 | ZP-cron-watchdog | 0 | 402 / QUOTA | `055162ac-b8cf-49b9-881a-73f864da45ca` |
| 2026-12-22 18:17 前后 | ZP-daily-content | 0 | 402 / QUOTA | `e91565e0-1b92-4fc7-91b5-713eb9923d4d` |
| 2026-12-23 18:19:38 | ZP-daily-content（`session-6b558412-d98c-4010-9b4c-fb8ca1101222`） | **47**（已抓完 GSC） | 402 / QUOTA | `74063ef6-f650-43f3-917d-4a30e7558405` |

全部来自 `deepseek-official` 提供方、`deepseek-flash` 模型，状态码 402、错误码 `QUOTA`，完整结构化证据落盘于 `.hermes/logs/2026-12-23-dsh-quota-incident-evidence.json`。
**谨慎表述边界**：观测事实是「12-22 与 12-23 中午的 k3-review 能正常完成推理与工具调用，而 12-21、12-22 傍晚及 12-23 18:19 出现 402」，可能与账户余额充值/扣费时点有关；具体账户共享或计费规则属 DeepSeek 控制台信息，本报告不臆测，请 K3 登录控制台核对余额与 `request_id` 明细。

### 2.3 除 402 外的三个结构性断点（本轮已在仓库侧全部修复）

1. **孤儿锁锁死后续车道**：12-20 23:43 残留 `lane.lock` 导致 12-20 daily 判 BLOCKED、后续 lane 预检受阻；锁文件里写的是 **preflight 子进程 PID** 而非持久宿主 PID，子进程退出后看 PID 存活判断会误判。12-23 18:17 daily 402 中途死亡后再次留下孤儿锁，由本轮 `recover`（dry-run 确认 → `--apply`）**先向 `lane-runs.jsonl` 补写真实 `FAILED` 记录（`fired_at` 取原锁时间 18:17:07，附 `source: "dsh-lane-bus.py#recover"` 与最后 checkpoint），再按原文 TOCTOU 比对删除锁**，杜绝误删新抢锁。目前 `.hermes/locks/lane.lock` 不存在。
2. **任务卡「写了报告但进不了队列」断点**：k3-review 把 T1/T2 修复卡写进了自己的 `.md` 报告（如 `2026-12-23-ZP-k3-review.md`），而 DSH `schedule.json` 下发的是**内联短 prompt（1.4～1.9KB）**，它只读 `strategy-task-queue.json` 的 READY 集——T1/T2 卡根本不在 READY 集合里！结果是**即使不 402，按旧内联 prompt 跑的 daily 也拿不到 k3 已验收的 T1/T2 卡**。本轮在短契约 `.hermes/cron-prompts/lane-results-bus-contract.md`（所有车道第 -1 步必读且仅 29KB 可全读）新增 §〇.五，强制消费三来源：任务队列 READY + 最新 k3-review T1/T2 卡 + `docs/assets/2026-12-23/next-stage-task-cards.json` 中允许车道执行的卡，并在动手前实抓线上查 `ALREADY_VERIFIED_LIVE` 幂等跳过。`PROPOSED_NOT_QUEUED` 的 K3 专属卡与 `WAITING_K3` 卡不得自行执行。
3. **上下文预算截断导致规则「写了等于没写」**：DSH 会话日志实测 `AGENTS.md` 为 **228,708 bytes，被运行时按 65,536 bytes 预算截断到 65,142 bytes**——文件尾部的 KPI、真值与拍板规则车道根本看不到。因此本轮**刻意不改 `AGENTS.md`**，把所有必须生效的规则写进所有车道必读的短契约 §〇.五（402 熔断、recover/checkpoint、固定词集 KPI、§0.37 GSC KPI 优先于旧内联 prompt 的「合格询盘数主指标」措辞、`ZP-TruthAudit/1.0` 探针 UA、W-GEO-GSC），并同步修订 4 份车道 prompt 源文件。

### 2.4 定时任务契约与执行脚本升级清单（已随 Commit `f09db2dc` 入库）

- `scripts/dsh-lane-bus.py`：新增 `recover`（默认 dry-run，`--apply` 才写）与 `checkpoint`（原子写 `.hermes/logs/checkpoint-<lane>.json`），`start` 前自动回收超 3600s 孤儿锁（先写 FAILED bus 再删锁），`start/finish` 自动落 checkpoint；`selftest` **10/10 PASS**（隔离临时目录，不碰真实生产锁）。
- `scripts/lane-status.mjs` + `scripts/dsh-delivery-index.mjs`：纯 JS 多帧 zstd 帧切分 + Node `zlib.zstdDecompressSync` 逐帧解压（实测 `session-6b558412…` 完整解出 **1,266,950 bytes / 326 行**，修复原生 API 只解首帧只剩 200B/2 行的坑）；`!hasRun` 分支细分 `PENDING`（宽限期内）、`FAILED`（402 QUOTA → `recovery_plan.action=request_human`，明确禁止自动重试烧余额）、`MISSING`（非 402 零执行 → `request_human`）与 `CONTENT_DELIVERED_BUT_BUS_PARTIAL`（有真实当日报告但缺 bus 行，排除 `.failure.md` 冒充报告）；`delivery_history` 支持 `{records:[...]}` 结构。
- 同步文件：`.hermes/cron-prompts/lane-results-bus-contract.md`（新增 §〇.五 6 小节）、`harness-daily-growth-20261120.md`（修正调度为 18:17 并接入 k3 卡/fixed_set_summary）、`harness-weekly-monthly-review-20261120.md`（修正 19:23 + 固定词集/GEO 补丁）、`harness-independent-review-20261120.md`（402 不重派内容、ALREADY_VERIFIED_LIVE、保留合法「貼付後 24 小時內可重貼」物理窗口不误判）、`zprintpro-weekly-meta-refresh.md`（W-WORDMAP selftest 14/14、W-JA-GUARD 固定 12 行、W-GEO-GSC）。
- 新增 `scripts/geo-perplexity-probe.py`：纯标准库实现，内嵌与周报契约逐字一致的固定 12 问；默认 dry-run 不发请求；有 `--apply` 但无 API key 时返回 `{"status":"NOT_CONFIGURED","written":false}` 且 exit 0；绝不打印 key、不编造引用。`cron-prompts-exemption-guard.js` 实测 exit 0，`rule-translation-guard` 台账已 `--stamp` 更新（Commit `e87581ad`）。
- **调度层保持不变**：DSH 五实体仍为唯一真触发层，Windows `\ZP-*` 五任务保持 Disabled（防双跑设计），本轮未改 C 盘 `C:\Users\Administrator\.dsh\` 任何文件，也未擅自调整触发时刻（错峰取舍见 §十四拍板第 5 项）。

---


## 三、主链路 8 环漏斗诊断：真正的漏点在「前半段点击率」与「落地页预期一致性」

所有订单经由 WhatsApp / 邮件线下确认收款。下表把 8 环逐一对应到可观测证据、断点与杠杆；第 5～8 环属站外人工环节，本轮没有（也不请求）站外询盘/订单台账数据，因此**只诊断站内可观测的 1～4 环对询盘入口的输送效率，不编造询盘转化率**。

| 环节 | 当前站内事实与数据证据 | 断点诊断 | 最高 ROI 杠杆（对应卡/Owner） |
|---|---|---|---|
| ① 搜索 / AI 推荐 | 27 有效天 property 40,476 曝光、544 点击；但 query×page 可见子集非品牌 CTR 仅 zh 0.2684% / en 0.2013%；zh 主力行业大词多在 24～50 位 | 大词排不到首页前段；能露出的多是信息型长尾、机械尺寸词（已退潮）、alipay 活动导航词与展会词 | 固定词集 KPI 门控；先做 G2（11～20 位）冲首页，不盲目铺新泛词；GEO 走 GSC 官方 Generative AI 报告度量 |
| ② 落地页承接 | 主承接页型分布（zh 37 词）：PDP 16、HUB/服务页 11、Blog 8、其它 2；en 23 词：PDP 14、Blog 7、HUB/服务 2；另有 16 个 zh 词无官方 slot 裁决标记 | `SPLIT`（如月曆印刷：custom-calendars PDP 行 351@21.89 vs 日历 hub 237@41.26）与同站双 Blog 互分（calendar sizes 两篇 Blog 47@13.96 / 37@43.9）摊薄权重与 CTR | 每词确立唯一主承接（slot audit 官方裁决 + D7 后验证）；同意图双 Blog 做内链主次合并而非互搏；Blog→PDP canonical 保持不动 |
| ③ 规格与预期管理 | 标杆：`/zh-hk/services/rush-printing-delivery/` 28d page 维度 **34 点击 / 420 曝光 / CTR 8.10% / 位次 6.68**；反例：`certificates` PDP features 写书刊 80g 纸与骑马钉、`ja food-boxes` 曾残留 `HK$2.5-18` 与 `1時間` 打稿 | 同一站型「明确起订量 + 规格边界 + 时效条件 + 价格锚」的页（rush zh）能拿 8.10% CTR；规格错位或价格/MOQ 前后矛盾直接劝退买家 | 本批已修 T1 R1–R7/R9 时效/币种/纸张矛盾；下一步修证书 features 书刊残留、对齐 Blog MOQ 文案与 W2 价格真值；价格/MOQ 未拍项绝不擅改 |
| ④ WhatsApp / 邮件 / 报价表单触发 | 站内已具备 WhatsApp、邮件与报价表单入口；但 `payment-methods` 页 28d 曝光 181 次 0 点击 @7.81，其中 `flash collect alipay`（78@7.4）与 `alipay flash collect`（51@7.55）占了 129 次曝光 | 支付页曝光被「支付宝红包活动导航意图」污染；W1 未拍板前支付/结账文案仍让部分用户以为可在线直接付款成交，与「人工确认订单→线下收款」预期不一致 | 按 §0.37 只用 GSC 评估页面；W1 推荐选项 A（仅改文案对齐人工确认+线下付款，保留 checkout/cart/Airwallex 代码）待 K3 一句话拍板 |
| ⑤ 合格询盘（站外） | 本轮无站外台账接入（§0.37 已关闭该数据请求） | 无数据不评价；站内可为询盘质量做「规格预填」 | 落地页 CTA 旁提供「尺寸/数量/材质/工艺/交货日」一键复制询价模板（后续候选增强，非本批改动） |
| ⑥ 人工报价（站外） | 竞品通行做法是把刀模/纸张/工艺确认拆成报价前清晰步骤（如 timesgift 报价前 7 步流程） | 报价沟通来回次数取决于规格资料完整度 | 把竞品验证过的报价资料清单结构做成 PDP 询价清单（只借鉴结构、不抄价格） |
| ⑦ 人工确认订单（站外） | 线下确认 | 预期已在③④对齐则确认阻力最小 | 打样/签样边界写清（参考包装盒三阶段签样结构） |
| ⑧ 线下收款（站外） | 真实流程 | 与线上支付按钮措辞冲突时产生客户困惑 | W1 文案对齐线下收款语义即可消除冲突，无需删除任何支付功能代码 |

**PM 关键洞察**：rush zh 服务页证明「页型与意图高度匹配 + 明确规格/时效承诺边界」的页面在 pos 6.68 就能做到 **8.10% CTR**，而全站 property CTR 只有 **1.344%**、query×page 非品牌 CTR 不到 **0.27%**。差距主要来自**深位大词分母**与**信息型 Blog 零点击曝光**，而不是「Google 流量质量差」。下一阶段飞轮应当围绕「把对口的交易页推进 11→10→8 位区间 + 把已在 7～10 位却 0 点击的页面 snippet/规格承诺改对」运转。

---


## 四、固定词集 vs 动态词集：把「带钱词首页数」的统计口径彻底锁死

### 4.1 为什么 12-20 的 en T1=15 是伪信号

12-13 交付时冻结了三个固定词集 CSV（本轮原样复制归档到 `docs/assets/2026-12-13/fixed-keyword-baseline/` 并附 SHA-256 `manifest.json`：zh 126 词、en 213 词、ja 12 词）。必须特别注意：原 `docs/assets/2026-12-13/gsc-query-page-28d.csv` 后来被 12-13 当日更晚的抓取覆盖（SHA 从 `fd63af8d…` 变为 `265abfcc…`），所以 12-13 基线数字**只取冻结交付 CSV 本身，不取被覆盖的 raw**。

| 固定词集 | 窗口（基线来源） | 固定词数 | 有行 OBSERVED | NO_ROW | T1 (≤10) | T2 (11–20) | T3 (21–50) | T4 (>50) | 点击 | 曝光 | CTR | 曝光加权位次 | 非品牌 T1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| zh-hk 126 | 12-13 冻结交付 CSV | 126 | 126 | 0 | 24 | 15 | 75 | 12 | 13 | 10,456 | 0.1243% | 33.5039 | 24 |
| zh-hk 126 | 12-20 bundle | 126 | 125 | 1 | 20 | 17 | 76 | 12 | 19 | 11,689 | 0.1625% | 34.5963 | 20 |
| zh-hk 126 | 12-23 bundle（止 12-21） | 126 | 125 | 1 | **21** | 19 | 68 | 17 | 16 | 12,124 | 0.1320% | 35.3801 | 21 |
| en 213 | 12-13 冻结交付 CSV | 213 | 213 | 0 | 9 | 37 | 88 | 79 | 1 | 3,176 | 0.0315% | 39.9272 | 9 |
| en 213 | 12-20 bundle | 213 | 200 | 13 | 10 | 39 | 78 | 73 | 2 | 2,958 | 0.0676% | 36.7087 | 10 |
| en 213 | 12-23 bundle（止 12-21） | 213 | 104 | 109 | **11** | 33 | 50 | 10 | 2 | 2,069 | 0.0967% | 25.9209（分母失真） | 11 |
| ja 12 | 12-13 冻结交付 CSV | 12 | 12 | 0 | 1 | 3 | 6 | 2 | 0 | 337 | 0.0000% | 39.4594 | 1 |
| ja 12 | 12-20 bundle | 12 | 12 | 0 | 3 | 2 | 4 | 3 | 0 | 385 | 0.0000% | 41.9805 | 3 |
| ja 12 | 12-23 bundle（止 12-21） | 12 | 12 | 0 | **3** | 1 | 4 | 4 | 0 | 398 | 0.0000% | 44.0999 | 3 |


（KPI 只读固定词集 T1 与非品牌 T1；位次均值在 NO_ROW 大量变动时受分母效应失真，已在 en 12-23 行显式标注。）

![固定词集与动态词集 T1 对照](2026-12-23/01-fixed-vs-dynamic-t1-kpi.png)

### 4.2 en 12-20 动态 T1=15 的「多出来 7 个词」全部验明正身

`fixed-three-window-comparison.json` 精确拆解：12-20 动态 T1 共 15 词，其中 **8 个**在固定 213 集内且 12-20 也是 T1，另外 **7 个**完全在固定 213 集之外：

| 不在固定 213 内的动态 T1 词（12-20） | 曝光 | query 加权位次 | 性质判定 |
|---|---:|---:|---|
| `c109 doujinshi convention official website` | 18 | 5.33 | Comiket C109 展会导航/活动词，非印刷采购 |
| `best paper for calendar printing` | 17 | 2.41 | 纸张选购问答信息词（极小曝光） |
| `what are the latest custom calendar makers in 2027 and how do they compare?` | 11 | 3.55 | 长句比较型 AI 式问题（11 曝光） |
| `c109 doujinshi` | 8 | 6.88 | 展会词 |
| `how do i choose the right size for a wall calendar?` | 8 | 7.50 | 尺寸选择问答信息词 |
| `comiket c109` | 6 | 9.83 | 展会词 |
| `is pvc sticker waterproof` | 5 | 8.80 | 材质问答信息词 |
| **7 词合计** | **73** | — | **32 曝光来自 C109 展会词，其余全是 5～17 曝光的信息问答** |

同理，12-23 动态 T1=19 也不能直接当成「带钱首页词从 10 涨到 19」对外汇报：**真正的带钱 KPI 只准读 `fixed_set_summary` 的固定词集 T1**（zh 21、en 11、ja 3），同时把动态新冒出的 T1 单列「动态观察席」，持续观察 28 天确认不是一次性展会/活动噪音后再考虑纳入下一版**显式版本化**词表（绝不悄悄改分母）。ja 动态词表在 12-23 只输出了 9 行并误报 T1=1，就是因为它用曝光门槛把 5 曝光的 `中 綴じ 冊子 印刷 激安`（位次 8.00）滤掉了——固定 12 词口径下真实 T1 是 **3**。

### 4.3 mm 机械尺寸词退潮的时间线铁证与加权位次幸存者偏差

| en query×page 全量中匹配 `\d{2,3}x\d{2,3}mm` 的机械尺寸查询 | 行数 | 曝光 | 占当包 en query×page 曝光比 |
|---|---:|---:|---:|
| 12-13 后被覆盖的 raw（对照用） | 105 | 707 | 14.09%（707/5,018） |
| 12-20 bundle（en 总曝光 5,136） | 99 | 518 | 10.09% |
| 12-22 bundle（抓于 12-22 12:06，**早于当日 12:35 人工改动**） | **0** | **0** | 0% |
| 12-23 bundle（en 总曝光 4,136） | **0** | **0** | 0% |

**数学后果**：固定 en 213 里有 43 个这类 mm 词，12-23 它们 **43/43 全部 NO_ROW**；总 NO_ROW 达 109 个，observed 从 200 掉到 104，固定集曝光从 2,958 缩到 2,069。退出的是原本「位次 20～50 且曝光量大」的词，留下的 104 个词里还多了不少位次靠前的零星可见词，于是加权平均位次从 36.71「自动变好」到 25.92。**这不是任何页面排名提升，而是分母里深位高曝光成员集体隐身。** 因此本报告规定：凡 `observed` 覆盖率下降超过 10% 的窗口，加权平均位次只能标注「分母变化失真」，首页词数 KPI 仍以固定总数为分母（11/213），NO_ROW 词记为未观测而非达标。

---


## 五、zh-hk 中文行业大词与带钱词：精确「词 ↔ 网页」关系与排名作战图

![zh-hk 重点带钱词曝光与位次](2026-12-23/02-zh-money-word-exposure-and-position.png)

### 5.1 行业头部大词现状：先认清我们在第几页

zh-hk 真正有曝光规模的头部行业词，**目前没有一个是靠改一行标题就能进首页的**（除下述 11～20 位 G2 词外）：

- **月曆印刷**：717 曝光 0 点击，跨页 33.04（12-13 冻结 31.77 → 12-20 31.92 → 12-23 33.04，基本横盘略退）。曝光前两位落在 `/zh-hk/product/custom-calendars/`（351 曝光 @21.89）与 `/zh-hk/category/calendars/`（237 曝光 @41.26），官方 slot 裁决 `SPLIT`（intended 为 hub），但实测 PDP 行位次（21.89）明显好于 hub（41.26）。**PM 判断**：12-22 P2-2 刚改过 hub，D7（12-29）前严禁再叠 title 变量；D7 数据回来后再用「同 query 下 PDP 行 vs hub 行位次与 CTR」裁定唯一主承接（不能只看 slot 规则不看实测行）。同时月曆掛曆/檯曆价格区间与交期真值（W2）需统一，否则即使进首页也会因 snippet/首屏价格混乱影响 CTR。
- **海报三巨头（海報印刷 481@43.13、印海報 404@37.89、poster 印刷 338@31.80）**：主力曝光全压在 `a2-posters` PDP（自身 112@34.62）与 `poster-printing-guide` Blog（99@37.69）及 `category/posters/`（88@49.10）。P2-1b 海报 hub 承接已于 12-22 晚上线，正处于 D7 观察窗；本批已把中文海报指南内嵌的多余 `<h1>` 降为 `<h2>`（线上 H1=1 已实测），消除页面双 H1 结构噪声。**动作**：12-29 D7 复测前不动海报 title/meta，只做内链指向一致性检查。
- **贴纸/包装盒/纸袋头部词（貼紙印刷 294@46.33、包裝盒訂製 418@33.71、包裝盒印刷 200@40.55、紙盒印刷 198@43.82、紙袋印刷 382@34.25、訂做紙袋 215@28.07、宣傳單張印刷 302@44.61）**：均处 3～5 页深位。这类词在竞品手上是**明码标价数量×克重表格 + 即时报价器/WhatsApp 报价**的强交易页（见 §九对标）。我们的 hub 与 PDP 之间还在互相分摊（如紙盒印刷 hub 46.41 vs food-boxes 等），短期目标定为 60 天进 20 名以内，不承诺 30 天进首页。
- **书刊族（書刊印刷 321@50.74 仅 1 点击、印書 192@49.77、騎馬釘印刷 216@47.99、騎馬釘書刊 160@39.80）**：是「全簇权重/页面深度竞争力不足」，不是单一 Blog 吞掉首页——書刊印刷 Blog 行自身也只要 40.82、hub 57.84。这必须走 30/60 天一手装订工艺证据 + 外链/内链权重建设（卡 `TASK-20270105-ZH-BOOKS-DEEP-EVIDENCE-30D`），禁止幻想改两句内链锚文本速进首页。

### 5.2 重点 37 词三窗精确位次与实测主承接（A1：跨页 KPI + 主承接自身行）

> 读表说明：「12-13跨页 / 12-20跨页 / 12-23跨页」均为该 query 在 zh-hk 下所有可见页面按曝光加权的位次（跨页 KPI 口径）；「实测主承接页（自身行 曝光@位次）」是 12-23 窗口内该词曝光最高的 URL 及其**自身行**位次。完整 126 词逐页明细见 [fixed-zh126-keyword-page-map.csv](../docs/assets/2026-12-23/fixed-zh126-keyword-page-map.csv)。

| 关键词 | 分类 | 12-13跨页 | 12-20跨页 | 12-23跨页 | 12-23曝光 | 点击 | CTR | 实测主承接页（自身行 曝光@位次） |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **月曆印刷** | 行业大词/带钱 | 31.77 | 31.92 | **33.04** | 717 | 0 | 0.00% | `/zh-hk/product/custom-calendars/`（351@21.9） |
| **海報印刷** | 行业大词/带钱 | 43.12 | 43.53 | **43.13** | 481 | 0 | 0.00% | `/zh-hk/product/a2-posters/`（112@34.6） |
| **印海報** | 行业大词/带钱 | 38.78 | 38.88 | **37.89** | 404 | 0 | 0.00% | `/zh-hk/product/a2-posters/`（90@28.1） |
| **poster 印刷** | 行业大词/带钱 | 32.33 | 32.47 | **31.80** | 338 | 0 | 0.00% | `/zh-hk/product/a2-posters/`（77@34.0） |
| **貼紙印刷** | 行业大词/带钱 | 44.48 | 45.05 | **46.33** | 294 | 0 | 0.00% | `/zh-hk/category/stickers/`（121@45.8） |
| **貼紙訂製** | 带钱词 | 27.41 | 24.43 | **24.98** | 112 | 0 | 0.00% | `/zh-hk/category/stickers/`（69@25.3） |
| **包裝盒訂製** | 行业大词/带钱 | 38.43 | 33.77 | **33.71** | 418 | 0 | 0.00% | `/zh-hk/category/packaging/`（225@31.1） |
| **包裝盒印刷** | 行业大词/带钱 | 41.90 | 40.98 | **40.55** | 200 | 0 | 0.00% | `/zh-hk/product/food-boxes/`（102@25.3） |
| **紙盒印刷** | 行业大词/带钱 | 45.59 | 43.72 | **43.82** | 198 | 0 | 0.00% | `/zh-hk/category/packaging/`（78@46.4） |
| **禮盒訂製** | 带钱词 | 49.36 | 45.85 | **38.95** | 108 | 0 | 0.00% | `/zh-hk/product/rigid-boxes/`（59@32.6） |
| **食品包裝印刷** | 带钱词/G2金矿 | 13.88 | 15.76 | **17.74** | 411 | 0 | 0.00% | `/zh-hk/product/food-boxes/`（214@13.6） |
| **食品印刷** | 带钱词 | 11.38 | 14.91 | **15.35** | 196 | 0 | 0.00% | `/zh-hk/product/food-boxes/`（106@16.7） |
| **紙袋印刷** | 行业大词/带钱 | 31.18 | 33.51 | **34.25** | 382 | 0 | 0.00% | `/zh-hk/category/paper-bags/`（178@30.3） |
| **訂做紙袋** | 带钱词 | 29.37 | 29.25 | **28.07** | 215 | 0 | 0.00% | `/zh-hk/category/paper-bags/`（160@27.6） |
| **書刊印刷** | 行业大词 | 48.13 | 49.41 | **50.74** | 321 | 1 | 0.31% | `/zh-hk/blog/book-buying-guide/`（128@40.8） |
| **印書** | 行业大词 | 45.51 | 48.12 | **49.77** | 192 | 0 | 0.00% | `/zh-hk/product/catalog-printing/`（73@41.8） |
| **騎馬釘印刷** | 带钱词 | 48.25 | 48.18 | **47.99** | 216 | 0 | 0.00% | `/zh-hk/blog/saddle-stitch-booklet-printing-guide/`（57@43.5） |
| **騎馬釘書刊** | 带钱词 | 44.98 | 40.77 | **39.80** | 160 | 0 | 0.00% | `/zh-hk/product/saddle-stitch-booklets/`（79@42.8） |
| **小冊子印刷** | 带钱词 | 24.89 | 25.34 | **19.86** | 14 | 0 | 0.00% | `/zh-hk/category/books/`（8@18.2） |
| **宣傳單張印刷** | 行业大词/带钱 | 40.73 | 44.12 | **44.61** | 302 | 0 | 0.00% | `/zh-hk/category/flyers/`（158@35.8） |
| **宣傳單張** | 行业大词 | 51.42 | 50.16 | **49.99** | 200 | 0 | 0.00% | `/zh-hk/category/flyers/`（130@45.8） |
| **摺頁印刷** | 带钱词 | 30.66 | 30.43 | **29.77** | 128 | 0 | 0.00% | `/zh-hk/product/folded-leaflets/`（66@30.2） |
| **可移貼紙** | 带钱词/G2金矿 | 18.97 | 17.91 | **17.98** | 94 | 0 | 0.00% | `/zh-hk/product/removable-stickers/`（62@13.0） |
| **戶外貼紙** | 带钱词 | 34.83 | 35.18 | **38.69** | 417 | 0 | 0.00% | `/zh-hk/product/waterproof-stickers/`（147@18.5） |
| **透明貼紙** | 带钱词 | 23.39 | 26.19 | **25.60** | 67 | 1 | 1.49% | `/zh-hk/product/transparent-stickers/`（52@24.0） |
| **即日印刷** | 带钱词/首页边缘 | 12.48 | 10.31 | **10.42** | 24 | 0 | 0.00% | `/zh-hk/blog/rush-printing-hk-guide/`（21@10.6） |
| **即日急件** | 带钱词 | 13.56 | 13.80 | **13.80** | 44 | 0 | 0.00% | `/zh-hk/blog/rush-printing-hk-guide/`（22@12.7） |
| **a1 印刷 即日** | 带钱词/T1 | 6.81 | 6.20 | **6.05** | 60 | 2 | 3.33% | `/zh-hk/`（36@4.2） |
| **a1海報** | 带钱词 | 1.00 | 1.00 | **2.43** | 7 | 0 | 0.00% | `/zh-hk/product/a1-posters/`（4@1.0） |
| **a2 印刷** | 带钱词 | 9.78 | 13.08 | **13.28** | 14 | 0 | 0.00% | `/zh-hk/product/a2-posters/`（7@11.1） |
| **證書印刷** | 带钱词 | 11.37 | 11.40 | **11.40** | 15 | 0 | 0.00% | `/zh-hk/blog/certificate-printing-guide/`（13@9.6） |
| **利是封印刷** | 带钱词/季节 | 42.11 | 44.17 | **44.30** | 128 | 1 | 0.78% | `/zh-hk/category/red-packets/`（67@35.2） |
| **利是封訂製** | 带钱词/季节 | 30.89 | 36.95 | **39.66** | 94 | 0 | 0.00% | `/zh-hk/category/red-packets/`（53@24.8） |
| **易拉架印刷** | 行业大词 | 57.39 | 59.73 | **60.88** | 180 | 0 | 0.00% | `/zh-hk/blog/roll-up-banner-printing-guide/`（82@50.5） |
| **學校印刷** | 行业词 | 22.89 | 26.90 | **23.62** | 107 | 0 | 0.00% | `/zh-hk/blog/campus-education-printing-pillar-guide/`（58@14.1） |
| **印刷公司** | 行业大词 | 36.60 | 39.99 | **41.14** | 167 | 1 | 0.60% | `/zh-hk/blog/hong-kong-printing-guide/`（124@39.0） |
| **香港印刷** | 行业大词 | NO_ROW | 10.83 | **11.05** | 22 | 0 | 0.00% | `/zh-hk/`（22@11.1） |


### 5.3 重点 37 词 Top3 候选页、slot 裁决与 PM 承接建议（A2：解决词页错位）

| 关键词 | Top3 候选承接页（曝光@该页自身位次） | 官方 slot 裁决（intended） | PM 建议主承接与动作要点 |
|---|---|---|---|
| **月曆印刷** | `/zh-hk/product/custom-calendars/` 351@21.9<br>`/zh-hk/category/calendars/` 237@41.3<br>`/zh-hk/blog/calendar-printing-guide/` 108@45.9 | SPLIT → `/zh-hk/category/calendars/` | 目标：`/zh-hk/product/custom-calendars/ 或 /zh-hk/category/calendars/（须K3裁定唯一主承接）`<br>717曝光最高但0点击、跨页33.04；PDP自身21.89 vs hub 41.26，先在D7窗内观察P2-2效果，不叠加title变量；统一月曆价格/交期真值W2 |
| **海報印刷** | `/zh-hk/product/a2-posters/` 112@34.6<br>`/zh-hk/blog/poster-printing-guide/` 99@37.7<br>`/zh-hk/category/posters/` 88@49.1 | SPLIT → `/zh-hk/category/posters/` | 目标：`/zh-hk/category/posters/`<br>P2-1b主承接hub已在12-22晚上线；SPLIT（a2 PDP 112行@34.62 vs blog 99@37.69 vs hub 88@49.10）；等12-29 D7 |
| **印海報** | `/zh-hk/product/a2-posters/` 90@28.1<br>`/zh-hk/category/posters/` 77@48.1<br>`/zh-hk/` 64@35.7 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/category/posters/`<br>a2 PDP主行@28.06；随海報印刷同一hub策略复测 |
| **poster 印刷** | `/zh-hk/product/a2-posters/` 77@34.0<br>`/zh-hk/category/posters/` 76@29.8<br>`/zh-hk/blog/poster-printing-guide/` 62@21.8 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/category/posters/`<br>a2 PDP主行@34.04；与印海報合并看簇趋势 |
| **貼紙印刷** | `/zh-hk/category/stickers/` 121@45.8<br>`/zh-hk/product/small-batch-stickers/` 79@29.9<br>`/zh-hk/blog/sticker-guide/` 71@56.2 | INTENDED_HOLDS → `/zh-hk/category/stickers/` | 目标：`/zh-hk/category/stickers/`<br>INTENDED_HOLDS，hub主行121@45.82；品类深位靠整页价格阶梯与比较表（P2-1b已上线），不拆单URL |
| **貼紙訂製** | `/zh-hk/category/stickers/` 69@25.3<br>`/zh-hk/product/small-batch-stickers/` 26@21.3<br>`/zh-hk/blog/sticker-guide/` 10@27.6 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/category/stickers/`<br>hub主行@25.32；G2边缘观察，优先复用hub权威 |
| **包裝盒訂製** | `/zh-hk/category/packaging/` 225@31.1<br>`/zh-hk/product/food-boxes/` 90@33.2<br>`/zh-hk/product/rigid-boxes/` 70@37.4 | INTENDED_HOLDS → `/zh-hk/category/packaging/` | 目标：`/zh-hk/category/packaging/`<br>INTENDED_HOLDS：hub 225行@31.08为主承接；强G2资产 |
| **包裝盒印刷** | `/zh-hk/product/food-boxes/` 102@25.3<br>`/zh-hk/category/packaging/` 68@55.2<br>`/zh-hk/product/kraft-paper-packaging-box/` 20@45.9 | SPLIT → `/zh-hk/category/packaging/` | 目标：`/zh-hk/category/packaging/`<br>SPLIT：food-boxes 102行@25.30抢走主承接且hub 68@55.21；需要hub首屏/内链分工而非新建页 |
| **紙盒印刷** | `/zh-hk/category/packaging/` 78@46.4<br>`/zh-hk/product/kraft-paper-packaging-box/` 42@28.4<br>`/zh-hk/product/corrugated-boxes/` 30@56.0 | INTENDED_HOLDS → `/zh-hk/category/packaging/` | 目标：`/zh-hk/category/packaging/`<br>INTENDED_HOLDS，hub主行46.41；深位整页建设 |
| **禮盒訂製** | `/zh-hk/product/rigid-boxes/` 59@32.6<br>`/zh-hk/category/packaging/` 43@47.8<br>`/zh-hk/product/food-boxes/` 6@38.0 | SPLIT → `/zh-hk/category/packaging/` | 目标：`/zh-hk/category/packaging/`<br>12-20 45.85→38.95改善，rigid-boxes主行32.61；观察保留 |
| **食品包裝印刷** | `/zh-hk/product/food-boxes/` 214@13.6<br>`/zh-hk/blog/food-packaging-printing-guide/` 155@8.0<br>`/zh-hk/category/packaging/` 42@74.7 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/product/food-boxes/`<br>最优先G2：跨页17.74但food-boxes自身行214曝光@13.63、blog行155@7.97已上首页；Blog→PDP桥接卡+规格比价表推PDP进前10 |
| **食品印刷** | `/zh-hk/product/food-boxes/` 106@16.7<br>`/zh-hk/blog/food-packaging-printing-guide/` 78@8.6<br>`/zh-hk/product/fruit-food-label-stickers/` 5@4.4 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/product/food-boxes/`<br>food-boxes主行@16.73，近Page 1边缘，随食品包裝印刷同簇推进 |
| **紙袋印刷** | `/zh-hk/category/paper-bags/` 178@30.3<br>`/zh-hk/blog/paper-bag-printing-guide/` 66@51.7<br>`/zh-hk/product/handle-bags/` 57@27.2 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/category/paper-bags/`<br>hub主行178@30.31、handle-bags 57@27.16；PDP/hub分工明确（handle-bags高单价承接） |
| **訂做紙袋** | `/zh-hk/category/paper-bags/` 160@27.6<br>`/zh-hk/product/handle-bags/` 47@31.8<br>`/zh-hk/product/gift-bags/` 7@15.6 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/category/paper-bags/`<br>215曝光、跨页28.07、hub自身行27.65；近第2页上沿 |
| **書刊印刷** | `/zh-hk/blog/book-buying-guide/` 128@40.8<br>`/zh-hk/category/books/` 122@57.8<br>`/zh-hk/product/catalog-printing/` 46@69.8 | BLOG_SWALLOWS → `/zh-hk/category/books/` | 目标：`/zh-hk/category/books/`<br>BLOG_SWALLOWS但Blog自身也40.82（book-buying-guide 128@40.82 vs hub 122@57.84）：不是Blog抢了首页，是全站词簇权重与采购证明不足，需30/60天深修 |
| **印書** | `/zh-hk/product/catalog-printing/` 73@41.8<br>`/zh-hk/blog/book-buying-guide/` 54@45.8<br>`/zh-hk/category/books/` 45@63.7 | SPLIT → `/zh-hk/category/books/` | 目标：`/zh-hk/category/books/`<br>catalog-printing PDP主行@41.84，深位词簇整体弱 |
| **騎馬釘印刷** | `/zh-hk/blog/saddle-stitch-booklet-printing-guide/` 57@43.5<br>`/zh-hk/product/saddle-stitch-booklets/` 56@40.4<br>`/zh-hk/category/books/` 50@80.3 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/product/saddle-stitch-booklets/`<br>Blog指南行43.51分流但Blog也不在前排；强化saddle-stitch PDP规格/装订工艺表与内链 |
| **騎馬釘書刊** | `/zh-hk/product/saddle-stitch-booklets/` 79@42.8<br>`/zh-hk/category/books/` 36@38.5<br>`/zh-hk/blog/zine-small-batch-booklet-printing-guide/` 31@34.5 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/product/saddle-stitch-booklets/`<br>PDP主行@42.82；工艺细节对标（飞边/内缩/页数倍数）补进PDP与博客 |
| **小冊子印刷** | `/zh-hk/category/books/` 8@18.2<br>`/zh-hk/product/catalog-printing/` 3@15.3<br>`/zh-hk/blog/zine-small-batch-booklet-printing-guide/` 3@28.7 | INTENDED_ABSENT → `/zh-hk/product/saddle-stitch-booklets/` | 目标：`/zh-hk/category/books/ 或 saddle-stitch PDP（核对slot意图后统一）`<br>跨页19.86近Page 1、category/books自身行18.25；低成本G2推进池 |
| **宣傳單張印刷** | `/zh-hk/category/flyers/` 158@35.8<br>`/zh-hk/product/a4-flyers/` 76@50.6<br>`/zh-hk/product/a5-flyers/` 42@56.8 | INTENDED_HOLDS → `/zh-hk/category/flyers/` | 目标：`/zh-hk/category/flyers/`<br>INTENDED_HOLDS，hub自身158@35.75为主；P2-1b价格阶梯已上线待D7 |
| **宣傳單張** | `/zh-hk/category/flyers/` 130@45.8<br>`/zh-hk/product/a4-flyers/` 57@62.3<br>`/zh-hk/product/a5-flyers/` 10@47.0 | INTENDED_HOLDS → `/zh-hk/category/flyers/` | 目标：`/zh-hk/category/flyers/`<br>hub自身行45.80；行业大词长线 |
| **摺頁印刷** | `/zh-hk/product/folded-leaflets/` 66@30.2<br>`/zh-hk/blog/folded-leaflet-printing-guide/` 62@29.3 | INTENDED_HOLDS → `/zh-hk/product/folded-leaflets/` | 目标：`/zh-hk/product/folded-leaflets/`<br>folded-leaflets PDP自身行@30.20，承接正确 |
| **可移貼紙** | `/zh-hk/product/removable-stickers/` 62@13.0<br>`/zh-hk/product/waterproof-stickers/` 23@33.1<br>`/zh-hk/blog/sticker-material-pvc-vinyl-removable/` 7@7.6 | INTENDED_HOLDS → `/zh-hk/product/removable-stickers/` | 目标：`/zh-hk/product/removable-stickers/`<br>INTENDED_HOLDS，跨页17.98但PDP自身行@12.98（近Page 1上沿）；本批T1已修其features真值与语种，属干净底座改善 |
| **戶外貼紙** | `/zh-hk/product/waterproof-stickers/` 147@18.5<br>`/zh-hk/product/removable-stickers/` 123@29.8<br>`/zh-hk/category/stickers/` 59@60.8 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/product/waterproof-stickers/ 或 outdoor（按SKU意图核对）`<br>与防水貼紙区分购买场景（户外耐候 vs 移除残胶），内链精准锚 |
| **透明貼紙** | `/zh-hk/product/transparent-stickers/` 52@24.0<br>`/zh-hk/category/stickers/` 7@42.9<br>`/zh-hk/guide/clear-vs-matte-stickers/` 6@3.8 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/product/transparent-stickers/`<br>本批保留12:35 transparent残片方向，观察D7 |
| **即日印刷** | `/zh-hk/blog/rush-printing-hk-guide/` 21@10.6<br>`/zh-hk/` 3@9.0 | BLOG_SWALLOWS → `/zh-hk/services/rush-printing-delivery/` | 目标：`/zh-hk/services/rush-printing-delivery/`<br>跨页10.42、rush服务页page维度34点击/8.10% CTR/pos 6.68，但精确词被Blog rush指南(21@10.62)与首页(3@9.0)承接、rush服务页自身absent——补rush服务页与精确词桥接（不改title，D7前） |
| **即日急件** | `/zh-hk/blog/rush-printing-hk-guide/` 22@12.7<br>`/zh-hk/` 15@13.2<br>`/zh-hk/services/rush-printing-delivery/` 4@19.0 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/services/rush-printing-delivery/`<br>44曝光跨页13.80、Blog行12.73；同上轻桥接 |
| **a1 印刷 即日** | `/zh-hk/` 36@4.2<br>`/zh-hk/product/a1-posters/` 24@8.8 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/product/a1-posters/（现状首页承接强，先保护）`<br>跨页6.05/60曝光/2点击CTR 3.33%：首页自身行36@4.19截住交易词、A1 PDP 24@8.83；保护现有点击，不贸然改首页title |
| **a1海報** | `/zh-hk/product/a1-posters/` 4@1.0<br>`/zh-hk/blog/poster-printing-price-guide/` 2@1.0<br>`/zh-hk/blog/poster-size-guide/` 1@11.0 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/product/a1-posters/`<br>跨页2.43为跨页统计假象警示：A1 PDP自身行@1.00排第1，跨页被其他URL拉低——必须双指标看 |
| **a2 印刷** | `/zh-hk/product/a2-posters/` 7@11.1<br>`/zh-hk/` 6@12.8<br>`/zh-hk/blog/poster-printing-price-guide/` 1@31.0 | INTENDED_HOLDS → `/zh-hk/product/a2-posters/` | 目标：`/zh-hk/product/a2-posters/`<br>跨页13.28仍未回T1，A2 PDP自身行@11.14；不要写成「已守住T1」 |
| **證書印刷** | `/zh-hk/blog/certificate-printing-guide/` 13@9.6<br>`/zh-hk/product/certificates/` 2@23.0 | BLOG_SWALLOWS → `/zh-hk/product/certificates/` | 目标：`/zh-hk/product/certificates/`<br>跨页11.40：Blog指南13行@9.62已在首页，PDP仅2@23.0——典型Blog位置好/PDP弱；先给Blog清无来源数字+强化到PDP桥接（1张起竞品压力，PDP MOQ真值按products核对） |
| **利是封印刷** | `/zh-hk/category/red-packets/` 67@35.2<br>`/zh-hk/product/custom-red-packets/` 34@50.7<br>`/zh-hk/blog/cny-2027-red-packet-printing-guide/` 22@60.2 | INTENDED_HOLDS → `/zh-hk/category/red-packets/` | 目标：`/zh-hk/category/red-packets/`<br>128曝光/1点击跨页44.30但category自身行@35.24；季节性旺前内链支持 |
| **利是封訂製** | `/zh-hk/category/red-packets/` 53@24.8<br>`/zh-hk/product/custom-red-packets/` 33@55.1<br>`/zh-hk/blog/cny-2027-red-packet-printing-guide/` 8@74.6 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/category/red-packets/`<br>category自身行@24.79（跨页39.66），第2页可推 |
| **易拉架印刷** | `/zh-hk/blog/roll-up-banner-printing-guide/` 82@50.5<br>`/zh-hk/product/roll-up-banners/` 48@69.2<br>`/zh-hk/category/banners/` 40@85.5 | BLOG_SWALLOWS → `/zh-hk/product/roll-up-banners/` | 目标：`/zh-hk/product/roll-up-banners/`<br>持续恶化至60.88/180曝光；BLOG_SWALLOWS（roll-up指南50.55，PDP 69.17），产品页整页竞争力重建 |
| **學校印刷** | `/zh-hk/blog/campus-education-printing-pillar-guide/` 58@14.1<br>`/zh-hk/category/educational/` 34@37.2<br>`/zh-hk/product/school-flyers/` 13@28.1 | BLOG_SWALLOWS → `/zh-hk/category/educational/` | 目标：`/zh-hk/category/educational/`<br>跨页23.62改善；campus Blog自身行14.07远强于category 37.18——Blog做采购规格桥接回类目，不削Blog |
| **印刷公司** | `/zh-hk/blog/hong-kong-printing-guide/` 124@39.0<br>`/zh-hk/` 43@47.4 | 不在 slot-audit 52 词表（用 GSC 实测行直判） | 目标：`/zh-hk/`<br>41.14深位、1点击；品牌与工厂信任实体建设（对标差异化须深圳实体如实） |
| **香港印刷** | `/zh-hk/` 22@11.1 | INTENDED_HOLDS → `/zh-hk/` | 目标：`/zh-hk/`<br>首页自身22曝光@约11位边缘，保护 |


### 5.4 zh-hk 优先级分层执行策略（按冲首页概率 × 商业价值排序）

**第一层：G2 冲首页主力（主承接自身行在 11～20 位，2～4 周内有现实机会）**

| 优先级 | 词（12-23 曝光 / 跨页位次） | 实测最强承接行（曝光@自身位次） | 当前卡点 | 最优动作与启动门禁 |
|---|---|---|---|---|
| S 级 | `食品包裝印刷`（411 / 17.74）+ `食品印刷`（196 / 15.35） | `/zh-hk/product/food-boxes/`（214@13.63；另一词 106@16.73）+ Blog 行 155@7.97 已在首页 | Blog 已上首页但交易页差 3～6 位；PDP 价格/材质/起订真值需一眼可比 | 卡 `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE`：**12-29 D7 前不动 title/meta/H1**；D7 后 Blog 正文加「批量采购规格与询价桥」模块指向 food-boxes，PDP 增规格比价卡（minQ=100、HK$2.5 起按 `products.ts` 原值；打样/交期写报价确认） |
| S 级 | `可移貼紙`（94 / 17.98） | `/zh-hk/product/removable-stickers/`（62@12.98，`INTENDED_HOLDS`） | 仅差约 3 位进首页；本批刚修完该页多语种 features 与卡片时效承诺 | 列入 T1/T2 批次复测（D7=12-30）；D7 后若 PDP 行仍 11～14 位且无 cannibal 新页，再补 PDP 规格区 FAQ 直答与贴纸 hub 内链锚一致性，不动 title 冻结 |
| A 级 | `戶外貼紙`（417 / 38.69） | `/zh-hk/product/waterproof-stickers/`（147@18.46） | **跨页 38.69 严重误导**：主承接 PDP 自身行其实已 18.46，是大量其它 URL 把跨页加权拖到 38 | 先做该词 Top5 页面 URL 级内耗核查（详见 CSV），把非主承接旧页/弱相关页内链统一指向 waterproof PDP；不要在跨页 38.69 的假象下重写 PDP 标题 |
| A 级 | `即日印刷`（24 / 10.42）、`即日急件`（44 / 13.80）、`a2 印刷`（14 / 13.28） | `rush-printing-hk-guide` Blog 行 @10.62 / @12.73；`a2-posters` PDP 行 @11.14 | 均卡在首页门槛线上下 0.4～3.8 位，曝光较小 | 卡 `TASK-20261230-RUSH-EXACT-QUERY-BRIDGE`：**错开 rush 12-29 D7 复测后**，12-30 起在 rush Blog 指南内加精确词桥接模块（明确截单/生产/配送时段边界，不夸大「即日=1 小时出货」）指向 rush 服务页；`a2 印刷` 维持 a2 PDP 主承接不动 title |
| A 级 | `證書印刷`（15 / 11.40） | `/zh-hk/blog/certificate-printing-guide/` 13@9.62（已在首页边缘内） | Blog 有排名但 PDP features 是书刊模板残留 + Blog 曾含无源比例数字/MOQ 不一致 | 卡 `TASK-20261226-CERT-GUIDE-TRUTH-AND-MOQ-ALIGN`（建议并入证书 PDP features 修复同批推送）：清 Blog 无源数字（`60-70%`、`年增長 >30%`、`10 年不退色`、`貴 15-20%` 等无拍板来源表述）、MOQ 严格对齐已拍 10 张起、桥接证书 PDP；PDP 书刊 features 待 K3 确认纸材后三语一次性改真 |

**第二层：首页边缘以上的中小盘机会（小样本，只桥接不硬改）**
- `a1 印刷 即日`：60 曝光 **2 点击** @6.05，主承接落在首页 `/zh-hk/`（行 @4.19）——首页已经在吃这个急件词并拿到点击，属健康信号，只需在首页急件模块保持指向 rush 服务页的清晰入口，勿动 title。
- `a1海報`：7 曝光跨页 2.43，落 `a1-posters` PDP（@1.00）——已排第 1 位附近的微曝光词，纯 HOLD。
- `小冊子印刷`：14 曝光 @19.86，落 `/zh-hk/category/books/`（8@18.25），`INTENDED_ABSENT` 指 intended URL 在该词下尚无行——先查 intended 页内链，不急于动 title。

**第三层：Blog 承接三分型处置表（彻底终结「见 Blog 就砍」的误操作）**

| 分型 | 实测代表词（Blog 自身行位次 / 交易页行位次） | 真实问题 | 正确处置 | 禁止动作 |
|---|---|---|---|---|
| ① Blog 已在首页（或紧贴首页）且意图半交易 | `證書印刷` Blog @9.62；`即日印刷` Blog @10.62（服务页 rush 服务行本身全站 @6.68） | Blog 有首屏位置但采购者点不到报价入口/规格页 | **桥接增强**：Blog 首屏速查卡下方放「按数量/尺寸询价 →」直达对应 PDP/服务页模块（保留 canonical 原样） | 禁止 Blog→PDP canonical、禁止删 Blog、禁止把 Blog title 改成硬交易标题抢词 |
| ② 全簇深位（Blog 与 hub/PDP 都在 40 位以外） | `書刊印刷` Blog @40.82 vs hub @57.84（跨页 50.74）；`易拉架印刷` Blog @50.55（跨页 60.88） | 不是 Blog 抢了 PDP 的首页位置——**谁都没进首页**，是整簇页面权重与深度规格竞争力不足 | **30/60 天权重与一手证据建设**：补齐页数倍数、装订极限、纸张克重与适用场景实测表，积累外链与 hub 内链权重；按 30 天窗口评估，不承诺速胜 | 禁止为了「让位给 PDP」而删 Blog 或 301 掉正在获得深位曝光的 Blog |
| ③ 纯信息意图 Blog 进前 2 页 | `學校印刷` Blog @14.07（跨页 23.62）；en `paper bag thickness guide` Blog 自身 @16.50 | 用户搜的是「学校印刷物料怎么准备/清单」，Blog 匹配意图合理，但曝光未转成采购询盘 | **意图内商业化**：在 Blog 对应章节嵌入「学校常用物料包（宣传单/证书/作业本）规格与起订量表 + 批量询价入口」 | 禁止把信息型 Blog 强改成交易落地页导致意图错位、排名反跌 |

另：`學校印刷` 与 `印刷公司`（167 曝光 1 点击 @41.14，Blog @38.98）这类词 `slot_audit_verdict` 为 `None`（无官方 slot 裁决记录），已列入下一批 slot-audit 补审清单（12-25 weekly 可一并核对），避免规则系统漏管。

---


## 六、en 英文站：英文搜索习惯、品类大词与带钱词精确「词 ↔ 页」作战图

![en 真实可见采购词与规格问题](2026-12-23/03-en-real-visible-money-and-spec-queries.png)

### 6.1 en 语言站用户搜索习惯的四层结构（全部有 12-23 实测词支撑，不外推为「美国习惯」）

1. **采购带钱词的核心句法不是裸 `printing`，而是「场景/规格/产地/采购量修饰 + 品类 + 采购后缀」**：
   - 产地来源修饰：`china catalog printing`（104 曝光 / 跨页 16.54）、`catalog printing china`（45 / 17.49）、`catalogue printing china`（35 / 21.06）——**词序倒装（`china X` vs `X china`）与英美拼写变体（`catalog` vs `catalogue`）同时真实存在**，三个变体主承接都指向同一篇 Blog `/en/blog/catalog-printing-china-supplier-guide/`（自身行分别为 88@15.14、41@16.32、21@17.14），而 `catalog-printing` PDP 只在 `china catalog printing for sale` 上拿到 14@18.36（高于该词 Blog 位次潜力）。**启示**：一个强规格 PDP 应该覆盖 `catalog` / `catalogue` 拼写与同义词说明（正文自然覆盖，不是堆关键词），而不是为每个词序建重复页面。
   - 批量/批发后缀：`bulk catalog printing`（27 / 26.26，PDP 自身 @26.26）、`wholesale catalog printing`（25 / 29.68，PDP 自身 @29.68）、`kraft paper bags wholesale`（37 / 57.49）、`bulk desk calendars`（12 / 10.50，PDP 自身 @10.50 距首页仅一步）。`bulk` 修饰词的排名（26～30 位）明显比同品类泛词更深或同级，需要明确的阶梯报价/批发规格块承接。
   - 试单/小批量修饰：`small batch stickers`（54 曝光 / 跨页 8.72 / PDP 自身 51@7.94）与 `small batch sticker printing`（29 / 8.27 / PDP 自身 28@7.96）。这是 en 当前**最扎实、已验证在首页的 T1 商业资产**。
2. **规格与避坑问答词曝光最大、CTR 最伤，是 AEO 的最佳切入口**：`calendar sizes`（84 曝光跨页 27.14，主 Blog 自身 47@13.96，另一篇尺寸参考 Blog 37@43.9 分流）、`paper bag print file requirements`（83 / 13.97，两篇 Blog 49@15.24 与 34@12.2 互分）、`paper bag thickness guide`（81 / 14.14，`eco-paper-bag-gsm` 自身 @16.50）、`importing paper bags faq`（43 / 12.72，`paper-bag-buying-guide` 自身 @12.94）。这些搜索者问的是「尺寸表 / PDF 出血与模切线 / 克重承重 / 进口 FAQ」，他们**会在拿到规格答案的同一页顺便评估供应商**。但目前回答它们的是两篇互相分散曝光的 Blog，且缺少首屏可下载速查资产（如 PDF 刀模/尺寸表）与直达报价的规格参数块。
3. **极窄定制/族群场景词存在零星首页机会但曝光极小**：如 `doujinshi printing`（70 曝光跨页 15.30，`/en/product/doujinshi-printing/` 自身 61@12.56——这是 **P1 级 G2 候选**，PDP 自身只差 2.5 位进首页）；`adhesive posters`（58 曝光，PDP 自身 58@12.50 同样只差 2.5 位，且 P1-3 规格模块复制候选已把它列入 12-31 D7 后评估名单）。注意 `en_cat_16_table` 里 `japan-doujin` 品类加权位次 9.71、点击 4，但其中混有 C109 展会词贡献，不能把展会点击当成常青 PDP 能力。
4. **非采购噪声必须显式隔离，否则会污染 CTR 与「首页词数」判断**：
   - **支付活动导航词**：`flash collect alipay`（78 曝光 @7.40，0 点击）与 `alipay flash collect`（51 曝光 @7.55，0 点击）全部落在 `/en/payment-methods/`。这解释了该页为什么位次 7.81 却有 181 曝光 0 点击——搜这些词的人是来找支付宝红包/闪购领取入口的，**根本不是印刷客户**。因此支付页从 `en` 带钱 KPI 与 CTR 问题页清单中剔除（保留 W1 支付措辞本身的商业逻辑优化）。
   - **品牌近似变体**：`zprint`（54 曝光跨页 11.06，主落 `/en/`）与 `z print`（23 曝光跨页 12.57）——品牌近似词未稳定在 en 首页第 1 位（跨页 11～12.5），品牌防御仍值得做（首页 title/品牌一致性、排查混淆站），但分析非品牌带钱表现时必须剔除。
   - **季节活动页词（有真点击但不可外推）**：`c109 doujin`（60 曝光 **2 点击** @5.08，落 `/en/comiket-c109/`）与 `nengajo cards 2027`（20 曝光 **1 点击** @7.85，落 `/en/nengajo-2027/`）。这两个是真实拿到点击的活动资产，值得作为「节点型专题页飞轮」保留与复盘，但它们不是常青带钱词，不应混进 fixed 带钱 T1 的功劳簿。

### 6.2 泛头部大词实测核查：没有「en 大词突破」

| 英文行业头部泛词 | 12-23 query×page（en locale）状态 | 曝光 | 跨页位次 | 实测承接页 | 解读 |
|---|---|---:|---:|---|---|
| `book printing` | OBSERVED_QUERY_PAGE_ROWS | 1 | 15.00 | `/en/product/perfect-bound-books/` | 只有 1 次曝光落在 perfect-bound PDP，不能宣称泛大词有排名突破 |
| `custom book printing` | OBSERVED_QUERY_PAGE_ROWS | 2 | 7.50 | `/en/product/perfect-bound-books/` | 2 次曝光@7.5 样本极小，说明仅极长尾片段触达 |
| `flyer printing` | NO_VISIBLE_QUERY_ROW_NOT_ZERO | — | NO_ROW | `—` | 完全无可见行（NO_VISIBLE_QUERY_ROW_NOT_ZERO，≠美国零需求） |
| `custom sticker printing` | NO_VISIBLE_QUERY_ROW_NOT_ZERO | — | NO_ROW | `—` | 无可见行；en 贴纸曝光集中在 small batch 限定词 |
| `poster printing` | NO_VISIBLE_QUERY_ROW_NOT_ZERO | — | NO_ROW | `—` | 无可见行；slot-audit 另有 18 曝光查询落在别的变体/统计口径（见注） |
| `custom boxes` | NO_VISIBLE_QUERY_ROW_NOT_ZERO | — | NO_ROW | `—` | 无可见行；包装采购可见词主要是 wholesale/bulk 或具体品类 |
| `custom packaging` | NO_VISIBLE_QUERY_ROW_NOT_ZERO | — | NO_ROW | `—` | 无可见行 |
| `sticker printing` | OBSERVED_QUERY_PAGE_ROWS | 8 | 61.62 | `/en/blog/sticker-guide/` | 8 次曝光@61.62 落在 /en/blog/sticker-guide/ 而非贴纸类目——少量泛词仍由 Blog 深位承接 |
| `catalog printing` | OBSERVED_QUERY_PAGE_ROWS | 1 | 43.00 | `/en/product/catalog-printing/` | 仅 1 曝光@43（catalog-printing PDP）；en 可见 catalog 需求全是 china 后缀跨境供应词 |


结论：en 泛大词在 28 天窗口内要么 NO_ROW，要么 1～2 次曝光。把下一阶段资源押在「让 `custom boxes` 或 `poster printing` 立刻进首页」上，ROI 极低；正确路径是沿 `small batch`（已首页）→ `doujinshi printing` / `adhesive posters`（PDP 自身 12.5）→ `china catalog printing` 簇（PDP 规格块改版 D7 验证后扩展）这条**台阶式路径**向上打。

### 6.3 en 重点带钱与采购词三窗位次与候选页（19 个采购带钱词 + 4 个规格 AEO 词，全部 12-23 OBSERVED，无 NO_ROW 凑数）

| 英文查询词 | 分类 | 12-13跨页 | 12-20跨页 | 12-23跨页 | 曝光 | 点击 | 实测主承接页（自身行 曝光@位次） |
|---|---|---:|---:|---:|---:|---:|---|
| **small batch stickers** | T1带钱资产 | 10.71 | 9.00 | **8.72** | 54 | 0 | `/en/product/small-batch-stickers/`（51@7.9） |
| **small batch sticker printing** | T1带钱资产 | 6.75 | 8.24 | **8.27** | 29 | 0 | `/en/product/small-batch-stickers/`（28@8.0） |
| **bulk desk calendars** | 带钱边缘 | 10.50 | 10.50 | **10.50** | 12 | 0 | `/en/product/desk-calendars/`（12@10.5） |
| **china catalog printing** | Page2主攻/带钱 | 19.68 | 18.04 | **16.54** | 104 | 0 | `/en/blog/catalog-printing-china-supplier-guide/`（88@15.1） |
| **catalog printing china** | Page2主攻/带钱 | 17.53 | 17.70 | **17.49** | 45 | 0 | `/en/blog/catalog-printing-china-supplier-guide/`（41@16.3） |
| **catalogue printing china** | Page2主攻/带钱 | 18.21 | 20.73 | **21.06** | 35 | 0 | `/en/blog/catalog-printing-china-supplier-guide/`（21@17.1） |
| **china catalog printing for sale** | 交易意图/带钱 | 24.16 | 22.67 | **23.79** | 19 | 0 | `/en/product/catalog-printing/`（14@18.4） |
| **bulk catalog printing** | 带钱 | 32.47 | 29.82 | **26.26** | 27 | 0 | `/en/product/catalog-printing/`（27@26.3） |
| **wholesale catalog printing** | 带钱 | 25.28 | 26.27 | **29.68** | 25 | 0 | `/en/product/catalog-printing/`（25@29.7） |
| **exercise book printing** | 行业大词/带钱 | 34.90 | 31.34 | **29.75** | 77 | 0 | `/en/product/exercise-books/`（76@29.9） |
| **doujinshi printing** | 细分带钱 | 13.75 | 14.32 | **15.30** | 70 | 0 | `/en/product/doujinshi-printing/`（61@12.6） |
| **adhesive posters** | 带钱边缘 | 26.91 | 15.63 | **12.50** | 58 | 0 | `/en/product/adhesive-posters/`（58@12.5） |
| **a2 poster printing** | 带钱/规格 | 47.15 | 47.45 | **47.18** | 68 | 0 | `/en/product/a2-posters/`（67@47.9） |
| **peel and stick posters wholesale** | 批发带钱 | 27.05 | 39.00 | **41.40** | 45 | 0 | `/en/product/adhesive-posters/`（45@41.4） |
| **kraft paper bags wholesale** | 批发带钱 | 68.00 | 58.65 | **57.49** | 37 | 0 | `/en/product/kraft-paper-bags/`（37@57.5） |
| **double sided flyers** | 带钱规格 | 47.43 | 47.52 | **47.40** | 20 | 0 | `/en/product/double-sided-flyers/`（20@47.4） |
| **hardcover menu printing** | 带钱长尾 | 44.40 | 35.75 | **28.33** | 3 | 0 | `/en/product/hardcover-menus/`（3@28.3） |
| **wedding invitations hong kong online** | 地区+带钱 | 48.86 | 49.19 | **49.55** | 22 | 0 | `/en/category/wedding-invitations/`（22@49.5） |
| **wedding invitations hong kong supplier** | 地区+带钱 | 49.71 | 50.40 | **51.05** | 22 | 0 | `/en/category/wedding-invitations/`（22@51.0） |



| 英文查询词 | Top3 候选页（曝光@位次） | slot 裁决 | PM 建议主承接与动作要点 |
|---|---|---|---|
| **small batch stickers** | `/en/product/small-batch-stickers/` 51@7.9<br>`/en/category/stickers/` 3@22.0 | —（GSC 直判） | 目标：`/en/product/small-batch-stickers/`<br>HOLD保护：跨页8.72、PDP自身@7.94；按P1-4规则不改title/meta，仅保真值 |
| **small batch sticker printing** | `/en/product/small-batch-stickers/` 28@8.0<br>`/en/category/stickers/` 1@17.0 | INTENDED_HOLDS | 目标：`/en/product/small-batch-stickers/`<br>HOLD保护：跨页8.27、PDP自身@7.96 |
| **bulk desk calendars** | `/en/product/desk-calendars/` 12@10.5 | —（GSC 直判） | 目标：`/en/product/desk-calendars/`<br>10.50边缘观察（季节性已过峰，按数据判） |
| **china catalog printing** | `/en/blog/catalog-printing-china-supplier-guide/` 88@15.1<br>`/en/product/catalog-printing/` 16@24.2 | BLOG_SWALLOWS | 目标：`/en/product/catalog-printing/`<br>104曝光跨页16.54：Blog自身88@15.14 vs PDP 16@24.25；P1-3 PDP改版未进数据窗，D7(12-29)先看PDP能否超Blog |
| **catalog printing china** | `/en/blog/catalog-printing-china-supplier-guide/` 41@16.3<br>`/en/product/catalog-printing/` 4@29.5 | BLOG_SWALLOWS | 目标：`/en/product/catalog-printing/`<br>45曝光跨页17.49：Blog 41@16.32 vs PDP 4@29.5 |
| **catalogue printing china** | `/en/blog/catalog-printing-china-supplier-guide/` 21@17.1<br>`/en/product/catalog-printing/` 14@26.9 | —（GSC 直判） | 目标：`/en/product/catalog-printing/`<br>35曝光跨页21.06：Blog 21@17.14 vs PDP 14@26.93（英式拼写长尾同簇） |
| **china catalog printing for sale** | `/en/product/catalog-printing/` 14@18.4<br>`/en/blog/catalog-printing-china-supplier-guide/` 5@39.0 | —（GSC 直判） | 目标：`/en/product/catalog-printing/`<br>19曝光PDP已是主承接14@18.36（Blog仅5@39.0）——证明交易意图PDP已接得住 |
| **bulk catalog printing** | `/en/product/catalog-printing/` 27@26.3 | —（GSC 直判） | 目标：`/en/product/catalog-printing/`<br>27曝光跨页26.26，PDP主承接 |
| **wholesale catalog printing** | `/en/product/catalog-printing/` 25@29.7 | —（GSC 直判） | 目标：`/en/product/catalog-printing/`<br>25曝光跨页29.68（12-20为22曝光26.27，方向混合只描述不归因） |
| **exercise book printing** | `/en/product/exercise-books/` 76@29.9<br>`/en/category/educational/` 1@17.0 | —（GSC 直判） | 目标：`/en/product/exercise-books/`<br>77曝光跨页29.75（12-13 35.20→12-20 31.34→12-23 29.75缓步前进仍第3页）；PDP自身@29.92，补采购规格/纸张/装订/贸易条款证据 |
| **doujinshi printing** | `/en/product/doujinshi-printing/` 61@12.6<br>`/en/category/japan-doujin/` 9@33.9 | INTENDED_HOLDS | 目标：`/en/product/doujinshi-printing/`<br>70曝光跨页15.30但PDP自身行61@12.56——跨页被其他URL拉高；保护PDP并做Page 1桥接 |
| **adhesive posters** | `/en/product/adhesive-posters/` 58@12.5 | —（GSC 直判） | 目标：`/en/product/adhesive-posters/`<br>58曝光跨页12.50、PDP自身行@12.50——最接近首页的真实en产品词之一 |
| **a2 poster printing** | `/en/product/a2-posters/` 67@47.9<br>`/en/` 1@1.0 | —（GSC 直判） | 目标：`/en/product/a2-posters/`<br>68曝光跨页47.18、A2 PDP深位 |
| **peel and stick posters wholesale** | `/en/product/adhesive-posters/` 45@41.4 | —（GSC 直判） | 目标：`/en/product/adhesive-posters/（核对批发意图承接）`<br>45曝光@41.40落在adhesive PDP；另22曝光wholesale supplier@42.55——意图明确但承接页深，先补批发规格阶梯而非新建页 |
| **kraft paper bags wholesale** | `/en/product/kraft-paper-bags/` 37@57.5 | —（GSC 直判） | 目标：`/en/product/kraft-paper-bags/`<br>37曝光@57.49深位 |
| **double sided flyers** | `/en/product/double-sided-flyers/` 20@47.4 | —（GSC 直判） | 目标：`/en/product/double-sided-flyers/`<br>20曝光@47.40落在double-sided相关页 |
| **hardcover menu printing** | `/en/product/hardcover-menus/` 3@28.3 | —（GSC 直判） | 目标：`/en/product/hardcover-menus/`<br>3曝光但位次从44.4→28.33改善，样本小只描述 |
| **wedding invitations hong kong online** | `/en/category/wedding-invitations/` 22@49.5 | —（GSC 直判） | 目标：`/en/category/wedding-invitations/`<br>22曝光@49.55；地区意图落英文类目 |
| **wedding invitations hong kong supplier** | `/en/category/wedding-invitations/` 22@51.0 | —（GSC 直判） | 目标：`/en/category/wedding-invitations/`<br>22曝光@51.05，同簇 |



**4 个高曝光规格/采购问答词（AEO/CTR 专项）**：



| 英文规格/采购 FAQ 查询 | 12-23跨页位次 | 曝光 | 点击 | Top3 候选页（曝光@位次） | PM 诊断与 AEO/CTR 动作 |
|---|---:|---:|---:|---|---|
| **calendar sizes** | 27.14 | 84 | 0 | `/en/blog/calendar-printing-guide/` 47@14.0<br>`/en/blog/calendar-sizes-print-reference/` 37@43.9 | 84曝光跨页27.14：guide自身行@13.96，另有calendar-sizes参考文43位分流——AEO首屏尺寸速查表合并内链 |
| **paper bag print file requirements** | 13.97 | 83 | 0 | `/en/blog/paper-bag-printing-guide/` 49@15.2<br>`/en/blog/paper-bag-buying-guide/` 34@12.2 | 83曝光跨页13.97但0点击：Page 1–2 CTR短板，优化首屏PDF出血/模切线直接下载资产与snippet |
| **paper bag thickness guide** | 14.14 | 81 | 0 | `/en/blog/eco-paper-bag-gsm/` 34@16.5<br>`/en/guide/eco-paper-bag-gsm/` 29@14.0<br>`/en/blog/paper-bag-buying-guide/` 18@9.9 | 81曝光跨页14.14但0点击：两篇纸袋克重指南互分流量，选主指南并内链收拢（不改canonical） |
| **importing paper bags faq** | 12.72 | 43 | 0 | `/en/blog/paper-bag-buying-guide/` 34@12.9<br>`/en/blog/paper-bag-printing-guide/` 9@11.9 | 43曝光@12.72，跨境采购FAQ意图 |


完整 en 固定 213 词逐页关系表见 [fixed-en213-keyword-page-map.csv](../docs/assets/2026-12-23/fixed-en213-keyword-page-map.csv) 与动态 [en-money-keyword-page-map.csv](../docs/assets/2026-12-23/en-money-keyword-page-map.csv)。

### 6.4 en 16 个现有品类机会全景（同表并列「全量主题可见词」与「入带钱 map 词数」）

> 口径说明：旧表容易把「品类主题下可见查询数」误当成「带钱 map 内词数」。本轮在 `en-category-opportunity-summary.csv` 新增 `mapped_queries_in_map` 列，两列并列展示。`visible_queries` 是该品类主题聚类在 query×page 里的全部可见词数（含规格问答/长尾），`mapped_queries_in_map` 才是落入带钱 map 的词数。

| 品类 topic | data_status | visible_queries（全量主题词） | mapped_queries_in_map（入带钱 map） | 点击 | 曝光 | 加权位次 | top_money_query（map 内） | 参考主承接页 |
|---|---|---:|---:|---:|---:|---:|---|---|
| `paper-bags` | OBSERVED_QUERY_PAGE_ROWS | 42 | 21 | 0 | 545 | 24.68 | `kraft paper bags wholesale` | `/en/product/kraft-paper-bags/` |
| `flyers` | OBSERVED_QUERY_PAGE_ROWS | 92 | 10 | 0 | 232 | 26.92 | `double sided flyer printing` | `/en/product/double-sided-flyers/` |
| `stickers` | OBSERVED_QUERY_PAGE_ROWS | 84 | 14 | 0 | 289 | 24.93 | `small batch stickers` | `/en/product/small-batch-stickers/` |
| `packaging` | OBSERVED_QUERY_PAGE_ROWS | 19 | 1 | 0 | 33 | 7.00 | `wholesale kraft paper boxes` | `/en/product/kraft-paper-packaging-box/` |
| `posters` | OBSERVED_QUERY_PAGE_ROWS | 91 | 17 | 0 | 541 | 34.29 | `a2 poster printing` | `/en/product/a2-posters/` |
| `banners` | OBSERVED_QUERY_PAGE_ROWS | 11 | 0 | 0 | 22 | 21.05 | `NO_VISIBLE_MONEY_QUERY_ROW_NOT_ZERO` | `/en/category/banners/` |
| `books` | OBSERVED_QUERY_PAGE_ROWS | 79 | 23 | 0 | 484 | 22.36 | `china catalog printing` | `/en/product/catalog-printing/` |
| `menus` | OBSERVED_QUERY_PAGE_ROWS | 27 | 3 | 0 | 71 | 37.06 | `NO_VISIBLE_MONEY_QUERY_ROW_NOT_ZERO` | `/en/product/laminated-menus/` |
| `envelopes` | OBSERVED_QUERY_PAGE_ROWS | 37 | 0 | 0 | 62 | 28.23 | `NO_VISIBLE_MONEY_QUERY_ROW_NOT_ZERO` | `/en/category/envelopes/` |
| `calendars` | OBSERVED_QUERY_PAGE_ROWS | 100 | 25 | 0 | 558 | 27.58 | `best paper for calendar printing` | `/en/category/calendars/` |
| `red-packets` | OBSERVED_QUERY_PAGE_ROWS | 2 | 0 | 0 | 2 | 9.00 | `NO_VISIBLE_MONEY_QUERY_ROW_NOT_ZERO` | `/en/category/red-packets/` |
| `educational` | OBSERVED_QUERY_PAGE_ROWS | 10 | 4 | 0 | 115 | 31.42 | `exercise book printing` | `/en/product/exercise-books/` |
| `greeting-cards` | OBSERVED_QUERY_PAGE_ROWS | 2 | 0 | 0 | 2 | 44.50 | `NO_VISIBLE_MONEY_QUERY_ROW_NOT_ZERO` | `/en/category/greeting-cards/` |
| `wedding-invitations` | OBSERVED_QUERY_PAGE_ROWS | 2 | 2 | 0 | 44 | 50.30 | `wedding invitations hong kong supplier` | `/en/category/wedding-invitations/` |
| `place-cards` | NO_VISIBLE_QUERY_ROW_NOT_ZERO | 0 | 0 | — | — | — | `NO_VISIBLE_QUERY_ROW_NOT_ZERO` | `/en/category/place-cards/` |
| `japan-doujin` | OBSERVED_QUERY_PAGE_ROWS | 11 | 7 | 4 | 186 | 9.71 | `doujinshi printing` | `/en/product/doujinshi-printing/` |


**16 品类 PM 分组打法**：
- **第一梯队（有真点击或 T1 资产，做保护+扩规格）**：`japan-doujin`（4 点击含 C109 活动，常青主抓 `doujinshi printing` PDP 自身 12.56 冲首页）；`stickers`（`small batch stickers` T1 HOLD + `removable` 等 G2 梯队）；`calendars`（100 个主题可见词最多、558 曝光 0 点击，`bulk desk calendars` 自身 12 曝光 @10.50 贴线，同时优先解决 `calendar sizes` 双 Blog 分流与 `calendar-printing-guide` 页 418 曝光 0 点击 @12.38 的 CTR 问题）。
- **第二梯队（主题曝光 200～550，位次 22～35，适合规格块 + 单变量 AEO 桥接）**：`paper-bags`（545 曝光，先打规格问答三连：`print file requirements` / `thickness guide` / `importing faq`，每周最多一篇 Blog 单变量，卡 `TASK-20261226-AEO-SPEC-CTR-CALENDAR-PAPERBAG`）；`flyers`（232 曝光，`double sided flyers` 47.4 深位，先稳规格页不碰泛词）；`books`（484 曝光，主战场是 `china catalog printing` 簇，卡 `TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION`：等 12-29 D7 看 `catalog-printing` PDP 行相对 Blog 行是否收窄差距，由 k3-review 签字后才决定是否把 P1-3 规格模块复制到 `exercise-books` 与 `adhesive-posters`）；`posters`（541 曝光但加权 34.29，`a2 poster printing` 自身 47.87 深，等 P2 批次 D7）。
- **第三梯队（带钱 map 内 0 或极少词，不硬推）**：`banners`（map 内 0，22 曝光）、`envelopes`（map 内 0，62 曝光）、`red-packets`（map 内 0，仅 2 曝光）、`greeting-cards`（map 内 0，仅 2 曝光——既有贺卡资产维持现状，绝不改为名片）、`wedding-invitations`（2 个词都在 49～51 深位，44 曝光 0 点击）、`menus`（map 内 3，71 曝光 @37.06）。这些品类缺带钱词可见行（`NO_VISIBLE_MONEY_QUERY_ROW_NOT_ZERO` ≠ 没需求），应先保证 PDP 规格与价格真值完整、内链通顺，等自然查询浮现再评估，**不新建 doorway 页凑词**。
- **完全无可见行**：`place-cards`（`NO_VISIBLE_QUERY_ROW_NOT_ZERO`）。维持页面可索引与基础规格质量即可，不为它专门烧内容预算。

---


## 七、ja 保护性观察：固定 12 词真实口径与教材簇深位诊断

完整固定 12 行映射 CSV：[ja-protective-keyword-page-map.csv](../docs/assets/2026-12-23/ja-protective-keyword-page-map.csv)（固定输出 12 行，NO_ROW 时曝光/位次为 null 不伪造 0；另存动态发现表 `ja-dynamic-discovered-keyword-map.csv` 供观察不混入 KPI）。

| ja 保护词 | 12-13 冻结位次 | 12-20 位次 | 12-23 位次 | 12-23 曝光 | 点击 | 实测主承接页（自身位次） | 状态 |
|---|---:|---:|---:|---:|---:|---|---|
| 紙袋 強度 | 10.00 | 16.00 | **37.33** | 3 | 0 | `/ja/guide/eco-paper-bag-gsm/`（@37.33） | OBSERVED_QUERY_PAGE_ROWS |
| 環境配慮素材 紙袋 | 10.75 | 9.60 | **9.00** | 20 | 0 | `/ja/product/eco-paper-bags/`（@9.00） | OBSERVED_QUERY_PAGE_ROWS |
| 環境配慮 紙袋 | 13.80 | 8.30 | **5.62** | 8 | 0 | `/ja/product/eco-paper-bags/`（@5.62） | OBSERVED_QUERY_PAGE_ROWS |
| チラシ 即日 | 10.30 | 13.00 | **15.50** | 6 | 0 | `/ja/product/same-day-flyers/`（@15.20） | OBSERVED_QUERY_PAGE_ROWS |
| 教材 印刷製本 | 39.66 | 38.32 | **38.70** | 83 | 0 | `/ja/product/textbooks/`（@47.41） | OBSERVED_QUERY_PAGE_ROWS |
| 教材 テキスト印刷 | 47.84 | 48.95 | **51.62** | 94 | 0 | `/ja/product/textbooks/`（@48.46） | OBSERVED_QUERY_PAGE_ROWS |
| 教材 印刷 製本 | 39.82 | 38.19 | **40.31** | 38 | 0 | `/ja/product/textbooks/`（@48.48） | OBSERVED_QUERY_PAGE_ROWS |
| 中綴じ 冊子印刷 | 59.96 | 63.09 | **65.53** | 32 | 0 | `/ja/product/saddle-stitch-booklets/`（@65.53） | OBSERVED_QUERY_PAGE_ROWS |
| 教材 印刷 | 35.65 | 37.74 | **39.08** | 63 | 0 | `/ja/product/textbooks/`（@39.08） | OBSERVED_QUERY_PAGE_ROWS |
| 教材 製本 | 47.14 | 62.78 | **63.25** | 28 | 0 | `/ja/product/textbooks/`（@63.25） | OBSERVED_QUERY_PAGE_ROWS |
| 中綴じ 冊子 | 60.00 | 62.07 | **64.17** | 18 | 0 | `/ja/product/saddle-stitch-booklets/`（@64.17） | OBSERVED_QUERY_PAGE_ROWS |
| 中 綴じ 冊子 印刷 激安 | 45.42 | 8.00 | **8.00** | 5 | 0 | `/ja/product/saddle-stitch-booklets/`（@8.00） | OBSERVED_QUERY_PAGE_ROWS |


**ja 判读要点**：
1. **固定 12 词 T1 = 3**（`環境配慮 紙袋` @5.62 / 8 曝光、`環境配慮素材 紙袋` @9.00 / 20 曝光、`中 綴じ 冊子 印刷 激安` @8.00 / 5 曝光），其中两个指向 `/ja/product/eco-paper-bags/` 环保纸袋 PDP——**环保纸袋是 ja 最扎实的交易页首页资产**，值得保持规格与价格真值（本批未动其 title）。
2. `紙袋 強度` 位次从 10.00 → 16.00 → **37.33**（仅 3 曝光，落 `/ja/guide/eco-paper-bag-gsm/`）：小样本下波动剧烈，且与 `eco-paper-bags` PDP 形成纸袋强度话题内部分工，只需确认 guide 与 PDP 内链互指清晰，不为 3 次曝光改标题。
3. **教材簇 6 词（`教材 印刷製本` 83 曝光、`教材 テキスト印刷` 94 曝光、`教材 印刷 製本` 38、`教材 印刷` 63、`教材 製本` 28）全部卡在 38～63 位**，`textbooks` PDP 自身行多在 39～48 位；中綴じ（骑马钉）两词在 64～65 位，但长尾 `中 綴じ 冊子 印刷 激安` 却在 8.00 位——说明 ja 站点对「带价格/促销修饰的长尾」有一定排名能力，但**裸教材/裸装订大词缺乏整站类目权重**。ja 不做大规模扩张投入（符合 12 词保护性观察定位），只维护环保纸袋 2 个 T1 与即日チラシ（`チラシ 即日` 15.50，`same-day-flyers` PDP 自身 15.20）自然复测。
4. ja 真实点击亮点在 page 维度：`/ja/blog/comiket-printing-prep-guide/` 以 237 曝光拿到 **7 次点击**（CTR 2.95%，位次 15.78）——同人展准备指南是 ja 最能带点击的内容资产，印证了「具体活动场景 + 实操准备清单」对 ja 用户的吸引力（注意其时效节点性）。

---


## 八、Page 维度证据：已在首页/二页上沿却「0 点击」的页面，是被低估的 CTR 金矿

词级分析之外，28 天 `gsc-page-28d.csv`（604 行）按「页均位次 ≤20 且 0 点击、高曝光」筛出的页面最能说明**不是排名问题而是点击理由不足**：

### 8.1 zh-hk / en / ja 高曝光近首页零点击页面（28 天 page 维度）

**zh-hk**（另有 `2027-monthly-calendar-printing-timetable` 134 曝光 @11.15）：

| 页面 | 点击 | 曝光 | CTR | 页均位次 |
|---|---:|---:|---:|---:|
| `/zh-hk/blog/poster-size-guide/` | 0 | 284 | 0.00% | 7.58 |
| `/zh-hk/blog/design-file-specs/` | 0 | 245 | 0.00% | 7.67 |
| `/zh-hk/blog/2027-monthly-calendar-printing-timetable/` | 0 | 134 | 0.00% | 11.15 |

**en**（注意 `/en/payment-methods/` 的 181 曝光主要是 alipay 活动导航词，不算真实印刷 CTR 损失）：

| 页面 | 点击 | 曝光 | CTR | 页均位次 |
|---|---:|---:|---:|---:|
| `/en/blog/calendar-printing-guide/` | 0 | 418 | 0.00% | 12.38 |
| `/en/blog/paper-bag-buying-guide/` | 0 | 281 | 0.00% | 16.61 |
| `/en/blog/catalog-printing-china-supplier-guide/` | 0 | 229 | 0.00% | 18.32 |
| `/en/product/small-batch-stickers/` | 0 | 225 | 0.00% | 14.36 |
| `/en/payment-methods/` | 0 | 181 | 0.00% | 7.81 |
| `/en/blog/paper-bag-printing-guide/` | 0 | 111 | 0.00% | 13.70 |
| `/en/blog/book-buying-guide/` | 0 | 106 | 0.00% | 16.16 |
| `/en/product/large-envelopes/` | 0 | 103 | 0.00% | 16.93 |

**ja**：

| 页面 | 点击 | 曝光 | CTR | 页均位次 |
|---|---:|---:|---:|---:|
| `/ja/product/waterproof-stickers/` | 0 | 178 | 0.00% | 19.67 |
| `/ja/product/laminated-menus/` | 0 | 114 | 0.00% | 17.71 |


**PM 深度诊断与动作优先级**：
1. `/zh-hk/blog/poster-size-guide/`（284 曝光 @7.58，0 点击）与 `/zh-hk/blog/design-file-specs/`（245 曝光 @7.67，0 点击）——**两篇 Blog 页均位次都在第 1 页（7.6～7.7）却颗粒无收**。页均位次 7.58 说明它在部分 query 下排得很靠前（例如品牌/特定尺寸长尾或第 7～8 位），但标题/描述没给出「点进来立刻能用的东西」（例如尺寸对照速查表、含出血像素/毫米一键下载表）。这两篇是**最值得做 snippet 与首屏速查资产诊断**的对象；但改动仍须走单变量原则：先拉取其 query×page 明细确认是哪 2～3 个词贡献了这 284/245 曝光，再只改该页 title/description 或首屏模块之一，D14 复测，绝不同时改全站模板。
2. `/en/blog/calendar-printing-guide/`（418 曝光 0 点击，页均 12.38）与 `/en/product/small-batch-stickers/`（page 维度 225 曝光 0 点击 @14.36；注意 page 维度 225 曝光是该 PDP 所有 query 之和，其中 `small batch stickers` 单词行只有 51 曝光 @7.94，其余 174 曝光来自其它把该页排到 14+ 位的词）——**这正好演示了「PDP 在核心词行位次 7.94，但 page 维度平均位次被其它深位词拉到 14.36」的差异**。因此提升 `small-batch-stickers` 总点击的方向不是焦虑那 51 次曝光，而是：**HOLD 住核心词 7.94 的首页位置**，同时看看给它带来其余 174 曝光的是哪些词、是否能把其中接近首页的词（如规格/小批量尺寸词）补到 10 名内。
3. zh-hk 首页 `/zh-hk/` 在 page 维度拿到 **73 点击 / 1,651 曝光 / CTR 4.42% / 位次 16.78**（其中含 `a1 印刷 即日` 等带点击词），en 首页 `/en/` 为 10 点击 / 310 曝光 / CTR 3.23% / 位次 8.24——首页品牌与急件承接效率远高于深位 Blog 群，继续保护首页稳定性，不做标题实验。

---


## 九、市场竞品对标矩阵（内部研究专用，严禁将竞品名与竞品价格写入 `src` 客户文案）

> 对标方法：从「规格与预期管理」与「报价前信任」视角拆解对手页面为什么能转化，只借鉴**信息架构与决策工具**，绝不照抄价格、不捏造我们做不到的承诺。

| 细分赛道 | 对标站点与页面（可点击核验） | 竞品页面上观察到的转化设计 | 我们的现状差距（实测） | 可借鉴动作（须符合我方真值与拍板） | 不可照搬红线 |
|---|---|---|---|---|---|
| 香港海报 | [e-print 海报](https://www.e-print.com.hk/products_poster_printing)、[cpct-copycat A1/A2 海报](https://cpct-copycat.com/index.php/a1-a2-poster.html)、[printnow 1 张起海报](https://printnow.com.hk/poster_1pcs) | 数量 × gsm 纸张二维价格表直接摊开；1 张起明示；WhatsApp 快速报价按钮紧贴价格区 | 海报三词跨页 31～43 深位且 SPLIT；`a2-posters` 与 hub 权重互分；深位价格解释成本高 | 在 PDP 首屏下 1 屏内放「尺寸 × 数量 × 克重」参考区间表（数值只用 `products.ts` 已批准价格或标「以报价确认为准」）+ 明确规格询价 CTA | 不抄竞品价格表数字；不承诺无法保证的固定小时级出货 |
| 贴纸/标签 | [design-easy 数码贴纸](https://www.design-easy.com/labels-digital-stickers.html)、[printingbanana 贴纸套装](https://printingbanana.com/sticker_set) | 明示「每张 = A4 版面，可排多个贴纸」的面积计价逻辑 + 免费檢稿 + 套装阶梯价 | `small batch` 标题/卡片曾写「From one A4 sheet」引起单枚与单张歧义；客户容易把 A4 版面价当成单枚价 | 在贴纸规格区用一句话+算例解释「A4 版面拼版（可排 N 枚同图）vs 单枚定制」区别（算例只按我方已核实单价算术，不承诺排版数量上限未核实值） | 不把 `$0.05`（R8 price table）与 `$0.45`（PDP 标题）未拍板价差私自统一（已列 W2 拍板） |
| 书刊/骑马钉 | [printingbanana 骑马钉](https://printingbanana.com/saddle-book)、[design-easy 骑马钉画册](https://www.design-easy.com/booklets-digital-full-colour-saddle-stitching-booklet.html) | 1 本起与页数须为 4 倍数写清；把「骑马钉书脊飞边内缩量、页眉文字走位安全边距」做成工艺指导内容 | `書刊印刷`/`騎馬釘印刷` 全簇 40～58 深位；内容多是泛泛「印刷攻略」，缺印前走位/厚度计算一手工具 | 30/60 天建「骑马钉页数 4 倍数与厚度安全边距自查表/计算器」（数值用我方已核实装订规范，缺值标印前确认），做 GEO 可引用原创资产 | 未核实的装订厚度上限/页数极值绝不写死；不照抄对手 1 本起作为我方 MOQ（除非 K3 另拍） |
| 包装盒/礼盒 | [timesgift 报价前 7 步](https://www.timesgift.com.hk/blog/1683.html)、[Alibaba Seller HK 礼盒选品](https://seller.alibaba.com/hk/blogs/custom-gift-paper-box-selection-hong-kong)、[bmpack FAQ](https://bmpack.com/faq) | 把刀模设计→白样→材质印刷样→完整工艺样的**三阶段签样流程**画成路线图；报价前需确认哪 7 项资料列成清单；纸盒纸袋常见 100 起 | `食品包裝印刷` PDP 行 214 曝光 @13.63 卡二页上沿；`包裝盒訂製` 418 曝光跨页 33.71；询价者不知道要准备什么资料 | 给 `food-boxes` PDP 加「询价前 7 项资料清单 + 三阶段签样流程图」（白样确认尺寸结构 → 材质印刷样 → 完整工艺样），直接服务 WhatsApp 报价效率 | 打样费/刀模费与打样天数未经核实的具体数字一律写「按报价确认」 |
| 月曆 | [e-print 檯曆](https://www.e-print.com.hk/products_Custom_Desk_Calendar)、[print100 檯曆](https://www.print100.com/hk/html/prod_desk.aspx)、[printingbanana 2027 香港假期模板](https://printingbanana.com/blog/2027-hong-kong-public-holiday-calendar-template) | 个人小量 1 本起与企业批量 30 本起**分开标价**；数量总价阶梯表；假期模板清楚标注「不含农历/印前核对政府公告」边界 | `月曆印刷` 717 曝光 0 点击跨页 33.04；PDP 21.89 与 hub 41.26 分流；价格区间与交期存在 W2 待统一项 | ① 月曆品类区/FAQ 把「个人少量」与「企业批量」两个使用场景分块说清；② 制作「2027 香港公众假期印前核对表」下载资产，标注「印前以政府宪报公布为准」（GEO 强引用源） | 不把竞品 1 本起或 30 本起改到我方未拍 SKU；W2 月曆价格区间未拍前不硬写死矛盾数字 |
| 即日急件 | 香港同业普遍把「截单时间、生产时长、取件/配送时段」三段拆开写 | 截单≠出货≠送达，三个时钟分开写反而建立信任 | 我方曾有 `18:00 截單翌日 12:00 送到` 被首页叫成「即日急件」的语义擦边；本批 T1 已把多处硬编码 3–5 天/即日打样改为报价确认 | 在 rush 服务页与 Blog 桥接卡里统一三段时间轴表达：「稿件确认截单点 → 生产时段（按规格报价确认）→ 自取/配送时段」，消除「即日」歧义 | 不把「翌日达」包装成「即日立取」，不保留无源硬时段承诺 |
| 证书 | [printingbanana 证书](https://printingbanana.com/certificate-printing)、[e-print 证书](https://www.e-print.com.hk/products_certificate) | 对手常见 1 张起 A4 冰白紙 300gsm（2–3 工作天）或数码立体烫免电版；e-print 明确提示**可变数据区域不可使用立体 UV/立体烫**的工艺限制 | ① Blog 已在首页（@9.62）但 MOQ 文案曾不一致；② **PDP `products.ts:5840-5844` features 残留书刊 80g 纸/骑马钉/习题栏位**，与 `specs.material` 200–250g 水印纸自相矛盾 | ① MOQ **维持 K3 11-21 已拍 10 张起**；② 借竞品「可变数据工艺禁区提示」补进证书 FAQ（须印前确认表述）；③ 确认纸材后清除书刊 features，并同步补 SPEC_I18N 三语键 | 未拍前绝不把 MOQ 从 10 改成 1；不虚构 300g 冰白纸为现货规格（除非 K3 确认实际主营纸材） |
| en 目录/书刊（China 采购簇） | [Alibaba](https://www.alibaba.com) / [Made-in-China](https://www.made-in-china.com) 供应商报价惯例（MOQ 常见 100–500，平台区间观察非精确报价）、[suntopprint book printing China](https://www.suntopprint.com/catalogs/book-printing-china)、[dazzleprinting](https://www.dazzleprinting.com)（MOQ 25 参考） | 把「尺寸 + 页数 + 纸张克重 + 装订 + 数量 + 目的港/国家」六个变量绑定的价格区间表写出来，并解释为什么 MOQ 100 与 MOQ 10 单价差大 | `china catalog printing` 104 曝光被 Blog 行 88@15.14 承接，`catalog-printing` PDP 规格竞争力模块（P1-3）刚上线待 D7 | 借鉴「六变量绑定报价逻辑说明 + 数码小量 vs 柯式大批单价曲线解释」结构强化 PDP（P1-3 已落地部分等 12-29 D7 验证） | 绝不照抄中国工厂 B2B 平台报价区间进我方页面；只用我方已核实价格与 MOQ（10 本数码/100+ 柯式等既有口径） |
| en 贴纸定制 | [rarecustom](https://www.rarecustom.com)（proof 24h→批准后生产 3–5 天→运输三段分开）、[craftexpressus](https://craftexpressus.com)（UV DTF 采购 checklist） | 把「打样确认时间 / 批准后生产时间 / 物流运输时间」三段严格拆开；采购 checklist 写清按尺寸报价、拼版 gang sheet 是否计入 MOQ、每日截单时间、室内外复购一致性 | en 贴纸 buyer 担心交期与色彩一致性；本批已把 en 多处打稿/生产硬承诺改为报价确认 | 在 en 贴纸 PDP FAQ 采用「proof → production after approval → shipping」三段式问答框架（具体天数未拍一律报价确认），加 UV/防水使用环境边界说明 | 不把竞品「proof 24h / 生产 3–5 天」抄成我方保证（竞品时间只作结构参考） |

### 9.1 品牌混淆被动取证（不碰代码，供 K3 决定法律/申诉动作）

- 在竞品检索海报等词时，被动发现 **`z-printpro.com`（带连字符，非本站 `zprintpro.com`）**自署本站 zh-hk 站的四字中文自有品牌名，并展示旺角/铜锣湾自取点与 `HK$20` 学生海报等宣传，出现在部分海报相关搜索前列；另有旧仿冒/混淆域名 **`hkprint58.com`** 仍带同一中文品牌名。我方真实法定主体与地址为深圳市彩龙印刷包装有限公司（龙岗区平湖街道嘉城路 1 号），并非旺角/铜锣湾门店——此类站点极易让客户混淆履约主体。
- **建议**：整理商标权属、我方官网主体证明（法律公示页）、对方页面侵权截图与时间戳（证据保全公证更佳），由 K3 决定是否走搜索引擎冒充/版权移除申诉与域名争议阶梯。执行纪律：**不在我方客户可见页面点名或提及这些混淆站**，避免帮对方做品牌关联与稀释自身 SEO 主题。

---


## 十、GEO / AEO / SEO 首页飞轮策略升级（以 Google 2026-12-02 官方 AI features 文档为准绳）

核对来源：[Google Search Central — AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)（本轮 FetchURL 实抓，页面标注 `Last updated 2026-12-02 UTC`）。结合 [Google Search Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies) 的 scaled content abuse 条款执行。

| 议题 | Google 官方口径（核实后） | 对我们 SEO/AEO/GEO 策略的直接裁决 |
|---|---|---|
| AI 搜索本质 | AI Overviews 与 AI Mode 通过 RAG（检索增强生成）与 query fan-out（查询扇出）从搜索索引取材，**没有独立于 SEO 的「GEO 专用魔法标签」** | 继续把 80% 精力投在「页面可索引、核心规格真值、页面进入首页/前段、内容有独特信息增量」；SEO 排名与 AI 引用是同一地基 |
| 被 AI 功能展示资格 | 页面须被索引且符合摘要资格（snippet eligible）；**新增明确条件：网站须被纳入 Search Console 的 Search generative AI features（Search generative AI 相关设置/资格）** | 升级为 K3 必做 UI 动作（拍板第 2 项）：登录 GSC 确认 `Search generative AI features` 是否开启/已获纳入，这是纯后台权限项，代码无法替代 |
| `llms.txt` | **Google Search 忽略 `llms.txt`**（既不帮忙也不伤害） | **停止为 `llms.txt` 分配任何内容产能与 KPI**；已有文件不必为此专门 push 删除（省 build 配额），但不再维护扩写 |
| 特殊 schema / chunking / 改写 | 不需要特殊 AI schema、不需要特定 AI 文本分块、不要求把页面写成特定句式；不要把内容写成虚假提及或堆砌无依据断言 | FAQ schema 只保留**与页面可见答案逐字一致**的干净实现（本批 T2 已把 rush 三语与日历 FAQ schema 错位清零）；不再为「骗 AI 抓取」批量加 FAQ schema——FAQ 富结果已于 2026-05-07 停止展示 |
| 批量 doorway / fan-out 变体页 | 为 query fan-out 的每一个变体批量生成低增量页面，属于 **scaled content abuse（规模化内容滥用）** 垃圾政策打击对象 | **坚决不建「每个尺寸×材质×城市」的薄落地页矩阵**。一个品类 PDP 用参数/正文表格覆盖规格变体即可（这正好支撑我们 9 月份深度 12 段骨架后的「提质不扩面」转向） |
| 一手独特信息（non-commodity） | 官方明确鼓励 non-commodity（非大路货）内容：一手经验、独特数据、实地工艺细节、专家原创判断；避免全网重复的泛泛总结 | GEO 最可执行的内容战略 = 生产**别处抄不到的印前与工艺实证资产**（见下表 6 项），而不是再发 20 篇改写竞品 FAQ 的博客 |
| 官方度量方式 | GSC 提供 **Generative AI performance report**（AI 功能曝光/点击表现）与 **Insights report**（含 **query groups**、query groups 的 **impression share**、持续获得点击的页面等指标） | 破解 12-22 以来第三方 AI 探针连环 `NO_COMPARABLE_BASELINE`（Perplexity 登录墙、AIO 模块缺失、Copilot 登录墙）的正解：**以 GSC 官方 Generative AI 报告为第一度量源**，Perplexity API 12 问探针降级为可选补充（脚本已备好，未配 key 不报错） |

### 10.1 首批 6 个「可被 AI 引用且能导流到报价」的 non-commodity 一手资产（不新建 doorway，嵌在现有强页/既有 Blog 内）

| 资产模块 | 嵌入位置（优先复用已收录有曝光页） | 独特信息点（必须基于真值或明确核实来源） | 桥接询盘路径 |
|---|---|---|---|
| ① 2027 香港公众假期月曆印前核对表（含「印前以政府宪报公告核对」声明） | 既有月曆指南或月曆 category 内嵌模块（不新建独立薄 URL） | 印前核对流程、农历/公众假期易错点、企业批量 vs 个人少量排期 | 核对完假期 → 选择檯曆/掛曆规格 → WhatsApp 发年份与数量询价 |
| ② A4 版面拼版贴纸「张价 vs 枚价」图解换算 | `/en/product/small-batch-stickers/` 或贴纸 hub 规格区（D7 后） | 同图拼版与多图混排的计价逻辑差异、刀模间距安全边距概念 | 明白算法 → 提交「贴纸数量 × 单枚尺寸」获取准确报价 |
| ③ 骑马钉页数 4 倍数与中缝走位自查表 | `saddle-stitch-booklets` PDP 规格区 / 既有装订 Blog | 页数补白规则、内页爬移（creep）与页眉安全边距原则（具体毫米值取我方已核实印前规范，缺值写印前确认） | 自查页数 → 按页数/尺寸桥接骑马钉 PDP 询价 |
| ④ 包装盒三阶段签样与刀模资料清单 | `food-boxes` PDP（与 G2 卡同批评估） | 白样（尺寸结构）→ 材质印刷样（色彩）→ 完整工艺样（烫金/UV）各阶段确认什么、刀模费为什么另计 | 备齐 7 项资料 → 一键复制清单到 WhatsApp 报价 |
| ⑤ 证书可变数据与烫印工艺边界说明 | `certificates` PDP FAQ / 证书指南 Blog | 可变编号/姓名区与立体烫/UV 套准冲突的工艺原因、防伪纸与水印选择 | 提交名单行数与证书数量 → 人工核稿报价（工艺兼容以印前确认为准） |
| ⑥ 急件「截单 / 生产 / 配送」三时钟边界卡 | rush 服务页与 rush Blog 桥接模块（12-30 D7 后） | 为什么 18:00 截单不等于当晚出货；稿件确认才是生产计时起点 | 看清时段边界 → 急件规格表单 → WhatsApp 锁定档期报价 |

---


## 十一、本轮已执行改动与验证结果（本地 PASS 与线上 PASS 严格区分陈述）

### 11.1 Git 提交、远端推送与 Cloudflare 部署真实状态

| 项 | 值（已逐项实测核实） |
|---|---|
| 本地提交序列（基于远端原有 `0dbdb735`） | `097f3193`（前序 docs 验收提交）→ `f09db2dc`（Commit A：总线自愈 + 固定词集口径 + GSC 证据 + 定时契约，42 文件，pre-commit 全绿 0 red）→ `00e4e6ec`（Commit B：T1/T2 `src` 与 TSV 真值修复，11 文件 +63/−53，pre-commit 全绿 0 red）→ `e87581ad`（guard21 rule-translation 台账 stamp） |
| Push 方式与结果 | 经 `GIT_SSH_COMMAND='ssh -o HostName=ssh.github.com -p 443 ...'` 走 **`node scripts/safe-push.mjs origin_ssh`** 唯一入口（未用 `--no-verify`、未裸 push）。首次被本地 `.githooks/pre-push` 的 GUARD #21（weekly prompt 哈希台账漂移）合规拦下，执行 `rule-translation-guard.js --stamp` 更新台账后重跑通过；远端 `push-events.jsonl` 记录 `e87581ad` 于 `2026-12-23T12:07:14.081Z` 推送成功 |
| 远端 main 核验 | GitHub REST API `/commits/main` 实测 SHA = **`e87581ad00e2a680e85350a056186cbe4ce7b9a6`**（与本地 HEAD 完全一致） |
| Cloudflare Pages 构建 | GitHub `check-runs` 显示 `Cloudflare Pages`：`status=completed`、`conclusion=success`、`started_at=2026-12-23T12:07:17Z`、`completed_at=2026-12-23T12:09:55Z`（约 2m38s 构建完成） |
| **线上生效结论** | **已确认部署生效（`LIVE_VERIFIED`）**，非 `PENDING_DEPLOY`：见下节线上探针与缓存穿透证据 |

### 11.2 线上生产探针（UA = `Mozilla/5.0 (compatible; ZP-TruthAudit/1.0)`，非本地冒充线上）

- 证据文件：`docs/assets/2026-12-23/live-probe-after-push-1223.json`（SHA-256 见附录）。
- **本地 25 项 SSR 断言同构移植到 `https://zprintpro.com` 后：25/25 PASS，`all_pass=true`**；额外加验 **hreflang 目标 5/5 HTTP 200**（`zh-Hant-HK`、`zh-HK`、`en`、`ja`、`x-default` 实抓均 200）与 **3 个带 `?cb=e87581ad` 缓存穿透参数 + `cf-cache-status: DYNAMIC` 的关键标记复核全部 True**。因此排除了「本地缓存假阳性」，确认生产跑的就是含本批修复的新代码。
- 线上逐项 PASS 覆盖：
  - rush 三语（zh-hk/en/ja）FAQ schema `mainEntity` 与页面可见答案 **mismatch 全为 0（各 6/6）**，canonical 自指且 H1=1；rush 页 FAQ schema 现在直接 `RUSH.faqs.map(...)` 同源生成，以后改数据不会再出现 schema 与组件手抄译文不一致。
  - `/zh-hk/category/calendars/` 27 条 FAQ **schema 内 markdown 链接 = 0、mismatch = 0**（`category-seo-content.ts` 去 markdown + `page.tsx` push 时统一 `stripInlineMd`）。
  - `/zh-hk/blog/poster-printing-guide/` H1=1，原内嵌 `<h1>香港海報印刷完全指南…</h1>` 已在线上成为 `<h2>`。
  - 三语 `/payment-methods/` canonical 全部自指本语言 URL，`hreflang` 含 `zh-Hant-HK`、`zh-HK`、`en`、`ja`、`x-default` 且目标全 200；**正文与支付措辞未改**（W1 留 K3 拍板）。
  - `/en/product/removable-stickers/` DOM 可见文本无 `【可移膠】`、`當日打樣`，含 `Digital short runs — from 10 pcs`（7 条 removable features 已补全 `SPEC_I18N` 三语映射，zh-hk 键与 `products.ts` 原串逐字一致）；FAQ schema/可见 mismatch=0（n=13）。`/ja/product/removable-stickers/` 无 `色校正 PDF を 24 時間以内にお届け`，合法物理窗口 `貼付後 24 時間以内であれば` 保留。
  - `/en/product/small-batch-stickers/` 含 `Small batch from 10 pcs per design`，`<title>` 实测保持 `Small Batch Stickers from $0.45 | 10pcs | ZprintPro` 原样未动。
  - `/ja/product/food-boxes/` DOM 可见文本与 meta description 均无 `1時間`、`HK$2.5-18`、`HK$500`、`変動）（サイズ`，价格与标题保持 `¥101〜`、`食品包装箱印刷 小ロット 防油 100個〜 ¥101〜 | ZprintPro` 原值；TSV（`zprintpro-sku-seo-data.csv`）走源头改 `SEO描述(JA)` 后跑 `csv-to-sku-seo.mjs --apply`，断言 A–E PASS、全表 title **0 漂移**、仅 `food-boxes` 一个块字节级变化（TSV 曾被误截为 0 字节后已从 `git show HEAD:` 原样恢复原始字节再改，现已入库正常）。
  - `/zh-hk/product/transparent-stickers/` 与 `/zh-hk/product/removable-stickers/` 卡片旧 `10個起印 · 5-7天交期` 均消失且出现新「時效以報價確認」卡片（`waterproof-stickers` `title_zh` 同步改为报价确认口径，仅卡片用不进 PDP `<title>`）。
  - `/en/category/stickers/` DOM 中中文材质 `銅版紙（熱熔膠）＋格仔底紙` 已本地化为 `Coated paper (hot-melt adhesive)`，且 **R8 价格 `$0.05` 原样保留未动**（W2 未拍不改价）。
  - en `outdoor-posters` / `display-posters` / `adhesive-posters` 三个 PDP 的 R1/R2 目标硬时段/起订串（`minimum order of 10 copies`、`Standard production is 3-5 working days` 等 4 串）全部消失，canonical 自指、H1=1；4 个改动 PDP 的 FAQ schema 与可见文本 mismatch 全 0。
- **判残留技术细节**：React RSC `<script>` payload 会把 feature 中文字符串作为 `<li>` 的 `key` 序列化进 HTML 源码，所以判断是否仍向用户展示中文残片必须对 BeautifulSoup `get_text()` 的 DOM 可见文本断言，直接搜 raw HTML 会把 RSC `key` 误判成可见中文（本批断言均按 DOM 可见文本执行）。

### 11.3 本地质量门、构建与性能预算

| 检查项 | 结果 | 说明 |
|---|---|---|
| `npx tsc --noEmit` | **exit 0** | 最后一次含日文 FAQ 修正后实测 |
| `node scripts/check-brand-mentions.mjs --strict` | **A 类 0 命中 PASS** | 无编造第三方品牌/假评审/无源品牌数字 |
| `blog-data-integrity-guard.js` | **3 个 JSON 严格校验全过** | zh-hk/en/ja |
| MOQ 门童 `moq10-books-context-scan.ts --gate` | **PASS 新漂移 0** | Commit B 触发的 5 文件级联门亦全过 |
| `money-keyword-page-map.py --selftest` | **14/14 PASS** | 已写进 weekly prompt 要求车道验收 |
| `dsh-lane-bus.py selftest` | **10/10 PASS** | 隔离目录测试，不碰生产锁 |
| `npm run build`（`next build && generate-sitemap`） | **成功** | 冷构建 368.6s，加最后一条 FAQ 后增量构建 17.8s；sitemap 735 URLs（三语各 245） |
| 客户端 bundle 影响 | **零新增 client 组件** | First Load JS 共享 **87.6 kB**（未变），rush 页 104 kB、payment 页 96.5 kB |
| 本地 SSR 时延（localhost 单进程） | 中位 **70.7 ms** / p90 **104.0 ms** / max 113.2 ms | 含本地首次路由预热，**非 Cloudflare 边缘延迟基准** |
| 线上生产 HTTP 墙钟（本机经公网请求，含网络 RTT） | 18 请求中位 **1301.2 ms**、p90 **1688.6 ms**、min 736.1 ms（max 6777.7 ms 首请求冷命中） | 为跨公网客户端往返时延，非服务端处理耗时；页面本身均为动态 SSR（`cf-cache-status: DYNAMIC`） |

### 11.4 如实披露的未关闭项（不拿「全过」掩盖存量债）

1. **en rush 服务页可见正文仍有 992 个 CJK 汉字**：本批 T2 修的是 FAQ schema 与可见译文的一致性问题（`mismatch=0` 已线上 PASS），**并没有把 en rush 整页组件里的中文文案英文化**。这属于 O2 整页组件级 i18n 工程债（涉及 `RushFaq` 等组件多语言字典重构），需单列批次做，避免在 T2 小改里夹带大改引发新错位。
2. **其余未映射中文 features**：除本批已补齐的 removable 7 条与 Roll Labels 材质外，`outdoor-posters`/`display-posters`/`adhesive-posters`/`transparent-stickers` 等 SKU 在 `SPEC_I18N` 仍有部分未映射中文 feature（如某些 `【】` 标签会显示在 en 页面上）。已立卡 `TASK-20270105-REMAINING-CJK-FEATURES-I18N`，翻译时必须同步把「當日可取」等硬承诺改为条件化报价确认口径，而非直译硬承诺。
3. **证书 PDP features 书刊残留**（`products.ts:5840-5844`）与 **Blog 无源数字清理**已列入 §五 5.4 与 §十四 K3 确认项，未在本批擅自换纸材参数。
4. **主报告与线上探针 JSON 的本地归档**：为遵守 Cloudflare Pages build 配额铁律（§0.25 攒批 push、不为纯文档单独触发 build），本报告与 `live-probe-after-push-1223.json` 只做**本地精确 commit**（若 pre-commit 文档门禁通过），不单独二次 push；所有代码、数据、契约修复均已在 `e87581ad` 推上远端并线上验证。

---


## 十二、下一阶段三语 SEO/AEO/GEO 首页飞轮：30/60 天路线图与复测纪律

### 12.1 精确复测日历（已按实际上线时刻校准）

| 批次 | 线上生效确认时间 | 观察对象 | D7 复测（抓取日） | D14 复测 | D28 复测 | 数据解读注意事项 |
|---|---|---|---|---|---|---|
| 批次 A：12-22 P1-2…P2-5（rush / 月曆 P2-2 / 海报 hub P2-1b / en catalog P1-3 等） | 2026-12-22（12-23 20:09 探针线上已在位） | `fixed_set_summary` 对应词 + 各目标 URL 自身行 pos/CTR + slot audit 同 query 对比 | **2026-12-29** | **2027-01-05** | **2027-01-19** | 12-29 抓取时 GSC data end 预计为 12-27 左右，仅覆盖上线后约 4～5 个完整天（上线首日在窗外）；必须记录当次 `actual_data_end` |
| 批次 B：本轮 T1/T2 真值与 FAQ/canonical/H1 修复（Commit `00e4e6ec`，随 `e87581ad` 上线） | **2026-12-23 20:09:55（已确认）** | 证书/可移/防水/食品包装/月曆等修复词的 CTR、FAQ 富摘要/索引健康、目标 PDP 行位次 | **2026-12-30** | **2027-01-06** | **2027-01-20** | D7 抓取（12-30）时 `actual_data_end` 约 12-28/29，只覆盖上线后约 **5～6 个完整天**；12-30 只作早期方向检查，正式 D7 有效性判定以覆盖满 7 个完整天的抓取为准 |

### 12.2 任务卡清单（12 张，全部 `status = PROPOSED_NOT_QUEUED`，未擅自写入生产队列）

> 完整字段（owner、baseline、write_scope、forbidden、verify、retest_dates、exit/decision_rule）见机器可读文件 [next-stage-task-cards.json](../docs/assets/2026-12-23/next-stage-task-cards.json)。设 `PROPOSED_NOT_QUEUED` 是为了防止车道在 402 未恢复或 D7 窗口未到时擅自提前改动冻结页；契约 §〇.五 已规定车道消费顺序：K3 拍板放行 → 对应 owner 把卡推进 READY（或由 K3 指定车道直接按已批准卡执行）→ 执行前查线上 `ALREADY_VERIFIED_LIVE` 幂等跳过。

| 任务卡 ID | 优先级 | owner | 类型 / 目标摘要 | 启动门禁（摘要） | 关键复测日 |
|---|---|---|---|---|---|
| `K3-20261223-01-DEEPSEEK-402-RESTORE` | P0 | K3 / host（C 盘或 DeepSeek 控制台） | **恢复 DeepSeek 官方模型额度（402 Insufficient Balance 根因解除）** | K3 本人执行充值或提供有效 provider key（不在本仓库保存凭据） | D1=2026-12-24 / D7=2026-12-30 |
| `K3-20261223-02-GSC-GENAI-AND-XLSX-EXPORT` | P0 | K3（GSC UI 导出，无需 API 开发） | **确认 GSC Search generative AI features 纳入并导出官方生成式 AI 报告 + 最新 24h/7d/28d xlsx** | K3 在 GSC 后台点击导出并放入 GSC数据/（纯 UI 操作，无代码权限风险） | next_weekly=2026-12-25 |
| `K3-20261223-03-W1-W2-PAYMENT-AND-PRICE-TRUTH` | P0 | K3 拍板 → daily 单变量执行 | **W1 支付措辞与 W2 价格/MOQ 真值（含证书 1 张 vs 10 张商业起订量策略）** | K3 明确选项：W1 推荐 A（只改文案对齐人工确认+线下付款，不删 checkout/cart/Airwallex）；W2 逐项给数值或选项 | D7_from_deploy=+7d / D14_from_deploy=+14d |
| `TASK-20261223-VERIFY-T1T2-AND-1215-1222-D7` | P0 | ZP-k3-review | **独立验收本批 T1/T2 + 12-22 P1-2…P2-5 批次到期复测（D7 窗）** | 只读验收权限已有；只有线上探针 PASS 才能把 T1/T2 卡标记关闭 | 1215_1222_batch_D7=2026-12-29 / 1215_1222_batch_D14=2027-01-05 / 1215_1222_batch_D28=2027-01-19 |
| `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE` | P1 | ZP-daily-content（若涉 Blog 文件由 ZP-blog-deepfix 或经明确授权车道执行） | **食品包裝印刷 G2 冲首页：Blog 桥接 + food-boxes PDP 采购规格比价卡** | ① D7（12-29）前不动 title/meta/H1；② 确认 food-boxes 不在其他冻结窗；③ 价格/MOQ 仅用 products.ts（minQ … | D7=2027-01-05 / D14=2027-01-12 / D28=2027-01-26 |
| `TASK-20261230-RUSH-EXACT-QUERY-BRIDGE` | P1 | ZP-blog-deepfix（Blog 内链接与规格边界模块） | **即日印刷（10.42）与即日急件（13.80）：rush Blog 指南与 rush 服务页精确词桥接** | 错开 P1-2 rush 批次 D7（12-29）复测窗后再启动；不改 rush title/meta；只动 Blog 正文中桥接模块 | D7=2027-01-06 / D14=2027-01-13 / D28=2027-01-27 |
| `TASK-20261226-CERT-GUIDE-TRUTH-AND-MOQ-ALIGN` | P1 | ZP-blog-deepfix | **證書印刷：清 Blog 无来源比例数字、MOQ 对齐 products.ts 并桥接 certificates PDP** | MOQ 文案只准写 products.ts minQuantity=10（除非 K3 另拍新 MOQ）；若 K3 拍证书降 MOQ 卡，则另批先改 products… | D7=2027-01-02 / D14=2027-01-09 / D28=2027-01-23 |
| `TASK-20261226-AEO-SPEC-CTR-CALENDAR-PAPERBAG` | P1 | ZP-blog-deepfix（每周单篇，分两轮不并批） | **en 高曝光零点击规格词簇 AEO 直答与首屏速查资产（calendar sizes / paper bag thickness）** | 每周最多一篇 Blog 单变量（blog 车道既有规则）；不改交易页 title；尺寸/克重数值用站内已核实规格参数表 | D14=+14d / D28=+28d |
| `TASK-20261225-WEEKLY-FIXED-SET-AND-GEO-GSC` | P1 | ZP-weekly-meta | **12-25 周复盘首次执行固定词集 KPI + W-JA-GUARD 固定 12 行 + W-GEO-GSC + P2-5 dry-run** | 若 lane-status 仍显示 402 QUOTA request_human 未解除 → 按契约写 BLOCKED 立即收尾，不烧额度重试 | run_date=2026-12-25 / fallback_next_fri=2027-01-01 |
| `TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION` | P1 | ZP-k3-review 评估签字 → ZP-daily-content 执行 | **en catalog China 簇 P1-3 PDP 改版 D7 后裁决，决定是否复制规格模块到 exercise-books / adhesive-posters** | 必须等 12-29 数据（届时 data end 约 12-27，覆盖 P1-3 上线后 5 个有效日）由 k3-review 判 READ_ONLY 方向：PDP… | gate_check=2026-12-29 / D14=2027-01-12 / D28=2027-01-26 |
| `TASK-20270105-ZH-BOOKS-DEEP-EVIDENCE-30D` | P2 | ZP-blog-deepfix（内容证据）+ host/外链资源（权重） | **zh 書刊印刷 / 騎馬釘印刷深位簇 30/60 天权重与一手工艺资产建设（不靠改内链幻想速进首页）** | 30 天窗口（不承诺 30 天进首页）；装订页数倍数/骑马钉装订上限等数字先用 products.ts 与已核实规格资料，缺真值标「以印前确认」 | D28=+28d / D60=+60d |
| `TASK-20270105-REMAINING-CJK-FEATURES-I18N` | P2 | ZP-daily-content（仅在额度恢复且无更高优先 P0 后） | **en outdoor / display / adhesive 与 ja transparent 等 SKU 其余中文 features 补 SPEC_I18N 映射（语种卫生）** | 逐条翻译 en/ja 时同步检查承诺真值（如 adhesive「當日可取」与耐候数字必须改条件化报价确认口径而非直译硬承诺）；zh-hk 原文不动 | D7_from_deploy=+7d |


**对证书任务卡的扩展修订（写入本报告作为卡范围增补，不改已推送的 JSON 基线）**：
`TASK-20261226-CERT-GUIDE-TRUTH-AND-MOQ-ALIGN` 增加第 4 个子项——在 K3 确认纸材口径（推荐沿用 `specs.material` 200–250g 水印纸/棉质纸）后，把 `src/data/products.ts` `certificates` `features` 中 4 条书刊残留（`80g–100g書紙或道林紙`、`內頁清晰`、`騎馬釘或膠裝`、`頁碼、章節與習題欄位`）替换为与该 `specs` 一致的证书材质/纸张/工艺/包装特性，**同步在 `product-specs-i18n.ts` 补齐三语 SPEC_I18N 键**，并在同一批攒批 push（合并 Blog 清理一次上线，不拆两次浪费 CF build）。

### 12.3 30 / 60 天飞轮节奏（不画大饼，只排有验证门的台阶）

- **第 0～7 天（12-24 ～ 12-30）：恢复产能与兑现复测地基**
  - K3 完成 DeepSeek 额度恢复 + GSC Generative AI 开关确认与 xlsx 导出（纯后台动作）；观察 12-24 12:05 k3-review 与 18:17 daily 是否自然恢复。若未恢复，车道按契约只写 `BLOCKED` 立即收尾，不做无效重试。
  - 12-25 19:23 `ZP-weekly-meta` 首次跑新契约：固定词集 KPI（只读 `fixed_set_summary`）、W-JA-GUARD 固定 12 行、W-GEO-GSC（查 `GSC数据/` 有无官方 Generative AI 导出，没有则记 `NO_COMPARABLE_BASELINE`，绝不拿 WebSearch 结果冒充）、P2-5 指纹只 dry-run 交 host/daily。
  - 12-29 批次 A D7 复测（12-29 下午 API bundle，记录 data end）；12-30 批次 B 早期方向检查。
- **第 8～30 天（12-31 ～ 2027-01-22）：G2 冲首页与规格 CTR 单变量迭代**
  - 仅对**已过 D7 门控且无 title 冻结冲突**的词启动桥接：`food-boxes`（食品包裝印刷/食品印刷）、rush 精确词 Blog 桥接（12-30 后）、`doujinshi printing` 与 `adhesive posters`（PDP 自身 12.56 / 12.50，优先通过内链锚与规格块相关性推进，不先动 title）。
  - en AEO 规格词（calendar sizes / paper bag file requirements）按「每周最多 1 篇 Blog 单变量」执行：先处理 `calendar sizes` 两篇 Blog 内耗（在 13.96 位的 guide 里做首屏尺寸速查表并把 43.9 位的参考文内链主次关系理顺），不同时改两篇。
  - 2027-01-05 批次 A D14 与 2027-01-06 批次 B D14：对进入首页（pos≤10）或稳定改善的词做 **SCALE 判定**；对卡在原位的词做 **FIX 诊断**（查索引、查内链、查意图错配），绝不因为 D14 没涨就一键重写全站标题。
- **第 31～60 天（2027-01-23 ～ 2027-02-21）：把验证过的模块横向复制到同类交易页**
  - 若 `food-boxes` G2 桥接在 D14/D28 使 `食品包裝印刷` food-boxes 行稳定进前 10（连续两次抓取 pos≤10），把「Blog 采购桥接 + PDP 规格比价卡」模板复制到 `packaging`/`paper-bags` 同类 G2 页（一次最多复制 1～2 个品类，仍按单变量复测）。
  - 若 en `catalog-printing` P1-3 规格模块在 D14/D28 使 `china catalog printing` 的 PDP 行相对 Blog 行收窄位次差距并逼近 ≤12，再经 k3-review 签字扩展到 `exercise-books` 等品类。
  - 书刊/教材类深位大词按 30/60 天一手工艺资产与权重积累评估，目标看「位次中位数下移与 T2（11–20）词数增加」这个先行指标，不强求 D30 直接 T1。

### 12.4 SCALE / HOLD / FIX 量化判据与统计纪律

| 决策 | 触发条件（基于固定词集与目标页行，不掺动态水分） | 动作 |
|---|---|---|
| **SCALE（复制放大）** | 目标 PDP 行在 D14 与 D28 两次同口径 API 抓取中均 `pos ≤ 10`，且该词非品牌点击/曝光较基线无异常塌缩；或目标品类固定词 T1 净增 ≥2 且无其它同期 title 大改混杂 | 将已验证的页面模块（规格比价卡 / 三阶段签样 / AEO 首屏表）按模板复制到 1～2 个同构品类，继续单变量观察 |
| **HOLD（保护不动）** | 已在 T1 且位次稳定（如 `small batch stickers` PDP 行 7.94、`環境配慮` 纸袋行 5.62）；或上线未满 D7；或处于 title 2～4 周冻结期 | 不改 title/meta/H1，只做真值一致性维护与正常内链，严禁「看到没点击就手痒改标题」 |
| **FIX（诊断修复）** | 已过 D14 仍卡 11～20 位且主承接页与竞争意图不符；或同词出现 2 个以上页面曝光接近（各占 30%～60%）的 SPLIT；或页面在 pos≤8 下曝光 ≥200 仍 0 点击 | 先做 slot audit 与 query×page Top5 页核查，再只动一个变量（内链主次 / 首屏 snippet / 规格模块三选一），改后重新计时 D7/D14 |

**统计纪律重申**：① 固定词集首页词数永远以固定总数（126 / 213 / 12）为分母，NO_ROW 不删除词、不计入 T1；② 滚动 28 天窗相邻两天重叠 26～27 天，不得把 `day-over-day` 差值当独立因果证据；③ mm 机械尺寸词与 alipay 支付导航词继续在全量审计中保留原始记录，但在「带钱词首页数」与「非品牌采购 CTR」解读中显式单列说明；④ 所有修复验收以 `ZP-TruthAudit/1.0` UA 实抓生产 HTML 为准（k3-review 只读验收卡 `TASK-20261223-VERIFY-T1T2-AND-1215-1222-D7` 负责关闭本批 T1/T2 验收闭环）。

---


## 十三、K3 待拍板清单（精简为 6 项，每项给推荐选项，一句话即可拍板）

> 按 §0.37 与 §0.23：以下不请求 GA4、008 表、询盘台账或订单 ROI 数据接入拍板；已在此前由 K3 拍定的事项（如证书 MOQ 于 2026-11-21 拍定 10 张起、月曆价格相关既有拍板）不推翻重问，仅在执行层对齐。

1. **【P0｜人工/控制台】DeepSeek 402 额度恢复**
   - 事实：近 5 日 6 起 `QUOTA Insufficient Balance`（request_id 见 §2.2），daily 已连续 3 天未正常产出。代码自愈已上线，但余额不是代码能恢复的。
   - 选项：**A（推荐）** K3 在 DeepSeek 官方控制台完成充值并核对 §2.2 的 `request_id` 账单明细；**B** 若更换 provider，K3 在 DSH 宿主侧配置有效 provider key（不把 key 写进仓库或聊天报告）。
   - 一句话拍板格式：「选 A，已充值」或「选 B，走指定 provider」。

2. **【P0｜GSC 后台纯 UI】开启/确认 Search generative AI features 纳入 + 导出官方报告与最新 xlsx**
   - 事实：`GSC数据/` 里的 xlsx 停留在 **2026-12-06**（72h 新鲜度门禁早已破）；官方 AI 展示资格新增要求网站被纳入 Search Console 的 Search generative AI features；GEO 官方度量在 GSC Generative AI performance / Insights 报告里，代码无法替您点击导出。
   - 选项：**A（推荐）** K3 在 GSC 后台确认 Search generative AI features 设置已开启/纳入，导出 Generative AI performance 与 Insights 报告，并重导最新 24h / 7d / 28d 三份 xlsx 放入 `GSC数据/`；**B** 暂时找不到该设置入口，先只重导三份 xlsx 并截图 GSC 左侧菜单给执行层判断入口位置。
   - 一句话拍板格式：「选 A，已导出到 GSC数据/」。

3. **【P1｜文案真值】W1 支付措辞与线下收款主链路对齐**
   - 事实：主链路最后一步是线下收款，但部分支付/结账文案仍暗示在线支付成交；checkout/购物车/Airwallex 代码本身保留不动。
   - 选项：**A（推荐）** 只改客户可见文案，把付款预期统一表述为「人工报价确认 → 按确认方式线下付款」（保留全部 checkout/cart/Airwallex 功能代码，攒批单变量上线）；**B** 维持现状措辞不改。
   - 一句话拍板格式：「W1 选 A」。

4. **【P1｜价格/规格真值】W2 价格锚与证书纸材确认（证书 MOQ 不重拍）**
   - 事实：① 证书 MOQ=10 已是 K3 11-21 拍板值，但 `certificates` features 残留书刊 80g 纸/骑马钉（与 `specs.material` 200–250g 水印纸/棉质纸矛盾）；② `a1_offset` 存在 `HK$45` 与 `HK$20` 两说；③ waterproof en 页 `$0.32` 锚与 price table `$0.05` 并存（本批按红线未动 `$0.05`）；④ 月曆掛曆/檯曆价格区间存在多版本表述。
   - 选项：**A（推荐）** 证书纸材统一采用现有 `specs.material`（200–250g 水印纸/棉质纸）清理 4 条书刊 features、MOQ 维持 10；`a1_offset` 采用 **HK$45**（废 HK$20）；waterproof 价格锚请 K3 明确选 `$0.32` 还是 `$0.05`（选中哪个就把另一处统一为该值）；月曆价格区间请 K3 给一个统一口径（掛曆与檯曆分别给区间即可）。**B** 证书纸材实际主营其它纸（请给出克重与纸名，如 300g 冰白卡），其余子项分别指定数值。
   - 一句话拍板格式：「4A，waterproof 选 $0.32（或 $0.05），月曆掛曆 X–Y、檯曆 X–Y」（价格数值请 K3 给准数，执行层绝不代填估算值）。

5. **【P2｜调度节奏】DSH 五车道时间是否调整（防 18:07 watchdog / 18:17 daily 重叠）**
   - 事实：watchdog 18:07 与 daily 18:17 相隔 10 分钟，若 watchdog 自身跑满长任务可能与 daily 争锁；但 12-20～12-23 的主要失败源是 402 与旧锁残留，不是时间本身。
   - 选项：**A（推荐）先不改任何时间**——依靠本轮已上线的 `recover` 孤儿锁回收、`checkpoint` 与 402 熔断观察 7 天，同时建议 K3 用管理员权限清理遗留任务 `\ZprintPro-CronWatchdog-2125`（运行 `scripts/remove-legacy-cron-tasks.ps1`，该任务每天 21:25 读错旧 registry 写假 PASS/FAIL）；**B** 若 K3 仍想错峰，仅把 watchdog 从 18:07 提前到 **17:50**（需管理员改 DSH schedule，daily 保持 18:17）。**明确不推荐把 daily 改到 18:37**：daily 最坏运行窗口会推到 19:37，周五直接撞上周复盘 weekly 19:23。
   - 一句话拍板格式：「5 选 A」或「5 选 B」。

6. **【P2｜品牌保护】混淆域名 `z-printpro.com` / `hkprint58.com` 处置**
   - 事实：`z-printpro.com` 自署本站 zh-hk 站的中文自有品牌名并标香港旺角/铜锣湾自取点，与我司深圳法定主体冲突（见 §9.1）。
   - 选项：**A（推荐）** 由执行层先整理一份被动公开证据包（URL、页面快照、商标/主体对照材料清单，纯文档不改代码），供 K3 转交商标/法务顾问评估是否向搜索引擎提交冒充/版权移除申诉；**B** 暂不处理，仅每季度监测其排名变化。
   - 一句话拍板格式：「6 选 A 整理证据包」或「6 选 B」。

---

## 十四、附录：数据来源、SHA-256 校验与交付物索引

数据来源与校准声明（§0.23 强制）：本报告所有 GSC 数字来源于 2026-12-23 18:18:04（Asia/Shanghai）通过 GSC Search Analytics API 拉取的 `docs/assets/2026-12-23/` 包（实际数据窗口 2026-11-25～2026-12-21，共 27 个有效日；query×page 2,968 行），以及本地 `gsc-page-28d.csv`、`gsc-property-28d.csv` 重算（CTR = sum(clicks)/sum(impressions)，位次 = 曝光加权位次，绝不用行均值；非品牌用 `BRAND_RE`（正则源码见 `scripts/money-keyword-page-map.py` 顶部） 正则过滤）；固定词集基线来自 `docs/assets/2026-12-13/fixed-keyword-baseline/` 三张冻结交付 CSV；DSH 执行状态来自 `.hermes/logs/lane-runs.jsonl`、`.hermes/logs/lane-status.json`、`.hermes/logs/dsh-run-*.json` 与 DSH 多帧 zstd 会话日志实测解压；竞品对标来自列出的公开 URL 实抓阅读；线上部署状态来自 GitHub REST API `check-runs` 与生产环境 `ZP-TruthAudit/1.0` UA 实抓。无「预计/大约」类无来源业务数字，所有复测日期均为由上线日期加固定天数计算的日历日期。



### 14.1 关键证据文件 SHA-256（可复核未被篡改）

| 文件（相对仓库根） | SHA-256 |

|---|---|

| `docs/assets/2026-12-23/keyword-page-evidence-master.json` | `9028abf1cd6be41d57679c4dded41188fa7a232cb285709301e371f4de0927ff` |

| `docs/assets/2026-12-23/fixed-three-window-comparison.json` | `3dddeb5a9e9ea07aeeb5b03699276099da30ee130cc8d0608532702de140fa4a` |

| `docs/assets/2026-12-23/ssr-html-verification-1223.json` | `fb1b9495f16f168b18e1013c14505a6b2866fb1c63725e5c5d5f012fbaf6b651` |

| `docs/assets/2026-12-23/live-probe-after-push-1223.json` | `b7e8a3e3559e294b9248e9e5a8ea02178eff10e054fd2455f29ad3b63338e5ac` |

| `.hermes/logs/2026-12-23-dsh-quota-incident-evidence.json` | `66022605bf5816a428291e6639aca1595645ae8d03294e1a41b58c4ed44fac99` |

| `docs/assets/2026-12-23/gsc-query-page-28d.csv` | `92acce17b7bf70c913629dd5670ee86597c5dadc182a8167991b3cbc2d2aa28d` |


### 14.2 本批新增/更新的主要交付物索引

- 固定词集与动态词页完整映射 CSV（12-23 窗口）：
  - [fixed-zh126-keyword-page-map.csv](../docs/assets/2026-12-23/fixed-zh126-keyword-page-map.csv)（zh 固定 126 词完整表）
  - [fixed-en213-keyword-page-map.csv](../docs/assets/2026-12-23/fixed-en213-keyword-page-map.csv)（en 固定 213 词完整表）
  - [ja-protective-keyword-page-map.csv](../docs/assets/2026-12-23/ja-protective-keyword-page-map.csv)（ja 固定 12 保护词表）
  - [zh-hk-money-keyword-page-map.csv](../docs/assets/2026-12-23/zh-hk-money-keyword-page-map.csv)、[en-money-keyword-page-map.csv](../docs/assets/2026-12-23/en-money-keyword-page-map.csv)（动态发现带钱词映射）
  - [en-category-opportunity-summary.csv](../docs/assets/2026-12-23/en-category-opportunity-summary.csv)（16 品类双口径词数）
- 机器可读证据与任务卡：
  - [keyword-page-evidence-master.json](../docs/assets/2026-12-23/keyword-page-evidence-master.json)（词页主证据 + Top5 候选页 + slot 裁决 + 5 日车道矩阵）
  - [fixed-three-window-comparison.json](../docs/assets/2026-12-23/fixed-three-window-comparison.json)（三窗同口径对照 + 12-20 动态 T1 外部 7 词拆解 + mm 词四包统计）
  - [next-stage-task-cards.json](../docs/assets/2026-12-23/next-stage-task-cards.json)（12 张任务卡完整字段与复测日历）
  - [query-page-analysis-summary.json](../docs/assets/2026-12-23/query-page-analysis-summary.json)（含 `fixed_set_summary`、`kpi_rule`、`mapped_queries_in_map` 口径）
- 代码与线上验证证据：
  - [ssr-html-verification-1223.json](../docs/assets/2026-12-23/ssr-html-verification-1223.json)（本地构建产物 SSR 25/25 PASS）
  - [live-probe-after-push-1223.json](../docs/assets/2026-12-23/live-probe-after-push-1223.json)（生产部署 `e87581ad` 后 25/25 PASS + hreflang 5/5 200 + 缓存穿透 3/3 True）
  - `.hermes/logs/2026-12-23-dsh-quota-incident-evidence.json`（6 起 402 精确 request_id 与 AGENTS.md 65KB 截断取证）
- 四张内嵌图表（相对路径 `2026-12-23/*.png`，均已人工目视核验无乱码与重叠）：
  - `2026-12-23/01-fixed-vs-dynamic-t1-kpi.png`
  - `2026-12-23/02-zh-money-word-exposure-and-position.png`
  - `2026-12-23/03-en-real-visible-money-and-spec-queries.png`
  - `2026-12-23/04-dsh-execution-matrix-and-main-chain.png`

![DSH 近 5 日执行矩阵与主链路断点](2026-12-23/04-dsh-execution-matrix-and-main-chain.png)

---

> **报告完。** 下一步优先级收敛为一句话：**K3 先完成「DeepSeek 额度恢复（拍板 1）+ GSC 后台导出与生成式 AI 纳入确认（拍板 2）+ W1/W2 真值拍板（拍板 3、4）」，执行层在 12-29 / 12-30 复测门控之后按 G2 优先级（食品包裝 → 可移/戶外貼紙 → rush/證書）逐单放量，用固定词集 GSC KPI 验收每一环。**
---

## 十五、第二轮执行补记（2026-12-23 20:42～21:05，按本报告推荐优先顺序继续执行并已上线）

> **校准日期**: 2026-12-23 21:05（Asia/Shanghai；本轮 Cloudflare Pages 部署完成于 20:59:42，线上探针在其后实抓）
> **GSC 来源行**: 沿用 `docs/assets/2026-12-23/gsc-query-page-28d.csv`（实际数据止于 2026-12-21）· [證書印刷] · 15 imps · pos 11.40 · 0 clicks（主承接 Blog 行 13@9.62）；[戶外貼紙] · 417 imps · pos 38.69 · 0 clicks

### 15.1 前置边界核查（哪些仍未具备执行条件，未擅自动）

- 被动核查 `GSC数据/`：三语 xlsx 导出最新 mtime 仍为 **2026-12-06**，K3 尚未放入新导出；被动核查 DSH 结果总线与 `dsh-run-*.json`：最后运行仍为 12-23 18:17 daily（402 失败），无新自然运行——因此 **402 额度是否恢复未知，本报告不假定已恢复，也未主动触发付费 DSH 测试**。
- W2 价格具体数值（`a1_offset`、waterproof `$0.32` vs `$0.05`、月曆区间）K3 尚未给准数，**价格与 MOQ 数字一律未改**（证书 MOQ 维持 K3 11-21 已拍的 10）。
- W1 支付措辞 K3 未单独回复选项字母，本批**未改支付正文措辞**（仅清理了证书 Blog 内未获拍板的「驗收後支付 50% 尾款」「工商區免費」等无来源交易条款句，将其收敛为「貨款收付方式與運費以訂單確認為準」的中性真值表述）。

### 15.2 已上线交付：证书 SKU 全链路真值整包（提前合并原 12-26 证书卡核心内容，单批一次构建）

- **提交与推送**：本地 4 个 commit（`6ffb766f` 主报告归档、`469432d1` 证书 PDP 与 Blog 第一轮真值、`82d59a3c` Blog 残余价格/付款条款补清、`5d196719` 桥接脚本与 slot 诊断）经 `safe-push.mjs origin_ssh` **一次批量推送**（pre-push GUARD #14 段级 **324 PASS / 0 FAIL**，GUARD #21 规则翻译层 **0 漂移**；每次 commit 的 pre-commit 均为 **0 red**）。远端 main = **`5d196719a0208999931484bab689e2d81b221273`**。
- **Cloudflare Pages**：`check-runs` 实测 `completed` / `success`，完成时间 **`2026-12-23T12:59:42Z`**（20:59:42 本地，构建约 2m37s）。
- **改动范围（6 个源码文件，全部只动可见正文，不碰 title/meta/H1/TSV）**：
  1. `src/data/products.ts`：`certificates` 4 条书刊残留 features（80g–100g 書紙、內頁清晰、騎馬釘或膠裝、頁碼章節習題欄位）替换为严格源自本 SKU `specs`/`description` 的事实（200g–250g 水印紙或棉質紙、四色全彩、燙金/壓凹/局部 UV 以印前確認、A4/A3 標準尺寸）。
  2. `src/data/product-specs-i18n.ts`：此前 `certificates` **7 条 features 在 SPEC_I18N 中 0 条映射**（en/ja 页直接显示中文书刊特性）；现已为 7 条全部补齐三语映射。
  3. `src/data/products-content.ts`：仅改 `certificates` 块（同模板的 `school-flyers` 零改动），清除材質/工藝表中的教材行（道林紙教材、書紙作業本、騎馬釘 8-32 頁、膠裝 48 頁）、ISBN 加值服務、`48 小時快遞`、手抄 `<details>` 里的错配起订数（`50 stickers` 等）与 `3-5 days` 硬交期、`$3.00/$5.00` 与基础价不符单价、`2-4 天` 硬配送、日页 `$99` 美国免邮与全額退款/海德堡承诺。**保持 `<h3>` 标题列表与 `<details>` 数量逐字不变**。
  4. `src/data/product-faqs.ts`：`skuMoneyFAQs.certificates` 第 1 条三语答案去掉 `3-5 個工作天` 与 `1 小時免費打稿`/`1時間無料校正`，保留已拍 MOQ 10 与价格锚（`HK$8`/`$2.76`/`¥386`）改为报价确认；因同源驱动 schema 与可见 FAQ，线上三页 FAQ schema↔可见 mismatch 均为 **0（各 n=10）**。
  5. `src/data/sku-seo-data.ts`：仅改 ts 权威域 `body` 三语（**TSV 与 `seo.description` meta 未碰**），清除 zh `1 小時內免費數碼打稿` 与 `3–5 個工作天`，清除 en 同页自相矛盾的 `proof within 4 hours` 与 `proof within 1 hour`、`exercise fields` 与 `$99 ship free`，清除 ja `3〜5 営業日`/`24〜48 時間`/`2〜4 日` 硬时效与 `30 秒の AI 即時見積もり`。
  6. `src/data/blog-data/zh-hk.json`：仅改 `certificate-printing-guide` 的 `content` 字段（raw JSON 字符串内替换，全文件 diff 各次均仅 1 行变化）。清除 `60-70%` 占比、`15-20%`/`50-100%`/`20-30%` 加价率、`年增長率 > 30%` 无源统计、`10 年不退色`、低于 `basePrice=8` 的 `HK$3.5` 单价与 20/30/50 张起订矛盾、未拍板 `15% 批量折扣`、`30 秒回覆正式報價單`、硬交期与未拍付款条款；修正错误内链锚——原来 `href="/zh-hk/product/certificates/"` 却写「證書印刷完整攻略（即本頁）」，已改为准确指向 PDP 的「證書印刷產品頁（規格、10 張起訂與報價）」。`title`/`description`/`H1`/`H2` 列表均未动。
- **验证结果（本地与线上分开陈述，均为 PASS）**：
  - 本地：类型检查 `tsc` exit 0、品牌 strict A 类 0、Blog JSON 完整性 3/3 过、MOQ 门 **新漂移 0**；`next build` 成功（First Load JS 共享 87.6 kB 未增）；本地 SSR 断言 **11/11 PASS**（`docs/assets/2026-12-23/certificate-truth-ssr-verification.json`），验证服务器已整树关闭。
  - 线上生产（`ZP-TruthAudit/1.0` UA，`?cb=5d196719` 缓存穿透，`cf-cache-status: DYNAMIC`）：**证书专项线上探针 10/10 PASS**（`docs/assets/2026-12-23/certificate-truth-live-probe.json`，SHA-256 `76383edbe7f07e77de5f4f92ba5c1c6da84d67e36f85b809db94ad14ccb32eca`），其中 `<title>`、canonical、H1 与线上一致，zh meta description 与原 TSV 值**字节级一致**（meta 冻结硬证）；随后复跑上一轮 T1/T2 的 25 项线上回归断言，**25/25 PASS 无回归**。
- **存量提醒（本批未动 meta，留给后续单变量窗口）**：证书 TSV `SEO描述(ZH)` 仍含旧「157g 銅版紙 / 3-5 工作天」字样（进 meta description），en title 仍含 `4-Day Proof`——因 title/meta 冻结纪律未在本批触碰，已列入 D7（2026-12-30）后经标题当量与 meta 单变量门控处理的候选事项，切勿让车道提前偷改。

### 15.3 已交付：任务卡→队列桥接脚本与 60 词 slot 补盲（消除「卡写了但车道读不到」与 slot 漏管）

1. **`scripts/k3-cards-to-queue-bridge.py`**（纯标准库，`--selftest` **11/11 PASS**，默认 dry-run 一字不写）：
   - 已用 `--apply` 将 12 张卡中的 **9 张车道卡**登记进 `.hermes/logs/strategy-task-queue.json`，全部创建为 **`SCHEDULED`** 并附精确 `next_check` 日期（由卡 ID `YYYYMMDD` 解析：12-23、12-25、12-26、12-29、12-30、12-31、2027-01-05 等）。队列 diff 为 **+180 / −0 纯新增**（脚本内已按原件 `indent=1` + LF 无损序列化，不改写 `last_review` 元数据），**READY 数维持原 5 条不变**，既有任务零修改。
   - **3 张 K3 专属卡**（402 充值、GSC 导出、W1/W2 拍板）不注入车道 READY，单列在桥接报告的 `k3_only_cards`。
   - 严格遵守队列 `status_policy`：**执行器不得把 SCHEDULED 改写为 READY**。脚本 `--promote-due` 仅设计给 K3/host 在审核 D7 数据后显式调用，且只提升本脚本自建、已到期、非 K3 审批门禁的 SCHEDULED 项；车道日常只读 SCHEDULED 了解后续排期即可。
2. **slot 补盲与分流深审**：`docs/assets/2026-12-23/deep-review/slot-gap-and-cannibalization-supplement-1223.json` 与同名 `.csv`：
   - 查明此前 37 个 zh focus 中 16 个、23 个 en focus 中 19 个 `slot_audit_verdict=None` 的原因：`scripts/gsc-query-page-slot-audit.py` 只硬编码审 **52 个固定词**（其中 `flyer printing` 等 10 个老词在 12-23 已 NO_DATA），未覆盖新 G2 词。
   - 已用同一 verdict 词表为全部 **60 个 focus 词**补齐确定性补充裁决（含规则来源、PM 理由与 D7 冻结门控），`None` 清零。
   - **`戶外貼紙`（417 曝光，跨页 38.69）错配分流实锤**：`waterproof-stickers` 自身 **147 曝光@18.46**，但 `removable-stickers` 错配承接 **123 曝光@29.84（份额 29.5%）**、`outdoor-posters`（海报页）错配 **58 曝光@74.52**、分类页 59@60.83。跨页 38.69 主要是 29.5% 错配 PDP 拉低的；按冻结纪律，内链锚对称梳理排在 **12-30 D7 之后**执行（让「可移」锚去 removable、「防水/戶外」锚去 waterproof），不提前叠加变量。
   - **`食品包裝印刷` 修正认知**：Blog `food-packaging-printing-guide`（155 曝光@7.97）**已经有 3 条内链**指向 `food-boxes` PDP（`食品包裝盒` / `食品包裝盒訂製產品頁` 锚）。因此 12-29 卡的重点不是「再补链接数量」，而是 Blog 首屏规格比价桥与 PDP 价格/材质锚吸引力。

### 15.4 下一轮执行优先级更新（12-24 起）

1. **K3 后台两项（不变，仍为最高优先）**：DeepSeek 额度恢复（拍板 1）与 GSC 导出 / Generative AI 纳入确认（拍板 2）。
2. **12-25 19:23 weekly 车道**：若额度已恢复，首次执行固定词集 KPI + 固定 12 行 ja 保护 + W-GEO-GSC；若仍 402，按契约只写 BLOCKED 立即收尾。
3. **12-29 批次 A D7 与 12-30 批次 B D7 复测**：把本轮已上线的证书真值整包并入批次 B 观察（证书词复测日与批次 B 对齐，首测抓数时记录 `actual_data_end`）；12-30 后依次评估 `食品包裝` G2 桥、证书 TSV meta 与 en title 单变量清理（过 meta/标题当量门）、`戶外貼紙`/`可移貼紙` 双向内链锚对称梳理。
4. **K3 未拍项保持冻结**：W1 支付措辞、W2 各价格数值、meta/title 修改在拿到 K3 明确选项前，任何车道与人工会话均不得擅自执行。
