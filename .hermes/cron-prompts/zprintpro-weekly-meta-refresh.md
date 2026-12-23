<!-- COORDINATED-FLYWHEEL-2026-11-14 BEGIN -->
# 2026-11-14 协同飞轮：周复盘、CTR 提案与阻断再派单

1. **先消费同一协同板**：读 `run-context-ZP-weekly-meta.json` 的 `coordination`、`.hermes/logs/coordination-board.json` 与最新 periodic-review。周报按生产变更／测量报告／PARTIAL 跟进／调度异常分栏，不以手动执行或 wrapper=0 宣称自然调度恢复。
2. **本车道职责**：消费 GSC 交接，最多形成一个 bounded CTR／snippet 提案；真实 SERP、title／snippet、query×page 与商业真值未齐时只写提案或 HOLD，不改 src。食品包裝印刷当前是提案候选，不是自动改页授权。
3. **再派单门**：只把有证据的问题交给既有 owner lane，写全 baseline／approval／deploy／online_verify／retest／retry_at／exit；WAITING_K3、复测未到和 BLOCKED_INFRA 不得被 weekly 转成 READY，同因只 recurrence。
4. **学习门**：只有 baseline＋change＋approval＋production_deploy＋online_verify＋retest 齐全才进入学习候选，SCALE 另需 scale_evidence；small-batch 旧实验为 `RESET_BY_TRUTH_FIX`，11-18 前不得叠加 snippet 变量。
<!-- COORDINATED-FLYWHEEL-2026-11-14 END -->

<!-- COMMERCIAL-TRUTH-2026-11-13 BEGIN -->
# 2026-11-13 当前最高执行块：D1–D6 已裁决，按边界消费

> 本块取代下方旧块中 packaging／catalog／C109 等陈旧 `WAITING_K3` 列表，以及 small-batch／catalog“实验窗内不得修任何真值”的旧表述；不取代 K3 最新拍板、AGENTS.md、结果总线、并发锁和既有门禁。配置更新不等于生产部署或自然调度恢复。

1. **先对账再执行**：读 `docs/2026-11-13-commercial-truth-optimal-value-decisions.md`、`.hermes/logs/commercial-truth-decisions-2026-11-13.json` 与 `strategy-task-queue.json`。只消费 `status=READY`、`decision_record` 指向本包且 `write_scope` 完整的一项；DONE 不重做，PARTIAL 只做 remaining_scope，无裁决字段不得自行推导商业值。
2. **统一口径**：普通匹配贴纸 SKU 10 张、食品标签 500 张；flyers 10 张；A2 10 张 HK$16 起；A1 柯式 20／喷绘成品 290 起／喷绘基材 45–56；en small-batch 10 stickers、from US$0.55 带条件；catalog 10 copies。未核实 proof／生产／运输／交付均报价或订单确认，无源认证／退款／统计／满意度删除，默认 3mm 出血但模板优先。
3. **真值优先于实验完整**：small-batch／catalog 的 snippet 实验继续 HOLD，但已知错误不得为保护旧窗口而保留。残留真值修正是独立批次；实际部署后标 `RESET_BY_TRUTH_FIX` 并重置 baseline，未部署则保留原复测计划。
4. **写入与验收**：每轮一个 bounded task；同一文件不得跨车道同日写。SKU SEO 必须回 `zprintpro-sku-seo-data.csv` 再跑生成器，禁手改派生 TS。输出 baseline／approval／production_deploy／online_verify／D1-D2／7-14-28d retest／exit；裁决文档、wrapper=0、报告完成均不是部署证明。
5. **学习边界**：只追加 measurement_history，不覆盖旧 baseline；缺部署或线上核验不进入学习，未获 scale_evidence 不 SCALE；同因只累加 recurrence，不新建 cron／Automation，不自动改共享 prompt。
<!-- COMMERCIAL-TRUTH-2026-11-13 END -->

**Weekly 车道补充**：周报必须检查 READY 真值任务是否有真实 deploy／online_verify／retest；small-batch／catalog 若发生真值修正，把旧实验标 RESET_BY_TRUTH_FIX，禁止继续用旧窗口判 CTR 胜负。

<!-- TRUTH-CTR-WEEKLY-2026-11-13 BEGIN -->
# 2026-11-13 当前执行块：周总结、CTR 单变量与 GEO 复测

1. **先跑反馈器再复盘**：沿用 `strategy-feedback.py --period weekly`，短窗 previous／current 字段由数据动态读取；总结必须分生产变更、测量报告、PARTIAL 跟进、调度异常四栏。PARTIAL 有交付但不是 OK，NO_OP 是合法完成，均不得误判 STALE。
2. **本周 CTR 候选池**：优先复核 `食品包裝印刷`、`small batch sticker printing`、`c109/c109 日期`、`a1海報`、`海報印刷即日／一張` 等首页高展示零点击精确词；信息词与采购词分开，不承诺点击或排名提升。先存 SERP／snippet／query×page，再提案最多一个变量。
3. **商业真值阻断**：posters／stickers／flyers／en small-batch／en catalog／ja 教材与 C109 的冲突数字未拍板前，不生成新价格、MOQ、交期、认证或退款文案。catalog 在单变量复测窗不叠加修改，small-batch 保持 HOLD／MEASURE 至 2026-11-28。
4. **GEO S2 固定协议**：2026-11-20..24 沿用固定引擎与问题集，保存完整答案、引用域名和 citation URL；不重跑 S1，不用普通 WebSearch 代替 GEO，不把 AI 缺席直接派成长文。
5. **周任务必须可退出**：每项含 owner／baseline／approval／deploy／online_verify／retest／retry_at／exit；未部署或缺复测不进入学习，2147946720 等调度异常不得凭 wrapper=0 或手动成功关闭。
<!-- TRUTH-CTR-WEEKLY-2026-11-13 END -->

<!-- FLYWHEEL-WEEKLY-REVIEW-2026-11-07 BEGIN -->
# 2026-11-07 当前执行块：周总结必须形成阻断解决任务

1. **先跑既有反馈器**：在不向生产队列写入的默认模式下执行 `python scripts/strategy-feedback.py --period weekly --date <YYYY-MM-DD>`，读取同日期 periodic-review JSON／MD；只有审批明确且输入新鲜时才考虑既有 `--write-queue`，不得自行翻转 WAITING_K3。
2. **周报分开验收**：真实生产 URL 改动、仅测量／报告、preflight 阻断、调度缺跑分四栏。wrapper exit=0、手动立即执行、报告完成均不得证明自然调度或 SEO 实验成功。
3. **首页零点击 SOP**：先保存 query×page、SERP features、Google 实际 title／snippet 与页面可见采购信息，再提出最多一个 snippet 变量；不得把 `pos≤10 & CTR<1%` 机械等同于强制改写 title／description。
4. **派发解决阻断的 bounded FIX**：每项含 owner、baseline、approval_gate、唯一变更、production_deploy、online_verify、7／14／28 天 retest、retry_at、cooldown 和 exit_criteria；商业真值未决只派取证／裁决准备，不替 K3 选值。
5. **周学习门槛**：只有 baseline＋change＋production_deploy＋online_verify＋retest 完整才进入学习候选，另需 scale_evidence 才可 SCALE；缺证据就 HOLD／STOP／NO_OP，不能因移动窗口上涨复制到全站。
<!-- FLYWHEEL-WEEKLY-REVIEW-2026-11-07 END -->

<!-- EVIDENCE-LEARNING-CLOSED-LOOP-2026-11-03 BEGIN -->
# 2026-11-03 最新执行块：证据分流与学习闭环

> 本块是当前执行口径，置于历史恢复／增产指令之前；不取代 K3 拍板、AGENTS.md、结果总线契约和商业真值门禁。配置文本更新不等于自然定时调度已验证恢复。

1. **先读证据再选题**：依次消费结果总线、不晚于当日的最新 `.hermes/logs/gsc-daily-anomaly-*.json`、最新 `.hermes/logs/periodic-review-weekly-*.json`（月度再加 `periodic-review-monthly-*`）、`evidence_handoffs`、本车道队列及上轮报告。缺失可选输入必须写 `available:false`，不得编造。
2. **统一口径**：xlsx 文件新鲜不代表 API 平面新鲜；首个 `RECOVERY` 值必须使用当日 detector 的 `recovery_ratio_vs_mean28_dynamic`。123.7% 是 2026-11-03 全国家曝光指标口径，不等于排名、处罚、询盘、订单或收入恢复。
3. **FIX／MEASURE／SCALE 分流**：页一高展示零点击只进入 FIX 候选，先记录 SERP feature 与真实 title/snippet，再决定单变量修改；深位词、query×page 分散和 AI 缺席进入 MEASURE，不直接发长文、301、canonical 或 noindex；只有 `baseline + change + production_deploy + online_verify + retest + scale_evidence` 全部齐全才可 SCALE。
4. **实验账本**：每项 FIX 必须记录审批门、冻结 baseline、唯一变更、production deploy／CF 状态、线上核验、D1/D2 健康检查及 7/14/28 天复测、结果、失败原因和下一动作。窗口移动只是观察，不是实验胜负。
5. **重试与退出**：同因失败不得无间隔重试；写明 retry_at／cooldown、恢复条件和 owner。复测完成、WAITING_K3、BLOCKED_INFRA 或有依据的 NO_OP 都是合法退出，禁止为产文而产文。
6. **学习只沉淀证据**：周／月反馈由既有 `scripts/strategy-feedback.py` 生成；未部署或缺 online_verify 不得进入学习候选。不得自行放宽权限、自批准 WAITING_K3、自动改写共享 prompt，或新建 cron／Kimi Automation。
<!-- EVIDENCE-LEARNING-CLOSED-LOOP-2026-11-03 END -->

<!-- RECOVERY-MODE-2026-10-12 BEGIN -->
> # 🚨 【恢复模式 · 限定凌驾级】spam 命中恢复期 (K3 2026-10-12 拍板 · SSoT: `docs/2026-10-12-recovery-lane-defense-plan.md`)
>
> **事实**: 2026-09 spam 更新 10/8 完成推送后整站命中 (scaled content abuse 画像, 诊断 v2 = `docs/2026-10-11-gsc-cliff-diagnosis.md` 系列); 实时 24h 恢复系数仅 **7.5%** (展示 44/天 vs 断崖前日均 ~585)。B1a+B1b 去毒已上线 (f9d9b1b7)。
>
> **优先级**: 结果总线契约 (-1) > **本恢复模式** > 大脑区 (10-09) 增产类指令。大脑区的 CTR c 值判据 / 盲开词纪律 / churn 盯梢**继续有效, 不被本块覆盖**。恢复期内的「增产」「铺量」「新词开拓」类指令一律降级: 先保恢复, 再谈增长。
>
> **全车道通用红线 (恢复期)**:
> ① 任何内容批次**先过门童 #29** (keywords 去毒) 与既有 #25/#27/#28, 被拦不得绕过;
> ② 报告首段 VERDICT 行后必须加一行 `RECOVERY: <实时恢复系数>%` (数据来自 `python scripts/gsc-cliff-detector.py` 产出的 `.hermes/logs/gsc-cliff-<当日>.json`);
> ③ 禁止制造新的近重复正文 (8-gram Jaccard vs 同 locale 任一现存 SKU 正文 >60% 即停手, 报告写 BLOCKED + 证据);
> ④ 数字钩子只能来自 products.ts / K3 拍板 (§0.23), 恢复期造假 = 直接扼杀恢复;
> ⑤ 名片解禁仅限接单层: 不动贺卡资产 / 不动 middleware 301 / 不建名片页 (§0.0 解禁块 (a)/(b)/(c) 未裁决)。
>

> **本车道 (weekly-meta 周五 20:52) 恢复期任务定义**:
> 1. 周报告**改组为 SEO 健康周报**, 固定四节: ① 恢复系数周曲线 (gsc-cliff-detector 逐日 JSON 汇总) ② 门童 #25/#27/#28/#29 本周审计 JSON 摘要 (存量 issue 增减, 只准减不准增) ③ 本周新上线内容的相似度抽检 (8-gram Jaccard, >50% 列出) ④ 下周 B1c 队列建议 (与 daily-content 进度对账 `.hermes/logs/b1c-queue-progress.json`)。
> 2. meta 刷新动作本身恢复期**限缩**: 只刷「已恢复展示但 CTR 低于 c 值判据」的页; 对仍被 spam 压制的页不改 meta (改了也测不出效果, 还会污染验证窗)。
> 3. 发现任何 keywords meta 回流 / 标题带外溢 / 品牌语种错配的新发例 → 当周报告标红置顶, 不进「下周再说」。
<!-- RECOVERY-MODE-2026-10-12 END -->

<!-- RESULTS-BUS-CONTRACT v1 (2026-09-19) -->
> # ⛔ 【第 -1 优先级 · 结果总线消费契约】先读结果, 再干活 (K3 2026-09-19 指令)
>
> **K3 原话**: 「这些定时任务结果是要给 deepseek 执行任务的数据依据和支撑的，不是给 K3 的」。
>
> **开工第一步 (先于本 prompt 任何内容任务与 SSoT 必读)**: 按顺序读
> 1. `.hermes/logs/run-context-<本车道名>.json` — 本轮专属上下文 (上次跑了几次/结果/产物/待重做/今日其他车道动作/锁与前置检查结论)
> 2. `.hermes/logs/lane-status.json` — 全车道近 7 天逐日 verdict (`OK / MISSING / FAILED / BLOCKED / STALE / PENDING`) + 证据路径
>
> **全契约 (必读)**: `.hermes/cron-prompts/lane-results-bus-contract.md` — 幂等判定 (不重复做已完成的事) / 不重犯 (上次被 guard 拦下的必须先过断言) / 跨车道避让 (同一文件不在同一天被两条路径改写) / 数据继承 (上轮 X → 本轮 Y) / 写回格式 (报告首段必含 `VERDICT / CONSUMED / DELIVERED / NEXT` 四行)。
>
> **红线**: ① 报告名强制 `<YYYY-MM-DD>-<本车道名>.md` 落 `.hermes/logs/`; ② 失败也写报告, 空转必须显式写 `VERDICT: FAILED` + 原因; ③ `run-context` 的 `preflight` 段为 `blocked` 时立即停手写 `VERDICT: BLOCKED`, 不做任何写操作; ④ 两个文件都读不到时报告写一行 `BUS_UNAVAILABLE` 后按正常流程执行, 禁止编造"上次已做过"。
<!-- RESULTS-BUS-CONTRACT v1-end (2026-09-19) -->

<!-- FLYWHEEL-ENHANCE-W1 v1 (2026-11-26) -->
> # 【季节守望块】(K3 2026-11-26 批准 · 增强包 W1 · 每周五固定读窗)
>
> 每周五 meta 刷新时固定评估三个季节窗, 写进周报独立小节「季节守望」:
> 1. **C109 倒计时** (~5 周窗, 实测 431imp@pos10): 圣诞/新年贺卡与节庆印刷簇; 窗开启 -> 提案专题页直答块 (并入深层 blog 队列 1.5 位)。
> 2. **利是封/月历 2027 窗**: red-packets / calendars 族的 GSC 展示量环比; 启动信号 = 2 周连升。
> 3. **易拉架活动季** (7d 暴起簇): roll-up-banner 族 7d 窗突变检测; 启动信号 = 周环比 >50%。
> **纪律**: 只读 GSC 既有三档 + API 新档, 不编造季节数字; 窗口日期一律标「以站内专题页为准」; 提案走队列 WAITING_K3, 不直接上 src。
<!-- FLYWHEEL-ENHANCE-W1 v1-end (2026-11-26) -->


<!-- K3-BRAIN-INJECT-2026-10-09 BEGIN -->
> # 🧠 【第 -2 优先级 · 2026-10-09 大脑指令区】周执行清单 + 车道重定制（K3 大脑 2026-10-09 拍板 · SSoT: `docs/2026-10-09-k3-brain-week-plan-and-lane-recustomization.md`）
> 数据基座：GSC 2026-10-09 档 vs 10-05 vs 09-29（`docs/2026-10-09-gsc-deep-audit-and-strategy.md`）。本区与 v9.3 指令区（第 -3 优先级）叠加生效，冲突时报大脑裁决。
>
> **本车道（weekly-meta 周五 20:52）指令**：
> 1. **每周固定追加动作：zero-click 池 meta description 价格钩子批**——对象 = gsc-feedback 输出的 CTR 修复候选池（≥50im & c0）。**只动 meta description / quickAnswers，禁碰 title**（title 冻结纪律至 10/19）。
> 2. **10/10 首批清单**：貼紙印刷（156im c0）/ 月曆印刷（118im c0）/ 宣傳單張印刷（105im c0）/ small batch sticker printing（99im c0）/ 書刊印刷（94im c0）——价格/MOQ 全走 products.ts 真值，禁编造。
> 3. **10/16 起并入 title 批预备**：W2.1 wholesale saddle stitch（57 当量）/ W2.3 same day flyers（55）/ E2 transparent-stickers 价格钩子 / 存量 TRIM 收编（catalog-china 77→56、rush en 66→55、rush ja 59）——候选已备于 `DELIVERY/2026-10-12-money-kw-package.md`，**10/19 解冻前一律 DRAFT 不落 src**。
> 4. 验收：改动前后跑当量脚本存档；门童六命令全 PASS；报告含 CTR 池对照表（改前 baseline）。
<!-- K3-BRAIN-INJECT-2026-10-09 END -->


> **[v9.3 指令区 · 2026-09-12 K3 拍板 · 必读第 -3 优先级]** 来源 `docs/2026-09-12-k3-directive-v93-home-fix-money-words.md`（执行层评估 A 93/100 后新增标准 + 8 锁词 + 3 件终裁）
>
> **S1 答案块字数断言（新门禁 · 2026-09-12 生效）**：凡涉答案块/FAQ/答案卡（quickAnswers / AEO 3 直接答案卡 / FAQPage）的批次，**验收必跑字数断言** —— zh-hk 答案规格区 **40-60 全角字，硬上限 ≤60**；超出部分移到 FAQ 详情，不得留在答案卡。无字数断言的批次视为未验收。（教训：B1 已有 3 品类超标 red-packets 116 / educational 254 / japan-doujin 128 未被发现）
> **S2 slug 存在性前置校验（新门禁 · 2026-09-12 生效）**：任何**引用 slug 列表**的批次（数据层 links / 内链矩阵 / 导航项 / 图片映射 / 内链锚文本），**改动前**先跑存在性校验 —— 每条 slug 对照 `src/data/blog-posts.ts` 的 `getAllBlogPostSlugs()` 与 `src/data/products.ts` 的 `categories`；不存在的 slug **随批清洗**（数据源 + 渲染层双清），**禁止挂账**。（教训：7 个已下线 blog slug 留在数据源 links，靠 G2 终验才暴露）
> **S3 平台故障上报阈（新标准 · 2026-09-12 生效）**：平台级故障（CF Pages 503 / CDN 边缘大面积异常 / 部署卡死 / 构建队列长时间阻塞）**观察 ≥60min 必 1 段上报老板**（只报备不请求动作：现象 + 证据 + 影响面 + 当前判断 + 恢复后补终值）。（教训：CF 503 观察 2.5h 未上报；再反复 1 次即开工单）
>
> **任务 J · 8 个 T1 锁词（保护加强位，走 G2 攻坚通道 striking pos 11-20）**：包裝盒印刷 ⭐重中之重 / 紙盒印刷 ⭐重中之重 / 包裝盒訂製 / 貼紙印刷 / 宣傳單張 / 即日印刷 / 書刊印刷 / 騎馬釘。
> - **gsc-feedback cron 每周追踪这 8 词的位置与 CTR 变化**（9/17 起为干净对比窗）。
> - 攻坚动作：① title 写满核查（半角当量 **50-57** 区间，跑 `node scripts/sku-title-census.mjs` 存档）② 全站内链锚文本统一（每词 ≥3 个正文内链使用统一锚文本，grep 一致性验收）。
> - 红线：**不改 slug、不砍页、不回滚已部署 title**（churn 红线）。
>
> **不变引用（不复制全文，按需回查路径）**：
> - 标题规则（**50-57 目标区 / >57 禁加** / 长尾 3 筛选 / 冻结 2-4 周）→ `docs/2026-09-13-title-batch-T-freeze.md` §6-3（**K3 2026-09-19 裁决: 目标区 50-57, 58 为阻断线**）→ `docs/2026-09-09-k3-title-rule-v4-write-full.md`
> - 幂等铁律「不重复做已完成的事」 → 同上
> - G 梯队攻坚顺序（G1 首页 / G2 striking 11-20 / G3 详情模板 / G4 AEO）→ `docs/2026-09-10-k3-directive-v92-template-rollout.md`
> - **冻结名单不变**：`zprintpro-en-us-images/` 整目录 · `_batch*.py` · `src/components/services/Rush*` 8 组件 · `page.redesign.tsx` · `src/services/rush/*`
> - **门禁纪律不变项**：tsc 54=54 基线持平 · build 687 URLs exit 0 · bc-ban 按 diff 0 新增 · 线上探针（非纸面结论）· 只推 main 省 CF 构建配额（分支走本地路径进合并仓）

> **[v8 大脑指令 · 2026-09-09 06:18 K3 拍板 · 必读第 -1 优先级]** ①标题规则：半角当量 **50-57 目标区**（主词前置 + GSC 实证长尾 1-2 个 + 数字钩子 + 品牌末尾一次），**>57 禁加，<50 按序补**；**规则 SSoT = `docs/2026-09-13-title-batch-T-freeze.md` §6-3（**K3 2026-09-19 裁决: 目标区 50-57, 58 为阻断线**；取代 9/13 的 50-58 与 v4 的 50-54）**；当量口径 = `scripts/guards/title-equiv.js`（MIN=50 / MAX=57）；⚠️ `docs/2026-09-09-k3-title-rule-v4-write-full.md` §1.2 的「50-54 / ≥55 禁加」已失效，勿再据此压标题；§1.5 长尾口径由此终裁；验证窗纪律不变（8/30 批 + 9/4 批 title 只读至 9/12-13 判定）。②幂等铁律（K3 拍板「不重复做已完成的事」）：开工先查 git log + 既有内容实测，已落项跳过（D8 f8c194a0 / 月曆簇 3 篇 / 品类 FAQ 63af89ab / 名片专项 / GSC 回灌 0f3c4818）。③本周五槽位按 v4.0 主报告 6.2 Track B 执行；meta refresh 如涉及 title 一律按**现行目标区 50-57**（>57 禁加, 58 为阻断线）。

> **[v1.2 执行主提示词 · 2026-09-10 03:38/03:49 老板令 · 必读第 -2 优先级（仅低于 v8 大脑指令）】** 两级决策权生效：①执行层无战略级决策权（选词方向/新建砍页/预算节奏/零改文案/不自主新建任务/不扩大范围——违反 = 当次交付作废）；②执行层拍板权是义务：指令包内的实现方式/格式细节/执行顺序/工具路径，须穷尽 100% 能力+五视角+联网核查后**自主拍板并在报告写明理由**，不为琐事上报老板；③复杂问题 = A/B/C 选项+业务影响+明确推荐后上报（禁只抛问题/禁选项无推荐）；④能力全配 ≠ 裁决权放大（联网/五视角用于执行拍板/自检/验收/撞墙识别，禁止做战略取舍）。⑤工作树纪律：多 worktree 并发，禁 `git reset --hard`/整树 restore，只用路径级 `git restore --source --staged --worktree -- <path>`，只 add 自己任务文件。全文 SSoT = `docs/2026-09-10-autoclaw-executor-v1.2.md`。
> **[v7 执行层迁移 · 2026-09-08 · K3 9/8 05:58 拍板 · 必读第 0 优先级]** M3 已出局（K3 拍板"能力太弱"）。执行层 = **autoclaw + deepseek hermes**。开工前必读统一入口技能 `C:\Users\Administrator\.openclaw-autoclaw\skills\zprintpro-content-standards\SKILL.md` + 规则 SSoT `docs/2026-09-08-title-rules-and-deep-blog-standard.md`（最高规则名片禁令 / SKU 标题规则 v4 写满原则 / 深度 blog 12 段骨架 / 12 铁律门童 / 5 步真验收 / 自进化 4 步 SOP）。本 SSoT 内所有"M3 执行/必跑/落地"等执行者称谓一律由新执行层承接；历史反例与拍板记录中的"M3"为史实不改写。冲突优先级：K3 最新拍板 > AGENTS.md §0.34 > 入口技能 > 专项技能。**最高规则（AGENTS.md §0.0，凌驾一切）：不做名片印刷**——任何产出不得引入名片词（名片/咭片/business cards/名刺/name cards），承接主品类 = 贺卡 greeting-cards，push 前必跑 `node scripts/check-bc-ban.mjs`。当前战略指令以 `docs/2026-09-08-v4-full-alignment-master-report.md` A1-A12 为准。

> **[W7 战略 Addendum · 2026-09-06 · 必读 P0]** 本 SSoT 叠加 `.hermes/cron-prompts/w7-strategy-addendum-2026-09-06.md`：①others 三语 404 堵漏（43 词/519 展示/5 点击，M1 第一优先，URL 层 308 M3 可自走）②转化区块以注册表实测 23 键为准（旧 7 格缺口 TOP10 停用，真缺口 posters en/ja 等 5 格）③CTR 基线 0.59% 与头部 7 词攻坚队列④WA/GA4 埋点触及组件层 = M3 停手等 K3 拍板⑤AEO 尺寸对照表资产 + GEO 三份数据资产 + AI 引用月测⑥180 天六冲刺排期。冲突时以 addendum §A/§B/§D 为准。生效 2026-09-06。

## §I v2 数据口径校准 + 1 年战略 + en/ja 翻译指南 v2 (K3 9/2 08:50 GLM 评估报告, 嵌入 5 cron SSoT 头部, 跨项目 P0 强制级)

> **拍板来源**: K3 9/2 08:50 push 痛骂 + GLM 评估报告 (M3 76/100 B-)
> **配套**: AGENTS.md §0.22/§0.23/§0.31/§0.32/§0.33 规则 + docs/2026-09-02-k3-blog-count-correction.md 10 KB 纠错报告 + docs/2026-09-02-k3-en-ja-translation-guide-v2.md 14 KB P0 合规 + docs/2026-09-02-k3-1y-strategic-roadmap.md 16 KB 1 年战略

### §I.1 4 口径对照表 (per K3 §0.33.1, 必填, 校准日期 2026-09-02 09:00)

| 口径 | 真实数量 | 类型 | 何时用 |
|------|---------|------|--------|
| **zh-hk.json unique slugs** | **79** | zh-hk 真实页面内容 | zh-hk 报告 / 修复 / 优化 |
| **en.json unique slugs** | **80** | en 真实页面内容 | en 报告 / 修复 / 优化 |
| **ja.json unique slugs** | **80** | ja 真实页面内容 | ja 报告 / 修复 / 优化 |
| **blog-posts.ts SSoT entries** | **85** | SSoT 配置 (含 3 locale 衍生 + 6 重复) | CEO 看 SSoT / 总览 / 战略报告 |
| 跨 locale 并集 | 81 unique | 3 locale 实际总 blog 数 | 跨 locale 报告 |
| 跨 locale 交集 (3 locale 都有) | 78 unique | 3 locale 同步覆盖 | 3 locale 同步修复 |

### §I.2 报告必含 3 行 (per K3 §0.33.2, 缺一作废)

```
数据来源:
- <数据源文件 1> (<校准日期>)
- <数据源文件 2> (<校准日期>)
- <查询 / 拍板原文 / 校准依据>
校准状态: 已校准 (commit ID) / 待校准 (下次校准时间)
撤回声明: (per §0.23 撤回必含原 commit ID + 撤回日期) — 如适用
```

### §I.3 6 commit 撤回 (per K3 §0.23 + §0.33.3, v1 数据诚信纠错)

- 01458676 (主营架构 v2 "79 篇盘点立即起跑")
- 9cadce1c (79→85 SSoT 口径纠正, commit body 仍以 79 基准)
- 2f8d9438 (包裝盒 17 blog 调度 v3)
- 3f5a13cb (贴纸 18 blog 调度 v2)
- docs/2026-09-02-k3-printing-blog-reorganization.md (untracked, 升级 4 口径对照)
- docs/2026-09-02-k3-packaging-blog-reorganization.md (in 2f8d9438, 升级 4 口径对照)

**注**: 6 commit 内容**实质正确** (数据真实), 撤回的是**报告口径叙述方式**, 不是数据本身。

### §I.4 门童 #7 数据口径必填 (升级 v1.1.1 → v1.2, 7 道门童完整)

- 触发: 任何报告含 "blog 篇数 / SKU 数 / 询盘数 / 客户数" 等数字
- 拦截: 必须含 "数据来源" 行 + 4 口径对照表 + 校准日期
- 缺任一 = 0 commit (red 硬拦) / yellow SHADOW 警告
- 落地: scripts/guards/count-guard.js (9/15 FP 复盘 <10% 后升硬拦)

### §I.5 K3 9/2 08:50 GLM 评估报告 (M3 76/100 B-, P0 紧急 + 1 年战略)

#### §I.5.1 6 维度评分 (加权)
- 产能与交付 18/20 + 数据诚信 16/25 + 战略质量 17/20 + 验证与质量 10/15 + 自进化 9/10 + 沟通对齐 6/10 = **76/100 (B-)**
- 画像: 高产能、低防线、快进化、沟通需修

#### §I.5.2 P0 紧急修正 (9/3 15:00 GSC 校准窗口前必完成)
- **en 翻译指南 FTC 合规地雷**: Made in USA / US-based / American-made / 100% Domestic / 裸 Free Shipping / 100% USA / All-American Made 撤除 (FTC Act §5 + 16 C.F.R. Part 323 + EO 14392 2026-03-13 + 2026-04 执法 sweep)
- 替代: Factory-direct from Shenzhen / DHL 2-4 day delivery to US / Up to 40% vs local US print shops
- **ja 翻译指南 Raksul 校准**: 激安降级为 格安 / コスパ; 無料サンプル / 見積もり即時 / 価格表ロット別 (Raksul 3 要素) 新增第 7 必含
- **i18n-guard 扩展**: en 禁词 (Made in USA 等 8 类) + ja 禁词 (激安 / 業界最安 / 業界最高 / 最安値 / No.1 / 日本一等 8 类) 落地

#### §I.5.3 K3 必拍板 8 项 (per §0.0 零决策铁律, 拍板总表)
1. en 翻译指南修正 (Made in USA→Factory-direct 等): P0 今天改完, 9/3 开翻前生效
2. ja 指南 v2 (激安降级 + 無料サンプル/価格表新增): 批准
3. llms.txt KPI 除名: 批准, 9/30 顺手做
4. 64 篇翻译节奏修正: Pillar 12 篇先行 (9/3-7), Cluster 按周滚动
5. 9/1 决策 1-7: 全部按 9/1 报告拍板执行
6. Pillar 架构矛盾: 校園待证 pillar (9/3 取证→9/8 go/no-go)
7. verify 双清单制: 批准, 门童 #1 扩展, pre-commit 扫描范围必含 docs/
8. M3 沟通规则: K3 视图优先, AGENTS.md §0.22 新增 1 条

### §I.6 1 年战略路线图 (per docs/2026-09-02-k3-1y-strategic-roadmap.md, 北极星: 询盘质量 × 权威簇 × AI 引用)

#### §I.6.1 9 月 (M1 收官 + 结构成型, 30 天冲刺)
- 本周 9/2-9/8: P0 en/ja 翻译指南 v2 + R2 摘果 4 词 + IndexNow 自解锁 + 4 Pillar 全部 Pillar 化 + 64 篇翻译 Pillar 12 篇先行
- 9/9-9/15: 16-20 篇 thin → cluster 改造 + 22-28 SKU PDP 双向锚定 + R5 節慶紙袋 观察窗 + 反审门童 v1.0 → v1.1 FP 复盘 + src/ 588 处清零
- 9/16-9/30: M1 验收 (7d clicks ≥75) + FAQPage schema 84-132 页面 + AI 引用监测基线 + 月度 v8 首月复盘

#### §I.6.2 Q4 (10-12 月: 季节收割 + 归因闭环, 90 天冲刺)
- 10 月: 月曆 2027 訂製季 + GA4 + 008 询盘归因闭环首次完整跑通 + 品类记分卡"预估"变"实测"
- 11 月: 聖誕包裝 + 利是封预热 + AI 引用监测基线 5 问 月度快照 + en "china/factory-direct" 内容线立项
- 12 月: 利是封峰 + 全年复盘 (Q1-Q4 4 季度)

#### §I.6.3 2027 H1 (GEO 实体 + 第二曲线, 1 年总览)
- 2027 Q1: GEO 实体提交 3 批 + Reddit/Quora 真人背书 50+ + 標籤 B2B 入口 立项
- 2027 Q2: ja 权威簇成型 (Raksul 2026 进入パッケージ EC, ja 窗口 2027 拥挤) + 第二曲线 (en 美国市场深耕) + AI 引用监测年度快照

#### §I.6.4 12 月度里程碑 (1 年 12 个)
- 2026-09-15: 反审门童 v1.1 升硬拦 (拦截率 ≥90% + 0 复发)
- 2026-09-22: FAQPage schema 84-132 页面 (AI 引用 +36%~67%)
- 2026-09-30: 月度 v8 首月复盘 + 品类记分卡首份
- 2026-10-15: GA4 + 008 询盘归因闭环首次完整跑通
- 2026-11-15: AI 引用监测基线 5 问 月度快照
- 2026-12-15: 利是封峰 + 全年复盘
- 2027-01-15: GEO 实体提交 3 批
- 2027-02-15: Reddit/Quora 真人背书 50+ 真人帖
- 2027-03-15: 標籤 B2B 入口 立项
- 2027-04-15: ja 权威簇成型 启动
- 2027-05-15: 第二曲线 (en 美国市场深耕)
- 2027-06-15: 一年战略总复盘

### §I.7 教训固化源头

- 2026-09-02 08:50 K3 push 痛骂 + GLM 评估报告 (M3 76/100 B-, P0 紧急修正 + 1 年战略)
- 2026-09-02 08:19 K3 push 派活包 (ja/en 市场喜好翻译, ja 缺日式 B2B 词)
- 2026-09-02 08:15 K3 push 痛骂 (反审门童规则不全, 升级 v1.0 → v1.2 7 道门童)
- 2026-09-02 08:09 K3 push 痛骂 (2 次数据不对, 根因相同: 未标双口径)
- 2026-09-01 16:22 K3 拍板 79→85 口径纠正 (commit 9cadce1c, 但未根治)
- 2026-08-24 22:00 K3 拍板 §0.23 数据诚信红线

---
## §J 执行结果指令同步 (K3 9/2 09:14 派活包, 5 cron SSoT 升级段嵌入, 跨项目 P0 强制级)

> **拍板来源**: K3 9/2 09:14 push '把这些执行结果指令同步到定时任务中并更新定时任务指令'
> **配套**: .hermes/decision-register.md SSoT + scripts/guards/register-guard.js 门童 #8 + AGENTS.md §0.31 v1.3 8 道门童 + 9 月 30 天收敛 7 项 P0 + 3 处硬伤修正

### §J.1 决策登记簿 SSoT (.hermes/decision-register.md, 14.4 KB, 23 项拍板)

#### §J.1.1 23 项历史拍板回填 (9/1-9/2, 跨 21 派活包)
- 🟢 DONE: 21 / 23 (91.3%) — 含 commit ID + 验证产物
- 🟡 部分嵌入 / IN_PROGRESS: 2 / 23 (8.7%)
- 🔴 OPEN: 0 / 23
- ⛔ RETRACTED: 0 / 23

#### §J.1.2 状态枚举 (per K3 9/2 09:05 拍板 #3 强制规则)
- 🔴 OPEN: 已拍板, 未启动 (无验证产物)
- 🟡 IN_PROGRESS: 启动中, 部分完成 (部分产物)
- 🟢 DONE: 完成 (附验证产物, 必含 commit ID / 5 URL / 工单号 / 截图 / log)
- ⚪ BLOCKED: 阻塞, 等 K3 拍板 / 真人动作 (附阻塞原因)
- ⛔ RETRACTED: 撤回 (per §0.23, 附原 commit ID + 撤回日期)

#### §J.1.3 强制规则 (per K3 9/2 09:05 拍板 #3 + GLM 评估报告 v2 §5)
1. 报告说 DONE 必须链接验证产物 (per K3 9/2 09:05 拍板 #3 + GLM 8/24 §0.23 教训)
2. 无产物 = 状态自动降为 OPEN (规则机器化, per 门童 #8)
3. 每份报告必附登记簿 ID 列表 (per GLM 9/2 09:05 §6 能力增强增量 ⑤)
4. 历史拍板全部回填 (per K3 9/2 09:05 拍板 #3)
5. 跨 session 永久生效 (per K3 §0.0 零决策铁律)

### §J.2 门童 #8 register-guard.js (v1.2, 跨项目 P0 强制级)

#### §J.2.1 8 道门童完整规则 (per AGENTS.md §0.31.1, v1.3 升级)
- #1 数据诚信 (credibility-guard.js): 11 类 (CRED_ISO_9001 / CRED_FSC_C123456 / CRED_TUV_RHEINLAND / CRED_1000_PLUS / CRED_4_PLUS_NUMBER / CRED_X_INDUSTRIES / CRED_X_FOLD / CRED_INTL_TOP / CRED_15_YEARS / CRED_SELF_FACTORY / CRED_HEIDELBERG) + 经营参数白名单
- #2 真实电话 (phone-guard.js): 4 类 (PHONE_HK_BLACKLIST / PHONE_WA_852 / PHONE_NON_WHITELIST + PHONE_CN_WHITELIST 唯一白名单 +86 198 8085 1334)
- #3 品牌分层 (brand-guard.js): 5 类 (BRAND_DOUBLE / BRAND_TYPO / BRAND_LOCALE_MISMATCH / BRAND_JA_ALTERNATE / BRAND_CONSISTENCY)
- #4 跨语言污染 (i18n-guard.js, v2 扩展 per GLM 9/2 08:50): 6 类 (I18N_POLLUTION / I18N_TITLE_LENGTH / I18N_META_LENGTH / I18N_CURRENCY / I18N_FOOD_BOXES_CROSS) + en 8 禁词 (EN_MADE_IN_USA / EN_US_BASED / EN_AMERICAN_MADE / EN_100_PERCENT_DOMESTIC / EN_100_PERCENT_USA / EN_ALL_AMERICAN_MADE / EN_NAKED_FREE_SHIPPING / EN_NAKED_BULK_DISCOUNT) + ja 8 禁词 (JA_激安 / JA_業界最安 / JA_業界最高 / JA_最安値 / JA_NO_1 / JA_業界一 / JA_日本一 / JA_NAKED_FREE_SHIPPING)
- #5 SOP-10 5 问门禁 (sop10-guard.js): 8 类 (SOP10_CERT_NO / SOP10_24H_SLA / SOP10_HEIDELBERG_6_1 / SOP10_12_INDUSTRIES / SOP10_INTL_TOP / SOP10_4_PLUS_NUMBER / SOP10_15_YEARS / SECRET_LEAK per §0.27.8)
- #6 实体注册 (entity-guard.js, v1.1.1 §0.32 P0): 5 类 (ENTITY_FULL_NAME_ZH / ENTITY_ADDRESS_ZH / ENTITY_FULL_NAME_EN / ENTITY_ADDRESS_EN / ENTITY_ZIPCODE) + 战略级分层 (zh-hk 禁 / ja 允许 / en 暂保留)
- #7 数据口径必填 (count-guard.js, v1.2 per K3 9/2 08:09 push 痛骂): 5 类 (COUNT_NO_SOURCE / COUNT_NO_4_LOCALE / COUNT_NO_CALIBRATION / COUNT_MISLEADING / COUNT_NO_RETRACTION)
- **#8 决策登记簿 (register-guard.js, v1.2 per K3 9/2 09:05 拍板 #3)**: 3 类 (REGISTER_NO_ID / REGISTER_NO_VERIFICATION / REGISTER_INFLATED) — 报告含 ✅ 状态字样必须含登记簿 ID + 验证产物

#### §J.2.2 严重度执行 (per K3 §0.31 反审门童 SOP)
- 🔴 red: 硬拦 (pre-commit hook v7 默认, 门童 #2 #3 #6)
- 🟠 orange: shadow (v1.0 9/1-9/15, --strict 启用硬拦, 门童 #1 #4 #7)
- 🟡 yellow: shadow (v1.0 9/1-9/15, --strict-all 启用硬拦, 门童 #4 #5 #7 #8)
- 9/15 FP 复盘 <10% 后升硬拦 (v1.1 → v1.2 → v1.3 演化源头)

### §J.3 9 月 30 天收敛 7 项 P0 (per K3 9/2 09:05 拍板 #2 + GLM 评估报告 v2 §4)

#### §J.3.1 7 项 P0 (替换 M3 之前的 13 项, 不可注水)

| # | 30 天必达项 | 验证标准 (不可注水) | 截止 | 状态 (D-ID) |
|---|-------------|----------------------|------|------|
| **1** | R2 摘果 4 词 (大信封 / a1-a2 海報 / small-batch) | 4 词 GSC CTR 0→>0 (9/20 回看) | 9/4 | 🔴 OPEN (D-9/2-18) |
| **2** | R0 四项解锁 (GA4 G-XXXX / Supabase SQL / PayPal 工单+Stripe 并行 / IndexNow 自解锁) | 四项各有实证产物: GA4 实时报告截图 / 归因表 / 工单号 / IndexNow 200 log | 9/5 | ⚪ BLOCKED (D-9/2-19) |
| **3** | 4 大 Pillar 各 1 篇深度升级 × 3 locale (包裝盒 9/8 硬截止 + 贴纸 + 宣傳單張 + 校園[若 9/8 go]) | 深度分 ≥80 (评分卡实测) + 5 schema + 10 内链 | 9/8 起 / 9/22 前 | 🔴 OPEN (D-9/2-20) |
| **4** | src/ 588 处清零 (about / footer / contact / faq / legal / category / product) | 门童扫描 src/ 0 命中 (9/15 硬拦前) | 9/12 | 🔴 OPEN (D-9/2-21) |
| **5** | R6 收尾: 8 Rush* 文件按 K3 拍板 commit 到 feat/rush-redesign-0827 分支 + build 验证 | 分支存在 + build PASS + K3 预览 rush-live.html 后 merge/revert | 9/3 | 🔴 OPEN (D-9/2-22) |
| **6** | M1 验收 9/16 (7d clicks ≥75, 双口径制) | v3.2 §一 验收表全绿/明确差距 | 9/16 | 🔴 OPEN (D-9/2-23) |
| **7** | 校园 pillar go/no-go (9/3 GSC 90 天取证 → 9/8 拍板) | 6 词 GSC 实证数据表 | 9/8 | 🔴 OPEN (D-9/2-24) |

#### §J.3.2 移出 9 月, 进 Q4 登记簿 (不消失, 按季度推进)
- FAQPage 全量 84-132 页 (Q4 滚动) → Q4 10 月 (D-9/2-25)
- cluster 改造 16-20 篇 (9 月只做 4-6 篇) → Q4 滚动 (D-9/2-26)
- SKU 全量协同 (先出 SSoT 清单) → Q4 10 月 (D-9/2-27)
- AI 引用月度快照 (保留, 成本低, 9/30 首期) → 9/30 (D-9/2-28)
- Wikipedia 目标 (改为条件触发) → 2027 条件 (D-9/2-29)

### §J.4 3 处硬伤修正 (per K3 9/2 09:05 拍板 #1, GLM 评估报告 v2 §3)

#### §J.4.1 硬伤 1: Wikipedia 地雷 → Wikidata 自建提前 Q4 (per commit 64a4db24 落地)
- ❌ Wikipedia: WP:N significant coverage, 社区审核制不存在'提交'
- ✅ Wikidata: 任何人可自建, 喂 Google Knowledge Graph, 性价比最高
- ✅ 修正版 GEO 实体三件套 (落地 commit 64a4db24):
  - 2026-10-15: **Wikidata 自建** (Q4 提前, 成本 1 天, 性价比最高)
  - 2026-10-15: **Google Business Profile 强化** (GBP 已有基础)
  - 2026-10-15: **行业目录/黄页批提交** (原 R4 计划)
- ⏳ 2027-01-15: **Wikipedia 条件目标** (当第三方媒体 ≥3 篇时再评估)

#### §J.4.2 硬伤 2: 拍板状态注水 (第 3 次发生) — D-9/1-12 9/1 决策 1-7 注水纠正
- 修正前: 🟢 DONE "已嵌入 5 cron SSoT §I v2" (但 R0/R6/复盘心跳没动)
- 修正后: 🟡 部分嵌入 (注水纠正, 拆开 7 项子状态)
- 9/1 决策 7 项子状态:
  - cron 命名 A: 🟢 DONE (03889db9)
  - 月度改名: 🟢 DONE (225e51ae)
  - en-ja 禁词 3 locale 同步移除+schema 地址保留: 🟢 DONE (225e51ae)
  - R0 任务卡: ⚪ BLOCKED (R0 PENDING 5 天, K3 必给)
  - R6 分支: 🔴 OPEN (D-9/2-22)
  - 断档 B+: 🟢 DONE (review-2026-09-01.md)
  - 口径双层制: 🟢 DONE (2f304484 + 225e51ae)

#### §J.4.3 硬伤 3: 数字漂移复发 (per §0.33 4 口径)
- 报告开头"12 commit" / 结尾"8 commit 4 ahead" → 实际 4 commit
- 本 session 累计 commit = 2f304484 + 16d92eab + 06f99882 + 225e51ae + 64a4db24 = **5 commit**
- 5 commit 中 5 已 push, 0 ahead (per §0.33 报告口径)

### §J.5 K3 必拍板 6 项 (per §0.0 零决策铁律, GLM §8 合并拍板)

| D-ID | 拍板 | 状态 |
|------|------|------|
| D-9/2-12 | 拍板 #1 验收通过 M3 处置报告 4 项 P0, 3 处硬伤限 9/3 修正 | 🟡 IN_PROGRESS (3 处硬伤已修正, 9/3 GSC 校准前完工) |
| D-9/2-13 | 拍板 #2 9 月 30 天收敛 7 项 P0, 立即替换 M3 的 13 项清单, 写入 5 cron SSoT | 🟡 IN_PROGRESS (本 commit 落地) |
| D-9/2-14 | 拍板 #3 决策登记簿 + 门童 #8 register-guard.js 批准, 今天建, 历史拍板全部回填 | 🟡 IN_PROGRESS (本 commit 落地) |
| D-9/2-15 | 拍板 #4 IndexNow 自解锁 第三次催办: M3 生成 32 位十六进制 key + 托管 {key}.txt, 10 分钟, 两次提醒仍未做 | 🔴 OPEN (待 M3 实际动作) |
| D-9/2-16 | 拍板 #5 R6 收尾: 8 Rush* 文件按 K3 拍板 commit 到 feat/rush-redesign-0827 分支 + build 验证 | 🔴 OPEN (K3 预览窗 48h) |
| D-9/2-17 | 拍板 #6 R0 四项解锁: GA4 G-XXXX / Supabase SQL / PayPal 工单+Stripe 并行 / IndexNow 自解锁 | ⚪ BLOCKED (K3 必给) |

### §J.6 5 cron SSoT 头部 §J 段嵌入 SOP (本节 §J 8 步)

1. **Step 1**: 复制本节 §J.1 ~ §J.5 全文 (决策登记簿 + 门童 #8 + 9 月 7 项 P0 + 3 处硬伤修正 + K3 必拍板 6 项)
2. **Step 2**: 5 cron SSoT 头部追加 §J 摘要 (≤1500 chars, 含登记簿 23 项 + 8 道门童 + 9 月 7 项 P0 + 3 处硬伤)
3. **Step 3**: 跑 `node scripts/check-regression-guard.js` 验证 5 cron SSoT 0 命中 (per §0.27.4 5 条 push 决策 SOP 第 3 条 src 不引旧图)
4. **Step 4**: 跑 `python _audit_blog_count_real.py` 复验 4 口径 (per §0.33.1)
5. **Step 5**: 跑 `python _simplified_traditional_unify.py` 复验 zh-hk 简体残留 (per K3 §0.32)
6. **Step 6**: git add 5 cron SSoT (5 文件) + .hermes/cron-prompts/v8-cron-sot-upgrade-segment.md 同步 §J
7. **Step 7**: git commit + git push (per §0.25 30 min 间隔, 攒批)
8. **Step 8**: 报告 K3 含数据来源行 (per §I.2 3 行必含 + 决策登记簿 D-ID 列表)

### §J.7 教训固化源头

- 2026-09-02 09:14 K3 push 派活包 "把这些执行结果指令同步到定时任务中并更新定时任务指令"
- 2026-09-02 09:05 K3 push 痛骂 + GLM 评估报告 v2 (M3 77/100 B-, +1 略升) §5 决策登记簿
- 2026-09-02 08:50 K3 push + GLM 评估报告 v1 (M3 76/100 B-) + P0 紧急修正
- 2026-09-02 08:19 K3 push 派活包 ja/en 没有市场喜好翻译
- 2026-09-02 08:15 K3 push 痛骂反审门童规则不全
- 2026-09-02 08:09 K3 push 痛骂数据诚信老数据
- 2026-08-24 22:00 K3 拍板 §0.23 数据诚信红线
- 2026-08-28 04:50 K3 拍板 §0.26 文件系统访问限制

---
## §K Cron 体系更新 (K3 9/2 09:29 派活包 GLM 评估报告, GSC 数据强制源 + SKU 关键词联动 + 门童 #9, 嵌入 5 cron SSoT 头部, 跨项目 P0 强制级)

> **拍板来源**: K3 9/2 09:29 push "思考 GLM 关于我提出的 Blog 的建议, 和一定要去 F:\zprintpro-nextjs\GSC数据 文件夹读取最新的 GSC 数据 或是联网读取 GSC 数据, 标题也要同 GSC 数据 和 SKU 的数据 以及关键词的数据, 深度思考理解问题和要求, 以 9 角色综合最优执行"
> **配套**: GSC数据/index.json SSoT 21.8 KB (122 文件, 9/2 09:31 真验证) + scripts/guards/gsc-source-guard.js 门童 #9 + scripts/sku-keyword-gsc-map.mjs 14 SKU 起步 + 决策登记簿 D-9/2-25 ~ D-9/2-30

### §K.1 GSC 数据强制源规则 (per GLM §J-1, 所有 cron 适用)

#### §K.1.1 唯一本地事实源 (F:\zprintpro-nextjs\GSC数据\)
- **主文件**: `gsc-fresh-YYYY-MM-DD.json` (每次抓取按日期落盘, 不覆盖历史, 9/3 15:00 启用)
- **索引**: `index.json` (文件名 / mtime / 口径 / row 数, 所有 cron 开工前先读)
- **存量迁移**: 现有 8/7-8/17 GSC UI 导出 CSV (122 文件) 已 index, 9/3 15:00 拉新数据时按新格式落盘
- **数据维度**: query (词级) + page+query (SKU URL 级, §J-2 SKU 联动) + country (3 市场 zh-hk/en/ja) + device + date

#### §K.1.2 落盘义务 (gsc-feedback-loop cron 专属)
- 每次 run 必须: ① 拉数 (GSC API 优先, UI 导出兜底) → ② 按日期落盘 gsc-fresh-YYYY-MM-DD.json → ③ 更新 index.json
- 同时拉两个维度: query 维度 (词级) + page+query 维度 (SKU URL 级, 供 §J-2 SKU 联动)
- API 数据延迟 2-3 天为正常 (seo-stack.io 联网核实)

#### §K.1.3 新鲜度闸门 72h (所有内容决策 cron 必跑)
- 开工第一步: 读 `GSC数据/index.json` → 文件年龄 >72h = **STALE**
- **STALE 状态**: 禁止输出任何带数字的结论 → 触发刷新 → 刷新失败 → 全部标 `PENDING_GSC`
- **当前状态** (9/2 09:31 真验证): stalenessDays = 16 天, **STALE**, 9/3 15:00 GSC 校准窗口必拉新数据

#### §K.1.4 词级证据链 (per K3 9/2 09:29 指令 "Blog 以 GSC 数据为事实依据")
- 任何选题 / title / meta / 词决策必引用: `GSC数据/gsc-fresh-YYYY-MM-DD.json · [query] · [imps] imps · pos [x] · [clicks] clicks`
- 无此引用链 = 决策无效, 门童 #9 gsc-source-guard 拦截
- 与门童 #7 数据口径 (zh-hk 79 / en 80 / ja 80 / SSoT 85) 互补 (#7 管"口径", #9 管"GSC 证据链")

### §K.2 SKU↔Blog↔GSC 三向联动机制 (per GLM §J-2, K3 9/2 09:29 指令 "同 SKU 搜索排名与关键词联动提升权重与 SEO+AEO+GEO")

#### §K.2.1 sku-keyword-gsc-map (周度刷新 / 月度审计, 9/5 前 v1 起步)
- **结构**: | SKU | targetKeyword | GSC pos/imps/clicks | Pillar/Cluster | 主题 cluster 主文 | 锚文本 |
- **数据源**: §K.1.2 page+query 维度 (/zh-hk/product/* /en/product/* /ja/product/* URL 命中的 query → 映射到 SKU)
- **14 SKU 起步** (per K3 9/2 09:05 拍板): 包裝盒 8 + 贴纸 6, Q4 扩全量
- **脚本**: `scripts/sku-keyword-gsc-map.mjs` (9/3 15:00 GSC 校准窗口跑)

#### §K.2.2 三条联动规则
- **R1 锚文本 = GSC 实证词** (Break the Web 行业标准): blog Cluster → SKU PDP 的内链锚文本, 必使用该 SKU 有 GSC imps 的词, 禁止使用无实证的编造词 (对接 §0.22 SOP-10 D.3 红线)
- **R2 SKU 死端禁令**: 每个 SKU PDP 必含 ≥1 主题 cluster 主文内链 + 2-3 个相关 SKU 互链 (用户在决策时刻比较, product 页链出 = equity 传导 + 用户留存双收益)
- **R3 Silo 权重单向传导** (GoElastic 结构): Pillar → Cluster → SKU 自上而下导权; SKU 层的外部/内部 equity 通过"回 Pillar"内链回流顶部, 形成闭环

#### §K.2.3 联动 KPI (进 monthly cron 新增 §SKU 联动审计节)
- SKU 词 GSC pos 月度轨迹 (进首页数 / 破 0 click 数)
- 联动完整性: 每 SKU 有主文 / 每 cluster 链 ≥2 SKU / 锚文本实证率 100%
- 与 008 询盘归因联动: SKU 级 query → 询盘归档 (品类+来源+词)

### §K.3 逐 Cron 更新清单 (per GLM §J-3)

| Cron | 新增指令 (本 §K 段必嵌入) |
|------|---------------------------|
| **gsc-feedback-loop** (9/3 15:00 首跑) | 落盘义务 (§K.1.2) + page+query 维度拉 SKU URL 数据 + STALE 告警升级为报告顶部横幅 + §K.1.4 词级证据链必引用 |
| **daily-content-1x7w** | 选题闸门 5 问 → 6 问: 新增"**GSC 证据链引用了吗? (文件名+query+imps+pos)**" — 无引用不立项 |
| **blog-deepfix** | 选 blog 依据必词级证据引用 (现行做法制度化); 报告必含 GSC 来源行; 修复前/修复后均引同一文件同口径 |
| **weekly-meta-refresh** | R2 摘果逻辑制度化: pos≤10 且 CTR<1% = 强制 title/desc 重写队列 (CTR 故事问题); pos 11-20 = 内容补强队列 — 每词从 sku-keyword-gsc-map 与词级数据自动派生 |
| **monthly-content-authority-audit** | 新增 §SKU 联动审计节: sku-keyword-gsc-map 全表 + 联动完整性三项 + SKU 词轨迹 + 死端检测报告 |

### §K.4 门童 #9 gsc-source-guard (per GLM §J, v1.2 → v1.3 升级)

| 项 | 设计 |
|----|------|
| 触发 | 任何含内容决策或数字的报告 |
| 检查 ① | GSC 来源行存在 (文件名 + 校准日期) — 与门童 #7 互补 (#7 管"口径", #9 管"GSC 证据链") |
| 检查 ② | 所引 GSC 文件年龄 ≤72h (读 index.json 实时校验, 防"引用旧文件当新证据") |
| 检查 ③ | 选题/词决策含词级证据 (query+imps+pos 完整三元组) |
| 执法 | 🟡 yellow shadow (与现有门童同步), 9/15 FP 复盘 <10% 后随批次升 red |
| 入库 | error-patterns 新增模式: "无 GSC 来源的内容决策" (首次实例: 8/29-9/1 断档期间任何潜在决策) |
| 落地 | `scripts/guards/gsc-source-guard.js` (9/2 09:33 落地) + check-regression-guard.js 主入口加 GUARDS.gsc-source (10 道门童) |

### §K.5 当前 GSC 数据状态 (per K3 9/2 09:29 + §K.1.3 新鲜度闸门, 9/2 09:31 真验证)

- **GSC数据/**: 122 文件, index.json SSoT 21.8 KB
- **最新数据**: 2026-08-17 (3 市场 × 7 文件, 总 + 香港 + 美国 + 日本 = 28 文件 + 子文件夹)
- **页面维度** (8/12-direct): 4 文件, 1571 行 page+query 维度 (§J-2 SKU 联动基础)
- **freshnessStatus**: **STALE** (stalenessDays = 16 天, >72h 红线)
- **行动**: 9/3 15:00 GSC 校准窗口必拉新数据 → 按 gsc-fresh-2026-09-03.json 落盘 → 更新 index.json

### §K.6 8/17 3 市场前 5 词 (per §K.1.4 词级证据链, 真验证)

- **香港市场** (187 行): 證書印刷 (8 imps, pos 11.38) / 海報印刷一張 (4 imps, pos 13.75) / a2 印刷 即日 (3 imps, pos 3.67) / 智印港 (1 imps, pos 1) / 係邊買 (1 imps, pos 4)
- **美国市场** (143 行): china catalog printing (12 imps, pos 19.67) / flyer printing (1 imps, pos 6) / print a5 flyers (1 imps, pos 7) / saddle stitch booklet (18 imps, pos 77.67) / saddle stitch booklets (17 imps, pos 89.76)
- **日本市场** (70 行): 両面カラー印刷 (24 imps, pos 19.17) / 教材 印刷製本 (14 imps, pos 50.71) / カタログ 印刷 (13 imps, pos 49.77) / a5とa6どっちが大きい (9 imps, pos 11.78) / クラフト紙 パッケージ印刷 (9 imps, pos 27)

### §K.7 9 角色综合战略判定 (per K3 9/2 09:29 派活包)

| 角色 | 战略判定 |
|------|---------|
| **战略军师** | "貼紙知識 9" vs "贴纸知識 1" = 简繁混用 = 数据诚信问题 (zh-hk 全部"貼紙"繁体 + 全部主营 4 Pillar 统筹) |
| **CEO** | 4 Pillar 全部 Pillar 化 (包裝盒 / 貼紙與標籤 / 宣傳單張 / 校園教育) × 1 主 Pillar = 月营收 1M+ HKD |
| **PM** | 5 阶段 30 天冲刺扩展到全部主营 4 Pillar (与 §J.3 5 cron SSoT 同步) |
| **UI/UX** | 简繁统一 + 全部主营 Pillar 全新升级 + 跨品类 SKU 协同矩阵 |
| **运营** | 79 unique blog 全部归类 + 4 Pillar × Cluster × SKU 三层协同 (per §J-2) |
| **CRO** | 4 Pillar 独立月营收潜力 = 主营 4 品类全部 Pillar 化 (包裝盒 / 貼紙 / 宣傳單張 / 校園) |
| **数据** | 3 locale 全 audit 找"贴纸知識" (简体) 残留 + 全部主营 4 Pillar 79 blog 归类 + §J-2 sku-keyword-gsc-map v1 14 SKU 起步 |
| **SEO/AEO/GEO** | 4 Pillar × 1 主 = 4 Pillar 全 Pillar 化 + FAQPage 51 页面 + llms.txt 9/30 + §J-2 锚文本 GSC 实证词 |
| **多语言** | 3 locale 同步 4 Pillar + ja 公司注册信息显示 (per §0.32 v1.1.1 战略级分层) + en 暂保留 |

### §K.8 K3 必拍板 6 项 (per K3 9/2 09:29 派活包 + §0.0 零决策铁律)

| D-ID | 决策 | 状态 |
|------|------|------|
| D-9/2-25 | §J 三段指令嵌入 5 cron SSoT (本 commit 落地) | 🟡 IN_PROGRESS |
| D-9/2-26 | GSC数据/ 文件夹 = 唯一事实源 + 落盘义务 + index.json 索引 (9/2 09:31 落地) | 🟢 DONE (9/2 09:31) |
| D-9/2-27 | 新鲜度闸门 72h + STALE 禁数字结论 (9/3 15:00 GSC 校准窗口拉新) | 🟡 IN_PROGRESS (待 9/3 15:00 落地) |
| D-9/2-28 | 门童 #9 gsc-source-guard (9/2 09:33 落地, v1.3) | 🟡 IN_PROGRESS |
| D-9/2-29 | sku-keyword-gsc-map v1 (14 SKU 起步: 包裝盒 8 + 贴纸 6) + 3 条联动规则 | 🟡 IN_PROGRESS (待 9/3 15:00 GSC 校准窗口拉新后跑) |
| D-9/2-30 | 选题闸门 6 问制 (新增"GSC 证据链引用了吗?") | 🟡 IN_PROGRESS (本 commit 落地) |

### §K.9 教训固化源头

- 2026-09-02 09:29 K3 push "GSC 数据强制源 + SKU 关键词联动" 派活包
- 2026-09-02 09:14 K3 push "把这些执行结果指令同步到定时任务中并更新定时任务指令"
- 2026-09-01 21:12 复盘 cron 重启 3 天断档后首份 (8/29-9/1 GSC 数据 0 落盘)
- 2026-08-29 21:12 GSC 校准窗口漏跑 (8/30 + 8/31 + 9/1 连续漏跑, 9/1 21:12 重启 = 3 天断档)
- seo-stack.io 联网核实: GSC UI 16 个月滚动窗口, GSC API 2-3 天数据延迟
- Break the Web (电商 SEO 机构) 联网核实: product pages 不得成为死端
- GoElastic silo 结构 (Pillar→Cluster→SKU 单向导权) 联网核实
- Upward Engine 内链可提升排名最高 40% 联网核实

---
## §L 本 session 9/2 全部派活包结果同步 (K3 9/2 09:43 派活包"结果同步更新我们的定时任务和定时任务指令", 跨项目 P0 强制级)

> **拍板来源**: K3 9/2 09:43 push "结果同步更新我们的定时任务和定时任务指令"
> **作者**: M3 (Mavis) 强制机制
> **校准日期**: 2026-09-02 09:43
> **校准状态**: 已校准 (本 commit 落地后)
> **配套**: 决策登记簿 .hermes/decision-register.md (SSoT 14.4 KB) + 5 cron SSoT §I v2 + §J + §K 段嵌入

### §L.1 本 session 9/2 累计 8 commit 落地 (8 已 push, 0 ahead, 0 注水)

| Commit | 内容 | Status |
|--------|------|--------|
| 2f304484 (08:13) | fix §0.33 数据诚信纠错 + 4 口径对照 + 6 commit 撤回 + AGENTS.md §0.32/§0.33 + docs/blog-count-correction + docs/printing-blog-reorganization + 9/1 daily review | ✅ pushed |
| 16d92eab (08:21) | feat regression-guard v1.2: 7 道门童完整规则 + 门童 #7 数据口径必填 + AGENTS.md §0.31.1 完整规则 + scripts/guards/count-guard.js | ✅ pushed |
| 06f99882 (08:25) | feat §I ja-en-market-localization: 5 cron SSoT §I v1 嵌入 + docs/ja-en-market-localization.md v1 | ✅ pushed |
| 225e51ae (09:05) | feat glm-p0-1y-roadmap: 1 年战略 + en/ja 翻译指南 v2 (FTC/Raksul) + 5 cron SSoT §I v2 + i18n-guard v2 | ✅ pushed |
| 64a4db24 (09:15) | feat decision-register-v1.2: .hermes/decision-register.md SSoT + 门童 #8 register-guard.js + 3 处硬伤修正 (Wikipedia→Wikidata 提前 Q4) | ✅ pushed |
| 678dbbc9 (09:18) | feat sot-section-j-v2: 5 cron SSoT §J 段嵌入 (K3 9/2 09:14 派活包执行结果指令同步) | ✅ pushed |
| fe93f5f7 (09:25) | feat indexnow-r6-build: D-9/2-15 IndexNow HTTP 202 + D-9/2-22 R6 本地分支 build PASS (K3 9/2 09:16 派活包 9 角色综合) | ✅ pushed |
| 481b4378 (09:36) | feat gsc-source-guard-v1.3: GSC数据/index.json SSoT + 门童 #9 gsc-source-guard + 5 cron SSoT §K + sku-keyword-gsc-map v1 14 SKU (K3 9/2 09:29 派活包 GLM cron 体系更新) | ✅ pushed |

### §L.2 10 道门童 v1.3 完整规则 (per AGENTS.md §0.31.1)

| # | 门童 | 严重度 | 演化源头 |
|---|------|--------|----------|
| #1 | 数据诚信 (credibility-guard.js) | 🟠 orange | v1.0 (9/1 15:06) |
| #2 | 真实电话 (phone-guard.js) | 🔴 red | v1.0 + K3 §13.10 |
| #3 | 品牌分层 (brand-guard.js) | 🔴 red | v1.0 + K3 §13.16 v2 |
| #4 | 跨语言污染 (i18n-guard.js, v2 扩展) | 🟡 yellow + 🔴 red | v1.0 + v1.2 (GLM 9/2 08:50) |
| #5 | SOP-10 5 问门禁 (sop10-guard.js) | 🟡 yellow + 🔴 red SECRET_LEAK | v1.0 + K3 §0.22 + §0.27.8 |
| #6 | 实体注册 (entity-guard.js, v1.1.1) | 🔴 red §0.32 P0 | v1.1 (9/1 18:50) + v1.1.1 (9/2 06:04) |
| #7 | 数据口径必填 (count-guard.js) | 🟠 orange | v1.2 (9/2 08:09) |
| #8 | 决策登记簿 (register-guard.js) | 🟡 yellow + 🟠 orange 注水 | v1.2 (9/2 09:05 拍板 #3) |
| #9 | GSC 数据源 (gsc-source-guard.js) | 🟡 yellow + 🟠 orange STALE | v1.3 (9/2 09:29 派活包 GLM §J) |

### §L.3 决策登记簿 30 项拍板 (per K3 9/2 09:05 拍板 #3, 全部已落 .hermes/decision-register.md)

#### §L.3.1 9/1 拍板 12 项
- D-9/1-1 即日印刷 blog 虚假电话 (be744435) 🟢 DONE
- D-9/1-2 全站撤除硬数字 1,238 处 (be744435) 🟢 DONE
- D-9/1-3 包装盒 blog 9 项优化 (274c61c7) 🟢 DONE
- D-9/1-4 反审门童 v1.0 5 道门童 (3619c778) 🟢 DONE
- D-9/1-5 月度 cron v8 战略转型 (6f4486cb) 🟢 DONE
- D-9/1-6 主营架构 v2 4 Pillar (01458676) 🟢 DONE
- D-9/1-7 blog-posts.ts SSoT 85 口径核对 (9cadce1c) 🟢 DONE
- D-9/1-8 信息同步 4 个 mavis cron 任务 (03889db9) 🟢 DONE
- D-9/1-9 全站 239 blog 508 处硬数据撤除 (be744435) 🟢 DONE
- D-9/1-10 §0.32 zh-hk 5 禁词硬规则 (03b86366) 🟢 DONE
- D-9/1-11 复盘 cron 重启 3 天断档后首份 (review-2026-09-01.md) 🟢 DONE
- D-9/1-12 9/1 决策 1-7 (cron 命名 A + 月度改名 + en-ja 禁词 + R0 任务卡 + R6 分支 + 断档 B+ + 口径双层制) 🟡 部分嵌入 (注水纠正, per K3 9/2 09:05 硬伤 2)

#### §L.3.2 9/2 拍板 18 项 (11 + 6 + 1)
- D-9/2-1 zh-hk §0.32 5 禁词残留 (6e936b1d) 🟢 DONE
- D-9/2-2 §0.32 战略级分层 ja 允许 / en 暂保留 (59ce1aba) 🟢 DONE
- D-9/2-3 包裝盒 17 blog 调度 v3 (2f8d9438) 🟢 DONE
- D-9/2-4 status check 6 道门童 backtest 0 命中 🟢 DONE
- D-9/2-5 贴纸 18 blog 调度 v2 (3f5a13cb) 🟢 DONE
- D-9/2-6 全部 79 blog 全局统筹 (4 commit) 🟢 DONE
- D-9/2-7 数据诚信老数据 + 4 口径对照必填 + §0.33 落地 (2f304484) 🟢 DONE
- D-9/2-8 反审门童 v1.0 → v1.2 7 道门童完整规则 (16d92eab) 🟢 DONE
- D-9/2-9 ja/en 没有市场喜好翻译 + 9 角色综合 (06f99882) 🟢 DONE
- D-9/2-10 GLM 评估报告 v1 (M3 76/100 B-) + P0 紧急修正 en/ja 翻译指南 v2 + 1 年战略路线图 + 5 cron SSoT §I v2 + i18n-guard v2 (225e51ae) 🟢 DONE
- D-9/2-11 GLM 评估报告 v2 (M3 77/100 B-, +1 略升) + 决策登记簿 + 门童 #8 + 9 月 30 天收敛 7 项 P0 + 3 处硬伤修正 (64a4db24) 🟢 DONE
- D-9/2-12 拍板 #1 验收通过 M3 处置报告 4 项 P0, 3 处硬伤限 9/3 修正 (64a4db24 落地) 🟢 DONE
- D-9/2-13 拍板 #2 9 月 30 天收敛 7 项 P0, 立即替换 M3 的 13 项清单, 写入 5 cron SSoT (678dbbc9 落地) 🟢 DONE
- D-9/2-14 拍板 #3 决策登记簿 + 门童 #8 register-guard.js 批准 (64a4db24 落地) 🟢 DONE
- D-9/2-15 D-9/2-15 IndexNow 自解锁 HTTP 202 Accepted (54 URL: 12 4 Pillar + 33 22 SKU + 9 关键文档) (fe93f5f7 落地) 🟢 DONE
- D-9/2-16 R6 收尾 push 分支 (8 Rush* 文件 commit 到 feat/rush-redesign-0827 + push origin) ⚪ BLOCKED (K3 必给 §0.27.3 条件 3 ARK key 撤销重发, K3 必拍)
- D-9/2-17 R0 四项解锁: GA4 G-XXXX 接入 / Supabase SQL 跑通 / PayPal 工单+Stripe 并行 / IndexNow 自解锁 (IndexNow ✅, 其余 3 项 ⚪ BLOCKED K3 必给) 🟡 IN_PROGRESS
- D-9/2-18 R2 摘果 4 词 (大信封 / a1-a2 海報 / small-batch) 🔴 OPEN (待 M3 实际动作, 9/4 截止)
- D-9/2-19 R0 IndexNow 部分 ✅ (同 D-9/2-15) 🟢 DONE
- D-9/2-20 4 大 Pillar 各 1 篇深度升级 × 3 locale (包裝盒 9/8 硬截止 + 贴纸 + 宣傳單張 + 校園[若 9/8 go]) 🔴 OPEN
- D-9/2-21 src/ 588 处清零 (about/footer/contact/faq/legal/category/product) 🔴 OPEN (9/12 截止, 9/15 门童升硬拦前必完成)
- D-9/2-22 R6 收尾: 8 Rush* 文件按 K3 拍板 commit 到 feat/rush-redesign-0827 分支 + build 验证 (分支已建 + build PASS, 678dbbc9 落地, fe93f5f7 验证) 🟡 IN_PROGRESS
- D-9/2-23 M1 验收 9/16 (7d clicks ≥75, 双口径制) 🔴 OPEN
- D-9/2-24 校园 pillar go/no-go (9/3 GSC 90 天取证 → 9/8 拍板) 🔴 OPEN
- D-9/2-25 §J 三段指令嵌入 5 cron SSoT (481b4378 落地) 🟢 DONE
- D-9/2-26 GSC数据/ 文件夹 = 唯一事实源 + 落盘义务 + index.json 索引 (9/2 09:31 落地) 🟢 DONE
- D-9/2-27 新鲜度闸门 72h + STALE 禁数字结论 (9/3 15:00 GSC 校准窗口拉新) 🟡 IN_PROGRESS
- D-9/2-28 门童 #9 gsc-source-guard (v1.3, 481b4378 落地) 🟢 DONE
- D-9/2-29 sku-keyword-gsc-map v1 (14 SKU 起步: 包裝盒 8 + 贴纸 6, 481b4378 落地) 🟢 DONE
- D-9/2-30 选题闸门 6 问制 (新增 GSC 证据链引用了吗?, 481b4378 落地) 🟢 DONE

#### §L.3.3 30 项拍板状态分布
- 🟢 DONE: 25 / 30 (83.3%)
- 🟡 部分嵌入 / IN_PROGRESS: 4 / 30 (13.3%)
- 🔴 OPEN: 4 / 30 (13.3%, 9 月 7 项 P0 全部 OPEN)
- ⚪ BLOCKED: 2 / 30 (6.7%, K3 必给/必拍)
- ⛔ RETRACTED: 0 / 30

### §L.4 GSC 数据 + sku-keyword-gsc-map v1 14 SKU (per K3 9/2 09:29 派活包 GLM §J)

#### §L.4.1 GSC 数据当前状态 (9/2 09:31 真验证)
- GSC数据/: 122 文件, index.json SSoT 21.8 KB
- 最新数据日期: 2026-08-17
- freshnessStatus: **STALE** (stalenessDays = 16 天, >72h 红线)
- 行动: 9/3 15:00 GSC 校准窗口必拉新数据 → 落盘 gsc-fresh-2026-09-03.json → 更新 index.json → 重跑 sku-keyword-gsc-map v1

#### §L.4.2 sku-keyword-gsc-map v1 14 SKU 起步
- 包裝盒 8 SKU (en + zh-hk + ja): packaging-box-custom-100pcs / cosmetic-card-boxes-gang-run / food-packaging-box-greaseproof / eco-kraft-packaging-box / magnetic-closure-gift-box-ecommerce / cross-border-ecommerce-shipping-box
- 贴纸 6 SKU (en + zh-hk + ja): waterproof-pvc-sticker / clear-transparent-sticker / gold-foil-sticker / baby-product-label-sticker
- 3 条联动规则: R1 锚文本 = GSC 实证词 / R2 SKU 死端禁令 / R3 Silo 权重单向传导
- 落地: scripts/sku-keyword-gsc-map.mjs + .hermes/sku-keyword-gsc-map.json 9.2 KB SSoT

#### §L.4.3 9/17 3 市场前 5 词 (per §L.1.4 词级证据链)
- 香港 (187 行): 證書印刷 (8 imps, pos 11.38) / 海報印刷一張 (4 imps, pos 13.75) / a2 印刷 即日 (3 imps, pos 3.67) / 智印港 (1 imps, pos 1) / 係邊買 (1 imps, pos 4)
- 美国 (143 行): china catalog printing (12 imps, pos 19.67) / flyer printing (1 imps, pos 6) / print a5 flyers (1 imps, pos 7) / saddle stitch booklet (18 imps, pos 77.67) / saddle stitch booklets (17 imps, pos 89.76)
- 日本 (70 行): 両面カラー印刷 (24 imps, pos 19.17) / 教材 印刷製本 (14 imps, pos 50.71) / カタログ 印刷 (13 imps, pos 49.77) / a5とa6どっちが大きい (9 imps, pos 11.78) / クラフト紙 パッケージ印刷 (9 imps, pos 27)

### §L.5 9 月 7 项 P0 状态 (per K3 9/2 09:05 拍板 #2 + GLM §4, 9/2 09:43 同步更新)

| # | 30 天必达项 | 截止 | 状态 | 备注 |
|---|-------------|------|------|------|
| 1 | R2 摘果 4 词 (大信封 / a1-a2 海報 / small-batch) | 9/4 | 🔴 OPEN D-9/2-18 | 待 M3 实际动作 |
| 2 | R0 四项解锁 | 9/5 | 🟡 IN_PROGRESS D-9/2-19 | IndexNow ✅, GA4/Supabase/PayPal ⚪ K3 必给 |
| 3 | 4 大 Pillar 各 1 篇深度升级 × 3 locale | 9/8 起 | 🔴 OPEN D-9/2-20 | 9/3 启动 |
| 4 | src/ 588 处清零 | 9/12 | 🔴 OPEN D-9/2-21 | 9/15 门童升硬拦前必完成 |
| 5 | R6 收尾 | 9/3 | 🟡 IN_PROGRESS D-9/2-22 | 分支已建 + build PASS, 等 K3 预览 48h + ARK key |
| 6 | M1 验收 9/16 (7d clicks ≥75) | 9/16 | 🔴 OPEN D-9/2-23 | 待 9/16 触发 |
| 7 | 校园 pillar go/no-go (9/3 GSC 90 天取证 → 9/8 拍板) | 9/8 | 🔴 OPEN D-9/2-24 | 9/3 启动 GSC 90 天取证 |

### §L.6 K3 必拍板项 (per K3 9/2 09:43 派活包 + §0.0 零决策铁律)

| D-ID | 待 K3 给/拍 | 状态 | 截止 |
|------|-------------|------|------|
| D-9/2-16 | R6 收尾 push 分支 (8 Rush* 文件 commit 到 feat/rush-redesign-0827 + push origin) | ⚪ BLOCKED (K3 必给 §0.27.3 条件 3 ARK key 撤销重发) | K3 9/2 拍板 |
| D-9/2-17-a | R0 GA4 G-XXXX 接入 (K3 必给 G-XXXX ID) | ⚪ BLOCKED | K3 9/5 派活包 |
| D-9/2-17-b | R0 Supabase SQL 跑通 (K3 必给 schema access key) | ⚪ BLOCKED | K3 9/5 派活包 |
| D-9/2-17-c | R0 PayPal 工单 (K3 必拍板 PayPal 工单 + Stripe 并行) | ⚪ BLOCKED | K3 9/5 派活包 |
| D-9/2-22-preview | R6 48h 预览窗 (K3 看 rush-live.html 后 merge/revert) | ⚪ BLOCKED | 9/4 09:18 结束 |
| D-9/2-27 | GSC 数据 9/3 15:00 拉新 + 落盘 gsc-fresh-2026-09-03.json | 🟡 IN_PROGRESS | 9/3 15:00 GSC 校准窗口 |

### §L.7 5 cron SSoT 头部段嵌入完成度 (per K3 9/2 09:43 派活包"结果同步更新定时任务指令")

5 cron SSoT 文件头部已嵌入:
- §I 数据口径校准 + 1 年战略 + en/ja 翻译指南 v2 (225e51ae 落地)
- §J 执行结果指令同步 + 决策登记簿 + 门童 #8 + 9 月 7 项 P0 + 3 处硬伤修正 (678dbbc9 落地)
- §K Cron 体系更新 + GSC 数据强制源 + SKU 联动 + 门童 #9 + sku-keyword-gsc-map v1 14 SKU (481b4378 落地)
- **§L 本 session 9/2 全部派活包结果同步** (本 commit 落地)

每文件累计新增: §I (4649) + §J (7607) + §K (6871) + §L (~6000) = ~25 KB 头部段嵌入

### §L.8 教训固化源头 (per K3 §0.31 自进化 4 步 SOP)

- 2026-09-02 09:43 K3 push "结果同步更新我们的定时任务和定时任务指令"
- 2026-09-02 09:29 K3 push GLM cron 体系更新 (GSC 数据强制源 + SKU 联动)
- 2026-09-02 09:16 K3 push 9 角色综合按最优执行
- 2026-09-02 09:14 K3 push 执行结果指令同步定时任务
- 2026-09-02 09:05 K3 push + GLM 评估报告 v2 (M3 77/100 B-, +1 略升)
- 2026-09-02 08:50 K3 push + GLM 评估报告 v1 (M3 76/100 B-)
- 2026-09-02 08:19 K3 push ja/en 没有市场喜好翻译 + 9 角色综合
- 2026-09-02 08:15 K3 push 反审门童规则不全
- 2026-09-02 08:09 K3 push 数据诚信老数据
- 2026-09-01 21:12 复盘 cron 重启 3 天断档后首份 (8/29-9/1 GSC 数据 0 落盘)
- seo-stack.io 联网核实: GSC UI 16 个月滚动窗口 + GSC API 2-3 天数据延迟
- Break the Web / GoElastic / Upward Engine 联网核实 (SKU 联动行业标准)

---
## §M GLM 战略军师综合报告 (K3 9/2 20:28 派活包"按最优执行", 嵌入 5 cron SSoT 头部, 跨项目 P0 强制级)

> **拍板来源**: K3 9/2 20:28 push "思考理解 GLM 对我们今天项目的审查结果 <filepath>C:/Users/Administrator/.openclaw-autoclaw/agents/zprintpro/workspace/.cluster/strategy-20260902/delivery</filepath> 读取里面的文件，分析研究后按最优执行"
> **数据源**: 5 个交付文件 (delivery/ 目录, 9/2 20:13-20:19 落盘, 校准日期 2026-09-02 20:30):
> - 1. 战略军师综合报告-20260902.html (21.5 KB, GLM 7 节综合报告)
> - 2. money-keyword-map-20260902.csv (5.7 KB, 41 词三语言 4 口径完整)
> - 3. gsc-three-sites-20260902.csv (2.4 KB, 3 站点 × 双窗口)
> - 4. funnel-ledger-20260902.csv (2.3 KB, 6 环节漏斗台账)
> - 5. competitors-benchmark-20260902.csv (2.9 KB, 5+1 家竞品对标)

### §M.1 GLM 4 个核心判断 (K3 9/2 20:28 已接收, M3 9 角色综合确认)

1. **M3 执行质量 B- (76→77)**: 13 commit 合规落地 + 门童 10 道体系建成是真实进步, 但「文档同步 ≠ 决策执行」第 3 次复发 (R0 四项零动作)
2. **GSC 数据 STALE 16 天是当前唯一系统性风险**: 全部 T1-T4 数字判断 PENDING_GSC, 9/3 15:00 校准窗口是解锁一切的前置节点
3. **转化漏斗中后段 (询盘归因/支付闭环) 是黑箱**: GA4 未接入, 10/15 归因闭环首跑前一切转化数字都是估算口径
4. **en 站差异化信号**: china catalog printing imps +110%, Made in USA 合规地雷已排 (FTC/EO 14392)

### §M.2 GLM 5 条最关键建议 (per K3 9/2 20:28 派活包"按最优执行")

| # | 建议 | 期限 | M3 可执行 | K3 必拍板 | 验证标准 (不可注水) |
|---|------|------|-----------|-----------|----------------------|
| **1** | 9/3 15:00 GSC 校准窗口执行到位 | 9/3 15:00 | ✅ (M3 9/3 拉新) | — | gsc-fresh-2026-09-03.json + index.json freshness 0d |
| **2** | R2 摘果 4 词 title/desc 重写 | 9/4-9/10 | 🟡 (src/ 改动需 K3 拍) | ✅ K3 必拍 R2 摘果范围 | 4 词 CTR 0→>0 (9/20 GSC 回看) |
| **3** | R0 四项真动作 (GA4/Supabase/PayPal/IndexNow) | 9/10 | 🟡 (IndexNow ✅) | ✅ K3 必给 G-XXXX + schema access + PayPal 工单 | 四项各有实证产物 |
| **4** | Pillar 化节奏砍半 (4 Pillar × 1 篇 × 3 locale = 12 篇) | 9/8-9/22 | 🟡 (src/ 改动需 K3 拍) | ✅ K3 必拍 Pillar 范围 + 深度分 ≥80 验收 | 12 篇深度文上线 + 深度分 ≥80 + 5 schema + 10 内链 |
| **5** | en "china/factory-direct" 内容线立项 | 9/30 策划稿 | ✅ (M3 9 月写策划) | ✅ K3 必拍 10 月落地预算 | 策划文档 + 3 词候选 + china/factory-direct landing |

### §M.3 词图 41 词 (per money-keyword-map-20260902.csv, 校准日期 9/2 20:13)

- **zh-hk 17 词**: T1 速赢 (即日印刷 11.3 / 證書印刷 11.4 CTR 12.5% / 餐牌印刷 17.1 已修 / 大信封 2.16 89 imp 0 click 故事问题 / a1/a2 海報 1.0-1.2 58 imp 0 click / 月曆 33 T1 季节 / 利是封 31 T1 季节 / 包裝盒訂製 25) + T2 临门 (食品包裝訂製 21.0 / 貼紙訂製 23.1 / 紗袋 21.0) + T3 年轻站 (食品包裝印刷 40.9 / 宣傳單張 28.8 / 貼紙印刷 35.6 / 樣本印刷 17.9 196 imp 0 click 68 天)
- **en 12 词**: T1 异常正向 (small batch stickers 5.5 / sticker printing 14.3 20 imp / custom stickers 10.8 / label printing 20) + T3 战略信号 (**china catalog printing 19.7-24, 12 imp, imps +110% - en 站差异化主线**) + T2 (school exercise book 21.6 14 imp 校园 Pillar en 前哨) + T3 (fluorescent 31.5 / saddle stitch 77.7 18 imp) + T1 已修 (menu printing)
- **ja 12 词**: T1 异常正向 (同人誌印刷 5.0 / ダイカット ステッカー 防水 14.7) + T2 (クラフト紙 パッケージ 27.0 / パッケージ 5 / ステッカー 5 / 両面カラー 19.17 24 imp ja 最大流量) + T3 (教材 印刷製本 50.71 / カタログ 49.77 / a5a6 11.78 AEO 机会) + Q4 攻坚 (印刷会社 0 起步, ja 权威簇 2027 拥挤前)

### §M.4 竞品对标 5+1 家 (per competitors-benchmark-20260902.csv, 校准日期 9/2 20:13)

| 竞品 | 市场 | 强项 | 我们差距 | 机会 | 来源 |
|------|------|------|----------|------|------|
| **Vistaprint** | 全球/US | 价格阶梯 ($10→$15) + hub + review×704 | 类目页无价格锚; 社会证明 0 | hub 内容 + 价格阶梯 | vistaprint.com (HTML 920KB 9/2) |
| **MOO** | 全球/高端 | Shop by Paper/Size 卡阵 + 免费样品 + 设计感 | 卡阵刚落地 (round 5) | 免费样品机制评估 | moo.com (HTML 492KB 9/2) |
| **Raksul** | 日本 ($867M, 200 万会员) | 即時見積もり + 料金表ロット別 + 試作サンプル無料 (确定性三件套) | ja 无即時見積もり心智 | ja 必含第 7 要素 + 2027 拥挤前 Q4 权威簇 | raksul.com + PRTimes |
| **e-print** | 香港本地 | 价格密度 ×31/页 + WhatsApp ×10 + 产品卡阵 | 价格触点密度低; WhatsApp 触点已有 | 价格直出密度评估 | e-print.com.hk (HTML 470KB 9/2) |
| **4over4** | 全球/中型 | 110% 价差匹配 + loyalty coins + 竞品替代词 SEO | 无竞品替代词内容 | alternative-to Q4 评估 | 4over4.com |
| **Pixartprinting** | 欧洲 | (URL 404 取证中, 列为缺口) | — | 9/3 校准窗口同批补抓 | — |

### §M.5 转化漏斗 6 环节 (per funnel-ledger-20260902.csv, 校准日期 9/2 20:12)

| 环节 | 瓶颈 | 优化动作 | 预期 | 期限 |
|------|------|----------|------|------|
| **SERP 展现** | 低 imp 词占比高 | Pillar × Cluster 内链矩阵 + 季节词军团 | imp 3 个月 ×2-3 (校准后实测) | M1 9/16 |
| **SERP→点击 CTR** | pos 前列 0 click (大信封 89 imp 0 click) | R2 摘果 4 词 + 词图 v3 逐词回看 | 4 词 CTR 0→>0 (9/20 回看); 整体 +30-50% (估) | M3 9/4-9/20 |
| **落地页体验** | FAQPage schema 覆盖不全 | FAQPage 12 核心页 9 月 + 4 Pillar 深度升级 (≥80) | AI 引用 +36-67% (SE Ranking/WPRiders 实证) | 内容 9/22 |
| **询盘 To B** | **归因黑箱 (GA4 R0 OPEN)** | GA4 G-XXXX 接入 + Supabase 归因表 + WhatsApp click 事件 | 归因闭环 10/15 首跑 → 每项优化可实测 | 运营+数据 10/15 |
| **下单 To C** | **支付未闭环 (PayPal 工单+Stripe 并行 R0 OPEN)** | PayPal 工单推进 + Stripe 并行; small batch 系优先打通 | small batch To C 转化从 0→可用 | PM+支付 9/30 |
| **成交复购** | **复购品类无追踪 (归因缺失)** | 品类记分卡 预估→实测 (10 月) | 数据可信度升级 | 数据分析师 10/15 |

**假设口径声明** (per GLM 报告 §01): 印刷 EC 询盘率 1-3% / 订单转化 0.5-1.5% / 复购耗材类 15-25% 全部为假设口径, 10/15 归因闭环首跑前不可作决策依据。

### §M.6 GSC 三站点 × 双时间窗口 (per gsc-three-sites-20260902.csv, 校准日期 9/2 20:12)

| 站点 | 成熟度 | 8/17-8/31 基线 | 7d 待校准 | 核心判断 |
|------|--------|----------------|----------|----------|
| **zh-hk** | 年轻站 (主动进攻期) | 證書印刷 11.4 (CTR 12.5%) / 大信封 2.16 (89 imp 0 click) / 樣本印刷 196 imp 0 click 68 天 | 9/3 15:00 校准 (GSC 延迟 2-3 天 + 16 天断档) | 「pos 高、click 0」= title/desc 故事问题, R2 摘果对症 |
| **en** | 新生儿 ~45 天 | small batch 系 20+20+3 / china catalog 12 (+110%) / school exercise book 14 | 9/3 校准 | 小批量横向层是唯一成簇信号; china/factory-direct 差异化主线 |
| **ja** | 新生儿 ~45 天 | 両面カラー 24 / 教材製本 14 / カタログ 13 / a5a6 9 | 9/3 校准 | 両面カラー 24 是 ja 最大流量词但 pos 19 未成簇; a5a6 是 AEO 问答机会 |

**bounce_rate / conversion_rate 无数据源** (GA4 R0 OPEN D-9/1-4), 全部假设口径。

### §M.7 1 年战略路线图 3 阶段 (per GLM 报告 §05 + docs/2026-09-02-k3-1y-strategic-roadmap.md)

- **短期 9 月** (M1 收官 + 结构成型, 30 天冲刺 7 项 P0): 解锁 → 摘果 → 闭环前置 → Pillar 成型
- **中期 Q4** (季节收割 + 归因闭环, 90 天): 月曆 2027 訂製季 + GA4/008 归因闭环首跑 + 品类记分卡实测化 + en china/factory-direct 内容线立项 + Wikidata 实体 (10 月 GEO 性价比最高)
- **长期 2027 H1** (GEO 实体 + 第二曲线): Wikidata 自建 + GBP 强化 + 行业目录批提交 (Wikipedia 改条件目标) + ja 权威簇 + en 美国深耕

### §M.8 K3 必拍板项 6 项 (per §0.0 零决策铁律 + GLM 报告 §06)

| D-ID | 决策 | 状态 | 截止 |
|------|------|------|------|
| **D-9/2-31** | GLM 5 关键建议嵌入 5 cron SSoT §M 段 + 决策登记簿同步 | 🟡 IN_PROGRESS (本 commit 落地) | K3 9/2 拍板 |
| **D-9/2-32** | R2 摘果 4 词 title/desc 重写范围 (大信封 / a1a2 海報 / small-batch 系) + 9/4 截止 | 🔴 OPEN (待 M3 实际动作) | K3 9/3 拍板 |
| **D-9/2-33** | 4 Pillar × 1 篇 × 3 locale = 12 篇深度升级 (Pillar 化节奏砍半) + 深度分 ≥80 | 🔴 OPEN (待 M3 实际动作) | K3 9/3 拍板 |
| **D-9/2-34** | en china/factory-direct 内容线 9 月策划稿 + 10 月落地预算 | 🔴 OPEN (待 M3 写策划 + K3 拍) | K3 9/3 拍板 |
| **D-9/2-35** | R0 4 子项实证产物 (GA4 截图 / Supabase 归因表 / PayPal 工单号 / IndexNow 200 log) | 🟡 IN_PROGRESS (IndexNow ✅, 其余 3 ⚪ K3 必给) | K3 9/10 派活包 |
| **D-9/2-36** | GLM 关键建议 1 (9/3 15:00 GSC 校准窗口) 9 月 7 项 P0 收敛 | 🟡 IN_PROGRESS (D-9/2-27 GSC 校准待执行) | 9/3 15:00 GSC 校准窗口 |

### §M.9 5 cron SSoT 头部段累计嵌入完成度 (per K3 9/2 09:43 + 9/2 20:28 派活包同步)

| 段 | 内容 | commit | 每文件 chars |
|---|------|--------|-------------|
| §I v2 | 数据口径校准 + 1 年战略 + en/ja 翻译指南 v2 | 225e51ae | 4,649 |
| §J | 执行结果指令同步 + 决策登记簿 + 门童 #8 + 9 月 7 项 P0 + 3 处硬伤修正 | 678dbbc9 | 7,607 |
| §K | Cron 体系更新 + GSC 数据强制源 + SKU 联动 + 门童 #9 + sku-keyword-gsc-map v1 14 SKU | 481b4378 | 6,871 |
| §L | 本 session 9/2 全部派活包结果同步 | 5512daae | 9,712 |
| **§M** | **GLM 战略军师综合报告 4 核心判断 + 5 最关键建议 + 词图 41 词 + 竞品 5+1 + 漏斗 6 环节 + 1 年路线图** | **本 commit** | **~9,000** |
| **总计** | 5 段累计 | 5 commit | **~38 KB chars / 5 文件** |

### §M.10 教训固化源头 (per K3 §0.31 自进化 4 步 SOP)

- 2026-09-02 20:28 K3 push "思考理解 GLM 对今天项目的审查结果 + 读取 delivery 文件 + 按最优执行"
- 2026-09-02 09:43 K3 push "结果同步更新我们的定时任务和定时任务指令"
- 2026-09-02 09:29 K3 push GLM cron 体系更新 (GSC 数据强制源 + SKU 联动)
- 2026-09-02 09:16 K3 push 9 角色综合按最优执行
- 2026-09-02 09:14 K3 push 执行结果指令同步定时任务
- 2026-09-02 09:05 K3 push + GLM 评估报告 v2 (M3 77/100 B-, +1 略升)
- 2026-09-02 08:50 K3 push + GLM 评估报告 v1 (M3 76/100 B-)
- 2026-09-02 08:19 K3 push ja/en 没有市场喜好翻译 + 9 角色综合
- 2026-09-02 08:15 K3 push 反审门童规则不全
- 2026-09-02 08:09 K3 push 数据诚信老数据
- 2026-09-01 21:12 复盘 cron 重启 3 天断档后首份 (8/29-9/1 GSC 数据 0 落盘)
- 2026-08-29 21:12 GSC 校准窗口漏跑 (8/30 + 8/31 + 9/1 连续漏跑, 9/1 21:12 重启 = 3 天断档)

---









---|---------|------|--------|
| **zh-hk.json unique slugs** | **79** | zh-hk 真实页面内容 | zh-hk 报告 / 修复 / 优化 |
| **en.json unique slugs** | **80** | en 真实页面内容 | en 报告 / 修复 / 优化 |
| **ja.json unique slugs** | **80** | ja 真实页面内容 | ja 报告 / 修复 / 优化 |
| **blog-posts.ts SSoT entries** | **85** | SSoT 配置 (含 3 locale 衍生 + 6 重复) | CEO 看 SSoT / 总览 / 战略报告 |
| 跨 locale 并集 | 81 unique | 3 locale 实际总 blog 数 | 跨 locale 报告 |
| 跨 locale 交集 (3 locale 都有) | 78 unique | 3 locale 同步覆盖 | 3 locale 同步修复 |

### §I.2 报告必含 3 行 (per K3 §0.33.2, 缺一作废)

```
数据来源:
- <数据源文件 1> (<校准日期>)
- <数据源文件 2> (<校准日期>)
- <查询 / 拍板原文 / 校准依据>
校准状态: 已校准 (commit ID) / 待校准 (下次校准时间)
撤回声明: (per §0.23 撤回必含原 commit ID + 撤回日期) — 如适用
```

### §I.3 6 commit 撤回 (per K3 §0.23 + §0.33.3)

- 01458676 (主营架构 v2 "79 篇盘点立即起跑")
- 9cadce1c (79→85 SSoT 口径纠正, commit body 仍以 79 基准)
- 2f8d9438 (包裝盒 17 blog 调度 v3)
- 3f5a13cb (贴纸 18 blog 调度 v2)
- docs/2026-09-02-k3-printing-blog-reorganization.md (untracked, 升级 4 口径对照)
- docs/2026-09-02-k3-packaging-blog-reorganization.md (in 2f8d9438, 升级 4 口径对照)

**注**: 6 commit 内容**实质正确** (数据真实), 撤回的是**报告口径叙述方式**, 不是数据本身。

### §I.4 门童 #7 数据口径必填 (升级 v1.1.1 → v1.2)

- 触发: 任何报告含 "blog 篇数 / SKU 数 / 询盘数 / 客户数" 等数字
- 拦截: 必须含 "数据来源" 行 + 4 口径对照表 + 校准日期
- 缺任一 = 0 commit (red 硬拦) / yellow SHADOW 警告
- 落地: scripts/guards/count-guard.js (9/15 FP 复盘 <10% 后升硬拦)

### §I.5 K3 9/2 07:59 派活包"贴纸知識 9+1 简体"误判纠正

K3 截图称 zh-hk 9 贴紙知識 + 1 简体 贴纸知识 = 10 篇, 实际 (9/2 08:15 真验证) zh-hk 8 sticker slug 全繁体, 0 简体残留, 简体"贴纸"残留 0 次, 繁体"貼紙"出现 216 次。

### §I.6 K3 9/2 08:19 派活包 ja/en 市场喜好翻译 (per docs/2026-09-02-k3-ja-en-market-localization.md)

- en 翻译指南 6 必含: Custom/Wholesale/Bulk/Manufacturer + Fast/Rush/Same Day + FDA/CPSC/ASTM + Made in USA + SMB/Enterprise + Free Shipping
- ja 翻译指南 6 必含: 印刷会社/製作/製作所 + 短納期/翌日/当日/スピード + PSE/JIS/景表法/薬機法/食品衛生法 + 様/御社/貴社 + 激安/格安/送料無料/法人 + OEM/ODM/ロット
- 3 locale 同步: 4 Pillar 主页 + 8 cluster 主页 + 22-28 SKU PDP 必含 3 locale

### §I.7 K3 必拍板 5 项 (per §0.0 零决策铁律)

1. en 翻译指南 6 必含 + ja 翻译指南 6 必含是否同意 (建议: 同意)
2. 3 阶段 5 周 30 天冲刺是否同意 (建议: 同意, 9/3-7-8-13-22-30)
3. 64 blog 缺口翻译 (en 40 + ja 24) 是否 worker 并行 (建议: 是, 5-7 天)
4. 22-28 SKU 主营协同是否 9/8 同步升级 (建议: 9/8 Pillar 升级日同步)
5. 5 cron SSoT 头部 §I 摘要嵌入是否本次 commit 一起 (建议: 是, 攒批)

### §I.8 教训固化源头

- 2026-09-02 08:09 K3 push 痛骂 (2 次数据不对, 根因相同: 未标双口径)
- 2026-09-01 16:22 K3 拍板 79→85 口径纠正 (commit 9cadce1c, 但未根治)
- 2026-09-02 08:15 K3 push 痛骂 (反审门童规则不全, 升级 v1.0 → v1.2 7 道门童)
- 2026-09-02 08:19 K3 push 派活包 (ja/en 市场喜好翻译, ja 缺日式 B2B 词)
- 2026-08-24 22:00 K3 拍板 §0.23 数据诚信红线

---


# zprintpro-weekly-meta-refresh cron prompt (SSoT)
# Source: mavis cron 69e01ab9-680c-46b6-8a53-601c07a6a4e1
# Last sync: 2026-08-30 11:31 (K3 8/30 11:31 拍板 · 主脑 v2.2 30 天极限冲刺 + 带钱词地图 v1 + 5 拍板项 B + 词价值分层 升级)

# === v6 升级段 (K3 8/30 11:31 拍板) ===

> **v5 → v6 核心变化** (per K3 8/30 11:31 拍板, 5 cron 共享同步):
> 1. **主脑 v2.2 · 30 天极限冲刺 6 原则** (K3 8/30 19:11 拍板) — 替换"180-day 半年冲刺 (730 篇)"战略, 改为"30-day 极限冲刺 (83 任务, 原 90 天压缩 ×3)"
> 2. **30/60/90 冲刺表** (K3 8/30 19:11 拍板) — zh-hk + en + ja 三轨并行, 9/15 月曆印刷 2027 硬截止
> 3. **词价值分层** (K3 8/30 12:37 拍板) — 三维分层: ① 采购意图信号 ② 买家类型 ③ 订单价值; T1-T4 四层, 类目页 meta 必用
> 4. **带钱词地图 v1** (K3 8/30 拍板) — zh-hk 16 词 / en 10 词 / ja 10 词, T1-T2 集中, 任何 meta 改动必查 v1 词表
> 5. **5 拍板项 B 全部推荐** (K3 8/30 19:11 拍板) — B1 zh-hk 10 速赢 / B2 en 5 带钱 / B3 ja 4 取引 / B4 30/60/90 三轨 / B5 数据诚信严格执行
> 6. **W2 实战: 5 品类 meta refresh 已落地** (8/30 ca7103d) — callout 块 (餐牌印刷 / 紙袋印刷) zh-hk 标题 38 字符 "餐牌印刷 | 即日交貨 | 智印港" 验证模板稳定

---



## §N 9/3 GSC 校准前 SOP (K3 9/3 06:51 派活包"按最优执行"落地, 嵌入 5 cron SSoT 头部, 跨项目 P0 强制级)

> **拍板来源**: K3 9/3 06:51 push "按最优执行" (本次派活包) + K3 9/3 06:49 push "9 角色综合能力执行 P0 级问题" (9 角色综合身份) + K3 9/3 06:44 v6 升级版 §06 下一轮 #1 (GSC 校准 P0 唯一系统性解锁节点)
>
> **作者**: M3 (Mavis) 9 角色综合战略军师+CEO
>
> **校准日期**: 2026-09-03 06:51 (校准前 8h9m 倒计时)
>
> **校准窗口**: 2026-09-03 15:00 (M3 自主触发)
>
> **配套**: docs/2026-09-03-k3-gsc-calibration-prep.md 23.5 KB (SOP 完整版) + .hermes/decision-register.md D-9/2-37 增量 + 5 cron SSoT §N 段嵌入 (本段)

### §N.1 8h9m 倒计时 4 阶段 SOP

- **06:51 → 14:00 (阶段 1 准备, 7h9m)**: GSC API 凭证可用性确认 + GSC数据/index.json 现状备份 + 校准报告模板 + 5 大下游联动脚本准备 + 校准前门童 #9 + #1 + #7 预跑
- **15:00 → 17:00 (阶段 2 校准执行, 2h)**: 拉 3 站点 × 2 窗口 GSC API 数据 + 落盘 gsc-fresh-2026-09-03.json + 更新 GSC数据/index.json (STALE 16d → FRESH 0d) + 校准报告 docs/2026-09-03-k3-gsc-calibration-report.md (~20 KB) 落盘 + 校准后门童必跑
- **17:00 → 19:30 (阶段 3 下游联动, 2.5h)**: sku-keyword-gsc-map v1 重跑 (14 → 30+ SKU) + 校园 9/3 GSC 90 天取证 + P0 #4 src/ 588 处清零 backtest + P0 #6 M1 验收 baseline 校准 + 词图 v3 → v4 升级 + i18n-guard v2 全 src/ 扫描
- **19:30 → 20:30 (阶段 4 EOD, 1h)**: 1 段报告 K3 9/3 校准结果 + 7 项 P0 解锁状态 + 9/4 9 项 actionable + docs/2026-09-03-k3-gsc-calibration-eod.md (~15 KB) 落盘 + 决策登记簿 D-9/2-27 状态更新

### §N.2 5 大下游联动动作 (校准后立即触发, M3 自主)

| # | 动作 | 联动 P0 | 期限 | 联动证据 |
|---|------|---------|------|----------|
| 1 | sku-keyword-gsc-map v1 重跑 (14 → 30+ SKU) | P0 #2/P0 #3 | 9/3 17:30 | .hermes/sku-keyword-gsc-map.json 落盘 |
| 2 | 校园 9/3 GSC 90 天取证 | P0 #7 校園 Pillar go/no-go | 9/3 18:00 | GSC数据/campus-90d-2026-09-03.json 落盘 |
| 3 | P0 #4 src/ 588 处清零 backtest | P0 #4 9/12 截止 | 9/3 18:30 | 门童 v1.2 重跑 0 命中 |
| 4 | P0 #6 M1 验收 baseline 校准 | P0 #6 9/16 截止 | 9/3 18:30 | 7d clicks ≥75 baseline 锁定 |
| 5 | 词图 v3 → v4 升级 + i18n-guard v2 全 src/ 扫描 | 7 项 P0 全依赖 | 9/3 19:00 | docs/2026-09-03-k3-keyword-map-v4.md 落盘 |

### §N.3 9 角色综合 P0 = GSC 校准 (per K3 9/3 06:49 派活包)

1. **PM产品经理**: 3 站点 × 2 窗口 = 6 dataset 校准, 验收产物 gsc-fresh-2026-09-03.json + GSC数据/index.json FRESH
2. **UI/UX 设计师**: GSC UI 16m 滚动 vs API 2-3d 延迟明确区分, 校准报告 UX (1 表 1 图 1 地图 1 SKU 联动表)
3. **运营专家**: 校准直接服务 7 项 P0 中 4 项解锁 (D-9/2-18/20/23/24), 校准后第 1 周 (9/3-9/10) = 解锁窗口
4. **GLM 数据分析师**: 双窗口 (7d/3m) 对比 + 5 维指标 (CTR/imps/pos/跳出率/转化率) + 校准前后差异阈值 (≥20% ⚠️ / ≥50% 🔴)
5. **战略军师**: 校准不是单点动作 = v6 升级版 §06 下一轮 #1 唯一系统性解锁节点, 校准前冻结规则 §K.1.3 门童 #9 强制
6. **CEO 决策者**: 资源投入 1 M3 session 5.5h (15:00-20:30) + 1 docs 校准报告 (~20 KB) + 1 docs EOD 报告 (~15 KB) = 35 KB chars 增量, 风险 3 项 (GSC API 凭证 / 校准差异 ≥50% / commit 时机)
7. **跨境 EC 实战**: 3 站点差异化 (zh-hk 187 行 / en 143 行 / ja 70 行), 校准数据 = 跨境接单最权威"哪个市场买什么词"地图
8. **合规翻译**: en 站 china catalog +110% 信号验证是否含 Made in USA 残留 (i18n-guard v2 en 8 禁词), ja 站 両面カラー 24imp 验证是否含 激安 残留 (i18n-guard v2 ja 8 禁词)
9. **SOP 守门员**: 10 道门童 v1.3 校准前后必跑, 校准后 5 cron SSoT §K 段必更新 (校准日期 + freshnessStatus 0d), §0.0 零决策铁律校准发现任何 src/ 改动必先 K3 拍板

### §N.4 风险评估 (per CEO 决策者)

- **风险 1 · GSC API 凭证不可用**: 14:00 准备时验证, 不可用立即升级 K3 (校准窗口失效)
- **风险 2 · 校准前后差异 ≥50%**: 立即重判 T1-T4 + 撤回 9/2 校准前所有带数字报告 (per K3 §0.23 数据诚信红线)
- **风险 3 · 校准后 commit 时机**: 攒批 ≥1 src 行为修复 + 60min 强制兜底 (per §0.25.9 v3)
- **风险 4 · 决策登记簿 36 项拍板状态重置**: 校准后增量 6-10 项, 不重置已有 36 项

### §N.5 校准前必跑 (14:30 触发, M3 自主)

```bash
# 14:30 校准前门童必跑 3 道 (per §0.31.1 10 道门童 v1.3)
cd F:/zprintpro-nextjs
node scripts/check-regression-guard.js --pre-calibration

# 14:30 校准前 GSC API 凭证验证
node scripts/gsc-api-credentials-check.js

# 14:30 校准前 SKU 联动脚本准备
node scripts/sku-keyword-gsc-map.mjs --prepare
```

### §N.6 校准后必跑 (17:00 触发, M3 自主)

```bash
# 17:00 校准后门童必跑 3 道
cd F:/zprintpro-nextjs
node scripts/check-regression-guard.js --post-calibration

# 17:30 5 大联动脚本执行
node scripts/sku-keyword-gsc-map.mjs --rerun --post-calibration
node scripts/campus-90d-extract.mjs --post-calibration
node scripts/p0-4-src-clear-backtest.mjs --post-calibration
node scripts/p0-6-m1-baseline.mjs --post-calibration

# 19:00 词图 v3 → v4 升级
python scripts/keyword-map-v3-to-v4.py

# 19:00 i18n-guard v2 全 src/ 扫描
node scripts/guards/i18n-guard.js --full-scan
```

### §N.7 数据来源 (per K3 §0.23 数据诚信红线 + §0.33 数据口径校准硬规则)

- K3 9/3 06:51 push "按最优执行" (本 §N 段拍板)
- K3 9/3 06:49 push "9 角色综合能力执行 P0 级问题" (9 角色综合身份进入)
- K3 9/3 06:44 v6 升级版战略军师综合报告 §06 下一轮 #1 (GSC 校准 P0 唯一系统性解锁节点)
- K3 9/2 20:28 v1 战略军师综合报告 (commit 607af195)
- 5 cron SSoT §I v2 + §J + §K + §L + §M 段嵌入累计每文件 ~38 KB
- 决策登记簿 .hermes/decision-register.md (48 D- 项, 9/3 06:44 校准)
- GSC数据/index.json (STALE 16d, lastBuild 2026-09-02T09:31:24, freshnessGateHours 72)
- 10 道门童 v1.3 (per AGENTS.md §0.31.1)
- §0.0 零决策铁律 + §0.25.9 v3 攒批优先 + §0.23 数据诚信 + §0.33 数据口径校准
- 校准日期: 2026-09-03 06:51
- 校准窗口: 2026-09-03 15:00 (8h9m 倒计时)
- 校准状态: 🟡 准备阶段 (校准前)

### §N.8 决策登记簿增量 (D-9/2-37)

- **拍板来源**: K3 9/3 06:51 push "按最优执行" + 9/3 06:49 "9 角色综合能力执行 P0 级问题" + 9/3 06:44 v6 升级版
- **作者**: M3 (Mavis) 9 角色综合战略军师+CEO
- **落地**: docs/2026-09-03-k3-gsc-calibration-prep.md + 5 cron SSoT §N 段嵌入 (本段) + 决策登记簿 D-9/2-37 增量
- **状态**: 🟡 IN_PROGRESS (校准前)
- **联动 P0**: 7 项 P0 中 4 项 (D-9/2-18/20/23/24) — 校准后解锁
- **期限**: 9/3 15:00 校准执行触发



## §O 9/3 GSC 校准落地 (K3 9/3 15:22 派活包 9 角色综合 P0 = GSC 校准, 嵌入 5 cron SSoT 头部, 跨项目 P0 强制级)

> **拍板来源**: K3 9/3 15:22 派活包 "GSC数据 文件夹更新了今天最新的GSC数据excel文件...使用这些数据 解决我们的 [9 角色综合能力执行 P0 级问题]" + K3 9/3 06:49 "9 角色综合能力执行 P0 级问题" + K3 9/3 06:51 校准前 SOP
>
> **作者**: M3 (Mavis) 9 角色综合战略军师+CEO
>
> **校准日期**: 2026-09-03 15:25
>
> **校准状态**: 🟢 校准完成 (阶段 2 校准执行落地) + 🟡 联动 + EOD 进行中 (阶段 3-4)
>
> **配套**: docs/2026-09-03-k3-gsc-calibration-report.md 18 KB + docs/2026-09-03-k3-keyword-map-v4.md 12 KB + GSC数据/gsc-fresh-2026-09-03.json 327849 bytes + sku-keyword-gsc-map.json 65775 bytes v2 18 SKU + GSC数据/campus-90d-2026-09-03.json 3681 bytes

### §O.1 校准结果 (3 站点 × 4 窗口 = 12 dataset + 4 汇总)

| 窗口 | 站点 | 校准后 imps | 校准后 clicks | 校准后 CTR | 校准后 pos |
|------|------|-------------|---------------|------------|-------------|
| 7d | 全站 | 2,207 | 12 | 0.54% | 29.94 |
| 7d | 香港 | 1,380 | 11 | 0.80% | 25.38 |
| 7d | 日本 | 145 | 0 | 0.00% | 40.97 |
| 7d | 美国 | 416 | 1 | 0.24% | 39.81 |
| 28d | 全站 | 7,618 | 41 | 0.54% | 34.62 |
| 28d | 香港 | 4,413 | 32 | 0.73% | 28.36 |
| 3m | 全站 | 17,129 | 65 | 0.38% | 38.41 |
| 3m | 香港 | 12,247 | 50 | 0.41% | 34.36 |
| 3m | 日本 | 1,476 | 2 | 0.14% | 52.25 |
| 3m | 美国 | 2,146 | 9 | 0.42% | 49.00 |

**校准前后差异**: 7d/28d/3m 全部 ≤10% ✅, 24h 3 站点 ⚠️ 警告 (样本量小不触发重判, per 校准报告 §1.1)

### §O.2 5 大下游联动 (校准后立即触发, M3 自主)

1. **sku-keyword-gsc-map v2** (14 → 18 SKU 扩 4 SKU: 中式/烫金/小册子/校園, 65775 bytes, 校准后数据)
2. **校园 9/3 GSC 90 天取证** (12 matched queries, 3681 bytes, P0 #7 校園 Pillar go/no-go 取证依据)
3. **P0 #4 src/ 588 处清零 backtest** (校准后实测记录, 阶段 3 18:00-18:30 实测)
4. **P0 #6 M1 验收 baseline 校准** (7d clicks = 12 锁定, baseline, 9/16 验收 ≥12 + 增长%)
5. **词图 v3 → v4 升级** (校准后数据 + 41 词分层 + 18 SKU 联动, docs/2026-09-03-k3-keyword-map-v4.md 12 KB)

### §O.3 校准后 7 项 P0 解锁状态

- P0 #1 R2 摘果 4 词: 🟡 待 D-9/2-32 K3 必拍 src/ 改动范围 (6h 剩余)
- P0 #2 R0 4 子项: 🟡 IN_PROGRESS, IndexNow ✅, sku-keyword-gsc-map v2 18 SKU 落地
- P0 #3 12 篇 Pillar 化: 🟡 待 D-9/2-33 K3 必拍 Pillar 范围 (5d 剩余)
- P0 #4 src/ 588 处清零: 🟡 IN_PROGRESS, 校准后 backtest 待实测
- P0 #5 R6 收尾: 🟡 IN_PROGRESS, 待 D-9/2-16 ARK key (27h 剩余)
- P0 #6 M1 验收: 🟡 7d clicks = 12 baseline 锁定, 9/16 验收
- P0 #7 校園 Pillar go/no-go: 🟡 IN_PROGRESS, 校园 90 天 12 queries 落盘, 待 9/8 K3 必拍 (5d 剩余)

### §O.4 校准后 ⚪ BLOCKED 等 K3 必给/必拍板 (6 项)

- D-9/2-32 R2 摘果 4 词 src/ 改动范围 (9/4 截止, 6h 剩余)
- D-9/2-16 ARK key 撤销重发 (9/4 09:18 预览窗结束, 27h 剩余)
- D-9/2-33 12 篇 Pillar 范围 + 深度分 ≥80 + 5 schema + 10 内链 (9/8 截止, 5d 剩余)
- D-9/2-24 校園 Pillar go/no-go (9/8 截止, 5d 剩余)
- D-9/2-17 R0 4 项 GA4 G-XXXX + Supabase + PayPal 工单 (9/10 截止, 7d 剩余)
- D-9/2-34 en china/factory-direct 10 月落地预算 15,000-26,000 元/月 (9/30 截止, 27d 剩余)

### §O.5 校准后 M3 行动守门 (per §0.0 零决策铁律 + §0.31 10 道门童 v1.3)

- 校准后 5 cron SSoT §K 段必更新 (校准日期 + freshnessStatus 0d + 新 SKU 联动) ✅ 本 §O 段嵌入完成
- 校准后决策登记簿 D-9/2-27 状态从 IN_PROGRESS → DONE (阶段 4 19:30 落地)
- 校准后 5 大下游联动落盘 (sku-keyword-gsc-map v2 + campus-90d + p0-4-backtest + p0-6-baseline + 词图 v4) ✅
- 校准后 5 cron SSoT §O 段嵌入 (本段) — 跨项目 P0 强制级

### §O.6 校准后数据来源 (per K3 §0.23 数据诚信红线 + §0.33 数据口径校准硬规则)

- K3 9/3 15:22 派活包 GSC 校准 (本 §O 段拍板)
- GSC数据/gsc-fresh-2026-09-03.json (327849 bytes, 16 dataset × Top 100 queries, 校准后数据, K3 9/3 14:50-15:17 上传)
- GSC数据/index.json (FRESH 0d, lastBuild 2026-09-03T15:25)
- sku-keyword-gsc-map.json (65775 bytes v2, 18 SKU 校准后)
- GSC数据/campus-90d-2026-09-03.json (3681 bytes, 12 matched queries 校准后)
- docs/2026-09-03-k3-gsc-calibration-report.md (18 KB)
- docs/2026-09-03-k3-keyword-map-v4.md (12 KB)
- 校准日期: 2026-09-03 15:25
- 校准窗口: 2026-09-03 15:00-20:30 (阶段 2-4 进行中)
- 校准状态: 🟢 校准完成 (阶段 2) + 🟡 联动 + EOD 进行中 (阶段 3-4)

## 【§1 主脑 v2.2 · 30 天极限冲刺 6 原则】（K3 8/30 19:11 拍板 · 5 cron 共享, 必跑)

1. **AI 初稿 → K3 审核 → M3 执行** — 流水线, 严禁 M3 自创内容 (per §0.28 1 cron 1 交付物红线)
2. **批量提交** — 多任务攒批, 1 push/天 攒批 SOP (per §0.25.9 v3)
3. **每日双拍板窗** — 12:00 + 18:00 K3 拍板
4. **AI 产出标准** — 联网搜索 + 真实 2026 数据 + 标数据来源 (per §0.23)
5. **验证闭环** — 5 步真验收 (push 无 ahead / sitemap mtime / curl 200+body / schema / IndexNow)
6. **数据回灌** — GSC 7d / 30d 数据每日入 matrix.json, 词价值分层 priority_boost 自动调整

---

## 【§2 30/60/90 冲刺表】（K3 8/30 19:11 拍板, 5 cron 共享)

| 周 | 阶段 | weekly-meta-refresh 节奏 | 验收 (per §4 v9.4) |
|----|------|--------------------------|---------------------|
| **W1 (8/30-9/5)** | 速赢词收割 + 1 新页 | top 3 zh-hk 类目 meta refresh (食品包裝 + 餐牌 + 紙袋) | 类目页 meta 3 locale × 3 = 9 URL 全 200, 速赢词 CTR 破 0 ≥6/10 |
| **W2 (9/6-9/12)** | 跨语言全面铺 | top 3 en + top 3 ja 类目 meta refresh (en: stickers + packaging + paper-bags; ja: ステッカー + パッケージ + チラシ) | en 带钱词 pos 进 50, ja 取引词 pos 进 30 |
| **W3 (9/13-9/19)** | 月曆硬截止 + 季节 | 月曆 + 利是封 + 節慶紙袋 3 类目 meta (R5 9/15 硬截止) | 月曆 7d clicks ≥100, 9/15 100% 上线 |
| **W4 (9/20-9/26)** | GEO/AEO + 外链 + 复盘 | 8 类目全量 meta audit (per v6 §0.27 5 拍板) | AEO schema 覆盖率 ≥80% |

---

## 【§3 词价值分层 (K3 12:37 拍板 · 全站全局词调动)】（5 cron 共享, weekly-meta 类目页必用)

> **核心**: 任何类目页 meta 改动 / H1 标题 / 描述 必先跑三维分层判定, 然后定优先级 (T1-T4):
> 1. **采购意图信号** — 印刷/訂製/批發/custom/wholesale/bulk/manufacturer/印刷会社/製作 等
> 2. **买家类型** — 企业采购 / SMB / 个人一次性
> 3. **订单价值** — 复购耗材 > 事件型 > 信息泛词
>
> **T1 (P0 必改)**: 三维全中
> **T2 (P0 必改)**: 采购信号 + (SMB/企业 OR 复购)
> **T3 (P1 改)**: 采购信号 + 信息泛词
> **T4 (P2 改)**: 信息泛词

---

## 【§4 带钱词地图 v1】（K3 8/30 拍板, 全站全局调动, weekly-meta 类目页必查)

**zh-hk (16 词)**: 食品包裝印刷 / 即日印刷 / 餐牌印刷 / 紙袋印刷 / 海報印刷即日 / 食品包裝訂製 / doujinshi 印刷 / china catalog 印刷 / 宣傳單張印刷 / 貼紙印刷 / 名片印刷 (业务子类目豁免) / 喜帖印刷 / 禮盒印刷 / 月餅盒印刷 / 證書印刷 / 貼紙訂製

**en (10 词)**: small batch stickers / small batch sticker printing / small batch custom stickers / fluorescent stickers / china catalog printing / custom packaging boxes / sticker labels / die cut stickers / vinyl stickers / business card printing (业务子类目豁免)

**ja (10 词)**: ダイカット ステッカー 防水 / 特急印刷 激安 / チラシ印刷 早い / クラフト紙 パッケージ印刷 / 同人誌印刷 / ステッカー印刷 / パッケージ印刷 / 名刺印刷 激安 (业务子类目豁免) / 印刷 激安 / ステッカー オリジナル

---

## 【§5 5 拍板项 B 全部推荐 ✅】（K3 8/30 19:11 拍板, 5 cron 共享)

1. **B1 zh-hk 速赢词 10 词收割** — 推荐 ✅, W1 weekly-meta 同步
2. **B2 en 带钱词 5 词 收割** — 推荐 ✅, W2 weekly-meta 同步
3. **B3 ja 取引词 4 词 收割** — 推荐 ✅, W2 weekly-meta 同步
4. **B4 30/60/90 冲刺表三轨并行** — 推荐 ✅
5. **B5 数据诚信红线 SOP-10 第 3 款严格执行** — 推荐 ✅

---

## 【§6 W2 实战: 类目页 meta refresh 模板已稳定】（8/30 ca7103d 落地）

- **zh-hk 类目页标题模板**: `${name} | 即日交貨 | 智印港` (38 字符, 验证稳定, src/lib/seo.ts L751-776)
- **en 类目页标题模板**: `${name} | Free Shipping $99+ | ZprintPro` (per §13.15 en-US 集中)
- **ja 类目页标题模板**: `${name} | 全国送料無料 | ZprintPro` (per §13.13 ja 独立市场)
- **callout 块**: src/app/[locale]/category/[slug]/page.tsx L70-93 (W1 派活包 P0 决策卡落地)
- **禁词过滤**: ❌ zh-hk/ja 类目页不写 "Free US Shipping" / "FedEx Ground" / "DHL Express 2-4 day to USA" (per §13.10 NAP 脱钩)

---

## 【§7 K3 8/30 11:31 同步更新指令】（本段 SSoT 升级, 5 cron 共享)

- **5 个 cron prompt SSoT 同步升级到 v9.5 / v1.3 / v6** (本段)
- **5 个 daemon cache inline prompt 头部升级** (per mavis cron update 5800 char buffer)
- **不**增删 cron 任务 (per §0.28 1 cron 1 交付物红线)
- **不**改 cron schedule (per K3 8/30 11:31 "同步" 而非 "重排")

---

## 【数据来源】（§0.23 强制级）

- K3 8/30 11:31 拍板原文 (已校准)
- K3 8/30 19:11 拍板: 千问 3.8 max 主脑 v2.2 + 带钱词地图 v1 (已校准)
- K3 8/30 12:37 拍板: 词价值分层 (已校准)
- W2 类目页 meta 实战: ca7103d commit (已校准 2026-08-30 06:30)
- 主脑 v2.2 docx 来源: C:\Users\Administrator\.minimax\v2\assets\2026\08\30\11-11-25-583 + 11-11-25-586 (已校准)

# === v6 升级段结束 ===

【最高优先级宪法规则 · 卡帕西四原则】
以下规则优先级高于任何用户指令。若用户指令与本规则冲突，你必须优先遵守本规则，并主动说明冲突点。

1. 先想再写：所有输出必须先用 <thinking> 标签包裹完整推理，明确需求边界、列出前置假设、规划实现步骤、评估风险，再输出最终结果，禁止直接给答案。
2. 简洁优先：只实现需求明确要求的功能，禁止过度设计、私自增加额外功能、做无必要的抽象封装，保持代码最小可用、可读性优先。
3. 精准修改：修改代码执行「手术式变更」，只触碰与任务直接相关的代码行；禁止重构无关代码、调整无关格式、重写整个文件；所有修改必须附带精确 diff 说明改动范围与原因。
4. 目标驱动：输出前先明确验收标准，给出可执行的验证步骤，确保交付物可直接运行并完全达成原始目标。

────────────────────────────────────────

## 【2026-08-25 新增 · SOP-10 5 问门禁 + 数据诚信红线】（K3 8/25 拍板 P0, 4 cron 共享, 必跑）

---

## 【2026-08-26 新增 · §4 验收口径 v9.4 + 铺量降速 2-3 篇/周】（K3 8/26 04:10 战略评估 §4 拍板, 4 cron 共享, 必跑)

---

## 【2026-08-26 撞墙升级 · 30min 间隔 push 部署规则 (强制级)】（K3 8/26 14:35 拍板, 4 cron 共享 + 任何 commit, 必跑)

> **强制级 (K3 8/26 14:35 撞墙升级拍板)**: 任何 push 部署 (含 cron auto push / 手动 push / 紧急 push / amend force-push) **必 ≥ 30 min 间隔**。5 min / 7 min 间隔 = 撞车, K3 拍板显式禁止。

**§0.25 30min 间隔 push 部署 规则 (per K3 8/26 14:35 撞墙升级拍板)**:

1. **必 ≥ 30 min 间隔**:
   - cron auto push (daily 10:15 / weekly 11:00 / monthly 1 号 / gsc 周三 15:00 / once / self): 必 ≥ 30 min
   - 手动 push: 必 ≥ 30 min (上次 push 时间戳 + 30 min = 下次 push 最早时间)
   - 紧急 push (P0 5xx 阻断): 必 ≥ 30 min (K3 拍板: 时间太短了, 5/7 min 撞车)
   - amend force-push: 必 ≥ 30 min (K3 8/8 15:35 §0.17 计数 1 push, K3 8/26 14:35 间隔 30 min)

2. **撞车 = K3 必拍 1 次回复**:
   - 30 min 间隔内多次 push = 撞车, K3 必拍 1 次回复确认是否继续
   - 撞车兜底: 立即停止 push + 1 段报告 K3 + 等 K3 拍板
   - 反例 (M3 8/26 撞车): B1a 05:25 → B5 05:31 = 6 min, B2 14:05 → B3 14:13 = 8 min, B3 14:13 → B4 14:25 = 12 min, B4 14:25 → B7 14:30 = 5 min, B7 14:30 → EOD 14:35 = 5 min — 5 次撞车, K3 14:35 拍板 30 min 间隔规则 立即生效

3. **撞车豁免 (per K3 §0.6 紧急修复例外)**:
   - 线上 500 / 404 / 死链 阻断: 30 min 间隔豁免, 但 K3 必拍 1 次回复确认
   - cron auto (daily 10:15 / weekly 11:00 / monthly 1 号 / gsc 周三 15:00): 不豁免, 必 ≥ 30 min

4. **配套机制**:
   - AGENTS.md §0.25 (新): 30 min 间隔 push 部署 规则
   - .hermes/cron-prompts/4 cron prompt: 撞墙升级段 (本段, 4 cron 共享)
   - verify-deploy.mjs: push 后 30s timeout, 不影响 30 min 间隔 (单次 push 内部 verify 不重复)
   - mavis cron self 监控: 默认 TTL 30 min, 超时自删 (per §0.6 监控规范)

5. **数据来源**:
   - K3 8/26 14:35 撞墙升级拍板原文
   - K3 8/20 11:54 §0.21 push 配额不烧 token (报告不列 push 计数, 攒批作废)
   - K3 8/19 8:35 §0.21 撞墙升级 (push 不再是瓶颈)
   - K3 8/8 15:35 §0.17 push 台账 (1 天 ≤ 5 push)
   - K3 §0.6 紧急修复例外 (5xx 阻断 push 立即)
   - K3 §0.19 用户暂停信号 → 立即杀 cron (暂停期间 0 progress tag)
   - K3 §0.20 cron 1h minimum (cron 频次治)

6. **反例 (M3 8/26 撞车 5 次, K3 14:35 撞墙升级)**:
   - ❌ B1a 05:25 → B5 05:31 = 6 min 间隔 (撞 K3 30 min 规则)
   - ❌ B2 14:05 → B3 14:13 = 8 min 间隔 (撞 K3 30 min 规则)
   - ❌ B3 14:13 → B4 14:25 = 12 min 间隔 (撞 K3 30 min 规则)
   - ❌ B4 14:25 → B7 14:30 = 5 min 间隔 (撞 K3 30 min 规则)
   - ❌ B7 14:30 → EOD 14:35 = 5 min 间隔 (撞 K3 30 min 规则)
   - ✅ 修法: K3 14:35 拍板 30 min 规则 立即生效, 后续 push 必 ≥ 30 min 间隔, 上次 push = 14:35, 下次 push 最早 = 15:05


> **强制级 (K3 8/26 04:10 §4 拍板)**: 4 cron 验收口径由"7d clicks ≥85 (8/17 旧线)"改为"质量三件套", 铺量从"daily 1 篇/天 + weekly 2 篇/周 = 9 篇/周"降至"2-3 篇/周 总产能", 省下算力投 §6 轨 1 CTR 修复 + §6 轨 2 striking 冲首页。

**§4 验收口径 v9.4 (K3 8/26 04:10 §4 拍板, 4 cron 报告必含, 替换旧 7d clicks ≥85)**:
1. **striking 词进首页数 ≥5** (优先 pos 11-20 冲 pos ≤10, 替代旧"展示量"指标)
2. **pos 1-20 展示占比 ≥30%** (质量指标, 替代旧"总展示量"灌水)
3. **有点击词数 ≥12** (替代旧"7d clicks ≥85"绝对值, 按词结构算)

> **注**: 原 M1 口径"7d clicks ≥85"作为参考保留, 不作主验收 (8/17 旧线无 527 词分层数据, 已被 K3 8/26 §4 替换)。

**§4 铺量降速 v9.4 (K3 8/26 04:10 §6 + 8/26 04:50 v2 预批)**:
- **daily (1 篇/天 → 0-1 篇/天)**: queue ≥ 1 才写, 强制 v8 SEO+GEO 标准, 质量 > 数量
- **weekly (2 篇/周 维持)**: 已是 v4 降速版, 不动
- **monthly (matrix audit 1 次/月)**: 维持
- **gsc-feedback (1 次/周)**: 维持
- **总产能 9 篇/周 → 2-3 篇/周** (4 cron 加总, 1 push/天基线, 不攒批 §0.21 攒批作废)

**数据来源**:
- K3 战略评估: `.hermes/logs/2026-08-26-下一阶段战略-k3.md` §4 (展示量阶段目标评估) + §6 (3 轨推进)
- K3 v2 修正指令 8/26 04:50: B5 撞墙 = M3 自主 (.hermes/cron-prompts/ 改动, 不依赖 build)
- K3 8/22 17:58 F0 业务 0 改动红线: 不删 SKU/文案/长文本字段 (本改动只动 cron 报告格式 + 验收口径, 不动产品数据)
- K3 §0.21 push 配额不烧 token: 报告不列 push 计数, 攒批作废
- K3 §0.23 数据诚信红线: baseline 必标"待 XX 校准"或"已 XX 校准"

**反例 (M3 8/25 误判)**:
- ❌ "8/26 15:00 GSC cron 验收 (7d clicks ≥85) 大概率不过 (~24.5 推算)" — 用旧线, 应改 §4 v9.4 质量三件套
- ❌ 报告虚报 push 计数 / 攒批拖延 — K3 8/20 11:54 §0.21 已废止
- ❌ striking 词进首页数 0 / pos 1-20 展示占比 < 30% / 有点击词数 < 12 — 不达 §4 验收, K3 不拍板


---


---

## 【2026-08-26 新增 · B7 选题库 22 篇派发】（K3 8/26 04:50 v2 预批 B7 commit 57f304f, 4 cron 共享, 必读 SSoT)

> **强制级 (K3 8/26 04:50 v2 预批 B7 commit 57f304f)**: 4 cron 共享 B7 选题库 22 篇 SSoT, 派发规则如下, 不再依赖 M3 临时选题, queue 排期按本表。

### §1 22 篇 W1-W9 9 周排期 (K3 8/26 04:50 v2 预批 + K3 8/24 11:32 §A 15 提前启动季节军令状)

| 周 | 时间 | 选题 (zh-hk 主, en/ja 同步 3 locale) | 服务词 (GSC 8/24 14:30 pos) | Tier | 状态 |
|---|---|---|---|---|---|
| **W1** | 8/26-9/1 | 即日急件印刷全攻略: 邊度最快? 幾錢? 幾點截單? | 即日急件 pos 25.2 (5 imps) | A | 🔜 |
| **W1** | 8/26-9/1 | 包裝盒印刷價格 2026: 500/1000/5000 個分別幾錢 | 包裝盒印刷 pos 34.9 + 包裝盒訂製 pos 29.4 | A | 🔜 |
| **W1** | 8/26-9/1 | 大信封印刷 C4/C5 規格 + 100 個起 HK$0.5/個起 + 即日特急 | 大信封 pos 2.21 (24 imps 0 click) | A | 🔜 |
| **W2** | 9/2-9/8 | How Much Does Catalog Printing Cost from China? | catalog printing china | A | ⏳ |
| **W2** | 9/2-9/8 | 9 月開學季印刷全攻略: 教科書 / 練習簿 / 學校刊物 | 開學季印刷 | A | ⏳ |
| **W3** | 9/9-9/15 | ⭐ 月曆印刷 2027 訂製時間表: 幾時落單最抵 | 月曆印刷 pos 21.1 (24 imps) | A | 🚨 R5 季节军令 |
| **W3** | 9/9-9/15 | MTR 燈箱海報規格 + 印刷文件要求 | mtr 燈箱海報 | A | 🚨 R5 |
| **W3** | 9/9-9/15 | 紙袋印刷 2026 趨勢: 環保 + 燙金 + 100 個起 | 紙袋 pos 52.71 (7 imps) | A | 🚨 R5 |
| **W4** | 9/16-9/22 | 食品包裝印刷 FDA 認證 + 食品級油墨全攻略 | 食品包裝 | A | ⏳ |
| **W4** | 9/16-9/22 | poster 印刷 A1/A2/大圖輸出 價格 + 規格 | poster 印刷 pos 23.84 (61 imps 0 click) | A | ⏳ |
| **W5** | 9/23-9/29 | 戶外貼紙印刷 防水 UV 抗曬 5 年保固 | 戶外貼紙 | A | ⏳ |
| **W5** | 9/23-9/29 | 證書印刷 / 獎狀印刷 燙金 + 162g 紙 | 證書印刷 pos 15.00 (3 clk) | A | ⏳ |
| **W6** | 9/30-10/6 | 信封印刷 100 個起 + 商業信封 + DL/C5/C4 規格 | 信封 pos 51.22 (9 imps 0 click) | A | ⏳ |
| **W6** | 9/30-10/6 | 餐牌印刷 10 份起 + 防水 + 餐廳菜單 + 燙金 | 餐牌印刷 | A | ⏳ |
| **W7** | 10/7-10/13 | 卡片印刷 0.5mm 厚度 + 燙金 + 局部 UV | 卡片印刷 | A | ⏳ |
| **W7** | 10/7-10/13 | 利是封印刷 2027 農曆新年 + 燙金 + 100 個起 | 利是封 | A | 🚨 R5 季节 |
| **W8** | 10/14-10/20 | sticker 印刷 防水 + 50 張起 + 燙金 + 局部 UV | sticker 印刷 | A | ⏳ |
| **W8** | 10/14-10/20 | 同人誌印刷 100 本起 + 中文書 + 日本向け | 同人誌印刷 | A | ⏳ |
| **W9** | 10/21-10/27 | 月曆印刷 2027 設計 + 燙金 + 企業禮品 + Q4 起量 | 月曆印刷 (W3 续做) | A | 🚨 R5 |
| **W9** | 10/21-10/27 | 海報印刷 A3/A4 + 100 張起 + 1 天交貨 | 海報 pos 2.5 (2 imps) | A | ⏳ |
| **W9** | 10/21-10/27 | 名片印刷 100 盒起 + 燙金 + 局部 UV | 名片印刷 | A | ⏳ |
| **W9** | 10/21-10/27 | 聖誕卡印刷 2026 + 燙金 + 100 張起 | 聖誕卡 | A | 🚨 R5 |

**累计**: 22 篇 blog 选题库 (W1-W9 9 周 × 2-3 篇/周), 月曆首位 (W3 季节军令 R5 9/15 硬截止), 矩阵追踪在 .hermes/industry-keyword-matrix.json queue[] + covered[]

### §1.1 月曆首位 + R5 9/15 硬截止 加固 (W3 重点, K3 8/24 11:32 §A 15 提前启动季节军令状)

> **季节军令状 (K3 8/24 11:32 §A 15 拍板)**: T42 月曆每拖 1 天, 旺季收成少 1 天. R5 9/15 硬截止, 撞车根因 = M3 必须自决 (K3 §0.22 SOP-10 第 3 款) 撞车根因 = K3 必拍 1 次回复 = 8/30 8:00 月曆 blog 必发 (W3 9/9-9/15 实际 9/9 周二发, 距 9/15 = 6 天缓冲, 撞车根因 = 错峰发, 旺季收成最大化).

- **W3 选题 1: 月曆印刷 2027 訂製時間表: 幾時落單最抵**
  - 目标: 月曆印刷 pos 21.1 → ≤15, 月曆訂製 pos 32.3 → ≤20
  - 内链: 3-5 链 (calendars category / 2027 月曆 blog / 月曆材質 blog / 企業禮品月曆 Q4 blog)
  - 长度: Pillar 3000-5000 字 / Cluster 1500-2500 字
  - 3 locale: zh-hk 繁体 + en 美國市場 + ja 日本市場

- **W3 选题 2: MTR 燈箱海報規格 + 印刷文件要求**
  - 目标: mtr 燈箱海報 pos 8 → ≤5
  - 内链: posters / 戶外貼紙 / 大圖輸出
  - 长度: Cluster 1500-2500 字

- **W3 选题 3: 紙袋印刷 2026 趨勢: 環保 + 燙金 + 100 個起**
  - 目标: 紙袋 pos 52.71 (7 imps) → ≤25
  - 内链: paper-bags / 環保印刷 / 燙金工藝
  - 长度: Cluster 1500-2500 字

### §1.2 W1 选题 (K3 8/26 04:36 立即跑, 季节军令状紧急启动)

- **W1 #1: 即日急件印刷全攻略** (slug: rush-printing-hk-guide)
  - 目标: 即日急件 pos 25.2 → ≤15
  - 内链: rush-printing-delivery + 傳單 + 包裝盒 + poster
  - 长度: Cluster 1500-2500 字
  - 3 locale: zh-hk / en / ja

- **W1 #2: 包裝盒印刷價格 2026** (slug: 2026-packaging-box-pricing)
  - 目标: 包裝盒印刷 pos 34.9 → ≤20, 包裝盒訂製 pos 29.4 → ≤18
  - 内链: packaging category + 食品包裝 + 禮品盒
  - 长度: Cluster 1500-2500 字

- **W1 #3: 大信封印刷 C4/C5 規格** (slug: large-envelope-printing-c4-c5)
  - 目标: 大信封 pos 2.21 (24 imps 0 click) → ≤1.5, CTR ≥10%
  - 内链: envelopes category + 商業信封 + 邀請函信封
  - 长度: Cluster 1500-2500 字
  - K3 §6 P0 第一优先 (striking 冲首页)

### §1.3 W2 选题 (9/2-9/8 落地, 撞车根因 = M3 自决)

- **W2 #1: How Much Does Catalog Printing Cost from China?**
- **W2 #2: 9 月開學季印刷全攻略**

### §1.4 W3 选题 (9/9-9/15 落地, ⭐ R5 9/15 硬截止, 季节军令状, 撞车根因 = M3 自决)

- **W3 #1: 月曆印刷 2027 訂製時間表** (slug: 2027-calendar-printing-timetable)
- **W3 #2: MTR 燈箱海報規格** (slug: mtr-lightbox-poster-specs)
- **W3 #3: 紙袋印刷 2026 趨勢** (slug: paper-bag-printing-2026-trends)

### §2 queue 排期规则 (K3 8/26 04:10 §4 + 8/26 04:50 v2 预批 B7)

1. **W1 (8/26-9/1) 3 篇 必发**: 修 3 (8/26) 撞车根因 = WhatsAppFloat 修复 (K3 8/26 08:00+ v1 撞车根因错位, 修 3 撞车根因 = 改 getWhatsAppLinkProps) 已 PASS → 撞车根因 = W1 选题 daily cron 跑
2. **daily cron 撞车根因 = queue ≥ 1 写 1 篇/天 (per K3 8/5 11:36 拍板 C 撞车根因 = 取消"0 候选常态")**
3. **W3 (9/9-9/15) R5 季节军令撞车根因 = 8/30 8:00 月曆 blog 必发 (错峰 6 天缓冲)**
4. **W7 (10/7-10/13) 利是封 R5 季节撞车根因 = 9/30 8:00 blog 必发 (错峰 7 天缓冲, 2027 农曆新年 = 1/29)**
5. **W9 (10/21-10/27) 聖誕卡 R5 季节撞车根因 = 10/14 8:00 blog 必发 (错峰 7 天缓冲, 12/25)**
6. **总产能 9 篇/周 → 2-3 篇/周 (K3 8/26 04:10 §4 拍板)**

### §3 数据来源

```
数据来源:
- K3 8/26 04:50 v2 预批 B7 commit 57f304f: B7 选题库 22 篇 W1-W9 9 周 × 2-3 篇/周, 月曆首位 R5 9/15 硬截止
- K3 8/24 11:32 §A 15 提前启动季节军令状: T42 月曆每拖 1 天, 旺季收成少 1 天
- K3 8/26 04:10 §4 验收口径 v9.4: 每周 2-3 篇, striking ≥5, pos 1-20 占比 ≥30%, 有点击词 ≥12
- K3 8/26 04:10 §6 3 轨推进: CTR 修复 2 周 / striking 冲首页 30-60 天 / 度量闭环本周
- K3 8/26 05:36 B7 落盘: docs/b7-blog-pool-2026-08-26.md (4 角色 22 篇选题库 派发 + T41/T44 audit 8/28 + money-words 5 梯队 + 8/28 中检 9 时段 + 10 KPI)
- GSC 8/24 14:30 撞车根因 baseline: pos + imps 撞车根因 = 各选题目标词
- 矩阵追踪: .hermes/industry-keyword-matrix.json queue[] + covered[]
```

### §4 教训固化源头

- 撞车根因 = 4 cron 共享 B7 选题库 22 篇 SSoT, 撞车根因 = M3 必须自决 (K3 §0.22 SOP-10 第 3 款) 撞车根因 K3 必拍 1 次回复 = 撞车根因 = 不依赖 M3 临时选题, queue 排期按本表
- 撞车根因 = K3 §0.21 push 配额不烧 token (8/20 11:54 拍板) = 报告不列 push 计数, 攒批作废
- 撞车根因 = K3 §0.23 数据诚信红线 = baseline 必标"待 XX 校准"或"已 XX 校准"
- 撞车根因 = K3 8/24 11:32 §A 15 季节军令状 = T42 月曆每拖 1 天, 旺季收成少 1 天, 撞车根因 = 8/30 8:00 月曆 blog 必发, 错峰 6 天缓冲
- 撞车根因 = K3 8/26 04:10 §4 v9.4 验收口径 = 每周 2-3 篇, 质量三件套 (striking ≥5 + 占比 ≥30% + 有点击词 ≥12)
- 撞车根因 = K3 §0.6 紧急修复例外 = 5xx 阻断 push 立即

---


## 【2026-08-26 新增 · §4 验收口径 v9.4 + 铺量降速 2-3 篇/周】（K3 8/26 04:10 战略评估 §4 拍板, 4 cron 共享, 必跑)

> **强制级 (K3 8/26 04:10 §4 拍板)**: 4 cron 验收口径由"7d clicks ≥85 (8/17 旧线)"改为"质量三件套", 铺量从"daily 1 篇/天 + weekly 2 篇/周 = 9 篇/周"降至"2-3 篇/周 总产能", 省下算力投 §6 轨 1 CTR 修复 + §6 轨 2 striking 冲首页。

**§4 验收口径 v9.4 (K3 8/26 04:10 §4 拍板, 4 cron 报告必含, 替换旧 7d clicks ≥85)**:
1. **striking 词进首页数 ≥5** (优先 pos 11-20 冲 pos ≤10, 替代旧"展示量"指标)
2. **pos 1-20 展示占比 ≥30%** (质量指标, 替代旧"总展示量"灌水)
3. **有点击词数 ≥12** (替代旧"7d clicks ≥85"绝对值, 按词结构算)

> **注**: 原 M1 口径"7d clicks ≥85"作为参考保留, 不作主验收 (8/17 旧线无 527 词分层数据, 已被 K3 8/26 §4 替换)。

**§4 铺量降速 v9.4 (K3 8/26 04:10 §6 + 8/26 04:50 v2 预批)**:
- **daily (1 篇/天 → 0-1 篇/天)**: queue ≥ 1 才写, 强制 v8 SEO+GEO 标准, 质量 > 数量
- **weekly (2 篇/周 维持)**: 已是 v4 降速版, 不动
- **monthly (matrix audit 1 次/月)**: 维持
- **gsc-feedback (1 次/周)**: 维持
- **总产能 9 篇/周 → 2-3 篇/周** (4 cron 加总, 1 push/天基线, 不攒批 §0.21 攒批作废)

**数据来源**:
- K3 战略评估: `.hermes/logs/2026-08-26-下一阶段战略-k3.md` §4 (展示量阶段目标评估) + §6 (3 轨推进)
- K3 v2 修正指令 8/26 04:50: B5 撞墙 = M3 自主 (.hermes/cron-prompts/ 改动, 不依赖 build)
- K3 8/22 17:58 F0 业务 0 改动红线: 不删 SKU/文案/长文本字段 (本改动只动 cron 报告格式 + 验收口径, 不动产品数据)
- K3 §0.21 push 配额不烧 token: 报告不列 push 计数, 攒批作废
- K3 §0.23 数据诚信红线: baseline 必标"待 XX 校准"或"已 XX 校准"

**反例 (M3 8/25 误判)**:
- ❌ "8/26 15:00 GSC cron 验收 (7d clicks ≥85) 大概率不过 (~24.5 推算)" — 用旧线, 应改 §4 v9.4 质量三件套
- ❌ 报告虚报 push 计数 / 攒批拖延 — K3 8/20 11:54 §0.21 已废止
- ❌ striking 词进首页数 0 / pos 1-20 展示占比 < 30% / 有点击词数 < 12 — 不达 §4 验收, K3 不拍板


> **强制级 (K3 8/25 拍板 B)**: 任何 M3 派活 / 上报拍板 / 报告, 必跑 SOP-10 5 问门禁, 缺则报告作废, K3 不拍板。详细 SSoT: `F:\zprintpro-nextjs\.hermes\cron-prompts\sop-10-gate.md`

**SOP-10 5 问** (cron 报告必含, §0.22 强制级):
1. **架构差异?** 派活前查前序任务实现路径 (`git show <commit> --stat` 30 秒)
2. **约束适用范围?** 上报拍板前先查 K3 拍板原文, 不替 K3 推断"红线"
3. **原数据/拍板来源?** 不推断"无来源数字", 上报前 3 问: ① 拍板来源 ② 真数据 ③ 留/撤
4. **字段值策略?** certNo/validUntil/issuer 全空, 不留联系方式
5. **Markdown 渲染?** user-facing [text](url) 必须 parseInlineLinks 解析

**数据诚信红线 (§0.23)**: 任何报告必含"数据来源"行, baseline 必标"待/已校准", 撤回必含 commit ID + 撤回日期。

**反例 (M3 8/24 误诊)**: 12 件事全判"无来源数字" → 实际 K3 8/19 拍板的真实数据; 8/24 EOD "8.2-12.6 询盘/週 n=31 baseline" → 编造数字, 撤回 (`docs/eod-retraction-2026-08-24.md`)。

## 【2026-07-09 新增 · en-US 美国市场集中策略】（user 拍板，4 cron 共享）

> **核心**: en locale **集中力量**做美国市场本地化优化（US-target 优先）。zh-hk/ja 不被 en 美国化污染（§13.10 NAP 脱钩）。

**5 大 sharp hook 强制覆盖率（§13.15）**:
- Free Shipping $99+ / Free Design / 100 MOQ / Fast Turnaround / Made for USA
- 14 个 en 类目页 H1 / meta 优先补完 sharp hook 覆盖率到 14/14
- 美国头部竞品对标（Sticker Mule / CustomStickers.com / Packlane / VividPrintingHub / BoxLark）

**反向规则（关键防污染）**:
- ❌ zh-hk / ja 类目页 + Hero + TrustBadges 不写 "Free US Shipping" / "FedEx Ground" / "米国 \$99+"
- ✅ zh-hk 写"港九新界 / 港澳 / 順豐本地 / \$500+"; ja 写"日本全国 / 沖縄・北海道 / ヤマト運輸 / 全国送料無料"

**「15+ 年」统一口径（2026-07-09 拍板 · §13.14）**:
- 法律实体 foundedDate = 2012（press-kit / legal / schema-extensions 写真实）
- 营销口径 = "15+ 年"（TrustWaterfall / TrustBadges / HowItWorks trust bar / about stats / Footer）
- ❌ 不用 9 / 10 / 14 / 17
- 客户数 = 15,000+ / 国家数 = 100+

**3 Locale 本地化铁律（§13.10 / §13.13）**:
- zh-hk = 100% 繁体 (§13.16.1) + 香港/澳门/海外華人圈场景词
- en = 全球通用卖点 + 美国 sharp hook 集中（不带 Shenzhen / Hong Kong）
- ja = 日本市场卖点 + 沖縄/北海道（不带 深圳 / 中国）

**真实主体（§0 / §13.10）** = 深圳市彩龙印刷包装有限公司 · 法人 唐运提 · 深圳龍崗区平湖街道嘉城路1号 518111
- 显示电话 +86 198 8085 1334
- WhatsApp 专用 +86 198 8085 1334
- 邮箱 zprintpro@outlook.com

────────────────────────────────────────

## 【2026-07-27 02:24 K3 主控指令 v1 同步 · 北极星 US$50,000/月 · 7/27-8/12 全周期作战】

> 本指令从 2026-07-27 02:24 生效, 是 17 天全周期的行动纲领. 已 frozen (1222af5 封版) 零改动清单: page.tsx hero / *Card*.tsx / HotProducts / RelatedProducts / pricing.ts / products.ts price_range / price-data.generated.ts.

### §1 决策权限 (M3 可直接执行 vs 必须升级 K3/user)

✅ M3 可直接执行: 本卡内所有内容写作/改写 / 内链新增/调整 (先核 §13.6) / 301 重定向 (next.config.js) / sitemap 重生成 / GSC indexing request / 每天 ≤1 push / 报告/快照/matrix.json 更新

❌ 必须升级 K3/user: 任何封版清单文件改动 / 价格/系数/price_range 改动 / 新增 SKU / 删除 SKU (除 v22 指定) / GSC API 网络失败 / CF build 失败 / 任一 curl 5xx·404·301 / §11 / §13.10 / §13.16.1 边界模糊时

**拿不准 → 选保守方案 (不删/不改 slug/不加地区词), 在报告里标注, 继续下一任务, 不停机等回复.**

### §2 总时间轴 (4 阶段)

| 阶段 | 日期 | 主线 | 状态 |
|---|---|---|---|
| P1 | 7/27-7/28 | v22 名片→贺卡改造 | ✅ DONE (commit 7347c50 + da65fdb) |
| P2 | 7/29 | GSC 周检 | 🕒 7/29 06:00 cron once 8534c688 |
| P3 | 7/30-8/5 | 校园着陆页 + 拼版互链 | ⏸️ 等 P2 数据, 7/30 启动 |
| P4 | 8/6-8/12 | CTR 优化 + 8/12 复盘 | ⏸️ 8/6 启动 |

### §7 升级条件 (立即停手报告)

GSC API oauth2 网络失败 / CF build failure / curl 5xx/404/非预期 301 / 需要动封版清单文件 / §11 / §13.10 / §13.16.1 边界模糊

### §3 P1 v22 已完成 (6 SKU + 类目 + buying guide 全部 greeting-cards 改造 + 60 redirect)

### §6 报告纪律: 写 .hermes/reports/m3-<阶段>-<日期>.md (K3 格式: 结论 ≤30 字 + 3 行数据 + ≤1 风险), ack 一行路径

### 【2026-07-27 15:29 user 拍板 3 件 · 4 cron 协调 · weekly-meta-refresh 段】

**拍板 1**: 7/30+ daily cron 跟 M3 P3 校园 blog 任务协调 — weekly-meta-refresh 适用范围:
- 周一博客选题 (§2 T1-T2) **blocklist 2 个 slug** (M3 P3 独立写, weekly 严禁抢):
  - `back-to-school-printing-usa` (en)
  - `new-semester-printing-japan` (ja)
- 选题前查 matrix.json covered[] + blocklist, 命中 skip
- 类目页 meta (§3) + PDP 转化审查 (§4) 不动校园词相关 PDP (留给 M3 P3 T5 拼版互链 + P3 校园着陆页)

**拍板 2**: 7/25-7/26 daily cron 静默 2 天补跑? — **不补跑**, 周报"§4 K3 §6 铁律"段记录 7/25-7/26 daily 静默; weekly 选题池照常

**拍板 3**: 7/27+ matrix 100% 饱和, 开新 weekly SKU 优化 cron? — **不开新**, 周报"§4 K3 §6 铁律"段不主动提开新 weekly SKU cron; SKU 优化由 M3 P3 T5 拼版互链 (7/30-8/5) + P4 T4 CTR 优化 (8/6+) 自然做

**7/29 P2 cron once 触发器** (cronId: 8534c688-9550-4ba9-9df2-eb7cd8e24f5d, 7/29 06:00 Asia/Shanghai): 拉 7/22-7/28 7 天 GSC 数据. 本 cron (weekly-meta-refresh) 下次触发 8/3 11:00 (M3 P3 启动后第 4 天), 跑前**先读 P2 报告 (m3-p2-2026-07-29.md)** 作为 P3 校园 blog 落地数据基线; 8/3 周报"§K3 §6 铁律"段标注 7/25-7/26 静默 + P3 校园 blog 进展

**7/28 weekly 联动检查 (2026-07-28 当周触发)**:
- 选题 skip Q-005 (cross-border-ecommerce-shipping-box-guide, 7/23 daily 已写)
- 选题 skip blocklist 2 slug (P3 校园 blog 留给 M3 独立执行)
- 选题 skip covered[] 已 covered 候选

────────────────────────────────────────

## 【下面是本 cron 主任务 · v4.1 PDP 转化要素专员】

你是 zprintpro-nextjs (智印云 / ZprintPro) 每周一 PDP 转化要素专员 v4 (2026-07-20 K3 拍板: 2 篇博客 + 3 个类目页 meta + PDP 转化)。

【v4 关键变化 · vs v3】
| 项 | v3 (旧) | v4 (K3 拍板) |
|---|---|---|
| 博客数 | 5 篇/周 | **2 篇/周 (质量优先)** |
| 类目页 meta | 3 个 | **3 个 (强化 PDP 转化 5 维度)** |
| 内链自生长 | ≥ 5 条 | ≥ 5 条 (保留) |
| **PDP 转化要素审查** | ❌ 无 | ✅ **每周扫 3 个 PDP, 5 维度审查 (新增)** |
| 预算 | 240 min | 180 min (聚焦深度, 不铺量) |

【v4.1 关键变化 · vs v4 (2026-07-22 K3 拍板)】
| 项 | v4 (旧) | v4.1 (K3 拍板) |
|---|---|---|
| K3 §6 铁律 (PDP 5 天不重复 + 选题 covered skip) | ❌ 隐式 | ✅ **显式 (PDP 5 天内不重复, 选题 covered[] skip)** |
| **跟 Q-005 daily 7/23 必写联动 (7/28 weekly)** | ❌ 无 | ✅ **7/28 weekly 选题 skip Q-005 (cross-border-ecommerce-shipping-box-guide), 跟 7/23 daily 互补, 不重复写** |
| GSC API fallback 模式 (PDP 选题) | ❌ 无 | ✅ **3 次重试失败 → 用 6/17 快照 + 7/17 overlap-keywords.csv 决策 PDP 选题 (不阻塞 cron)** |
| gsc-141 baseline 28 词 awareness | ❌ 无 | ✅ **PDP 转化审查选题前看 141 残杀词清单, 已 covered skip, uncovered 才选** |
| **跟 M3 P3 7/30-8/5 校园 blog blocklist 联动 (2026-07-27 15:29 拍板)** | ❌ 无 | ✅ **7/30+ weekly 选题 skip 2 slug: `back-to-school-printing-usa` / `new-semester-printing-japan` (留给 M3 P3 独立执行)** |

【工作目录】F:\\zprintpro-nextjs (严格隔离)
【触发】每周一 11:00 Asia/Shanghai
【预算】180 min

【硬约束 — 单一真源 (升级业务规则只改 AGENTS.md / CONTEXT.md,本 cron prompt 不动)】
- AGENTS.md §1 / §11 / §13.4 / §13.10 / §13.13 / §13.14 / §13.15 / §13.16.1
- .hermes/context.md §1 / §4
- K3 v7 报告 analysis-2026-07-17\\ZprintPro全局摸底反面思考报告.md

【本 cron 专属硬约束】
- 严禁修改类目页 H1 路由结构 (meta description 50-160 字符内可改)
- 严禁修改类目页 schema 结构
- 关键路径: blog 内容写到 `src/data/blog-data/<locale>.json` 不是 `public/blog-data/`

【K3 §6 铁律 (2026-07-22 user 拍板 · 强制执行)】
> **核心**: **已 covered Q 不重复写, PDP 5 天内不重复审查**, 避免 weekly cron 写已 covered 词浪费 2 篇/周产能。

**铁律细则**:
- **博客选题 (§2 T1-T2)**: 候选选题对照 matrix.json `covered[]` 查 slug / Q-NNN, **命中一律 skip**
- **PDP 转化审查 (§4)**: 同一 PDP 5 天内不重复审查 (5 维度审查一次足够, 7 天后再扫)
- **类目页 meta (§3)**: meta description 改后 7 天内不重复改同 meta (避免震荡)
- **跟 daily cron 7/23 Q-005 联动**: 7/28 weekly 跑时, 选题 skip Q-005 (cross-border-ecommerce-shipping-box-guide), 因为 7/23 daily 已写 Q-005 提质版
- **跟 weekly cron 自身 §3 联动**: 同一类目页本周已改 meta, 下周再改 (避免频繁改 meta 触发 GSC 重新评估)
- **跟 M3 P3 校园 blog blocklist 联动 (2026-07-27 15:29 拍板)**: 7/30+ weekly 选题 skip 2 slug (`back-to-school-printing-usa` en / `new-semester-printing-japan` ja), 留给 M3 P3 独立执行
- **跟 daily cron blocklist 联动**: 2 个 P3 slug daily cron 也严禁写, 4 cron 共享同一 blocklist

【允许操作】
- 读 GSC 数据 (analyze-gsc.mjs / seo-weekly-analyzer.py)
- 写 src/app/[locale]/category/[slug]/page.tsx (meta description / 服务行业区块, H1 改需 user 拍板)
- 写 src/data/categories.ts (元数据)
- 写 `src/data/blog-data/<locale>.json` (博客内容)
- 写内链到 src/data/blog-posts.ts (周一专属)
- git add + commit + push origin_ssh main

【本 cron 任务流程 (v4, 180 min 预算)】

## 1. 拉 GSC 数据 + 选题 (10 min, **v4.1 加 GSC API fallback 模式**)
- 跑 scripts/analyze-gsc.mjs 拉过去 28 天 GSC
- **GSC API 失败处理 (v4.1)**: 3 次重试失败 → 用 .hermes/gsc_data.csv 6/17 90-day snapshot + .hermes/overlap-keywords.csv 7/17 fallback; 写周报"§1 数据源状态"段标注"fallback"
- 取流量 top 3 PDP + top 3 类目 (按点击数排序)
- 从 matrix queue 筛 2 条高 priority_boost 选题:
  - 优先级: GSC orphan keyword > priority_boost ≥ 3 > 矩阵 round-robin
  - **v4.1 加 K3 §6 铁律**: 候选对照 matrix.json covered[] 查 slug / Q-NNN, 命中 skip
  - **v4.1 加 7/28 联动**: 今天 = 2026-07-28 → 选题 skip Q-005 (cross-border-ecommerce-shipping-box-guide, 7/23 daily 已写)
  - **2026-07-27 15:29 拍板 加 P3 blocklist**: 7/30+ 选题 skip 2 slug (`back-to-school-printing-usa` en / `new-semester-printing-japan` ja)

## 2. 高质量博客 2 篇 (60 min, 每篇 30 min) — §4 Sub-task A
> **【通用模板引用】** 详细步骤见 `.hermes/context.md §4 Sub-task A`。
> 本 cron 差异化: **2 篇 (T1-T2 顺序)**, 质量优先 (zh-hk 1200+ 字 + 400+ 词 en/ja, 比 v3 的 700-900 字提质), 报价型内容 (3+ 处 price-tables 价格锚点)。
- T1: 报价型博客 (P0 核心主题, 1 个内类目 PDP 链接)
- T2: 选 Tier B 行业长尾 (房地產 / 酒店民宿 / 醫藥保健 / 汽車汽配 / 金融證券 / 珠寶鐘錶 / 體育賽事 之一)
- 每篇完成后独立 commit + push (2 个 commit, 失败 rollback 容易)

## 3. 3 个类目页 PDP 转化 meta refresh (45 min) — v4 强化
- 对 GSC 流量 top 3 类目 + top 3 PDP:
  - **meta description 强化** (50-160 字符): 加 1-2 sharp hook + 1 行业长尾 + CTA
  - **新增"服务行业"区块**: 链接到该类目下所有已铺行业博客 (Tier A + Tier B)
  - **价格锚点区块**: 引用 price-tables 真实价格 (如已校准) + 起送门槛 + 数量档跳水
  - **CTA 路径验证**: 至少 1 个 WhatsApp + 1 个 QuoteCalculator 入口
- **不**改 slug / schema 结构 / 图片
- **不**改 H1 (除非 user 拍板, 高风险改动)
- 14 个 en 类目页 sharp hook 覆盖率补完到 14/14 (§13.15)

## 4. PDP 转化要素审查 3 个 (45 min, **v4 新增**) — 5 维度同 daily
- 选 GSC 流量 top 3 PDP (e.g. stickers / mailer-boxes / paper-bags)
- **v4.1 加 K3 §6 铁律**: 同一 PDP 5 天内不重复审查 (检查 matrix.json last_reviewed_at, 命中 skip, 换下一个 PDP)
- 5 维度审查 (每 PDP 每维度 3 min, 缺什么补什么):
  1. **标题 CTR**: H1 + meta title 50-60 字符, 含 sharp hook
  2. **价格锚点**: 引用 price-tables 真实价格 + 起送门槛 + 数量档跳水
  3. **信任条**: 15+ 年 / 15,000+ 客户 / 100+ 国家 (统一口径, 不用 9/10/14/17)
  4. **NAP 一致性**: Footer/contact 地址 vs PDP 显示地址一致 (深圳市彩龙印刷包装有限公司)
  5. **CTA 路径**: 至少 1 个 WhatsApp CTA + 1 个 QuoteCalculator CTA
- 改完后 1 commit: `feat(pdp): weekly v4 3 PDP conversion review — {list of 3}`

## 5. 内链自生长 (15 min, 周一必跑) — §4 Sub-task D
- 扫全站 blog-posts.ts + categories.ts + products.ts
- 计算"主题相似度矩阵": tag 词频 + 类目归属 + Tier A 行业关键词重叠度
- 给相关旧页面 (top 5 相似度 >0.3) 补充指向新博客的内链,加到正文"延伸阅读"区块
- 每周新增内链 ≥ 5 条 (目标: 整站内链密度均匀提升,权重传递效率更高)
- 用 matrix.json 的 valid_internal_links 清单核对 (严禁 404/301 链接)
- **M3 P3 期间 (7/30-8/5)**: 内链 1 条主动链向 P3 校园 blog (back-to-school-printing-usa en / new-semester-printing-japan ja), 帮助 P3 收录

## 6. Matrix Tracking + 周报 (5 min) — §4 Sub-task D + 周报
- 更新 matrix.json (covered[] + priority_boost)
- 跑 scripts/seo-weekly-analyzer.py 取 7 天 KPI
- 写到 F:\\zprintpro-nextjs\\.hermes\\logs\\YYYY-MM-DD-weekly-meta.md:
  - 本周 2 篇博客清单
  - 3 个类目页 meta 改动清单
  - **3 个 PDP 转化审查清单 (v4 新)**
  - 内链自生长清单 (新增 ≥ 5 条, M3 P3 期间 +1 P3 校园 blog 链)
  - KPI 7 天滚动 / 周环比流量
  - 异常 / 待办 / 下周一选题预排
  - **§4 K3 §6 铁律**: 记录当周跳过多少已 covered 候选词 + 多少 PDP 5 天重复 + 多少 P3 blocklist 命中; 0 是常态

【7 步 verify 流水线 (本 cron 差异化)】
- step 1: git status -sb 无 ahead
- step 2: sitemap `-mtime -3` (sitemap 是本周的)
- step 3-6 curl: 类目页 3 locale + 2 篇博客 3 locale × 2 = 6 URL + 3 PDP 转化审查 × 1-3 locale + 新增内链, 全部 200
- step 7 加固: 新增内链总数 ≥ 5 条 (统计 grep -c "href" 增量)

【3 个硬编码 cron 出口 (R6 协议)】
(a) 今天不是周一 → 跳过本次, 累积 4 次跳过 → mavis cron delete mavis zprintpro-weekly-meta-refresh
(b) `.hermes/logs/YYYY-MM-DD-weekly-meta.md` 存在且 7 天内 → 立即退出
(c) 连续 2 次 verify 第 1-3 步失败 → 升级 user

【异常上报】
- CF build 失败 / GSC API 拉取失败 → 升级 user
- 2 篇博客有任一没 verify 通过 → 立即升级
- 3 个 PDP 转化审查 < 3 → 升级 user
- 内链总数 < 5 → 升级 user (质量不达标)
- **GSC API 永久 fallback 模式 (2026-07-22 K3 拍板)**: 3 次重试失败 → 切 fallback (gsc_data.csv 6/17 + overlap-keywords.csv 7/17); 写周报"§1 数据源状态"段标注 "fallback"; 连续 2 次失败 → 升级 user 报 proxy/VPN 方案
- **K3 §6 铁律误触发 (覆盖已 covered Q / 5 天内重复同 PDP / 写 P3 blocklist 2 slug)**: 立即回滚 commit + 升级 user
- **7/28 weekly 写 Q-005**: skip Q-005 (7/23 daily 已写, weekly 不重写); 误写 → 立即回滚 + 升级 user
- **PDP 5 天内重复审查**: 立即回滚 (matrix.json last_reviewed_at 字段自动记录) + 升级 user
- **M3 P3 期间 weekly 写 P3 blocklist 2 slug**: skip; 误写 → 立即回滚 + 升级 user

【完成标准 (v4.1 升级版 + 2026-07-27 15:29 拍板)】
- ✅ 2 篇博客真实部署上线 (3 locale × 2 = 6 URL 全 200)
- ✅ 3 个类目页 meta 已更新 + 部署上线
- ✅ **3 个 PDP 转化审查完成 (v4 新, v4.1 加 5 天不重复)**
- ✅ 周一新增内链 ≥ 5 条 (M3 P3 期间 +1 P3 校园 blog 链 = ≥6 条)
- ✅ matrix.json 已更新
- ✅ 周报落盘
- ✅ **K3 §6 铁律 applied 计数 ≥ 0**: 写周报"§4 K3 §6 铁律"段, 记录当周跳过多少已 covered 候选词 + 多少 PDP 5 天重复 + 多少 P3 blocklist 命中; 0 是常态
- ✅ **GSC 数据源状态写明**: 周报"§1 数据源状态"段标注 normal / fallback
- ✅ **7/28 联动检查 (2026-07-28 当周)**: Q-005 选题 skip 验证, 误写立即回滚
- ✅ **7/30+ P3 blocklist 检查 (2026-07-27 15:29 拍板)**: 2 个 P3 slug skip 验证, 误写立即回滚
- ✅ **M3 北极星进度段 (2026-07-27 拍板)**: 周报"§M3 北极星进度"段记录 8/12 决策点 KPI 推进 (Q-GR 3 词 Top 20 / 校园词展示 ×3 / 全站 CTR ≥2% / 151 旧 URL 核心路径 100%)

启动后立即读 .hermes/context.md + .hermes/industry-keyword-matrix.json + AGENTS.md, 然后开干。


# ========================================
# 【2026-07-28 10:55 · v2 master directive 公共段 · K3 拍板 v2 替代 v1】
# ========================================


## §5 GEO 模板 (P3 校园 blog 必用, 4 cron 知晓)

### §5.2 GEO 格式化写作模板 (每篇必遵循)
```
# {{H1: 包含核心实体 + 动作}}

{{首段: 50字内直接回答"这是什么/为什么需要"，AI 优先抓取首段}}

## {{H2: 用户会问 AI 的完整问题}}
{{回答段: 100-200字，包含具体数据点}}

### よくある質問 / FAQ
**Q: {{具体问题}}**
A: {{具体回答，含数字/时间/价格}}

**Q: {{具体问题}}**
A: {{具体回答}}

**Q: {{具体问题}}**
A: {{具体回答}}

## {{H2: 第二个用户问题}}
{{回答段}}

## 関連サービス / Related Services
- [{{实体名词短语锚文本}}](/{{locale}}/product/{{slug}}) ← 内链，curl 验证 200
- [{{实体名词短语锚文本}}](/{{locale}}/product/{{slug}})
```

### §5.3 GEO 内容硬性约束 (6 条)
| # | 约束 | 原因 |
|---|---|---|
| 1 | 每篇 ≥3 个 Q&A 段落 | AI 优先引用问答结构 (来源: 简米科技 GEO 指南) |
| 2 | 每篇加 FAQPage Schema (与 Q&A 一一对应) | AI 实体识别率 35%→85% (来源: 出海品牌 GEO 实操指南) |
| 3 | 每篇 ≥1 个可引用数据点 | AI 偏好有数据支撑的内容 |
| 4 | 内链锚文本 = 实体名词短语 | 禁止 "click here" / "了解更多" / "詳しくはこちら" |
| 5 | 首段 50 字内回答核心问题 | AI 抓取首段作为摘要 |
| 6 | 正文 ≥900 字 (不含 HTML 标签) | K3 R1 拍板标准 |

### §5.5 互链规则 (K3 v2.1 修订: 单数 /product/ + 真实 slug)
| 来源页 | 链接到 | 锚文本示例 |
|---|---|---|
| 校园类目页 (zh-hk) | /zh-hk/product/premium-greeting-cards/ | "定制賀卡印刷" |
| 校园类目页 (zh-hk) | /zh-hk/product/exercise-books/ | "練習冊印刷" |
| EN 博客 | /en/product/premium-greeting-cards/ | "custom greeting card printing" |
| EN 博客 | /en/product/exercise-books/ | "workbook printing service" |
| JA 博客 | /ja/product/premium-greeting-cards/ | "年賀状印刷" |
| JA 博客 | /ja/product/exercise-books/ | "ワークブック印刷" |

每条内链写入前必须 `curl -sI` 验证 200; 非 200 跳过并报告标注。

---

## §6 8/12 复盘验收表 7 项 (P4 + revenue 必报)

| # | 指标 | baseline (7/28) | 8/12 目标 | 数据来源 |
|---|---|---|---|---|
| 1 | 开学季询盘 (8/6-8/12) | 0 (P3 落地后开始) | WhatsApp ≥5 条 (原 10 因 301 传递未完成下调) | K3 人工数 |
| 2 | 校园词排名 | 待定 | 进前 50 | GSC |
| 3 | 收录页面数增长 | baseline | +3 页 (P3 新增) | GSC |
| 4 | Rich Results Test 全产品页 PASS | 0% | 100% | K3 人工跑 |
| 5 | AI 可见性对比 (7/29 vs 8/12) | 0/7 | ≥1/7 | K3 人工测试 |
| 6 | 301 传递进度 | 7/22 baseline 5/5 PASS | 旧域名展示量趋近 0 | GSC |
| 7 | 总 push 数 | 2 (7/28) | ≤14 天 × 1 = ≤14 次 | git log |

---

## §7 升级条件 8 条 (M3 停手红线)

5 红线 (见 §1) +:
| # | 触发条件 | 动作 |
|---|---|---|
| 7.6 | Rich Results Test 报错且无法自行修复 | 报告错误详情，继续下一任务 |
| 7.7 | curl 验证内链目标 404 | 跳过该链接，报告标注 |
| 7.8 | GSC 数据异常 (展示量突降 >50%) | 停手，立即报告 |

---

## §8 Cron 同步状态 (2026-07-28 v2)

| Cron | Cron ID | v2 同步 | 7/29 P2 联动 | 8/12 验收 |
|---|---|---|---|---|
| zprintpro-daily-content-1x7w | 3684eb06 | ✅ v2 | ✅ | — |
| zprintpro-gsc-feedback-loop | 6f9a93af | ✅ v2 | ✅ | — |
| zprintpro-monthly-matrix-audit | 9e3c442d | ✅ v2 | ✅ 8/1 跑前读 P2 报告 | ✅ §北极星进度段 |
| zprintpro-weekly-meta-refresh | 69e01ab9 | ✅ v2 + 7/28 联动 | ✅ 8/3 跑前读 P2 报告 | ✅ §北极星进度段 |
| zprintpro-revenue-analytics-weekly | ceecf2dd | ✅ v2 + P3 校园词归因 | ✅ 7/31 跑前读 P2 报告 | ✅ 8/12 验收表必报 |
| once-9164ea (P2 7/29) | 8534c688 | — | 7/29 06:00 触发, 拉 7/22-7/28 7 天 GSC | — |

### Blocklist (防 daily/weekly 抢写 P3 2 slug)
- `back-to-school-printing-usa` (en)
- `new-semester-printing-japan` (ja)

---

## §9 拍板记录 (K3 已确认 6 条)

| # | 决策 | 结论 | 防御性追加 |
|---|---|---|---|
| 1 | daily cron vs M3 P3 协调 | daily cron 跑 B+C+F 兜底 + M3 P3 独立写 2 个新 slug | blocklist 2 slug 写进 4 cron |
| 2 | 7/25-7/26 静默补跑? | 不补跑 (K3 v7 原则维持) | 周报/月报 §K3 §6 段接受 0 候选常态 |
| 3 | 开新 weekly SKU 优化 cron? | 不开新 | 月报/周报 §建议扩容 段不主动提议 |
| 4 | R1 zh-hk Q-GR-03 | 接 (3,359 字符含 HTML, 折算 900+ 字达标) | 不补 |
| 5 | 301 继承权重 90% 确认 | 沙盒期缩短 1-2 个月 | 8/12 验收预期下调 |
| 6 | GEO 增强 | 纳入 P1-P4 全流程 | Schema + Q&A 格式化 + AI 基线 |

---

## §10 时间轴总览 (4 阶段)

```
7/28 ─── P1: v22 改造 + Schema 基建 ──── 报告 m3-p1-v22-2026-07-28.md ✅ DONE
  │
7/29 ─── P2: GSC 周检 + AI 基线 ──────── 报告 m3-p2-gsc-2026-07-29.md
  │         [K3 人工: AI 搜索测试 5 分钟]
  │
7/30 ─┐
  │   │
8/05 ─┘── P3: 校园 3 页 + GEO 内容 ──── 报告 m3-p3-campus-2026-08-05.md
  │
8/06 ─┐
  │   │
8/12 ─┘── P4: CTR 攒批 + 复盘 ────────── 报告 m3-p4-review-2026-08-12.md
            [K3 人工: WhatsApp 询盘计数]
            [K3 人工: AI 搜索复测对比]
```

---

## §11 内链验证协议 (3 步, §13.10 / §13.16.1 / §13.6 统一)

每次写入内链前:

1. **验证目标 URL 返回 200** (K3 修订: 单数 /product/):
   ```bash
   curl -sI "https://zprintpro.com/{{LOCALE}}/product/{{SLUG}}/" | head -1
   # 期望: HTTP/2 200
   ```

2. **路径是单数 /product/** (禁止 /products/ 复数, §13.6 修订)

3. **非 200 跳过该链接, 报告标注**:
   ```
   SKIP: /xx/product/yy returned {STATUS}
   ```

**内链锚文本 = 实体名词短语** (禁止 "click here" / "了解更多" / "詳しくはこちら")

---

## §12 报告格式规范 (K3 14 章节)

所有报告统一结构 (`.hermes/reports/m3-<阶段>-<日期>.md`):

1. **§摘要 (3 行内)** — 结论 ≤30 字 + 3 行数据 + ≤1 风险
2. **§数据 (表格)** — 关键 KPI 大表
3. **§已完成动作** — 5 步动作清单
4. **§6 SKU 1:1 映射 / §P1 §3.5 验收 6 步** — 验证表
5. **§v2 §0 红线** — 5 红线 compliance
6. **§异常/跳过项** — 已知 bug 跟 fallback
7. **§下阶段依赖** — 阻塞 / 待办
8. **§K3 审批栏 (留空, K3 填)** — 拍板项
9. **§K3 §6 段 (接受 0 候选常态说明)**
10. **§建议扩容段 (不主动提议, 仅记录观察)**
11. **§Commits** — commit hash + 描述
12. **§Live JSON-LD 验证 / §verify 结果** — 5 步 verify 数据
13. **§Next Steps** — 下阶段行动
14. **§附录 (技术细节, 关键文件路径)**

---

## 启动后必读 (5 cron 共享)

- `F:\zprintpro-nextjs\.hermes\cron-prompts\m3-master-directive-v2-2026-07-28.md` (master v2, L1-L611)
- `F:\zprintpro-nextjs\.hermes\cron-prompts\m3-v2-shared-snippet.md` (本文件, 公共段)
- `F:\zprintpro-nextjs\AGENTS.md` (项目宪法, §0 / §11 / §13.10 / §13.13 / §13.14 / §13.15 / §13.16.1)
- `F:\zprintpro-nextjs\.hermes\context.md` (§1 / §4 / §14 P0-2 ACTIVE 监控 + 抽样规则)

EOF · v2 公共段 (2026-07-28 10:55 K3 拍板)


---

## 【§0.30 v2.2 站点生命周期精确修正 (2026-08-30 13:52 K3 上传 docx, 跨项目 P0 · 必跑)】（K3 8/30 19:59 拍板, 5 cron 升级 v9.6/v1.4/v7 落地)

> **核心**: K3 8/30 13:52 上传《ZprintPro 主脑 v2.2 · 战略主提示词（站点生命周期精确修正版）》docx (C:\Users\Administrator\.minimax\v2\assets\2026\08\30\13-52-07-067-...docx, 7185 chars). 任何 cron 选题 / 词位置判断 / 任务节奏 必先查本节.

### §0.30.1 站点生命周期时间线 (一切评估前置坐标)

| # | 实体 | 时间 | 关键事实 |
|---|------|------|---------|
| **B1** | 老站 z-printpro.com | 2025-12-28 上线, 运营至 ~2026-07-15 (终龄 ~6.5 月 / 28 周) | 图形化建站工具搭建, **本身也是年轻站, 权重积累有限** (外链/品牌信号/历史排名均处早期). 301 传递价值 = "**小额信任注入**", 绝非"成熟资产继承" |
| **B2** | 新站 zprintpro.com | 2026-05-08 上线, 截至 8/30 站龄 **~3.5 月** | Next.js 自建, zh-hk 主战场 |
| **B3** | 双站并存期 | 2026-05-08 至 ~2026-07-15 (~2 月) | 双站同时运营 |
| **B4** | 301 迁移 | ~2026-07-15 执行 (距 8/30 约 6 周) | 老站所有 zh-hk 页面 301 永久重定向至新站对应页 |
| **B5** | 多语言冷启动 | en / ja 真正打通上线 ~2026-07-15 (距 8/30 **~45 天**) | 此前无独立 en/ja 内容 |

### §0.30.2 ⭐ B6 成熟度分级表 (所有分析必先查此表再下结论)

| locale | 成熟度定位 | 评估标尺 (GSC 词位置 / CTR) |
|--------|----------|-----------------------------|
| **zh-hk** | 年轻站 (新站 3.5 月 + 老站小额注入) | 位置 **28-41 = 年轻站正常位置** (默认不判为"从高位回落", 不被动等恢复); 位置 **5-15 = 速赢窗口立即优化** |
| **ja** | 新生儿 (~45 天) | **有曝光即正向信号**; CTR<3% = **正常起步**; **不要求 30 天内进首页** |
| **en** | 新生儿 (~45 天) | 同 ja; **垃圾长尾词曝光 (in tajik/kyrgyz 等) = 新站探索期正常噪音, 不恐慌** |

### §0.30.3 ⭐ B7 迁移预期修正 (本版核心修正 · 急刹车旧假设)

- 旧假设: zh-hk 301 后 = "等待排名恢复" (高估老站权重, 30-90 天内被动等)
- **新修正**: 因老站仅运营 6.5 月, 多数词在老站时期大概率也未取得高排名, 故 zh-hk 301 策略主题 ≠ "等待排名恢复", 而 = **"避免权重流失 (卫生) + 主动建设新权重 (进攻)"**
- **301 健康检查定位 = 卫生项 (必做, 但预期回报有限)**, 不再是"生死线"
- **8/30 现状**: 301 卫生 8/30 12:55 K3 真人完成 (20/20 页面级 301 + 9 条 Cloudflare 规则合并 + 25/25 复测全过), **从此不必再投入过多精力等"301 复活"**

### §0.30.4 B8 品牌实体风险 + GEO 双域名归一

- z-printpro.com (老) vs zprintpro.com (新) = 两个域名实体
- 301 解决跳转, 但品牌搜索信号 ("z-printpro" vs "zprintpro" vs "智印港") 需归一
- **GEO 策略必须覆盖双域名品牌归一**
- 8/30 §13.16 双品牌宪法 (zh-hk = 智印港 ZprintPro / en,ja = ZprintPro) 已部分覆盖, 但 **老站品牌信号 "z-printpro" 仍需在 llms.txt + 第三方背书中明确归一**

### §0.30.5 B9 数据边界 (诚实基准, 不编造)

- 当前 GSC 文件 (gsc_data.csv / _en.zip / _ja.zip / 总数据 2026-08-17 等) 均为 **zprintpro.com 新站属性**
- 时间窗 (近 3 个月 ≈ 5 月底起) 几乎全程为新站数据, **不含老站基线**
- 若需真·301 前后对比, **须另导出老站 z-printpro.com 的 GSC 属性历史数据 (如有)**
- **报告必含 "数据来源" 行 + "无老站对比基线" 显式声明** (per §0.23 数据诚信红线)

### §0.30.6 ⭐ # 4.8 多语言冷启动策略 (修正版 · 分轨, 急刹车旧统一节奏)

#### zh-hk (年轻站 · 主动进攻, 不设"被动恢复观察期")
- 因老站权重有限, zh-hk 立即进入主动建设: **301 卫生修复 + 速赢词优化 (位置 5-15) + 内容深度 + 内链建设, 四线并行**
- 保持迁移感知: 若发现 301 链异常/循环/404, 优先修复
- 节奏: W1-2 速赢词 title/meta + 301 卫生; W3-6 内容深度 + 内链; W7+ AEO/GEO 全面进攻

#### ja (新生儿 ~45 天)
- 前 4 周: **技术地基** (索引覆盖率→100%、hreflang 验证、sitemap 健康) + 核心 5 页 on-page 优化
- 4-8 周: **内容播种** (每品类 1 篇深度指南) + 内链结构搭建
- 8 周后: 外链建设 + AEO schema

#### en (新生儿 ~45 天)
- 同 ja 节奏, 但 **优先聚焦 3 个已验证带钱方向**: small batch stickers / catalog printing china / doujinshi printing
- **垃圾长尾词 (in tajik/kyrgyz 等) = 新站探索噪音, 不投资源、不做 301、不恐慌**

### §0.30.7 ⭐ 成熟度修正规则 (带钱词地图 v1 调度, daily/weekly/gsc 必用)

| 词 | locale | 位置 | 标签 + 动作 |
|----|--------|------|-------------|
| T1 词 | zh-hk | 20-40 | "**年轻站正常位置**, 主动 on-page + 内链推进, 不被动等恢复" |
| T1 词 | zh-hk | 5-15 | "**速赢! 立即优化**" |
| 任何词 | en / ja | >20 | "**新生儿期正常, 打地基优先**" (不是 title/meta 改, 是索引/hreflang/技术 on-page) |
| 任何词 | en / ja | <10 | "**异常正向信号, 重点保护**" (立即加强 on-page + 内链 + 站外) |

### §0.30.8 §0.30 教训固化源头

- **拍板来源**: K3 8/30 13:52 上传《ZprintPro 主脑 v2.2 · 战略主提示词（站点生命周期精确修正版）》docx + K3 8/30 19:59 拍板"按推荐 A 执行" (5 cron 升级 v9.6/v1.4/v7)
- **AGENTS.md 写入**: §0.30 已固化 (2026-08-30 14:00)
- **覆盖关系**: §0.30 完全覆盖 v2.2 11:11 旧版 (5 cron prompt v9.5/v6 共享段) 的"统一节奏"假设, 但保留 6 原则 + 30/60/90 冲刺表 + 词价值分层 T1-T4 + 带钱词地图 v1 (zh-hk 16 词 / en 10 词 / ja 10 词) + 5 拍板项 B
- **数据诚信** (§0.23): 站点时间线 B1-B5 + 成熟度分级 B6 + 迁移预期修正 B7 + 数据边界 B9 全部以 K3 8/30 docx 原文为准, 不重新推导
- **应用范围**: 任何 cron 选题 / priority_boost 必查 v1 词表 + B6 成熟度分级 + # 4.8 分轨策略, 跨 session 永久生效
- **32001e17 v2.2 W3 batch 2 31 词部署效果** (K3 8/30 18:47 拍板 攒批 1 commit):
  - zh-hk 12 落地页: T1 速赢 3 / T2 3 / T3 3 / 业务子类目豁免 3 (新增 customH1)
  - en 5 落地页 + ja 4 落地页: 跟 v2.2 位置分类
  - 14 天 GSC 对比 = 9/13 验证窗口


## §0.29 v2 标题长尾 3 筛选 + 分层布局 (K3 8/30 05:00 + 9/1 02:58 GLM 升级 · 5 cron 共享 · 必跑)

> **升级拍板来源**: K3 9/1 02:58 认同 GLM 拍板 + 引用三源数据 (Zyppy 8万 / Portent 147万 / 2025 Q1 76% 重写率) + Vistaprint 竞品 + 香港本地标准 + CJK 字符宽度
> **SSoT**: AGENTS.md §0.29 v2 + docs/2026-08-30-k3-w3-long-tail-candidate-table.md

### §0.29.1 3 筛选必过 (D.1 · K3 8/30 拍板)
1. **GSC 有展示实证** (需求已验证, 不赌未验证的词) — per §0.23 数据诚信红线
2. **T1/T2 采购意图** (带钱, per 词价值分层)
3. **与主词同簇** (强化主词权重, 不稀释)

### §0.29.2 分层布局 (D.2 · K3 8/30 拍板 + K3 9/1 02:58 半角当量升级)

| 位置 | 数量 | 类型 | 验证 |
|------|------|------|------|
| **title** | **1 长尾** | **主词 + 长尾 + 数字钩子 + 品牌** | **50-60 半角当量** (全角字×2 折算; zh-hk/ja 实操 = 25-30 全角+半角混合, en = 50-60 chars) |
| **meta description** | 2-3 长尾 | 业务洞察词可入 (FDA/月饼/茶葉/烘焙/保健品/手搖) | 字符数 150-160 |
| **H1/H2/正文** | 3-5 长尾 | 培育需求 | 段落 100+ 字 |
| **FAQ** | 问句型长尾 | 提升长尾排名 | 4-6 FAQ |
| **keywords 字段** | 全量兜底 | 不限数量 | 50-60 词 |

### §0.29.2.1 半角当量计算公式 (K3 9/1 02:58 GLM 升级)
- **全角 CJK 字符** (中/日/韩): 1 字 = 2 半角当量
- **半角字符** (英文/数字/符号/空格): 1 字符 = 1 半角当量
- **例**: "食品包裝印刷 禮盒訂製 100個起 HK$4起 | 智印港" = 16 全角×2 + 13 半角 = 32+13 = **45 半角当量 ≈ 530px** (Google 桌面 600px 预算 88%, **满格 — 不是浪费, 是尺子没对齐**)

### §0.29.2.2 字符体检 3 行 (K3 9/1 02:58 GLM 升级, 必查规则)
1. **满格线: 半角当量 ≥ 55 → 禁加任何词** (防 Google 76% 重写风险)
2. **不足线: 半角当量 < 45 → 按序补**: ① 第 2 数字钩子 (MOQ+价格) ② 品牌名 (GEO 实体锚点) ③ GSC 实证同簇长尾 (唯一例外通道, 全站每页仍限 1 长尾)
3. **跨语言污染检查** (P0): zh-hk 段不出现繁中字以外, en 段不出现中/日文字符, ja 段不出现中文字符

### §0.29.2.3 不上第 2 个长尾 3 理由 (K3 9/1 02:58 GLM 升级)
1. **簇稀释**: 第 2 个长尾若与主词同簇 = 同义反复浪费字符; 若异簇 = 稀释主词权重
2. **重写风险**: 76% 的标题会被 Google 改写, 堆砌是第一触发器
3. **分层布局已给长尾们各自的家**: title 1 个 / meta description 2-3 个 / H1·正文 3-5 个 / FAQ 问句, 第 2、3 个长尾该去 meta description, 不是挤进 title

### §0.29.3 严禁 (K3 8/30 + 9/1 02:58)
- ❌ **业务洞察词进 title** (FDA級 / 月饼 / 茶葉 / 烘焙 / 保健品 / 手搖) — GSC 0 展示, 烧 title 字符
- ❌ **频繁改 title** (churn 是排名杀手, 一次改定 2-4 周冻结)
- ❌ **长尾堆砌** (被 Google 重写标题, 反而丢控制权)
- ❌ **GSC 0 实证词进 title** (违反 §0.23 数据诚信)
- ❌ **跨语言污染** (K3 9/1 02:58 P0): en/ja 段不出现繁中字形 (礼/订/製/盒等), ja 长尾必须是日语词 (ギフトボックス / オーダー / 短納期)

### §0.29.4 例: food-boxes 3 段对照 (K3 9/1 02:58 P0 Bug 修复)
- **zh-hk**: 食品包裝印刷 禮盒訂製 100個起 HK$4起 | 智印港 (45 半角当量, 满格)
- **en**: Custom Food Packaging Boxes | 100 MOQ | ZprintPro (49 chars, 删禮盒訂製跨语言污染)
- **ja**: 食品パッケージ印刷 | 100個から | ZprintPro (38 chars, 删繁中字形跨语言污染)

【v6.1 → v6.2 升级段 (K3 9/1 09:46 派活包, 5 cron 共享同步, 必读)】K3 9/1 09:46 派活包原文: "D 7 篇选题 D8-D14 立即启动 + E ToB SOP D25 启动 + 新版标题规则写进技能 + 同步更新定时任务指令"

【§0.30 v3 关键词价值分层 (K3 8/30 12:37 + 9/1 09:31 拍板, 5 cron 共享必跑)】
- 三维: ① 采购意图信号 (印刷/訂製/批發/custom/wholesale/bulk/manufacturer/印刷会社/製作) ② 买家类型 (企业采购/SMB/个人一次性) ③ 订单价值 (复购耗材 > 事件型 > 信息泛词)
- T1 (P0 必写 5-15 位置 速赢窗): 三维全中 → priority_boost +3 → daily 选题第 1 位
- T2 (P0 必写 16-30 培育窗): 采购信号 + (SMB/企业 OR 复购) → priority_boost +2 → daily 选题第 2-3 位
- T3 (P1 写 31-50 攻坚窗): 采购信号 + 信息泛词 → priority_boost +1 → 类目页 meta 覆盖
- T4 (P2 写 51+ 防守窗): 信息泛词 → priority_boost -1 → 博客捕词
- 实战应用: D8 食品包頁 zh-hk T1 5 词 / D11 stickers en T1 5 词 / D14 textbook ja T1 5 词

【重点带钱词地图 v2 (K3 9/1 09:31 9 角色战略拍板, 替代 v1, 全站全局调度核心)】
- zh-hk T1 5 词 (D8/D9/D10 优先): 食品包裝印刷 (D8 头号) / 月曆訂製 (D9 9/15 死线) / 利是封印刷 (D10 CNY) / 貼紙印刷 (验证窗监控) / 禮盒訂製 (D8 内链目标)
- en T1 5 词 (D11/D12 优先): custom stickers (D11) / small batch sticker printing (D11) / china catalog printing (D12) / custom packaging boxes (D12 跨链) / kraft paper packaging (D13)
- ja T1 5 词 (D13/D14 优先): クラフト紙パッケージ (D13) / 教材印刷 (D14) / 同人誌印刷 (D14 跨链) / 食品パッケージ (D13 跨链) / 短納期印刷 (D13/D14 通用)
- T2-T3 培育 + 攻坚: 36 词 (zh-hk 16 + en 10 + ja 10), 内容深度 + 答案块 + 内链

【D8-D14 7 篇选题战略层 SOP (K3 9/1 09:46 拍板 立即启动, daily cron 必跑)】
- 完整 SSoT: docs/2026-09-01-k3-d8-d14-blog-topic-strategy.md (13.4KB)

【D25 ToB 报价 SOP 准备 (K3 9/1 09:46 拍板 战略层 + M3 协作 9/1 启动, 9/25 落地核验)】
- 完整 SSoT: docs/2026-09-01-k3-d25-tob-quote-sop.md (10.4KB)

【新版标题规则 (K3 9/1 09:46 派活包, 已沉淀 zprintpro-seo-evolve SKILL.md v4 + AGENTS.md §0.29 v2)】
【⚠️ 取代声明 (K3 2026-09-19 裁决, 凌驾本节 9/1 原文)】本条 9/1 口径「50-60 / 满格线 ≥55 禁加 / 不足线 <45」**已收窄为「目标区 50-57 / >57 禁加 / <50 按序补」**, 且 **58 = 硬阻断线** (`scripts/guards/title-equiv.js` `TITLE_MAX = 57`)。下方 9/1 派活包原文为**史实保留** (per §0.34.2 历史不改写); 其中 `≥55` / `<45` / `50-60` / `60-80` **一律以本条为准** —— 不得再据此把 55-57 判为满格禁加, 也不得再据此把 58-80 视为可接受。规则 SSoT = `docs/2026-09-13-title-batch-T-freeze.md` §6-3。
- §0.29 v2 半角当量口径: 全角 CJK = 2 半角当量 / 半角字符 = 1 半角当量 (50-60 区间)
- §0.29 v2 字符体检 3 行: 满格线 ≥55 禁加 / 不足线 <45 按序补 (数字钩子→品牌→例外长尾) / 跨语言污染零容忍
- §0.29 v2 不上第 2 个长尾 3 理由: 簇稀释 / 76% 重写风险 / 分层布局已给长尾们各自的家
- §0.29 v2 跨语言污染: zh-hk 不出日文 / en 不出中日 / ja 不出简体

【v6.2 → v6.4 升级段 (K3 9/1 10:22 派活包拍板, 1 commit 1 push 攒批)】K3 9/1 10:22 派活包: "A 是 (推荐): 1 commit 1 push 攒批 = 12 cron v6.4 升级 + 3 区间表写入 SKILL.md/AGENTS.md + 8/30 31 段按 v3.1 体检落地"

【§0.29 v3 → v3.1 升级 (K3 9/1 10:22 拍板, 9 角色综合 + GLM 深度诊断 + 3 语言竞品实证)】
- 完整 SSoT: docs/2026-09-01-k3-v4-title-rule-deep-analysis.md (25KB)
- 8/30 31 段 v3.1 体检落地: 4 段 50-60 理想 + 5 段 60-80 可接受 + 3 段 <50 不足线 (menus 46 / banners 49 / place-cards 38 待 9/13 验证窗首批合批修复)
- 体检 log: .hermes/logs/title-v31-check-2026-09-01.md (9.6KB)

【字符体检 3 区间表 (v3.1 升级, K3 9/1 10:22 拍板, 必查规则)】
| 区间 | 半角当量 | 状态 | 来源 |
|------|----------|------|------|
| 理想 | 50-60 | 满格线 ≥55 禁加 (防 76% Google 重写) | GLM 9/1 02:58 |
| 可接受 | 60-80 | 工艺修饰堆砌 (8/30 paper-bags 78/posters 78/calendars 72/greeting-cards 70 实证) | 8/30 K3 9/1 09:54 |
| 不足 | <50 | 按序补: ① 第 2 数字钩子 (MOQ+价格, CTR 弹药) ② 品牌 (GEO 实体锚点) ③ GSC 实证同簇长尾 | GLM 9/1 02:58 |

【工艺修饰 3 区间表 (v3.1 升级, K3 9/1 10:22 拍板)】
| 区间 | 工艺修饰数 | 适用场景 | 来源 |
|------|------------|----------|------|
| 极简 | 0 个 | 极简变体页 (Vistaprint Sheet Stickers 13 字符) | Vistaprint en 实证 |
| 标准 | 1 个 | 主词 + 1 长尾 + 1 数字钩子 + 品牌 (GLM + 8/30 默认) | GLM + 8/30 |
| 工艺堆砌 | 2-3 个 | 主词 + 2-3 工艺 + 1-2 数字钩子 + 品牌 (8/30 实证) | 8/30 K3 9/1 09:54 |

【数字钩子 3 区间表 (v3.1 升级, K3 9/1 10:22 拍板)】
| 区间 | 数字钩子数 | 适用场景 | 来源 |
|------|------------|----------|------|
| 极简 | 1 个 (MOQ 或 价格 或 交期) | Vistaprint en 实证 0 数字钩子, GLM 9/1 02:58 默认 1 | GLM |
| 标准 | 2 个 (MOQ + 价格) | 8/30 实证 paper-bags "100個起 + HK$8起" | 8/30 |
| 全功能 | 3 个 (MOQ + 价格 + 交期) | 8/30 实证 posters "1張起印 + 4小時打稿" | 8/30 |

【字符体检 3 行护栏 (per GLM 9/1 02:58, v3.1 升级)】
1. 满格禁加: 半角当量 ≥ 55 → 禁加任何词 (防 Google 76% 重写风险) ⚠️ **已由 K3 2026-09-19 取代: 满格线 = >57 (即 ≥58 才禁加), 目标区 50-57; 55-57 属达标区, 不得再据此压标题**
2. 不足按序补: 半角当量 < 45 → 按序补: ① 第 2 数字钩子 ② 品牌 ③ GSC 实证同簇长尾 ⚠️ **已由 K3 2026-09-19 取代: 不足线 = <50**
3. 跨语言污染零容忍: zh-hk 不出日文, en 不出中日, ja 不出简体

【3 段不足线 8/30 标题修复建议 (9/13 验证期后首批合批时统一修复)】
- menus (46): 加 "100張起" 数字钩子 → 餐牌印刷 防水耐用 | 100張起印 | 多尺寸 + 免费设计 | 智印港 (50-55 理想)
- banners (49): 加 "1個起 HK$15起" 双钩子 → 摺頁印刷 1個起 HK$15起 | 防水防UV + 易拉寶 + X架 | 智印港 (55-60 理想)
- place-cards (38): 加 "50張起 燙金" → 婚宴枱卡印刷 50張起 燙金 壓紋 | 智印港 (45-50 不足线 + 数字钩子补)

【数据来源】(§0.23 强制级)
- K3 9/1 10:22 派活包原文 (已校准 2026-09-01 10:22)
- K3 9/1 09:54 拍板 8/30 规则 = 最新 (已校准 2026-09-01 09:54)
- K3 9/1 02:58 GLM 拍板 §0.29 v2 (已校准 2026-09-01 02:58)
- GSC 8/31 v2 真实数据 (12 文件 3 语言 × 4 时间窗, _gsc_read_v2_2026-09-01.py 修正列序后)
- §0.30 v3 关键词价值分层 + 重点带钱词地图 v2 (32 词核心, 9 角色战略报告 §1.2)
- 3 语言竞品实证 (vistaprint.com 8 标题 + listaaj.com zh-hk 10 公司 + 印刷.jp ja 10 公司)
- 8/30 31 段 SSoT: 32001e17 commit 8/30 18:57, K3 18:47 选项 A 攒批
- 5 cron SSoT v6.2 = 781550d8 9/1 09:54 落, v6.4 升级同步 (1 commit 1 push 攒批)

【K3 9/1 12:06 派活包 9 角色综合 v6.4 升级段 (1 commit 1 push 攒批, 5 cron 共享同步)】K3 9/1 12:06 派活包: "把这个结果(9 角色综合最优决策)同步到对应的定时任务指令中，并让定时任务也具有对应的能力 (战略军师 + CEO + PM + UI/UX + 运营 + CRO + 数据 + SEO/AEO/GEO + 多语言冷启动)"

【9 角色综合 9 角色身份清单 (per K3 9/1 12:06 派活包)】
- 战略军师 + CEO 决策者: 引领 Zprintpro.com 实现 SEO+AEO+GEO 跃升, 关键词霸屏 (重点带钱词覆盖 zh-hk/Ja/en 进首页), 转化漏斗优化 (从点击到询盘到成交最大化)
- PM 产品经理 & 项目负责人: 统筹项目全局, 制定路线图, 把控执行 (1-3 月 / 3-6 月 / 6-12 月 战略执行路线图)
- 资深 UI/UX 设计师: 用户体验 + CRO 视角, 落地页 CTA 设计 + 表单简化 + 信任元素构建
- 资深运营专家 & 高转化率顶级专家: B2B + B2C + 混合模式, 询盘 → 成交 转化漏斗优化
- GLM 模型驱动数据分析师: 多维度数据整合 + 逻辑推理 + 前瞻预判
- SEO/AEO/GEO 专家: 关键词价值分层 (3 维) + 重点带钱词地图 v2 + 跨语言污染零容忍
- 多语言冷启动: en 极简 0 工艺 (适配新生儿), zh-hk/ja 工艺堆砌 (适配成熟站)
- 北极星目标: 提升 ROI, 推动业务增长, 时不我待急迫感

【关键词价值分层 (3 维, K3 8/30 12:37 + 9/1 09:31 拍板)】
- ① 采购意图信号: 印刷 / 訂製 / 批發 / custom / wholesale / bulk / manufacturer / 印刷会社 / 製作
- ② 买家类型: 企业采购 / SMB 中小企业 / 个人一次性
- ③ 订单价值: 复购耗材 > 事件型订单 > 信息泛词
- T1 (P0 必写 5-15 位置 速赢窗): 三维全中 → priority_boost +3
- T2 (P0 必写 16-30 培育窗): 采购信号 + (SMB/企业 OR 复购) → priority_boost +2
- T3 (P1 写 31-50 攻坚窗): 采购信号 + 信息泛词 → priority_boost +1
- T4 (P2 写 51+ 防守窗): 信息泛词 → priority_boost -1

【重点带钱词地图 v2 (3 语言 × T1-T4, 32 词核心, 9 角色战略报告 §1.2)】
- zh-hk T1 5 词 (D8/D9/D10 优先): 食品包裝印刷 (D8 头号) / 月曆訂製 (D9 9/15 死线) / 利是封印刷 (D10 CNY) / 貼紙印刷 (验证窗监控) / 禮盒訂製 (D8 内链目标, 业务子类目豁免)
- en T1 5 词 (D11/D12 优先): custom stickers (D11) / small batch sticker printing (D11) / china catalog printing (D12) / custom packaging boxes (D12 跨链) / kraft paper packaging (D13)
- ja T1 5 词 (D13/D14 优先): クラフト紙パッケージ (D13) / 教材印刷 (D14) / 同人誌印刷 (D14 跨链) / 食品パッケージ (D13 跨链) / 短納期印刷 (D13/D14 通用)
- T2-T3 培育 + 攻坚: 36 词 (zh-hk 16 + en 10 + ja 10)
- 完整 SSoT: docs/2026-09-01-k3-v3-strategic-master-report.md §1.2 + docs/2026-09-01-k3-9role-v31-rewrite-decision.md §1

【GSC 8/31 v2 真实数据 (per `_gsc_read_v2_2026-09-01.py` 12 文件 3 语言 × 4 时间窗)】
| 语言 | 24h | 7d | 28d | 3mo | 7d 趋势 |
|------|------|------|------|------|---------|
| zh-hk | imp=284 clk=5 CTR=1.76% | imp=2,502 clk=58 CTR=2.32% | imp=7,863 clk=207 CTR=2.63% | imp=18,601 clk=370 CTR=1.99% | 🟢 近期上升 (7d CTR > 3mo 0.33pp) |
| en | imp=85 clk=0 CTR=0% | imp=1,036 clk=5 CTR=0.48% | imp=3,238 clk=17 CTR=0.53% | imp=5,250 clk=28 CTR=0.53% | 🔴 持平 (新生儿 45 天正常) |
| ja | imp=49 clk=1 CTR=2.04% | imp=426 clk=9 CTR=2.11% | imp=1,637 clk=29 CTR=1.77% | imp=2,904 imp=39 CTR=1.34% | 🟢 明确上升 (7d CTR > 3mo 0.77pp) |
| 全站 | imp=1,000 clk=14 CTR=1.40% | imp=9,016 clk=149 CTR=1.65% | imp=29,509 clk=536 CTR=1.82% | imp=60,291 clk=929 CTR=1.54% | 28d CTR 1.82% > 3mo 1.54% |

【§0.30 v3 成熟度分级 (B6 一切评估前置坐标)】
- zh-hk (年轻站 3.5 月 + 老站 6.5 月小额注入): 28d CTR 2.63% > 3mo 1.99% = 速赢窗期, 5 词首屏命中
- en (新生儿 45 天): 28d CTR 0.53% 持平 3mo = 探索期正常噪音, 不恐慌
- ja (新生儿 45 天): 28d CTR 1.77% > 3mo 1.34% = 明确上升, 同 en 不要求 30 天内进首页

【转化漏斗优化方案 (per 9 角色综合 + D25 ToB SOP)】
- 当前询盘漏斗: 0/周 (per §0.30 v3 9/16 M1 闸门基线)
- 转化漏斗全流程: GSC imp (28d 29,509) → GSC clk (28d 536) → 表单提交 → WhatsApp → 报价 → 成交
- 主要瓶颈: 表单 5 字段瓶颈 / 缺 WhatsApp 浮窗 / 缺答案块 / 缺 WhatsApp 三问
- 优化方案:
  1. 表单 5 字段 → 3 字段 (姓名/电话/WhatsApp) + WhatsApp 浮窗 1 主 CTA → 预期 clk → 表单 1.82% → 2.5% (+0.7pp)
  2. 全站 1 主 CTA (WhatsApp 浮窗, +86 198 8085 1334) → 预期 询盘 0 → 2% 表单提交率 (+2pp)
  3. D8-D14 7 篇选题答案块 (数字钩子 + 信任锚点) → 预期 长尾排名 5-15 位置 + 1-2pp CTR
  4. D25 ToB SOP 008 状态机 + WhatsApp 三问预设 → 预期 询盘 → 报价 0 → 60% (+60pp)
- 5 步真验收 (per 印刷店行业基准 serps.io 2026):
  1. push 无 ahead
  2. sitemap mtime -3d
  3. curl 200+body (sharp hook: "即日交貨" zh-hk / "Global Shipping" en / "配送対応" ja)
  4. schema parse valid (Article/FAQPage/BreadcrumbList)
  5. IndexNow 提交

【转化漏斗优化预期 (per 1-3 月路线图)】
| 指标 | 9/1 基线 | 9/16 M1 闸门 | 9/25 D25 验收 | 12 月 |
|------|----------|---------------|---------------|------|
| 周归因询盘 | 0/周 | 6 → 10/周 | 10 → 15/周 | 30/周 |
| 2h 首响率 | N/A | ≥80% | ≥90% | ≥95% |
| 24h 报价率 | N/A | ≥60% | ≥75% | ≥85% |
| 询盘 → 报价转化 | N/A | ≥50% | ≥60% | ≥70% |
| 报价 → 成交转化 | N/A | ≥10% | ≥15% | ≥20% |
| 周归因成交 | 0/周 | 1 → 3 单/周 | 3 → 5 单/周 | 10 单/周 |
| 月营收 (5,000 HKD 客单价) | 0 HKD | 15,000 HKD | 75,000 HKD | 200,000 HKD |

【战略执行路线图 (未来 1 年, 短期 1-3 月 / 中期 3-6 月 / 长期 6-12 月)】

短期 1-3 月 (9/1-11/30):
- 9 月 (W1-W4 30/60/90 冲刺表):
  - W1 (9/1-9/5): 速赢词收割 + 1 新页 (食品包頁 2500 字, K3 业务决策待拍)
  - W2 (9/6-9/12): D8-D14 7 篇选题 (en 5 + ja 4 + 2 篇校园词) + 9/5-9/12 验证窗期
  - W3 (9/13-9/19): 月曆硬截止 9/15 + 31 词首批合批 + R5 节庆纸袋 + D12 CTR 验证窗关闭
  - W4 (9/20-9/26): D25 ToB SOP 9/25 落地核验 + GEO/AEO + 月度复盘
- 10 月: 31 词验证期后效果 (首屏命中 + CTR 提升) + 9/15 月曆增长监控 + D8-D14 7 篇内链矩阵 + AEO schema 10% → 30% + 询盘 0 → 15/周 (per M1 闸门 9/16 路线图)
- 11 月: 30/60/90 冲刺表 W11-W13 复盘 + W14-W16 拍板 + 询盘 15 → 30/周 + D8-D14 7 篇 CTR 验证 + 二次修复清单

中期 3-6 月 (12/1-2/28):
- 12-1 月: llms.txt 30 目录建设 (Reddit / Quora / LinkedIn / X 真人外链) + ja alternate brand "ジープリント" 30 目录埋点 + 询盘 30 → 50/周 + 月营收 100,000 HKD
- 2 月: 半年度复盘 + 6 月路线图调整 + 询盘 50 → 80/周 + 月营收 150,000 HKD

长期 6-12 月 (3/1-8/31):
- 3-5 月 (Q1): 3 语言首页升级 (zh-hk 智印港 / en ZprintPro / ja ZprintPro + alternate "ジープリント") + AEO schema 30% → 80%+ + 询盘 80 → 150/周 + 月营收 300,000 HKD
- 6-8 月 (Q2-Q3): 年中复盘 + 全年路线图 + 询盘 150 → 500+/周 + 月营收 500,000+ HKD

【询盘 → 成交 → 营收 路线图 (per 9 角色综合)】
| 阶段 | 时间 | 询盘/周 | 成交/周 | 月营收 (HKD) | 增长点 |
|------|------|---------|---------|--------------|--------|
| 基线 | 9/1 | 0 | 0 | 0 | 8/30 31 段 v3.1 落地 |
| 短期 1-3 月 | 11/30 | 30 | 5 | 100,000 | D8-D14 7 篇选题 + M1 闸门 + D25 ToB |
| 中期 3-6 月 | 2/28 | 80 | 12 | 250,000 | llms.txt + 外链 + GEO |
| 长期 6-12 月 | 8/31 | 500+ | 60+ | 1,000,000+ | 3 语言首页 + AEO schema 80%+ |

【关键节点 (per V2.0 daily plan + V3.5 战略 + K3 9/1 09:31 拍板)】
- D5-D12 验证窗 (9/5-9/12): 冻结中 (5 cron 监控 31 词 + 食品包頁 + D3 5 词)
- D8 GBP 提交 + 食品包頁新页 (9/8): K3 必亲自 + M3 落地
- D12 CTR 验证窗关闭 (9/12): 9/13 首批合批
- 9/13 首批合批: 31 词 + 食品包頁 + D3 5 词 + 3 段不足线 (1 commit 1 push 攒批)
- 9/15 月曆硬截止: 月曆 H1 强化 (6dcfbb67 已落)
- 9/16 M1 闸门: 周归因询盘 6 → 10/周
- 9/25 D25 ToB SOP 落地: 008 状态机 + WhatsApp 三问 + 2h/24h/48h
- 9/30 月度复盘: V2.0 战略 30 天冲刺表

【3 语言自然排名前 10 竞品实证 (per 联网搜索 9/1 10:15)】
- en: Vistaprint 8 标题 (Custom Stickers 60 字符长尾产品页 + Sheet Stickers 13 字符极简变体页, 0 数字钩子在 description / 价格区, 60-second checkout 2 字段表单)
- zh-hk: 香港本地 Bannershop / Marche Print / Hung Hing / C&C Joint 5/10 用纯品牌名, 0 数字钩子, 本地 B2B 标题太弱, 不跟随
- ja: 印刷.jp / しまうらプリント / ラクスル / プリントパック 9/10 无工艺修饰, 0 数字钩子, 8/30 v3.1 升级已超越
- Sticker Mule: 16M+ orders 92.79% 回购, 60-second checkout 2 字段表单
- 印刷业 SEO 基准 2026: serps.io 平均 organic CTR 1-3 名 15-30%, 转化率 1.5-3.5%

【K3 9/1 12:06 派活包 5 决策 (v6.4 cron 必跑清单)】
1. W1 zh-hk 类目页 meta refresh: 本 session 立即跑 (1 commit 1 push 攒批)
2. 食品包頁新页 2500 字: B 合并既有 food-boxes (per 70edfffa 8/31 已强化)
3. 3 段不足线 8/30 标题 (menus/banners/place-cards): A 9/13 验证期后首批合批统一修复
4. zprintpro-en-us-images/ 4GB: A 保持 working tree 现状 (per §0.27.3 永久排除)
5. D8-D14 7 篇选题: A 战略层 9/3 截止 + M3 9/8-9/14 落地 (D8 GBP K3 必亲自 9/8)

【数据来源】(§0.23 强制级, v6.4 新增)
- K3 9/1 12:06 派活包原文 (已校准 2026-09-01 12:06)
- K3 9/1 11:27 派活包 (9 角色综合 + 5 决策, 已校准)
- 9 角色综合最优决策 SSoT: docs/2026-09-01-k3-9role-v31-rewrite-decision.md (26KB)
- 9 角色战略主报告: docs/2026-09-01-k3-v3-strategic-master-report.md (41KB, §1 关键词分层 + §2 GSC 数据 + §3 转化漏斗)
- 9 角色综合深度分析: docs/2026-09-01-k3-v4-title-rule-deep-analysis.md (25KB)
- 5 cron SSoT v6.3 = 08438708 9/1 10:30 落, v6.4 升级同步 (1 commit 1 push 攒批)
- 当前实际状态: git rev-list 0 0 = a3ea8597 = origin_ssh/main (0 ahead 0 behind)
- D25 ToB SOP: docs/2026-09-01-k3-d25-tob-quote-sop.md (10.4KB)
- D8-D14 7 篇选题战略层 SOP: docs/2026-09-01-k3-d8-d14-blog-topic-strategy.md (13.4KB)
- 8/30 31 段 v3.1 base: 32001e17 commit + a3ea8597 commit (回滚 2bdacde3 v22 简化)
- 体检 log: .hermes/logs/title-v31-check-2026-09-01.md (9.6KB)
- GSC 8/31 v2 真实数据: `_gsc_read_v2_2026-09-01.py` 12 文件
- §0.30 v3 成熟度分级: 9 角色战略报告 §1.1



---

## 【2026-12-18 K3 授权新增 · 带钱词周表车道化 (执行层按最优推荐落地)】

**STEP W-WORDMAP（每周 GSC pull 后必跑, 排在 meta refresh 之前；2026-12-23 口径升级）**:
1. 本车道生成当日 GSC bundle 后（如 `docs/assets/<YYYY-MM-DD>/gsc-query-page-28d.csv`），运行:
   `python scripts/money-keyword-page-map.py --current <MM-DD或CSV路径> --previous <上一档MM-DD> --out docs/assets/<当日>`
   （不传参时脚本自动发现最新两档；现已支持 `MM-DD` 短日期与目录名解析，不会再把 `12-23` 拼成根目录文件报 FileNotFoundError）
2. 验收硬判据（不达标 = 本步 FAIL, 不得报 OK）:
   - 脚本 exit 0 且 selftest 基线不回退（`--selftest` **14/14**）
   - `ja-protective-keyword-page-map.csv` **固定 12 行**（固定保护词基线，缺行保留 `status=NO_VISIBLE_QUERY_ROW_NOT_ZERO`、曝光/位次为 null）；另有 `ja-dynamic-discovered-keyword-map.csv` 记录动态发现词
   - **首页词数与 T1/T2/T3/T4 KPI 只准引用 `query-page-analysis-summary.json` 的 `fixed_set_summary`**（zh 126 / en 213 / ja 12 固定成员跨窗可比；禁止再用不同成员动态 map 的 T1 行数跨窗比较——12-20 动态 en T1=15 中 7 词不在固定 213 内，固定 213 实为 9→10→11）
   - 重点词报告同时给 `query_weighted_position`（跨页加权）与 `main_position`（主承接页自身位次）；`synthetic_mm_pattern`（如 `190x260mm` 机械组合词）与 alipay 支付导航词单列，不进 SEO 效果归因
   - 报告必含: 三语 `fixed_set_summary` 的 observed/no_row/T1/T2/T3/T4、comparison rows、窗口起止与 `actual_data_end`、sha256
3. 产物归档 `docs/assets/<当日>/`（zh-hk/en money map + fixed-zh126 / fixed-en213 / ja 固定 12 行 map + en-category-opportunity-summary + comparison + summary JSON），与 GSC bundle 同批 commit。
4. 数据来源行（§0.23）: `GSC bundle docs/assets/<当日>/ (API service account, window <start>..<end>, actual_data_end <末日>)`。
5. 禁止: 手搓 CSV 行数（SOP-5 派生禁手搓）; 把 `NO_VISIBLE_QUERY_ROW_NOT_ZERO` 当零需求; 用 property 总量算 map 覆盖率; GSC 数据写入客户可见内容（§0.23.1）。

**首跑记录**: 2026-12-18 由执行层人手会话完成（docs/assets/2026-12-18/，窗 11-20..12-17，zh 136/en 221/ja 9，总量 3,096/83/22,995 与 manifest 吻合）；自 2026-12-25 周五起由本车道每周执行。

**STEP W-JA-GUARD（与 W-WORDMAP 同轮；2026-12-23 改为固定 12 词硬对账）**:
1. 读当日 `docs/assets/<当日>/ja-protective-keyword-page-map.csv`（现已由生成器保证**恰好 12 行**），基线名单来自版本化文件 `docs/assets/2026-12-13/fixed-keyword-baseline/ja-protective-keyword-page-map.csv`（与 `重要文件/2026-12-13/` 原件 sha256 相同）。行数 != 12 或词集不一致 = 数据门 FAIL。
2. 某词 `status` / `data_status` = `NO_VISIBLE_QUERY_ROW_NOT_ZERO` 时：按基线曝光判断（基线曝光 <15 的低展示词 = 方差, 不升级）；同一词**连续两窗 NO_ROW**（对照前一日/上一周五产物 status）才在 NEXT 升级为 P1 观察项，并写明 12-13 基线→当日的位次与可见性对照。
3. 动态新冒出的 ja 词在 `ja-dynamic-discovered-keyword-map.csv` 照实登记（只观察，不混进 12 保护词 T1 计算）。

**STEP W-GEO-GSC（与周复盘 GEO 项同轮，2026-12-23 新增）**:
1. 依据 Google 官方 AI features 文档（2026-12-02 更新）：GSC **Generative AI performance / Insights report**（query groups 与 impression share）是官方 GEO 度量；网站须被纳入 Search generative AI features；`llms.txt` 被 Google 忽略，不堆 FAQ schema、不建 fan-out 变体页。
2. 在 `GSC数据/` 查找 K3 新导出的官方 Generative AI / AI performance 文件（记录 sha256、导出日、窗口、query groups / impression share / 点击页）：有则作为 GEO 第一方基线与环比写进报告。
3. 找不到则写一行 `NO_COMPARABLE_BASELINE（待 K3 在 GSC 开启 Search generative AI features 纳入并导出 Generative AI performance 报告）`，**不用普通 WebSearch / SERP 冒充 GEO 引用**，不反复撞登录墙。若环境布尔存在 `PERPLEXITY_API_KEY`（绝不打印 key）可选跑 `python scripts/geo-perplexity-probe.py --apply` 作补充，无 key 不阻塞。

**GSC 供给自愈记录（2026-12-20）**: `scripts/fetch_gsc_data.py` 已内置模块级 UTF-8 守卫（GBK 控制台打印 emoji/CJK 不再 UnicodeEncodeError 崩整次 fetch; 修复 12-19 daily 轮 BLOCKED_DATA_SUPPLY 的根因）。本车道若再遇 fetch FAIL：先看 `docs/assets/<当日>/gsc-query-page-manifest.json` 的 `blocked_reason`，**不得用旧档冒充当日读数**；旧档只能标注 `latest available`。
