# 结果总线消费契约 — 执行层（deepseek 车道）每轮开工第一段必读

## 〇、STEP -2（2026-12-13 起强制，DSH 触发层专属）：先把证据链接上，再干活

> **为什么加这一段**：2026-12-09 20:20:47 起 Windows `\ZP-*` 五任务 Disabled（防双跑，既定设计），
> 真正触发层换成 DSH schedule 五实体。但 DSH 只把 prompt 投进一个会话，**不经过** `.hermes/cron-run/*.cmd`，
> 于是 12-10 / 12-11 / 12-12 出现「报告有、`run-context` 无、`lane.lock` 无、`lane-runs.jsonl` 0 行、host finalize 无」
> —— 内容交付是真的，证据链是断的。`lane-status` 已把这种日子单列为
> `CONTENT_DELIVERED_BUT_BUS_PARTIAL`（既不算 OK，也不算 MISSING）。

**每轮必须做（两条命令，一条开工一条收尾；失败也要做）** —— **5 条车道全适用：daily / weekly / blog / k3-review / cron-watchdog**：

```bash
# 开工（在决定今天做什么之前）：preflight + 抢锁 + 写本 lane 的 run-context
scripts\lane-bus.cmd start --lane <本车道名，如 ZP-daily-content>

# 收尾（写完当日报告之后、结束回合之前）：校验报告四字段 → 追加 lane-runs 行(trigger=dsh) → 释放锁
scripts\lane-bus.cmd finish --lane <本车道名>
# 显式失败（报告写 BLOCKED/FAILED 时）：
scripts\lane-bus.cmd finish --lane <本车道名> --verdict BLOCKED --reason "<一句话原因>"
```

> **解释器坑（2026-12-14 实测）**：在 DSH 车道会话里裸 `python`（uv trampoline shim）会 **spawn 失败**，
> 只有固定解释器可用。`scripts\lane-bus.cmd` 已内置固定解释器；若你坚持直接调 py，请用
> `py -3 scripts/dsh-lane-bus.py ...` 或 `C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe scripts/dsh-lane-bus.py ...`。
> **命令失败不等于不用做**：先换解释器再试一次；确实跑不了才写 `BUS: UNAVAILABLE(<原因>)`，不得静默跳过。
>
> **k3-review / cron-watchdog 特别说明**：这两条车道同样要 `start` + `finish`。12-13、12-14 两轮它们的报告四栏齐全、
> 内容交付成立，但 **没有 run-context / 锁 / 总线行**，所以 `lane-status` 只能给
> `CONTENT_DELIVERED_BUT_BUS_PARTIAL`，不能算完整自然轮。收尾不跑 `finish` ＝ 这一轮在盘面上不算完成。

**同日 GSC 三档（daily 车道，P0-002）**：除了 `gsc-query-page-daily.py`，同日还必须给 property / page / query×page
**三档 + manifest**：

```bash
py -3 scripts\gsc-three-dimension-bundle.py --date <YYYY-MM-DD> --days 28
```

manifest 会记录请求窗、**实际数据末日**（GSC 滞后 2–3 天，常早于请求窗末日）、SHA-256、双方法复算；
三档互为不同集合，**不得**算 coverage 百分比。

**判定口径**：

1. `start` 返回非 0（10=前置不过 / 11=锁被占用）→ **不调用内容工作**，直接写 `VERDICT: BLOCKED` + 原因 + `scripts\lane-bus.cmd finish --verdict BLOCKED --reason ...`。
2. `finish` 返回 6 = 当日报告缺失或缺 `VERDICT/CONSUMED/DELIVERED/NEXT`，或 `VERDICT` 不是 `OK/PARTIAL/NO_OP` —— **不得**用 AUTO-FILL 或补一行假记录绕过；先把报告写对。
3. 本脚本**不做 git commit/push**；车道会话在沙箱内同样**严禁执行 `git add` / `git commit` / `git push` / `safe-push.mjs`**（沙箱内 git 写 index / 跑 bash pre-commit 钩子必触发 `approval/asked`，headless 无人批准即永久冻结，12-25 weekly 与 12-27 blog 实证）。有文件交付时改为写交付清单 JSON（见 §十四），随后照常 `finish`；提交与推送统一由 host 非沙箱 `scripts/host-lane-finalize.py` 收口。
4. 收尾报告里必须多写一行：`BUS: started=<HH:MM> finished=<HH:MM> verdict=<OK|PARTIAL|NO_OP|BLOCKED|FAILED>`，
   下一轮 `run-context` 与 `dsh-reconcile-<date>.json` 才能把你这一轮和报告对上。
5. 若本机/沙箱连 shell 都跑不了（先换解释器重试）：在报告首段写 `BUS: UNAVAILABLE(<原因>)`，**不得**声称已写总线，也**不得**因此跳过业务 Flow。
6. 自检命令：`scripts\lane-bus.cmd status --lane <车道名>`；对账命令：`scripts\lane-bus.cmd reconcile --date <YYYY-MM-DD>`。

---

## 〇.五、2026-12-23 运行自愈、402 熔断与当前阶段口径（DSH 五车道最高执行优先）

> 为什么写在这里：DSH 工作区指令预算只有 65,536 bytes，`AGENTS.md`（约 228KB）在车道上下文里**被截断到前 65,142 bytes**，
> 尾部规则（含 §0.37 KPI 口径）车道默认看不到；而 DSH 内联 prompt 第 -1 步**全部强制全读本文件**。
> 所以长期执行铁律写进本契约或机器门禁，不靠往 AGENTS.md 末尾追加长文。

### 1. 锁、recover 与 checkpoint（不再被孤儿锁卡死，不再无痕吞掉崩溃）
- `lane.lock` 里的 `pid` 是 **preflight 子进程自己的 PID**，preflight 退出后该 PID 就不存在——**严禁用「PID 不存在」判定车道已死**。判断孤儿锁只看：锁年龄（>3600s TTL）+ `dsh-run-<lane>.json` ledger + `checkpoint-<lane>.json` + `lane-runs.jsonl` 是否已有该轮终态。
- `scripts\lane-bus.cmd start` 已在 preflight 前内置自动回收超 3600s 的未闭合锁：先向总线追加真实 `FAILED` 行（含 `fired_at` = 原轮开始时间、锁年龄、最后 checkpoint）并生成 `.failure.md`，再做 TOCTOU 原文校验后删锁。手工查看用 `scripts\lane-bus.cmd recover --lane <车道>`（不加 `--apply` 只预览）。**禁止手工裸删他人新鲜锁，禁止补写历史成功 bus 行，禁止 Enable Windows `\ZP-*`**。
- **checkpoint 进度纪律**：`start` 成功会自动写 `stage="started"`；GSC 三档拉取完成后跑 `scripts\lane-bus.cmd checkpoint --lane <本车道> --stage data_supplied --detail "<bundle date / actual_data_end>"`；选定本批任务后写 `--stage task_selected --detail "<card id / query>"`；push 后写 `--stage pushed --detail "<commit sha>"`；`finish` 自动写 `finished`。若上一轮中途崩溃/断连，本轮先读 `.hermes/logs/checkpoint-<本车道>.json` 继承断点，已完成步骤不重做。

### 2. 402 QUOTA 熔断铁律（模型已切换：只对「本轮自身真实 402」熔断，绝不对历史 DeepSeek 402 自锁）

> **【2026-12-25 11:22 最新拍板覆盖（K3 11:19 指令，凌驾下方所有旧模型描述）】**：K3 原话「5条定时任务车道用 Deepseek Harness 来执行就它做执行层吧，现在里面有钱，但是几天都没有执行了」。host 已于 **2026-12-25 11:22:18+08:00** 通过 DSH 官方 RPC `settings/update` 把五车道共享的 `agent-default-model` 切回 **`deepseek-official` / `deepseek-flash`（DeepSeek-V4.1-Flash）/ `reasoningEffort=high`**（与 12-20～12-23 切换前历史请求头完全一致），内存、`cordis.patch.yml`、`models/catalog` 三处一致；隔离 smoke 会话 `session-b9695725-08b5-4216-9fa3-f84c813562a2` 实测 `request/header` 为 `deepseek-flash/high` 且 `turn/end=completed` 无 402。
> - **余额实证**：官方 `/user/balance` 实测 `is_available=true`、`topped_up_balance=9.97 CNY`（全部充值余额，**仅 ¥9.97**，grant=0）。充值前余额为 0 是 12-21～12-23 连续 402 的根因；现余额已恢复。K3 拍板指定 DeepSeek 为执行层，覆盖 12-23「切 Kimi K3.2」的旧指令；下文凡写「当前默认 provider 非 deepseek-official」「kimi-coding/k3d2-flash」作为当前生效模型的句子，一律视为 12-23～12-25 11:22 期间的历史阶段描述。
> - **历史 402 不阻断（`lane-status.mjs` 已同步升级）**：`2026-12-25T11:22:18+08:00` 之前零余额时期的全部历史 402（含 12-21～12-23 的 `request_human` / `FAILED` 记录）已按充值恢复事实归类为 `retry`（`retry_after_days: 0`）。host 已重算 `lane-status.json`，7 天窗口 `recovery_plan.action` 只有 `modify_payload / none / retry`，**0 个 `request_human`**。车道不得再因历史 402 写 `BLOCKED`。
> - **切换后新 402 立即熔断且禁自锁重试**：本轮（`switched_at` 之后投递）若自身真实返回 402 / `QUOTA` / `Insufficient Balance`，立即写当日报告 `VERDICT: BLOCKED` 并 `scripts\lane-bus.cmd finish` 释锁，**禁止原地重试烧余额**；`lane-status.mjs` 会把切换后新 402 自动标回 `request_human` 阻止后续车道盲目扣费。
> - **预算省流提醒（余额仅 ¥9.97）**：避免把多 MB 的 GSC 原始 CSV 整文件读进上下文（用脚本聚合/筛选后再读摘要），不做无边界长循环工具调用。
> - **自然轮验收器已同步**：`node scripts/verify-k32-natural-run.mjs` 按投递时间 vs `dsh-provider-switch-state.json` `switched_at` 自动判定期望模型——12-25 12:05 起的自然轮期望 `deepseek-official/deepseek-flash/high`（12-24 历史 K3.2 轮复核仍按原口径通过），自检 **11/11 PASS**。机器状态文件 `.hermes/logs/dsh-provider-switch-state.json`。
> - **车道自身仍严禁**修改 `C:\Users\Administrator\.dsh\` 下凭据、provider 或 `agent-default-model` 配置；切模型只能由 host/主控按 K3 指令执行。Windows `\ZP-*` 继续保持 Disabled（真实触发层仍是 DSH 原生 schedule，切回 DeepSeek 不等于恢复 Windows 任务，切勿双跑）。weekly 卡 `TASK-20261225-WEEKLY-FIXED-SET-AND-GEO-GSC` 的 `approval_gate` 旧模型短语已同步更新。

- 根因取证（2026-12-23 已落 `.hermes/logs/2026-12-23-dsh-quota-incident-evidence.json`）：12-21～12-23 18:17 多条车道的 `deepseek-official / deepseek-flash` 返回 HTTP **402 `Insufficient Balance`（code `QUOTA`）**中断。
- **模型切换新事实（K3 2026-12-23 21:07 拍板，已在线生效）**：DSH 桌面进程（desktop profile）默认模型 `agent-default-model` 已切换为 **`kimi-coding` / `k3d2-flash` / `reasoningEffort: low`（K3.2 Flash 标准思考）**，走 Kimi 订阅网关 `agent-gw.kimi.com/coding/v1`（不消耗 DeepSeek 余额）。`lane-preflight.py --runtime dsh`（本总线 `lane-bus.cmd start` 调用方式）已实测跳过 Windows wrapper 专用的 DeepSeek key/模型检查。
- `lane-status.json` 用多帧 zstd 解压目标会话日志识别 `turn/end`：投递后非额度零执行记 `MISSING`（notes 含 `DSH_DELIVERED_ZERO_EXECUTION`）；只有「有同日真实报告但缺 bus」才是 `CONTENT_DELIVERED_BUT_BUS_PARTIAL`。
- **历史 DeepSeek 402 不阻断本轮（2026-12-24 修订）**：切换时点（2026-12-23 21:20 +08:00）之前产生的 `deepseek-official` 402 `FAILED` / `request_human` 记录属**已被模型切换策略解除的历史事实**。`lane-status.mjs` 在检测到当前 DSH 默认 provider 非 `deepseek-official` 时，已把这类历史 402 的 `recovery_plan.action` 自动归类为 `retry`。**车道不得再因 `lane-status.json` 里存在这类历史 402 或 `problems` 含旧 `FAILED` 而自行写 `BLOCKED` 收尾**——本轮照常按优先级执行验收/复盘/允许的 bounded 工作（同时严守冻结窗与 K3 未拍项门禁）。仍禁止修改 `C:\Users\Administrator\.dsh\` 下凭据或 provider 配置。
- **当前轮真实 402/额度错误仍熔断**：若**本轮自身**在运行中真实返回 402 / `QUOTA` / 模型额度错误，立即把已完成部分写入当日报告（`VERDICT: BLOCKED`）并 `scripts\lane-bus.cmd finish` 释放锁收尾，**禁止原地反复重试烧额度**。

### 3. 任务来源与幂等（修 T1/T2 拿不到卡的结构性原因）
- 除 `strategy-task-queue.json`（`READY` + 本车道 `owner_lane` + `approval_gate_satisfied=true`）外，daily 每轮还要读**最新一期 `ZP-k3-review` 报告中的 T1／T2／T3 bounded 卡**与 `docs/assets/2026-12-23/next-stage-task-cards.json`（及最新主战略报告的任务表）。报告里的 T2/T3 若写明 D7 后启动，先按只读/SCHEDULED 理解，绝不在到期前改 `src/`。
- **幂等已完成项**：`daily-20261224-fix-queue-actual-data-end-caliber`（T1）已于 2026-12-24 12:2x 由 host 完成并复算通过（`actual_data_end=2026-12-22`、`requested_end_date=2026-12-23`）；后续车道遇到该 T1 只做只读断言并写 `ALREADY_DONE`，不得重写脚本或再生成无关 diff。K3 新 T2 `TASK-20261230-CERT-GENERIC-FAQ-TRUTH` 与 T3 `TASK-20261230-RUSH-EN-JA-LOCALE-FAQ-I18N` 已登记为 **SCHEDULED、approval_gate_satisfied=false、next_check=2026-12-30**，车道不得自行提升为 READY。两者已做只读函数级收敛，严格按卡内 `write_scope` 与 `pre_execution_notes` 执行：T2 只在 `page.tsx` FAQ 合并与 `ProductPageV9` `conv` 选择对 certificates 做专属排除（2 条专属 FAQ 保留、school orderFlow 隐藏），禁止全局改共享 FAQ；T3 第一阶段只修 `getRushFaqs(locale)` 同源可见 FAQ 与 schema，不在同批混入整页正文 i18n，也不原样恢复 00e4e6ec 前的旧硬时效句。只读证据：`docs/assets/2026-12-24/cert-faq-d7-prep-audit.json`。
- **任何卡动手前必须先做「线上是否已完成」幂等核验**：线上目标串/结构探针已 PASS → 在报告记 `ALREADY_VERIFIED_LIVE` 并跳过，绝不重做。2026-12-23 人手会话已提交 T1/T2（R1–R7/R9 真值与语种残片 + O1–O5 schema/H1/canonical/hreflang），上线前车道不要同时改同一批文件；上线且探针 PASS 后所有车道均按 `ALREADY_VERIFIED_LIVE` 关闭。
- **2026-12-24 存量 5 张 11 月 `READY` 卡冻结避让与幂等护栏**：`strategy-task-queue.json` 中 `status == "READY"` 的 5 张 2026-10/11 旧卡不得被车道直接照单全收——
  ① `ASSET-20261030-PACKAGING-PROCUREMENT-ASSETS` 已于 2026-12-24 线上精确组件标题核验 **4/4 PASS**（`paper-bags`/`books`/`educational`/`posters` 均渲染完整资产标题），属 `ALREADY_VERIFIED_LIVE`，**必须幂等跳过、禁止重建**；
  ② 其余 4 张（`FIX-20261030-BLOG-CERT-PHRASES`、`FIX-20261125-SMALLBATCH-WORDING-RESIDUAL`、`FIX-20261125-G1-DIRECT-ANSWER-BLOCKS`、`FIX-20261126-DOUJIN-SEMANTIC-FIX`）涉及 `food-boxes`/`a2-posters`/`transparent-stickers`/`small-batch-stickers`/rush 等正在跑 12-22/12-23 批次 D7 或处于 HOLD 保护态的页面——**在 2026-12-30 批次 B D7 门控解除且 K3 复核前，车道只做只读幂等核验并在报告标 `SKIPPED_DUE_TO_D7_FREEZE_WINDOW`，绝不修改其 `src/` 文件**（各卡 `result` 前缀已写明）。`status` 保持 `READY` 不变属 host 记账，不构成允许提前改 `src/` 的授权。
- 标记 `PROPOSED_NOT_QUEUED` 或 `WAITING_K3` 的卡不得自行执行；W1 支付正文措辞、W2 价格锚（如 `$0.05` 与 `0.32` 冲突）未拍板前禁止改；R8 的 `$0.05` 任何车道不得当普通 bug 顺手改。

### 4. 带钱词与首页词数 KPI 铁律（纠正 12-20「en T1 9→15」伪信号）
- 统一命令（现已支持短日期）：`python scripts/money-keyword-page-map.py --current <MM-DD或CSV路径> --previous <上一档MM-DD>`；`--selftest` 基线 = **16/16**（2026-12-25 起含 2 项 /guide/ 目标归一化自检）。
- **首页词数与 T1/T2/T3/T4 只准引用 `query-page-analysis-summary.json` 的 `fixed_set_summary`**（固定 126 / 213 / 12 词成员不变；缺行保留为 `NO_VISIBLE_QUERY_ROW_NOT_ZERO` 计入 `no_row`，绝不踢出词集缩小分母）。动态 `*-money-keyword-page-map.csv` 行数随 `min_imps` 过滤与入池规则波动——**禁止**拿不同成员表的 T1 行数跨窗比（实证：12-20 动态 en T1=15 里有 **7 个词不在固定 213 内**；固定 213 同期 T1 为 9→10→11）。
- `ja-protective-keyword-page-map.csv` 现在**固定输出 12 个保护词行**（含 `status` / `data_status` = `NO_VISIBLE_QUERY_ROW_NOT_ZERO` 的缺行，曝光位次留 null 不伪造 0）；W-JA-GUARD 对照版本化基线 `docs/assets/2026-12-13/fixed-keyword-baseline/`。另有 `ja-dynamic-discovered-keyword-map.csv` 记录新冒出的 ja 词，只作观察不入保护词基线。
- 每个重点词必须同时区分 `query_weighted_position`（跨页查询加权位次）与 `main_position`（主承接页自身行位次，如 `食品包裝印刷` 跨页 17.74 但 food-boxes 自身行 13.63、Blog 行 7.97）。
- `synthetic_mm_pattern=true`（如 `190x260mm` 毫米机械组合查询：en query×page 中 12-13 为 105 行/707 曝光，12-22 与 12-23 已整批归零，且 12-22 bundle 抓取早于当日 12:35 的任何人工上线，证明是外部查询源变化而非 SEO 效果）与支付工具导航词（`alipay flash collect`、`flash collect alipay` 落 payment-methods 页）**单列、不进 SEO 效果归因词池、不据此建页或改 title**。`en-category-opportunity-summary.csv` 的 `visible_queries`（全部可见词，含低展示与规格词）与新增的 `mapped_queries_in_map`（入带钱词 map 的词数）是不同集合，不得混比。
- 复测节奏：2026-12-22 上线的 P1-2…P2-5 在 **12-23 GSC（actual_data_end=2026-12-21）里一个完整天都没覆盖**——既不能宣称已见效，也不能判失败。统一 D7=**2026-12-29**、D14=**2027-01-05**、D28=**2027-01-19** 复测。12-23 上线的批次自部署日起 D7/D14/D28。窗口到期前不改 title/meta/H1/结构变量（只修已证实的真值/schema 硬伤并记录 confounder），`INTENDED_HOLDS` 不动，冻结 title 不动。

### 5. KPI 口径（K3 §0.37 显式下沉到车道可读位置）与线上探针纪律
- **自然搜索 KPI = GSC 点击、曝光、CTR、平均排名 + 固定词集带钱词首页词数（pos≤10）与关键词行数**。property（date 维度）、page、query×page 三层指标**分开报告、绝不互算覆盖率**；`actual_data_end` 与请求窗末日分开写；`en` 是语言站不是国家过滤（没有 `country`×`page` 数据时不得说「美国用户搜索习惯如何」）。`NO_VISIBLE_QUERY_ROW_NOT_ZERO` ≠ 0 需求。
- **不再向 K3 请求 GA4、008、询盘台账或订单/ROI 对齐拍板**。weekly 内联 prompt 中「主指标是每周合格询盘数」按 K3 §0.37 调整为：业务终态参考（无人工台账写 `UNKNOWN`、不作每周验收阻塞项）；**每周执行与排名验收 KPI 以 GSC 点击/曝光/CTR/平均排名与固定带钱词首页词数为准**。主链路（搜索/AI → 落地页 → 规格与预期管理 → WhatsApp/邮件/报价表单 → 合格询盘 → 人工报价 → 人工确认订单 → 线下收款）的 CTA 预填与可到达性仍照常检查。
- **线上探针 UA**：HTTP 请求统一带 `Mozilla/5.0 (compatible; ZP-TruthAudit/1.0)`——默认 Python-urllib UA 会拿到 HTTP 200 的 Cloudflare `Just a moment...` 假页。判断字符串命中须区分主内容 vs 页脚/related 卡片等共享区；FAQ schema↔可见文字须逐条比对。git 提交与 push **仅由 host 非沙箱 `scripts/host-lane-finalize.py` 执行**（走精确 pathspec 与仓库门童，push 只走 `node scripts/safe-push.mjs`，绝不 `--no-verify` 或 raw `git push`）；DSH 车道会话内禁止执行任何 git 写操作。

### 6. GEO 官方第一方基线（W-GEO-GSC）与 P2-5 指纹轮换
- 依据 Google 官方 AI features 文档（2026-12-10 更新）与 GSC Generative AI performance report 官方说明：① SEO 在 Google Search 仍适用，重视独特、非商品化内容；② 不需要 `llms.txt`、特殊 AI schema、机械 chunking 或为 fan-out 变体批量造页；③ 官方报告提供 **clicks / impressions / CTR**，维度为 **Pages / Countries / Dates / Devices**，可导出。该报告与传统 `query×page` 位次表是不同数据集，**不得相加、互替或冒充逐词排名**。
- 每周五 weekly 查找 `GSC数据/` 下 K3 导出的官方生成式 AI 报告（文件名含 `Generative` / `Generative AI` / `AI performance` / `gsc-ai` / `Insights`，且为近期新增文件）：找到则记录文件名、sha256、窗口、点击／曝光／CTR、Pages／Countries／Dates／Devices 维度与导出范围作为 GEO 官方基线与环比；Insights 的 query groups / impression share 可另列，不能与逐词排名混算。找不到则诚实写 `NO_COMPARABLE_BASELINE（等 K3 从 GSC UI 导出官方 Generative AI performance 报告）`，**每轮最多一行提醒**，不用普通 SERP / WebSearch 冒充 AI 引用，也不反复撞 Perplexity/Copilot/AIO 登录墙。若环境中布尔存在 `PERPLEXITY_API_KEY`（绝不打印 key），可选跑 `python scripts/geo-perplexity-probe.py --apply` 作第 4 方补充，无 key 不阻塞。
- P2-5 指纹轮换：每周五先跑 dry-run `node scripts/rotate-copy-fingerprint.mjs`（不加 `--apply`）查看输出是否需要轮换；需要则写进报告交 daily/host 在写窗口执行 `--apply`，weekly 自身不改 src。

### 7. 优先级队列消费与递归学习门（2026-12-24 起；五车道共用）
- 每轮消费当日最新 `docs/assets/<YYYY-MM-DD>/priority-action-queue.json` 前，先核对其 `source_window`（requested window）／`actual_data_end`／`requested_end_date` 与原始 CSV SHA-256。`actual_data_end` **必须**取同日 `gsc-bundle-manifest.json` 的 property `actual_data_end`，并与 property CSV 最后日期及 SHA 交叉核对；`requested_window.end_date` 只是请求截止，绝不能冒充 actual_data_end（2026-12-24 实例：请求到 12-23，实际 property 数据止 12-22）。缺 bundle 时生成器 fail-closed，不回退。同日缺失时可运行 `python scripts/build-priority-action-queue.py --date <YYYY-MM-DD> --previous <上一数据日>` 生成，禁止拿旧窗口冒充新证据。
- 每个词必须同时读取跨页 `cross_page_position` 与目标页自身 `main_page_position`，并保留 `observed_main_page` 与 `target_url` 的区别。`authority=ANALYSIS_ONLY_NOT_EXECUTION_APPROVAL`：**队列分类、READY 或报告建议均不等于改页面授权**。
- 冻结期只读；每轮每页最多一个变量。报告必须回写 `query / target_url / action / evidence / eligible_after / next_retest`；缺 `eligible_after` 或未过 D7／K3 门，只能 `HOLD / OBSERVE / SCHEDULED`。
- `NO_ROW` 不等于零需求；曝光 `<10` 只能 `OBSERVE`，即使 pos≤10 也不得 SCALE。深位大词进入 DEPTH，不能用一次 title 修改替代整页竞争力工程。
- Blog 按「首页桥接／全簇深位／信息意图」三分型处理；不删 Blog、不把 Blog canonical 到 PDP。食品包装已有链接数量不得再当缺口，优先判断采购／比价桥是否真正帮助询价。
- 索引发现与排名分开：IndexNow 仅是已支持搜索引擎的 URL 变更通知，不保证抓取、索引或排名；Google 排名证据只认同窗 GSC。技术上线、GSC 复测、GEO 报告和业务询盘分别验收，任何 CTA／支付页访问不得写成询盘或订单。
- **内联 prompt 旧口径覆盖（防止新模型按旧句自我误拦）**：① `ZP-k3-review` 内联 A 项的「Task Scheduler／wrapper」在 DSH 触发下应读作「DSH schedule lastDelivery + 目标会话 request/header／turn end + lane-runs + 当日报告」；内联「GSC 无新档」中的三檔以当日 API 包为优先事实，`GSC数据/` 旧 xlsx（如仍停在 12-06）只代表 UI 导出未更新，**不得单独作为 BLOCKED／NO_OP 停止条件**。k3 无新 UI 导出时继续完成线上只读探针、队列／冻结门复核与 learning ledger 证据审计，报告如实写 `NO_COMPARABLE_GEO_BASELINE`／`UI_XLSX_STALE`。② `ZP-blog-deepfix` 内联候选列表只是候选示例，不是写授权；凡在 `cohort-experiments.json`、`flywheel-learning-ledger` 或共享契约中仍属活跃复测／D7 冻结／HOLD 的页面（含 `design-file-specs` 到其既有窗口结束、`food-packaging-printing-guide` 在 12-30 门控前、以及已标 `SKIPPED_DUE_TO_D7_FREEZE_WINDOW` 的页面）一律不得改 `src/`。没有非冻结、真值清楚且允许单变量的一篇时，写证据充分的 `NO_OP`／`HOLD`，禁止为了「每周一篇」硬选示例 URL。
- **K3.2 Flash 自然轮验收统一入口**：只读运行 `node scripts/verify-k32-natural-run.mjs --date=<YYYY-MM-DD> --lane=<车道>`（自检加 `--selftest`，基线 **10/10 PASS**）。只有五项全过且退出码 0（`VERIFIED_PASS`）才可称自然轮通过：投递后目标会话最新 request/header 为 `kimi-coding/k3d2-flash/low`、当日有效 bus run（OK/PARTIAL/NO_OP 且非 AUTO-FILL）、当日报告四字段完整且非 AUTO-FILL、对应 DSH delivery 与目标 session、收尾锁已释放。退出码 3 是未到期／宽限期／运行中，不得写成失败或成功；隔离冒烟测试永不替代自然轮。**2026-12-24 晚三项兼容修正已落地**（commit 见本地 git log）：① `cron-lanes.json` 中 watchdog 排在顶层 `watchdog` 对象而非 `lanes[]`，`expectedStartFor` 已兼容两种结构（修复 watchdog 误报 `NOT_DUE_TODAY`）；② `lane.lock` 是全局互斥锁，若前序车道已 finish、锁被后续车道（如 18:17 daily）合法持有，`lock_note=lock_now_held_by_other_lane:<lane>` **算前序车道已释放**；仅当锁仍属本车道或持锁方未知时才判 `lock_release.ok=false`，且宽限期内本车道自锁仍持有时状态为 `RUNNING_OR_AWAITING_REPORT`（exit 3），不判 `FAILED`；③ 车道 shell 的 `node` 若缺 `zlib.zstdDecompressSync`（daily 12-24 报告实测遇过 exit 2 ERROR），脚本会自动探测支持 zstd 的 Node 二进制（含 `KIMI_DESKTOP_RUNTIME_NODE`/`Kimi.exe`，以 `ELECTRON_RUN_AS_NODE=1` 调用），在**单个外部子进程**内批量解压全部 zstd 帧；也可显式设环境变量 `ZP_K32_VERIFY_NODE=<支持 zstd 的 node 路径>`。
- **12-24 K3.2 Flash 已完成自然轮验收结论（供后续车道消费，勿重复验收改写历史）**：12-24 三个到点自然轮全部 `VERIFIED_PASS`（exit 0，机器 JSON 在 `docs/assets/2026-12-24/`）——12:05 `ZP-k3-review`（`k3d2-flash/low`，12:05:06→12:16:01，`PARTIAL`）；18:07 `ZP-cron-watchdog`（投递 +0.245s，18:07:05→18:09:26，`PARTIAL`，距 daily 窗提前 7 分钟以上释锁，证据 `k32-natural-run-watchdog-verification.json`）；18:17 `ZP-daily-content`（18:17:11→18:19:22，合法 `NO_OP` 收尾，bus run `ZP-daily-content-20261224T181922-11404`，零 src、零 push，已只读确认 `priority-action-queue.actual_data_end=2026-12-22` 为 `ALREADY_DONE` 语义、5 张 READY 卡均无 `approval_gate_satisfied=true` 且受 D7 冻结避让，证据 `k32-natural-run-daily-verification.json`）。说明 `daily` 内联 C 要求 `status=READY` 且 `approval_gate_satisfied=true`，当前没有合格 READY 卡时写证据充分的 `NO_OP` 是**合法验收通过**，不得为了「必须有产出」而自批 READY 或硬改冻结页。
- **精确非重叠窗口复测与日历 D7 防抢跑（2026-12-24 host 实测增补，五车道共用）**：
  - **PT 切日与真实上线时间**：GSC `date` 维度按 `America/Los_Angeles`（Pacific Time）切日（12 月 PST=UTC-8，比北京时间晚 16 小时），发布滞后约 2–3 天；某页面的首个完整后测 PT 日 = 最后一次触及该页的 CF `completed_at` 转 PT 后的**次一 PT 日历日**（不是上海提交日，也不是统一套 `deployed_date`）。git ancestry + `push-events.jsonl` + GitHub CF check-run 实证：P2-1b/P2-3 等 7 个 src 提交（`1f754584`/`031e73dc`/`3d57624d` 等）虽在 12-22 晚 commit，却随 `0dbdb735` 到 **12-23 12:26(+08)** 才首次 push（CF `12:28:26` 上线）；`00e4e6ec`（`e87581ad`，CF `12-23 20:09:55` 上线）又二次改动了 rush service、books 分类 FAQ schema、en stickers 与 food-boxes FAQ/body。因此多数页面清洁后测起点 `S = 2026-12-24 PT`，7 个完整 PT 后测日 = `12-24..12-30`，lag2 最早满窗日约为 **2027-01-01**（catalog PDP `S=12-22` 约 `12-30`、custom-calendars PDP `S=12-23` 约 `12-31`）；**12-29／12-30 当天 GSC 通常只有 4–6 个完整后测 PT 日，不能做完整 D7 判定**。
  - **统一工具**：注册表 `scripts/cohort-exact-experiments.json`（10 个实验，含 CF 时间、PT 换算、watch_queries 与 confounders），脚本 `scripts/cohort-exact-window-retest.py`（自检 `--selftest` 基线 **20/20 PASS**）。正式复测命令（裸 `python` shim 失败时用 `py -3` 或 `C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe`）：`python scripts/cohort-exact-window-retest.py --run --all --days 7 --start-mode clean`。离线窗口计划：`--plan`（可加 `--plan-out <json>`）。
  - **退出码与防伪造纪律**：① exit 0 = `actual_data_end`（API 实时 `date` 最大值与同日 bundle 交叉取 min）已覆盖 post 第 N 个完整 PT 日，窗口等长且零重叠，`methods_agree=true`，只输出 `DIRECTION_IMPROVING / DIRECTION_DEGRADED / DIRECTION_MIXED`（或路由检查 `CHECK_ROUTING_LOSS`），**永不输出 SCALE**；② **exit 4 = `MEASURE_INCOMPLETE_WINDOW`** → 只能写 `DATA_NOT_YET_COMPLETE` 只读说明，严禁用 `--data-end` 伪造 `actual_data_end`（脚本强制忽略高于实测值的上限），严禁把 `--allow-partial` 当放行令（该参数仅供数据供给检查 exit 0，`decision` 仍恒为 `MEASURE_INCOMPLETE_WINDOW`、绝不给方向），严禁拿滚动 28d 窗差值冒充 D7 结论；③ exit 3 = `INVALID`（双方法不一致或 property 全局日期缺口），exit 2 = 参数/鉴权/API 拉取失败。产物默认写 `.hermes/reports/exact-retest-<date>/`（原始 pre/post CSV + 每实验 JSON + `summary.json`）。
  - **队列同步变更（host 已落盘，`strategy-task-queue.json` 现 90 卡、READY 仍 5）**：
    - `TASK-20261226-CERT-GUIDE-TRUTH-AND-MOQ-ALIGN` 已 `DONE`（`ALREADY_VERIFIED_LIVE`）：证书 Blog 无源比例/价格串线上 0 命中、PDP 锚文本在位（host 证据 `docs/assets/2026-12-24/cert-guide-already-live-host-verify.json`，实际 12-23 已上线）。**12-26 所有车道禁止再改 `certificate-printing-guide` 正文**；其复测按真实 12-23 部署锚点，不按旧卡假定 12-26。
    - `TASK-20261226-AEO-SPEC-CTR-CALENDAR-PAPERBAG`（**2026-12-25 晨已由 host 预放行为 `READY` 且 `approval_gate_satisfied=true`**，`next_check=2026-12-26` 为硬执行日下限；详见文末 12-25 晨同步块）`write_scope` 已收窄为**只改** `src/data/blog-data/en.json` 的 `calendar-printing-guide` 一个条目正文模块 + 单向链接到 **`/en/blog/calendar-sizes-print-reference/`**（原卡写的 `calendar-sizes-reference` 不存在，照写会造 404；也不得同轮改第二篇，防违反「每周一篇单变量」；不动 blog title/meta 字段）。`SCHEDULED` 卡到期后由 host/主控翻 `READY` + `approval_gate_satisfied=true`，或由最新 k3-review 报告以明确 bounded T 卡点名放行，lane 不得自行改状态。
    - `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE` 与 `TASK-20261230-RUSH-EXACT-QUERY-BRIDGE` 的 `next_check` 均已改为 **`2027-01-01`**（前者为 food-boxes G2 第 3 批顺序门 + `EXP-1223-FOODBOX-TRUTH-PDP` 满 7d exit 0 门；后者避免在 P1-2 rush `EXP-1222-RUSH-SVC` 满窗前改 `即日印刷` Blog→服务页路由变量；均须 K3/主控放行或明确书面豁免）。
    - 新增 2 张 `SCHEDULED` 且 `approval_gate_satisfied=false` 卡（均 `next_check=2027-01-01`、`owner_lane=ZP-weekly-meta`）：`TASK-20270101-CERT-ZH-TSV-META-SINGLE-VAR`（只改 TSV `SEO描述(ZH)`）与 `TASK-20270101-CERT-EN-4DAY-PROOF-TITLE`（只改 TSV `SEO标题(EN)`，候选 `Certificate Printing | 10 MOQ $2.76 | Custom | ZprintPro` 当量 56 OK，**候选文案均待 K3 拍板**，不得自行替换后上线）。源头文件 `zprintpro-sku-seo-data.csv` **扩展名是 .csv、实际为 TAB 分隔 TSV**，必须走 `node scripts/csv-to-sku-seo.mjs` dry-run 全过再 `--apply`，禁手搓派生 TS。en title 批**严禁同批改 en meta**（en meta 的 `Free 4-hour proof`/`DHL 2-4 days` 另批处理）。
    - **证书同 URL 变量互斥**：`TASK-20261230-CERT-GENERIC-FAQ-TRUTH`（去证书页泛用 50–100 FAQ 与 school orderFlow，涉三语 certificates PDP）与上述 zh meta / en title 卡触及同一 URL。未声明不得同一 push 合并上线后宣称单变量；host/K3 须显式选择串行（间隔 ≥7 个完整 PT 日重算窗口）或明示 `coupled_multi_variable` 只做方向判读。
    - `TASK-20261223-VERIFY-T1T2-AND-1215-1222-D7` `next_check` 已改 `2026-12-29`（只读检查点）：其 T1/T2 线上独立验收已由 k3-review 12-24 完成，剩余仅为到期后的精确窗口复测。
- **2026-12-24 晚主链路询盘入口真值审计后的队列同步与车道禁改护栏（host 已落盘，`strategy-task-queue.json` 现 94 卡、`READY` 仍 5 且 5 张 `approval_gate_satisfied` 全 false）**：
  - **四张新增卡全部 `status=SCHEDULED`、`approval_gate_satisfied=false`，车道一律不得自行执行或升 READY**【**2026-12-25 晨订正**：以下第 1–3 条所述卡已于 12-24 晚获批上线并全部转为 **`DONE_DEPLOYED`**，这三条仅作拍板前历史快照保留，严禁据此拦截线上已生效修复或重复建单重做；仅第 4 条 C109 会后常青卡仍为有效 `SCHEDULED` 门禁】：
    - `TASK-20261225-RUSH-FORM-API-CONTRACT-REPAIR`（`next_check=2026-12-25`，`write_scope` 仅 `src/components/services/RushCtaForm.tsx`）：rush 页内询价表单 POST `/api/quote` 的前端 7 个字段与后端 `QuoteRequestSchema` 10 个必填字段**交集为 0**，按代码必返 HTTP 400 且 catch 只弹 alert 丢弃已填资料（`company` 输入也未进 payload；`/api/quote` 本身不发 Resend 邮件）。修复方案为照 `QuoteForm.tsx` 走 Supabase `quotes` + `/api/quote-notify/` + 失败 `generateQuoteSheetLink` 带全资料 WA 兜底，零可见文案/H1/title/meta 变化。**须 K3 功能断链豁免一句话批准或 2027-01-01 窗口放行**；禁止任何车道向生产 `/api/quote`、`/api/quote-notify/` 自发测试 POST 制造假询盘。
    - `TASK-WA-GENERIC-PREFILL-LABEL-LEAK`（`next_check=2026-12-25`，仅 `Header.tsx`/`Footer.tsx`/`HotProducts.tsx`/`CategorySidebar.tsx`/`WhatsAppFloat.tsx` 中泛用 WA 调用的伪 `productName`）：实测 42/42 页全页 WA 链接含 `Site Header WhatsApp CTA`、`Mobile Footer WhatsApp CTA`、`Category Sidebar WhatsApp CTA` 等技术标签，污染客户将发送的询盘首句与内部 `hasContext`/`sku=` 归因。**未获 K3 豁免前，任何车道禁止顺手改上述全局组件的 `productName` 或 `src/lib/whatsapp.ts`**（防与 D7 及车道批撞车）。
    - `TASK-20261228-C109-PREEVENT-EXPECTATION-GATE`（`next_check=2026-12-28`）：官方一手页核实 C109 会期 **2026-12-29（火）～12-31（木）**（サークル 10:30–16:00，東 4～6 ホール因改修停用），12-24 距开幕仅 5 个日历日而页面自身写标准生产 5–7 工作天 + DHL 2–4 天。已合并关闭过期卡 `FIX-20261126-C109-SEASONAL-DIRECT-ANSWER`（原 `next_check=2026-11-27` → `CLOSED_SUPERSEDED`）。**C109 临期提示只准 K3 在路径 A（豁免加临期条件说明）/路径 B（只出客服 SOP 不改页）二选一后执行，车道不得自选路径 A**；2026-12-31 会期结束后路径 A 自动失效。
    - `TASK-20270104-C109-POSTEVENT-EVERGREEN-HANDOFF`（`next_check=2027-01-04`，2027-01-04 前只读）：官方同页载 C110 为 **2027-08-14～15**、サークル申请期 **2027 年 2 月左右**，1 月中下旬即有 C110 印刷搜索需求；会后按只读盘点→K3 拍板推进 C109 URL 常青过渡，严禁改 URL slug 或乱 301。
  - **既有 rush 两张 i18n 卡已补证据（`status`/`next_check`/`write_scope`/`approval_gate` 均未变）**：`TASK-20261230-RUSH-EN-JA-LOCALE-FAQ-I18N`（12-30 D7 门）仍只修 FAQ 同源；`TASK-20270106-RUSH-EN-RESIDUAL-BODY-I18N`（2027-01-06 且前置 FAQ 上线满 7 天门）`pre_execution_notes` 已补充：除 FAQ 外 6 个非 FAQ 组件（RushHero/Timeline/Capacity/PriceTable/CtaForm/Floating）均忽略 `locale`、10 处 `data-locale="zh-hk"` 硬编码、`RUSH.whatsapp` 硬编码病句 `我想詢即日印刷`（漏「諮」且三语发中文）、`page.tsx` 底部硬编码 `/zh-hk/` 链接块。**en/ja H1（现为中文粤语句）不在正文卡默许范围内，H1 改动须 K3 另发独立单批批准，zh-hk H1 始终冻结**。
- **2026-12-24 晚 SEO 技术地基 + 钱词多 URL 路由审计后的队列同步（host 已落盘，`strategy-task-queue.json` 现 97 卡、`READY` 仍 5 且 5 张 `approval_gate_satisfied` 全 false）**：
  - **可复用只读审计器** `python scripts/seo-foundation-audit.py`（自检 **15/15 PASS**，HTML 与链接状态双缓存，`--selftest` / `--run`）。本轮 117 个高流量承接页实测：FAQ schema↔可见问答不一致 0、hreflang 非 200/跳转/非 canonical/缺回链全 0、真实 `<main>` 内链 404 = 0、title 品牌分层错配 0、Product `aggregateRating` 0、schema 电话与 Shenzhen 地址真值全过；固定词表口径交叉核对 zh126（125/125 有行词）与 en213（106/106）的 main page/imps/clicks **100% 一致**。
  - **新增 3 张 2027-01-01 门禁卡（全部 `SCHEDULED`、`approval_gate_satisfied=false`，车道不得自升、不得在到期前改 `src/`）**：
    - `TASK-20270101-ZH-BLOG-META-LEGACY-SHADOW-TRUTH`：根因已实锤——`src/app/[locale]/blog/[slug]/page.tsx` `getPostData` 的 description 优先序为 `legacyPost?.description || jsonEntry?.description || ...`，导致 `page.tsx` 内联旧字典 `posts['zh-hk']` 中 **25 个英文 description** 盖过 `blog-data/zh-hk.json` 已写好的繁中 description（Node `vm` 运行时求值 + 13/13 线上 SSR 逐字命中；25 URL 页级 28d 合计 **3,283 曝光 / 34 点击 / CTR 1.04%**）。**门童 #20 审 JSON 却被 legacy 遮蔽，属已知盲区；任何车道在卡到期放行前不得顺手改 `getPostData` description 优先级或这些 Blog 的 `description`**。卡内已写清「清洁谓词 + 仅修点名 JSON description」防止放出被遮蔽的 `100-多個`/`超過多年` 残迹，且对 12-23 改过 content 的 `poster-printing-guide`、`certificate-printing-guide` 设 content D7 隔离门（未先完成其 content D7 读数则从首發排除）。
    - `TASK-20270101-JA-BLOG-META-500DUO-ARTIFACT-FIX`：仅修 `blog-data/ja.json` 的 `cosmetic-card-boxes-gang-run-japan` 一个 `description`（线上实抓含中文语感的 `500-多個`；日文 `型代不要` 是合法用语不得误删）。
    - `TASK-20270101-BLOG-INTERNAL-LINK-LOCALE-PREFIX-DIRECT`：仅改 5 篇 Blog `content` 中已核对的精确 `href` 字面量（`/quote/` 无 locale 前缀会被 301 到 `/zh-hk/quote/`，en/ja 博客读者点报价链被送进中文报价页；根因是 `getPostData` 只自动补 `/product/`、`/category/` 前缀不补 `/quote/`）；目标直达 URL 已验证全 200，与上述 meta 卡 slug 集合**交集为 0**。
  - `TASK-20261230-RUSH-EXACT-QUERY-BRIDGE` 仅 `evidence` 追加池外同簇小流量词 `急件`（14 曝光，Blog pos 9.11 / 服务页 32.0）与 `特急印刷`（12 曝光）观察说明，`status`/`next_check=2027-01-01`/`write_scope`/`approval_gate` 均未变。
  - **不建重复卡的路由结论**：交易意图 Blog 居首 27 桶中，top Blog pos ≤20 的 16 桶有 **12 桶已在 351 固定词池内**（沿用既有 BRIDGE/OBSERVE 队列，不另开卡）；11 个规格/信息意图 Blog 居首桶（138 曝光）按 `PROTECT_INFO_GUIDE_AND_GEO_BRIDGE` 保护处理，**禁止把信息型查询强改路由到卖货页**；多 URL 分流只叫 `DIFFERENTIATE_MULTI_URL_INTENT`（区分锚文本与意图），**严禁理解为合并页面、noindex 或 301**。跨 locale 曝光标记多为日文汉字词自然流向 ja 页或 1–4 次噪音长尾，0 例需现在干预 hreflang/301。
- **2026-12-24 21:15 部署生效更新（供后续车道对账，防重复执行）**：K3 批准的 2 项修复（WA 预填标签清理、rush 表单断链修复）与 K3 授权 host 择路径 A 的 C109 临期卡已合入单个 commit `8fef4bb2`（完整 SHA `8fef4bb23579f214e21f87805b022945a38a0ad5`），经 `safe-push.mjs origin_ssh` 一次推送上线（push 时刻 `2026-12-24 21:10:37 +0800`，连同此前 8 个本地 commit 合并为 1 次 CF 构建），并于 `2026-12-24 21:13:24` 确认生产生效。
  - 上述 3 张卡（`TASK-WA-GENERIC-PREFILL-LABEL-LEAK`、`TASK-20261225-RUSH-FORM-API-CONTRACT-REPAIR`、`TASK-20261228-C109-PREEVENT-EXPECTATION-GATE`）在 `strategy-task-queue.json` 中均已为 **`DONE_DEPLOYED`**——后续任何车道**不得重做、不得回滚、不得再把它们翻成 SCHEDULED/READY**。队列总卡数仍 **97 卡**，`READY` 仍 **5**（全部 `approval_gate_satisfied=false`）。
  - 验收证据：`docs/assets/2026-12-24/approved-fixes-live-verification.json`（`all_pass=true`）与 `docs/assets/2026-12-24/post-fix-verification/inquiry-entry-audit-summary.json`（42 页 WA 标签泄漏 42→0）。**边界提醒**：rush 表单未由脚本发真实生产 POST（防假询盘）；`RUSH.whatsapp` 硬编码病句 `我想詢即日印刷` 与 rush 非 FAQ 组件中文残留**未**在本批改动，仍严格等 `TASK-20270106-RUSH-EN-RESIDUAL-BODY-I18N` 的 2027-01-06 + FAQ D7 门。
  - **C109 新 confounder**：三语 C109 页于 12-24 21:09–21:13 +08 新增首屏临期说明块（title/H1/meta/canonical 未变），其后测清洁窗口改为 PT `2026-12-25..2026-12-31`，数据最早约 `2027-01-02` 到齐；C109 不在 10 个 cohort 注册实验中，其他实验窗口不受影响。
- **12-25 weekly（19:23）开工预检结论与口径钉死（host 2026-12-24 18:2x 预检已实测）**：
  - **映射生成器可直接用**：`python scripts/money-keyword-page-map.py --current 12-24 --previous 12-23 --out <临时隔离目录>` 已实测 exit 0 产出全部 9 个文件，自检 **16/16 PASS**（12-25 起基线）。12-25 正式跑 `--current 12-25 --previous 12-24`（默认 `--out` 即当日 `docs/assets/2026-12-25`），KPI 只读 `query-page-analysis-summary.json` 的 `fixed_set_summary`（字段名精确为 `fixed_total`／`observed`／`no_row`／`T1_le10`／`T2_11_20`／`T3_21_50`／`T4_gt50`；ja 固定 12 行由 `ja-protective-keyword-page-map.csv` 保证）。
  - **`strategy-feedback.py` 副作用先知**：weekly 内联强制跑 `python scripts/strategy-feedback.py --period weekly --date 2026-12-25 --repo F:\zprintpro-nextjs`。已实读源码（`strategy-feedback.py` L809–L855）：即使不加 `--write-queue`（默认不写 `strategy-task-queue.json`，保持不加 `--write-queue`），它**仍会写入 `learning-candidates.jsonl`（merge 候选）和 `.hermes/logs/periodic-review-weekly-2026-12-25.md`**。这是该脚本既有设计行为，k3-review/watchdog 看到 `learning-candidates.jsonl` 从 12-24 早上的 0 bytes 变为非空时，**不得误判为车道篡改学习台账**；其中候选仍属 `PROPOSE_ONLY`，不等于 SCALE 签核（SCALE 仍须 k3-review 按证据签）。12-25 是 12 月第 4 个周五，**不是当月第一个周五**（2027 年 1 月首个周五是 2027-01-01），12-25 不运行 monthly 模式、不输出 `MONTHLY_RESOURCE_REVIEW` 冒充月度。
  - **P2-5 指纹 dry-run 已是当月档**：host 12-24 18:23 实跑 `node scripts/rotate-copy-fingerprint.mjs`（不加 `--apply`）输出 `档号已是最新 (ZP-OC-2612)，no-op`。12-25 weekly 再跑 dry-run 应记录该 no-op 事实，**不得再派 `--apply` 任务**。
  - **GEO 与提案纪律**：weekly DSH 内联 D 要求固定 12 问，按 §6 执行——先查 `GSC数据/` 是否有 K3 新导出的官方 Generative AI performance 文件（performance 报告维度为 Pages/Countries/Dates/Devices、指标 clicks/impressions/CTR；Insights 的 query groups / impression share 另列不混算；注意 `harness-weekly-monthly-review-20261120.md` §5 把两者混写，以本契约 §6 拆分口径为准）。无官方导出且无 `PERPLEXITY_API_KEY` 或引擎登录墙不可用时写一行 `NO_COMPARABLE_BASELINE`／`NO_COMPARABLE_GEO_BASELINE` 即可，不用普通 WebSearch 冒充、不反复撞登录墙。内联 B「主指标合格询盘数」继续按 §5 覆盖为 GSC KPI + 固定词集首页词数（无台账写 `UNKNOWN` 不阻塞）。weekly 只出 CTR/snippet **提案**（最多 1 个）与 NEXT，不自我批准改 title/meta；凡在 D7 冻结或 `cohort-exact-experiments` 后测窗未满的页面只能 `HOLD`／给 `eligible_after`，不在 12-25 直接改 title/meta/H1。
- **12-26 Blog 单篇 AEO 卡（`TASK-20261226-AEO-SPEC-CTR-CALENDAR-PAPERBAG`）专用验收口径（覆盖内联「必跑 blog-quality-12-rules-guard」裸退出码）**：
  - **定位**：本卡是 Blog 内联 **A「舊文增強」的局部正文模块单变量**，目标仅 `src/data/blog-data/en.json` 的 **`calendar-printing-guide`** 一个条目、查询簇 `calendar sizes`；不是 12 段全文重写、不是内联 B 新写长文、不动 paper bag 簇（paper bag 下轮另批）、不动任何交易页 title/meta。内联 A 列举的示例 slug（`design-file-specs` 等）只是示例，且凡在冻结/HOLD/cohort 名单的一律不可写；若本卡放行门未满足或无合格单变量空间，写 `NO_OP`/`HOLD`（理由充分即合法）。
  - **为什么不能直接用 12 段门童裸 exit code（2026-12-24 实测证据）**：`node scripts/guards/blog-quality-12-rules-guard.js --slug=calendar-printing-guide` 会一次检查 **en/ja/zh-hk 三语共 36 段**，现状三语共有 **5 个存量 FAIL**（三语都缺 `LinkedIn`/`FDA` 信号 → 段 7 FAIL；en/ja 缺客户案例 → 段 6 FAIL）；加 `--baseline` 时因基线文件未收录这 5 条，输出 `基线 0 / 现存 5` 并判为「5 条新增段级 FAIL」返回 **exit 1**。因此本卡**禁止**把该门童的裸 exit code 或 `--baseline` 当放行/阻断依据，更**严禁**为了过段 6 去编造客户案例、为了过段 7 往英文月曆尺寸文硬塞 LinkedIn/FDA 或顺手改 ja/zh-hk 两篇文章。
  - **强制护栏 `scripts/guards/single-blog-module-guard.js`（自检 12/12 PASS；只读 `require` 12 段门童 `run({slug})`，绝不写基线文件）**：
    - 开工前（任何编辑前）：`node scripts/guards/single-blog-module-guard.js --capture .hermes/tmp/blog-guard-before-<YYYY-MM-DD>.json --slug calendar-printing-guide --locale en`。
    - 改完后（commit 前必跑，**必须 exit 0**）：`node scripts/guards/single-blog-module-guard.js --verify .hermes/tmp/blog-guard-before-<YYYY-MM-DD>.json --slug calendar-printing-guide --locale en --allowed-fields content --require-href /en/blog/calendar-sizes-print-reference/ --forbid-href-pattern "calendar-sizes-reference(?:/|$)" --json-out .hermes/reports/blog-module-verify-<YYYY-MM-DD>.json`。
    - 护栏语义：① 三语 `blog-data` 中只有 `en/calendar-printing-guide` 一个条目哈希变化（其他 slug 与其他两语零增删改）；② 条目内**只允许 `content` 字段变化**（`title`、`description`、`date`、`category`、`slug` 全锁死——现有 `description` 里的 `7-10 day lead time` 属已观察项，本卡**明确不修**，留后续独立真值/meta 批）；③ 目标 locale（en）12 段检查**不新增任何 FAIL 段号**（存量段 6/7 如实记录为 `pre_existing_fail_segs_not_in_scope` 不阻断）；④ 新正文含指向 `/en/blog/calendar-sizes-print-reference/` 的内链，且 href 中不含死链 slug `calendar-sizes-reference`。
  - **内容数值真值源与链接事实**：尺寸/材质数值只准取自 `src/data/products.ts` 对应 SKU 的 `specs`（host 12-24 实读核对）：`wall-calendars` = `A3（297×420mm）或A4（210×297mm）`、`250g–300g` 銅版紙或啞粉紙；`desk-calendars` = `A5（148×210mm）或A4（210×297mm）`、`200g–250g` 銅版紙或卡紙；`custom-calendars` = `A3、A4 或完全客製`、`250g–300g` 藝術紙或銅版紙。英文化只翻译材质/单位表述，**尺寸数字与 g 数不得改**；不额外发明其它未核实尺寸/克重（更完整的尺寸对照引导读者看链接的 sizes reference 文即可）。目标内链页 `https://zprintpro.com/en/blog/calendar-sizes-print-reference/` 已实测 HTTP 200、canonical 自指；原正文已有 28 个 `href`（已含 custom/wall/desk-calendars PDP 链接），但**尚未**链接 `calendar-sizes-print-reference`——本卡补的是尺寸速查直答与这条新分工桥，不再额外堆叠 PDP 链接数量。
  - **其余基础门禁照常必过**：`JSON.parse` 严格解析、`npx tsc --noEmit`（基线不升）、`node scripts/check-brand-mentions.mjs --strict`（A 类 0）、`node scripts/guards/gsc-leak-guard.js`（客户可见文本 GSC 黑话 0 命中）、FAQ schema↔visible 无回归（新模块不得破坏 FAQ 解析格式）。写 `src/` 前仍须查 `lane.lock` 与 `SESSION_LOCK.md` 双条件并避让活跃车道。放行规则（2026-12-25 晨已执行预放行）：host 已于 2026-12-25 晨核验收口并置 `READY` + `approval_gate_satisfied=true`（硬执行日下限 `next_check=2026-12-26`，12-25 当天禁止执行）；lane 自身永不自改状态、日期或 write_scope。上线后由 k3-review（或非执行者）独立线上复探（`ZP-TruthAudit` UA）：可见模块在位、内链 href 200、`<title>` 与 meta description 逐字未变、FAQ mm=0。


- **2026-12-25 晨间 host 预检与闭环同步（所有车道今日必读，优先于上文冲突的旧快照句）**：
  - **K3 邮件通道一手闭环（不再做邮件测试）**：2026-12-25 09:46 K3 确认生产邮箱已收到数封测试邮件，邮件落箱链路畅通（`RESEND_API_KEY` 配置生效）。`TASK-20261225-RUSH-FORM-API-CONTRACT-REPAIR` 保持 `DONE_DEPLOYED` 并已在 `result`/`evidence` 记录闭环，**任何车道不得再向生产 `/api/quote`、`/api/quote-notify/` 发测试 POST，也不得重复催 K3 配置邮件 key**。此前 12-24 各小节中「须确认 RESEND_API_KEY」的开放提醒全部关闭。
  - **夜间与模型/思考档位事实**：夜间 18:17 之后无车道运行，`.hermes/locks/` 无残留 `lane.lock`；DSH 5 个 active 周期任务保持（12:05 k3-review／18:07 watchdog／18:17 daily／周五 19:23 weekly／周六 20:17 blog），Windows `\ZP-*` 五条继续保持 Disabled。模型与思考档位实测为 `kimi-coding` / `k3d2-flash` / `reasoningEffort=low`——`k3d2-flash` 在 `cordis.patch.yml` 中只定义 `low/high/max`（无 `medium`），`low` 即 K3 12-23 拍板的「K3.2 Flash 标准思考」，配置已生效，**任何车道不得自行改调度库或模型档位**。【**2026-12-25 11:22 更新**：上述 K3.2 为晨间快照；K3 11:19 新指令已切回 `deepseek-official/deepseek-flash/high`，按 §〇.五-2 顶部最新块执行。】
  - **队列计数变更（`strategy-task-queue.json` 现 100 卡、`READY`=6，勿误判篡改）**：host 晨间做了 4 类操作——① 12-26 calendar AEO 卡预放行翻 `READY` + `approval_gate_satisfied=true`（全队列**唯一** `READY` 且 `approval_gate_satisfied=true` 的卡，`owner_lane=ZP-blog-deepfix`、`next_check=2026-12-26`）；② 对 food-boxes、catalog D7 两张 `SCHEDULED` 卡仅追加 `evidence`（catalog 卡另追加窗口算术修正附注，状态/next_check 未变）；③ rush 表单卡补记 K3 邮件确认（仍 `DONE_DEPLOYED`）；④ 新增 3 张 `SCHEDULED` 且 `approval_gate_satisfied=false` 卡：`TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE`（next_check `2026-12-31`）、`TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE`（`2027-01-01`）、`TASK-20270102-GUIDE-PAPER-BAG-GSM-AEO-BRIDGE`（`2027-01-02`）。其余 93 张非目标卡逐字段未动，5 张旧 `READY` 卡仍 `approval_gate_satisfied=false`。**今日 12-25 任何车道均不得执行 calendar 卡**（daily 内联 C 限定 `owner_lane=ZP-daily-content` 且 D 禁止写 Blog，k3-review 不改 src/不写 Blog，结构性隔离）。
  - **明日 12-26 `ZP-blog-deepfix`（20:17）唯一选题覆盖**：明日轮只消费已放行的 `TASK-20261226-AEO-SPEC-CTR-CALENDAR-PAPERBAG`（`owner_lane=ZP-blog-deepfix` + `READY` + `approval_gate_satisfied=true`），该卡**覆盖内联 A 的 6 个自由示例 slug 与内联 B 的新写长文选项**（本周单变量额度就是它）。禁止在同轮改第二篇文章或任何交易页；若 lane.lock/SESSION_LOCK 冲突、规格真值缺失或 `single-blog-module-guard.js` post_verify 非 exit 0，写证据充分的 `NO_OP`，**不得回退去挑内联 A 的其他示例 slug 写正文**。验收命令见上节 `guard_commands`（`node scripts/guards/gsc-leak-guard.js` 已确认独立文件存在）。
  - **今晚 19:23 `ZP-weekly-meta` GSC 与固定词表实测预检（host 09:50 已实测）**：
    - 运行环境：车道 Python `C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe` 的 `googleapiclient` 可用；GSC service account + 本地代理 `127.0.0.1:7890` 实测拉通（裸 `python` shim 异常时改用该解释器或先确认 PATH）。`strategy-feedback.py` 只用标准库，不依赖 GA4；车道 Python 的 `google.analytics.data_v1beta` 因 `aiohttp` 缺 `ClientResponse` 导入失败属已知环境现象，**不阻断 weekly**（host 不做 pip 变更）。
    - 今日 `actual_data_end` 实测：`date` 维度最近 5 天拉到 `2026-12-20`（27 clk/1576 imp）、`12-21`（21/1742）、`12-22`（21/1835）、**`12-23`（11/1661，`actual_data_end=2026-12-23`）**，`12-24` 单日 0 行尚未发布。19:23 时以实拉 `gsc-bundle-manifest.json` 的 `actual_data_end` 为准（可能仍为 `2026-12-23` 或推进至 `12-24`），**绝不把请求截止 `12-24` 写成 `actual_data_end`**。无论哪种，**今晚 GSC 都不含 12-24 21:13 上线的 WA 标签/rush 表单/C109 改动**，今晚报告不得评判昨晚三项效果（WA/表单本来就不改排名，C109 首个完整 PT 日后测日从 `12-25` 才开始）。
    - **今日 12-25 固定四步命令链（顺序不可颠倒）**：
      1. `python scripts/gsc-three-dimension-bundle.py --date 2026-12-25 --days 28`
      2. `python scripts/gsc-query-page-daily.py --date 2026-12-25 --days 28`（产 `gsc-query-page-manifest.json` 与 `csv_sha256` 供步 3/4 读窗口和校验）
      3. `python scripts/money-keyword-page-map.py --current 12-25 --previous 12-24`（默认 `--out` 即 `docs/assets/2026-12-25`；自检 16/16 PASS）
      4. `python scripts/build-priority-action-queue.py --date 2026-12-25 --previous 12-24`（强校验磁盘 CSV SHA == `gsc-query-page-manifest.csv_sha256`，以及 summary `fixed_set_summary` 与 `source.current_window` 一致）
      注：步 1 与步 2 都会拉同窗口 `query,page`，12-24 实测两者与磁盘文件三者 SHA 完全一致（`99f464ea…`）；若今晚两次采样恰逢 GSC 日内刷新导致 bundle `query_page` SHA 与最终磁盘 CSV 不同，只记录 `query_page_sha_resample_note` 并确保 `gsc-query-page-manifest.csv_sha256` 与磁盘一致即可，`resolve_actual_data_end` 只依赖未被动过的 `property` CSV（SHA 必须仍与 bundle 一致）。四步若遇脚本报错按契约写 `BLOCKED_DATA_SUPPLY` 或如实降级，不手编结论。
  - **`priority-action-queue.json` 字段语义与 `/guide/` 归一化根治（防改错页）**：
    - `target_url` = `recommended_primary_page`（规则推荐目标），而 `main_position`／`main_page_position`／`main_page_impressions` 属于 **`observed_main_page`（GSC 实测曝光最高 URL）**，不一定是 `target_url` 的位次！实例：`china catalog printing` 的 `target_url` 是 `/en/product/catalog-printing/`（`main_position` 15.42 看似 PDP 位次），但原始 GSC 显示 15.42 属于 Blog `catalog-printing-china-supplier-guide`（81 imp），PDP 实际只有 15 imp @ 26.93。任何车道按词改页前**必须同时看 `observed_main_page` 与原始 `gsc-query-page-28d.csv`**。
    - 9 个 K3 拍板归 `/guide/` 的集群 slug（`src/data/pillar-content.ts` 中除 3 支柱外的 9 个）旧 `/blog/<slug>` 线上均为 **308** 到 `/guide/<slug>/`，正文真源在 **`src/data/pillar-content.ts`**（不是 `blog-data/*.json`）。12-24 快照有 2 个 `target_url` 指向 308 旧链（`/en/blog/eco-paper-bag-gsm/`、`/zh-hk/blog/sticker-materials/`），新生成器已归一化为 `/guide/`（消费 12-24 旧档时也按 `/guide/` 理解；`observed_main_page` 保留 GSC 原始观测不改）。
    - 探针限流纪律：12-25 对 88 个唯一 `target_url` 做 10 并发探针有 12 个返回 CF `429`，随后按 1.2s 间隔慢速复测**12 个全部 200，全站 `target_url` 零 404**。今后探针并发 ≤2 或间隔 ≥1s，`429` 属限流而非页面失效。机器预检证据见 `docs/assets/2026-12-25/host-morning-preflight-2026-12-25.json`。
  - **GEO 与内联 C/D 提醒再确认**：`GSC数据/` 最新手工 xlsx 仍为 12-06，未见 K3 新导出官方 Generative AI performance 报告；weekly GEO 项按 §6 写一行 `NO_COMPARABLE_GEO_BASELINE`，不拿普通 WebSearch 冒充、不撞登录墙。weekly 仍只出最多 1 个 CTR/snippet 提案且不自我批准，`strategy-feedback.py`（不加 `--write-queue`）写 `learning-candidates.jsonl` 与 `periodic-review-weekly-2026-12-25.md` 属预期行为，其他车道不得误判篡改。

---

## 〇之二、固定复测口径（2026-12-13 起，weekly / k3 / daily 复测必用同一套命令）

> 背景：战略 §11.3 已定「同词同页变化在 D7 前只能描述」。但手搓对比 CSV 时口径会漂移（哪些 pair 算同一对、
> 新行怎么排除、位次怎么合、窗口差多少），同一实验两次复测能得出不同结论。故把口径写死成代码 + 注册表。

| 用途 | 命令 | 说明 |
|---|---|---|
| 实验清单（口径冻结） | `scripts/cohort-experiments.json` | 每个实验的 locale / page 集合 / 部署日 / D7·D14·D28 / confounders |
| 同词同页复测 | `python scripts/same-query-same-page-cohort.py --experiment <ID> --baseline <pre.csv> --current <post.csv> [--data-end YYYY-MM-DD]` | 双方法复算；不一致输出 `INVALID`，**不读方向** |
| 线上技术断言 | `python scripts/hub-experiment-live-assert.py` | 12-08 四 hub 批：16 条（含 en/ja 负样本护栏） |
| 决策词 | `MEASURE / HOLD / FIX_SIGNAL / STOP_SIGNAL` | **`SCALE` 脚本永不输出**，只能由 ZP-k3-review 签字 |

三条硬口径（写进报告，别省）：
1. cohort = 两档都存在的 (query,page) 对；新行不计增量；消失行 >20% → `FIX_SIGNAL`。
2. 位次 = `Σ(position×impressions)/Σimpressions`；禁止行平均。
3. 两个 28 天档是**滚动窗**（重叠约 26 天）→ 展示增量受窗口位移污染，位次才是 D7 前的可用信号；
   要判量必须另拉「部署前 28 天 + 部署后 N 天」两段不重叠的窗（`pre_post_recipe` 已写进 cohort JSON）。

---

> **2026-11-13 收尾口径修正**：完整四字段且非 AUTO-FILL 的 `OK／PARTIAL／NO_OP` 都是可正常收尾的真实报告。PARTIAL=已交付+待跟进，state=completed 但必须 ATTENTION，下轮只处理 NEXT；NO_OP=有证据的合法无变更退出，state=completed 且不重试；FAILED／BLOCKED／STALE 仍不得通过。`run-context.suppressed_retry_queue` 表示历史异常已被后续真实终态闭合，不得重复派发。下文旧集合以本段为准。


> **签发**: K3 2026-09-19 指令 —— 「这些定时任务结果是要给 deepseek 执行任务的数据依据和支撑的，不是给 K3 的」。
> **本文件是 5 条车道共享段**（daily-content / gsc-feedback / weekly-meta / blog-deepfix / monthly-matrix），位于各 prompt 首部第 -1 优先级。
> **上游产物**: `scripts/lane-status.mjs` → `.hermes/logs/lane-status.json`；`scripts/lane-preflight.py` → `.hermes/logs/run-context-<lane>.json`。

## 〇之三、当前商业真值（2026-12-14 起；车道不得再把它当 WAITING_K3）

| 真值 | 口径 | 依据 | 状态 |
|---|---|---|---|
| **纸袋 MOQ = 10**（zh-hk/en/ja 全部 6 个纸袋 SKU） | `paper-bags` / `kraft-paper-bags` / `white-card-bags` / `gift-bags` / `eco-paper-bags` / `handle-bags` / `large-bags` | K3 2026-11-30 Q22「纸袋 10 个起」+ `src/data/products.ts` 6/6 `minQuantity: 10`；**K3 2026-12-14「按建议执行」→ D2 关闭**（`.hermes/logs/commercial-truth-decisions-2026-12-14.json`） | ✅ DECIDED |

- 纸袋页面/内容里任何「MOQ 100 / 100 個起 / 100 pcs minimum / 100枚から」都是**待清理缺陷**，不是待拍板项；**不要**再写 D2 WAITING_K3。
- **100 / 250 / 500 / 1000… 作为数量/价格阶梯是合法的**（500/1,000/2,000/3,000/5,000 阶梯不动）；只改「最低起订量」语义。
- 其他品类（包裝盒、信封、利是封…）的 100 MOQ **不受影响**，不得顺手改。
- 剩余清理：`src/data/sku-seo-data.ts` 纸袋条目（**改 `zprintpro-sku-seo-data.csv` 再跑 `scripts/csv-to-sku-seo.mjs --apply`，SOP-5 禁手搓派生文件**）+ `src/data/blog-data/*.json` 与 `src/data/blog-posts.ts` 的纸袋 100-MOQ 段落（博客车道，一篇一跑）。

## 〇之四、Blog 长文标题变更门（2026-12-16 核定；blog 车道必读）

**结论：blog 标题可动**——`title-window-freeze.ts` 冻结集只有 SKU 的 `certificates` / `foil-stickers`，**不含任何 blog slug**（K3 9-23 口径「排名前 10 且有点击的 SKU 标题才冻结」）。

**四道门，缺一不动**：
1. **规则**：当量 50–57 半角（`scripts/guards/title-equiv.js`）、主词前置、品牌后置一次、不与主承接页撞词。
2. **实验窗**：不得在活跃复测窗内动标题（一页一变量）。当前 **HOLD**：`zh-hk/blog/design-file-specs`（EXP-1212 D7=12-19 / D14=12-26，另有 EXP-1130 到 12-28）。四 hub / transparent-stickers 非 blog。
3. **证据**：只在「展示高 + 近首页 + 零点击 + 标题本身是瓶颈」时动；深位（位次 >20）页标题不是解药。
4. **源字段**：live `<title>` 来自 `blog-posts.ts`（`getBlogPostMetaBySlug`）/ `page.tsx` inline `posts`，**不是** `blog-data.title`（两套会不同：例 zh food-packaging blog-data 46 vs live 57；en calendar-printing-guide blog-data 65 vs live 56）。改前先锁定该 slug 的 live 源字段，禁止改错层。

**当前够格候选（12-16 page 级：展示 ≥100、点击 0、位次 ≤20、live title 超 57）**：
- `en/blog/paper-bag-buying-guide`（409/0/16.63，live title 59 TRIM）→ 候选 `Paper Bag Buying Guide: Materials & Sizes | ZprintPro`（53 OK）；**保持 Buying Guide 身份**，不得改成 Printing Guide（`paper-bag-printing-guide` 是主承接）。
- `zh-hk/blog/2027-monthly-calendar-printing-timetable`（104/0/11.88，live title 60 TRIM）→ 候选 `2027 月曆印刷攻略：幾時印？起印量？4 種紙材大對 | 智印港`（56 OK）；不改打「月曆尺寸」（那是 calendar-sizes 资产的词）。
- `en/blog/eco-paper-bag-gsm` 已 301 → `/en/guide/eco-paper-bag-gsm/`，**不是** blog 标题面。

**执行纪律**：一页一变量只改 title；改后部署 + 线上 `<title>` 实测；GSC CTR 用同词同页 cohort 观察（7d 方向、14/28d 判）；改过的页 14 天内不再动；不顺手清洗 `blog-data.title` 的当量（不是线上标题）。

## 一、铁律：先读结果，再干活（顺序不可颠倒）

每轮开工，**在决定"今天做什么"之前**，必须按顺序读完这两个文件：

| 顺序 | 文件 | 作用 |
|------|------|------|
| 1 | `.hermes/logs/run-context-<本车道名>.json` | 本轮专属上下文：上次跑了几次/结果如何/上次产物文件/待重做事项/今日已发生的其他车道动作/锁与前置检查结论 |
| 2 | `.hermes/logs/lane-status.json` | 全车道近 7 天对账：每条车道逐日 verdict（`OK / PARTIAL / NO_OP / MISSING / FAILED / BLOCKED / STALE / PENDING`）+ 证据路径 |

**两个文件都读不到时（首次运行/文件被清）**：在报告里记一行 `BUS_UNAVAILABLE`，然后按 prompt 正常流程执行；**不得**因为读不到结果就跳过流程，也**不得**凭空编造"上次已做过"。

## 二、结果即依据（怎么用）

1. **幂等判定（最高价值）**：`run-context` 里 `previous_run` 的 `report` 与 `files` 就是"上一轮实际交付了什么"的事实账本。K3 幂等铁律「不重复做已完成的事」据此执行：
   - 若本轮目标与 `previous_run` 已交付项相同且其 verdict ∈ `{OK, NO_OP}` → **跳过该项**，报告写 `ALREADY_DONE(since <date>)`，把算力移到未完成项；
   - 若上次 verdict ∈ `PARTIAL` → 只处理 `FOLLOW_UP_PARTIAL` 与报告 NEXT，**不得重做 DELIVERED**；
   - 若上次 verdict ∈ `{FAILED, BLOCKED, STALE}` → **优先重做未完成部分**，并在报告里指名 `RETRY_OF(<上次 run_id>)`，附上次失败原因；后续已有真实终态的 suppressed 项除外。
2. **幂等键（P3-10，机器判定，别靠记忆）**：每次执行带 `idempotency_key = sha256(lane|intent|target|day)[:16]`，写入 `lane-runs.jsonl` 与 `run-context.idempotency.this_run_key`。
   - **命中同一个 key = 同一件事今天已处理过 → 跳过**（先查 key，不要凭印象）；
   - 换天或换 target（如换另一篇文章）自然得到新 key → 允许重做（重做是合法的新工作，不是重复）；
   - 若 `lane-status.json.warnings` 出现 `DUPLICATE_IDEMPOTENCY_KEY`，说明同一件事被处理了两次，必须查因后再动。
3. **恢复分类（P3-11，下一步该干什么）**：`lane-status.json` 每条异常都带 `recovery_plan.action`：
   | action | 你的动作 |
   |--------|----------|
   | `retry` | 瞬时/外部原因（网络、额度、锁竞争）→ 本轮跳过，下轮自然重跑 |
   | `modify_payload` | 输入或前置条件变了（guard 拦下 src commit / slug 不存在 / 文件改名）→ **先改入参或 prompt 再跑**，禁止原样重试 |
   | `request_human` | 需 K3 动作（管理员权限 / 拍板 / 外部平台）→ 报告里单列一行，附**一条可直接粘贴的命令** |
   | `abort` | 设计缺陷或红线冲突 → 停手撞墙，**不带病重试第三次** |
4. **执行状态机（P3-12，合法迁移）**：`pending → running → {completed | failed | blocked | quarantined}`；`failed | blocked | quarantined → {pending | dead_letter}`；`pending → skipped`（幂等命中时用 `skipped`）。
   - 同一原因连续失败 2 次 → `dead_letter`（停止自动重试，等人工）；
   - 产物可疑/疑似毒数据 → `quarantined`（需人工放行，不得自动重跑写盘）。
5. **不重犯**：`run-context.previous_run.guard` / `notes` 记录上轮的拦截与告警（如 pre-commit guard 拦下 src commit、答案块字数断言未过、slug 不存在）→ 本轮改动**先过对应断言再提交**，同因失败第二次必须升级上报（不得静默重试第三次）。
6. **跨车道避让**：`run-context.sibling_lanes`（今日其他车道的实跑情况）用于避免同一天撞同一批文件。若某文件今日已被别的车道动过，**不得**在同一轮再次改写同一文件（9/19 `zh-hk.json` 撞车事故根因）；必须改时先看 `lock` 段结论。
7. **数据继承**：上一轮报告里的基线数字（GSC 位置/展示量、字数、门禁计数）是本轮的**对比基准**，报告中必须写"上轮 X → 本轮 Y"，禁止只写绝对值。

## 三、写回（每轮收尾必做）

1. 报告文件名强制 `<YYYY-MM-DD>-<本车道名>.md` 落 `.hermes/logs/`（`lane-status.mjs` 只认这个口径，否则判 `STALE`）；
2. 报告**第一段**必须含 4 行机器可读前缀（供下一轮 `run-context` 与主程序解析）：
   ```
   VERDICT: OK|PARTIAL|NO_OP|BLOCKED|FAILED
   CONSUMED: run-context-<lane>.json @ <生成时间> | lane-status.json @ <生成时间>
   DELIVERED: <本次实际改动的文件逗号分隔，无则 NONE>
   NEXT: <下一轮该做什么，一行；或 NONE>
   ```
3. 失败也写报告：`VERDICT: BLOCKED|FAILED` + 阻塞原因 + 已完成部分。**空转（跑了但零产出）必须显式写 `VERDICT: FAILED` + 原因**，不得静默结束。

## 四、判据纪律（防"只看触发就算成功"）

- ❌ 禁用「我跑过了」当成功；成功 = 有当日报告 + 报告里有 `DELIVERED` 与验收数字。
- ❌ 禁用「Task Scheduler Result=0 / wrapper exit=0」当成功（wrapper 恒 `exit /b %RC%`，dsh 空转也返回 0）。
- ✅ 自检顺序：`run-context` 的 `preflight` 段若为 `blocked` → 立即停手、写 `VERDICT: BLOCKED`、不要调用任何写操作。

## 五、与本 prompt 的关系

- 本契约是**执行顺序的第 -1 优先级**（先于任何内容任务、先于任何 SSoT 必读），但它**不改变**各 prompt 的业务规则；
- 业务规则冲突时以 K3 最新拍板 > AGENTS.md > 本契约 > 各专项技能（per AGENTS.md §0.34.2）；
- 本契约的落地脚本：`scripts/lane-status.mjs`（汇总）、`scripts/lane-preflight.py`（前置 + 上下文）、`scripts/lane-git-commit.py`（收尾 + 写总线），规则 SSoT = `AGENTS.md §0.35` 与 `docs/2026-09-19-scheduler-source-of-truth-and-results-bus.md`。

## 六、30 天窗口职责（2026-10-26 双引擎策略 §8.3 拍板，本 30 天优先于各 prompt 旧职责）

> **签发**: `docs/2026-10-26-dual-engine-seo-aeo-geo-deep-strategy.md` §8.3（K3 2026-10-26 指令）。
> **适用**: 2026-10-26 至 2026-11-24 全部 5 条执行车道。与各 prompt 既有流程冲突时**以本节为准**；prompt 旧流程中与本节不冲突的细节（锁、门禁、报告格式）继续有效。

### 6.1 五车道职责表

| 车道 | 30 天职责 | 禁止 | 成功证据 |
|---|---|---|---|
| GSC feedback | 每日拉取并检测异常；按本报告口径生成机会 / 退场 / 内耗队列；**只提供任务，不直接改页面** | 混算聚合范围；把 0 展示写成没建页 | 当日数据文件 + 当日报告 + 异常分类 + 下一验证点 |
| Daily content | 从**已拍板队列**选择 1 个最高价值小批；无合格任务可 `NO_OP` | 以篇数 / 词数交差；无来源数字；跨车道改文件 | 具体 URL diff + 真值对照 + 线上探针或明确的未推送原因 |
| Weekly meta | 只处理**已解冻且有证据**的 title / description；检查 CTR 与真值 | 碰 10/26 冻结批次；为塞词破坏自然语言 | title 窗口检查 + 当量检查 + 修改前后词页证据 |
| Blog deepfix | 修旧文价格、意图、内链和独特资产；优先已有点击 / 展示页 | 批量重写全部 blog；为 12 段骨架而 12 段 | 单篇问题—修复—证据闭环；无新增缺陷 |
| Monthly matrix | 月度词页矩阵、资源重分配、GEO 探针、转化校准 | 把展示当市场量；把代理搜索当 AI 引用 | SCALE / HOLD / FIX / STOP 清单与下月拍板项 |

### 6.2 每个原子任务的标准输入包

```
TASK_ID: <lane>-<date>-<target>-<sequence>
INTENT: 修复什么已证实问题
APPROVED_BY: K3 拍板记录 / 不需要拍板的既有规则
TARGET_QUERY_OR_URL: 唯一主目标
INPUT_EVIDENCE: GSC 行、线上探针、真值源、前序报告
WRITE_SCOPE: 允许修改的最小文件集合
DO_NOT_TOUCH: 冻结 title、其他车道文件、派生文件、301、名片/贺卡资产等
TRUTH_SOURCE: products.ts / price-tables / 官方来源 / K3 拍板
ACTION: 1 个小批动作，不夹带第二战略
GATES: 锁、备份、计数/形状断言、encoding、tsc、品牌、JSON、相关 smoke
ONLINE_VERIFY: 状态、title/H1、canonical、正文真值、schema、目标 URL
REPORT: .hermes/logs/<YYYY-MM-DD>-<lane>.md
STOP_IF: 缺真值、锁冲突、门禁失败、根因前提不成立
NEXT_CHECK: 具体日期 + 指标 + 成功/失败阈值
```

### 6.3 成功判定：四方证据 + 线上结果（§8.5）

一次自动任务只有同时满足才算 `OK`：
1. `lane-runs.jsonl` 有本次 run 记录；
2. wrapper 日志有真实 `dsh exit` / `run end exit`，且结果符合预期；
3. 存在目标日期的本车道报告，内容含 `VERDICT / CONSUMED / DELIVERED / NEXT`；
4. 调度器记录与本次触发一致；
5. 若任务声称上线，必须有对应线上探针；若只是数据任务，必须有对应数据产物。

文件 mtime、自我播报、`wrapper_exit=0` 或一篇其他车道报告均不能单独证明成功。历史缺口可以补诊断，但不得通过补跑把历史 MISSING 改写成"当时成功"。

### 6.4 派生文件铁律（§8.4）

SKU SEO 只改 `zprintpro-sku-seo-data.csv` 后运行 `scripts/csv-to-sku-seo.mjs`；不得手改 `src/data/sku-seo-data.ts`，冲突时回源头重新生成，不用 `--ours/--theirs` 手选。

## 七、2026-10-28 队列、周/月复盘与有证据学习（当前优先级）

> 本节根据三份 2026-10-26 战略的完成度审计与 10 月 27 日 `MISSING_CREDENTIAL + AUTO-FILLED/OK` 事故新增。与各 prompt 旧职责冲突时以本节为准；既有业务红线、K3 拍板优先级和真值门禁不变。

### 7.1 运行时与成功口径

1. preflight 任一 `dsh_executable / dsh_credential_environment / dsh_effective_provider_model` 失败时，dsh 不会被调用；车道不得写 src、不得把失败改成内容任务、不得自动重试凭据错误。
2. host 收尾必须收到真实 `--dsh-exit`。非零即 `FAILED`；dsh=0 但缺当日 exact 报告、报告非本车道、缺四字段或 `VERDICT` 非 OK 时为 `STALE`。二者均禁止 commit/push。
3. 当日权威报告采用双名兼容：`.hermes/logs/<YYYY-MM-DD>-ZP-<lane>.md` 或 `.hermes/logs/<YYYY-MM-DD>-<lane>.md`；旧日期、其他车道报告不得冒充。真实完整 OK 候选优先于 AUTO-FILL 占位，不依赖 mtime 判断成功。
4. AUTO-FILL 只按机器可读 VERDICT 行中**失败状态值后的占位标记**识别；真实 OK 报告正文可以复盘历史 AUTO-FILL 事故。新 host 失败证据写 `.failure.md`，不得覆盖正式报告。
5. preflight BLOCKED 必须写 `key_consumed:false`；只有实际 OK/completed 才消费幂等键。同一键在故障解除后重试是恢复，不是重复处理。
6. 共享总线、wrapper 日志、run-context 和 lane-status 是运行证据，不属于任何单车道的可提交产物。

### 7.2 策略任务队列

队列 SSoT：`.hermes/logs/strategy-task-queue.json`；战略口径：`docs/2026-10-28-data-driven-next-phase-strategy.md`。

- **GSC feedback**：只更新证据、异常分类和候选任务；不得直接改页面，不得把 `WAITING_K3 / BLOCKED_INFRA / SCHEDULED` 改成 READY。
- **Daily content**：只消费 `status=READY` 且 `approval_gate_satisfied=true` 的任务；每项只有一个主 URL/一个小批，遵守 write_scope。没有合格任务写 `NO_OP`，不得为了有产出而自行批准或扩权。
- **WAITING_K3**：只能由 K3 在队列外明确拍板后，由有权限的人更新状态；执行层不得从 prompt 推断“已经批准”。
- **BLOCKED_INFRA**：交指定 owner（凭据/管理员问题为 K3-admin），不得派成 daily 的页面改写任务。

### 7.3 Weekly / Monthly 自动复盘

1. preflight 已在 dsh 前执行：`python scripts/strategy-feedback.py --period weekly|monthly --date <当日> --repo <repo> --write-queue`。
2. Weekly 开工必须先读 `periodic-review-weekly-<date>.json/.md`，再汇总执行健康、线上交付、词页证据和待拍板项；旧 title/meta 流程只能在复盘之后、且只处理已解冻有证据页面。
3. Monthly 开工必须先读 `periodic-review-monthly-<date>.json/.md`，再做三市场/七簇资源重分配、下月队列、转化覆盖率与 AI 面证据审计。
4. 每个到期任务给 `SCALE / HOLD / FIX / STOP`。证据不足一律 HOLD；FIX 由脚本以确定 task_id 幂等派发，重复运行不得重复排队；STOP 不等于自动删页/noindex。
5. 脚本失败或产物不可读时，本轮报告必须 FAILED/BLOCKED，不得手编一份看似完整的周/月结论。
6. 车道手动/其他入口 OK 不覆盖 Windows `LastTaskResult!=0`；复盘必须独立保留 `SCHEDULER_FAILED`，只有自然调度四方验收成功才可关闭管理员故障。
7. 同一故障复发时更新旧任务的 `last_seen / recurrence_count / next_check / evidence / result`，并记录 `recurred_task_ids / suppressed_duplicates`；同 target 或同 lane 均不得重复造单。同一 review 重跑不得重复增加 recurrence。

### 7.4 学习与自进化的硬边界

1. 只有同一任务同时存在 `learning_evidence.baseline / change / online_verify / retest` 才可进入 `.hermes/logs/learning-candidates.jsonl`。缺任一项都不是学习样本。
2. 复测必须使用同词、同页、同聚合范围和可比窗口；7 天只验技术，14 天看方向，28 天才允许 SCALE/HOLD/FIX/STOP 经营判断。
3. 学习候选仅是 `PROPOSE_ONLY`。不得自动改 prompt、不得自动扩大写权限、不得把单页偶然波动泛化为全站规则；共享规则提升必须附证据并经复核。
4. 没有 GA4/008/订单 landing page 覆盖率不得生成 ROI 结论；没有固定 AI 引擎答案原文与引用 URL 不得生成 GEO 引用增长结论。GA4/008/订单在线接入任务已按 K3 §0.37 关闭，不得重新请求或复活。



## 八、飞轮学习账本（2026-11-10 起生效 · 第 -1.5 优先级）

> 来源：`docs/2026-11-07-three-market-seo-aeo-geo-flywheel-strategy.md` §7/§8 的六件齐判据 + 11-09 的「窗口稀释」实测。与本节冲突时以本节判据为准；业务红线与 K3 拍板优先级不变。

1. **账本 SSoT**：`.hermes/logs/flywheel-learning-ledger.json`（机器读）。每个实验含 `baseline / change / approval_gate / production_deploy / online_verify / retest / verdict / owner_lane / do_not_touch / confounders`。`verdict ∈ PROPOSED|APPROVED|DEPLOYED|MEASURE|HOLD|FIX|SCALE|STOP|NO_OP|BLOCKED`。
2. **开工必读（STEP 0 第二句）**：读完 `run-context-<lane>.json` 与 `lane-status.json` 后，立即读本账本中 `owner_lane = 本车道` 的条目 + `window_math`。**未读账本不得派出任何复测/改写任务**。
3. **收尾必回写**：本轮若推进了某实验（部署 / 线上核验 / 复测读数），必须更新该条目的 `production_deploy`、`online_verify`、`retest`、`verdict` 与证据路径；新增实验按同字段追加。**只写自己消费/产出的条目**，不覆盖他车道条目。
4. **决策级窗口铁律**（11-09 A46 实测）：`window_math.dilution_table` 给出每个导出日的「变更后天数占比」。**只有 7d 达 100% 或 28d ≥82% 的窗才允许输出 SCALE/HOLD/FIX/STOP 经营判断**；11-14 的 28d 一律 `BACKGROUND_ONLY`，禁止作为回滚依据。
5. **单变量**：同一页同一窗口不得双改；同 commit 携带多簇时必须按「页 × 语种 × 查询粒度」分开归因，并在 `confounders` 登记。
6. **不得自批**：账本里的 `approval_gate` 是外部拍板记录。执行层**只能**把 `PROPOSED → APPROVED` 之外的字段填实；`APPROVED` 只能由 K3 拍板后由有权限的人写入。把 `HOLD/MEASURE` 直接改 `SCALE` 视为伪造学习结论。
7. **无 online_verify 不进学习**：部署但未做线上核验的项停留 `DEPLOYED`；进入 `learning-candidates.jsonl` 仍需 §7.4 的四件齐。
8. **数据供给阻断时**：`data_supply.status != OK` 时，所有复测项写 `BLOCKED` + `data_supply` 原因与 K3 动作，**不得用旧档重算冒充当日读数**（§0.23 红线）。

## 九、query×page 转化主承接闭环（2026-12-08 起，四条车道共同执行）

> 目标不是“所有词只能 PDP”，而是每个带钱词只有一个可直接询价／WhatsApp／邮件联系的主转化 URL；Blog 只作决策支持。本节优先于各 prompt 中与之冲突的旧选题顺序。

1. **先跑联合档，再派内容卡**：daily 与 k3 每轮执行 `python scripts/gsc-query-page-daily.py --date <YYYY-MM-DD> --days 28`；weekly／Blog 开工时若当日 manifest 缺失或 `status!=OK`，先执行同一命令一次。随后读取当日 `docs/assets/<YYYY-MM-DD>/gsc-query-page-manifest.json`、`gsc-query-page-28d.csv`、`slot-audit-28d.json` 与 `slot-audit-digest.md`。脚本失败、无凭据或空响应写 `BLOCKED_DATA_SUPPLY`，不得用旧日期文件冒充本轮。
2. **每轮留机器证据**：报告记录实际请求窗口起止、运行日、CSV sha256、行数、distinct queries、点击／展示与 `coverage_status`。query×page API 是联合维度子集，不等于 property 总量；没有同窗 property 总数就写 `COVERAGE_NOT_COMPARABLE`，不得编覆盖率，也不得把 Excel 独立 query/page sheet 拼成联合关系。
3. **先形成映射再动手**：每个候选必须写 `keyword → actual top URL → intended conversion URL → verdict → bounded action`。固定主承接：海報→`/zh-hk/category/posters/`；貼紙→`/zh-hk/category/stickers/`；月曆→`/zh-hk/category/calendars/`；包裝／禮盒→`/zh-hk/category/packaging/`；印書／書籍印刷／書刊印刷→`/zh-hk/category/books/`；即日印刷→`/zh-hk/services/rush-printing-delivery/`，`/zh-hk/product/same-day-flyers/` 保留下单路径。
4. **按 verdict 分工**：`INTENDED_HOLDS` 不重写；`SPLIT` 只做已拍板 PDP→hub 的自然回链与分工提示；`BLOG_SWALLOWS` 先强主转化页并补 Blog 首屏／文末精准锚，主转化页上线满 7 天且已有拍板后才削 Blog 标题钩子；`INTENDED_ABSENT` 先核页面可索引与真实内容；`NO_DATA` 只记缺行，不等于零需求。禁止因多 URL 直接删页、canonical、301、noindex 或新建近义 Blog。
5. **车道耦合而非重复生产**：daily 每轮最多一个已批准转化页小批；Blog 只补决策证据和指向主转化页的锚；weekly 用同词、同 URL、同聚合范围复测并最多提一个 CTR 变量；k3 独立线上复验，不改 src。任何车道不得把其他车道的交付重写一遍。
6. **完成判据**：报告必须分别列真实 src／脚本 diff、commit、Cloudflare 部署与线上 URL 探针；只有报告或本地文件不算上线。`BLOG_SWALLOWS 12→≤3、INTENDED_HOLDS 18→≥26` 是以 2026-12-07 为基线的管理目标，不是当前结果，也不构成排名首页承诺。
## 十、2026-12-25 host 预执行：两张 bounded 非 src 工具真值卡已完成（daily 18:17 幂等确认即可，勿重做）

> 来源：`.hermes/logs/2026-12-25-ZP-k3-review.md` §4（卡 `K3-20261225-01-STATUS-MD-DSH-TRUTH` / `K3-20261225-02-VERIFIER-ZSTD-RUNTIME-DISCOVERY`）。host 已于 2026-12-25 12:33–12:38 在 18:07 watchdog 自然窗前完成两卡全部写域与验收；daily 下一自然窗只需读证据 + 幂等记 `ALREADY_DONE`，不得重跑修复或扩大范围。

1. **K3-20261225-01（DONE by host）**：`scripts/lane-status.mjs` md 头部与表头已改为与 JSON `trigger_layers` 同源——头部明示「DSH schedule（唯一真触发层, active_lanes=5）」，Windows 只写 `DISABLED_BY_DESIGN`（历史参考列已改名「Windows 快照…（已停用, 仅参考）」）；`node scripts/lane-status.mjs --days=7` 已重生成 `.hermes/logs/lane-status.md`（exit 1 = 既有合法 ATTENTION 语义，不硬判 exit 0）；JSON `trigger_layers` 未变（dsh.active_lanes=5、windows DISABLED_BY_DESIGN）。未改任何 lane verdict / schedule 时间 / trigger 判定。
2. **K3-20261225-02（DONE by host）**：`scripts/verify-k32-natural-run.mjs` 的 `nodeBinCandidates()` 已加 DSH bundled Node 候选（`%LOCALAPPDATA%\Programs\DeepSeek Harness\resources\runtime\primary-runtime\dependencies\node\bin\node.exe`，实测 v24.22.3 zstd=true）；默认 node 跑 `--selftest` = **11/11 PASS exit 0**；`--date=2026-12-25 --lane=ZP-k3-review` 实跑 = **exit 0 `VERIFIED_PASS`、all_five_evidence_pass=true**（`NO_ZSTD_CAPABLE_NODE_FOUND` 不再出现）；expectedModel / verdict 门禁 / `.dsh` 配置均未改。
3. **边界**：两卡均零 `src/`、零页面、零 queue 状态、零 schedule 变更、零 push；今晚 18:07 watchdog / 18:17 daily / 19:23 weekly 照常自然轮，daily 收尾把两卡记 `ALREADY_DONE`（evidence = 本节 + git log 对应 commit）。

## 十一、2026-12-26 host 预执行：两张 bounded 非 src 工具卡已完成（daily 18:17 幂等确认即可，勿重做）

> 来源：`.hermes/logs/2026-12-26-ZP-k3-review.md` §4（卡 `K3-20261226-01-WEEKLY-SELFTEST-APPROVAL-DEADEND` / `K3-20261226-02-VERIFIER-ZSTD-LANE-EPERM`）。host 已于 2026-12-26 15:45–15:55 在 18:07 watchdog 自然窗前完成两卡全部写域与验收；daily 下一自然窗只需读证据 + 幂等记 `ALREADY_DONE`，不得重跑修复或扩大范围。

1. **K3-20261226-01（DONE by host）**：`scripts/money-keyword-page-map.py` 与 `scripts/build-priority-action-queue.py` 的 `--selftest` 临时目录处理已加固——优先系统 temp（创建+写+删三探通过才用，否则回退 `.hermes/tmp`）；清理带 ACL chmod 重试，失败只打 `RESIDUE_WARNING` 不阻塞、绝不需要提权；两 selftest 启动时自动清扫本脚本前缀历史残留（`wm-selftest-*` / `priority-queue-*`，仅限系统 temp、仓库根、`.hermes/tmp` 三个已知位置）。实测：两 selftest 默认权限 **exit 0**（16/16 与 PASS）；`.hermes/tmp` 与仓库根该类残留 **0**（4 个历史残留已由启动自清移除，根目录空壳 `tmp0zmksbfc` 已 rmdir）；`git status` 无该类 untracked；原 selftest 检查能力未减（16 项全过）。12-25 weekly 那种「清理 4 个 selftest 残留 → danger-full-access approval/asked → 无回 应 → stale lock → FAILED」死链不再可能由此产生。
2. **K3-20261226-02（DONE by host，lane 等效命令文件化）**：`scripts/verify-k32-natural-run.mjs` 的 `findZstdCapableNode()` 现记录每个候选的探测失败原因（含 spawnSync `EPERM`），全部失败时报错信息包含逐候选原因 + **可重跑的 bundled-node 等效命令**（`"%LOCALAPPDATA%\Programs\DeepSeek Harness\resources\runtime\primary-runtime\dependencies\node\bin\node.exe" scripts/verify-k32-natural-run.mjs <原参数>`）。host 环境实测：默认 node `--selftest` = **11/11 PASS exit 0**（无回归）；`--date=2026-12-26 --lane=ZP-k3-review` 实跑 = **exit 0 `VERIFIED_PASS`**。DSH lane 沙箱 EPERM 为外部限制（卡内明示允许文件化等效命令路线）；expectedModel / verdict 门禁 / 输出栏位 / `.dsh` 配置均未改。
3. **边界**：两卡均零 `src/`、零页面、零 queue 状态、零 schedule 变更、零模型/sandbox 配置变更、零 push；今晚 18:07 watchdog / 18:17 daily / 20:17 blog 照常自然轮，daily 收尾把两卡记 `ALREADY_DONE`（evidence = 本节 + git log 对应 commit）；weekly 下一自然轮 2027-01-01 19:23 按卡内 7/14/28d retest 观察不再出现 approval 死链。

## 十二、车道 approval/asked 死锁处置协议（2026-12-27 起生效，host + watchdog 适用）

> 背景：12-25 weekly 与 12-27 blog 两次同款事故——车道会话在「跳出 workspace-write 沙箱执行 git commit/push」时发 `approval/asked`，headless 无应答 → 会话冻结、无 finish、锁陈旧、**站点连续多日无部署**（12-24 13:13 后 CF 无 build，K3 12-27 指出）。

1. **检测判据**（watchdog / host 任一适用）：目标 lane 会话 zstd 日志存在 `approval/asked` 帧 且 其后 `session` 最后帧时间冻结 >60 min；或 lane.lock 持有 >3600s 且当日无该 lane 报告。
2. **host 处置 SOP**（顺序执行，不得跳步）：
   a. 只读取证：解 zstd 会话日志，确认「守卫/JSON 校验是否已 PASS、staged 内容是否与卡 write_scope 一致」，写成 forensics 文件落 `docs/assets/<日期>/`；
   b. 报告 K3 二选一：**A** K3 在 DSH 桌面端批准该 approval（车道自行闭环）；**B** 授权 host 接管最后机械步骤（commit + push，须引用 forensics 证据，不得代写内容、不得绕钩子）；
   c. host 接管提交时：只提交车道已 staged 的自有交付（先 `git diff --cached --name-only` 核验无外夹带），commit message 标注卡 ID + 「completed by host after lane approval deadlock」+ forensics 路径；
   d. 接管后不杀会话、不删锁记录；挂起会话若事后被批准，其 commit 将因 index 已清而空跑（幂等无害）；watchdog 下一轮照常回收陈旧锁。
3. **车道侧预防**（lane prompt 已含）：优先在沙箱内完成可沙箱步骤；需要 danger-full-access 的 commit/push 每会话只重试一次，第二次必改走「报告 + 等授权」，不得反复发起 approval。
4. **部署连续性红线**：任何一天 20:00 +08 时若远端 main 自 48h 前仍无新部署且有已验证待上线 src 变更，watchdog 报告必须把「站点部署停滞」列为 problems 项，不得只写字道 verdict。

## 十三、K3 2026-12-27 20:16 拍板：P0 真值修复严格等 12-30 冻解 + 已批准包只走 host 沙箱外执行（DSH 五车道必读）

> 来源：K3 2026-12-27 20:16 指令采纳推荐①（严格等 12-30 冻解后执行，避免污染刚上线的月曆观察窗），并批准 W1＋W1m 与最优推荐并入的 P0-Fm，授权 host 清理陈旧队列卡。host 已完成 queue-only 清理与备份（详见 `docs/assets/2026-12-27/queue-cleanup-backup/cleanup-result-summary.json` 与 `docs/2026-12-27-country-sliced-flywheel-and-lane-selfheal-report.md` 补充记录）。

1. **冻解前硬边界（至 2026-12-30 00:00 +08 前）**：任何 DSH 车道不得修改或夹带以下 P0 相关文件的 `src/` 变更（无论写入还是 staged 残留）：
   - `src/data/products-content.ts`、`src/data/sku-seo-data.ts`、`src/data/product-faqs.ts`、`src/data/products.ts` 中的 `waterproof-stickers`、`fruit-food-label-stickers` 相关条目；pet-food `pet-food-sticker-printing-guide`（W3 与 W2 **尚未获批准**，即使 12-30 后也不得自动执行，须另获 K3 批准）。
   - **月曆 D7 观察保护**：`/en/blog/calendar-printing-guide/`（`en.json` 的 `calendar-printing-guide` 条目）已于 `2026-12-27 17:21 +08` 部署上线，卡 `TASK-20261226-AEO-SPEC-CTR-CALENDAR-PAPERBAG` 已 `DONE_DEPLOYED`，D7 节点 `2027-01-03`。冻结窗内**严禁重做或再次修改该条目**；下一 blog 自然窗 `2027-01-02 20:17` 只做幂等核验。`FIX-20261126-ROLLUP-NAMING-ALIGNMENT` 仍为 `SCHEDULED`、`approval_gate_satisfied=false`（next_check `2026-12-30`），不等于获批。
2. **已批准延期执行卡（只归 host，不交 DSH 车道写码）**：`QUALITY-20261230-WATERPROOF-TRUTH-W1-PACKAGE`（`status=SCHEDULED`、`next_check=2026-12-30`、`approval_gate_satisfied=true`、`owner_lane=host-manual-session`）。DSH 五车道不得自行把它改为 READY、不得认领执行、不得手工改写其逐字稿。
   - 12-30 起由 host/获授权主控会话在 DSH 沙箱外执行：
     1) 核查 `lane.lock` 不存在、`SESSION_LOCK.md` 双条件锁协议满足、并发会话 ≥15 min 无写入；
     2) 跑 `python scripts/apply-waterproof-w1-package.py`（默认 dry-run，核对锚点）；确认无误后跑 `python scripts/apply-waterproof-w1-package.py --apply`（脚本内置 `<2026-12-30` 硬拒绝 exit 20，沙箱测试已全部通过，证据 `docs/assets/2026-12-27/w1-package-apply-script-verification.json`）；
     3) 跑本地 guards 与 `npx tsc --noEmit` 与本地 SSR 探针，确认 title/H1/canonical 未变、6 个 URL 目标正文/meta 与批准稿逐字一致；
     4) 精确 pathspec 提交本批文件（绝不 `git add -A`、绝不 stage 他人 dirty 的 `public/sitemap*.xml`），经 `scripts/safe-push.mjs` 攒批一次 push，做 CF verify-deploy 与线上生产探针；把本卡与结果登记为 `DONE_DEPLOYED`（登记实际部署时间作为后续排名实验 confounder）。
3. **12-31 waterproof 桥接卡顺序锁**：`TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE` 已加 `depends_on_card="QUALITY-20261230-WATERPROOF-TRUTH-W1-PACKAGE"`。在 W1 真值包上线并完成线上验收前不得执行；W1 上线后桥接卡须另开干净 PT 窗口并刷新 query×page 基线，不得与 W1 混成同一变量窗口。原有 gate=false 与 SCHEDULED 状态保持不变。
4. **preflight / board 本地修复说明**：`scripts/lane-preflight.py`（统一 UTF-8 解码与 stderr 摘要）与 `scripts/build-coordination-board.py`（唯一临时文件原子替换 + 并发重试）已在本地磁盘修复并通过 `scripts/selftest-lane-board-preflight.py`（12 并发进程＋并发读 12/12 PASS）。`lane-bus start` 会自动使用本地修复版；不得回滚这两个本地脚本到旧版。注意 `build-coordination-board.py` 被 `.gitignore` 的 `scripts/build-*.py` 忽略，commit 须由 host 显式加例外或 `git add -f` 单独提交，车道不得代提交它。


## 十四、DSH 车道“沙箱内交付＋host 非沙箱提交”收口协议（2026-12-27 起生效，根治 commit approval 死锁）

> 背景根因：切到 DSH schedule 触发后，Windows wrapper 在 host 侧跑 `lane-git-commit.py` 的链路随 `\ZP-*` Disabled 不再执行；契约原先要求“提交走会话自己的 safe-push 口径”，迫使车道在 `workspace-write` 沙箱里跑 `git commit`（写 `.git/index` + bash pre-commit），必触发 `approval/asked` 永久冻结（12-25 weekly、12-27 blog 同款），是“内容写完却 3 天没部署”的直接原因。本节取代 §十二.3 中“车道可自行尝试 commit/push”的表述。

1. **车道沙箱内唯一收尾动作（禁止 git 写操作）**：
   - 车道完成内容修改与本地 guards（guard 在沙箱内可跑则沙箱内跑；JSON/slug/内链断言必须通过）后，**不要运行 `git add` / `git commit` / `git push` / `safe-push.mjs`**，也不要为 git 写操作申请 `danger-full-access`。
   - 用 file/write 工具把本批**精确相对路径**写入 `.hermes/logs/deliverables-<本车道名>-<YYYY-MM-DD>.json`（UTF-8、合法 JSON）：
     ```json
     {
       "lane": "ZP-daily-content",
       "date": "2026-12-27",
       "card_id": "对应队列 task_id（纯报告/无卡可省）",
       "files": ["src/data/example.ts", ".hermes/reports/example-verify.json"],
       "note": "已通过的 guard 名称与结果摘要"
     }
     ```
     只列本轮自己改动的文件，不列他人文件，不列 `public/sitemap*.xml` 或共享运行时状态（`lane-runs.jsonl` / `lane-status*` / `run-context-*` / `coordination-board.json` 等）。纯只读或 NO_OP 不写清单（若旧清单残留，覆盖写本轮真实清单或保持空 `files`）。
   - 当日报告 `DELIVERED` 行列出同一文件集合与 guard 结果，明确写 `PRODUCTION_DEPLOY: PENDING_HOST_FINALIZE`（未由 host 提交前不得写已上线）。
   - 最后照常 `scripts\lane-bus.cmd finish ...`：`dsh-lane-bus.py` 会自动读取清单写入总线 `files` 并标 `host_finalize=PENDING_HOST_FINALIZE`，同时释放锁。**完成 finish 即算车道工作完成，不需等 commit。**

2. **host 非沙箱统一收口（`scripts/host-lane-finalize.py`）**：
   - host / 获授权主控会话在车道 `finish` 且 `lane.lock` 已释放后执行：先默认 dry-run（`python scripts/host-lane-finalize.py --lane <lane>`）核对清单，再 `--apply` 执行。
   - 严格只提交清单内文件（`git add -- <清单>` + `git commit ... -- <清单>`，真实跑 pre-commit 钩子，绝不 `--no-verify`）；若存在他人已 staged 的非本批文件则拒绝执行（`FOREIGN_STAGED_FILES_ABORT`），绝不代撤或夹带。
   - **`src/` 门禁**：清单含 `src/` 文件时必须 `--card <task_id>`（或 manifest `card_id`）指向 `strategy-task-queue.json` 中 `approval_gate_satisfied is True` 且 `next_check` 含已到期 ISO 日期（`<= 执行日`）的卡；冻解前 §十三 的 P0 卡只有 `2026-12-30` 到期后才可能过门。任一路径被拒或缺失即整批拒提（不半包上线）。
   - **push 与 CF 配额**：默认仅当本次提交含 `src/` 文件时才调用 `node scripts/safe-push.mjs`（默认 `origin_ssh`，内置 10min 防撞与攒批门）；纯报告/docs 提交默认只本地 commit 攒批（`SKIPPED_NON_SRC_LOCAL_BATCH`），不单独触发 Cloudflare Pages build。绝不 raw `git push`。
   - **总线不重复**：回执写 `.hermes/logs/host-finalize-runs.jsonl` 与 `.hermes/logs/host-finalize-latest.json`（`host_finalize` 汇总查询以这两个文件为准），**不向 `lane-runs.jsonl` 追加第二条 run 行**，不干扰自然轮 verdict 与幂等键计数。
   - 同一清单重复跑 `--apply` 若发现无 diff（已被接管或已提交）返回 `ALREADY_COMMITTED_NO_DIFF`，幂等无害。

3. **watchdog 与 k3-review 的对账口径更新**：
   - 除 DSH delivery / session turn / `lane-runs.jsonl` / 当日报告外，增加核对 `host-finalize-runs.jsonl` 与 `git ls-remote origin_ssh main`：车道已 `PENDING_HOST_FINALIZE` 而 host 尚未收口时记为待办（提示 host 执行 finalizer），**不得**归因成“车道偷懒未 commit”或要求车道在沙箱里补跑 git。
   - 12-27 之前遗留的挂起会话 `approval/asked`（如 blog 会话 `4d2e6c0c-2fac-416c-95c9-e4e8a5e4120b`）：其 staged 交付已由 host 在 `5235bdab` 接管上线，K3 或 host 可在 DSH 桌面直接 **reject / 关闭该 approval**（或保持挂起不处理，不影响后续新会话）；不要点 approve 触发重复动作。
