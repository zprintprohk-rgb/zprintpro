# ZprintPro 近 3 日 AutoClaw2 / DSH 执行审计、模型切换自锁修复与 12-24 带钱词页排名复核

> 报告日期：2026-12-24（周四，10:05 Asia/Shanghai 定稿）
> 角色视角：首席 SEO／AEO／GEO 数据战略分析师 × PM × 项目负责人
> 对齐战略：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md`、`重要文件/2026-12-23-three-site-money-word-review-and-next-flywheel-strategy.md`（含 §15 第二轮补记）
> 真实经营主链路：搜索／AI 推荐 → 落地页 → 规格与预期管理 → WhatsApp／邮件／报价表单 → 合格询盘 → 人工报价 → 人工确认订单 → 线下收款
> KPI 口径（§0.37）：GSC 点击 / 曝光 / CTR / 平均排名 + 固定词集带钱词首页词数（pos≤10）与关键词行数；property / page / query×page 三层分开，不互算覆盖率；不接 GA4／008／订单。
> 本轮 `src/` 改动：**0**。本批为**编排层自愈、执行日志审计与数据供给**，DSH 五车道直接读工作区 `F:\zprintpro-nextjs` 文件，保存即生效，无须部署即可让 12:05 后的自然轮受益。

---

## 〇、直接回答：近 3 日 AutoClaw 的执行日志和执行结果读了吗？

**读了，而且读到了 AutoClaw2 进程内部的 SQLite 执行库与逐字稿原文，不是只看目录或文件 mtime。**

先纠正一个容易看错的位置：AGENTS.md §0.35.1 表格里写的 `C:\Users\Administrator\.openclaw-autoclaw\cron\jobs.json` 对应的是**旧版 AutoClaw 1**，该目录已约 51 天无更新，且当前连 `cron/` 子目录都不存在。本机当前真实运行的是 **AutoClaw2**（`C:\Users\Administrator\AppData\Local\Programs\AutoClaw2\AutoClaw2.exe`，4 个进程自 2026-12-23 09:42 运行至今），真实数据与执行库位于：

- 主库（只读 `mode=ro` 查询）：`C:\Users\Administrator\AppData\Roaming\AutoClaw-official\accounts\bb1cf3d50d082f1ba2669d419a6eabd412d6474b426aef3bbf417e2604ed3beb\runtime\runtime.sqlite`
- 执行表：`scheduled_tasks` / `scheduled_occurrences` / `scheduled_occurrence_attempts` / `scheduled_program_run_results` / `work_runs` / `work_events`
- 逐字稿转录：同 `runtime\traces\<sessionId>\transcript-*.jsonl`
- 主日志与模型用量：`AutoClaw-official\logs\zwork-main-2026-12-2{1,2,3,4}.log`、`model-token-usage.log`
- 仓库内 AutoClaw2 临时工作产物：`F:\zprintpro-nextjs\.zwork\`（最新文件停在 12-23 12:35）

---

## 一、AutoClaw2 近 3 日执行日志与结果真相（12-20～12-24 09:40）

### 1.1 定时任务层：0 个启用中的定时任务
- `scheduled_tasks` 全表仅 **2 行**，`status` 均为 **`disabled`**（「V28.5 开跑哨兵 / 检查 ARK 账户是否已充值」类历史任务），最后一次 `scheduled_occurrences` 触发时间换算约在 10 月中旬，结果摘要为「ARK 账户仍为 OVERDUE，未启动 runner」。
- `scheduled_registered_programs`、`scheduled_program_run_results` 均为 **0 行**。
- **结论**：近 3 日 AutoClaw2 没有任何定时调度执行结果；它的所有产出都来自**人工会话 run**。

### 1.2 人工会话 run 总账（`work_runs`，12-20 00:00 UTC 起，`workspace_root` 为 `F:\zprintpro-nextjs`）
- 共 **46 个 run**：`completed` **19**、`merged` **17**（后台任务/监控事件并入前轮）、`failed` **9**、`stopped` **1**。
- 模型通道两类：
  - 智谱托管 `zai_auto`（`autoglm-acceleration-api.zhipuai.cn`，thinking_level=`high`，窗口 300K）；
  - 自定义 `deepseek-flash`（`https://api.deepseek.com/anthropic`，`anthropic-messages`，thinking_level=`high`，窗口 1,048,576）。
- **最后一次任何运行停在 2026-12-23 12:36:03（北京时间）**，此后约 **21 小时零运行**（GUI 开着但没人再发指令）。

### 1.3 9 个 `failed` 的精确错误码（来自 `work_events` `run.failed` 字段，不猜不蒙）

| 北京时间 | run_id 前缀 | 模型 | 错误码 | HTTP / 详情 |
|---|---|---|---|---|
| 12-20 09:00 | `18422e4e` | `zai_auto` | `managed_model_rate_limited` | 403 · 系统繁忙限流（requestId `22cc8c5e-…`） |
| 12-20 09:54 | `6de7c130` | `zai_auto` | `managed_model_points_insufficient` | **402** 智谱托管积分不足（`b7ee0e52-…`） |
| 12-20 09:56 | `04a34067` | `zai_auto` | `managed_model_points_insufficient` | **402** 智谱托管积分不足（`d8c002ba-…`） |
| 12-22 02:29 | `3e4af1b4` | `zai_auto` | `managed_model_points_insufficient` | **402** 智谱托管积分不足（`08e9ab55-…`） |
| 12-22 03:21 | `b0751acc` | `deepseek-flash` | `third_party_model_payment_required` | **402** DeepSeek 欠费（`75d2ad0c-…`，input/output tokens = 0，1.4 秒秒败） |
| 12-22 13:27 | `25924191` | `deepseek-flash` | `third_party_model_payment_required` | **402** DeepSeek 欠费（`507263ad-…`） |
| 12-22 18:16 | `af40091b` | `deepseek-flash` | `third_party_model_payment_required` | **402** DeepSeek 欠费（`4571efd5-…`，7.3 秒 0 输出） |
| 12-22 20:06 | `1da1841d` | `deepseek-flash` | **`context_exceeded`** | HTTP 400 `max_tokens`（上下文 839,789 tokens 区间） |
| **12-23 12:36** | **`115be9e4`** | `deepseek-flash` | **`context_exceeded`** | **HTTP 400 `max_tokens`：消息 667,507 tokens + 请求 max_tokens 381,213 = 1,048,720 > 上限 1,048,576**（req `7a5a47d6-718c-4a78-966c-780c5d7b9c3e`） |

另有 12-22 21:17 一次 `stopped`（用户停止）：当时 AutoClaw2 报告 F 盘 `disk 51` 硬件错误导致 `.git` 对象库读取崩溃（exit 127），请示是修 F 盘还是临时用 C 盘克隆继续。

### 1.4 AutoClaw2 实际做成了什么（均已进远端 main，绝非零产出）
12-22 ～ 12-23 中午，AutoClaw2 的 `deepseek-flash` 会话完成了 12-20 战略的大部分 P0/P1 与 P2 批次，并逐批做了线上探针回填（即 12-23 主战略报告 §12.1 所称「批次 A：12-22 P1-2…P2-5」的主体）：

| 批次 | 代表提交 | 内容 |
|---|---|---|
| P0-1 + P0-4 批 3 | `c585f1bf` | en small-batch 删除矛盾 A4 阶梯块、真值 4 页收口 + 50-poster 无源折扣族清理 |
| P1-1 books | `20ce8387` + `cc8386a6` | category/books quickAnswers HTML `<a>` 未解析导致转义文本外露改 Markdown 链接、首屏交易化修复 |
| P1-2 rush | `d808f3ed` | rush 价格表紙袋 100 個→10 個真值修复、承接与归因模块 |
| P1-3 catalog PDP | `1e0db2cc` | en catalog-printing PDP 采购字段强化 + MOQ 行单位 bug 修复（CSV 源头重生成） |
| P1-4 T1 保护 | `b6dace79` | en T1 新进词台账、stickers 分类页真值与 guide 内链 |
| P2-2 月曆 PDP | `b7382405` | `月曆印刷` 主词对齐（title equiv 54）、交期口径统一、指南内链 |
| P2-3 books CTR | `960f30b8` / `9e3aef2f` / `3d57624d` | en books meta 模板与 MOQ 100+ 矛盾修复（源在 `lib/seo.ts`）及 23 个 SKU 同类模板清理 |
| P2-1 / P2-1b hubs | `d1f45c30` / `bf941b3c` / `e9384fae` / `1f754584` / `6d0c1695` / `031e73dc` | zh posters/stickers/flyers hub 无源统计与耐候/交期承诺清理、海报族主承接归一、价格阶梯与对比表真值 |
| P2-5 指纹轮换 | `4dacb377` | 页脚抄站指纹 `ZP-OC-2610` → `ZP-OC-2612` |
| P2-4 GEO 引擎探测 | `690946f0` / `0dbdb735` | AIO/Perplexity/Copilot 实测不可用证据与 K3 待拍板决策包 |

### 1.5 接力中断点核查：`k3_fix_apply*.py` 不必也不应重跑
- AutoClaw2 最后一轮（12-23 12:32～12:36，`context_exceeded` 死掉）正在执行 `.zwork\artifacts\ef5dcfbc-…\k3_fix_apply.py`（后拆 `k3_fix_apply2.py`），内容是 12-23 12:05 k3-review 报告的 **T1（R1–R7/R9）与 T2（O1–O5）** 残片补丁。它只成功写了前 3 个文件（`sku-seo-data.ts`、`products-content.ts`、`products.ts`），第 4 个文件 `product-specs-i18n.ts` 因锚点不匹配抛异常中断，随后上下文撑爆。
- **该接力棒已于昨天傍晚由 Kimi Work 主会话完整重做并上线**：Commit `00e4e6ec`（T1/T2），随后 T1/T2 25/25 线上 PASS 与证书整包 `5d196719` 10/10 线上 PASS。
- 本日对 `k3_fix_apply.py` 目标残句做 12 项源码复查：10 项 **CLEAN**；2 项子串命中经上下文核查**不是错误残留**——
  - `最小ロットは10枚からです`（`product-faqs.ts` 2 处）实为**贴纸 FAQ（10 张起订真值正确）**与 **A5 传单 FAQ**，AutoClaw2 脚本想匹配的海报 ja 长句已不存在；
  - `HK$2.5-18/個` 在 `buying-guides.ts`（表格写 MOQ 100 個）与 `products.ts` `food-boxes`（`price_range: 'HK$2.5-18/個'`、`basePrice: 2.5`、`minQuantity: 100`）**就是 `products.ts` 当前真值本身**。
  - 因此**绝不重跑 AutoClaw2 的旧脚本**（否则会把正确真值改坏或锚点报错）。

### 1.6 底层环境与账户状态实测（2026-12-24 09:35 左右）
- **DeepSeek 官方余额**：只读 `GET https://api.deepseek.com/user/balance` 实测 `is_available: true`，`topped_up_balance: "9.97"` CNY（充值余额 ¥9.97、赠送 0）。余额虽非零，但对 AutoClaw2 那种单轮缓存读取 2,000 万～3,200 万 token 的重型会话**只够短期周转**，调度车道已切走模型后无需再为它充值。
- **F 盘健康**：剩余空间 **234.29 GiB / 487.51 GiB（48.1% 空闲）**；Windows System 日志近 36 小时 disk/Ntfs 警告错误仅 **1 次（disk 52）**，未见 12-22 晚那种持续 `disk 51` 风暴；`.git` 操作、`git fetch`、索引读取与 `tsc` 均正常。磁盘硬件仍有偶发告警，建议后续由 K3 在管理员窗口做一次离线磁盘健康检查（本无人值守会话不跑 `chkdsk` 等破坏在线锁的操作）。

---

## 二、DSH 五车道近 3 日结果与昨晚 K3.2 Flash 切换现状

- `lane-runs.jsonl`（总 203 行）近 3 日：daily 12-21、12-22、12-23 连续 3 天失败（前两天混合锁冲突与 402；12-23 18:17 轮为 47 次工具调用后 402 `request_id=74063ef6-…`）；watchdog 多轮 `PARTIAL`；k3-review 12-22、12-23 上午出报告（`PARTIAL`），但其 12-23 报告产出的 T1/T2 已由人手会话在 `00e4e6ec` 收口上线。
- 昨晚（12-23 21:20）已完成 K3 拍板的模型切换：DSH desktop 进程 `agent-default-model` 在线切为 `kimi-coding / k3d2-flash / reasoningEffort=low`（K3.2 Flash 标准思考），内存、`cordis.patch.yml`、模型目录与隔离测试会话 `lastUsed` 四重验证一致（详见 12-23 汇报）。
- 切换后尚无 ZP 自然定时轮触发（切换在 12-23 21:20，晚于当天最后一轮 18:17）。今日 09:47 重算 `lane-status.mjs --days=7`：5 条车道今日全部 **`PENDING`（触发点未到或宽限期内）**，下一次触发为今日 **12:05 k3-review → 18:07 watchdog → 18:17 daily**，随后周五 12-25 19:23 weekly。Windows `\ZP-*` 五条核心任务保持 `Disabled` 未动。

---

## 三、本轮发现并修复的关键回归隐患（递归自进化核心交付）

> 如果不修本节，昨晚的模型切换会「名义切换成功、实际 12:05 / 明天 19:23 自我 BLOCKED 空转」。

### 3.1 隐患一：历史 DeepSeek 402 会把新模型车道「自我熔断」
- 昨天为 402 写的契约 `lane-results-bus-contract.md` §〇.五-2 规定：**只要 `lane-status.json` 里存在本车道或全局 402 `request_human` 且未被新成功轮解除，本轮直接写 `BLOCKED` 立即收尾**。切换后第一条车道还没发请求，就会因昨天的 402 记录自杀。
- 同样的话还硬编码在明天 weekly 任务卡 `TASK-20261225-WEEKLY-FIXED-SET-AND-GEO-GSC` 的 `approval_gate`（队列 JSON 与 `docs/assets/2026-12-23/next-stage-task-cards.json` 各一份），明天 weekly 读到它也会照章 BLOCKED。
- 机器字段层面：`lane-status.mjs` 把历史 402 统一算成 `recovery_plan.action = request_human`，并写「恢复前禁止自动重试」。

**已落地修复（4 个文件，均先备份至 `.hermes/backups/model-switch-contract-fix-20261224-094633/`）**：
1. **契约 §〇.五-2 重写**：明确 K3 模型切换事实与 Kimi 订阅渠道；规定**切换时点（12-23 21:20）前的历史 DeepSeek 402 已被模型切换策略解除，车道不得据此写 `BLOCKED` 收尾**，本轮照常工作；**402 熔断只对「本轮自身真实返回的 402/QUOTA」生效**（遇到则写已完成部分 + `BLOCKED` 并立即 `finish` 释放锁，禁止原地重试烧额度；仍禁止改 `.dsh` 凭据配置）。
2. **`scripts/lane-status.mjs` 状态感知**：新增 `currentDshDefaultProvider()`（只读 `profiles/desktop/cordis.patch.yml` 的 `agent-default-model` provider 块，不涉密钥）。当当前默认 provider 非 `deepseek-official` 时，历史 402 的 `recovery_plan.action` 自动归为 **`retry`（`retry_after_days: 0`）**；若未来有人切回 `deepseek-official`，该逻辑自动恢复原 `request_human` 保护。`consumers.primary` 文案同步更新。
3. **weekly 卡 `approval_gate` 两处同步**：改为「历史 DeepSeek 402 不阻断本轮，仅本轮自身真实 402 才 BLOCKED」。队列 JSON 用 `indent=1` 序列化并断言 **仅 1 个字段（1 行 diff）**变化、其它任务零改动。
4. **预检不会误拦核实**：源码核对 `lane-preflight.py` `check_dsh_runtime` L217–220，`--runtime dsh`（`dsh-lane-bus.py` `preflight()` 固定传参）直接返回 `ok: True`，不执行 Windows wrapper 的 `ALLOWED_FLASH_MODEL = deepseek-flash*` 白名单与 `DEEPSEEK_API_KEY` 环境变量检查。故 DSH 五条原生调度预检不会被白名单卡住（Windows wrapper 保持 Disabled，未改）。

**验证结果**：重跑 `lane-status.mjs` 后，12-21～12-23 历史 `FAILED` 402 日的 `recovery_plan.action` **全部为 `retry`**；今日各车道为 `PENDING` / `none`（触发点未到，合理）。

### 3.2 隐患二：5 张 11 月陈旧 `READY` 卡可能在今晚恢复产能后污染 D7 实验窗
- 队列当前状态分布：总数 85（`DONE` 45、`SCHEDULED` 13、`WAITING_K3` 10、`BLOCKED_INFRA` 6、`READY` 5，其余已关闭/合并 6）。
- 这 5 张 `READY` 卡全部产自 10-30～11-26。今天 18:17 daily 一旦恢复产能并消费 `READY`，可能直接去改 `food-boxes` / `a2-posters` / `transparent-stickers` / `small-batch-stickers` / doujin 页——既污染正在跑 D7 的批次 A/B 变量，也违背 §12.4 对 `small batch stickers`（当前固定集位次 **8.75**，HOLD）的保护纪律。

**已落地护栏（不改 `status`、不越权替 K3 审批，深比较证明只有这 5 个 `result` 字段被加前缀）**：
- `ASSET-20261030-PACKAGING-PROCUREMENT-ASSETS`：线上实抓 `paper-bags` / `books` / `educational` / `posters` 四类目页，**4/4 完整组件标题精确命中**（如「紙袋報價尺寸輸入模板（一表交齊，即刻報價）」），确认属 `ALREADY_VERIFIED_LIVE`；前缀写明「禁止重建、幂等跳过」（其实早已由 `f1fae3ac` 建置并随后续批次上线）。
- 其余 4 张：`result` 前缀统一标 **`SKIPPED_DUE_TO_D7_FREEZE_WINDOW`**（2026-12-30 批次 B D7 门控与 K3 复核前，车道只读核验不改 `src/`）。
- 契约 §〇.五-3 同步写入该规则，说明 `status: READY` 在此仅为 host 历史记账、不构成 12-30 前改 `src/` 的授权。队列其余 80 张卡及这 5 张卡的所有非 `result` 字段深比较全部相等（`status_policy` 未触碰）。

### 3.3 自检汇总（全部实跑通过）
- `python scripts/dsh-lane-bus.py selftest` → **10/10 PASS**
- `python scripts/money-keyword-page-map.py --selftest` → **14/14 PASS**
- `node scripts/guards/rule-translation-guard.js`（门童 #21） → **0 命中，3 条绑定 sha256 全一致**
- `node scripts/check-brand-mentions.mjs --strict` → **A 类 0 命中 [PASS]**
- `npx tsc --noEmit` → **exit 0**（耗时约 12 秒）
- `node --check scripts/lane-status.mjs` → **语法通过**

---

## 四、最新 GSC 复核（12-24 09:44 拉取）：固定词集与「词 ↔ 页」精确关系

> 数据来源：`docs/assets/2026-12-24/gsc-query-page-28d.csv`（GSC Search Analytics API `dimensions=query,page`，抓取时间 2026-12-24T09:44:06+08:00，manifest `status: OK`，CSV sha256 `99f464ea24859430ac1c7195d2db93aadcfe3550c…`），请求窗口 **2026-11-26…2026-12-23（28 个有效日，`actual_data_end = 2026-12-23`）**；词页表由 `python scripts/money-keyword-page-map.py --current 12-24 --previous 12-23` 生成。query×page 为联合维度子集，`COVERAGE_NOT_COMPARABLE`。
> **防过度解读声明**：与昨天包（窗口止 12-21）相比只多了 12-22 一个完整数据日、滚动移出 11-25；批次 A（12-22 上线）在当前 28 天窗内最多只有 1～2 个有效曝光日，批次 B（12-23 20:09 上线）完整覆盖天数为 **0**。以下变化**只作方向观察，不作 SEO 因果声明**，D7=12-29 / 12-30 复测纪律不变。

### 4.1 三语 query×page 子集与固定词集 KPI（分母锁死）
query×page 联合子集整体：**3,065 行 / 2,298 查询 / 364 页面 / 84 点击 / 23,377 曝光**。

| 固定词集 | 固定分母 | 12-23 T1(≤10) | **12-24 T1** | 12-24 T2(11-20) | T3(21-50) | T4(>50) | `no_row` | 可见词曝光 | 固定集 CTR | 加权位次 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| zh-hk 固定带钱词 | 126 | 21 | **20** | 20 | 66 | 19 | 1 | 12,208 | 0.123% | 35.55 |
| en 固定词集 | 213 | 11 | **11** | 33 | 53 | 9 | 107 | 2,057 | 0.146% | 26.03 |
| ja 固定保护词 | 12 | 3 | **3** | 1 | 4 | 4 | 0 | 401 | 0% | 44.37 |

- **zh T1 21→20 的唯一变动词是 `海報印刷即日`**，但它正好说明为什么必须同时看跨页位次与本页自身位次：
  - 跨页 `query_weighted_position`：9.63 → **11.51**（所以掉出固定集 T1）；
  - 主承接页 `/zh-hk/product/same-day-flyers/` **自身行 `main_position`：9.25 → 9.21（仍在首页且微升）**，自身曝光 12→14、词总曝光 30→39。
  - 裁决：**HOLD 观察，不改 title、不动承接页**，属跨页其它页面曝光分布变化导致的跨页均值微移，不是目标页掉首页。
- **en 固定集 T1 = 11（与昨天持平）**，成员为：`what is the standard size of a calendar?`（2.20）、`flyers – a4, a5, a6`（4.89）、`cheap die cut stickers with unique custom shapes.`（5.00）、`c109 doujin`（5.22）、`is it worth paying for expedited book printing or should i just plan ahead?`（7.33）、`doujin printing`（7.60）、`how do i choose the right size wall calendar for my space?`（8.00）、`small batch sticker printing`（8.42）、`small batch stickers`（8.75）、`a4 flyer`（9.00）、`school exercise book printing`（9.93）。其中 AEO 问句/尺寸规格词占 4 席以上，再次印证 en 语言站的可见 T1 结构偏**规格/采购问答**而非泛行业大词。
- **ja T1 = 3**：`環境配慮素材 紙袋`（跨页 9.57，承接 `/ja/product/eco-paper-bags/`）、`環境配慮 紙袋`（跨页 5.62，同页）稳在首页；新增的第三个 T1 `中 綴じ 冊子 印刷 激安` 跨页 7.75 **但曝光仅 4 次**，属低展示波动，不作为 SCALE 依据。`紙袋 強度` 出现低曝光行（3 次，跨页 37.33），保护词 12/12 均在固定表观测，12-27 复测门继续。

### 4.2 zh-hk 重点行业大词与带钱词：跨页位次 vs 主承接自身行（12-23 → 12-24）

| 关键词 | 曝光 23→24 | 跨页加权位次 23→24 | 主承接页自身位次 23→24 | 当前观测主承接页 | 本轮裁决 |
|---|---:|---:|---:|---|---|
| 透明貼紙印刷 | 5→5 | 6.20→**5.80** | 5.75→**5.25** | `/zh-hk/product/transparent-stickers/` | **稳在 T1**，HOLD 不动 title |
| 證書印刷 | 15→15 | 11.40→11.40 | 9.62→9.62 | `/zh-hk/blog/certificate-printing-guide/` | PDP 链接已桥接，Blog 行已在首页；冻结至复测 |
| 即日印刷 | 24→26 | 10.42→10.42 | 10.62→**10.61** | `/zh-hk/blog/rush-printing-hk-guide/` | 卡 10～11 门槛，12-30 后执行 rush 精确词桥卡 |
| 可移貼紙 | 94→93 | 17.98→**17.82** | 12.98→12.98 | `/zh-hk/product/removable-stickers/` | PDP 自身 12.98，G2 第一梯队；D7 后锚对称 |
| 食品包裝印刷 | 411→416 | 17.74→18.25 | 13.63→13.67 | `/zh-hk/product/food-boxes/` | Blog 已有 3 链；等 12-29/30 后启动 G2 比价桥卡 |
| 即日急件 | 44→45 | 13.80→**13.62** | 12.73→**12.43** | `/zh-hk/blog/rush-printing-hk-guide/` | 微进，与 12-30 rush 精确词桥合并单变量 |
| 防水貼紙 | 17→18 | 34.76→**33.45** | 16.57→**15.88** | `/zh-hk/product/waterproof-stickers/` | PDP 自身 15.88 接近 T2 上沿，承接正确 |
| 戶外貼紙 | 417→446 | 38.69→39.89 | 18.46→**18.29** | `/zh-hk/product/waterproof-stickers/` | **跨页被可移/海报页稀释**：PDP 自身 18.29 但跨页近 40；错配内链锚对称排在 12-30 后 |
| 學校印刷 | 107→111 | 23.62→**22.97** | 14.07→14.12（Blog） | `/zh-hk/blog/campus-education-printing-pillar-guide/` | Blog 吞流型，Blog 自身 14.12 近首页 |
| 紙袋印刷 | 382→377 | 34.25→34.58 | 30.31→30.94 | `/zh-hk/category/paper-bags/` | 深位整页竞争力，非急改项 |
| 月曆印刷 | 717→726 | 33.04→33.46 | 21.89→22.37 | `/zh-hk/product/custom-calendars/` | 曝光第一大词（726），P2-2 刚上线 2 天，严格等 D7 |
| 宣傳單張印刷 | 302→300 | 44.61→44.67 | 35.75→36.52 | `/zh-hk/category/flyers/` | 深位，30/60 天权重与整页工程 |
| 海報印刷 | 481→469 | 43.13→42.79 | 34.62→34.72 | `/zh-hk/product/a2-posters/` | 深位持平；P2-1b hub 归一已在跑，等 D7 |
| 印海報 | 404→398 | 37.89→37.80 | 28.06→28.97 | `/zh-hk/product/a2-posters/` | 深位，承接已归一 |
| 貼紙印刷 | 294→278 | 46.33→46.91 | 45.82→45.35 | `/zh-hk/category/stickers/` | 深位 |
| 書刊印刷 | 321→329 | 50.74→50.92 | 40.82→41.88（Blog） | `/zh-hk/blog/book-buying-guide/` | **Blog 吞流**仍在（跨页 50.92）；深位按 30 天工艺资产卡走 |

Slot audit（52 固定审计词口径）：`BLOG_SWALLOWS` **13**、`INTENDED_HOLDS` **18**、`SPLIT` **5**、`INTENDED_ABSENT` **6**、`NO_DATA` **10**。

### 4.3 en 重点采购带钱词（固定集）
- `small batch stickers`：跨页 8.72→**8.75**（首页 T1，主承接 `/en/product/small-batch-stickers/`）→ **HOLD**；
- `small batch sticker printing`：跨页 8.27→**8.42**（首页 T1）→ **HOLD**；
- `china catalog printing`：跨页 16.54→17.22（`BLOG_SWALLOWS`，Blog `/en/blog/catalog-printing-china-supplier-guide/` pos **15.42** vs intended PDP `/en/product/catalog-printing/`）；
- `catalog printing china`：跨页 **17.49** 持平（Blog pos **16.32**）；
- `doujinshi printing`：跨页 15.30→15.66（G2 近首页梯队，12-30 后优先考虑内链锚与规格相关性，不先动 title）；
- `sticker printing`：跨页 **61.62** 深位。

---

## 五、生产环境只读健康快照（2026-12-24 09:50，`ZP-TruthAudit/1.0` UA + 缓存穿透）

8 个关键 URL 全部 **HTTP 200**、`cf-cache-status: DYNAMIC`、`<h1>` 数量 = 1、canonical 自指正确（证据文件 `docs/assets/2026-12-24/live-readonly-snapshot-1224-am.json`）：

- 证书三语 PDP（zh-hk / en / ja）：FAQPage schema 各 10 问，**书刊残句（`騎馬釘或膠裝` / `80g–100g書紙` / `頁碼、章節與習題欄位`）在线上 HTML 命中均为 0**；zh title `證書印刷 | 專業印刷 品質保證 | 10張起 HK$8起 | 智印港` 与 meta 冻结现状一致（TSV 旧「157g 銅版紙 / 3-5 工作天」meta 遗留按纪律留 D7 后单变量窗口，不在本轮偷改）。
- rush 三语/双语服务页：zh FAQ schema 6 问正常；**en rush 可见正文仍含约 1,121 个 CJK 汉字**（§11.4 已披露组件级 i18n 债，本批未碰）——**因 rush 在批次 A D7 冻结窗内，12-30 前严禁动 rush 页面组件**，已将其与 12-30 `rush 精确词桥接` 合并为 12-30 后的优先候选批次（一次变量控制 + 一次攒批上线）。
- `small-batch-stickers` en PDP：title `Small Batch Stickers from $0.45 | 10pcs | ZprintPro` 未变，FAQ schema 11 问，HOLD 完好。

---

## 六、下一阶段最优推荐优先级（精确到可执行动作与日期门）

1. **今天 12-24 12:05 / 18:07 / 18:17（零人工干预，观察 K3.2 Flash 自然首跑）**
   - 这三轮 DSH 原生调度已具备：新默认模型 `kimi-coding/k3d2-flash`（low）、契约已解除历史 402 自锁、`lane-status` 机器字段已为 `retry`、队列 5 张旧 READY 卡已加防污染护栏、weekly 卡旧 402 门禁已改。
   - **观察判据（只看四件，不看口头播报）**：① 目标新会话 `request/header` 的 `provider/model/reasoningEffort` 确为 `kimi-coding/k3d2-flash/low`（而非旧的 deepseek）；② `lane-runs.jsonl` 当日新增对应 run 记录且 verdict 非 402 `FAILED`；③ 当日日期报告 `<2026-12-24>-<lane>.md` 真实存在且非 AUTO-FILL；④ `.hermes/locks/lane.lock` 收尾后释放。若自身真实 402（例如 Kimi 网关订阅额度限流）则按新契约只对当前轮写 BLOCKED 收尾并记录错误码。
2. **今天 12-25 前不做的事（纪律防线）**：不改任何批次 A/B 目标页 title/meta/H1/结构变量，不动 W1 支付正文、W2 未拍价格（含 `$0.05` vs `$0.32`），不改 301 与贺卡资产，不 Enable Windows `\ZP-*`。
3. **周五 12-25 19:23 `ZP-weekly-meta`**：按卡 `TASK-20261225-WEEKLY-FIXED-SET-AND-GEO-GSC` 跑固定词集 KPI（12-24 包已备好基线，届时抓 12-25 新包）+ W-JA-GUARD 固定 12 行 + W-GEO-GSC + P2-5 dry-run。`GSC数据/` 三语 xlsx 仍停在 **12-06**（本日已复核），官方 Generative AI 报告仍需 K3 从 GSC UI 导出（代码不可替代点击）。
4. **12-26 SCHEDULED 卡到期**：证书 Blog 真值与 MOQ 对齐核心工作昨天已提前上线（`469432d1`/`82d59a3c`），车道届时按 `ALREADY_VERIFIED_LIVE` 幂等核验关闭，**不重复改 `zh-hk.json`**；`calendar sizes` AEO 卡按「每周最多一篇 Blog 单变量」优先理顺 13.96 位 guide 首屏尺寸表与 43.9 位参考文的主次内链（两篇不并改）。
5. **12-29 批次 A D7、12-30 批次 B D7 复测门**：抓数时必写 `actual_data_end`（12-29 抓数 data end 约 12-27，批次 A 只覆盖上线后 5 个有效日左右）。过门后按推荐顺序放量：
   - **① 证书 TSV meta（157g 銅版紙/3-5 工作天残句）与 en `4-Day Proof` title 单变量窗口**（先过标题当量 50–57 与 meta 门，CSV 源头重生成，绝不手搓 TS）；
   - **② en rush 可见正文 CJK i18n 与 `TASK-20261230-RUSH-EXACT-QUERY-BRIDGE` 合并批**（rush 已过 D7，组件字典补 en 译文并把硬承诺条件化；同时做 rush Blog 与 service 页精确词桥，不改 rush title）；
   - **③ `food-boxes` G2 桥与 `戶外貼紙`/`可移貼紙` 内链锚对称梳理**（分两批单变量，不并批：先 food-boxes PDP 比价/材质锚吸引力 + Blog 首屏桥，观察后再做内链锚对称）。
6. **AutoClaw2 执行层使用建议（重要，避免再次断产）**：
   - **不要再点旧会话 `848b91dc-…`（约 75～84 万上下文）和 `8477e689-…`（约 52～67 万上下文）的「继续」**：这两个会话的 `messages + 默认 max_tokens` 已超过 DeepSeek 1,048,576 硬上限，继续点只会再撞 `context_exceeded`（AutoClaw2 未在崩溃前触发有效压缩）。
   - 若要在 AutoClaw2 恢复推进：在 AutoClaw2 里**新建干净会话**，把自定义 provider 切到可用的订阅渠道（例如与 DSH 相同思路的 Kimi 网关模型，由 K3 在 AutoClaw2 模型设置里配置；本报告未擅自改动 AutoClaw2 桌面端配置），并让 AutoClaw2 开轮先读本报告确认「T1/T2 与证书整包已上线，禁止重跑 `.zwork` 里的 `k3_fix_apply*.py`」。
   - DeepSeek 官方余额现仅 ¥9.97，不建议再用它跑带 3000 万级缓存读的重型会话。
7. **K3 仍待拍/待操作清单（已比 12-23 的 6 项收敛，DeepSeek 充值不再是调度阻塞项）**：
   - **GSC 后台导出（仍需 K3 UI 操作）**：确认 Search generative AI features 纳入并导出 Generative AI / Insights 报告，重导 24h/7d/28d xlsx 放入 `GSC数据/`。
   - **W1 支付措辞**：推荐 A（只改可见文案为「人工报价确认 → 按确认方式线下付款」，保留 checkout/cart/Airwallex 代码）。
   - **W2 价格与月曆口径数值**：waterproof `$0.32` vs `$0.05`、`a1_offset`（推荐 HK$45）、月曆掛曆/檯曆价格区间准数（证书纸材与 features 已按 `specs.material` 清理完成，MOQ 维持已拍的 10，无需重拍）。
   - **品牌混淆域名 `z-printpro.com` / `hkprint58.com`**：6A（先由执行层整理被动公开证据包供法务评估）或 6B（仅季度监测）。
   - **陈旧任务清理（管理员）**：`\ZprintPro-CronWatchdog-2125` 每天 21:25 读旧 registry 写假告警，可用管理员运行 `scripts/remove-legacy-cron-tasks.ps1` 清理；调度时间本轮建议维持不变（沿用 5 选 A）。

---

## 七、Git 与交付纪律说明

- 本批本地归档包含：契约 `lane-results-bus-contract.md`、`scripts/lane-status.mjs`、`strategy-task-queue.json`（及 12-23 任务卡 JSON 的 1 行门禁勘误）、`AGENTS.md` §0.35.2 附注更新、`docs/assets/2026-12-24/` GSC 包与固定词集表、线上只读快照与本报告。
- **本批刻意不单独 push 触发 Cloudflare Pages build**：本批 `src/` 改动为 0，线上 SEO 页面无需部署，而 DSH 五条车道均以 `F:\zprintpro-nextjs` 本地工作区为准直接读取上述契约与队列文件（本地落盘即生效）。本地未推送 commit（含昨日 `b9b0ca91`）将在下一次有 `src/` 代码批或车道正常 push 时通过 `scripts/safe-push.mjs` 顺带批量推送，严格节省 CF Pages build 配额。
- 未触碰他人 dirty 文件（如 `public/sitemap*.xml` 本地构建 lastmod、`.hermes/_regen-merge-preview.ts` 等），`git add` 全程精确 pathspec，绝不 `--no-verify`。
