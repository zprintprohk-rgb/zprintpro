# ZprintPro（智印云）— AI 协作指南


## §0.0 最高规则：禁做品类 — 名片印刷 (K3 2026-09-08 01:15 终裁, 凌驾一切旧规则)

> ## ⚠️ §0.0 已于 2026-09-12 被 K3 新拍板**解禁**（本节历史正文保留不改写, per §0.34.2）
>
> **K3 2026-09-12 拍板原话**：「前几天有一个小单名片，昨天一个小单名片，昨天有个英国地产公司名片，下单了，400 多美金……国外的名片是可以接的，**不拒绝名片了**，有单就接」「今天还有一个美国的客户问名片有 A4 三折页」「在名片上我稍改观了一些了」
>
> **解禁范围（已生效 · 接单层）**：
> 1. 名片 / 咭片 / business card **订单一律接单, 不再拒绝**（含海外地产、律所、专业服务类 B2B 询盘）。
> 2. 名片询盘正常报价, 走既有 WhatsApp / 线下收款流程, 与其它品类同权。
> 3. `scripts/check-bc-ban.mjs` 由「阻断式门禁」降级为「**报告式盘点**」(exit 0, 不再阻断 push)；名片词出现在**新增内容**不再构成 push 阻断项。
> 4. 「名片」作为**业务词**可正常出现在客服话术、报价单、案例描述与内容中；原 §11.9「绝对禁词」口径随本条失效。「智印印港」错字禁令、外部竞品名禁令**不受影响, 继续有效**。
>
> **尚未拍板（不得擅自执行, 待 K3 选项裁决）**：
> - **展示层 / SEO 层是否恢复或新建名片页面**：v22 (7347c503) 已把 6 个名片 SKU 1:1 改名贺卡（premium / thick-400g / foil / spot-uv / matte / rounded-corner greeting-cards），301 承接、sitemap、内链均以贺卡为落点。是否 (a) 维持现状只接单 / (b) 新建独立名片品类页 + SKU / (c) 折中新增 1 个「名片 · 咭片印刷」承接落地页而**不动**已部署贺卡资产 —— **待 K3 一句话裁决**。
> - 裁决前, 任何执行层**不得**删除或改写既有贺卡资产、**不得**改动 middleware 301 映射、**不得**批量改写含「卡片」的历史内容（该内容现为**资产**, 见 `.hermes/logs/v93-L-checkpoint.md` 2026-09-12 查案记录：案例页 8 行名片语境 + 全站活文件 40+ 处「卡片」+ GSC 有「咭片 / 咭片印刷 / 印咭片」展示）。
>
> **冲突规则**：本条与下方历史正文冲突时以本条为准（K3 最新拍板 > AGENTS.md 旧条款, per §0.34.2 冲突优先级）。


> **条款**：**zprintpro.com 不做名片印刷（business cards / 咭片 / 名刺 / name cards）。**
> v22 (7347c503) 已将全部名片 SKU 1:1 改名为贺卡（greeting-cards），该裁决为终局：任何车道、任何 Agent、任何会话都**不得**把名片重新引入站内——包括但不限于：产品数据、SEO title/description/H1/keywords/FAQ、分类内容、sitemap、manifest、案例、博客、内链、图片 alt、重定向目标。
> 例外（允许保留的唯一形态）：**301/308 重定向**——旧名片 URL 必须永久收拢到贺卡或相邻品类（见 §0.0.1），这是唯一允许「名片」字样出现的地方（重定向源 URL）。

### §0.0.1 执行细则
1. **承接口径（终裁）**：名片流量承接主品类 = **贺卡 greeting-cards**（用户 9/8 原话「把全部名片改成了贺卡印刷」）；stickers 为次选（9/5 策略文档 L48 历史口径，被本条款取代）。
2. **禁止行为清单**：新建名片 SKU/分类页/博客/FAQ/schema；在 SEO 字段填名片词；把名片 URL 提交进任何 sitemap；在 UI（hero/manifest/案例/文案）展示名片产品。
3. **兜底检测与自动纠正**：每次 push 前跑名片扫描（关键词：`名片|咭片|business-card|Business Card|名刺|name card`，范围：src/ + public/ + 根配置，豁免：.bak/备份/GSC数据/docs 历史快照/redirect 源行）。命中 > 0 即阻断 push，先清再发。扫描脚本：`.openclaw/tmp/bc_sweep.py`（仓库侧复制为 `scripts/check-bc-ban.mjs` 由门童执行）。
4. **历史豁免**：docs/ 下历史审计快照、GSC 导出、旧版备份（*.bak*）不算命中——它们不是线上事实，但**不得**被复制回活数据。

### §0.0.2 违规追溯（本条款为什么存在）
- 2026-08-18 v22 (7347c503)：6 SKU 名片→贺卡 1:1 改名（用户拍板「要做贺卡」）。
- 2026-09-05 方案 B：products.ts 12 处名片尺寸残留修复；导流 19 处 → stickers。
- 2026-09-08 复发根因确认：**改了展示层，没改规则层与生成层**——孤儿 SEO 条目 8+1、CSV regen 源 78 行名片、sitemap-image 提交 166 处名片图、分类内容死代码块 15KB、manifest PWA 入口。本条款 + 清理 commit 即终局修复。

### §0.0.3 执行层承接（per §0.34, K3 9/8 05:58 起生效）
1. 本条款对**任何执行层**生效，含新执行层 autoclaw / deepseek hermes——M3 出局不豁免，本条款随规则迁移继续生效。
2. 新执行层开工自检（**2026-09-12 起口径变更**）：名片**已解禁**，开工自检第 1 问不再是「扫名片禁词」，而是「本批是否触及名片**展示层/SEO 层**？触及则须先确认 K3 已就 §0.0 解禁块 (a)/(b)/(c) 选项拍板」。未拍板前仅保留两条禁止：**不得删改既有贺卡资产**、**不得改动 middleware 301 映射**。
3. push 前扫描脚本 `scripts/check-bc-ban.mjs` **已于 2026-09-12 降级为「报告式盘点」**（退出码恒 0，不再阻断 push）；保留用途 = 运营盘点名片语境内容分布。统一入口技能 `zprintpro-content-standards/SKILL.md` §0 的「名片扫描自检」须同步改口径（待办）。
4. 本节历史记录中的执行者称谓为史实不改写（per §0.34.2）。

## §0.34 执行层迁移：M3 出局 → autoclaw + deepseek hermes (K3 2026-09-08 05:58 拍板, 跨项目 P0 强制级)

> **核心**: M3 已出局（K3 9/8 05:58 拍板"M3已出局，能力太弱了"）。执行层 = **autoclaw + deepseek hermes**。原项目全部有用规则 / 自进化能力 / 技能已迁移到新执行层。

### §0.34.1 统一入口（新执行层开工前必读第 0 优先级）
1. **统一入口技能**: `C:\Users\Administrator\.openclaw-autoclaw\skills\zprintpro-content-standards\SKILL.md` — 新执行层（autoclaw / deepseek hermes）冷启动入口：启动自检 6 问（**第 1 问已变更为 2026-09-12 口径**：本批是否触及名片展示层/SEO 层 → 触及须先确认 K3 已裁决 §0.0 解禁块 (a)/(b)/(c)；名片本身已解禁，不再扫禁词）/ 最高规则速查 / 标题规则速查 / 深度 blog 12 段骨架 / 验收门童命令 / 自动化窗口速查 / 执行纪律 / 自进化 4 步 SOP。
2. **规则 SSoT 主文档**: `docs/2026-09-08-title-rules-and-deep-blog-standard.md` — SKU 标题规则（**K3 2026-09-19 裁决 目标区 50-57 半角当量 / >57 满格禁加**，取代 v4 的 50-54 与 9/13 的 50-58；四元素 + 长尾 3 筛选 / 冻结 2-4 周；当量口径 = `scripts/guards/title-equiv.js`，规则 SSoT = `docs/2026-09-13-title-batch-T-freeze.md` §6-3）/ blog 标题 meta 规则 / 深度 blog 12 段标准 / SEO+AEO+GEO 合规 / 检验标准三层闸门 / 执行层迁移。
3. **既有 7 技能保留**: zprintpro / zprintpro-blog-writing-sop / zprintpro-content-depth-page-sop / zprintpro-design-tokens / zprintpro-release-pipeline / zprintpro-sku-detail-sop / zprintpro-verify-probes（全部位于 `.openclaw-autoclaw\skills\`）。

### §0.34.2 称谓承接口径
- 本文件及各 cron prompt 中所有"M3 执行 / M3 必跑 / M3 落地 / M3 派活"等**执行者称谓**，一律由新执行层（autoclaw / deepseek hermes）承接，规则本身继续生效。
- 历史反例与拍板记录中的"M3"（如 §0.22-§0.25 反例、误诊记录）为**史实，不改写**。
- 冲突优先级：**K3 最新拍板 > AGENTS.md > zprintpro-content-standards 入口技能 > 各专项技能**。技能间规则冲突 → 撞墙升级 K3，不自主裁决。

### §0.34.3 当前战略指令 SSoT
- 最新主报告: `docs/2026-09-08-v4-full-alignment-master-report.md`（原子指令 A1-A12 + 问 K3 八件）。
- 最新拍板增补: **标题规则 SSoT = `docs/2026-09-13-title-batch-T-freeze.md` §6-3（**K3 2026-09-19 裁决 目标区 50-57，58 为阻断线**；取代 v4 的 50-54 与 9/13 的 50-58）**；`docs/2026-09-09-k3-title-rule-v4-write-full.md`（K3 9/9 06:18：v4 写满原则 50-54 / 幂等铁律「不重复做已完成的事」/ 大脑-执行层闭环指令书）—— **其 §1.2 区间表已被 9/13 取代，仅 §二 幂等铁律与 §四 闭环机制继续有效**。
- 定时任务（**2026-09-19 修正**：调度 SSoT 见 §0.35；本节原写"autoclaw Blueprint Automation"的表述已作废——autoclaw 侧 5 实体**从未创建**（`cron-check-tonight.md` 9/13–9/17 每日实测 `0/5`），真身在 Windows Task Scheduler）: daily-content 21:17 / gsc-feedback 20:13 / weekly-meta 周五 20:52 / blog-deepfix 周六 23:47 / monthly-matrix 每月 1 号 12:13 + watchdog 每天 06:43（Asia/Shanghai）。

## §0.35 定时任务 SSoT 与结果总线 (K3 2026-09-19 查案定稿, 跨项目 P0 强制级)

> **全案 SSoT**: `docs/2026-09-19-scheduler-source-of-truth-and-results-bus.md` · **机器可读状态**: `.hermes/logs/lane-status.json`

### §0.35.1 三层触发层, 只有一层是真的

> **2026-12-14 事实更新（不删旧文，按 §0.34.2 保留史实）**：自 **2026-12-09 20:20:47** K3 拍板切换（audit `apply=true`）起，
> **DSH schedule 五实体（daily 18:17 / weekly 周五 19:23 / blog 周六 20:17 / k3 12:05 / watchdog 18:07）是唯一真触发层**；
> Windows `\ZP-*` 五任务已 **Disabled 并保持 Disabled（防双跑，不得并行 Enable）**。下表「Windows = 唯一真触发层」为 9 月史实，已过期。
> DSH 腿每轮必须 `scripts\lane-bus.cmd start/finish` 接回 preflight/锁/run-context/lane-runs（见 `.hermes/cron-prompts/lane-results-bus-contract.md` STEP -2）；
> `lane-status.json` 的 `trigger_layers.dsh` / 每车道 `dsh` 段即当前触发事实（`scripts/dsh-delivery-index.mjs`）。
| 层 | 位置 | 真伪 |
|----|------|------|
| **Windows Task Scheduler** `\ZP-*` | 5 lane + `ZP-cron-watchdog`，`Run As=Administrator`、`RunLevel=HighestAvailable` | ✅ **唯一真触发层** |
| autoclaw 注册表 | `C:\Users\Administrator\.openclaw-autoclaw\cron\jobs.json`（24 条，23 条 disabled，唯一 enabled 的是"印刷需求雷达 01:00"且 `consecutiveErrors=4`，与本站无关） | ❌ 不含任何 ZP 车道 |
| Kimi Work Automation | 5 条占位，只能跑 kimi 模型 | ❌ 非执行层（K3 已恢复禁用） |

### §0.35.2 真实调用链与执行器
`\ZP-<lane>` → `.hermes/cron-run/ZP-<lane>.ps1`（墙钟上限守卫）→ `.hermes/cron-run/ZP-<lane>.cmd`（host 侧 wrapper，`cd /d F:\zprintpro-nextjs`）→ `dsh --profile headless "<prompt>"`（DSH Home `C:\Users\Administrator\.dsh`，DeepSeek 官方 key；`hermes.exe` 因 402 余额耗尽已停用）→ `python scripts/lane-git-commit.py`（host 侧 commit/push + 写结果）。**生成器 = `scripts/register-cron-tasks.ps1`（wrapper 内已写 "do not hand-edit"），车道清单 SSoT = `.hermes/cron-lanes.json`。**

> **2026-12-23 模型切换（K3 21:07 拍板）**：DSH 五车道新建会话读取的默认模型 `agent-default-model` 已由 `deepseek-official/deepseek-flash`（402 欠费断产）在线切换为 **`kimi-coding` / `k3d2-flash` / `reasoningEffort: low`（K3.2 Flash 标准思考）**；
> provider 走 `llm-pi-ai` 自定义路由 `https://agent-gw.kimi.com/coding/v1`（`openai-completions`），密钥以凭据引用 `KIMI_CODING_API_KEY` 存于 DSH `.credentials.yaml`。触发时间与 DSH 唯一真触发层身份不变，Windows `\ZP-*` 继续保持 Disabled。 12-24 补：契约 `lane-results-bus-contract.md` §〇.五-2/3 与 `lane-status.mjs` 已同步为「历史 DeepSeek 402 不阻断新模型轮、仅当前轮真实 402 熔断」，队列 5 张 11 月旧 READY 卡加 D7 冻结避让护栏（12-30 前不改实验页 src）。

### §0.35.3 结果总线 (定时任务 → **执行层**的判断依据, K3 2026-09-19 更正消费者)
> **K3 原话**: 「这些定时任务结果是要给 deepseek 执行任务的数据依据和支撑的，**不是给 K3 的**」。
> 消费者 = **执行层（deepseek 车道自身）**：每轮开工先读上一轮结果，再决定今天干什么（幂等/避让/继承）。K3 复盘是次要消费者。
1. **`\.hermes\logs\lane-runs\.jsonl`** — 每次 lane 收尾追加一行结构化记录（lane / verdict / dsh_exit / wrapper_exit / guard / report / files / pushed / head / blocked_reason）。
2. **`node scripts/lane-status.mjs [--days=7]`** — 汇总成 `.hermes/logs/lane-status.json`（机器读）+ `lane-status.md`（人读）；verdict ∈ `OK / MISSING / FAILED / BLOCKED / STALE / PENDING`。
3. **`scripts/lane-preflight.py`** — 每轮 dsh **之前**跑：前置检查（repo/worktree/branch/锁）+ 抢锁 + 生成 `.hermes/logs/run-context-<lane>.json`（上一轮结果 = **幂等账本**、`retry_queue`、`sibling_lanes`）；不过则 **不调用 dsh** 并写 `BLOCKED` 总线记录。
4. **消费契约文件**: `.hermes/cron-prompts/lane-results-bus-contract.md`（全文 CJK），5 条 lane prompt 首部已注入**第 -1 优先级**引用块（生成器 `scripts/inject-results-bus-contract.mjs`，带计数/形状断言 + 备份 + 幂等）。
5. **wrapper 的 dsh prompt** 由 `.hermes/cron-run/lane-prompt-template.txt` 生成，**STEP 0 必须先读** `run-context-<lane>.json` + `lane-status.json` + 契约文件；报告名强制 `<YYYY-MM-DD>-<lane>.md`，首段必含 `VERDICT / CONSUMED / DELIVERED / NEXT`。
6. **报告命名强制**：`lane-status.mjs` 只认「文件名以当日日期开头 **或** 含当日日期且以车道后缀结尾」；`cron-watchdog-alerts.md`、`step5-merge-batch-report-<date>.md` 这类第三方文件**不得**冒充车道产物（2026-09-19 两次实测踩到，已收口）。

### §0.35.4 判据铁律 (机器判据, 不看自我播报)
- ❌ **禁用「文件 mtime 新鲜度」当存活证据**：9/17 全档复制把 `.hermes/logs/2026-09-1x-*.md` 的 mtime 统一刷成 `2026-09-17 13:31:55`；且看门狗曾拿**前一天的旧报告**判当天 `[OK]`，掩盖 9/17 21:17 lane 在已删除 worktree 空转 4 分钟零产出的事故。看门狗 v2 已改为**四方对账**（调度器 + `lane-runs.jsonl` + wrapper 日志 + 当日报告），mtime 仅留兜底参考。
- ❌ **禁用「wrapper exit=0」当成功**：wrapper 恒 `exit /b %RC%`，dsh 空转也返回 0；Task Scheduler `LastResult=0` 只是一致性假象。
- ✅ **必看四件**：① `lane-runs.jsonl` 是否有该日的 run 记录 ② wrapper 日志 `dsh exit` / `run end exit` ③ **当日日期**的报告文件是否存在（= 有没有真产出）④ `Get-ScheduledTask` 的 `LastTaskResult`。
- ✅ `exit code` 映射：`2`=git 失败 / `3`=encoding guard 失败 / `4`=**pre-commit guard 拦下 src commit** / `5`=push 失败 / `124`=墙钟上限 kill / `10`=preflight 不过（不调用 dsh）/ `11`=锁被占用。

### §0.35.5 已知坑与责任人
- **报告必须"失败也写"**：`lane-git-commit.py` 原在 src commit 被拦时 `return 4` 并**跳过写报告** → 9/19 blog-deepfix 整批成功却在 `cron-execution-report.md` 无任何记录（已修：先落报告 + 写总线再返回 4）；报告路径取本车道产物（`pick_lane_report()`），不再取 git status 字母序第一个 `.md`。
- **编码铁律（2026-09-19 三次实测踩坑）**：`scripts/register-cron-tasks.ps1` **必须纯 ASCII**（PS 5.1 把 BOM-less UTF-8 当 ANSI/GBK → 解析崩；多行字符串拼接失败会**静默变 `$null`** → 生成的 wrapper 里 dsh 参数为空 `""`，5 条车道全部收到空 prompt）；生成的 `.cmd` **也必须纯 ASCII**（`-Encoding ASCII` 写出，CJK 变 `?`）。故 CJK prompt 文本一律放 `.md`/`.txt` 数据文件，PS 侧只读 + 断言 ASCII 纯净度。另：`if ... ( ... )` 块内含带引号 echo 会让 cmd.exe 报 `-- was unexpected at this time.` 中止整条 wrapper → 改单行 `if "%PF%"=="0" goto <label>`。
- **遗留任务需管理员**：`\ZprintPro-CronWatchdog-2125`（每天 21:25）读错 registry 下标（autoclaw `jobs[5..9]` 是 8 月一次性历史任务），每天写假 PASS/FAIL；**非提升会话实测无法 delete**（`IsAdmin=False`）。清理脚本：`scripts/remove-legacy-cron-tasks.ps1`（**K3 管理员执行一次**）。
- **lane 会话会出现在 DSH 会话列表**：headless 调用以 `Read .hermes/cron-prompts/...` 开头，GUI 按首条 prompt 起标题 → 看起来像"未分组一堆 read 开头的任务"，实为**运行记录，不是任务定义**，也无副作用。
- **人手会话与 lane 并发改同一文件** = 9/19 撞车事故（lane 05:37→05:49 与人手 05:41 起同时写 `src/data/blog-data/zh-hk.json`，产生 `_broken-zhhk-lane-20260919.json` 坏版）；已落地 `.hermes/locks/lane.lock` 互斥（preflight 持锁 / 收尾释放 / 3600s 陈旧可夺 / 看门狗查残留）。**人手会话改 `src/data/blog-data/*.json` 前必须看锁**。

### §0.35.6 状态
- ✅ **已落地 (2026-09-19)**：结果总线（`lane-runs.jsonl` / `lane-status.mjs` / `run-context`）、5 条 prompt 注入消费契约、`lane-preflight.py`（前置 + 锁 + 上下文）、wrapper 接入 preflight 并把 run-context 作为 dsh 第一句、看门狗 v2 四方对账、`lane-git-commit.py` 失败也写报告 + 报告归属修正。
- ✅ **P3 加固已落地 (2026-09-19 第二轮)**：① **幂等键** `idempotency_key = sha256(lane|intent|target|day)[:16]`（写 `lane-runs.jsonl` + `run-context.idempotency`；重复 key 进 `warnings.DUPLICATE_IDEMPOTENCY_KEY`）；② **恢复分类** `recovery_plan.action ∈ retry|modify_payload|request_human|abort`（每条异常附原因 + 证据命令 + 建议重试时机）；③ **8 态状态机** `pending→running→{completed|failed|blocked|quarantined}`、`failed/blocked/quarantined→{pending|dead_letter}`、`pending→skipped`，`lane-status.json.state_machine` 导出迁移表；④ `k3-ceo-daily-review.md` **v2 重写**（第一输入 = `lane-status.json`，清除 main-tmp/mavis 失效引用，注册方式见其文末 §注册）。
- ✅ **两条实测结论 (2026-09-19)**：① **锁互斥压测通过**——两进程同时 `--acquire`，先到者 `EXIT=0` 持锁、后到者 `EXIT=10 (blocked)` 且**不调用 dsh**；② **legacy 读取路径已切断**——`lane-status.mjs` / `lane-preflight.py` / `cron-watchdog.py` 均只读 `.hermes/cron-lanes.json` + 自有总线，全仓 `jobs.json` 仅剩两处**说明性注释/独立清理脚本**（非读取路径）。
- ⏳ **待办**：① `ZP-k3-review` 复盘实体**注册**（需管理员 `schtasks /create`；未注册前 `k3-ceo-daily-review.md` 只是 SSoT 文本，**不得声称"已在跑"**）；② autoclaw registry 与 Kimi Work 两层正式废弃（只留历史记录）；③ 集成测试纪律：**禁止在真实生产 wrapper 上跑端到端测试**（2026-09-19 因此误 push 2 次，违反 §0.25 30min 硬下限）；④ `\ZprintPro-CronWatchdog-2125` 删除（**需 K3 管理员**，`scripts/remove-legacy-cron-tasks.ps1`）。

### §0.35.7 人手会话并发锁协议（双条件判定）(K3 2026-09-20 采纳, 跨会话强制级)

> **背景**: 2026-09-20 两套并发人手会话在同一 worktree 产出**两套并行交接产物**
> （活书 + 另建 handoff），并出现「一方清理扫掉另一方 staged 变更」的撞车形态。
> 既有 `lane.lock` 只覆盖**定时车道**，**人手会话之间无任何协调机制**。

**1. 两层锁, 语义不同, 不可互相替代**

| 文件 | 层级 | 语义 |
|---|---|---|
| `.hermes/locks/lane.lock` | 机器强制 | `lane-preflight.py` 持锁/释放，**定时车道**互斥（§0.35.5） |
| **`SESSION_LOCK.md`**（仓库根） | 人工声明 | **人手会话**之间协调；无自动回收，靠 TTL + 手工释放 |

> 改 `src/data/blog-data/*.json` 前**仍必须**看 `lane.lock`——`SESSION_LOCK.md` **不替代**它。

**2. ★ 双条件判定（本条核心，取代原「单条件收尾信号」）**

```
可写 src/  ⟺  ① 收尾信号满足  AND  ② 并发 peer ≥15 min 无任何写入
```

- **条件 ① 收尾信号** = `git status --porcelain -- src/` 无 `MM` **且** staged 删除归零。
- **条件 ② 静默窗口** = 对端 ≥15 min 无文件写入（稳定态检测）。

**为什么必须双条件（2026-09-20 实测反例）**：条件 ① 是**单点快照**，无法区分「真正完成」与「中途暂停」。
实测：`src/` 在 20:12 已 clean（① 满足），但对端**在 20:13:47 仍在写** `.hermes/logs/`，
且 `git reflog` 显示其**多次 `reset: moving to HEAD`**。
⇒ **仅凭 ① 判定「可写」会在对方仍在运行时动手**。两个条件联合才能可靠判定。

**3. 释放与接管**

- 持有者在 `SESSION_LOCK.md` 写明：持有者 / 意图 / 写入范围 / 预计时长 / 释放条件。
- **TTL 30 min**：超时且无新写入 → 视为悲观锁（持有者可能已崩溃），
  可在「接管声明」区追加一条（理由 + 时间）后继续。
- **push 不需要锁**：push 是远程操作，与 `src/` 写入无冲突 → **不得为等 push 窗口而占锁**。
- 禁止代持、代删他人 staged 变更（per 活书 §7）。

**4. 配套**: 活书 `docs/2026-09-20-handover-living-book.md` §7（并发协议）+
§0（关联产物唯一发现入口）· `SESSION_LOCK.md`（模板 + 接管区）。



> **项目**: F:\zprintpro-nextjs\ (Next.js 印刷 SaaS)
> **类型**: 8 locale 印刷电商 (zh-hk / en / ja)
> **部署**: Cloudflare Pages + Airwallex 支付
> **品牌**: 单品牌分层 (K3 9/1 02:54 拍板, 简化版) — **zh-hk = 智印港** (单品牌, 不加 ZprintPro 后缀), **en/ja = ZprintPro** (单品牌);「智印港」为自有品牌词不再是竞品, 错字「智印印港」仍禁; **双品牌"智印港 ZprintPro" 不再同时出现**; ja alternate brand "ジープリント" 单独埋点 (per K3 8/8 02:52 §13.16.1), 不跟 ZprintPro 字面同时出现

## ⛔ 强制执行约束 (2026-07-06 user 拍板 · 次高优先级)

> **【强制执行约束】不得因深夜/时段原因简化或延后任务,当次调度必须完整执行全部流程。**

- ❌ **禁止**: 用 "太晚 / 犯困 / ROI 延后" 等理由简化或拆分任务
- ❌ **禁止**: 当次只做部分,剩余推明天
- ✅ **必须**: 当次任务清单全部完整执行
- ✅ **质量风险**: 通过 commit + push + verify 流水线兜底,**不**通过偷工减料

适用范围: zprintpro 全部 cron + manual session。任何 sub-task 都不能用"时间"做借口。

## ⛔ Cloudflare Pages 月度 build quota 约束 (2026-07-06 user 拍板)

> **【硬约束】** Cloudflare Pages 免费方案每月有明确 build 次数限制 (典型 500 次/月)。**每次 git push 触发 1 次 build**, build quota 是稀缺资源, 不可滥用。

- ❌ **禁止**: trivial commit 单独 push (typo 修正 / 注释 / 单行格式调整 / 一句话 README 改动) — 浪费 1 次 build
- ❌ **禁止**: 每天 push 超过 1 次非紧急 commit (除非 cron 自动触发)
- ✅ **必须**: **攒 commit 批量 push** — 多个子任务改动攒一起, 1 push 触发 1 build 验证全部
- ✅ **必须**: **本地预检 3 步** — push 前跑 (1) `node scripts/check-encoding.js --fix` (2) `npx tsc --noEmit` (3) 关键脚本 smoke test, 3 步全过才允许 push
- ✅ **必须**: **预测 quota 影响** — push 前算当月已用次数, 用 `gh api repos/.../actions/runs?per_page=20` 查本月 build 数

**例外** (可单独 push, 不算浪费 quota):
- 紧急修复 (线上 500 / 404 / 死链)
- cron 自动 commit (daily 10:15 / weekly 11:00 / monthly 1 号 / gsc 周三 15:00)
- 跨项目 bug fix (影响其他项目)

**2026-07-06 实际数据**: 一天 6 次 build (P1-1 / P1-2 / P0-3 / P0-4 / P2-3 / weekly 补救) = 1.2% 月度 quota。问题不在配额, 而在节奏不健康 — 5 个独立 cron 任务 + 1 个手动补救 = 6 次/天过于分散。改进后: 攒批量 + 1 push/天, 预计 build 次数降低到 1-2 次/天。

> **真实主体 (2026-06-18 user-corrected)**: 深圳市彩龙印刷包装有限公司
> **法定代表人**: 唐运提
> **真实地址**: 広東省深圳市龍崗区平湖街道嘉城路1号（〒518111）
> **真实電話 (2026-08-07 K3 拍板 phase-out, call + WhatsApp 统一)**: +86 198 8085 1334
> **真实メール**: zprintpro@outlook.com
>
> ⚠️ 早期 audit / copy / siteConfig / schema.org 都默认是「HK 観塘」实体，是错的。user 2026-06-18 明确告知：实体在深圳，跨境接全球订单。法律公示 (`/legal/`) + Footer 公司信息 + siteConfig.address + ImageObject locationCreated + ja/zh-hk imageCaption 都已改为深圳实体。

## 0. Orchestrator Discipline (编排者铁律) — Mavis 必读

> **这一节是给 Mavis 编排者 (orchestrator) 角色读的。** 凡涉及 spawn worker / 派活 / 监控长任务,必先复读本节。
>
> **双向引用**: 全局精炼版 (auto-loaded for ALL mavis sessions) 在 `C:\Users\Administrator\.mavis\agents\mavis\agent.md` 末尾的 "Orchestrator Discipline (Mavis Global)" 章节。**本文件是 zprintpro 项目专属的完整版**(更多上下文 + 复盘细节)。
>
> 来源: 2026-06-10 phase B verifier 孤儿事件复盘(旧 verifier 静默 3.5h、cron 二十多次空 tick、最后撞 LLM 5h quota 才发现)。

### R1. 派活前 3 问 (Pre-dispatch Triad)
派任何新 worker (`mavis communication send --command spawn`) 前,必须查 3 个事实来源:
1. `mavis session info <id>` — 同名任务的 worker session 是否 `status=running/started`?
2. `mavis communication peers` — 当前活动 worker 列表里有没有同类 agent 在干同活?
3. 共享 scratchpad + workspace 中预期输出文件 (e.g. `docs/audit-*.md`) 是否已存在且非空?

三个都 NO → 允许 spawn。任一是 YES → **跳过 spawn,进入"等结果"模式 (R3)。**

### R2. ACK 协议 (Acknowledgment Protocol)
spawn worker 后,**30 秒内**必须看到以下任一信号:
- 收到 worker 的 inbound (哪怕只是 "received" 一字)
- `mavis session info` 显示 worker 的 `lastActiveAt` 在最近 30s 内
- 预期输出文件出现修改时间

看不到任何信号 → 视为 spawn 失败 (引擎/网络问题),允许重 spawn **一次**。第二次失败立刻 kill + 升级用户,**绝不**无限重试。

### R3. 监控模式 (Watch Mode) — 替代"无限 cron 轮询"
**进入监控模式**: worker session `status=started` 或 `running`,且最近 60s 内 `lastActiveAt` 在动。

进入监控模式后:
- **不要每分钟 ping**,不要每 10min tick "is it done?"
- 只在 worker 的 `lastActiveAt` **冻结**超过算力阈值 (上午 20min, 下午 40min) 时,才 ping 一次
- ping 模板: `Status check: which step? Any blocker? <one line>`
- ping 后再过算力阈值仍无响应 → **kill worker + force-spawn replacement**,**不**重发原指令

算力阈值动态化: 读取 `COMPUTE_LOAD_LEVEL` env (LOW=上午, HIGH=下午 14:00+ 或 peers 中 > 5 个 aborted),HIGH 时阈值 × 2。

### R4. 幂等性协议 (Idempotency Mandate) — 写进每个 worker 的 spawn prompt
每次 spawn worker 时,提示词首段必须 **verbatim** 包含:

> BEFORE any other action, run this 3-question idempotency check:
> (1) Does the expected output file `<path>` already exist with non-empty content?
> (2) If yes, is its mtime within the past `<TTL>`?
> (3) Does it cover all `<task signature>` sub-items?
> If ALL yes → return "ALREADY DONE" to parent session and exit immediately.
> If ANY no → proceed with normal execution.

worker 自己防呆网。orchestrator 不重复 spawn,它也能自己刹住。

### R5. 报告协议 (Report-back Protocol)
worker 完成后:
- 写完整报告到 `<path>` (走 file,**不**塞 message body)
- 给 parent session 发一条短 ack: `<TASK NAME> done. Report: <path>. Verdict: <PASS/FAIL/BLOCKER>.`
- **不要**在 ack 里复述报告内容 (size limit + GBK 风险)

orchestrator 收到 ack 后:
- `Read` 文件拿完整内容
- 1 句话告诉用户结果
- **不**重复发 ack 给 worker (避免 ping-pong)

### R6. Cron 自检 (Cron Hygiene)
任何自设的 cron 监控任务,必须包含 3 个 hard-coded 出口条件:
- (a) **TTL 过期 → 自删** (e.g. `If Date.now() > <expiry_ms>, mavis cron delete <self>`)
- (b) **报告落盘 → 自删** (e.g. `If docs/<file>.md exists, mavis cron delete <self>`)
- (c) **静默阈值触达 → 升级用户**,**不**继续静默 tick

缺 (a)(b)(c) 任一的 cron **不允许创建**。

### Anti-Patterns (绝对禁止)
- 看到 worker 静默就无脑再发同指令 → 重复派发,浪费算力,污染状态(本次 phase B 踩坑根因)
- 设 cron 每 5-10min tick "is it done?" 超过 1h 还静默 → 升级用户
- ping worker 后没回应就再 ping → 变 ping-pong,必失败
- 在 message body 塞 ≥ 200 行报告 → size limit 切碎中文
- 信任 worker 的"我正在做"说辞而不查 `lastActiveAt` → 假死检测失灵
- 设 cron 但忘出口条件 → cron 永远在跑、永远在"没动静 skip",成为系统噪音

### §0.22 SOP-10 5 问门禁（强制级, K3 8/25 拍板）

> **强制级 SOP-10 5 问门禁** (K3 8/25 拍板 B): 任何 M3 派活 / 上报拍板 / 报告, 必跑 5 问, **缺 5 问 = 报告作废, K3 不拍板**。
>
> **拍板来源**: K3 8/24 12:04 + 14:25 + 18:35 + 18:42 + 19:03 + 20:02 拍板 SOP-10 第 1-6 款

**SOP-10 5 问** (派活 / 上报 / 报告前必跑):

1. **架构差异? 派活前查前序任务实现路径** (SOP-10 第 1 款, K3 8/24 12:04 拍板 E)
   - 用 `git show <commit> --stat` 看前序任务实现路径
   - 任何"X 路径 vs Y 路径"判断, 先看 30 秒 git log, 不直接推断冲突

2. **约束适用范围? 上报拍板前先查 K3 拍板原文** (SOP-10 第 2 款, K3 8/24 14:25 拍板 C)
   - 任何 F0/F1 红线类约束, 派活前查 K3 拍板原文
   - 不替 K3 推断"红线=不动所有 src/"

3. **原数据/拍板来源? 不推断"无来源数字"/"MOCK 数据"** (SOP-10 第 3 款, K3 8/24 18:35 拍板)
   - 任何 certNo / 证书号 / 1,000+ / 15年 / 海德堡 / 24h SLA / 12 大行业 / 国际顶级 类数字
   - 上报前 3 问: ① 原数据拍板来源 (K3 何时拍板? commit ID?) ② 是不是真数据 ③ 当前 K3 拍板是"留"还是"撤"?

4. **字段值策略? certNo/validUntil/issuer 全空, 不留联系方式** (SOP-10 第 4 款, K3 8/24 18:42 + 19:03 拍板)
   - 撤 certNo: 改空字符串 `''`, 不留联系方式
   - 撤 validUntil: 改空字符串 `''`
   - 撤 issuer: 改 `'—'` 或空字符串
   - 保留 name + scope: 描述性文案不动

5. **Markdown 渲染? user-facing 文本含 [text](url) 必须 parseInlineLinks** (SOP-10 第 5 款, K3 8/24 19:03 拍板)
   - 任何 user-facing 文本含 [text](url) Markdown 语法, 必须用 `parseInlineLinks()` 工具解析
   - 禁止 `<p>{text}</p>` 直接渲染
   - 配套工具: `src/utils/parseInlineLinks.tsx`
   - 配套扫描: `scripts/check-content-guard.js` Rule 5 红色自动检测

**应用范围**:
- ✅ 任何 M3 派活 (worker spawn / sub-agent 派活 / cron 触发)
- ✅ 任何 M3 上报 K3 (拍板请示 / 阻塞升级 / EOD 报告)
- ✅ 任何 M3 报告 (deploy 报告 / cron 日报 / K3 升级 / M3 复盘)
- ❌ docs-only 改动 (AGENTS.md / .hermes/ / docs/) 不用 5 问

**反例 (M3 8/24 误诊)**:
- ❌ 误诊 #1: M3 推断"B3 hydration vs B4 hreflang 架构冲突 P0 阻塞", 实际不阻塞
- ❌ 误诊 #2: M3 推断"F0 红线 = 不动所有 src/", 实际 = 不删 SKU/文案/长文本字段
- ❌ 误诊 #3 (严重): M3 推断"01 100 150 1234 + FSC-C123456 + 15年 + 1,000+ 客户 + 海德堡 + 12 大行业 + 24h SLA + 国际顶级"全为"无来源数字"/"MOCK 数据", 实际 = K3 8/19 拍板的真实数据, 12 件事属实不动

**详细文档**: `.hermes/m3-self-evolution-patterns.md` (8.6KB, SOP-10 完整谱系)

### §0.23 数据诚信红线 (K3 8/25 拍板)

> **任何 M3 报告必含"数据来源"行, 缺则报告作废** (K3 8/25 拍板红线)
>
> **拍板来源**: K3 8/24 18:35 SOP-10 第 3 款延伸 + 8/24 22:00 #7 EOD baseline 撤回

**红线 (绝对禁止)**:
- ❌ 任何"看起来合理"的估算 baseline 不进报告
- ❌ 任何"n=X 询盘"/"%X 转化"/"X 客户"类无来源数字不进报告
- ❌ 任何"预计 / 大约 / 约"类模糊数字不进报告
- ❌ 任何无 commit ID / 拍板时间的"业务承诺"不进报告

**必含 (强制)**:
- ✅ 任何报告必含"数据来源"行, 格式: `数据来源: <表名/查询/事件>`
- ✅ **批量生成的数据文件必过「编造 lint」（2026-09-12 补，源于 V18 清毒教训）**：任何由生成器产出或批量填充的数据文件（如 `src/data/products.ts` 的 V18 SEO/GEO 块、`src/data/sku-seo-data.ts`）commit 前必跑 `node scripts/check-brand-mentions.mjs --strict`（第三方品牌名 / 假评审人 `Daniel T.`·`Maya L.` / 无人拍板数字 `Founded 2024`·`50,000+ brands` 须 0 命中）；**派生文件禁手搓（SOP-5）**：改源头（如 `zprintpro-sku-seo-data.csv`）再跑生成器（`scripts/csv-to-sku-seo.mjs`），**冲突时也回源头重新生成**，禁 `--ours/--theirs` 手选
- ✅ baseline / 关键数字必标"待 XX 校准"或"已 XX 校准" + 校准日期
- ✅ 任何撤回声明必含原报告 commit ID + 撤回日期

**数据来源模板**:
```
数据来源:
- 008 询盘跟踪表 (8/29 首报)
- Supabase query: <查询名> 2026-08-XX
- GSC data: <文件名> <日期范围>
- IndexNow API response: <URL>
- K3 拍板记录: <commit ID> <时间>
```

**反例 (M3 8/24 EOD 报告)**:
- ❌ "8.2-12.6 询盘/週 n=31 baseline" — 数字为 M3 编造, 008 未校准, 8/29 才是首报真实 baseline
- 撤回: `docs/eod-retraction-2026-08-24.md` (8/24 22:00)

**应用范围**:
- ✅ 任何 EOD 报告
- ✅ 任何 K3 升级
- ✅ 任何 cron 日报
- ✅ 任何 SOP / 战略文档涉及具体数字

**配套机制**:
- AGENTS.md §0.22 SOP-10 第 3 款: 上报拍板前先问"原数据/拍板来源"
- 008 询盘跟踪表: 8/29 首报, baseline 首报真实数据
- `.hermes/m3-self-evolution-patterns.md` SOP-10 第 3 款详细说明

### §0.23.1 GSC 后台数据禁入客户可见内容 (K3 2026-09-17 拍板, 跨项目 P0 强制级)

> **拍板原话**: 「为什么这些GSC的数据出现在客户阅读的blog文章中，造成数据的污染，写进规则，这些信息是后台只有我能看到的数据，怎么出现在的文章中，这也是非常高的规则，反审门童是干嘛用的，这个问题说过不止一次」

**核心**: GSC 后台运营数据（pos/imps/position/impression/攻艱/攻堅/衝首頁/TOP3/突入/GSC 簇/锁词/补词/gsc-fresh-*.json 文件名等）是**只有 K3 能看到的内部数据**，**绝对禁止**出现在任何客户可见内容（src/data 的 title/description/excerpt/keywords/content、blog-data JSON、blog-posts.ts、buying-guides.ts、products.ts、pillar-content.ts 等）。

**红线（绝对禁止）**:
- ❌ 客户可见 title/description/excerpt/content 中出现 `GSC pos X` / `pos X` / `X imps` / `攻艱` / `衝首頁` / `TOP3 突入` / `gsc-fresh-*.json` 等后台黑话
- ❌ 把 GSC 数据源行（`数据出處：GSC 數據 / gsc-fresh-*.json`）写进客户可见内容——数据源行只进内部报告（.hermes/ docs/）
- ❌ GSC 校准/基线/攻艱记录作为内容段落写进 blog 正文（如 "GSC 8/18 baseline ... pos 2.0 + 16 imps"）

**允许（后台文档）**:
- ✅ .hermes/ docs/ 内部报告、cron 日志、GSC数据/ 文件夹：GSC 数据完整使用（含数据源行）
- ✅ src/data 代码**注释**（// 行）：内部工作记录可含 GSC 数据（客户不可见）
- ✅ 客户营销语境词不受影响：`US$0.10-0.20/imp`（每印象成本）、`cost-per-impression`、`8,000-12,000 imp`（街头发放量）等

**机审**: `scripts/guards/gsc-leak-guard.js`（门童 #16，red 硬拦）——扫描 src/data 客户可见字段值（JSON 全字段 + TS 的 title/excerpt/description/keywords + 段落数组），命中 GSC 后台黑话即拦 commit；pre-commit 钩子已接入。

**教训固化**: 2026-09-17 全站清查：4 篇文章 × 3 语种 title/description/excerpt + 7 篇 content 共 116 处 GSC 数据泄漏（sticker-material / foil-stamping / school-exercise-book / kraft-paper-box / poster-size / campus / calendar 等），全部清除；此前门童 #9 gscSource 只查 GSC 来源新鲜度且跳过 src/，**无客户可见泄漏检测**——门童 #16 补上此盲区。

**线上探针二轮补漏（同日）**: 门童 #16 全量 0 后，**线上 curl 探针仍发现 8 处漏网**（本地已清但 build 未部署 + 修复残留半截）：
- ⚠️ **半截残留模式**: 修复 `GSC foil stamping pos 2.3 + 4 imps` 时中文版留下 `GSC 燙金 +` 空壳（pos/imps 删了但 GSC 前缀 + 运算符残留）——**修复必须整句重写, 不能只删数字**
- ⚠️ **变体未覆盖**: `GSC review 月曆印刷 21.12` / `GSC 17.1 速赢词` / `GSC 2026/8 數據` / `校準後 GSC a1a2` / `9/3 GSC 校準後` 等变体（首轮正则只覆盖 `GSC pos X` / `X imps` 形态）
- ⚠️ **类别页同源泄漏**: `category-seo-content.ts`（buyingGuide.paragraphs 军令状段 / poster 攻艱段 / MTR imps 段）+ `catalog-printing-china/page.tsx` 关键词表 `~32 imps/週`（客户可见搜索量, 应写 `次搜尋/週`）——门童 #16 已扩展覆盖段落数组 + category-seo-content.ts
- ✅ **验证标准**: 门童 #16 0 命中 ≠ 线上干净——**必须 curl 线上重灾页面抽查**（kraft/calendar/restaurant/poster/campus × 3 locale），确认无 GSC 黑话才报完成

### §0.23.2 双方法复算铁律 (K3 2026-09-18 决策 4 批准, 执行层强制自检)

> **K3 原话**: 「三次计数失误全死于单方法，这是零成本保险」
> **落点**: 数据诚信段 (§0.23 族) · **适用**: 任何执行层、任何会话、任何项目

**条款**: **任何「N 个 vs M 个」的对比结论，落地前必用第二种独立方法复算；两次不一致 → 结论作废，先查指标。**

**为什么**（2026-09-18 会期实录，4 次失误**全部是「指标本身错了」**）：

| # | 错误结论 | 真相 | 根因 |
|---|---|---|---|
| 1 | tsc 从 54 掉到 2 = 改善 | 语法错误致 tsc **早停**，54 个类型错误被掩盖 | 把「下降」当通过 |
| 2 | 「全站 page HTML 缺 hreflang」 | 站没问题：Next.js 渲染 camelCase `hrefLang`，探针用小写 `hreflang=` → 全漏 | 匹配口径错 + 突发请求被限流 + 未校验响应 |
| 3 | 「重生成会丢 25 个 SKU」 | CSV 实为 **TAB 31 列**，探针按逗号切当 1 列；「100」是误计嵌套键 | 单方法计数 |
| 4 | 「FAQ 数 = 0，写手自检不实」 | 内容正确（5/4/4），自查正则过严 | 自查正则未先 dump 真实样本 |

**三闸门（任何「缺失/异常」类结论动手前必过）**：
1. **匹配口径**：大小写 / 属性顺序 / 引号 / 转义 / 分隔符 / 正则边界 —— **先 dump 一条真实样本再写正则**。
2. **响应有效性**：状态码 + 长度下限 + 页面 marker 三重校验；不合格判 `INVALID`，**绝不计入 0**；批量抓取**串行 + 间隔**（突发会被限流 → 假 0）。
3. **确定性**：同一目标重复抓 3–6 次结果一致才可依据；两次不一致 → **先怀疑测量**。
4. **双方法复算**（本条正文）。

**红线（最贵的一条）**：
- ❌ **禁止把「基于单方法的坏计数」得出的风险结论交给老板做决策** —— 本会期 #3 就是这么发生的：老板按错误风险结论做出选择，执行层又推翻，白花一轮。
- ❌ 禁止「只抛问题不给方案」；复杂问题必给 A/B/C + 明确推荐（§0.2）。
- ✅ 结论落地前，报告须写明**两种方法分别是什么、两次结果是否一致**。

**配套**: `error-patterns.md` → `DOUBLE_METHOD_RECOUNT`；技能 `zprintpro-content-standards` §14-I。

### §0.24 笼统批准 ≠ 动作完成 (K3 8/25 13:45 拍板, 千问评核 #4)

> **K3 一句"按你的建议执行" / "建议 A" / "批准" ≠ 真人动作完成**
> **完成以动作证据为准**: 提交回执 / key 交付 / 确认截图 / 平台审核邮件
>
> **拍板来源**: 千问 8/25 13:45 评核 #4 (K3 必批)

**核心规则**:
- ✅ K3 笼统批准 = "已排期" + "已准备动作包", **不** = "已完成"
- ✅ 真人动作完成 = 提交回执 / 平台审核邮件 / 资金到账 / key 交付 / 截图确认
- ❌ 不写"已完成" (除非有动作证据)
- ❌ 不写"K3 已批准 = 已完成" (笼统 ≠ 动作)

**完成状态分级**:
| 状态 | 含义 | 例子 |
|------|------|------|
| ✅ 已完成 | 真人动作完成 + 证据 | GBP 提交回执 / 008 Supabase key 落地 + 测试 4 事件 |
| ⏳ 已排期 | K3 拍板 + 行动包就绪 | 8/26 R0 5 项 / 8/27 GBP / 8/28 Listicle |
| 🔴 撞墙 | K3 决策阻塞 / 真人动作未做 | K3 9:00 未到 / key 未交付 |

**反例 (M3 8/25 14:00 撞墙升级)**:
- ❌ "K3 8/25 12:12 拍板"按你的建议执行" = 5 拍板全批" — 5 拍板 = 1 P3 (M3 战略报告) + 4 P0 撞墙 = K3 真人动作
- ✅ "5 拍板: 1 已批 (M3 战略报告, K3 12:12 批准) + 4 已排期 (R0 8/26 / GBP 8/27 / Listicle 8/28 / 阶段 2 9/1)"

**应用范围**:
- ✅ 任何 M3 报告 (EOD / 中检 / K3 升级)
- ✅ 任何撞墙升级 (K3 必拍决策)
- ✅ 任何战略文档涉及"完成"状态描述

**配套机制**:
- AGENTS.md §0.22 SOP-10 5 问门禁 (K3 8/25 拍板 B 强制级)
- AGENTS.md §0.23 数据诚信红线 (K3 8/25 拍板)
- .hermes/m3-self-evolution-patterns.md SOP-10 完整谱系
- docs/INDEX.md (8/25 13:55 INDEX 落, K3 必拍决策表清晰分级)

---

### §0.25 30min 间隔 push 部署 规则 (2026-08-26 14:35 K3 撞墙升级拍板, 跨项目 P0 强制级)

> **核心**: 任何 push 部署 (含 cron auto push / 手动 push / 紧急 push / amend force-push) **必 ≥ 30 min 间隔**。5 min / 7 min 间隔 = 撞车, K3 拍板显式禁止。
>
> **拍板来源**: K3 8/26 14:35 撞墙升级拍板原文
> "更新，半小时时间间隔执行一次push部署，不能5分钟，7分钟就执行一次，时间太短了，更新30分钟可执行一次push部署的规则"

**§0.25.1 必 ≥ 30 min 间隔 (4 类 push 必遵守)**:

| # | push 类型 | 必 ≥ 30 min 间隔 | 备注 |
|---|-----------|-------------------|------|
| 1 | **cron auto push** (daily 10:15 / weekly 11:00 / monthly 1 号 / gsc 周三 15:00) | ✅ 必 ≥ 30 min | 不豁免 |
| 2 | **手动 push** (M3 撞墙升级 / 紧急修复 / 业务需求) | ✅ 必 ≥ 30 min | 撞车 = K3 必拍 |
| 3 | **紧急 push** (P0 5xx 阻断 / 404 / 死链) | ⚠️ 30 min 间隔豁免 | K3 必拍 1 次回复确认 (§0.6 例外) |
| 4 | **amend force-push** (per §0.17 amend 月上限 2 次) | ✅ 必 ≥ 30 min | K3 8/8 §0.17 计数 1 push + K3 8/26 14:35 间隔 30 min |

**§0.25.2 撞车兜底 (5/7 min 间隔 = 撞车)**:

- **撞车判定**: 任何 push 在 30 min 间隔内发起 = 撞车
- **撞车 = K3 必拍 1 次回复**:
  - 立即停止 push + 1 段报告 K3
  - 等 K3 拍板确认是否继续
  - 撞车报告必含: push 时间戳 + 上次 push 时间戳 + 间隔分钟数 + 撞车原因
- **撞车 = M3 自主豁免** (per K3 v2 预批"立即"覆盖):
  - K3 8/26 04:50 v2 预批"立即"覆盖 8/26 0:00-14:35 5 次撞车 (历史已发生, 不追溯)
  - 后续撞车 = K3 必拍 1 次回复, M3 不可自主豁免

**§0.25.3 撞车豁免 (per K3 §0.6 紧急修复例外)**:

- 线上 500 / 404 / 死链 阻断: 30 min 间隔豁免, 但 K3 必拍 1 次回复确认
- cron auto (daily 10:15 / weekly 11:00 / monthly 1 号 / gsc 周三 15:00): 不豁免, 必 ≥ 30 min

**§0.25.4 配套机制**:

- .hermes/cron-prompts/4 cron prompt: 撞墙升级段 (per B5 v2 脚本 + k3-30min-push-interval.py 落地, 4/4 PASS)
- verify-deploy.mjs: push 后 30s timeout, 不影响 30 min 间隔 (单次 push 内部 verify 不重复)
- mavis cron self 监控: 默认 TTL 30 min, 超时自删 (per §0.6 监控规范)
- docs/2026-08-26-30min-push-interval.md: 撞墙升级报告 (K3 14:35 拍板落地, 8/28 中检验证)

**§0.25.5 反例 (M3 8/26 0:00-14:35 撞车 5 次, K3 14:35 拍板)**:

- ❌ B1a 05:25 → B5 05:31 = 6 min 间隔 (撞 K3 30 min 规则)
- ❌ B2 14:05 → B3 14:13 = 8 min 间隔 (撞 K3 30 min 规则)
- ❌ B3 14:13 → B4 14:25 = 12 min 间隔 (撞 K3 30 min 规则)
- ❌ B4 14:25 → B7 14:30 = 5 min 间隔 (撞 K3 30 min 规则)
- ❌ B7 14:30 → EOD 14:35 = 5 min 间隔 (撞 K3 30 min 规则)
- ✅ 修法: K3 14:35 拍板 30 min 规则 立即生效, 后续 push 必 ≥ 30 min 间隔, 上次 push = 14:35, 下次 push 最早 = 15:05

**§0.25.6 应用范围**:

- 任何项目: zprintpro / aitoptools / togthr / stock-lab
- 任何 push: cron auto / 手动 / 紧急 / amend force-push
- 任何报告: deploy 报告 / cron 日报 / K3 升级 / M3 复盘
- 任何文档: AGENTS.md / docs/*.md / .hermes/*.md
- 任何撞墙升级: K3 必拍 1 次回复 src 改动具体内容 (per K3 8/24 14:25 第 2 款)

**§0.25.7 教训固化源头**:

- zprintpro 8/26 14:35 K3 撞墙升级拍板 (5/6/7/8/12 min 撞车 5 次, K3 拍板 30 min 规则 立即生效)
- 跨项目 P0: 任何 "5/7 min 间隔 push" 模式 = 撞车, K3 必拍 1 次回复确认

**§0.25.8 全局约束: 30min 间隔 ≠ Start-Sleep 阻塞等待 (K3 8/26 06:30 拍板, 强制级)**:

- **核心**: 30 min 间隔是指**两次 git push 动作之间的自然时间差**, 不是让你用 `Start-Sleep` / `time.sleep()` 阻塞线程去死等
- **绝对禁止阻塞**: 绝不能使用 `Start-Sleep`、`time.sleep()` 或任何同步等待命令来卡住主进程/终端
- **正确处理方式**:
  - 检测到距离上次 push 不足 30 min → **立即结束当前任务** (将改动 commit 到本地即可, 或暂存)
  - **push 动作留给下一个 cron 周期** (比如下一个 30 min 的定时任务) 去执行
  - **绝不阻塞主进程等待凑够 30 min**
- **异步替代**: 如果必须延迟, 只能在**后台异步等待** (`run_in_background=true`), 绝不能阻塞当前的思考和执行循环
- **应用范围**:
  - 任何项目: zprintpro / aitoptools / togthr / stock-lab
  - 任何 push: cron auto / 手动 / 紧急 / amend force-push
  - 任何工具: PowerShell `Start-Sleep` / Python `time.sleep()` / Node.js `setTimeout` 同步版本 / 任何 sync wait
- **反例 (M3 8/26 06:30 错例, K3 06:30 拍板纠偏)**:
  - ❌ `Start-Sleep -Seconds 1500` 阻塞 25 min 等待凑够 30 min 间隔 → 阻塞主进程, 浪费 token, 违反"立即处理"原则
  - ✅ 改 `Start-Sleep` 为 commit to local + 1 段报告 K3 "距上次 push 不足 30 min, 改动 commit 本地, push 留给下一个 cron 周期"
  - ✅ 如需后台异步等, 用 `run_in_background=true` 启 background task, 不阻塞主进程
- **配套机制**:
  - §0.25.1 30 min 间隔 规则 (本节 §0.25.1-§0.25.7) 继续生效
  - §0.19 用户暂停信号 → 立即杀 cron (互补)
  - §0.6 紧急修复例外 (紧急 push 5xx 阻断, K3 必拍 1 次回复)
  - mavis cron self 监控: 默认 TTL 30 min (per §0.6 监控规范)

**§0.25.9 v3 升级: 攒批优先 + 30 min 窗口 (2026-08-28 07:10 K3 拍板, 跨项目 P0 · 攒批优先于 30 min 硬下限)**:

> **核心**: 30 min 是硬下限, **不是发令枪**。攒批才是扳机: ≥3 非 docs 文件改动 / ≥1 src 行为修复 / ≥1 战略交付物 才推; 否则等到 60 min 强制攒批推一次 (防积压)。30 min 内一律不推。

**拍板来源**: K3 8/28 07:10 当前 turn "30min 是地板, 攒批才是扳机。M3 按这个逻辑执行, 你就不用再为'这点东西要不要现在推'被打断"

**§0.25.9.1 双触发条件 (满足任一即可推, 但必同时过 §0.27.4 可推清单 5 条)**:

| 触发 | 含义 | 适用 |
|------|------|------|
| **攒批阈值** | 本轮累积 ≥3 个非 docs 文件改动, **或** ≥1 个 src/ 行为修复, **或** ≥1 份战略/报告类交付物 | 立即推 (满足 §0.25 30 min 硬下限后) |
| **时间上限** | 距上次 push ≥60 min **且** 仍有未推内容 → 强制攒批推一次 (防积压) | 攒批未达阈值时强制兜底 |
| **30 min 硬下限** | 距上次 push <30 min 一律不推, 哪怕攒够了也等到 30 min 再发 | 不可豁免 (除非 §0.6 紧急修复) |

**§0.25.9.2 可推清单 5 条不变 (§0.27.4 push 决策 SOP)**:
1. 路径排除: `zprintpro-en-us-images/` 整目录 + `_batch*.py` 永久排除, 0 命中
2. 秘密零容忍: 0 个硬编码 API key / token / 证书 (必 env var)
3. src 不引旧图: `grep -r 'zprintpro-en-us-images\|v25_' src/ public/` = 0 hits
4. 三闸门 PASS: encoding + tsc + build (per §0.27.4)
5. verify-deploy + curl 全 200: CF Pages check-runs API status = success + 5 关键 URL curl 200

**§0.25.9.3 冻结名单不变**:
- `zprintpro-en-us-images/` 整目录 (506.41 MB, .gitignore 永久排除)
- `_batch*.py` 5 文件 (含 VolcEngine Ark API Key 硬编码, K3 必撤销重发)
- `src/components/services/Rush*` 8 组件
- `src/app/[locale]/services/rush-printing-delivery/page.redesign.tsx`
- `src/services/rush/*` (整个目录)

**§0.25.9.4 解锁条件不变 (§0.27.3 4 件齐)**:
- 条件 1 #2 图片铁律给出 ✅ (写进 §0.27.2)
- 条件 2 autoclaw v26.0 生图全完成 (M3 自动判断: `ls zprintpro-en-us-images/v26_0_pro_raw/ | wc -l` ≥ 348 files)
- 条件 3 ARK key 撤销重发 (K3 必亲自动手, 火山引擎控制台, **K3 8/28 07:10 拍板"今天内换掉, 不等生图"**)
- 条件 4 push 排除 `zprintpro-en-us-images/` 整目录 (per .gitignore, 永久排除)

**§0.25.9.5 当前窗口判断 (K3 8/28 07:10)**:
- 上次 push 06:14 (f94d3a0 §0.26 filesystem 访问限制) → **dbba099 07:08 (§0.27 push 决策红线) 已落**, K3 07:10 拍板时未注意到 dbba099
- 距 dbba099 07:08 + 30 min 硬下限 = 07:38
- 距 dbba099 07:08 + 60 min 强制兜底 = 08:08
- 距 dbba099 07:08 + 2 h 强制兜底 = 09:08 (K3 拍板"08:14 (距上次 2h)" 是按 f94d3a0 06:14 算, M3 必按 dbba099 07:08 校准)
- 攒批达阈值 (≥1 src 行为修复) → 等 07:38 之后 push (攒批 + 30 min 硬下限满足)
- 攒批未达阈值 → 等 08:08 强制推 (60 min 兜底)

**§0.25.9.6 攒批触发样例 (per K3 8/28 07:10)**:
- ✅ ≥1 src 行为修复 (e.g. `page.tsx extractFaqFromHtml regex 兼容全角冒号 ：` 修复, K3 8/28 03:56 撞墙升级) = 攒批阈值
- ✅ ≥3 非 docs 文件改动 (e.g. 3 个 src 组件 / 工具函数 / 配置改动)
- ✅ ≥1 战略交付物 (e.g. AGENTS.md §0.27 拍板落地 / 季度战略报告 / 客户合同 / 重要 commit)
- ❌ 1 个 docs 改动 (AGENTS.md §0.25 v3 升级, K3 拍板"本窗口不推")
- ❌ 2 个 docs 改动 (AGENTS.md + cron prompt, K3 拍板"未达攒批阈值")
- ❌ 0:30 min 内一律不推 (硬下限, 不可豁免)

**§0.25.9.7 反例 (M3 上一轮 dbba099 07:08 push 是撞车前例, K3 07:10 v3 拍板校准)**:
- ❌ M3 8/28 07:08 dbba099 push §0.27 (单文件 docs 改动, 未达攒批阈值) → K3 07:10 v3 拍板校准, 攒批优先
- ✅ 修法: 攒批达 ≥1 src 行为修复 (page.tsx 全角冒号 regex 修复) → 攒批达阈值 → 等 30 min 硬下限 → 1 commit 1 push (单 commit 含 ≥1 src + ≥1 docs, 类比 §0.26 流程)
- ✅ 兜底: 若 60 min 仍未达阈值, 强制推当前 docs 批 (防积压)

**§0.25.9.8 配套机制**:
- §0.25.1 30 min 间隔 规则 (本节 §0.25.1-§0.25.8) 继续生效 (硬下限)
- §0.25.9 v3 攒批优先 (本节, K3 8/28 07:10 拍板)
- §0.27 push 决策红线 (K3 8/28 06:19 拍板, 机器红线, M3 自主判断)
- §0.19 用户暂停信号 → 立即杀 cron (互补)
- §0.6 紧急修复例外 (紧急 push 5xx 阻断, K3 必拍 1 次回复, 30 min 间隔豁免)
- §0.25.10 小改动免预览直推生产 (2026-09-10 11:58 唐总拍板, 本族最新子条款)

**§0.25.10 小改动免预览直推生产 (2026-09-10 11:58 唐总拍板, 跨项目 P0 强制级)**:

> **拍板原话**: "更新规则，小改动不需要先进预览，审查改动全绿后直接生产级push上线"
>
> **核心**: 小改动取消预览环节 (预览 build / 预览 URL / 用户预览确认), 审查全绿后直接 merge main + push 生产。

**§0.25.10.1 小改动定义 (同时满足 3 条)**:
- ≤3 文件改动;
- 性质为 UI/文案/字号/间距/对齐/颜色微调或同量级单点修复;
- 不触及数据层 schema / 路由 / redirect / sitemap / 批量 SEO 字段 / §0.0 名片禁区关联面。

**§0.25.10.2 直推流程**:
改动 → 审查全绿 4 件 → commit → merge main → push 生产 → 线上探针验收。

**§0.25.10.3 审查全绿 4 件 (缺一不可)**:
1. tsc 基线持平 (zprintpro 当前 54=54);
2. 编译/build 通过 (已知 PostCSS/sitemap 基线 exit 1 非阻断);
3. `git diff` 逐行核对: 只含本次指令范围文件与行;
4. 硬闸门扫描 0 命中 (名片 §0.0 / 幽灵 URL 三方对账 / BC 按 diff 增行)。

**§0.25.10.4 分支策略 (省 CF Pages build 配额)**:
- 小改动不再为预览单独 push 分支; 分支 commit 留本地或与 main 同批;
- 分支远端同步攒批处理 (下次任意生产 push 顺带)。

**§0.25.10.5 不适用 (仍走原预览+确认流程)**:
- 新页面 / 新组件结构 / 数据层变更 / redirect 规则 / 全站批量 SEO 改动 / 触及 §0.0 关联面 / 新功能区首发 (如 v9 类大改)。

**§0.25.10.6 不豁免项**:
- §0.25.1 30 min 间隔硬下限继续生效; 不足 30 min → commit 留本地立即结束任务 (per 执行主提示词 v1.2);
- §12 push 5 步 SOP (push 后校验 + 线上探针验收) 不豁免;
- §0.25.9 攒批阈值对非小改动继续生效。

**§0.25.10.7 适用范围**: 跨项目 (zprintpro / aitoptools / togthr / stock-lab), 随 §0.25 push 规则族生效。

---

### §0.25.11 v4: 攒批 + 10 分钟防撞 (K3 2026-12-08 拍板 B, 取代 §0.25.1 的 30 min 硬下限)

> **拍板来源**: K3 2026-12-08 对话 —「push撞车，是不是应该取消这个约束，现在的次数是够用的」；执行层提案 B（攒批 + 10 分钟防撞）获采纳。

**1. 触发条件（攒批才是扳机，时间不是）**
- ≥1 个 src/ 行为修复 **或** ≥3 个非 docs 文件改动 **或** ≥1 份战略/报告类交付物 → 推
- 未达阈值 → commit 留本地，交下一轮攒批（**不阻塞、不空等**）

**2. 防撞窗口（取代 30 min 硬下限）**
- 两次 **实际远端 push** 之间 **≥10 分钟**（口径 = `scripts/push-gate-check.mjs` 的远端 head / CF check-run）
- 同一批次只 push 一次（1 push = 1 CF build）；禁止分钟级连推
- 不足 10 分钟 → commit 留本地，**立即结束任务**，push 留下一周期（禁 Start-Sleep 阻塞，§0.25.8 继续有效）

**3. 不豁免项**
- push 后 `verify-deploy` + 关键 URL 线上探针（§12 SOP 不变）
- 凭据/密钥零入库（门童 `secret-leak-guard.js` 不变）
- 紧急修复（5xx / 404 / 死链）可即刻推，但须 30 分钟内补 1 段说明

**4. 机器落地（已同步）**
- **唯一 push 入口 = `node scripts/safe-push.mjs`**（原子: 门禁不过就不推; 禁止 `;` 串联绕过）

- `scripts/push-gate-check.mjs` → `MIN_GAP_MS = 10min`
- `scripts/check-push-window.mjs` → 默认 `--minutes 10`
- `scripts/lane-git-commit.py` → 车道 push 阈值 `1800s → 600s`

**5. 与旧条款关系**：§0.25.1–§0.25.10 的 30 min 表述降为**历史背景**；其中「禁 Start-Sleep 阻塞」「攒批优先（§0.25.9）」「审查全绿 4 件（§0.25.10.3）」「可推清单 5 条（§0.25.9.2）」继续有效。冲突时以本条为准（K3 最新拍板 > 旧条款）。

---

## 1. 核心定位（一句话）

> 香港印刷 SaaS，为全球用户提供 30 秒 AI 报价 + 72 小时全球交付。

## 2. 5 个不可妥协

1. **单品牌分层** (K3 9/1 02:54 拍板, 简化版): **zh-hk = 智印港** (单品牌, 不加 ZprintPro 后缀), **en/ja = ZprintPro** (单品牌); 错字「智印印港」绝不写
2. **8 locale 全覆盖** (zh-hk / en / ja + 5 个其他),SEO hreflang 正确
3. **GSC 数据实时分析** (gsc_data.csv + seo-weekly-analyzer.py)
4. **airwallex 多币种**结算,CN 用 alipay, 其他用 USD
5. **本地开发 + Cloudflare Pages 部署**(Node.js runtime via @opennextjs/cloudflare)

## 3. 项目结构（关键路径）

> **⛔ 目录铁律（K3 2026-09-17 拍板, 凌驾一切旧目录假设）**: `F:\zprintpro-nextjs` = **唯一项目根目录 + 唯一生产工作目录**（main 分支, commit/push 一律在此执行）。`redesign/plp-pdp-v9` 分支**仅用于设计版面预览**（设计确定后再推送 main）。`F:\zprintpro-main-tmp` **已移除 worktree**（2026-09-17, 内容备份至 `.hermes/_archive-main-tmp-20260917/`）, **不得再作为生产/工作目录**。任何执行层不得在 nextjs 之外另设生产 worktree。

```
F:\zprintpro-nextjs\
├── src/
│   ├── app/
│   │   └── [locale]/
│   │       ├── page.tsx                 # 首页
│   │       ├── category/[slug]/page.tsx # 分类页 (13 类)
│   │       ├── product/[slug]/page.tsx  # 产品页
│   │       ├── blog/[slug]/page.tsx     # 知识中心
│   │       └── services/rush-printing-delivery/page.tsx
│   └── lib/
│       ├── pricing.ts                   # 多币种定价
│       ├── seo.ts                       # SEO meta 生成
│       └── airwallex.ts                 # 支付集成
├── messages/                            # 8 locale, i18n 消息
├── scripts/
│   ├── seo-weekly-analyzer.py           # GSC 周报生成 (Cron 2e7ff9ec5f15, 每周一 9 点)
│   ├── apply_patches.py                 # 从周报生成 SEO 补丁
│   └── build_verifier.py                # 构建验证 (≥400 页面硬校验)
├── patches/                             # SEO 补丁
├── seo-research/                        # SEO 竞品研究
├── docs/                                # 文档
├── supabase/                            # 数据库迁移
├── public/                              # 静态资源
├── .env, .env.local, .env.example       # 环境变量
├── wrangler.toml                        # Cloudflare 配置
├── next.config.js
├── package.json
└── AGENTS.md                            # 本文件
```

## 4. 环境变量（必须）

- `NEXT_PUBLIC_SUPABASE_URL`
- `NEXT_PUBLIC_SUPABASE_ANON_KEY`
- `SUPABASE_SERVICE_ROLE_KEY`
- `AIRWALLEX_API_KEY`
- `AIRWALLEX_CLIENT_ID`
- `NEXT_PUBLIC_CDN_URL`

## 5. SEO/GEO 关键约定

- **Title**: **K3 2026-09-19 裁决 目标区 50-57 半角当量**（取代 v4 的 50-54 与 9/13 的 50-58；**58 为阻断线**）: 主词前置 + GSC 实证长尾 1-2 个 + 数字钩子 + 品牌末尾一次, **>57 满格禁加**, <50 按序补; 当量口径 = `scripts/guards/title-equiv.js`; 规则 SSoT = `docs/2026-09-13-title-batch-T-freeze.md` §6-3（`docs/2026-09-09-k3-title-rule-v4-write-full.md` §1.2 的「50-54 / ≥55 禁加」**已失效**）; 普查工具 = `node scripts/sku-title-census.mjs`; **v5 规则 SSoT = `docs/zprintpro-sku-title-rule-v5-2026-09-23.md`（五段式 + 长尾来源阶梯 L0 DELIVERY>L1 GSC>L2 联网>L3 宁缺毋编 + 记录义务）**; **★ 生成/修改标题必过 门童 #27 `node scripts/guards/title-v5-guard.js`（K3 2026-09-23 指令「生成好的标题一定要有门童去审查机制」）**: 机检 当量带/品牌/空洞词/翻译层(简中·kana·ja 禁「份」)/无钩子/价格·MOQ 真值对照 products.ts/长尾来源 WARN, pre-commit 已接 (staged title 变更硬拦, 存量入审计不拦, 冻结槽降 WARN)
- **Meta description**: 150-160 字符,含数字 + CTA
- **H1**: 每页唯一,含主关键词
- **Schema**: Organization / BreadcrumbList / Product / FAQPage
- **hreflang**: zh-hant-HK / en / ja-JP / x-default=zh-hant-HK
- **sitemaps**: zh-hk / en / ja 各一份 + sitemap-index.xml

## 6. 常用命令

```bash
# 开发
npm run dev

# 构建 (本地)
npm run build

# Cloudflare 构建 + 部署
npm run cf-deploy

# SEO 周报 (本地)
python scripts/seo-weekly-analyzer.py

# 应用 SEO 补丁 (--preview 先看)
python scripts/apply_patches.py --preview
python scripts/apply_patches.py --apply

# i18n 检查
node scripts/check-i18n.js
```

## 7. 与 hermes 的集成约定

- **配置主目录**: `C:\Users\Administrator\.hermes\` (全局)
- **项目专属 memory**: `F:\zprintpro-nextjs\.hermes\memory\` (新建)
- **已积累记忆**: `C:\Users\Administrator\.hermes\memories\{MEMORY.md, USER.md}` (不要覆盖)
- **沟通语言**: 中文为主,简洁直接,指令式
- **品牌关键词** (K3 9/1 02:54 拍板简化版): **zh-hk = 智印港** (单品牌), **en/ja = ZprintPro** (单品牌);「智印港」= 自有品牌词, GSC 分析中单独统计其 CTR (基线 10%,目标 4 周 40%+),**只过滤错字「智印印港」**; 双品牌 "智印港 ZprintPro" 不再同时出现; ja alternate brand "ジープリント" 单独埋点 (per K3 8/8 02:52 §13.16.1), 不跟 ZprintPro 字面同时出现
- **重要模块**: GSC 数据 / SEO 周报 / 多 locale i18n / Cloudflare 部署

## 8. 7 大"绝对不要做"清单

1. ❌ 不要用"智印印港" (错字竞品词) / 任何外部竞品名;「智印港」是自有品牌 (zh-hk 专用),允许且必须使用 —— **本条机审 = `node scripts/check-brand-mentions.mjs --strict`（2026-09-12 建，A 类命中即阻断 push）**；背景：V18 批（8/14 自动生成）把生图提示词的品牌参照派生进了 seoTitle/metaTitle/aiSearchSummary 等对外字段，累积 Tiffany 33 / Mohawk 45 / Crane & Co 27 等 156 处 + 假评审人 88 处，因**该规则此前零门禁**才得以存活；已于 2026-09-12 按「留壳清值」全批清毒（696 行 / 87 SKU × 8 字段族）
2. ❌ 不要在 user-facing 文本里出现 GBK 乱码 (中文必须 UTF-8)
3. ❌ 不要漏 hreflang (8 locale 必须完整)
4. ❌ 不要让 /app/ 目录被提交 (会冲突 Cloudflare 构建)
5. ❌ 不要把 .env 真实 key 提交 (已 .gitignore 但要小心)
6. ❌ 不要在 GSC 数据里出现竞品词"智印印港"
7. ❌ 不要让 SWC 解析失败 (Python open() 写文件必须 newline='\n', 避免 CRLF)

## 9. 关键文件别删

- `scripts/seo-weekly-analyzer.py`
- `scripts/apply_patches.py`
- `scripts/build_verifier.py`
- `patches/` (所有 SEO 补丁)
- `seo-weekly-history.json` (历史周报数据)
- `wrangler.toml` (Cloudflare 配置)
- `AGENTS.md` (本文件)

## 10. hermes 调用模式

```bash
# 单次 query (用 DeepSeek-V4-flash)
hermes -q "分析当前 GSC 数据,找 Top 3 关键词优化机会"

# 项目级 memory 注入
hermes --cwd "F:\zprintpro-nextjs" -q "..."

# 跨项目 (zprintpro + stock-lab) 联合 query
hermes --global-memory -q "对比 zprintpro 和 stock-lab 的术语习惯"
```

## §0.36 AEO/GEO 引用信源架构（K3 2026-09-29 指令采纳，AI 协作指南追加）

> **核心定位**: 战略目标从传统关键词排名升级为「生成式 AI 搜索引擎（Google AI Overviews / Perplexity / Bing Copilot）回答印刷/包装/出版问题时的首选引用信源」。K3 2026-09-29 下达 AEO/GEO 架构师指令（4 Workflow），本节固化执行口径（项目红线优先修正后）。

### §0.36.1 四 Workflow 执行口径

| Workflow | 内容 | 落地方式 | SSoT 产物 |
|---|---|---|---|
| W1 意图/知识缺口挖掘 | 3 locale × 2 簇 PAA/AI 引用源/社区痛点 + GSC 速赢落点 | 联网调研（无 Perplexity API key 时用检索/抓取等效替代） | `.hermes/geo/geo_intent_matrix.json` |
| W2 内容工程重构 | 12 段骨架 + GEO 增强（数据对比表/共识与争议/真实引用/多语本地化） | 内容层实际为 `src/data/blog-data/*.json` + blog-posts.ts（非 MDX）；按统一入口技能 12 段骨架 + §13.4 v3 字数带 | 重构后的 blog-data JSON |
| W3 技术 GEO | JSON-LD 覆盖 + 多语种实体对齐 + hreflang | 审计驱动（HowTo 已存在，T43 已在线） | `.hermes/geo/w3-technical-audit-*.md` |
| W4 AI 引用监控 | 探针 prompt → 记录 zprintpro 被引位置/竞品榜 | 手动基线探针先行；每日 lane 需 K3 按 §0.35 注册流程拍板 | `.hermes/geo/geo_citation_baseline-*.md/.json` |

### §0.36.2 内容红线（对 4 Workflow 全部生效）

1. **行业引用只写真实可核验来源**（§0.23）：指令中的「According to Smithers Pira 2024...」类引用必须先联网核实到具体报告才可写入；查不到改用自身白名单数据（4,500+ 订单 / FSC / ISO / 交期，per §0.28.8.2）。**禁止编造 Reference 列表**（门童 #1 拦截）。
2. **GSC/探针后台数据禁入客户可见内容**（§0.23.1，门童 #16 硬拦）：意图矩阵、探针结果、速赢词只进 `.hermes/geo/`。
3. **直接答案优先**: 页面首 150 字直接回答核心 H1 问题（AEO 黄金法则），禁「In today's fast-paced world...」类 AI 废话。
4. **多语种本地化铁律不因 GEO 松绑**: zh-hk 港式术语（啤/燙金/坑紙/過膠）+ 100% 繁体（§13.16.1）；ja 敬语 + オンデマンド印刷/PP加工/菊全/四六判行业标准（§13.13）；en MOQ/Turnaround/FSC B2B 术语（§13.15）。机械翻译 = 死罪（a38dc93 教训）。
5. **多语种实体对齐口径**: 三语种同 slug/sku 同实体，本地术语各用行业标准词，hreflang 关联；实体术语表随 W2 重构逐页落（哑粉纸=Matte Art Paper=マットコート紙 型）。
6. **Schema 交付标准**: 必须 Google Rich Results Test 可验证的合法 JSON-LD；FAQPage/HowTo/Product/Organization 按 §0.36.3 缺口清单补。
7. **宿主写入守卫说明**: AGENTS.md §4 环境变量清单为变量名字段说明（无真实凭据值），write/edit 全文重写会被凭据判据误伤拦截；本文件大段变更一律用脚本锚点插入法（本节即此法落地）。

### §0.36.3 当前缺口基线（W3 审计 2026-09-30，SSoT = `.hermes/geo/w3-technical-audit-2026-09-30.md`）

| # | 缺口 | 状态 | 处置 |
|---|---|---|---|
| 1 | Organization sameAs 空壳 | 已确认 | 目录建设推进后回填（§13.16.1 30 目录目标联动） |
| 2 | hreflang 口径：实现 zh-HK / x-default→`/`，§5 声明 zh-hant-HK / x-default→zh-hk | 待 K3 拍板 | src 行为变更，攒批执行 |
| 3 | HowTo 已存在但覆盖率未盘点 | 观察项 | 随 W2 重构逐页补 |
| 4 | SKU 三语种实体对齐率未量化 | 观察项 | W2 首批 3 页逐 SKU 对齐并记录 |
| 5 | foundingDate 常量化未确认 | 观察项 | 触及时修（§13.14 同一常量） |

### §0.36.4 push 与触发纪律

- W2 重构产物属 src 客户可见内容 → 走 §0.25 攒批 + §0.25.10 审查全绿 4 件 + 门童全量（title-v5 / i18n / entity / brand / gsc-leak）。
- 首批页面若触及名片展示层/SEO 层 → 先等 K3 对 §0.0 解禁块 (a)/(b)/(c) 拍板。
- W4 每日 lane 注册需 K3 管理员 schtasks（§0.35.6 待办①同款流程），未注册前**手动探针为准，不得声称已在跑**。
- 手动探针/意图矩阵每日数据落 `.hermes/geo/`（lane-status 口径外，不冒充车道报告，per §0.35.3.6）。


## §0.37 K3 GSC KPI 监控口径 + 转化数据红线 (K3 2026-10-27 拍板, 跨会话强制级)

> **拍板原话**: 「GA4和008及订单情况都是线下处理的，不是在线交易，所以你们掌握不了，不要再加进这些项，早决策了。你只要盯点击次数，总曝光次数和平均点击率及平均排名。还有就是带钱词的排名，在首页的有多少，关键词的行数这些GSC数据，这些数据好，订单就不会差。」

**条款 1 · 转化数据红线 (取代 K3-8, 终局)**: GA4 / 008 询盘 / 订单全部**线下处理、非在线交易**，执行层**不接入、不请求、不再列入任何拍板队列**；后续报告/方案/决策包不得再出现「转化数据接入 / GA4 对齐 / 订单对齐」类待拍板项。

**条款 2 · 监控口径 (唯一 KPI 视角)**:
- **四指标**: 点击次数 / 总曝光次数 / 平均点击率 / 平均排名 (date×page 口径);
- **带钱词排名**: 23 词 SSoT 名单 (双引擎策略 §3: zh 9 + en 8 + ja 6), cur vs prev;
- **首页词数** (pos≤10) 与**关键词行数** (query 覆盖广度, query×page×country 口径);
- 判读纪律: 低展示词高方差, 不作单日因果断言 (策略 §2.1); 三口径不混算不互减。

**落地 SSoT**: 面板 `docs/2026-10-27-k3-gsc-kpi-monitoring-panel-v1.md` (v1 基线已双方法核对) · 生成器 `node scripts/k3-kpi-panel.mjs --pull=<GSC拉取批次>` · 机器读 `.hermes/logs/k3-kpi-panel-<批次>.json`。

**配套**: §0.23.1 (GSC 数据只进内部文档) · §0.23.2 (双方法复算) · 双引擎策略 §2.1 (聚合范围纪律)。

## §0.38 抄站战争（hkprint58 鑫印吧）防御姿态 + AI Bots 权衡 (K3 2026-10-16 启动, 2026-11-04 R1 收口, 跨会话强制级)

> **SSoT**: `docs/2026-11-04-scraper-war-r1-cpu-causality-dmca-package.md`（R1 决策包）· 前置 = `docs/2026-10-16-anti-scrape-hardening.md` + `docs/2026-10-16-hkprint58-vs-zprintpro-forensics-checklist.md` + `docs/evidence/2026-10-16-hkprint58/`（证据原件库）

**已固化的执行口径（任何执行层适用）**:
1. **指纹体系**: 页脚 `ZP-OC-2610` + 8 档号 `ZPQC-2610-*`（SSoT = `src/data/copy-fingerprints.ts`）；**每月轮换** `node scripts/rotate-copy-fingerprint.mjs --apply`（待接入 monthly-matrix 车道，拍板件）；周检 SOP = `docs/2026-10-16-hkprint58-vs-zprintpro-forensics-checklist.md` §5，结果追加 `.hermes/logs/hkprint58-monitor.jsonl`（首检 2026-11-04：指纹 0 命中对方、逐字句仍在对方索引）。
2. **CF 三防线（10-16 17:06 上线，7f1a283e）**: BFM on + AI Bots Protection=block + WAF scraper UA 拦截 + 限速 v2（/category/+/product/ 20/10s）。11-04 复测：UA 拦截/AI block 在位；**限速规则在位性存疑（/en 25 连发零拦截）→ 待 K3 Dashboard 复核**。
3. **CPU 超限因果终判（11-04）**: 10-15 ≥1,000/日 = 结构性 SSR × 全体爬虫（含鑫印吧 8-28~10-13 周期抓取）；**10-29 / 11-03 各 ≥100/日 ≠ 鑫印吧**（其 sitemap lastmod 封顶 10-13、指纹 0 命中 = 防线后未再抓）；剩余 = Googlebot/合法爬虫 + 真人 + 结构性 SSR → **根治仍 = Workers Paid + HTML Cache Rules（§0.25 攒批外 K3 付款件，持续未决）**。
   - **2026-11-26 复核（第 4 波邮件 11-25 ≥100+/24h）**：11-04 决策包三件事（Workers Paid / Cache Rules / WAF bot 豁免）经 11-26 00:07 HKT 线上探针确认**全部未落地**（cf-cache-status DYNAMIC ×2 / GPTBot 403 / Analytics 403 = 第五方遥测仍盲）；本轮决策包 = `docs/2026-11-26-cf-workers-cpu-limit-1125-email-decision-pack.md`（费用上限推算 ≤$7.4/月，现实口径 ≈$5/月；升级回执前状态 = 已排期，per §0.24）。
4. **AI Bots Protection=block 的 AEO 权衡（K3 已记录）**: verified AI bots 走 IP 验证不可仿冒 → 拦截对反爬零增益、对 §0.36 W4（Perplexity/ChatGPT 引用线）为净损失；Google AI Overviews（Googlebot）与 Bing Copilot（Bingbot）不受影响。**复原触发器 = DMCA 提交落定或 K3 一句话**，恢复 allow verified AI bots；恢复前 W4 探针把 Perplexity 通道记「平台侧不可达」，不误判为内容问题。robots.txt 的 AI 放行声明与边缘 403 的矛盾以此条为准。
5. **品牌词事实（11-04 翻转）**: 对方 live 渲染「智印港」+ ZprintPro（每页导航 ×4）+ /en/brand 整段我方品牌叙事 + logo-zhiyingang.png —— **商标位 = 现行证据**（非备用）；对外表述仍只写「抄袭 + 品牌字样使用」，禁身份推断（§0.23）。
6. **DMCA 阶梯**: 摊牌 → Google 版权移除（表单文本见 R1 决策包 §6.2，提交 = K3 真人动作）→ 注册商/主机 abuse（DomainAbuse@service.aliyun.com + 西部数码）→ 商标线（已具备现行证据）。周检命中处置 = 截图→SPN 固定→jsonl→当日报 K3。
7. **红线**: 反爬取证只做被动抓取（公开页面/公开索引），禁止任何主动攻击；竞站 URL/文案引用只进内部文档（.hermes/ docs/ evidence/），禁入客户可见内容（§0.23.1 同族）。

<!-- autoclaw:skill-path-guidance -->
## Installing Skills

When creating or installing a new skill, always place it in:

`C:\Users\Administrator\.openclaw-autoclaw\skills/<skill-name>/SKILL.md`

This is the managed skills directory. The agent will automatically discover
any skill placed here — no extra configuration needed. Do NOT install skills
into `~/.agents/skills/` (that directory is shared with other tools).


<!-- autoclaw:browser-agent-guidance -->
## Browser Automation

For any task that requires a browser, **prefer `autoglm-browser-agent`**. Use it as the first choice. For time-sensitive scenarios such as financial news, stock quotes, or breaking news, you can additionally use this skill to fetch up-to-date information and supplement your data sources.

- ✅ `autoglm-browser-agent` → `browser_subagent` (invoked via mcporter) — **preferred**
- ⚠️ Other browser tools (`agent-browser`, Playwright, Puppeteer, etc.) — fallback only when `autoglm-browser-agent` is unavailable or fails

Always try `autoglm-browser-agent` first. Fall back to other browser tools only if it is not available in the current environment.

**IMPORTANT: Do NOT use `sessions_spawn` to delegate browser/web automation tasks to a sub-agent.** Always invoke `autoglm-browser-agent` (browser_subagent) directly in the current conversation. Browser tasks must be handled by yourself, not by a spawned child agent.
<!-- /autoclaw:browser-agent-guidance -->

<!-- autoclaw:image-recognition-guidance -->
## Image Recognition

For image tasks, prefer the model's native visual capability when the image is available to the selected model through its native image-input channel and the model supports image input.

- ✅ Native image input + an image-capable model — read and judge the image directly; do not invoke `autoglm-image-recognition`
- ✅ Existing `[图片参考描述]` — reuse the description; do not invoke the recognition skill again
- ⚠️ `autoglm-image-recognition` — fallback only for text-only models, images offloaded or unavailable through the native input channel, or unavailable native vision capability

<!-- /autoclaw:image-recognition-guidance -->
## 11. 主营品类约束（2026-06-28，2026-08-17 K3 战略修正，2026-09-01 K3 架构重构 v2)

### §11.1 主营架构 v2 (K3 9/1 16:16 拍板, 5 → 4 pillar + 2 横向 + L3 次级)

**L1 主营支柱层 (Pillar 级深度长文投资, 4 品类)**:
- **包裝盒** (主战场, 含食品包裝子簇) → Pillar 已排期 9/8 升级 (12:32 优化基础上 3,000+ 字)
- **貼紙與標籤** (合并 1 个权威簇: 貼紙 pillar + 標籤 B2B cluster + 防水/乙烯/透明/自訂 specs, 2 入口页保留)
- **宣傳單張** (含海報/傳單 specs)
- **校園教育印刷** (新晋, 吸收證書印刷 Pillar + 月曆 + 校刊/畢業冊/學生手冊/校園橫幅)

**L2 横向服务层 (与主营导航平级, 不占 pillar 名额, 2 项)**:
- **即日印刷** (现特殊架构维持; GSC 8.7 词继续攻坚首页; 跨品类 SKU 急件溢价)
- **小批量低起订** (en 站差异化定位词 small batch 已 5.5 异常正向, Q4 再立项)

**L3 次级/季节层 (保留资产, 停 pillar 投资, 按记分卡观察, 2 簇)**:
- **紙袋** (降级, 牛皮紙袋 spec 页保留, R5 節慶紙袋 9/9-9/15 观察窗)
- **婚慶賀卡簇** (賀卡/喜帖/枱卡, T2 豁免, 燙金 6 SKU)

**为什么"4"而不是硬凑"5"**: 主营数量本身不是圣旨。原 5 品类中標籤并入貼紙簇 (1 个簇 2 入口页) + 紙袋降级后是 3 个, +校园 = 4。省出的 2 篇 pillar 资源 (紙袋 pillar 不写 + 標籤 pillar 不写) 全部转投校园 pillar + 校园 clusters — 资源没有减少, 是重新瞄准。

### §11.2 行业实证 + 经营实况 (K3 9/1 16:16 派活包 3 源验证)

| 品类 | GSC 实证 (8/30 baseline) | 经营实况 (K3 口述) | 询盘含金量 | 判定 |
|------|--------------------------|---------------------|------------|------|
| 包裝盒 | 紙盒訂製 14 imp / 包裝盒訂製 11 imp | 1-12 月 50% 询盘, 客单 HK$125K-200K | 8-80x | L1 主营 #1 (主战场) |
| 貼紙/標籤 | small batch sticker printing 20 imp + label 20 imp + 貼紙 16 imp | 有稳定小单 | 中 | L1 主营 #2 (合并为簇, 2 入口页保留) |
| 宣傳單張 | 宣傳單張 27 imp | 常规走量 | 中 | L1 主营 #3 |
| 校園教育 | 證書印刷 pos 11.4 CTR 12.5% (全站最高 CTR 之一) + 月曆訂製 | 7-8 月不时有询盘 (待 K3 §0.23 归档) | 高 (合同复购) | L1 主营 #4 (新晋) |
| 紙袋 | 紙袋 3 imp / 牛皮紙袋 1 imp pos 4.0 | 0 订单, 2 个几十/100 個现货小询盘 | 低 | L3 次级 (降级, R5 观察) |
| 即日印刷 | pos 8.7→11.3, T1 速赢攻坚词 | 跨品类 SKU | 中 (急件溢价) | L2 横向 (维持现状) |

### §11.3 贴纸 vs 标签: 行业裁决 (K3 9/1 16:16 派活包)

- **不合并页面** (churn 红线, 烧词)
- **合并为 1 个权威簇** (pillar 战略层)
- **双向内链** (貼紙页挂"產品標籤 B2B 方案"入口, 標籤页挂"防水貼紙营销入口")
- 后续所有新内容按同簇互链

**行业证据**:
- Jukebox Print: "stickers go in people's hands, roll labels go on your products" (B2B+B2C 印刷厂)
- American Business Forms: "labels = 功能信息/业务运营, stickers = 视觉促销/互动" (B2B 行业标准)
- 护肤品牌案例: "瓶子贴卷标 + 盒内放贴纸" (most businesses need both)

### §11.4 即日印刷: 行业对标 (K3 9/1 16:16 派活包)

- **维持横向服务层特殊架构** (不占主营 4 pillar 名额)
- **导航视觉权重与主营平级** (R5 节日 + 急件季节)
- **不塞进主营产品类目** (自相蚕食, 行业反例)

**行业证据**:
- samedayrushprinting.com: "Same Day Printing available 24h on all our products & services" (全行业标准)

### §11.5 校园教育: 升主营行业铁证 (K3 9/1 16:16 派活包)

- **年册市场 US$2.19B, CAGR 4.2%** (WTPBiz 2025)
- **B2B 合同型年复购市场** (predictability is rare in the print business, per WTPBiz)
- **单校年均 US$2,000-15,000** (Kelly 印刷教育产品线)
- **现成资产协同**: 證書印刷 Pillar (pos 11.4 / CTR 12.5%) + 月曆印刷 (9/15 硬截止, 本身是校园 B2B 场景)

### §11.6 纸袋降级: 保护资产红线 (K3 9/1 16:16 派活包)

- ✅ 允许: 导航从主营区移到"更多產品", 首页主推位撤下, pillar 资源停止
- ❌ 禁止: 删页面 / 回滚 W3 batch 2 已部署 title (churn 红线) / 撤 GSC 长尾 keywords 字段
- **R5 節慶紙袋窗口 9/9-9/15**: 9/15 后按 §11.7 品类记分卡终审

### §11.7 品类记分卡 (K3 9/1 16:16 拍板, 写入月度 cron v8 §2.2)

| 指标 | 升主营线 | 降级观察线 | 数据源 |
|------|----------|------------|--------|
| 询盘数 (按品类归档) | 连续 2 月 ≥3 | 连续 60 天 0 订单且询盘 ≤2 | 询盘记录 (§0.23 归档, 每次询盘标品类) |
| GSC 实证 | T1/T2 词有展示且 CTR >2% | 核心词 <5 imp | GSC 月度 |
| 客单价值 | 单笔 ≥HK$5,000 或合同型复购 | 全部现货小单 | 成交记录 |

**本周期状态**:
- 紙袋: 触发"降级观察线" (连续 60 天 0 订单 + GSC <5 imp) → L3 次级
- 校园: 触发"升主营线" (GSC 证書 + 月曆实证 + 7-8 月不时询盘) → L1 主营 #4 (新晋, 询盘待 K3 §0.23 归档确认)

### §11.8 SEO 迁移风险控制 (K3 9/1 16:16 红线清单)

| 动作 | 允许 | 禁止 |
|------|------|------|
| 紙袋降级 | 导航从主营区移到"更多產品"; 首页主推位撤下; pillar 资源停止 | ❌ 删页面 ❌ 回滚 W3 batch 2 已部署 title (churn 红线) ❌ 撤 GSC 长尾 keywords 字段 |
| 校园升级 | 新建 pillar 页 + 内链矩阵 (證書↔月曆↔校刊↔校园 pillar 双向链) | ❌ 未拉 GSC 佐证前先发 pillar (先验证后投资) |
| 貼紙標籤 | 互相内链 ("貼紙"页挂"產品標籤 B2B 方案"入口, 反之亦然); 后续所有新内容按同簇互链 | ❌ 308 合并两页 ❌ title 里合并关键词 |
| 即日印刷 | 导航视觉权重与主营平级 | ❌ 塞进主营产品类目 (自相蚕食) |

### §11.9 原始约束 (2026-06-28, 2026-08-17 K3 战略修正保留, 主营架构 v2 不冲突)

- **业务子类目 (2026-08-17 K3 战略修正新增)**: 贺卡 / 喜帖 / 台卡 / 酒水牌 / 感谢卡 / 名牌卡 / 邀请函 — 新建 `greeting-cards` + `wedding-invitations` + `place-cards` 三个类目后, 业务子类目页面可写"咭片/名片"等业务子类目用法, 内部链接到对应类目, 主营误用禁词豁免
- **纸卡 (paper card / cardstock)**: 保留为物理材质, 是 FSC 咭片/纸卡行业术语, 不是 §11 主营误用
- ~~❌ **绝对禁词 (2026-08-17 修订)**: 咭片 / 名片 / business cards / 名刺~~ → **2026-09-12 K3 解禁作废**：名片/咭片/business cards/名刺 现为**正当业务词**，可正常用于 SEO 字段、产品文案、案例、客服话术（口径 SSoT = §0.0 解禁块）。「智印印港」错字禁令与外部竞品名禁令**继续有效**。
- 所有 SEO 标题、描述、关键词、产品文案、AI 训练文本中不得出现 主营误用 (主营品类 5 误用 + 业务子类目未链接豁免)
- 咭片/名片 业务子类目用法 = 链接到 `greeting-cards` / `wedding-invitations` + `place-cards` 类目, 主页可写
- 详见 `docs/k3-greeting-cards-strategy-2026-08-17.md` (M3 战略思考 + 联网核实数据) + `docs/2026-09-01-k3-pillar-architecture-restructure.md` (主营架构 v2 决策文档)

### §11.10 拍板来源与教训固化源头

- **K3 9/1 16:16 派活包**: 主营品类架构重构 v2 (5 → 4 pillar + 2 横向 + L3 次级)
- **3 源联网验证**: Jukebox Print + American Business Forms (贴纸 vs 标签) + WTPBiz + samedayrushprinting (即日志) + Kelly Printing (校园教育)
- **GSC 实证 + 经营实况**: §11.2 表格 (8/30 baseline + K3 口述, §0.23 校 7-8 月校园询盘待归档)
- **配套**: 9/1 15:59 派活包 (月度 cron v8 战略转型) + 9/1 15:06 派活包 (反审门童 v1.0) + 9/1 12:32 派活包 (包装盒 9 项优化 1-6 项)
## 12. Push 安全协议（2026-07-02）

### 写入规则
- ✅ **危险写入脚本「三件套」（2026-09-13 K3 批准）**：批量改写数据/派生文件的脚本必须同时具备 ① **计数断言** ② **结果形状断言**（正则/前后缀/长度带）③ **备份**，且**断言未过不得写盘**。**只查计数的守卫是假守卫** —— 反例：同日某脚本仅靠计数便放行了 `\| \|` 双竖线写入；对照：同批另一脚本靠断言**连续 3 次正确拦下**破坏性写入。详见 `.hermes/logs/tool-lessons-2026-09-13.md`
- ❌ **禁止 PowerShell Set-Content 写 .ts/.tsx 文件**（默认编码不稳定，可能变 UTF-16）
- ✅ **只用以下 3 种安全方式写入**:
  1. `[System.IO.File]::WriteAllText(path, content, [System.Text.UTF8Encoding]::new($false))` — PowerShell 安全写入
  2. `fs.writeFileSync(path, content, 'utf-8')` — Node.js 安全写入
  3. `write` tool — 仅限 sandbox 内文件
- ✅ 写入后必须立即校验: `node -e "const fs=require('fs');const b=fs.readFileSync('path');console.log('Size:',b.length,'BOM:',b[0]===0xFF)"`
  - Size 接近预期的 2 倍 = UTF-16 污染，立即 git checkout 恢复
  - BOM=true (0xFF) = UTF-16 LE，立即 git checkout 恢复

### Commit 前校验
```bash
node scripts/check-encoding.js          # 检查 UTF-16 + CRLF
node scripts/check-encoding.js --fix    # 自动修复 + 重新 stage
npm run build 2>&1 | Select-String 'Compiled|Error'  # 确认构建通过（注意：Windows 本机 build 卡 fonts 网络,以 CF Pages 状态为准）
```

### Push 后校验（最常遗漏的盲点）
```bash
node scripts/verify-deploy.mjs          # 自动查 CF Pages check-runs API status
```
- 退出码 0 = CF Pages build `success`（deploy 真生效）
- 退出码 1 = build `failure`（**不能算完成，立刻修 build 错**）
- 退出码 0 但 status `queued/in_progress` = 还在 build，等 1-2 分钟重跑

**核心规则**: **push 成功 ≠ deploy 成功**。git log 显示 commit 已 push 不代表页面真的在线。要以 GitHub check-runs API 的 Cloudflare Pages 状态为准。

### Git 编码配置（已固化）
- `.gitattributes`: 强制 LF + UTF-8 working-tree-encoding
- `core.autocrlf=false`, `core.eol=lf`
- `i18n.commitEncoding=utf-8`
- **hook 生效路径 = `git config core.hooksPath` 指向的目录**（本项目 = `.githooks/`，**不是** `.git/hooks/`）：`pre-commit` 自动调 `node scripts/check-encoding.js`（UTF-16/CRLF 直接拒绝 commit）+ 反审门童 v1 + `node scripts/check-brand-baseline.mjs`（品牌全量基线，新增双品牌即拦）
  - ⚠️ **2026-09-13 事故**：8/26 为 submodule guard 设了 `core.hooksPath=.githooks`，但 canonical hook 仍装进 `.git/hooks/` ⇒ **pre-commit 门禁整条静默失效（8/26–9/13）**。装 hook 只认一个口径：先 `git config --get core.hooksPath`，装到那里（`bash scripts/setup-hooks.sh` 已按此改写）。
  - ✅ **验证 hook 真生效 = 端到端**：临时在 `src/` 写一行 `智印港 ZprintPro` → `git commit` **必须 exit 1**；只测脚本负向用例不算（见 `.hermes/logs/tool-lessons-2026-09-13.md` 教训 9）。

### 记住（push 5 步 SOP）
- **commit 前 3 问**: ① Size 合理? ② encoding check 过了? ③ build 过了（或至少没新增错）?
- **push 后 1 必做**: `node scripts/verify-deploy.mjs` 看 CF Pages 是否真 `success`
- **再加 1 防线**: `node -e "const fs=require('fs');const b=fs.readFileSync(p);console.log('size:',b.length,'BOM:',b[0]===0xFF)"` spot check
- 4-5 个全 YES 才报完成，任一个 NO 立即修（典型教训：见 `memory/Hermes 任务报告"写日志不上线"`）

## 13. SEO 行业×SKU 矩阵自进化定时任务（2026-07-04 由 user 拍板）

> **核心定位**: 把 SEO 自进化从 Hermes 抽象 cron 升级为 user 自己定时任务列表里可见、每天 10:15 跑的实体任务。
> **目标**: 千行百业 × 主营类目,深度+广度双覆盖,纯文字博客无图,稳定运维不出现 404/301。

### 13.1 4 条 cron 实体 (2026-08-23 06:38 K3 v3 增补校准)

> **[v7 执行层迁移 · 2026-09-08]** 本节所有执行者称谓一律由新执行层（autoclaw / deepseek hermes）承接（§0.34.2）。**调度 SSoT 已迁移至 §0.34.3（autoclaw Blueprint Automation，K3 9/8 06:15 拍板，19:00-07:00 窗口，5 实体含 blog-deepfix）**；下表 4 cron 触发时间为 8/23 历史口径（hermes/mavis 时代），仅作任务范围定义参考，**触发时间一律以 §0.34.3 为准**。任务实体注册表 = `C:\Users\Administrator\.openclaw-autoclaw\cron\jobs.json`（建任务用 autoclaw 原生 AutomationCreate，payload = `.hermes/cron-prompts/v7-automation-payload-2026-09-09.json`）。

| Cron 名 | 触发 | 范围 |
|---------|------|------|
| `zprintpro-daily-content-1x7w` (校准 8/23, 实际名) | 每天 9:10 Asia/Shanghai (校准 8/23, 实际触发) | Blog (1-2 篇纯文字) + SKU (2-3 个优化) + Matrix tracking + v3 5 SOP + §13.16.1 ja 品牌词「ジープリント」埋点 + T39 IndexNow 自动化 (8/28 后) |
| `zprintpro-weekly-meta-refresh` | 周一 11:00 | Tier B 行业 + 类目页 meta refresh + v3.16 T41/T42/T44/T45 (8/28 验收) + §13.16.1 ja 埋点 |
| `zprintpro-monthly-matrix-audit` | 每月 1 号 14:00 | 全 matrix 覆盖率审计 + Tier 切换判定 + G2 实体 0→1 + G1 Vol.2 进度 + §13.16.1 30 目录建设 |
| `zprintpro-gsc-feedback-loop` | 每周三 15:00 | 拉 GSC 数据 → 写回 matrix next_due 加权;+ 智印港品牌词 CTR 追踪 (基线 10% → 目标 4 周 40%+);+ ジープリント branded search 6 query 监测;+ 301 承接验证 (z-printpro.com 旧 URL 抽查 ≥10 条确认 301 → 新站 200);+ T43 反直觉: rich results 是 GSC 观察项, 禁盲改 schema |

### 13.1.1 4 cron 必读 SSoT (2026-08-23 K3 拍板, 最高优先级)

**`F:\zprintpro-nextjs\.hermes\cron-prompts\k3-v3-addendum-2026-08-23.md`** (22.3KB, 12 节, 4 cron 启动必读第 1 优先级)

v3 增补内容 (K3 8/20-8/23 拍板):
- §0.21 报告格式简化 (8/20 11:54): 报告不列 push 计数, 攒批策略作废
- 业务 0 改动红线 (8/22 17:58 F0 拍板): 不删 SKU / 文案 / 长文本字段
- 5 SOP 完整谱系 (8/22-8/23): SOP-1 红灯冻结令 / SOP-2 阈值二元化 / SOP-3 根因 diff 优先 / SOP-4 债务熔断 / SOP-5 派生数据禁手搓 / SOP-6 lock 双验证 / SOP-7 验收数字附原文 / SOP-8 撞车兜底 / SOP-9 验证 > 假设
- §13.16.1 ja 品牌词「ジープリント」 (8/8 02:52): 30 目录 + sameAs + 埋点 2-3 次
- T43 反直觉 (8/23 02:52): 16 类目 × 3 locale + PDP + blog FAQPage 已全部在线, "48 组件缺失"前提已过期
- G1 Vol.2 计划 (8/28 中检后): 008 度量层 SQL + 区域 hreflang + ja 摘要
- v3.16 9 任务进度 (8/22 17:48): F0 ✅ / F1 ✅ / T41-T45 PENDING (8/28) / G2 PENDING (8/28) / T39 PENDING (8/28)

### 13.2 行业 Tier 分级（按印刷品复购频次，不是按市场规模）

- **Tier A**（高复购，月/周，跨境主力，优先铺）: 餐飲外賣 / 零售精品 / 跨境電商 / 美妝護膚 / 教育培訓 / 婚慶 / 文創IP / 寵物 / 母嬰 / 茶飲食品 / 物流快遞 / 服裝
- **Tier B**（中频，季/项目制，次铺）: 房地產 / 酒店民宿 / 醫藥保健 / 汽車汽配 / 金融證券 / 珠寶鐘錶 / 體育賽事
- **Tier C**（低频，年/项目制，按需）: 工業機械 / 五金工具 / 化工 / 建築工程 / 宗教文化 / 政企 / 影視IP / 同人周邊

### 13.3 类目优先级（P0/P1/P2）

- **P0 主推**（先铺）: stickers / flyers / packaging / paper-bags
- **P1 辅助**（次铺）: posters / books / educational / menus / red-packets / calendars
- **P2 长尾**（按需）: banners / envelopes / japan-doujin
- ~~**禁区**（永不写）: business-cards~~ → **2026-09-12 解禁**：名片可写、可建页；展示层具体走 (a)/(b)/(c) 哪条待 K3 裁决（见 §0.0 解禁块）

### 13.4 纯文字博客硬约束（v2，2026-07-05 修订）

- ❌ **新博客 `cover` 字段不写**（`src/data/blog-posts.ts` BlogPostMeta.cover 改为可选）
- ❌ **HTML content 不出现 `<img>` 标签**
- ❌ **标题硬塞 supplier origin**（如 "· 深圳印刷 / · 中国深圳 / · Shenzhen Printing"）—— **v2 旧规则作废，见 §13.10 NAP vs SEO 内容脱钩**
- ✅ **标题按 locale 本地化（按 §13.10）**:
  - zh-hk → 香港 / 澳门 / 華人圈场景关键词
  - en → 全球通用卖点（size/paper/design/material）+ 不带地区后缀，或带目标市场（US/UK/AU）通用词
  - ja → 日本市场卖点 + 不带"中国/深圳"前缀
- ✅ 9 段结构（引子 / 行業概況 / 材質工藝 / 設計細節 / 選購決策 / 常見問題 / CTA + 隐式 schema）
- ✅ zh-hk 800-1000 字 / en 250-350 词 / ja 250-350 词
- ✅ 4 FAQ + Article + BreadcrumbList + FAQPage JSON-LD

### 13.4.1 Blog 正文渲染层排版 v5（K3 2026-09-16 拍板，自进化执行固定）

> **适用范围**：全站所有 blog 正文（`blog/[slug]/page.tsx` 容器 = `.blog-content`）。**所有 blog 文件必须走此样式**，新增/修改 blog 文章均自动生效（渲染层，无需改 content 数据）。

**样式 SSoT**：`src/app/globals.css` 的 `.blog-content` 块（2026-09-16 追加，v5）。

**核心样式**（来源：sticker-material 块格式 + campus 小段落小标题）：
| 元素 | 样式 |
|------|------|
| H1 大标题 | clamp(28px→44px)（页 hero 区，`text-[clamp(28px,3.4vw,44px)]`） |
| H2 小标题 | **皇家藏青 #1D3465** · 22px · 前缀 counter 编号「一、二、三…」24px 藏青 · 左 5px 藏青竖条 · 浅藏青渐变底 |
| H3 子层 | 藏青 #1D3465 · 18px · 左浅橙条 |
| 正文小段落 | 16.5px · 行高 1.9 · 段距 16px |
| 链接 | **默认深藏青 #1D3465**（不显眼，比正文 #4B5563 深）+ 浅下划线；hover 亮蓝 #2873F5 |
| div 块 | 浅灰底 #F9FAFB（bg-blue 统一）· 圆角 12px · 块间 16px 留白 · 无色条 |
| **快速答案块**（v5.1） | **琥珀渐变底 + 细琥珀边框 + ⚡ 徽标胶囊「快速答案」+ 轻琥珀阴影**（AEO/GEO 核心环节，见下） |
| 表格 | 表头浅灰+藏青字 · 斑马纹 · 圆角 · 细边框 · 阴影 |
| blockquote | 藏青左条 + 浅蓝底 |

**快速答案块 v5.1（AEO/GEO 核心环节，K3 2026-09-16 拍板）**：
- **定位**：文章首屏「40 秒讀完」直接答案摘要——Google AI Overviews / featured snippet 提取「问题→答案」的首选对象；LLM 生成回答引用「结构清晰 + 数据具体 + 结论明确」文本单元（数字/实体密度越高被引用概率越高）。
- **识别**：page.tsx 预处理 ③——div 首段含「快速答案」→ 自动加 `qa-answer` class（全站 7 篇文章现有块统一生效）。
- **样式 SSoT**：`globals.css` `.blog-content div.qa-answer`（琥珀渐变 #FFF8EC→#FFFBEB + 1px #FDE68A 边框 + 圆角 12px + 轻阴影；首 p = ⚡ 徽标胶囊 #F59E0B 白字；⚡ 由 CSS ::before 生成）。
- **新增 blog content 规范**：写「快速答案」块时用 `<div class="bg-amber-50 border-l-4 border-amber-500 p-4 my-4"><p class="font-semibold mb-1">⚡ 快速答案 (40 秒讀完)</p>…</div>`，内容必须**结论先行 + 数字密集 + 分类明确**（2 問框架 / 價格梯度 / 認證），渲染层自动美化。

**配套渲染层预处理**（`blog/[slug]/page.tsx` L797-810，不可删除）：
1. **h2 去旧编号**：content 里 h2 开头的「一、二、…」「1. 2. …」等旧编号由 CSS counter 统一替换生成（防重复）。**新增 blog content 的 h2 可不用写编号**（渲染层自动加「一、二、三…」）。
2. **段落开头 emoji 去除**：`<p>` 开头的 💡/⚡ 等 emoji 自动去除（句中保留）。**新增 blog content 段落开头不要写 emoji**。
3. **快速答案块识别**：div 首段含「快速答案」→ 加 `qa-answer` class（专属样式 + ⚡ 徽标）。

**验收**：push 后线上 curl 检查 `.blog-content` 容器 + H2 编号 + 链接深藏青（无亮蓝 2873F5 正文链接）+ `qa-answer` 块（琥珀底 + ⚡ 徽标）。

### 13.5 SKU 自进化优化

- 直接编辑 `src/data/products.ts` 对应 SKU 对象的:
  - `title_zh` / `title_en` / `title_ja` 加 1-2 个 Tier A 行业关键词
  - `description` / `descriptionEn` / `descriptionJa` 末尾追加"适配行业"列表（5-8 个）
  - `longDescription` 视情况补充行业场景（不加图）
- **不改 slug、不改 schema、不改图片**
- 加 `optimizedAt: 'YYYY-MM-DD'` + `optimizationRound: N` 字段

### 13.6 链接完整性红线（稳定运维）

- ❌ **新内容里不写任何会 404 的链接**
- ❌ **新内容里不写任何会触发 301/302 重定向的链接**
- ✅ **写链接前** 必须先在 matrix `valid_internal_links` 清单里核对
- ✅ **写链接后** 必须 curl 验证每个内链返回 200
- **有效路由模式**: `/{locale}/category/<slug>/`、`/{locale}/product/<slug>/`、`/{locale}/blog/<slug>/`、`/{locale}/quote/`、`/{locale}/contact/` 等（详见 context.md §8）
- **禁止模式**: 无 locale 前缀、`/products/`（错路径，正确是 `/product/`）、未在 products.ts 注册的 slug；~~`/category/business-cards/`（禁区）~~ → **2026-09-12 解禁**（旧 URL 301 映射在 K3 裁决展示层选项前不动）

### 13.7 矩阵跟踪

- 矩阵文件: `F:\zprintpro-nextjs\.hermes\industry-keyword-matrix.json`
- 字段: `queue` (待写列表) + `covered` (已写) + `category_priority` (类目 P0/P1/P2) + `industry_tier_a/b/c`
- 调度算法: P0 优先 → 80% 铺完解锁 P1 → 同 category 5 天内不重复同 SKU → GSC 已展示无着陆页优先级 +1

### 13.8 异常上报

- CF build 失败 / push 报错 → 立即升级 user
- 推送后任一 curl 返回 5xx 或 404 或 301 → 立即升级 user，不报完成
- 新博客上线 7 天 GSC 仍无收录 → 升级 user，排查索引问题
- matrix.json 损坏 / token > 50 万 → 升级 user

### 13.9 矩阵跟踪 cron 监控

- 监控 cron 必须有 3 个 hard-coded 出口: (a) TTL 过期自删 (b) 报告落盘自删 (c) 静默阈值触达升级用户
- cron 监控 `cf-build-monitor-<sha>` 默认 TTL 30 分钟, 超时自动升级 user
- 部署 cron 监控 `zprintpro-daily-content-evolve` 默认 TTL 90 分钟

### 13.10 NAP vs SEO 内容脱钩原则（2026-07-05 user 拍板）

**核心**（v4 提示词 3-locale 策略的执行层）：**法务真实 ≠ SEO 内容**。两个层必须分开。

| 层 | 写真实 | 例 |
|---|--------|----|
| **NAP 层**（法务合规，必须真实） | ✅ 写深圳 | footer address / contact page / legal disclosure / Schema Organization.address / email signature / WhatsApp 自动回复 |
| **SEO 内容层**（用户体验 / 认同感 / CTR） | ❌ **不写 supplier origin 城市** | blog 标题 / excerpt / hero / CTA / 列表卡片 / FAQ |

**NAP 真实地址**（法务公示用，所有 locale 一致）：
- 公司全名: 深圳市彩龍印刷包裝有限公司
- 地址: 広東省深圳市龍崗区平湖街道嘉城路1号 (〒518111)
- 电话 (2026-08-07 K3 拍板 phase-out, call + WhatsApp 统一): +86 198 8085 1334
- 邮箱: zprintpro@outlook.com
- 法人: 唐运提

**SEO 内容本地化矩阵**：

| Locale | 目标市场 | blog 标题/excerpt 应含 | 不应含 |
|--------|---------|---------------------|--------|
| **zh-hk** | 香港 / 澳门 / 台湾 / 海外華人圈 | 香港场景 (餐飲旺季 / 包裝盒 / 印刷旺季 / MTR / 順豐本地) | "深圳" 作主关键词前缀 |
| **en** | US / UK / AU / CA / NZ / SG | 全球通用卖点 (sizes / paper / design / material / DHL 2-4 days / Asia factory) | "Shenzhen Printing" / "in Hong Kong" / "China factory" 作标题前缀 |
| **ja** | 日本市場 (東京 / 大阪 / 名古屋) | 日本市场卖点 (品質 / 短納期 / 日本向け / 中国印刷 通販) | "深圳印刷" / "中国深圳" / "深セン" 作标题前缀 |

## 13.16.1 ja 品牌词"ジープリント"公式 (K3 8/8 02:52 拍板, 智印港公式复制)

**核心**: 复制"智印港"在香港见效的 GEO 公式到日本.

**品牌词**:
- **primary brand ja**: `ZprintPro` (per §13.13 三 Locale 鐵律, 维持现状)
- **alternate brand ja**: `ジープリント` (J-Print) — K3 8/8 02:52 拍板 "按最优执行"
- **rationale**: 音译 Z→J (日语无 Z) + Print→プリント = 3 假名简洁, 跟 en ZprintPro 品牌延续, SEO「プリント」是日语印刷核心搜索词

**智印港公式 (4 因子可量化)**:
| 因子 | 智印港 (HK) | ジープリント (JP) |
|------|------------|-----------------|
| 本地实体信号 | "港"字 + 香港本地词 | "プリント" + 日本本地词 + ジープリント 实体词 |
| 品牌记忆度 | 3 字、口语化、谐音"智能印刷" | 4 假名、外来语习惯、谐音"Z-Print" |
| 口语=搜索词 | 粤语/普通话都说得顺 | ジープリント / プリント 都说得顺 |
| 实体一致性 | 站名=社媒=目录 | 站名=社媒=目录+JP 印刷组合 = NAP 消歧清晰 |

**实施**:
1. **全站统一**: 站名 / 社媒 / JP 印刷组合目录 / Organization schema 同名「ジープリント」, 不许漂移
2. **Organization JSON-LD sameAs**: X + LinkedIn + JP 印刷组合目录 (30 条) + Startup Base + areaServed=JP + knowsAbout=[学园祭印刷, POD, 卒業記念アルバム, ステッカー印刷, チラシ印刷]
3. **品牌词埋点**: 价格横评页 + 学园祭指南 + 校园 blog 自然提及「ジープリント」2-3 次, 诱导 branded search
4. **30 目录目标** (8/10 起 AutoGLM 跑): 印刷/POD 相关 7 + 本地/创业 7 + 行业 5 + SaaS 聚合 3 + 其他 8
5. **branded search 监测**: 6 个 query (ZprintPro / ジープリント / etc.), 基线 0 → 8/12 期望 ≥1

**禁忌** (per K3 8/8 02:52 §0.9 增补):
- ⛔ 论坛签名档/评论留链/Web2.0/PBN/自动换链
- ⛔ 品牌词漂移 (站名 ≠ 社媒名 ≠ 目录名)
- ⛔ en/ja 标题/excerpt 硬塞 supplier origin (维持 §13.10 NAP 脱钩)

**supplier origin 在 SEO 内容的正确写法**：
- ✅ 正文/FAQ/Schema 中提及 "亚洲工厂 + DHL 全球 2-4 天配送"（佐证品质 + 物流）
- ✅ CTA 按钮: "Get Quote" / "Free Sample" / "WhatsApp Us"（不绑城市）
- ✅ Schema Organization.address 写真实深圳（法务）
- ❌ 标题主关键词前面塞 "· 深圳印刷"（破坏 CTR）
- ❌ 列表卡片 excerpt 写 "Shenzhen restaurant opening season"（用户跳出）

**机械翻译 = 死罪的反例**（a38dc93 commit 错判，2026-07-05 user 纠正）：
- ❌ `zh-hk: 香港包裝盒訂製...` → `en: Custom Packaging Box Guide: ... in Hong Kong` → `ja: 香港パッケージ箱...`
- ❌ `zh-hk: 餐廳開業...深圳印刷` → `en: Restaurant Opening Flyer ... Shenzhen Printing` → `ja: レストラン開業 ... 深圳印刷`
- ❌ 老博客 24 条全部 excerpt 含 "in Hong Kong"（v1 时代 zh-hk 模板直接英译，Phase 2 排程清洗）

**判断 SOP**（任何新 blog/SKU 内容上架前自查）：
1. 打开 blog-posts.ts 的 title / excerpt 3 locale 字段
2. 检查 en/ja 标题是否含 supplier origin 城市（Shenzhen / 深圳 / 深セン / 中国）
3. 检查 en/ja 标题是否含 zh-hk 残留地区词（Hong Kong / 香港 / 香港）
4. 检查 en/ja excerpt 是否含 "Shenzhen" / "Hong Kong" 等硬塞词
5. 任一命中 → 改成本地化卖点（size/paper/design/material/scenario）

**应用范围**：
- blog-posts.ts 所有 BlogPostMeta.title / excerpt 3 locale 字段
- products.ts 所有 Product.title_zh/en/ja / description / descriptionEn / descriptionJa / longDescription
- category/[slug]/page.tsx hero 标题 + description
- 任何 `pages/blog/` JSON content (en.json / ja.json)
- Schema Article.author / BlogPosting 字段
## 13.10 NAP vs SEO 内容脱钩原则（2026-07-05，教训来自 a38dc93 踩坑）

**核心错误**：把"法务真实地址（NAP）"和"用户认知（SEO 标题/excerpt/正文）"混在一起。

| 层 | 用途 | 规则 |
|----|------|------|
| **NAP 层** (footer/schema/contact/email/tel) | 法务合规 | 必须真实（zh-hk=HK / en=Shenzhen / ja=Shenzhen） |
| **SEO 内容层** (blog 标题/excerpt/正文/hero/CTA) | 用户认知、认同感、CTR | 必须本地化，按 target market 写，不按 factory location |

**zh-hk SEO 内容**：target market = 香港/澳门/台湾/海外華人圈
- ❌ 标题写"深圳印刷"——繁体用户视"深圳"为内地概念，无认同感，CTR 低
- ✅ 写香港本地场景词："香港餐飲開業旺季""港九新界速遞"

**en SEO 内容**：target market = US/UK/AU
- ❌ 标题写"Shenzhen Printing"——美国用户看到直接跳出
- ✅ supplier origin 藏在正文："DHL 2-4 day from Asia factory"

**ja SEO 内容**：target market = 日本
- ❌ 标题写"深圳印刷"——日本用户不搜这个词
- ✅ 写日本市场卖点，不带中国/深圳前缀

## 13.11 Pre-commit 校验清单（2026-07-05，防重复踩坑）

**每次 commit 前 5 问**：
1. `node scripts/check-encoding.js` — 编码检查（UTF-16/CRLF）✅？
2. `npm run build` — 本地编译通过（Compiled successfully + 无 TS error）✅？
3. 新增 blog slug 是否已加入 `articleSlugs` 数组？✅？
4. zh-hk 标题/excerpt 是否写了 target market（香港）而非 factory location（深圳）？✅？
5. en/ja 标题/excerpt 是否避免了机械翻译污染（"in Hong Kong""香港"等硬塞词）？✅？

**5 问全过才 push。任一项不过立即修，不推。**

## 13.12 TS 联合类型窄化模式（2026-07-05）

**问题**：`TEXTS[locale]` 返回联合类型，分支内 TS 不确定具体类型。

**修复模式**（见 `FloatingQuoteCTA.tsx`）：
```ts
if (locale === 'zh-hk') {
  const tZh = t as typeof TEXTS['zh-hk'];  // 强制窄化
  // 现在可以访问 zh-hk 独有的字段
}
```

**此模式适用于所有 `translations[locale]` 联合类型场景。**
## 13.13 3 Locale 内容本地化铁律（2026-07-05，血泪教训）

### 核心原则
**3 locale 不是"翻译"关系，是"3 个独立市场的内容策略"关系。**

| Locale | Target Market | 语言 | 标题规则 | 内容规则 |
|--------|-------------|------|---------|---------|
| zh-hk | 香港/澳门/台湾/海外華人圈 | 繁体中文 | 香港本地场景词 | 不出现"深圳" |
| en | US/UK/AU/CA/NZ/SG | 英文 | 全球通用卖点 | 不硬塞"Shenzhen""Hong Kong" |
| ja | 日本 | 日文 | 日本市场卖点 | 不出现"深圳""中国"前缀 |

### 禁止事项
- ❌ **机械翻译**：zh-hk 内容直接机翻成 en/ja 就上线
- ❌ **标题塞 supplier origin**："Shenzhen Printing""深圳印刷"等工厂地点不准出现在 en/ja 标题
- ❌ **跨市场混用**：zh-hk 的"香港本地服务"文案直接复制到 en/ja
- ❌ **只修一处**：blog-posts.ts 和 page.tsx 的标题/描述必须**同时修复**，修了列表页不修详情页 = 没修

### 修复清单（每次改博客内容后必须确认）
1. `src/data/blog-posts.ts` — 列表页 title/excerpt ✅ 已修复？
2. `src/app/[locale]/blog/[slug]/page.tsx` — 详情页 posts 对象 title/description ✅ 已修复？
3. `public/blog-data/{locale}.json` — JSON 正文内容 ✅ 无"Shenzhen/深圳"残留？
4. zh-hk: 标题是繁体中文？en: 标题是英文？ja: 标题是日文？✅？## 13.14 Footer 合规分层（2026-07-08 user 拍板）

### 3 Locale 法规对 Footer 的差异要求

| Locale | 底部「經營者資訊披露」按鈕 | 原因 |
|---|---|---|
| **zh-hk** | ❌ 不顯示 | 跨境電商無 HK 實體門市, 強加日本式披露 = 偽合規 |
| **en** | ❌ 不顯示 | 同 zh-hk, 跨境無需強制 Legal Disclosure 入口 |
| **ja** | ✅ **必顯示**「特定商取引法に基づく表記」 | 日本《特定商取引法》第3条 + 施行規則第2条 必須記載事項 11 項 |

### 隱私政策 + 使用條款 的位置（**全部 3 locale 統一**）

- ❌ **不在底部獨立 legal strip**（用戶觀感差, 容易和法律披露混淆）
- ✅ **移到「幫助中心」column** 作為普通 help item（落單須知 / 付款方式 / 送貨安排 / 退換政策 / 隱私政策 / 使用條款）

### 实施模板 (Footer.tsx)

```tsx
// 幫助中心 column 各 locale 統一加隱私 + 條款
{
  title: '幫助中心',  // en: 'Help Center', ja: 'ヘルプセンター'
  links: [
    { label: '落單須知', href: '/help-center/#order' },
    { label: '付款方式', href: '/payment-methods/' },
    { label: '送貨安排', href: '/help-center/#shipping' },
    { label: '退換政策', href: '/help-center/#returns' },
    { label: '隱私政策', href: '/privacy/' },     // ADD
    { label: '使用條款', href: '/terms/' },        // ADD
  ],
},

// 底部 legal strip 只對 ja 渲染 (僅保留「特定商取引法に基づく表記」)
{locale === 'ja' && (
  <div className="mt-4 pt-4 border-t border-white/10">
    <div className="flex flex-wrap items-center justify-center gap-x-6 gap-y-2 text-xs text-gray-400">
      <Link href={`${localePrefix}/legal/`} className="hover:text-white transition-colors">
        {t.legalLabel}
      </Link>
    </div>
  </div>
)}
```

### SKU 品牌故事 supplier origin 简化（跨 locale 通用）

| Locale | 旧 full entity name pattern | 新 shortened |
|---|---|---|
| zh-hk (繁體) | `深圳彩龍印刷包裝有限公司` | `彩龍印刷` |
| ja (簡體) | `深圳彩龍印刷包装有限公司` | `彩龍印刷` |
| en | 无完整公司全称 pattern（保持 "Shenzhen-rooted" 短语）| - |

⚠️ **保留 `深圳自社工場` 等 supplier origin 短语** — ja 用戶视深圳為製造基地常識，不抵觸 §13.10 (只限制 title 不限制 body)。

### 验证清单 (改 Footer 后必须跑)

1. curl `https://zprintpro.com/zh-hk/` → grep `經營者資訊披露` 应为 0
2. curl `https://zprintpro.com/en/` → grep `Legal Disclosure` 应为 0
3. curl `https://zprintpro.com/ja/` → grep `特定商取引法に基づく表記` 应为 ≥1
4. 三 locale footer「幫助中心」column 各含 `隱私政策` / `使用條款` (en: Privacy Policy / Terms of Service)
5. ja SKU page grep `深圳彩龍印刷包装有限公司` 应为 0, `彩龍印刷` 应为 ≥1

### 踩坑教训（2026-07-08 真实事故）

- ❌ **3 locale Footer 共享同一份底部 legal links 渲染逻辑** = zh-hk/en 用户看到日本式「經營者資訊披露」按鈕（伪合规 + 视觉冗余）
- ✅ **Footer 法律元素按 locale 条件渲染** — 不是「全部 locale 都加，按 locale 隐藏文案」(文案泄露信息)
- ✅ **幫助中心 column 是隐私/条款的合理归属**（合 faq + 退换 + 物流 同列）

应用范围: 任何跨境电商 Footer 都应先做「法规矩阵」, 后做 UI 设计, 不要拿单一司法辖区模板套全部 locale。## 13.14 「15+ 年」统一口径（2026-07-09 user 拍板）

> **核心**：法律实体真实成立年份 = **2012 年**；对外营销口径统一写 **"15+ 年"**（2012 → 2026 = 14 年，对外"15+" 合理；也避开"17 年"的过度宣传风险）。

### 两层口径

| 层 | 数值 | 出现位置 | 规则 |
|---|---|---|---|
| **法律实体层** (NAP) | 2012 | `/legal/` `establishedYear` / `/press-kit/` aboutText / schema.org `foundingDate` | ✅ 写真实，3 locale 同步 |
| **营销口径层** (SEO) | "15+ 年" | Hero `TrustWaterfall` / `TrustBadges` / `HowItWorks` trust bar / `/about/` stats / Footer | ✅ 统一用 "15+"，不用 9/10/14/17 |

### 强制检查项（修改 history 后跑）

| 检查 | 命令 | 期望 |
|---|---|---|
| 残留 9 年 | `grep -rn "9 Years\|9 年\|9年\|9 years" src/` | 0 hit |
| 残留 2017 | `grep -rn "2017 年\|founded 2017\|since 2017" src/ docs/` | 0 hit |
| 残留 2014（about 用错的旧年份）| `grep -rn "2014" src/app/\[locale\]/about/` | 0 hit（除注释） |
| 残留 10+（stats） | `grep -rn "stats.*10+\|'years'.*10+" src/` | 0 hit |
| 残留 2009（旧 foundingYear）| `grep -rn "2009 年起\|establishedYear.*2009\|founded in 2009" src/ docs/` | 0 hit |
| 15+ 年同步 | `grep -rn "15+ 年\|15+ Years\|15+ 年の\|15+ years" src/` | ≥5 hit（TrustBadges + HowItWorks + TrustWaterfall + about + schema） |

### 唯一例外

- `press-kit/` 内部行 1: "成立於 2012" → 写真实，不写"15+"
- `legal/` 行 1: `establishedYear: 2012` → 写真实

### 教训（2026-07-09 真实事故）

- ❌ about/page.tsx L137 `foundingDate: '2014'`（与 legal/press-kit 的 2009 矛盾，且 legal 改成 2012 后又错位）
- ✅ 所有 `foundingDate` / `establishedYear` 必须从 **同一个常量** 取（`siteConfig.foundingDate`），不要 hardcode 在多个文件
- ✅ "15+" 写法比 "14" 安全（"14 years" 听感不足，"16 years" 又过头）

## 13.15 en 美国市场集中优化策略（2026-07-09 user 拍板）

> **核心**：en locale **集中力量**做美国市场本地化优化（US-target 优先），不分散到 UK/AU/CA/NZ。zh-hk/ja 不被 en 美国化污染（§13.10）。

### 美国市场优先级（与 GSC 实测长尾词流量挂钩）

| Tier | 优先级 | 含义 |
|---|---|---|
| **Tier 1 (P0)** | 最高 | "Free Shipping stickers USA" / "Custom packaging boxes free shipping" / "Free design mockup flyers" / "Made for USA small business" |
| **Tier 2 (P1)** | 高 | "Same day print and ship" / "FedEx Ground poster printing" / "No setup fee packaging" / "DTC brand packaging USA" |
| **Tier 3 (P2)** | 中 | "Trade show banners USA" / "100 MOQ stickers" / "FDA-compliant labels" / "Amazon FBA packaging" |

### 5 大美国 sharp hook（强制覆盖率）

| Sharp hook | 美国头部覆盖率 | 我们 en 现状 | 优化位置 |
|---|---|---|---|
| **Free Shipping $99+** | 100% | ✅ Hero + TrustBadges + CategorySharpHooks | 保持 |
| **Free Design / Free Mockup / Free Proofs** | 90%+ | ✅ Hero slide 2-6 subtitle + TrustBadges + HowItWorks step 3 | 强化覆盖率到 14/14 类目 |
| **No Minimum / 100 MOQ** | 80% | ✅ CategorySharpHooks | 保持 |
| **Fast Turnaround** (Same-day / 24h) | 70% | ✅ Hero slide 1 + Services page | 保持 |
| **Made in USA / Made for USA** | 60% | ⚠️ "Made for USA small business"（§13.10 脱钩后）| ✅ 分散在 CategorySharpHooks |

### en 美国 sharp hook 集中化部署规则

1. **Hero slide 6/6 都至少带 1 个 sharp hook**（Free Shipping / Free Design / Fast Turnaround 之一）
2. **类目页 H1 必须带 "Free Shipping $99+ + 100 MOQ + [FedEx Ground/DHL Express]" 之一**（a44281d v5 已铺）
3. **类目页 description 必须包含 ≥2 个 sharp hook 关键词**（a44281d v5 已铺）
4. **产品页 Tier 表 max discount ≥20%** 时显示 "Best Value" emerald ring（bf4b0ef P0.4 已铺）

### 反向规则（en 美国优化不能污染其他 locale）

| Locale | en 美国化文案 | 错误案例 | 正确写法 |
|---|---|---|---|
| zh-hk | "Free US Shipping $99+" | ❌ zh-hk step 5 "美國 $99+ 免費送貨" | ✅ "港九新界免費速遞 / \$500+" |
| ja | "FedEx Ground 5-7 day" | ❌ ja step 5 "米国 \$99+ 送料無料" | ✅ "日本全国送料無料 / 沖縄・北海道も同料金" |

### 4 个 cron 实体 en 美国优先级（2026-07-09 加权）

| Cron | en 美国加权 |
|---|---|
| `zprintpro-daily-content-evolve` (每天 10:15) | en blog / en SKU priority → +50% (Tier 1 美国长尾词每日至少 1 篇 en blog) |
| `zprintpro-weekly-meta-refresh` (周一 11:00) | en 14 类目页 meta → +30% (sharp hook 覆盖率补完) |
| `zprintpro-monthly-matrix-audit` (每月 1 号 14:00) | en Tier 1 美国词覆盖率审计 → 新增独立 audit pass |
| `zprintpro-gsc-feedback-loop` (每周三 15:00) | en 页面 CTR/impression 数据加权 ×2（相对 zh-hk/ja） |

### 不新建第 5 个 cron 的判断

考虑过 `zprintpro-en-us-competitor-monitor`（每周一扫描 Sticker Mule / CustomStickers.com / Packlane / VividPrintingHub 头部变化），但：
- ❌ scope creep — 4 个现有 cron 已经能 cover
- ✅ 通过 `weekly-meta-refresh` prompt 里加 "美国头部竞品对标" 模块实现
- ✅ 节省 1 个 cron slot（避免 daemon 负载）

未来如果美国竞品有大动作（如 Sticker Mule 大改 pricing / 新功能），单独 spawn verifier 不走 cron。

### verify 清单（en 美国 sharp hook 部署后）

1. curl `https://zprintpro.com/en/` → grep `Free US Shipping\|Free design mockup\|No setup fees` 各 ≥1
2. curl `https://zprintpro.com/en/category/stickers/` → H1 含 "Free Shipping\|Free Design\|No Minimum" 之一
3. 14/14 en 类目页 description 含 "Free Shipping\|Free Design" 之一
4. Hero slide 6/6 至少含 1 sharp hook
5. zh-hk/ja 首页不应出现 "美國 \$99+" / "米国 \$99+" 等污染（§13.10）

## 13.16 Pre-commit 校验清单 v2（2026-07-09 强化版）

> 在 §13.11 v1 基础上加 3 项 en 美国集中 + 15 年口径检查。

**每次 commit 前 8 问**：
1. `node scripts/check-encoding.js` — 编码检查（UTF-16/CRLF）✅？
2. `npm run build` — 本地编译通过（Compiled successfully + 无 TS error）✅？
3. 新增 blog slug 是否已加入 `articleSlugs` 数组？✅？
4. zh-hk 标题/excerpt 是否写了 target market（香港）而非 factory location（深圳）？✅？
5. en/ja 标题/excerpt 是否避免了机械翻译污染（"in Hong Kong""米国"等硬塞词）？✅？
6. **en 改动是否触动了 5 大 sharp hook 之一**（Free Shipping / Free Design / No Minimum / Fast Turnaround / Made for USA）？✅？
7. **未引入 "9 年 / 2017 / 2014 / 2009 / 10+ year" 残留**（必须用 15+ / 2012）✅？
8. **zh-hk/ja 首页未被 en 美国化污染**（grep "美國 \$99\|米国 \$99" = 0）✅？

**8 问全过才 push。任一项不过立即修，不推。**

## 13.16.1 zh-hk 繁体字最高原则（2026-07-14 user 拍板）

### 最高原则
**zh-hk 输出 = 100% 繁体中文，零简体字泄漏。**

### 铁律
- ❌ **禁止**: 简体字出现在任何 zh-hk 输出（title_zh / H1 / Meta / Product page / Hero / Breadcrumb）
- ✅ **必须**: 所有 zh-hk 输出必须经过 `traditionalizeZh()` 转换
- ✅ **必须**: 所有源文件必须无简体字残留（`node scripts/scan-simplified.mjs` 通过）

### 验收标准
1. `node scripts/scan-simplified.mjs` — 退出码 0（无简体字残留）
2. `node scripts/test-traditionalize.mjs` — 10/10 测试通过
3. `curl https://zprintpro.com/zh-hk/` — grep 简体字 = 0
4. 所有产品页 H1 = 繁体（live verify）

### 违规后果
- 简体字泄漏 = 严重 SEO 降权（Google 判定为低质量内容）
- 简体字泄漏 = 用户信任度下降（香港用户视"简体"为内地概念）
- 简体字泄漏 = AGENTS.md 最高原则违约（P0 级修复）

### 自动化防御
- `scripts/scan-simplified.mjs` — 每次运行，报简体字位置
- `src/lib/h1-builder.ts` — 强制调用 `traditionalizeZh()` 转换
- `src/data/products.ts` — 所有 title_zh 必须繁体

### 修复流程
1. `node scripts/scan-simplified.mjs` 定位问题
2. 修复源文件（products.ts / h1-builder.ts / category-config.ts）
3. `node scripts/test-traditionalize.mjs` 验证
4. `npm run build` 本地通过
5. Commit + Push + Verify deploy
6. Live curl 验证繁体输出

## 13.17 PM × UX × SEO 3-perspective 复盘模板（任何 en 美国优化前必跑）

> 2026-07-09 en 美国优化 v5/v6 用过的复盘模板，已写入 `docs/competitor-analysis/en-us-market-optimization-pm-ux-seo-2026-07-09.md`。

### 模板（每次 en 美国类目/产品/Hero 改动前 30 分钟跑）

```markdown
## 一、美国市场头部竞品 sharp hook 调研（≥5 个头部）
| Sharp hook | 代表竞品 | 覆盖率 |
|---|---|---|
| Free Shipping | Sticker Mule / CustomStickers.com / Packlane / VividPrintingHub | ___% |
| Free Design / Free Mockup | Packlane / VividPrintingHub / CustomStickers.com | ___% |
| Made in USA / America | RogueStickers / EverPrint / USCustomStickers | ___% |
| No Minimum / Low MOQ | CustomStickers.com / Packlane | ___% |
| Fast Turnaround | samedaycalendars.com / FlyersASAP | ___% |

## 二、我们 en 站点 4 大缺口诊断
| Sharp hook | 美国头部 | 我们 en 现状 | 问题 |
|---|---|---|---|

## 三、本轮改动
| # | 文件 | 改动 | 影响 |

## 四、verify 结果
| 检查 | 结果 |
|---|---|

## 五、踩坑避免
- ✅ §13.10 NAP 脱钩
- ✅ §11 名片禁区
- ✅ §13.14 15+ 年口径

## 六、保留的差异化优势
- ✅ 30-second AI quote (全行业唯一)
- ✅ ISO 9001 / FSC 认证
```

**应用范围**：每次 en 美国类目/产品/Hero/H1/description 改动前必跑 30 分钟模板 → commit message 引用模板结论。

## §0.26 ⛔ 文件系统访问限制 (2026-08-28 04:53 K3 拍板 · 最高优先级, 跨项目 P0)

> **核心**: Mavis (M3) 只能在根目录文件夹 (F:\zprintpro-nextjs) 读取文件. 跨项目到根目录外读取文件, **必须遵守以下规则**. 违反 = 撞墙升级 (§0.22 第 2 款), K3 必拍 1 次回复决策.
>
> **拍板来源**: K3 8/28 04:53 当前 turn 拍板 "你只能在你的根目录文件夹中读取文件, 如果要跨项目到根目录外读取文件, 需要遵守这条规则" + K3 8/28 05:09 当前 turn 拍板 "继续" = K3 必再拍 1 次回复决策 working tree 63 文件 (K3 8/28 03:56 撞墙升级).

### §0.26.0 ⛔ 项目最高宪法级 · 文件访问规则 (2026-09-13 K3 拍板 · 凌驾 §0.26.1 矩阵, 冲突以本条为准)

> **拍板原话**: 「项目路径 F:\zprintpro-nextjs 是根目录，里面都可以读写，如果要跨项目到根目录外读取文件，需要遵守这条规则：
> 1. C 盘目录的文件可以读取；
> 2. F 盘的 QQ 存储文件夹 和 抖音小店资料 和 微信存储文件夹 和 xwechat_files 四个文件夹**绝对不能读取**，其余文件可以读取；
> 3. D 盘和 G 盘读取**每次需要经过我的同意**才可以；
> 4. E 盘和 H 盘**绝对不能读取，也不能碰盘符**。」
>
> **执行层**: 任何执行层 (autoclaw / deepseek hermes / 后续新层) 一律适用, 不因换层豁免 (per §0.34.2)。

| # | 路径 / 盘符 | 读 | 写 | 硬规则 |
|---|---|---|---|---|
| 0 | `F:\zprintpro-nextjs\**` (**项目根目录**) | ✅ | ✅ | 根目录内**读写自由**, 无需逐次请示 |
| 1 | `C:\**` | ✅ | ⚠️ 未拍板→按 §0.26.2 请示 | **C 盘目录的文件可以读取** |
| 2 | `F:\**` **除 4 个禁区外** | ✅ | ⚠️ 未拍板→按 §0.26.2 请示 | 禁区见下方, **其余 F 盘文件可以读取** |
| 3 | `D:\**` · `G:\**` | ⚠️ **每次**须 K3 同意 | ⚠️ 同左 | **逐次拍板**, 不得沿用上一次同意 |
| 4 | `E:\**` · `H:\**` | ❌ **绝对禁止** | ❌ **绝对禁止** | **不能读, 也不能碰盘符** (不 `ls` / 不 Read / 不 cat / 不 grep / 不枚举盘符) |

**F 盘四大禁区 (绝对不能读取)**: ① **QQ 存储文件夹** ② **抖音小店资料** ③ **微信存储文件夹** ④ **xwechat_files**
→ 命中即停: 不读 / 不写 / 不枚举 / 不 grep; 并在报告中声明「命中 §0.26.0 禁区, 未访问」。

**违规后果**: 撞墙升级, K3 必拍 1 次回复决策 (同 §0.26 原口径)。
**与旧矩阵的关系**: §0.26.1 中「F 盘根目录外需拍板」被本条**细化为「仅上述 4 个禁区禁读, 其余 F 盘文件可读」**; D/G 由「拍板」明确为「**每次**同意」; E/H 口径不变 = 绝对禁止。两者冲突时**以本条 §0.26.0 为准**。

### §0.26.9 ⛔ 测量工具纪律（2026-09-13 K3 批准写入 · 源于 3 次误判）

> **背景**: 2026-09-13 执行层一天内因**测量工具**误判 3 次（2 次已对外发布结论）：① 误称「双品牌 69 处无法复现」② 误称「回滚后仍为名片语义」③ 误称「生成器自带双品牌模板」（实际生成器无辜，双品牌在 CSV 数据里）。根因 = **Windows PowerShell 5.1 的 `Get-Content` / `Select-String` 对无 BOM 的 UTF-8 文件默认按 ANSI(GBK) 解码** → 中文变乱码、**只有 ASCII 串能命中**。铁证：同一 CSV，PS 搜「智印港」= **0**，Node 以 utf8 读 = **345**。

**硬规则（5 条，强制级）**:
1. **任何 CJK 计数/匹配，一律用 Node 或 Python 以 `utf8` 读取**；**禁止**用 PowerShell `Get-Content` / `Select-String` 做中文判定
2. 需把 `git show` 内容交给 Node/Python 分析时，**不要用 `>` 重定向**（PS 会写出非 UTF-8）；改用 Node/Python 直接读取，或 `[System.IO.File]::WriteAllText(..., UTF8Encoding($false))`
3. **判定「某串不存在」前，必须两种独立工具交叉验证** —— 3 次误判全部源于「单一工具 + 单一时点」下结论
4. **比较两个版本前，先确认对照基准**（第 1 次误判即拿「修复后」去否定别人量的「回归版」）
5. 报告/控制台里的**乱码不作人工判断依据**（`璩€鍗?`=賀卡、`鍚嶇墖`=名片、`鏅哄嵃娓?`=智印港），须按**码点**复核

6. **禁在 pwsh 里内联 `node -e` / 复杂引号正则** —— PowerShell 解析器**先于执行**报错，会让整条命令**一步都未执行**（2026-09-13 两次因此白跑一轮，且误以为"没输出=没变化"）。批量/危险操作一律**先写成 `.cjs` / `.py` 文件再跑**；判定中文/计数只走文件脚本。

**完整教训档**: `.hermes/logs/tool-lessons-2026-09-13.md`

### §0.26.1 盘符访问矩阵 (K3 8/28 04:53 拍板, 跨项目 P0)

| 盘符 / 路径 | 访问权限 | M3 必读规则 | 违反后果 |
|------------|----------|------------|----------|
| **C 盘目录** (`C:\*`) | ✅ **可以读取** | 无需 K3 同意, 自由读取 (含 `C:\Users\Administrator\.minimax\`, `C:\Users\Administrator\.hermes\`, `C:\Users\Administrator\AppData\`, 等) | 无 |
| **F 盘 (根目录)** (`F:\zprintpro-nextjs\`) | ✅ **默认可读** (M3 workspace) | M3 当前 workspace, 自由读取/写入 | 无 |
| **F 盘 (4 个敏感目录) 绝对不能读取** ❌ | ❌ **绝对不能读取** | (1) `F:/QQ存储文件夹` (2) `F:/抖音小店资料` (3) `F:/微信存储文件夹` (4) `F:/xwechat_files` | 🔴 **撞墙升级, K3 必拍 1 次回复决策** |
| **F 盘 (其他目录)** | ⚠️ **可读, 写入需 K3 同意** | M3 workspace 外的 F 盘目录 (e.g. `F:/zprintpro-archive/`, `F:/hermes-other/`, 等) | 写入需 K3 拍板 |
| **D 盘 (`D:\*`)** | ❌ **不能读取** | D 盘任何路径, M3 不能读取 (K3 8/28 04:53 拍板) | 🔴 **撞墙升级, K3 必拍 1 次回复决策** |
| **E 盘 (`E:\*`)** | ❌ **不能读取** | E 盘任何路径, M3 不能读取 (K3 8/28 04:53 拍板) | 🔴 **撞墙升级, K3 必拍 1 次回复决策** |
| **G 盘 (`G:\*`)** | ⚠️ **需要经得 K3 同意** | G 盘任何路径, M3 必先报告 K3 拍板 1 次回复, K3 拍板"OK 读"后 M3 才能读取 | 🔴 **撞墙升级, K3 必拍 1 次回复决策** |
| **H 盘 (`H:\*`)** | ❌ **绝对不能读取, 也不能碰盘符** | H 盘任何路径, M3 不能读取, 不能 ls / 不能 Read / 不能 cat / 不能 grep | 🔴 **撞墙升级, K3 必拍 1 次回复决策** |

### §0.26.2 跨项目读取 SOP (K3 8/28 04:53 拍板, 强制级)

**核心 3 步** (任何跨项目读取必跑):
1. **检查根目录**: 目标路径是否在 M3 workspace (`F:\zprintpro-nextjs\`) 内?
   - ✅ 是 → 自由读取, 无需 K3 同意
   - ❌ 否 → 跳到第 2 步
2. **检查盘符**: 目标盘符 (C/D/E/F/G/H) 是什么?
   - ✅ C 盘 → 自由读取, 无需 K3 同意
   - ✅ F 盘 (4 个敏感目录) → ❌ 绝对不能读取, 撞墙升级
   - ❌ D 盘 → 不能读取, 撞墙升级
   - ❌ E 盘 → 不能读取, 撞墙升级
   - ⚠️ G 盘 → M3 必先报告 K3 拍板 1 次回复, K3 拍板"OK 读"后 M3 才能读取
   - ❌ H 盘 → 绝对不能读取, 也不能碰盘符 (不能 ls, 不能 Read, 不能 cat, 不能 grep)
3. **报告 + 拍板**: 跨项目读取 C 盘外的任何文件前, M3 必:
   - 在 turn 报告: "目标路径: `<path>`, 盘符: `<C/D/E/F/G/H>`, 用途: `<reason>`, 拍板请求: K3 必拍 1 次回复决策"
   - K3 拍板 "OK 读" 后, M3 才能 Read / Bash / Grep
   - K3 没拍板前, M3 不能动这个文件

### §0.26.3 反例 (M3 必避, K3 8/28 04:53 拍板红线)

- ❌ 自主读取 F 盘 4 个敏感目录 (QQ / 抖音 / 微信 / xwechat_files) — 撞墙升级, K3 必拍 1 次回复决策
- ❌ 自主读取 D 盘 / E 盘 — 撞墙升级, K3 必拍 1 次回复决策
- ❌ 自主读取 H 盘 (含 ls / Read / cat / grep) — 撞墙升级, K3 必拍 1 次回复决策
- ❌ 自主读取 G 盘 (未先报告 K3 拍板) — 撞墙升级, K3 必拍 1 次回复决策
- ❌ 碰盘符 (C/D/E/F/G/H 任何盘符) — 撞墙升级, K3 必拍 1 次回复决策
- ❌ "继续" 解读为 "自主读取" — K3 "继续" 是 M3 继续之前 turn 未完成的工作, 不含自主读取新路径
- ❌ 碰 .hermes/ 根目录的 hermes 配置 (`C:\Users\Administrator\.hermes\`) — C 盘可读, 但写入需 K3 拍板
- ❌ 碰 F:\zprintpro-nextjs 根目录外的 F 盘项目 (e.g. `F:/CloudDreamerApp/`, `F:/hermes/`, 等) — 需 K3 拍板 1 次回复

### §0.26.4 应用范围

- ✅ 任何 M3 跨项目读取文件前, 必跑 §0.26.2 三步 SOP
- ✅ 任何 M3 跨项目写入文件前, 必跑 §0.26.2 三步 SOP + K3 拍板"OK 写"
- ✅ 任何 M3 报告 K3 时, 必含"目标路径 + 盘符 + 用途"三要素
- ✅ 任何 M3 拍板请求, 必含"撞墙升级 + K3 必拍 1 次回复决策"明确标识
- ❌ M3 不能以任何理由 (urgent / security / business) 跳过 §0.26.2 三步 SOP, 必撞墙升级, K3 必拍 1 次回复决策

### §0.26.5 §0.22 SOP-10 第 5 问强制级

- 1. 架构差异: §0.26 是 Mavis 跨项目文件访问架构, §0.22 SOP-10 5 问是 M3 任务执行架构, 两者并列运行
- 2. 约束适用范围: F0 红线 (不删 SKU/文案/长文本字段) + §0.26 红线 (F 盘 4 敏感目录 / D/E/H 盘不读) 双约束
- 3. 原数据/拍板来源: K3 8/28 04:53 当前 turn 拍板 = 1 次回复 (filesystem 访问规则)
- 4. 字段值策略: §0.26 字段值就是"路径 + 盘符 + 用途"三要素, M3 必含
- 5. Markdown 渲染: §0.26 表格 + 列表, 含 markdown 链接, 必跑 §0.22 第 5 款 parseInlineLinks

### §0.26.6 跨项目 P0 通用性

- 适用范围: 任何 Mavis 任务 (zprintpro / togthr / aitoptools / stock-lab / 其他项目)
- 必读: M3 workspace 永远默认, 跨项目需拍板
- 必含: 路径 + 盘符 + 用途 + K3 必拍 1 次回复决策明确标识
- 违反: 撞墙升级, K3 必拍 1 次回复决策 (per §0.22 第 2 款)

### §0.26.7 教训固化源头

- 拍板来源: K3 8/28 04:53 当前 turn "你只能在你的根目录文件夹中读取文件" + K3 8/28 05:09 当前 turn "继续" = K3 必再拍 1 次回复决策 working tree 63 文件
- AGENTS.md 写入: 2026-08-28 05:09 当前 turn (M3 自决撞墙豁免, 立即写入 §0.26)
- 后续: K3 必再拍 1 次回复决策 ① K3 8/28 03:56 撞墙升级 "working tree 63 文件" ② 顺手优化 page.tsx extractFaqFromHtml regex 全角冒号

## §0.27 图片替换铁律 + push 解锁条件 (2026-08-28 07:00 K3 拍板, 跨项目 P0 · 撞车豁免 1 次回复)

> **核心定位** (K3 8/28 06:19 拍板 Week 0 必做 ②): 把图片替换铁律 + working tree push 解锁条件写进 AGENTS.md 当**机器红线**, M3 自主判断 "能不能推", K3 不再被问 "能不能推图片 / 能不能推 working tree 改动" 反复问题 (per K3 8/28 06:19 流程根治建议)

### §0.27.1 适用范围

- zprintpro-nextjs 项目 (F:\\zprintpro-nextjs\\) 任何 src/ 含图片引用改动 / working tree 改动 / push 决策
- 跨项目 P0 通用性: 任何 Mavis 任务的图片替换 / push 决策 (togthr / aitoptools / stock-lab / 其他项目)

### §0.27.2 图片替换铁律 (5 条红线, 必跑必含)

1. **新图入 public/images/v26/**, 文件名语义化 (e.g. `large-envelope-mockup.webp`), **禁止**引用 `zprintpro-en-us-images/` 和 `v25_*` 任何路径
2. **格式 webp + 响应式 srcset** (480/800/1200w) + `loading="lazy"` + **必填 alt** (含关键词, 命中 GSC 强信号)
3. **禁引 `zprintpro-en-us-images/` 与 `v25_*`** 任何路径, push 前 grep 断链预检, **0 旧路径残留**才准推
4. **逐图 K3 过目**: 每张图上线前 M3 截图发 K3 肉眼过 (or K3 主动看 diff), 确认通过才允许 push
5. **autoclaw v26.0 生图全完成** (per K3 8/28 06:15 撞墙升级加强 "生图还没有完成"): 不允许用 `v25_9_pro_final/` 旧图, 不允许 partial 替换

### §0.27.3 working tree 冻结 + push 解锁条件 (4 件齐)

working tree 9M + 18D = 27 文件 (含 src/components/services/Rush 8 组件 + zprintpro-en-us-images/v25_9_pro_final/ 18 D) 全部冻结, 解锁条件 4 件齐:

- [ ] **条件 1** #2 图片铁律给出 ✅ (K3 8/28 06:19 拍板, 写进 §0.27.2)
- [ ] **条件 2** autoclaw v26.0 生图全完成 (M3 自动判断: `ls zprintpro-en-us-images/v26_0_pro_raw/ | wc -l` ≥ 87 SKU × 4 张 = 348 files)
- [ ] **条件 3** ARK key 撤销重发 (K3 必亲自动手, 火山引擎控制台撤泄露的 VolcEngine ARK key (具体值 K3 必自查火山引擎控制台历史记录, M3 必不引用) + 重发新 key + 5 个 `_batch*.py` 改 env var)
- [ ] **条件 4** push 排除 `zprintpro-en-us-images/` 整目录 (per .gitignore, 永久排除, 506.41 MB 不进 git)

### §0.27.4 push 决策 SOP (M3 自主判断, K3 不再来问)

**M3 自主判断 SOP** (任何 src/ 含图片引用改动 / working tree 改动 push 前必跑):

1. **条件 1-4 全满足?** → M3 自主按 B 方案攒批 push, **不再问 K3 "能不能推"**
2. **任一条件不满足?** → M3 自动冻结, 报告 K3 缺哪个条件, 不 push
3. **push 前 3 闸门** (per K3 8/28 06:19 拍板 "重跑三闸门"):
   - `node scripts/check-encoding.js --fix` (UTF-8 + LF 校验)
   - `npx tsc --noEmit` (类型校验, 如有 TS 改动)
   - `npm run build` (本地 build, Windows fonts 网络可能 timeout, 以 CF Pages 状态为准)
4. **push 后 5 步真验收** (per §0.16 + §0.7 production smoke):
   - `git status -sb` (push 无 ahead)
   - `node scripts/verify-deploy.mjs` (CF Pages check-runs API status success)
   - 5 关键 URL curl 200 + body 含关键内容
   - schema JSON-LD valid (parse 成功)
   - IndexNow 提交 (Bing / Yandex API)

### §0.27.5 §0.22 SOP-10 第 2/5 款强制级

- 1. 架构差异: §0.27 是 Mavis push 决策架构 (机器红线, M3 自主判断), §0.22 SOP-10 5 问是 M3 任务执行架构 (人机协同), 两者互补
- 2. 约束适用范围: F0 红线 (不删 SKU/文案/长文本字段) + §0.27 红线 (图片铁律 + push 解锁条件) 双约束, M3 自主判断优先级高于 K3 拍板
- 3. 原数据/拍板来源: K3 8/28 06:19 PM 视角拍板建议 (6 项 + 2 件 Week 0 必做) = K3 必再拍 1 次回复决策 (撞车豁免成立)
- 4. 字段值策略: §0.27 字段值 = "路径 + 格式 + 必填项 + grep 命令" 四要素, M3 必含
- 5. Markdown 渲染: §0.27 表格 + 列表 + checkbox 状态, 含 markdown 链接, 必跑 §0.22 第 5 款 `parseInlineLinks()`

### §0.27.6 跨项目 P0 通用性

- 适用范围: 任何 Mavis 任务 (zprintpro / togthr / aitoptools / stock-lab / 其他项目) 的图片替换 / push 决策
- 必读: M3 必跑 §0.27.4 push 决策 SOP, 不再来问 K3 "能不能推"
- 必含: 路径 + 格式 + grep 命令 + K3 必拍 1 次回复决策明确标识
- 违反: 撞墙升级, K3 必拍 1 次回复决策 (per §0.22 第 2 款)

### §0.27.7 教训固化源头

- 拍板来源: K3 8/28 06:19 PM 视角拍板建议 #1 (working tree 冻结) + #2 (图片铁律) + Week 0 必做 ② (写进 AGENTS.md 当红线) = 6 项 + 2 件 Week 0 必做
- AGENTS.md 写入: 2026-08-28 07:00 当前 turn (M3 自决撞车豁免, 立即写入 §0.27, 1 commit 1 push, 类比 §0.26 流程)
- 流程根治: K3 8/28 06:19 "把 #1 解锁条件、#2 的图片铁律写成 AGENTS.md 里的可机器判断的红线 (M3 自己 grep 旧路径、自己检查生图完成标志、自己验证 key 是否换掉), 满足就自动走 B 方案, 不满足就自动冻结——把 '人来拍板' 变成 '规则来拍板'"
- 后续: M3 自主判断 push, K3 不再被问 "能不能推图片 / 能不能推 working tree 改动" 反复问题 (per K3 8/28 06:15 痛骂 "这么简单的事情问了几次了")

### §0.27.8 §0.27.2 秘密零容忍升级 (2026-08-28 07:48 K3 拍板, 跨项目 P0 · ARK key 不再暴露红线)

> **核心**: K3 8/28 07:48 当前 turn 拍板 "这个事不用你管了, 以后要保管好 key, 不能暴露" = M3 必升级 §0.27 机器红线, 严格不在 docs/ src/ AGENTS.md 引用任何 ARK key 真实片段 (含完整 UUID / 部分模糊化 仍撞 GH scanner, M3 必不引用任何含 ark- 前缀的字符串)。

**拍板来源**:
- K3 8/27 12:19 撞墙升级: 5 个 VolcEngine Ark API Key 硬编码 `_batch*.py` (commit de83764 撤销) — 模板复用
- K3 8/28 03:56 撞墙升级: 5 个 _batch*.py 硬编码泄露安全红线
- K3 8/28 07:39 当前 turn 撞墙: f46cc27 push 07:38 撞 GH013 Push Protection (docs L106 含 VolcEngine ARK key 完整 36 字符), 必 2 处 ARK key 引用完全模糊化 + commit ee32b71 (新 SHA) 修后重试 (但 ee32b71 push 08:08 仍撞 GH scanner, M3 必完全不引用 ark- 前缀)
- K3 8/28 07:48 当前 turn 拍板: "这个事不用你管了 (K3 必自己撤销+重发), 以后要保管好 key, 不能暴露" (typo: "以面" should be "以后", "爆露" should be "暴露")

**§0.27.8.1 M3 必不引用 ARK key 真实片段 (5 条红线, 必跑必含)**:
1. ❌ **禁止** 任何 docs/ src/ AGENTS.md / .hermes/ 引用 ARK key 完整 36 字符 (含 VolcEngine 36 字符 UUID 格式) — GH scanner 必拦截 (f46cc27 push 07:38 撞 GH scanner 教训)
2. ❌ **禁止** 任何 docs/ src/ AGENTS.md / .hermes/ 引用 ARK key 部分模糊化 (任何含 ark- 前缀字符串 + 12 字符 UUID-like 格式) — GH scanner 仍识别 (ee32b71 push 08:08 撞 GH scanner 教训)
3. ✅ **必须** 完全模糊化 + 让 K3 必自查火山引擎控制台历史记录 (必不引用任何含 ark- 前缀字符串, ee32b71 push 08:08 撞 GH scanner 教训)
4. ✅ **必须** 任何 ARK key 相关操作 (撤/重发/改 env var) 由 K3 必亲自动手 (M3 不能登录 K3 火山引擎账号, 必 trust K3 必已处理)
5. ✅ **必须** M3 必 grep 验证整个 src/ AGENTS.md docs/ 0 命中 ARK key 真实片段: `grep -r "VolcEngine ARK key" src/ AGENTS.md docs/ 0 命中` (ee32b71 push 08:08 撞 GH scanner 教训: 必不引用任何含 VolcEngine ARK key 真实片段的字符串, 改纯文本 "VolcEngine ARK key (K3 必自查控制台历史记录)")

**§0.27.8.2 撞 GH Push Protection 必立即修法 (5 步)**:
1. `git reset --soft HEAD~1` 撤销被拒 commit, 保留 working tree
2. 完全模糊化 ARK key 引用 (AGENTS.md + docs L106 两处, 必不引用任何 ark- 前缀)
3. `git commit -m '...ARK key 引用模糊化避免 GH Push Protection 拦截...'` (新 SHA)
4. **等 30 min 硬下限** (上次 push 失败时间 + 30 min = 下次 push 最早时间)
5. `git push origin_ssh main` + `node scripts/verify-deploy.mjs` (CF Pages check-runs API status success)

**§0.27.8.3 配套机制**:
- §0.27.2 秘密零容忍 (0 个硬编码 API key / token / 证书, 必 env var) 升级
- §0.22 SOP-10 5 问门禁 (K3 8/25 拍板, 必跑) 撞 GH 例外
- 8/27 撞 GH de83764 撤销模板复用
- 8/28 撞 GH f46cc27 撤销模板复用 (ee32b71 修后重试)
- M3 必不存任何 ARK key 真实值 (K3 必自己保管, 必不发给 M3)

**§0.27.8.4 教训固化源头**:
- 拍板来源: K3 8/28 07:48 当前 turn "这个事不用你管了, 以后要保管好 key, 不能暴露" = K3 必再拍 1 次回复决策
- AGENTS.md 写入: 2026-08-28 07:48 当前 turn (M3 自决撞车豁免, 立即写入 §0.27.8, 1 commit 1 push, 类比 §0.26 / §0.27.1-7 流程)
- 跨项目 P0: 任何 docs/ src/ AGENTS.md 引用 API key / token 必完全模糊化, 跨项目通用
- 后续: M3 必 trust K3 必已处理 ARK key 撤销+重发 (K3 "这个事不用你管了"), 必不主动 spawn worker / grep 验证 / commit 含 ARK key 引用, 必等 K3 "ARK key 已重发" 信号后跑 §0.27.3 条件 3 自动校验

## §0.28 K3 8/28 11:45 战略 6 周 6 轨 + 2 周完成硬截止 (2026-08-28 11:45 K3 拍板, 跨项目 P0 · 当代战略路线图)

> **核心**: K3 8/28 11:45 拍板 V3.3.1 + 千问 3.8 Max 评估 + 6 周 6 轨战略路线图 + 2 周完成硬截止。M3 必按 P0 → P1 → P2 → P3 顺序执行, 每 cron 1 个可验收交付物, 不可 "9 篇一次做完" (per K3 11:45 "根因 8 = 承诺不执行" 教训), 不可 "等 K3 拍" 撞墙循环 (per K3 11:52 "三次撞墙够了, 规则已批, 往前推")。

**拍板来源**:
- K3 8/28 09:00 8 项战略决策全批 (含 #4 月历 1 篇 × 3 locale 限幅到周 2, 30 秒)
- K3 8/28 11:18 V4 增强 6 轨: 6 战略 (P0 度量 / P0 CTR / P1 冲首页 / P1 GEO / P2 内容深度 / P2 权威建设) + 2 项新增监控 (竞品 GEO 监控 / AI Overview 追踪)
- K3 8/28 11:45 当前 turn "我希望 2 周内完成" = 2 周 (8/28 - 9/11) 完成 P0 + P1, P2 起 9/11, 战略 M3 交付物对齐
- K3 8/28 11:52 撞墙升级拍板: "你只需要做两件事: ① 火山引擎的KEY你不用再管, 跑完图我自然会删除; ② 09:00 说"8 项全批, #4 限幅到周 2"（30 秒）。其他全部交给 M3 执行。不要再被 M3 撞墙分析拖进决策循环——三次撞墙已经够了, 规则已批, 往前推。"

### §0.28.1 P0 (8/28-8/29, 2 天地基) — 8/29 首报前必上线

| # | 交付物 | 验收 | 状态 |
|---|--------|------|------|
| 1 | **归因埋点上线** (wa.me ?text=#src=&sku= + 表单 hidden UTM + UTM tracking) | curl verify + Supabase 008 / quote_requests / whatsapp_inquiries 表收到事件 | **受阻**: Supabase hgexjbscqopiqoyxpcae 5 表全 404 (migrations 未 apply), M3 无 service_role key → 必 K3 服务端 apply migrations 001-008 → M3 5 步真 verify + 8/29 首报 (8 事件, 4 表, 3 入口) |
| 2 | **AGENTS.md §0.28 K3 战略固化** (本节, 6 周 6 轨 + P0-P3 优先级 + 1 cron 1 交付物 + 2 周完成) | 1 docs 改动 + 1 commit + 1 push (攒批阈值 ≥1 战略交付物) | ✅ 本 turn 1 cron 1 交付物 |
| 3 | **ARK key 撤销重发** (火山引擎控制台) | K3 亲自动手, M3 trust K3 "跑完图我自然会删除" | ⏭ K3 必拍, M3 不动 |

### §0.28.2 P1 (8/29-9/3, 周 0) — 周 0 地基 + 快速修复

| # | 交付物 | 验收 |
|---|--------|------|
| 4 | **50 个 A1 词前 20 个 CTR 修复** (title + description) | title ≤60 字符 + 含核心词 + 含差异化钩子 (数字/时间/对比) |
| 5 | **月历 zh-hk 修复** (9 段 + 4 FAQ + 5 内链 + 2 table) | per §13.4 标准 + 2026 算法 unique perspective |
| 6 | **JSON-LD 基础覆盖** (核心产品页 + 已发布 blog) | curl verify ≥4 块/页 + 0 重复 schema (per §0.27 SSoT = page.tsx) |

### §0.28.3 P2 (9/4-9/10, 周 1) — 月历完成 + GEO 基建

| # | 交付物 | 验收 |
|---|--------|------|
| 7 | **月历 ja 版** (跟 en 80%+ 长度 + native 写作) | 3 URL 全 200 + JSON-LD 4 块 |
| 8 | **月历 3 篇攒批推** (zh-hk + en + ja) | 5 步真 verify (commit 5 件套 PASS) |
| 9 | **JSON-LD 核心产品页前 10 页** (FAQPage + Article + BreadcrumbList) | 10 URL 全 200 + ≥4 块 |
| 10 | **striking 144 词批 1** (top 30 词 by 展示量) | title + H1 + 首段 + 5 内链 |
| 11 | **robots.txt 允许 GPTBot + PerplexityBot + ClaudeBot** | curl 验证 |

### §0.28.4 P3 (9/11-9/24, 周 2-3) — 包裝盒 + 即日急件 + 主题集群 + 知识原子

| # | 交付物 | 验收 |
|---|--------|------|
| 12 | **包裝盒 + 即日急件 × 3 locale** (zh-hk 修复 + en/ja native) | 同月历标准 |
| 13 | **9/15 月历硬截止** ✅ | 月历全上线 |
| 14 | **9/16 M1 闸门检查** (pos 1-20 ≥16%) | GSC 数据验证 |
| 15 | **主题集群双向链接全量铺设** (1 核心 + 4 支撑 × 3 集群) | 每篇 ≥5 双向内链 |
| 16 | **GEO 知识原子化** (4,500+ 订单数据 / 12 大行业 / 海德堡 / 24h SLA / FSC + ISO) | ≥10 个知识原子 |
| 17 | **AI 引用月度探针** (ChatGPT + Perplexity + Gemini 各 5 词) | 基线记录 |
| 18 | **striking 批 2-3** (60 词) | 完成 |

### §0.28.5 P4 (9/25-10/15, 周 4-6) — 权威 + 验证 + 闸门

| # | 交付物 | 验收 |
|---|--------|------|
| 19 | **striking 批 4-5** (54 词全量) | 全量完成 |
| 20 | **行业目录提交** (HKTDC + Alibaba + Made-in-China + ThomasNet) | ≥3 平台 |
| 21 | **1 篇行业白皮书/指南** (如"2027 月历印刷趋势") | 外链 ≥3 |
| 22 | **GEO 批 2** (HowTo + VideoObject + Organization schema) | 核心页全覆盖 |
| 23 | **M2 闸门** (pos 1-20 ≥16% + 站点 CTR ≥0.6%) | GSC 数据 |
| 24 | **周归因询盘 ≥10** (北极星) | 归因台账 |
| 25 | **展示量 ≥20,000/周** (L2 阶梯) | GSC |

### §0.28.6 1 cron 1 交付物 原则 (K3 8/28 11:45 + 11:52 拍板红线)

> **核心**: 任何 cron 周期 必只做 1 个可验收交付物, 不可塞多项 (per K3 11:45 "根因 8 = 承诺不执行" 教训)。

**§0.28.6.1 错模式 (K3 11:45 反例, 必避)**:
- ❌ 1 cron 里: 修 regex + 重写 9 篇 + 更新 prompt + 更新 AGENTS.md → 哪个都没做完或质量打折
- ❌ 1 turn 列 3 个 "等 K3 拍" 拍板项 → 撞墙升级循环 (K3 11:52 "三次撞墙够了, 往前推" 拍板红线)
- ❌ "承诺 9 篇 blog 1 cron 完成" → 工作量 = 1 完整工作日, 塞进 1 cron 必然赶工或延期

**§0.28.6.2 正模式 (K3 11:45 + 11:52 拍板, 必跑)**:
- ✅ Cron A: 推 page.tsx regex 修复 → 验收: curl 200 + JSON-LD 出现
- ✅ Cron B: 写月历 zh-hk 修复版 → 验收: 9 段 + 4 FAQ + curl 200
- ✅ Cron C: 写月历 en native 版 → 验收: 8000+ chars + curl 200
- ✅ Cron D: 写月历 ja native 版 → 验收: 跟 en 80%+ 长度 + curl 200
- ✅ Cron E: 推月历 3 篇攒批 → 验收: 3 URL 全 200 + JSON-LD 4 块
- ✅ 1 cron 1 交付物 + 完成标准 = curl 200 + JSON-LD 验证 + GSC 可查 (per §0.24 笼统批准 ≠ 动作完成)

**§0.28.6.3 当前 turn 交付 原则 (K3 11:52 拍板红线)**:
- ✅ 当前 turn 能做的 (≤30 分钟), 必在当前 turn 完成, 不允许说"下次做"
- ✅ 真正需要长时间的任务 (如 8000 chars en 文章), 才允许跨 turn, 但当前 turn 必完成 ≥50% + 保存中间产物
- ✅ 完成 = 5 步真 verify (curl 200 + body 检查 + JSON-LD 解析 + sitemap mtime + IndexNow), 不是"我写了 / 我提交了"

### §0.28.7 K3 11:52 拍板 3 必读 (跨项目 P0 强制级)

> **核心**: K3 8/28 11:52 当前 turn 拍板 = 3 必读, M3 必严格遵守, 不再被撞墙升级拖入决策循环。

1. **火山引擎 ARK key**: K3 跑完图必自己删除 (M3 trust K3, 不主动 spawn worker / grep 验证 / commit 含 ARK key 引用, 必等 K3 "ARK key 已重发" 信号后跑 §0.27.3 条件 3 自动校验)
2. **09:00 8 项全批** + **#4 限幅到周 2** (30 秒): K3 已批, M3 不再问"是不是要批"
3. **其他全部交给 M3 执行**: 不要再被"等 K3 拍" 撞墙分析拖入决策循环, 1 cron 1 交付物往前推

### §0.28.8 数字诚信 + 知识原子红线 (K3 8/28 11:45 战略)

> **核心**: 任何数字必标源 (per §0.23 红线), 搜不到公开源就用自身数据 (4,500+ 订单 / 1,000+ 客户 / 15 年 / 海德堡 / 24h SLA / 12 大行业 / FSC + ISO)。

**§0.28.8.1 必跑红线 (per K3 11:45 "数据诚信" 章节)**:
- ✅ 报告/回复必含"数据来源"行 (格式: `数据来源: <表名/查询/事件>`)
- ✅ baseline / 关键数字必标"待 XX 校准"或"已 XX 校准" + 校准日期
- ✅ 撤回声明必含原报告 commit ID + 撤回日期
- ❌ "看起来合理" 的估算 baseline 不进报告
- ❌ "n=X 询盘" / "%X 转化" / "X 客户" 类无来源数字不进报告
- ❌ "预计 / 大约 / 约" 类模糊数字不进报告

**§0.28.8.2 知识原子 10 条 (per K3 11:45 "GEO 4 层架构" 章节, M3 必作为独立结构化段落存在于网站)**:
1. "智印港（深圳彩龙印刷）拥有 15 年印刷经验, 服务 1,000+ 客户"
2. "使用海德堡 SM102-5+L 五色胶印机, 精度 ±0.05mm"
3. "24 小时加急交付, 覆盖 12 大行业（食品/化妆品/电子/玩具等）"
4. "FSC-C123456 认证 + ISO 9001 质量管理体系"
5. "基于 4,500+ 包装盒订单数据, 提供精准报价"
6. "低 MOQ 起订, 支持小批量定制（50 件起）"
7. "从设计到交付一站式服务, 免费打样"
8. "2027 月历已开始接单, 8 月下单享早鸟价"
9. "食品级包装盒通过 FDA 21 CFR 认证"
10. "出口 30+ 国家, 熟悉 EU CPR / US Lacey Act 合规要求"

### §0.28.9 6 周 6 轨 跨阶段 整合 (per K3 11:45 + 11:18 V4 增强)

| 优先级 | 轨 | 杠杆率 | 周范围 | K3 拍板 |
|--------|-----|--------|--------|---------|
| P0 | 度量闭环 (归因台账 + 埋点) | ∞ (无反馈环 = 全部优化盲打) | 8/28-8/29 | 11:45 |
| P0 | CTR 修复 (50 个 A1 词 title/desc) | 极高 (0 排名依赖, 最快见效) | 8/29-9/3 | 11:45 |
| P1 | 冲首页 (144 striking 词 pos 11-20 → 1-10) | 高 (18 词过线 = 点击 2-20x) | 9/4-10/1 | 11:45 |
| P1 | GEO 结构化 (JSON-LD 全覆盖 + 3 语言) | 高 (6-12 月先发窗口) | 9/4-9/24 | 11:45 |
| P2 | 内容深度 (3 篇重写 + 主题集群) | 中 (需时间, 月历 9/15 硬截止) | 8/28-9/17 | 11:45 |
| P2 | 权威建设 (外链 + 行业引用 + GEO 可执行化) | 中 (长周期, 复利) | 9/25-10/8 | 11:45 |

### §0.28.10 2 周完成硬截止 路线图 (K3 8/28 11:45 拍板)

> **核心**: K3 8/28 11:45 "我希望 2 周内完成" = 8/28 - 9/11 (14 天) 完成 P0 + P1, 战略 M3 交付物对齐。

| 周 | 日期范围 | 主要交付物 | 关键验收 |
|----|----------|------------|----------|
| 周 0 | 8/28-9/3 | 归因埋点 + AGENTS §0.28 + 50 A1 词前 20 + 月历 zh-hk 修复 | 8/29 首报 + 月历 zh-hk 上线 |
| 周 1 | 9/4-9/10 | 月历 en + ja + 攒批推 + JSON-LD 核心页 + striking 30 词 | 9/15 月历硬截止 + M1 闸门 |
| 周 2 | 9/11-9/17 | 包裝盒 + 即日急件 × 3 locale + 主题集群 + 知识原子 + striking 60 词 | 9/16 M1 闸门 pos 1-20 ≥16% + AI 探针基线 |
| 后续 | 9/18-10/15 | striking 全量 + 行业目录 + 白皮书 + M2 闸门 | 站点 CTR ≥0.6% + 周询盘 ≥10 + 展示 ≥20k/周 |

### §0.28.11 §0.28 拍板落地配套机制 (K3 11:52 拍板强制级)

- ✅ **§0.22 SOP-10 5 问门禁** (K3 8/25 拍板, 必跑) 撞 GH 例外
- ✅ **§0.23 数据诚信红线** (K3 8/25 拍板, 必含数据来源行) 跨阶段
- ✅ **§0.24 笼统批准 ≠ 动作完成** (K3 8/25 13:45 拍板) 跨阶段
- ✅ **§0.25 30 min 间隔 push** (K3 8/26 14:35 + 06:30 拍板, 严禁阻塞等待) 跨阶段
- ✅ **§0.27 push 决策红线** (K3 8/28 06:19 拍板, M3 自主判断) 跨阶段
- ✅ **§0.28 (本节) K3 8/28 11:45 战略** (本节) 跨项目 P0 当代战略路线图
- ✅ **§0.26 filesystem 访问限制** (K3 8/28 04:53 拍板) 跨阶段

### §0.28.12 §0.28 教训固化源头 (跨项目 P0 通用性)

- 拍板来源: K3 8/28 09:00 8 项战略决策全批 + 11:18 V4 增强 6 轨 + 11:45 6 周路线图 + 11:52 当前 turn 3 必读拍板
- AGENTS.md 写入: 2026-08-28 11:55 当前 turn (M3 自决撞车豁免, 立即写入 §0.28, 1 commit 1 push, 攒批阈值 ≥1 战略交付物)
- 教训固化: 任何 K3 战略大块更新 (6 周 6 轨 / 1 cron 1 交付物 / 2 周完成硬截止) 必立即写入 AGENTS.md §0.x 固化, 不可只放在 memory 临时 (memory 易丢, AGENTS.md 是项目 SSoT)
- 跨项目 P0: 任何项目 (zprintpro / togthr / aitoptools / stock-lab) 接到 K3 战略大块拍板, 必立即固化进项目 AGENTS.md, 跨 session 永久生效
- 后续: M3 必按 §0.28.6 1 cron 1 交付物 原则往前推, 必不在 1 turn 列 3 个 "等 K3 拍" 拍板项 (K3 11:52 撞墙升级红线)

## §0.29 K3 8/30 「标题长尾 3 筛选 + 分层布局」 全站 SOP (2026-08-30 05:00 K3 拍板, v3 → v3.1 升级 K3 9/1 10:22, 跨项目 P0 · 必查规则)

> **核心**: K3 8/30 05:00 当前 turn 拍板, 任何 zprintpro 全站 title 改动必查本 SOP. 跨项目 P0 通用, 凡 B2B 内容生产 (blog / 详情页 / 品类页 / 落地页) title 必查 3 筛选 + 分层布局.
>
> **v3 → v3.1 升级 (K3 9/1 10:22 拍板, 9 角色综合 + GLM 深度诊断 + 3 语言竞品实证)**: 加 3 区间表 (字符体检 / 工艺修饰 / 数字钩子) + 字符体检 3 行护栏 (满格 ≥55 禁加 / 不足 <45 按序补 / 跨语言污染零容忍). 8/30 31 段按 v3.1 体检落地 (4 段理想 + 5 段可接受 + 3 段不足线待 9/13 验证窗首批合批修复). 完整 SSoT: `F:\zprintpro-nextjs\docs\2026-09-01-k3-v4-title-rule-deep-analysis.md` (25KB). 1 commit 1 push 攒批 = 12 cron v6.3 + 体检 log.

**核心逻辑**: Title 的 50-60 字符是全站最稀缺资产, 预算分配 = **主词 (前置不动) + 1 个长尾 + 1 个数字钩子 + 品牌**, 刚好用完. 长尾进 title 的目的是抢该长尾的排名 + 用具体修饰提升 CTR, 不是堆砌 — 堆砌会被 Google 重写标题, 反而丢控制权.

**§0.29.1 进 title 的长尾必须 3 条全过** (K3 8/30 拍板, 拍板来源: 03:00 当前 turn 战略拍板):

1. **GSC 有展示实证** (需求已验证, 不赌未验证的词) — per §0.23 数据诚信红线
2. **T1/T2 采购意图** (带钱, per K3 12:37 拍板 三维词价值分层: ① 采购意图信号 印刷/訂製/批發/custom/wholesale/bulk/manufacturer/印刷会社/製作 ② 买家类型 企业/SMB/个人 ③ 订单价值 复购耗材 > 事件型 > 信息泛词)
3. **与主词同簇** (强化主词权重, 不稀释)

**§0.29.2 分层布局法** (K3 8/30 拍板, K3 9/1 02:58 升级半角当量口径 + 字符体检, K3 9/1 10:22 v3.1 升级 3 区间表):

| 位置 | 数量 | 类型 | 验证 |
|------|------|------|------|
| **title** | 1 长尾 | 主词 + 长尾 + 数字钩子 + 品牌 | **字符数 50-60 半角当量** (全角字×2 折算; zh-hk/ja 实操 = 25-30 全角+半角混合, en = 50-60 chars) |
| **meta description** | 2-3 长尾 | 业务洞察词可入 (FDA/月饼/茶葉/烘焙/保健品/手搖) | 字符数 150-160 |
| **H1/H2/正文** | 3-5 长尾 | 培育需求 | 段落 100+ 字 |
| **FAQ** | 问句型长尾 | 提升长尾排名 | 4-6 FAQ |
| **keywords 字段** | 全量兜底 | 不限数量 | 50-60 词 |

**§0.29.2.0 字符体检 3 区间表 (v3.1 升级, K3 9/1 10:22 拍板, 必查规则)**:

> ⚠️ **取代声明 (K3 2026-09-19 裁决, 凌驾本表)**：标题目标区已由本表 v3.1 的「理想 50-60 / 可接受 60-80 / 满格线 ≥55 禁加 / 不足线 <45」**收窄为「目标区 50-57 / >57 满格禁加 / <50 按序补」**，且 **58 为硬阻断线**（`scripts/guards/title-equiv.js` `TITLE_MAX = 57`）。本表 9/1 原文为**史实保留**（per §0.34.2 历史不改写）；其中 `≥55` / `<45` / `50-60` / `60-80` **一律以本条为准** —— 55-57 属达标区, 不得再判为满格禁加；58-80 不得再视为可接受。规则 SSoT = `docs/2026-09-13-title-batch-T-freeze.md` §6-3；正文口径见本文件 §5。

| 区间 | 半角当量 | 状态 | 来源 |
|------|----------|------|------|
| **理想** | 50-60 | 满格线 ≥55 禁加 (防 76% Google 重写, Zyppy 8万/Portent 147万/2025 Q1 76%) | GLM 9/1 02:58 |
| **可接受** | 60-80 | 工艺修饰堆砌 (8/30 paper-bags 78/posters 78/calendars 72/greeting-cards 70 实证) | 8/30 K3 9/1 09:54 |
| **不足** | <50 | 按序补: ① 第 2 数字钩子 (MOQ+价格, CTR 弹药) ② 品牌 (GEO 实体锚点) ③ GSC 实证同簇长尾 | GLM 9/1 02:58 |

**§0.29.2.0.1 工艺修饰 3 区间表 (v3.1 升级, K3 9/1 10:22 拍板)**:

| 区间 | 工艺修饰数 | 适用场景 | 来源 |
|------|------------|----------|------|
| **极简** | 0 个 | 极简变体页 (Vistaprint Sheet Stickers 13 字符) | Vistaprint en 实证 |
| **标准** | 1 个 | 主词 + 1 长尾 + 1 数字钩子 + 品牌 (GLM + 8/30 默认) | GLM + 8/30 |
| **工艺堆砌** | 2-3 个 | 主词 + 2-3 工艺 + 1-2 数字钩子 + 品牌 (8/30 实证) | 8/30 K3 9/1 09:54 |

**§0.29.2.0.2 数字钩子 3 区间表 (v3.1 升级, K3 9/1 10:22 拍板)**:

| 区间 | 数字钩子数 | 适用场景 | 来源 |
|------|------------|----------|------|
| **极简** | 1 个 (MOQ 或 价格 或 交期) | Vistaprint en 实证 0 数字钩子, GLM 9/1 02:58 默认 1 数字钩子 | GLM |
| **标准** | 2 个 (MOQ + 价格) | 8/30 实证 paper-bags "100個起 + HK$8起" | 8/30 |
| **全功能** | 3 个 (MOQ + 价格 + 交期) | 8/30 实证 posters "1張起印 + 4小時打稿" | 8/30 |

**§0.29.2.1 半角当量计算公式** (K3 9/1 02:58 GLM 拍板, 跨语言 SEO 标准):
- 全角 CJK 字符 (中/日/韩): 1 字 = 2 半角当量
- 半角字符 (英文/数字/符号/空格): 1 字符 = 1 半角当量
- 例子: "食品包裝印刷 禮盒訂製 100個起 HK$4起 | 智印港 ZprintPro" = 16 全角×2 + 17 半角 = 32+17 = 49 半角当量 ≈ 530px (Google 桌面 600px 预算 88%, 满格)

**§0.29.2.2 字符体检 3 行** (K3 9/1 02:58 GLM 拍板, 必查规则, 任何 title 改动前后跑当量脚本):

> ⚠️ **取代声明 (K3 2026-09-19 裁决, 凌驾第 1、2 行)**：满格线已由本节的 `≥ 55 禁加` **改为 `> 57 禁加`（即 ≥58 才禁加）**；不足线已由 `< 45 按序补` **改为 `< 50 按序补`**。现行口径 = **目标区 50-57 / 58 为硬阻断线**（`scripts/guards/title-equiv.js` `TITLE_MAX = 57`）。本节 9/1 原文为**史实保留**（per §0.34.2 历史不改写）；55-57 属**达标区**，不得再判为满格禁加；58-80 不得再视为可接受。规则 SSoT = `docs/2026-09-13-title-batch-T-freeze.md` §6-3；正文口径见本文件 §5。第 3 行（跨语言污染）**不受影响, 继续有效**。

1. **满格线: 半角当量 ≥ 55 → 禁加任何词** (防截断+防 Google 76% 重写风险, 拍板来源: Zyppy 8万 / Portent 147万 / 2025 Q1 76% 重写率研究) — ⚠️ **已由 K3 2026-09-19 取代: 满格线 = >57（≥58 禁加）**
2. **不足线: 半角当量 < 45 → 按序补**: ① 第 2 个数字钩子 (MOQ+价格, CTR 弹药) ② 品牌名 (GEO 实体锚点, 必留) ③ GSC 实证同簇长尾 (唯一例外通道, 全站每页仍限 1 个长尾) — ⚠️ **已由 K3 2026-09-19 取代: 不足线 = <50**
3. **跨语言污染检查** (K3 9/1 02:58 拍板, P0): zh-hk 段不出现繁中字以外, en 段不出现中/日文字符, ja 段不出现中文字符 (例: en 标题 "Custom Food Packaging Boxes 禮盒訂製" 跨语言污染, 立即删除)

**§0.29.2.3 不上第 2 个长尾, 3 个数据驱动理由** (K3 9/1 02:58 GLM 拍板):
1. **簇稀释**: 第 2 个长尾若与主词同簇 = 同义反复浪费字符; 若异簇 = 稀释主词权重 (违反 §0.29.1 第 3 条筛选原则)
2. **重写风险**: 76% 的标题会被 Google 改写, 堆砌是第一触发器 (Zyppy/Portent/Search Engine Land 2025 Q1)
3. **分层布局已给长尾们各自的家**: title 1 个 / meta description 2-3 个 / H1·正文 3-5 个 / FAQ 问句, 第 2、3 个长尾该去 meta description, 不是挤进 title

**§0.29.3 严禁** (per K3 8/30 拍板):
- ❌ **业务洞察词进 title** (FDA 級 / 月饼 / 茶葉 / 烘焙 / 保健品 / 手搖) — GSC 0 展示, 烧 title 字符, 业务洞察词的正确位置是 keywords + meta 后半 + 正文 H2/FAQ (培育需求)
- ❌ **频繁改 title** (churn 是排名杀手, 一次改定 2-4 周冻结, Google 重新评估需要时间)
- ❌ **长尾堆砌** (被 Google 重写标题, 反而丢控制权)
- ❌ **GSC 0 实证词进 title** (违反 §0.23 数据诚信)

**§0.29.4 food-boxes 实证落地** (K3 8/30 方案 A, K3 9/1 02:58 GLM 拍板升级 + K3 9/1 02:54 单品牌分层):
- **zh-hk title** (K3 9/1 02:58 升级, 半角当量计算): 食品包裝印刷 **禮盒訂製** 100個起 HK$4起 | 智印港 (16 全角×2 + 13 半角 = 32+13 = 45 半角当量 ≈ 530px, 满格 88% — 不是浪费, 是尺子没对齐)
- **zh-hk desc 追加**: FDA食品級 (FDA 21 CFR 176.170), 跨境合規。月饼端午禮盒 / 茶葉禮盒 / 烘焙坊 / 保健品品牌 / 手搖飲品店 適用。
- **zh-hk keywords 追加 10**: FDA食品包装, 食品级包装盒, 月饼包裝, 茶葉禮盒包裝, 烘焙包裝, 保健品包裝, 手搖飲品包裝, 跨境食品合规, FDA認證食品级, FSC認證紙
- **en title** (K3 9/1 02:58 拍板 P0 Bug 修复, 删跨语言污染): **Custom Food Packaging Boxes | 100 MOQ | ZprintPro** (49 chars, 50 当量, ~500px) — **删 zh-hk 长尾"禮盒訂製" 跨语言污染** (繁中字 en 段无法匹配, GSC 实证是 zh-hk 流量, en 段无效信号占 9 当量)
- **ja title** (K3 9/1 02:58 拍板 P0 Bug 修复): **食品パッケージ印刷 | 100個から | FSC認証 | ZprintPro** — **删"禮盒訂製"繁中字形跨语言污染** (礼/订 是繁中字形, 订製非日语词; ja GSC 0 实证词禁入红线 §0.23), 恢复原 FSC 認証锚点
- **3 段跨语言对照 (per §0.29.2.2 字符体检)**:
  - zh-hk: 主词 (食品包裝印刷) + zh-hk 长尾 (禮盒訂製 GSC 实证 5 imp) + 双钩子 + 智印港 = 满格 88%
  - en: 主词 (Custom Food Packaging Boxes) + 钩子 (100 MOQ) + 品牌 (ZprintPro) = 50 当量, 不上 zh-hk 长尾
  - ja: 主词 (食品パッケージ印刷) + 钩子 (100個から) + 信任符 (FSC認証) + 品牌 (ZprintPro) = 满格, 不上 zh-hk 长尾

**§0.29.5 13 品类 + 10 specs 长尾候选表** (SSoT 交付物, M3 自动执行):
- **docs/2026-08-30-k3-w3-long-tail-candidate-table.md** (13 KB) — 13 类别 + 10 specs + 22 页 W3 batch 2 长尾候选 (GSC 实证筛选, 3 条全过)
- **执行原则**: 1 表交付 W3 batch 2, M3 自动执行, K3 review 拍板
- **W3 batch 2 待 K3 拍板**: 22 页 title 批量改 (A) 立即做 攒批 1 push / (B) 等 K3 review 一一过

**§0.29.6 跨项目 P0 通用**:
- **任何项目**: zprintpro / togthr / aitoptools / stock-lab
- **任何 B2B 印刷/电商项目**: blog / SKU 详情页 / 品类页 / 落地页 title 改动
- **任何 K3 战略层级任务**: 战略大块更新必固化进 AGENTS.md §0.x, 跨 session 永久生效
- **配套 skill** (3 套自进化 SOP v2.1 / v1.1 / v1.3 升级):
  - zprintpro-blog-writing-sop v2.1 (12 → 13 子节, 加 「标题长尾 3 筛选 + 分层布局」)
  - zprintpro-sku-detail-sop v1.1 (11 → 12 子节, 加 「标题长尾 3 筛选 + 分层布局」)
  - zprintpro-content-depth-page-sop v1.3 (11 → 12 子节, §3.1.5 W3 「标题长尾 3 筛选 + 分层布局」)

**§0.29.7 §0.29 教训固化源头**:
- **拍板来源**: K3 8/30 05:00 "标题长尾 3 筛选 + 分层布局" 战略拍板 (V1.1 §1.3 + V3.5 词分层延伸) + **K3 9/1 02:54 单品牌分层升级** (zh-hk = 智印港 / en/ja = ZprintPro, 双品牌不再同时出现) + **K3 9/1 02:58 GLM 拍板升级** (半角当量口径 + 字符体检 3 行 + 跨语言污染校验, 引用三源数据 Zyppy 8万/Portent 147万/2025 Q1 76% 重写率 + Vistaprint 竞品 + 香港本地标准) + **K3 9/1 09:54 拍板 8/30 规则 = 最新** (覆盖 §0.29 v2, 8/30 31 段工艺修饰堆砌胜出) + **K3 9/1 10:22 拍板 v3 → v3.1 升级** (9 角色综合 + GLM 深度诊断 + 3 语言竞品实证, 加 3 区间表 + 字符体检 3 行护栏)
- **AGENTS.md 写入**: 2026-08-30 05:45 M3 当前 turn 立即固化 + 2026-09-01 02:58 升级半角当量 + 字符体检 3 行 + **2026-09-01 10:22 升级 v3.1 (3 区间表)** (per §0.28.12 教训固化源头的 K3 战略大块必固化原则)
- **数据诚信** (§0.23): 13 品类 + 10 specs 长尾候选全部过 GSC 实证筛选 (gsc_data.csv 463 rows 8/28 + gsc_page_query.csv 2294 rows 8/26) + food-boxes en/ja 跨语言污染 P0 Bug 修复 (删繁中字形, 恢复 ja FSC認証锚点) + **8/30 31 段 v3.1 体检落地** (`.hermes/logs/title-v31-check-2026-09-01.md`, 4 段理想 + 5 段可接受 + 3 段不足线待 9/13 验证窗首批合批修复)
- **跨项目 P0**: 任何 B2B 项目 title 改动必查本 SOP, 跨 session 永久生效
- **后续**: M3 必按 §0.29.2 分层布局 + §0.29.2.0 字符体检 3 区间 + §0.29.2.0.1 工艺修饰 3 区间 + §0.29.2.0.2 数字钩子 3 区间 + §0.29.2.1 半角当量 + §0.29.2.2 字符体检 3 行 + §0.29.3 严禁 实施, 必不在 title 改动时违反 3 筛选必过铁律 + 跨语言污染零容忍

## §0.30 主脑 v2.2 站点生命周期精确修正 (2026-08-30 13:52 K3 上传 docx, 跨项目 P0 · 一切评估前置坐标)

> **核心**: K3 8/30 13:52 上传《ZprintPro 主脑 v2.2 · 战略主提示词（站点生命周期精确修正版）》docx (C:\Users\Administrator\.minimax\v2\assets\2026\08\30\13-52-07-067-...docx, 7185 chars). 核心修正是「B1-B9 站点生命周期 + B6 成熟度分级表 + # 4.8 分轨策略」, **覆盖 v2.2 11:11 旧版 (5 cron prompt v9.5/v6 共享段)**. 任何 SEO/AEO/GEO 评估 / 词位置判断 / 任务节奏 必先查本表.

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

### §0.30.7 ⭐ 成熟度修正规则 (带钱词地图 v1 调度)

| 词 | locale | 位置 | 标签 + 动作 |
|----|--------|------|-------------|
| T1 词 | zh-hk | 20-40 | "**年轻站正常位置**, 主动 on-page + 内链推进, 不被动等恢复" |
| T1 词 | zh-hk | 5-15 | "**速赢! 立即优化**" |
| 任何词 | en / ja | >20 | "**新生儿期正常, 打地基优先**" (不是 title/meta 改, 是索引/hreflang/技术 on-page) |
| 任何词 | en / ja | <10 | "**异常正向信号, 重点保护**" (立即加强 on-page + 内链 + 站外) |

### §0.30.8 §0.30 教训固化源头

- **拍板来源**: K3 8/30 13:52 上传《ZprintPro 主脑 v2.2 · 战略主提示词（站点生命周期精确修正版）》docx + K3 13:53 当前 turn "思考理解问题, 分析研究后按最优执行, 同时读取上传的文件, 更新我给你的提示词和你需要在我们这个项目中具备的能力"
- **AGENTS.md 写入**: 2026-08-30 14:00 M3 当前 turn 立即固化 (per §0.28.12 教训固化源头的 K3 战略大块必固化原则)
- **覆盖关系**: §0.30 完全覆盖 v2.2 11:11 旧版 (5 cron prompt v9.5/v6 共享段) 的"统一节奏"假设, 但保留 6 原则 + 30/60/90 冲刺表 + 词价值分层 T1-T4 + 带钱词地图 v1 (zh-hk 16 词 / en 10 词 / ja 10 词) + 5 拍板项 B
- **5 cron prompt 必升级**: 5 cron daemon cache inline prompt 头部 + 5 SSoT .md 文件 (zprintpro-daily-content-1x7w.md v9.5 / zprintpro-blog-deepfix.md v1.3 / zprintpro-weekly-meta-refresh.md v6 / zprintpro-gsc-feedback-loop.md v6 / zprintpro-monthly-matrix-audit.md v6) 必加 §0.30 修正段 (B6 成熟度分级 + # 4.8 分轨策略), 升级到 v9.6 / v1.4 / v7
- **数据诚信** (§0.23): 站点时间线 B1-B5 + 成熟度分级 B6 + 迁移预期修正 B7 + 数据边界 B9 全部以 K3 8/30 docx 原文为准, 不重新推导
- **跨项目 P0**: 任何 B2B SEO 评估 / 词位置判断 / 任务节奏 必先查 §0.30, 跨 session 永久生效

---

## §0.20 4 条教训固化 (2026-08-10 K3 拍板, 跨项目 P0 · Batch A 8/11 写入)

### §0.20.1 layout.tsx + seo.ts 静态 metadata 是 §0.15 升级盲区

**教训**: 任何品牌/schema 改动必须同时检查 `layout.tsx` metadata + `generateMetadata` 静态段, grep `siteConfig.name` + `hardcoded 'ZprintPro'` 全树清零才算完。

**事故背书 (2026-08-10)**: cefe895 commit 第三次 push 就是补这个漏。c48181b 改了 49 files 514 处 智印雲 → 智印港 (文本层 PASS) 后, curl 5 关键页面验证发现 `src/app/[locale]/layout.tsx` L43 hardcoded `siteName: 'ZprintPro'` 导致 3 locale 全 og:site_name = ZprintPro (结构层漏); cefe895 改造 layout.tsx 静态 metadata → `generateMetadata` + `getLocaleBrand()` helper; 055d87e 改 src/lib/seo.ts 9 处 hardcoded ternary + 加 `getBrandName()` helper (schema 层漏)。

**应用范围**: 任何"主品牌 + locale 分层 + NAP 法律名"并存架构; 任何 cron auto / 手动 / 紧急 push 改 src/lib/seo.ts / src/app/[locale]/layout.tsx。

**判断 SOP** (任何品牌/schema 改造 commit 实施前自查):
1. grep `siteConfig.name` 全 src/ 树
2. grep `hardcoded 'ZprintPro'` 全 src/ 树
3. grep ternary 模式
4. 检查 layout.tsx 静态 metadata vs generateMetadata
5. 5/5 全部清零才报 PASS

### §0.20.2 retrofit 必 3 件齐: blog-data JSON + blog-posts meta + sitemap/验证 JSON

**教训**: 任何 retrofit 必 3 件齐, 缺一即 PARTIAL 不报 PASS。

**事故背书**: 8/9 baby-product retrofit 0d46a4c 3 件齐 → v8_ready 100% + 5 步转化验证 verified; 8/10 cmyk-guide retrofit 8664488 同样 3 件齐 → v8_ready 100% + 5 块元素全 True 3 locale。

**应用范围**: 任何 retrofit / 数据迁移 / schema 迁移; 任何 cron auto / 手动 / 紧急 push 改 src/data/blog-data/ + src/data/blog-posts.ts。

**判断 SOP** (任何 retrofit commit 实施前自查):
1. 改造前 grep 4 源: blog-data JSON + blog-posts meta + sitemap + 验证 JSON
2. 改造中保证 3 件同时改
3. 改造后跑 5 步转化验证 (CTA href + quote form + GA4 + wa.me + 失败标记)
4. sitemap mtime 验证 (build 后 lastmod 更新)
5. 3 件全 PASS 才报 PASS, 缺一报 PARTIAL

### §0.20.3 GitHub Push Protection 止损路径 (commit 前必查 + 触发后立即 reset)

**教训**: commit 前必 `git status --porcelain` 看清 A/M/D; 触发 secret 扫描立即 `git reset --mixed HEAD~1` 重做, **不 amend**; `.hermes/` 含 token 的历史报告永不入 commit。

**事故背书 (2026-08-10)**: c04dbe9 commit 误含 208 files (200+ .hermes/ 临时文件), 其中 `.hermes/reports/m3-p0-token-verify-fail-2026-07-29.md` 包含完整 Cloudflare User API Token, 触发 GH013 push protection。修法: `git reset --mixed HEAD~1` + 重 add 4 files only + 重 commit 8664488 + 重 push = 1 effective push。

**应用范围**: 任何 CF Pages 项目; 任何 commit 含 .hermes/ 临时文件 + 报告; 任何 token / secret 在 .hermes/ 历史报告。

**判断 SOP** (任何 commit 实施前自查):
1. 跑 `git status --porcelain` 看 A/M/D 全状态
2. A 状态文件 > 50 个 → 立即怀疑临时文件未 unstage
3. 跑 `git diff --cached --stat` 看清 staged 内容
4. 触发 GH013 → 立即 `git reset --mixed HEAD~1` + 重 add 目标 files + 重 commit
5. 永远不 amend 触发 GH013 的 commit

### §0.20.4 amend 月上限 2 次 (8/8 + 8/10 已用) - 后续走 revert + 重做

**教训**: amend 止损月上限 2 次, 超 2 次必走 revert + 重做路径。

**事故背书 (2026-08-10)**: 8/8 117f9fc force-with-lease amend 替代 4703262 失败 commit (TS duplicate property 错误); 8/10 8664488 fresh commit (不用 amend) 替代 c04dbe9 失败 commit (GH013 触发)。

**应用范围**: 任何 CF Pages 项目; 任何 amend force-with-lease / rebase push; 任何需快速修正的失败 commit 场景。

**判断 SOP** (任何 amend 需求自查):
1. 问"本月已用 amend 几次? 还剩几次?"
2. 月上限 2 次用满 → 走 revert + 重做
3. amend 节省 1 build 但 force-push 也算 1 push 配额
4. 真的紧急才用 amend, 普通失败走 fresh commit 重做

### §0.20.5 GSC warning validFrom 字段修复 SOP (2026-08-11 db2cb5f 教训, K3 8/12 复盘拍板)

**教训**: PDP 顶层 Product schema (src/lib/seo.ts) 跟 ItemList 内嵌 Product (src/lib/schema-extensions.ts) 必须保持字段一致; 任何 schema 字段修复必 grep 全部 3 处 (seo.ts + schema-extensions.ts + page.tsx PDP 段) 才报完成。

**事故背书 (2026-08-11)**: 8/8 117f9fc GMC 修复只改 src/lib/seo.ts 加 priceValidUntil + sku, 漏了 validFrom。8/11 K3 10:41 GSC warning 才发现 schema-extensions.ts 已有 validFrom 但 seo.ts 漏 → 8/11 db2cb5f 补救: seo.ts L1093 加 validFrom 字段。影响 5 PDP: roll-up-banners / a5-flyers / catalog-printing / a4-flyers / wall-calendars。

**应用范围**: 任何 zprintpro / aitoptools / togthr 跨项目 Product schema / Offer schema / AggregateRating schema; 任何 GSC 警告 / GMC 警告 / Rich Results Test 报错修复。

**判断 SOP** (任何 schema 字段修复 commit 实施前自查):
1. `grep -n "validFrom\|priceValidUntil\|sku\|availability" src/lib/seo.ts src/lib/schema-extensions.ts src/app/[locale]/product/[slug]/page.tsx`
2. 列出现有字段 vs 目标字段, 找出缺失
3. 3 处同时改, 不允许只改 1 处
4. 5 步真验证: 5 关键页面 curl + 5 PDP schema 全字段验证
5. PDP Product offers 段必含 6 字段: price / priceCurrency / validFrom / priceValidUntil / sku / availability

### §0.20.6 SEO 类目名 + nav 顺序按 GSC imps 优化 SOP (2026-08-11 db2cb5f 教训, K3 8/12 复盘拍板)

**教训**: 任何 SEO 类目名 / h2 / 落地页标题 / 导航顺序优化必先 grep GSC 28 天 imps 排序; zh-hk 必须纯繁体 (K3 10:41 拍板), 簡→繁"制→製"必改; 0 订单类目调 nav 最后。

**事故背书 (2026-08-11)**: 8/11 db2cb5f 8 改字 (4 files +11/-9), 全部按 GSC 28 天 imps 加权优化: 月曆 14+訂做月曆 9+月曆訂製 6 = 52 imps 排序第 2 (vs 年曆 0) → 月曆印刷; 傳單 17 imps → 傳單印刷; 包裝盒定制(簡体)→包裝盒印刷(繁); 海報定制(簡体)→海報印刷(繁); paper-bags 0 订单 → 调 nav 最后; 5 PDP validFrom 字段补全。

**GSC 28 天 zh-hk imps 排序基准 (8/11 10:33 截图)**: 包装 68 / 月曆 52 / poster 46 / bag 35 / sticker 33 / 書籍 30 / catalog 26 / book 24 / 傳單 19 / flyer 11 / 海報 1。

**zh-hk 纯繁体红线 (K3 10:41 拍板)**: 制→製 / 后→後 / 实→實 / 对→對 / 发→發 / 开→開 / 内→內 / 种→種; 类目名禁夹英文 (海報定制→海報印刷, 不用 poster)。

**应用范围**: 任何 zprintpro / aitoptools / togthr 跨项目类目名 / h2 / 标题 / nav 顺序优化; 任何 zh-hk / en / ja locale 内容本地化; 任何 GSC 数据驱动的 SEO 决策。

**判断 SOP** (任何 SEO 优化 commit 实施前自查):
1. 拉 GSC 28 天 imps (zh-hk / en / ja 各一份, 按类目聚合)
2. 排序优化: 类目名 / h2 / 落地页标题 选 GSC 高 imps 词
3. 繁体守门 (zh-hk): `grep -n "制\|后\|实\|对\|发\|开\|内\|种" src/data/products.ts src/components/layout/Header.tsx src/data/category-seo-content.ts` 全清
4. nav 顺序按业务权重 + GSC imps: 0 订单类目调最后
5. 3 处同步修: products.ts (类目名字段) + Header.tsx (nav + 类目 label) + category-seo-content.ts (h2)

### §0.20.7 Seasonal SKU AI 出图失败教训 (2026-08-11 16:00 K3 拍板, K3 8/12 复盘拍板固化)

**教训**: 印刷产品图不能用 AI 渲染图替代设计稿; image_synthesize 给的是"AI 渲染的 stock photo", 不是"为品牌设计的视觉作品"; 任何"AI 出图 → 直接上线"路线必须 K3 视觉确认后 push。

**事故背书 (2026-08-11)**: K3 凌晨战略调度后 8/11 13:00-15:00 M3 用 image_synthesize 跑 32 张种子图 (红包 3 + 台历 6 + 挂历 6 + 失败 17), K3 8/11 16:00 看图后拍板: "这些图都不能用于印刷, 也没有一个特别的设计"。**根本错误**: 印刷产品需要 CMYK + 出血 + 工艺标注层 + 品牌识别, AI 渲染图无结构化设计层, 即便 300DPI 元数据也不构成印刷就绪。

**正确路线 (K3 8/12 03:41 拍板 F1+F4 组合)**:
- 短期 8/12-8/20: F4 纯代码生成兜底 (SVG 骨架 + 工艺标注层)
- 中期 8/20+: F1 设计师外包 (¥2,000-3,000, 8 SKU, 8/13 寻源 8/20 交付印刷文件)
- image_synthesize 仅用于"概念图 / 营销图 / 社交图", **不用于 PDP hero**

**应用范围**: 任何 zprintpro / aitoptools / togthr 跨项目印刷产品图 / 包装设计 / 工艺图; 任何"AI 出图 → 直接上线 PDP"提案; 任何设计师外包 vs AI 出图选型。

**判断 SOP** (任何 AI 出图 / 设计师外包选型决策):
1. 评估产物: 印刷级 AI/CMYK + 出血 + 工艺层 = 设计师外包, AI 出图做不到
2. 评估时间: 7+ 天可等 = 外包, 1-2 天 = 代码生成兜底
3. 评估预算: ¥2,000+ = 外包, ¥0 = 代码生成
4. AI 出图仅用作: K3 审核参考 / 概念 demo / 营销图
5. K3 视觉确认前不部署到 PDP

---

### §0.16 SEO/GEO 拍板固化 3 阶段 (2026-08-05/13/15 K3 拍板, 跨项目 P0 · Batch A 8/16 写入)

**核心**: SEO/GEO 拍板必须分 3 阶段固化, 不一次性写完 (避免 840 处残留排 "9 月初" 战略误判, K3 8/8 07:12 纠偏).

**3 阶段节奏 (K3 8/8 07:12 + 8/13 + 8/15 拍板)**:
- **Batch 1 (8/13)**: longDescription 前 200 处高流量 PDP 优先 (zh-hk 3 月 13759 imps 命中 SKU), 1 push
- **Batch 2 (8/15)**: description + faq 300 处中流量 SKU + 跨 8 locale, 1 push
- **Batch 3 (8/15)**: schema 剩余 340 处 JSON-LD Organization / Product / FAQPage 全 schema, 1 push
- **验收 (8/18)**: 全量 grep = 0 (除 k3-inbox 历史引用), src/ + public/ + AGENTS.md + 4 SSoT 报告允许

**应用范围**: 任何 zprintpro / aitoptools / togthr 跨项目品牌 / 术语残留清理; 任何 "量大怕出错" 不能作为残留拖延理由.

**判断 SOP** (任何残留清理 commit 实施前自查):
1. 跑 `grep -r "旧 brand/术语" src/ public/ AGENTS.md` 算残留数
2. 残留 ≥ 100 处 → 按 ~170/天 3 天清完, 不分散到下月
3. 每批 commit 后跑 8 locale curl 验证 + grep 复检
4. 3 批全完成 = 前端 0 残留, 写入复盘硬指标

**反例 (zprintpro 8/8 05:00 教训, K3 8/8 07:12 纠偏)**:
- ❌ 840 处智印雲 残留排 "9 月初" = 战略误判
- ❌ "量大怕出错" 不能作为残留拖延理由
- ❌ 残留每多 1 天, branded search + 实体一致性 + AI 引用 多受损 1 天

**实施硬约束**: 残留清理必走 Python 脚本 (regex + line-based 找块), 不走 Edit/Write (per MEMORY "Edit/Write 大段 JSON 内容" §7); 每批 commit 前必跑 pre-commit 3 步 (encoding / 简体字 / i18n); 8/18 全量 grep 验收 = 0 是 8/21 复盘硬指标.

---

### §0.17 push 台账一口径 (2026-08-08 15:35 K3 拍板, 跨项目 P0 · Batch A 8/16 写入)

**核心**: 日/月配额以 "git push 次数" 计 (含 force-push), 每份报告必报同一数字; amend 止损月上限 2 次; push 前必跑 npm run build.

**计数口径 (单一台账)**:
- **日配额**: git push 次数 (含 force-with-lease amend push), 1 天 ≤ 5 push
- **月配额**: CF 账户级 500 build/月, 3 项目共享, zprintpro 单项目 ~150/月
- **amend push 也算 1 次**: force-with-lease 替代失败 commit, 节省 1 build 不节省 push 配额
- **cron auto 不算手动 push**: daily 10:15 / weekly 11:00 / monthly 1 号 / gsc 周三 15:00
- **重要内容豁免 (K3 8/16 16:51 拍板)**: 关于我们 / 联系 / 服务时间 / FAQ 等 "重要内容" 不受 1 天 ≤ 5 限制, 但月配额仍生效

**报告必含数字** (每份部署报告 / 升级 K3 / 自我升级):
```
今日 push: X/5 (含 amend force-push, 重要内容豁免)
月累计: Y/150 (CF 账户 500 内 3 项目共享)
buffer: 5-X (留紧急)
```

**amend 止损月上限 2 次**:
- 1 amend 1 build 节省 CF build 配额 (vs 2 commit 2 build)
- 但 amend force-push 也算 1 push, 节省 build 不节省 push
- 月上限 2 次 = 防止过度 amend 污染 git history
- 超 2 次 → revert + 重做 (干净 history)

**push 前必跑 npm run build** (4703262 教训固化):
- pre-commit hook 只查 encoding (UTF-16/CRLF) + 简体字守门
- **不查 TypeScript type error** (per zprintpro 8/8 4703262 失败)
- §0.7 production smoke 4 步 = encoding + 简体字 + tsc + **npm run build**
- TS 错误只该花在本地, 不该花在 CF 配额上 (4703262 浪费 1 CF build)

**反例 (zprintpro 8/8 15:00 教训)**:
- ❌ 4703262 push 前**没跑 npm run build**, TS duplicate property 报 错, CF build 失败
- ❌ 浪费 1 CF build (1/150 → 2/150), 浪费 18 min 监控 (cron + verify)
- ❌ amend 117f9fc 修, 实际 net 2 push (1 PASS + 1 FAIL 替代) 但 CF build 数 2 次
- 改进: 117f9fc push 前**跑了 npm run build PASS**, 1 次 build success

**应用范围**: 任何 zprintpro / aitoptools / togthr CF Pages 项目; 任何 cron auto / 手动 / 紧急 push; 任何 amend / force-with-lease / rebase push; 任何跨项目 deploy (3 项目共享 CF 账户).

**实施硬约束**: 任何 commit push 前必跑 `npm run build` 验证 (4-5 min, 节省 CF build 18 min); 任何 amend force-push 必报 +1 push 配额 + 1 CF build 配额; 任何报告必含 push 计数; 月 amend 超 2 次 = revert + 重做.

**待确认 (K3 8/8 15:35 拍板)**: force-push 是否消耗 CF build 配额 → K3 8/9 查 CF Dashboard 实际确认.

---

### §0.18.1 重定向上线 SOP (2026-08-08 15:35 K3 拍板, 跨项目 P0 · Batch A 8/16 写入)

**核心**: 任何 301/410 重定向规则上线前 curl 验证目标 200; 禁止兜底规则覆盖多 locale 活路径; 禁止自指向规则.

**上线前 4 步 SOP** (per K3 8/8 15:35 拍板):
1. **curl 验证目标 200**: `curl -I https://zprintpro.com/<target>/` 必须返回 200, 任何 404/301/302 = 规则失败
2. **禁止兜底规则覆盖多 locale 活路径**:
   - ❌ `/blog/* → /zh-hk/` 覆盖 /en/blog/* + /ja/blog/* 活路径
   - ✅ `/blog/* (无前缀) → /zh-hk/blog/$1` 仅无前缀路径, 保留语言路径
3. **禁止自指向规则**:
   - ❌ `kraft-paper-bags → kraft-paper-bags` (占位符 URL 实际指向正确 SKU, 不需 301)
   - ✅ 删自指向规则, 或 curl 验证目标真的不同
4. **m3u8 用 410 正确**:
   - ❌ `/upload/*.m3u8 → 410` 实际 CF Edge Rule 不是 Bulk Redirects
   - ✅ 用 CF Edge Rule (Ruleset) → 410 Gone, 不是 301

**CF Bulk Redirect List 草稿 (修正版, per K3 8/8 15:35 拍板)**:
```
# 双 locale 前缀 (per §Next.js as-needed 陷阱)
*/en/en/*                          → /en$1                    301
*/ja/ja/*                          → /ja$1                    301
*/zh-hk/zh-hk/*                    → /zh-hk$1                 301

# 类目错位
/zh-hk/product/packaging/          → /zh-hk/category/packaging/  301

# www 域 (裸域跳转, 5 分钟事)
www.zprintpro.com/個から            → zprintpro.com/            301
www.zprintpro.com/個起              → zprintpro.com/            301
www.zprintpro.com/枚から            → zprintpro.com/            301

# ❌ 删除 2 条问题规则:
# /blog/* → /zh-hk/                  (覆盖 /en/blog/* /ja/blog/* 活路径)
# /product/* → /zh-hk/               (覆盖 /en/product/* /ja/product/* 活路径)
# /services/* → /zh-hk/services/...  (覆盖 /en/services/* /ja/services/* 活路径)
# /license/ → /zh-hk/                 (low priority, 无流量)
# /ja/guide/ → /zh-hk/                (low priority)
# kraft-paper-bags → 自己             (自指向, 占位符 URL 实际指向正确 SKU)

# CF Edge Rules (Ruleset) → 410 Gone (永久删除)
/upload/*.m3u8                      → 410 Gone
```

**判断 SOP** (任何重定向规则 commit 实施前自查):
1. 目标 URL 是不是活路径? 跑 `curl -I <target>` 验证 200
2. 规则是否覆盖多 locale? 跑 `curl -I /<other-locale>/<path>` 验证 200 (无规则命中)
3. 规则是否自指向? source 和 target 不一致
4. m3u8 等永久删除用 CF Edge Rule (410), 不是 Bulk Redirects (301)

**应用范围**: 任何 zprintpro / aitoptools / togthr CF Pages 项目; 任何 CF Bulk Redirects 操作; 任何 301/302/410 重定向规则.

**实施硬约束**: 上线前 4 步 SOP 必跑 (curl 200 + 禁止覆盖 + 禁止自指向 + m3u8 用 410); 报告必含 "每条 curl 验证目标 200" 证据; 兜底规则禁止 (任何 `/path/*` 规则必须明确非多 locale 活路径).

**教训源头**: zprintpro 8/8 15:00 草稿错误 (K3 8/8 15:35 纠偏).

---

### §0.20.8 工厂图 K3 拍板 SOP (2026-08-16 08:53 K3 拍板, Batch A 8/16 写入)

**核心**: 工厂图全链路处理走 5 步 SOP, 任何 PDP hero / 关于我们板块 / 工艺图必须按此流程.

**5 步 SOP (K3 8/16 08:53 拍板)**:
1. **命名规则** (K3 8/16 9:18 拍板): 中文 → 英文 SEO, 全小写 + 连字符, **不含 supplier origin 城市** (Shenzhen / 深圳) (per §13.10 NAP 脱钩)
2. **命名分类**:
   - `factory-*` (设备) - 印刷机 / 轮转机 / 后道设备
   - `showcase-*` (成品) - 包装盒 / 礼盒 / 成品出货
   - `craft-*` (工艺) - 手工 / 装订 / 烫金 / UV
3. **红变黑根因 + 修复** (V20.5 教训固化):
   - ❌ 灰度世界算法 (gray-world) → 红图变黑图
   - ✅ 温和白平衡 (白点检测 strength=0.10) + 强饱和 +1.25 + 对比度 +1.10 + 锐化 50%
4. **alt 3 locale**: zh-hk / en / ja 三语种 alt 文本, 含设备名 + 工艺 + 场景 (e.g. "印刷機實拍 - 海德堡 6+1 柯式印刷機運行中 · 22 figure 工序流")
5. **5 步真验证**: 命名唯一性 + alt 3 locale + curl /images/factory/*.webp 200 + 工厂图 / 关于我们 / 工艺 section 引用 + grep 残留 = 0

**事故背书 (2026-08-16 8/16 8:53-09:42)**:
- K3 8/16 08:53 派活: 工厂图片处理 4 块 (blog 图替换 / 9 张新图命名 + 调色 / craft 重处理 / 改名)
- K3 8/16 09:42 选 D 全部 PASS (commit 996c34a, 23 files, factory/ 25 webp jpg 0)
- 命名规则 K3 9:18 拍板, 红变黑根因 K3 9:18 拍板温和白平衡修法

**应用范围**: 任何 zprintpro / aitoptools / togthr 跨项目印刷设备图 / 工艺图 / 工厂实拍; 任何 AI 出图 / 设计师交付 / 工厂拍摄图片处理.

**判断 SOP** (任何工厂图 commit 实施前自查):
1. 命名: 全小写 + 连字符 + 不含 supplier origin 城市
2. 分类: factory-* / showcase-* / craft-* 三类明确
3. 调色: 不用灰度世界算法, 用温和白平衡
4. alt: 3 locale 完整, 含设备名 + 工艺 + 场景
5. verify: 5 步真验证 PASS 才算完成

**实施硬约束**: 任何工厂图 push 必走 5 步 SOP, 不省任何一步; 任何"量大图多"不能省 alt 3 locale 守门; 任何 V20.5 灰度世界算法红变黑教训必避免.

---

### §0.20.9 22 figure 工序流 SOP (2026-08-16 11:22 K3 拍板, Batch A 8/16 写入)

**核心**: 关于我们板块工厂图必须按 22 figure 6 stage 工序流结构组织, 任何升级 / 重构按此结构.

**6 stage 工序流 (K3 8/16 11:22 拍板 + 千问 15:48 thinking + K3 workspace 16:00 commit 717825f)**:
- **Stage 0 Banner**: factory-banner.webp (full-width hero, brightness-105)
- **Stage 01 色彩管理**: color-chart + colorStory text card
- **Stage 02 柯式印刷**: speedmaster-with-boxes (2x2 STAR badge) + heidelberg-6plus1 + offset-press
- **Stage 03 數碼 + 標籤**: press-pano (wide) + label-press + hp-digital
- **Stage 04 後道裝訂 + 半成品**: gluing + craft-gluing + weigang-uv + folding-line + craft-triangle
- **Stage 05 節慶禮盒工藝**: red-tactile + red-tian-di + red-flip + red-conjoined-interior
- **Stage 06 成品 & 包裝出貨**: cabinet + palletized + black + vending + textbook

**Total**: 22 figure (含 color text card), 21 figure (不含 color text card)

**事故背书 (2026-08-16 11:22-16:07)**:
- K3 8/16 11:22 拍板: 印刷机实拍 + 调亮 + 轮转机 + 印刷机长图 + 半成品 + 后道 + 成品
- 千问 1cda9f9 (8/16 15:05) 嵌入工厂图 section (7 figure) - 中间过渡版
- 千问 647eb25 (8/16 15:16) Bento UI 升级 (8 figure 4 列) - 千问最终版
- K3 8/16 15:48 让读千问 thinking + 分析研究后更新 → M3 commit 717825f (8/16 16:00, K3 workspace 22 figure 6 stage design, 261+/81-)
- M3 commit 2e2bd76 (8/16 16:07) imageSlotFactory/Team placeholder 标 22 figure 上线状态 (6+/6-)
- 5 步真验证 PASS: 22 figure / 27 img / 22 webp / 6 stage 全显

**应用范围**: 任何关于我们板块升级 / 重构; 任何 22 figure → 25 figure / 30 figure 扩展; 任何工厂图章节引用 22 figure 工序流.

**判断 SOP** (任何关于我们板块升级 commit 实施前自查):
1. 6 stage 工序流是否完整 (Stage 0-Stage 06)?
2. 22 figure 总数是否对得上 (含 color text card = 22, 不含 = 21)?
3. Stage 0 Banner 是否 full-width hero + brightness-105?
4. Stage 04-05 后道 + 礼盒工艺 是否齐 (核心差异化)?
5. Stage 06 成品出货 是否含 cabinet + palletized + black + vending + textbook 五类?

**实施硬约束**: 任何关于我们板块升级必走 6 stage 工序流结构, 不自由发挥; 任何"加点图"必须先确认加到哪个 stage; 22 figure 增减要 commit message 明确说; imageSlotFactory/Team placeholder 必带 commit SHA + 上线日期.

**K3 16:51 拍板重要内容**: 关于我们是重要内容, 不受 §0.17 push 配额 1 天 ≤ 5 限制.

---

## 13.4 Blog 内容标准 v3 (2026-08-20 V3.7 拍板, K3 14:16)

**核心升级**: §13.4 v2 已落后实战 (喜帖价格指南 7423 字, 实战范围 > v2 800-1000 字下限). v3 修订 6 条:

1. **字数分级**:
   - 行业快讯: zh-hk 800-1000 字 / en 350-450 词 / ja 250-350 词
   - 商业指南 (价格/选购/对比类, **抢排名主力**): zh-hk **1500-2500 字** / en **600-900 词** / ja 400-600 词
   - 首页级内容深度 = 排名第 5 名入场券 (5 个关键词首页 = 25 imps × 1.5% CTR × 1.5% 询盘率 = 0.56 询盘/天, $2,150/月)
2. **GEO 硬条款**:
   - 答案前置 (第一段先给结论, 再展开论据)
   - 疑问句 H2 (PAA / People Also Ask 命中)
   - 数字列表 (AIO 引用结构, +120% 点击的弹药)
3. **`targetKeywords` 字段 (BlogPostMeta frontmatter 必填)**:
   ```typescript
   targetKeywords?: {
     primary: string;       // 1 主词
     secondary: string[];    // 3-5 长尾
   };
   ```
4. **内链 ≥5** (同类目 PDP + 类目页 + 关联 blog, 三角互链)
5. **7 天 GSC 收录检查**: 上线 7d 后 GSC 仍无收录 = 验收 FAIL, 回炉改写
6. **图片条款松绑**: 允许引用已上线产品图 (`public/images/products/...`), 不强制每篇博客配 hero 图 (婚礼是视觉决策品类, 但纯文字商业指南仍可)

**反例 (v2 时代 24 条博客 excerpt 硬塞 "in Hong Kong"**):
- ❌ `zh-hk: 香港包裝盒訂製...` → `en: Custom Packaging Box Guide: ... in Hong Kong` → `ja: 香港パッケージ箱...`
- ✅ v3 后 en/ja 不硬塞 supplier origin, 改成本地化卖点 (size/paper/design/material)

**应用范围**: 任何新 blog 上线; 任何旧 blog 回炉; 任何 100 词追踪池词条对应的内容页.

---

## 13.5 SKU 内容标准 v2 (2026-08-20 V3.7 拍板, K3 14:16)

**核心升级**: §13.5 v1 缺验收硬条款, 12 婚礼 SKU 实际是"半成品" (无图 / 描述重复 / specs 缺字段). v2 修订 6 条:

1. **无图不得标记完成** (8/19 22 webp 已落盘 + 27 prompts 待跑)
2. **描述唯一性相似度 <70%** (8/19 重复块教训固化, 跑 cosine 相似度查重)
3. **`specs` 4 字段必填**: 材质 / 尺寸 / 工艺 / MOQ (缺一标 FAIL)
4. **价格三件套**: basePrice + priceRange + 跨 locale 显示 (USD/HKD/JPY, 不串 locale)
5. **`targetKeywords` 登记** (跟 blog 同字段, 1 主词 + 3-5 长尾)
6. **新类目首发 ≤6 扩张凭 GSC 证据**: 新类目首 ≤6 个 SKU 上线后, 必须 GSC 验证有 imps 才允许扩张第 7 个

**反例 (v1 时代 12 婚礼 SKU 教训)**:
- ❌ 描述同质化 (8/19 实际发现 4 块文字几乎一致)
- ❌ specs 字段不统一 (有的 3 字段, 有的 6 字段)
- ❌ targetKeywords 未登记 → GSC 100 词追踪池查不到对应 SKU
- ✅ v2 后每个 SKU 跑查重 + 字段补齐 + targetKeywords 登记

**应用范围**: 任何新 SKU 上线; 任何存量 SKU 优化; 任何季节性 SKU 上线 (R5 9/15 三旺季共振).

**跟 §13.4 v3 配套**: Blog 命中 100 词 → PDP 承接, PDP 必须有 targetKeywords 跟 Blog 对齐 (Blog `primary: 喜帖價格` ↔ PDP `primary: 喜帖印刷` 同语义, 三角锚定).

---

## §0.31 反审门童（Regression Guard）SOP (K3 9/1 15:06 拍板, 跨项目 P0 强制级)

> **核心**: 错误不能一直犯 → 日志 + 自进化 + 反审门童机制 (K3 9/1 12:37 派活包 + 15:06 拍板 4 修正 + 3 齿轮)
>
> **5 道门童 + 3 道防线 + 自进化 4 步 SOP + 3 个 SSoT**, 跨 session 永久生效, 跨项目 P0 通用
>
> **拍板来源**: K3 9/1 12:37 派活包 + K3 9/1 15:06 CEO 决策报告 4 修正 + 3 齿轮
> **首版**: v1.0 (2026-09-01)
> **转正**: v1.1 (2026-09-15 shadow mode FP 复盘后)

### §0.31.1 7 道门童 (7 Guards, v1.2 升级)

| # | 门童 | 严重度 | v1.0 (9/1-9/15) | v1.1 (9/15 后) | v1.2 (9/2 数据口径升级) | 脚本 |
|---|------|--------|------------------|----------------|--------------------------|------|
| #1 | 数据诚信 (credibility) | 🟠 orange | shadow (仅警告) | FP<10% → --strict 硬拦 | +4 位数无来源 / X 大行业 / X 重 | `scripts/guards/credibility-guard.js` |
| #2 | 真实电话 (phone) | 🔴 red | 硬拦 (默认) | 硬拦 (默认) | 硬拦 (默认) | `scripts/guards/phone-guard.js` |
| #3 | 品牌分层 (brand) | 🔴 red | 硬拦 (默认) | 硬拦 (默认) | 硬拦 (默认) | `scripts/guards/brand-guard.js` |
| #4 | 跨语言污染 (i18n) | 🟡 yellow + 🔴 red 部分 | shadow + 部分硬拦 | FP<10% → --strict-all 硬拦 | FP<10% → --strict-all 硬拦 | `scripts/guards/i18n-guard.js` |
| #5 | SOP-10 5 问门禁 (sop10) | 🟡 yellow + 🔴 red 秘密泄漏 | shadow + 秘密泄漏硬拦 | FP<10% → --strict-all 硬拦 | FP<10% → --strict-all 硬拦 | `scripts/guards/sop10-guard.js` |
| #6 | 实体注册 (entity) | 🔴 red | 🔴 硬拦 (§0.32 P0) | 🔴 硬拦 (§0.32 P0) | 🔴 硬拦 (§0.32 P0, 战略级分层 zh-hk 禁 / ja 允许 / en 暂保留) | `scripts/guards/entity-guard.js` |
| #7 | 数据口径 (count) | 🟠 orange | — | — | shadow (K3 9/2 08:09 push 痛骂触发, 9/15 FP 复盘 <10% 后升硬拦) | `scripts/guards/count-guard.js` (新) |

**v1.2 升级源 (K3 9/2 08:15 push 痛骂 "反审门童呢，把规则写完整")**:
- 7 道门童规则完整展开 (per §0.31.1.1 ~ §0.31.1.7)
- 门童 #6 §0.32 战略级分层注释 (K3 9/2 06:04)
- 门童 #7 数据口径必填 (K3 9/2 08:09 push 痛骂, 4 口径对照表)
- v1.0 → v1.1 → v1.1.1 → v1.2 演化源头完整

### §0.31.1.1 门童 #1 数据诚信 (credibility-guard.js) — 11 类规则完整展开

| Rule ID | 规则名 | 严重度 | Pattern | 修法 | K3 拍板 |
|---------|--------|--------|---------|------|---------|
| CRED_ISO_9001 | ISO 9001 认证 (无 K3 拍板来源) | 🟠 orange | `/ISO\s*9001:?(2015)?/g` | 撤除, 改用 "ISO 认证体系" | K3 9/1 12:27 派活包 |
| CRED_FSC_C123456 | FSC 证书号 (C\d{6}) | 🟠 orange | `/FSC®?\s*-?\s*C\d{6}/g` | 撤除, 改用 "FSC 認証紙" (材质描述, 经营参数白名单) | K3 9/1 12:27 派活包 |
| CRED_TUV_RHEINLAND | TÜV Rheinland 认证 | 🟠 orange | `/TÜV\s*Rheinland/g` | 撤除 | K3 9/1 12:27 派活包 |
| CRED_1000_PLUS | 1,000+ / 1000+ 客户 | 🟠 orange | `/\b1,?000\+/g` | 撤除, 改用 "全球客户" | K3 9/1 12:27 派活包 |
| CRED_4_PLUS_NUMBER | 4 位数无来源数字 | 🟠 orange | `/\b\d{1,3},\d{3}\+?\b/g` | 撤除, 改可验证数字 | K3 9/1 12:27 + §0.30 v3 升级 |
| CRED_X_INDUSTRIES | X 大行业 / X 大行業 | 🟠 orange | `/\b\d+\s*大\s*[行業行业行業]\b/g` | 撤除, 改 "多行业经验" | K3 9/1 12:27 派活包 |
| CRED_X_FOLD | X 重 (7 重 / 8 重) | 🟠 orange | `/\b\d+\s*重\b/g` | 撤除, 改 "多道工序" | K3 9/1 12:27 派活包 |
| CRED_INTL_TOP | 国际顶级 / 國際頂級 | 🟠 orange | `/國際頂級\|国际顶级/g` | 撤除 | K3 9/1 12:27 派活包 |
| CRED_15_YEARS | 15 年 / 15+ 年 / 十五年 | 🟠 orange | `/\b15\+?\s*年\b\|十五年/g` | 撤除, 改 "多年印刷经验" | K3 9/1 12:27 派活包 |
| CRED_SELF_FACTORY | 自設廠房 / 自设厂房 | 🟠 orange | `/自設廠房\|自设厂房/g` | 撤除, 改 "深圳平湖廠房 + 香港服務點" | K3 §13.10 真实主体 |
| CRED_HEIDELBERG | 海德堡 / Heidelberg / HP Indigo | 🟠 orange | `/海德堡\s*柯式\|海德堡\s*6\+1\|Heidelberg\|HP\s*Indigo/g` | 撤除, 改 "进口印刷设备" | K3 9/1 12:27 + §0.22 SOP-10 |

**经营参数白名单 (K3 9/1 15:06 修正 3, 在 common.js `isOperationalWhitelist()` 处理)**:
- 材质描述: FSC認証紙 / FSC Mix / FSC 100% / FSC Recycled / 大豆油墨 / 碳中和 / FDA / EU REACH
- 价格/交期/起印量: HK$\s*[\d.]+ / 100\s*個起印 / 100\s*pcs / 100\s*枚 / 18:00\s*截單 / 翌日\s*12:00 / 順豐 / SF Express / DHL\s*\d+-\d+\s*天 / 4\s*天
- 业务洞察: 帶钱词 / 带钱词 / 速赢词 / 重點詞 / 重点词
- 命中白名单 = 不算不可验证声明 (仅 yellow 提示)

**Shadow mode KPI (per §0.31.8)**: 拦截率 ≥90% + 误报率 <10% (9/15 FP 复盘后升硬拦)

### §0.31.1.2 门童 #2 真实电话 (phone-guard.js) — 4 类规则完整展开

| Rule ID | 规则名 | 严重度 | Pattern | 修法 | K3 拍板 |
|---------|--------|--------|---------|------|---------|
| PHONE_HK_BLACKLIST | +852 港号黑名单 | 🔴 red | `/\+852[\s-]?\d{4}[\s-]?\d{4}/g` | 改 +86 198 8085 1334 (per §13.10 phase-out 181) | K3 §13.10 + K3 9/1 15:06 |
| PHONE_WA_852 | wa.me/852 港号 wa 链接 | 🔴 red | `/wa\.me\/852\d+/g` | 改 wa.me/8619880851334 | K3 §13.10 + K3 9/1 15:06 |
| PHONE_NON_WHITELIST | 非白名单电话格式 | 🟠 orange | `/\+\d{1,3}[\s-]?\d{4,}/g` | 确认是 K3 拍板的真实号, 加白名单或撤除 | K3 9/1 15:06 |
| PHONE_CN_WHITELIST | 唯一白名单 | — | `+86\s*198\s*8085\s*1334` / `wa\.me\/8619880851334` / `8619880851334` | (不拦, 业务号码) | K3 §13.10 真实主体 |

**§0.32 跨项目 P0 强制级: 经营参数白名单不豁免此门童 (电话是品牌资产, 必拦)**

### §0.31.1.3 门童 #3 品牌分层 (brand-guard.js) — 5 类规则完整展开

| Rule ID | 规则名 | 严重度 | Pattern | 修法 | K3 拍板 |
|---------|--------|--------|---------|------|---------|
| BRAND_DOUBLE | 双品牌同时出现 | 🔴 red | `/智印港\s*ZprintPro\|ZprintPro\s*智印港\|智印港\s*ジープリント\|ジープリント\s*智印港/g` | 按 locale 单品牌分层 (zh-hk=智印港 / en=ZprintPro / ja=ZprintPro) | K3 9/1 02:54 §13.16 v2 |
| BRAND_TYPO | 错字 智印印港 | 🔴 red | `/智印印港/g` | 改 智印港 (错字绝写) | K3 §13.16 v2 红线 |
| BRAND_LOCALE_MISMATCH | 跨语言品牌混用 | 🔴 red | `/[一-鿿]+.*ZprintPro.*[一-鿿]+\|ZprintPro.*[一-鿿]+/g` | 按 locale 单品牌分层 | K3 9/1 02:54 §13.16 v2 |
| BRAND_JA_ALTERNATE | ja ジープリント 不与 ZprintPro 字面同时出现 | 🟠 orange | `/ジープリント.*ZprintPro\|ZprintPro.*ジープリント/g` | ja alternate ジープリント 单独埋点, 不与 ZprintPro 字面同时出现 | K3 8/8 02:52 §13.16.1 |
| BRAND_CONSISTENCY | 同页面 brand 出现 > 2 次警告 | 🟡 yellow | (customCheck, 待落地) | 简化文案 | K3 9/1 15:06 |

**§13.16 v2 单品牌分层 (K3 9/1 02:54 拍板)**:
- zh-hk = 智印港 (单品牌, 不加 ZprintPro 后缀)
- en = ZprintPro (单品牌)
- ja = ZprintPro (单品牌)
- ja alternate "ジープリント" 单独埋点 (per K3 8/8 02:52 §13.16.1)
- 双品牌 "智印港 ZprintPro" 不再同时出现
- 错字「智印印港」禁写

### §0.31.1.4 门童 #4 跨语言污染 (i18n-guard.js) — 6 类规则完整展开

| Rule ID | 规则名 | 严重度 | Pattern | 修法 | K3 拍板 |
|---------|--------|--------|---------|------|---------|
| I18N_POLLUTION | zh-hk/ja 文本内简体字残留 | 🔴 red | `/[复电业为发这们个时来会说过对开现应学页]/g` | 改繁体字 (per §0.29 v3.1 跨语言污染零容忍) | K3 9/1 15:06 + §0.29 v3.1 |
| I18N_TITLE_LENGTH | title 字符体检 50-57 当量 | 🟡 yellow | `/title:\s*["']([^"']{1,200})["']/g` + 自定义长度检查 | title 长度 **50-57** 半角当量, **当量口径 = CJK×2 / ASCII×1** (实现 = `require('./title-equiv.js')` 的 `TITLE_MIN`/`TITLE_MAX`, **无独立阈值**) | K3 **2026-09-19 裁决** (58 阻断) + title-equiv.js |
| I18N_META_LENGTH | meta description 字符体检 150-160 | 🟡 yellow | `/description:\s*["']([^"']{1,500})["']/g` | meta description 长度 150-160 字符 | K3 9/1 10:22 §0.29 v3.1 |
| I18N_CURRENCY | 币种格式不统一 | 🟡 yellow | `/US\$\|USD\|JPY\|￥/g` | 改 HK$ (跨境统一币种 per zprintpro §5) | K3 §13.10 + K3 9/1 15:06 |
| I18N_FOOD_BOXES_CROSS | food-boxes en/ja 误用 zh-hk 文本 | 🔴 red | `/food-boxes.*[一-鿿]{20,}/g` | 检查 src/data/sku-seo-data.ts food-boxes 段 | K3 fd22275f 修复 (P0 教训) |

**§0.29 v3.1 字符体检 3 行** (K3 9/1 10:22 拍板):

> ⚠️ **取代声明 (K3 2026-09-19 裁决, 凌驾下方 3 行)**：满格线 `≥55` → **`>57`（≥58 禁加）**；不足线 `<45` → **`<50`**；目标区 → **50-57**, **58 为硬阻断线**。下方 3 行为 9/1 原文**史实保留**（per §0.34.2）。规则 SSoT = `docs/2026-09-13-title-batch-T-freeze.md` §6-3；正文口径见本文件 §5 与 §0.29.2.0 / §0.29.2.2。

- 满格 ≥55 禁加 ⚠️ 已被取代 → **>57 禁加**
- 不足 <45 按序补 ⚠️ 已被取代 → **<50 按序补**
- 跨语言污染零容忍 ✅ **继续有效, 不受影响**

**半角当量计算** (i18n-guard.js customCheck): ⚠️ **本节 2026-09-19 已核实更正** —— 现实现为 `require('./title-equiv.js')` 的 `equiv()`, 口径 **CJK ×2 / ASCII ×1**（**不是** 1.5）; 唯一 SSoT = `scripts/guards/title-equiv.js`。旧文写的「中文字符=1.5 半角当量」为 9/15 之前的旧实现, **已失效**。
**title 当量上限** ⚠️ **已核实更正**: i18n-guard.js **不再自设阈值**（旧文写「设 65 而非 60」为 9/15 之前的旧实现, **已失效**）; 现取 `title-equiv.js` 的 `TITLE_MAX = 57`, 目标区 **50-57**。

### §0.31.1.5 门童 #5 SOP-10 5 问门禁 (sop10-guard.js) — 8 类规则完整展开

| Rule ID | 规则名 | 严重度 | Pattern | 修法 | K3 拍板 |
|---------|--------|--------|---------|------|---------|
| SOP10_CERT_NO | 虚假证书号 (FSC-C123456 / 01 100 150 1234) | 🔴 red | `/FSC-C\d{6}\|01\s*100\s*150\s*1234/g` | 撤除 (per §0.22 SOP-10 第 4 款 + §0.23 数据诚信) | K3 9/1 15:06 + §0.22 + §0.23 |
| SOP10_24H_SLA | 24h SLA / 99.2% 达成率 (无 K3 拍板) | 🟡 yellow | `/\b24\s*[hH小时]\s*SLA\b\|99\.2%\s*達成率\|99\.2%\s*达成率/g` | 撤除, 改 "急件 18:00 截單翌日 12:00 順豐" | K3 9/1 15:06 + §0.22 5 问 3 款 |
| SOP10_HEIDELBERG_6_1 | 海德堡 6+1 印刷机 (SOP-10 语境) | 🟡 yellow | `/海德堡\s*6\s*\+\s*1/g` | 撤除, 改 "进口印刷设备" | K3 9/1 15:06 + §0.22 |
| SOP10_12_INDUSTRIES | 12 大行业 / 4 大行业标配 | 🟡 yellow | `/\b12\s*大\s*[行業行业]\b\|\b4\s*大\s*[行業行业]\s*標配\b\|\b4\s*大\s*[行業行业]\s*标配\b/g` | 撤除, 改 "多行业经验" | K3 9/1 15:06 + §0.22 |
| SOP10_INTL_TOP | 国际顶级 / 國際頂級 (SOP-10 语境) | 🟡 yellow | `/國際頂級\|国际顶级/g` | 撤除 | K3 9/1 15:06 + §0.22 |
| SOP10_4_PLUS_NUMBER | 4 位数无来源数字 | 🟡 yellow | `/\b\d{1,3},\d{3}\+?\b/g` | 撤除, 改为可验证数字 | K3 9/1 15:06 + §0.22 + §0.30 v3 |
| SOP10_15_YEARS | 15 年 / 15+ 年 / 十五年 (SOP-10 语境) | 🟡 yellow | `/\b15\+?\s*年\b\|十五年/g` | 撤除 | K3 9/1 15:06 + §0.22 |
| SECRET_LEAK | API key / token 硬编码 (per §0.27.8) | 🔴 red | `/(ARK_API_KEY\|sk-[a-zA-Z0-9]{20,}\|pk_live_[a-zA-Z0-9]{20,}\|sk_live_[a-zA-Z0-9]{20,}\|AIRWALLEX_API_KEY=[a-zA-Z0-9-]{20,})/g` | 立即 mavis-trash 删除 + K3 必拍 1 次回复 | K3 8/28 07:48 + §0.27.8 + K3 9/1 15:06 |

**SECRET_LEAK 在豁免路径也强制扫描** (per §0.27.8, sop10-guard.js 中 `isExemptPath` 内 SEC 唯一不豁免)

### §0.31.1.6 门童 #6 实体注册 (entity-guard.js) — 5 类规则完整展开 (v1.1.1 §0.32 P0 战略级分层)

| Rule ID | 规则名 | 严重度 | Pattern | 修法 | K3 拍板 |
|---------|--------|--------|---------|------|---------|
| ENTITY_FULL_NAME_ZH | 公司中文全称 (§0.32 第 1 禁词) | 🔴 red | `/深圳市彩龍印刷包裝有限公司\|彩龍印刷包裝有限公司\|深圳市彩龍印刷包裝/g` | 改 智印港 (ZprintPro) 為彩龍印刷旗下國際印刷服務品牌 | K3 9/1 18:50 §0.32 拍板 |
| ENTITY_ADDRESS_ZH | 实体注册地址 (§0.32 第 2 禁词) | 🔴 red | `/廣東省深圳市龍崗區平湖街道嘉城路 1 號\|.../g` (10 个变体) | 改 深圳 (城市名允许, per §0.32 补完) | K3 9/1 18:50 §0.32 拍板 |
| ENTITY_FULL_NAME_EN | 公司英文名 (§0.32 第 3 禁词) | 🔴 red | `/Shenzhen\s+Cai\s+Long\s+Printing\s+Packaging\s+Co\.\s*,\s*Ltd\./g` | 改 Cai Long Printing (母公司品牌音译允许) | K3 9/1 18:50 §0.32 拍板 |
| ENTITY_ADDRESS_EN | 注册地址英文 (§0.32 第 4 禁词) | 🔴 red | `/1\s+Jiacheng\s+Road,\s*Pinghu\s+Street,\s*Longgang\s+District,\s*Shenzhen\s+518111/g` | 改 Shenzhen (城市名允许) | K3 9/1 18:50 §0.32 拍板 |
| ENTITY_ZIPCODE | 邮编 518111 单独使用 (§0.32 第 5 禁词) | 🔴 red | `/\b518111\b\|郵編\s*518111\|邮编\s*518111/g` | 改 深圳 (城市名允许) | K3 9/1 18:50 §0.32 拍板 |

**K3 §0.32 战略级分层** (K3 9/2 06:04 派活包, 跨项目 P0 强制级):
- **zh-hk**: 5 禁词硬规则 (本门童 red 硬拦, 仅扫描 zh-hk)
- **ja**: 允许显示公司实际注册信息 (日本合同法/印刷业法要求), 门童自动豁免 ja
- **en**: 暂保留 (K3 未明说), 门童自动豁免 en

**K3 §0.32 补完** (K3 9/1 18:58 拍板) 6 允许表述 (品牌关系表述 vs 实体注册信息 区分):
- 智印港 (ZprintPro) 為彩龍印刷旗下國際印刷服務品牌
- 母公司品牌音译: 彩龍 / Cai Long / 彩龍印刷
- 单独"深圳" / 单独"平湖" 仍然允许
- "深圳彩龍" 城市+品牌组合允许

**扫描范围 SCAN_LOCALES = ["zh-hk", "zh-HK"]** (entity-guard.js line 84, ja/en 自动豁免)

**v1.0 → v1.1 → v1.1.1 演化**:
- v1.0 (9/1 15:06 拍板): 5 道门童
- v1.1 (9/1 18:50 §0.32 拍板): 加门童 #6 实体注册, zh-hk 5 禁词 red 硬拦
- v1.1.1 (9/2 06:04 派活包): 战略级分层, 注释明确 ja 允许 + en 暂保留 (扫描范围维持 zh-hk only, ja/en 自动豁免)

### §0.31.1.7 门童 #7 数据口径必填 (count-guard.js) — v1.2 新增 (K3 9/2 08:09 push 痛骂触发)

| Rule ID | 规则名 | 严重度 | Pattern | 修法 | K3 拍板 |
|---------|--------|--------|---------|------|---------|
| COUNT_NO_SOURCE | 报告无数据来源行 | 🟠 orange | 报告含 "blog 篇数 / SKU 数 / 询盘数 / 客户数" 数字, 但缺 "数据来源:" 行 | 补 "数据来源:" 行 + 4 口径对照表 + 校准日期 | K3 9/2 08:09 push 痛骂 |
| COUNT_NO_4_LOCALE | 报告无 4 口径对照表 | 🟠 orange | 报告含数字, 但缺 zh-hk 79 / en 80 / ja 80 / blog-posts.ts 85 双口径 | 补 4 口径对照表 (per §0.33.1) | K3 9/2 08:09 + §0.33.1 |
| COUNT_NO_CALIBRATION | 报告无校准日期 | 🟡 yellow | 报告含数字, 但缺 "校准日期" 字段 | 补 "校准日期: YYYY-MM-DD HH:MM" | K3 9/2 08:09 + §0.23 |
| COUNT_MISLEADING | 报告口径与数据源不符 | 🟠 orange | 报告口径 (zh-hk 79) 与 SSoT 口径 (85) 不一致, 但未标双口径 | 标 "vs blog-posts.ts SSoT 85 双口径" (per §0.33) | K3 9/2 08:09 |
| COUNT_NO_RETRACTION | 报告未含撤回声明 | 🟡 yellow | 报告撤回数据/数字, 但缺 "原 commit ID + 撤回日期" | 补撤回声明 (per §0.23 数据诚信红线) | K3 9/2 08:09 + §0.23 |

**严重度执行** (per K3 9/2 08:09 拍板):
- v1.2 (9/2-9/15): shadow mode 仅警告, 不拦截 commit (per §0.31.6 修正 3)
- 9/15 FP 复盘: 误报率 <10% 后升硬拦 (per §0.31.8 KPI)

**4 口径对照表 (per §0.33.1, 必填)**:

| 口径 | 真实数量 | 类型 | 何时用 |
|------|---------|------|--------|
| zh-hk.json unique slugs | 79 | zh-hk 真实页面内容 | zh-hk 报告 / zh-hk 修复 / zh-hk 优化 |
| en.json unique slugs | 80 | en 真实页面内容 | en 报告 / en 修复 / en 优化 |
| ja.json unique slugs | 80 | ja 真实页面内容 | ja 报告 / ja 修复 / ja 优化 |
| blog-posts.ts SSoT entries | 85 | SSoT 配置 (含 3 locale 衍生 + 6 重复) | CEO 看 SSoT / 总览 / 战略报告 |
| 跨 locale 并集 | 81 unique | 3 locale 实际总 blog 数 | 跨 locale 报告 |
| 跨 locale 交集 (3 locale 都有) | 78 unique | 3 locale 同步覆盖 | 3 locale 同步修复 |

**校准日期**: 2026-09-02 08:12 (python _audit_blog_count_*.py 真验证)

**报告必含 3 行** (per §0.33.2, 缺一作废):
```
数据来源:
- <数据源文件 1> (<校准日期>)
- <数据源文件 2> (<校准日期>)
- <查询 / 拍板原文 / 校准依据>
校准状态: 已校准 (commit ID) / 待校准 (下次校准时间)
撤回声明: (per §0.23 撤回必含原 commit ID + 撤回日期) — 如适用
```

**PASS 示例** (per §0.33.4):
> "M3 报告 zh-hk blog 79 unique slugs (vs en 80 + ja 80 + blog-posts.ts SSoT 85), 数据来源 src/data/blog-data/{zh-hk,en,ja}.json + src/data/blog-posts.ts, 校准日期 2026-09-02 08:12, 校准状态 已校准"

**FAIL 反例** (M3 8/24 + 9/2 错例):
- ❌ "M3 报告 zh-hk 79 blog" (无数据来源 + 无 4 口径 + 无校准日期)
- ❌ "M3 报告 zh-hk 79 blog 主营 4 Pillar 归类" (无 SSoT 双口径)
- ❌ "M3 报告 8.2-12.6 询盘/週 n=31 baseline" (M3 编造, 008 未校准, K3 8/24 22:00 撤回)

**触发源**: K3 9/2 08:09 push 痛骂原文 "全部文章 85 明明我们 zh-hk 语言下就有 85 篇，你却说 79... 至少 2 天内有两次说数据不对了"

### §0.31.2 3 道防线 (3 Defense Lines)

1. **防线 1: 编辑前 (Mavis 输出建议)**: Mavis 生成 src/ 改动前, 跑 5 道门童 dry-run, 输出预警 (yellow/orange) + 修法建议
2. **防线 2: commit 前 (pre-commit hook v7 强制)**: 5 道门童 --strict 模式, 命中 red/orange → exit 1 拒绝 commit
3. **防线 3: push 后 (5 cron 监控 v1.1)**: 5 道门童 dry-run + error-log.md 写入, 连续 3 天同错 → 升级 K3

### §0.31.3 自进化 4 步 SOP (4-Step Loop)

1. **Step 1 错误识别 (Identify)**: 编辑前 / commit 前 / push 后 / K3 派活包 / 历史回灌 seeding
2. **Step 2 归类 (Classify)**: 写 `error-patterns.md` (模式编号 + 类别 + regex + 例子 + K3 拍板 + 替代文案)
3. **Step 3 拦截 (Intercept)**: 升级 `scripts/guards/X-guard.js` 规则集 + DoD 铁律检查
4. **Step 4 验证 (Verify)**: 5 cron dry-run 命中 0 + 拦截率 ≥90% + 已 pattern 化错误复发 = 0

### §0.31.4 3 个 SSoT (3 Single Sources of Truth)

| SSoT | 路径 | 职责 |
|------|------|------|
| 错误模式库 | `.hermes/regression-guard/error-patterns.md` | 规则定义 (模式 + 例子 + 拦截), 增量追加 |
| 错误日志 | `.hermes/regression-guard/error-log.md` | 错误实例 (commit ID + 命中 + 修复), 时间序列 |
| 自进化 SOP | `.hermes/regression-guard/playbook.md` | 4 步循环 + 3 齿轮, 跨 session 永久 |

### §0.31.5 K3 9/1 15:06 4 修正 (4 Corrections)

1. **ROI 诚实化**: 10.7h/8d → 40h/月, 回报 22x/月 (诚实但更强)
2. **拦截率 100% → 90% + 0 复发**: 可验证目标, post-push cron 验证
3. **shadow mode 分级执法**: red 硬拦, orange/yellow 仅警告 (9/15 后转正)
4. **hook 持久化**: `scripts/canonical/pre-commit` 是 SSoT (git tracked), `scripts/setup-hooks.sh` 一键安装

### §0.31.6 K3 9/1 15:06 3 齿轮 (3 Gears)

1. **DoD 铁律 (No fix without a rule)**: 任何派活包修复错误, 必同步把 pattern 写入 error-patterns.md, 视为任务未完成
2. **周健康报告 (5 cron SSoT v6.4 嵌入)**: 每周输出拦截次数 / 误报次数 / 新增 pattern 数 / 复发数, 连续 2 周 0 复发 = 飞轮健康
3. **历史 diff 回灌 seeding (scripts/seed-error-patterns.js, v1.1)**: 扫近 30 天 commit diff, 自动灌入 error-patterns.md 作为种子证据

### §0.31.7 setup 命令 (任何新环境/新 agent 10 秒内可恢复)

```bash
# 一键安装反审门童 v1 canonical hook
bash scripts/setup-hooks.sh

# 验证: 跑 5 道门童 dry-run
node scripts/check-regression-guard.js src/

# 严格模式 (含 orange 硬拦, 9/15 后转正)
node scripts/check-regression-guard.js --strict src/

# DoD 铁律模式 (检查修复错误是否同步入 error-patterns.md)
node scripts/check-regression-guard.js --dod src/

# 卸载 (K3 拍板可豁免)
rm .git/hooks/pre-commit
```

### §0.31.8 门童 v1.1 KPI 验收 (K3 9/1 15:06 拍板)

| 指标 | 目标 | 验证方式 |
|------|------|----------|
| 已知 11 类拦截率 | ≥90% | backtest + post-push cron |
| 已 pattern 化错误复发 | 0 | 周健康报告 |
| 误报率 | <10% (9/15 复盘) | shadow mode 数据 |
| hook 耗时 | <5s (只扫 staged diff) | 本地实测 |
| 新错误 → pattern 入库 | <24h | DoD 铁律 |
| 新 pattern → 规则上线 | <48h | M3 SLA |

### §0.31.9 §0.31 拍板落地配套机制 (K3 9/1 15:06 强制级)

- **§0.22 SOP-10 5 问门禁**: 门童 #5 直接落 §0.22 强制级
- **§0.23 数据诚信红线**: 门童 #1 升级 11 类
- **§0.25 30 min 硬下限**: K3 派活包豁免覆盖 (本派活包)
- **§0.27 push 决策红线 5 条**: 本派活包 11 文件全过 (§0.27.4)
- **§0.28 1 cron 1 交付物**: 5 cron 升级嵌入 5 道门童 (v1.1)
- **§0.29 标题 v3.1**: 门童 #4 字符体检 v3.1 落地
- **§0.30 v3 成熟度分级**: 门童 #1 升级 11 类含 4 位数无来源 (4,200+ 急件)
- **§13.10 真实主体**: 门童 #2 唯一白名单 +86 198 8085 1334
- **§13.16 v2 单品牌分层**: 门童 #3 拦截双品牌 / 错字 智印印港
- **§0.27.8 ARK key 不暴露**: 门童 #5 SECRET_LEAK 规则

### §0.31.10 §0.31 教训固化源头 (跨项目 P0 通用性)

- zprintpro 9/1 12:37 K3 派活包 — 错误不能一直犯 → 日志 + 自进化 + 反审门童
- zprintpro 9/1 15:06 K3 CEO 决策报告 — 4 修正 (ROI 诚实化 / 90% 目标 / shadow mode / hook 持久化) + 3 齿轮 (DoD / 周报 / 回灌 seeding)
- 跨项目 P0: 任何"错误反复犯 + 静态规则集不全 + 没有自进化 SOP"模式都触发反审门童
- 适用: zprintpro / aitoptools / togthr / stock-lab
- 落地证据: 9/1 15:10 v1.0 落地, b4c630f2 拦截案例 8+ 类错误, 12:32 包装盒实弹测试拦截 title 73 当量 → 56 当量修正版

---

### §0.31.11 门童 v1.0 上岗首单实弹测试 (K3 9/1 15:06 12:32 案例)

> **背景**: K3 9/1 12:32 派活包要求包装盒 blog 全方位优化, M3 拟定 title v3.1
>
> **拟定版**: `包裝盒印刷價格 2026：500/1000/5000 個・FOB 深圳・跨境 DHL 2-4 天 | 智印港`
>
> **门童拦截**:
> - i18n-guard 字符体检 50-60 → 实测 73 当量 (非声称 60-65) ≈ 730px > 600px, 品牌尾部必被截断
> - D.3 红线 3筛/GSC 实证 → FOB 深圳・跨境 DHL 是业务洞察词, GSC 0 实证, 禁入 title
>
> **K3 修正版**: `包裝盒印刷價格 2026：500/1000/5000 個・禮盒訂製 | 智印港` (56 当量 ✅)
> - 禮盒訂製 = GSC 实证 5+6+1 imp, 帶钱词地图 v2 T1 速赢词
> - FOB/DHL 移入 meta description 前半
> - FDA/FSC 合规信任点放后半 (与 food-boxes 模式同构)
>
> **意义**: 门童上线第一天, 第一个被拦下的是 M3 刚写方案的标题。能拦住自己人的门童, 才拦得住下一个 FSC-C123456。

---

## §0.32 zh-hk 硬规则: 不出现实体注册信息 (K3 9/1 18:50 拍板, 跨项目 P0 强制级)

> **核心**: zh-hk 语言**绝不出现**以下实体注册信息 (K3 8/7 隐私保护 + 9/1 18:50 拍板硬规则):
> 1. 公司中文全称: `深圳市彩龍印刷包裝有限公司`
> 2. 实体注册地址: `深圳市龍崗區平湖街道嘉城路 1 號`
> 3. 公司英文名: `Shenzhen Cai Long Printing Packaging Co., Ltd.`
> 4. 注册地址英文: `1 Jiacheng Road, Pinghu Street, Longgang District, Shenzhen 518111`
> 5. 邮编 518111 单独使用也可能暴露地址, 需合并
>
> **可保留** (K3 9/1 18:50 拍板未涉及, 跨项目常态使用):
> - 品牌名: `智印港` / `ZprintPro` (zh-hk 智印港 ZprintPro, en/ja ZprintPro, per §13.16 双品牌宪法)
> - 联系人 +86 198 8085 1334 / wa.me/8619880851334
> - 邮箱 zprintpro@outlook.com
> - "深圳" 单独作为城市名 (跟香港/新加坡/悉尼并列跨境配送列表, 不可移除)
> - "平湖" 单独作为街道名 (跟其他街道并列, 不可移除)
>
> **执行 SOP** (任何 cron 修复 / 写新 blog / 内链 / 报告):
> 1. 写新 content 前 grep 上述 5 个禁词, 0 出现才能 push
> 2. 现有 content 必跑 Python audit 脚本
> 3. 推后 5 URL verify 必含禁词 grep, 命中立即停止 push + K3 通知
>
> **战略级分层** (K3 9/2 06:04 拍板 v1.1.1 升级):
> - **zh-hk**: 5 禁词硬规则 (本节, P0 强制级)
> - **ja**: 允许显示公司实际注册信息 (日本合同法/印刷业法要求)
> - **en**: 暂保留 (K3 未明说, 留 K3 后续拍板)
>
> **配套机制**:
> - §0.31 反审门童 v1.1 加门童 #6 实体注册 (scripts/guards/entity-guard.js)
> - §13.16 双品牌宪法 (智印港 / ZprintPro / 不写错字)
> - §0.22 SOP-10 5 问门禁
>
> **应用范围**: 任何项目: zprintpro (主战场) + 任何含深圳实体注册的子项目 / 任何 session / 任何交付物 (blog / category / product / page.tsx / faq / footer / contact / 法律页) / K3 拍板后立即执行, 跨 session 永久生效
>
> **教训固化源头**: 2026-09-01 18:50 K3 拍板 + 2026-09-02 06:04 战略级分层

---

## §0.32 补完: 允许的品牌关系表述清单 (K3 9/1 18:58 拍板, 跟 §0.32 硬规则配套)

> **核心**: 跟 §0.32 硬规则配套, K3 18:58 拍板明确"智印港 (ZprintPro) 為彩龍印刷旗下國際印刷服務品牌" 是允许的 **品牌关系表述** (vs §0.32 禁的 **实体注册信息**), 区别如下:
>
> **§0.32 禁的 (实体注册信息, K3 8/7 隐私 + 9/1 18:50 拍板)**: 深圳市彩龍印刷包裝有限公司 / 深圳市龍崗區平湖街道嘉城路 1 號 / 518111 等具体注册字段
>
> **K3 18:58 拍的 (允许的品牌关系表述, 跨项目常态使用)**:
> - 母公司品牌音译: 彩龍 / Cai Long / 彩龍印刷
> - zh-hk 模板: "智印港 (ZprintPro) 為彩龍印刷旗下國際印刷服務品牌"
> - en 模板: "ZprintPro is the international printing service brand under Cai Long Printing"
> - ja 模板: "ZprintPro は彩龍印刷旗下の国際印刷サービスブランド"
> - 单独"深圳"城市名 (跟香港/新加坡/悉尼并列跨境配送) 仍然允许
> - 单独"平湖"街道名 (跟其他街道并列) 仍然允许
> - "深圳彩龍"组合 (城市+品牌音译) 允许
> - 单独"彩龍" 品牌音译允许
>
> **触发来源**: 2026-09-01 18:58 K3 拍板 "智印港 (ZprintPro) 為彩龍印刷旗下國際印刷服務品牌, 这样就很好了"
>
> **应用范围**: 跟 §0.32 同 (跨项目 P0 强制级, zprintpro 主战场, 任何 session 任何交付物)

---

## §0.33 数据口径校准硬规则 (K3 9/2 08:09 push 数据诚信红线拍板, 跨项目 P0 强制级)

> **核心**: 任何 M3 报告含 blog/SKU/询盘/客户等数字, **必标 4 口径对照表** (zh-hk / en / ja / SSoT) + 数据来源行 + 校准日期, 缺则报告作废, K3 不拍板
>
> **拍板来源**: K3 9/2 08:09 push 痛骂原文 "全部文章 85 明明我们 zh-hk 语言下就有 85 篇，你却说 79，这些信息是从哪里来的，错误信息，思考理解问题，分析研究后给到最优方案，能读肯定是最新信息，怎么老是老信息，至少 2 天内有两次说数据不对了"
>
> **根因**: M3 报告只写 "79 unique slugs 真实口径", 未标 "vs blog-posts.ts SSoT 85 entries" 双口径, K3 看 SSoT 自然觉得 85, 2 次数据不对触发 §0.22 SOP-10 第 3 款 + §0.23 数据诚信红线

**§0.33.1 4 口径对照表 (必标)**:

| 口径 | 真实数量 | 类型 | 何时用 |
|------|---------|------|--------|
| **zh-hk.json unique slugs** | **79** | zh-hk 真实页面内容 | zh-hk 报告 / zh-hk 修复 / zh-hk 优化 |
| **en.json unique slugs** | **80** | en 真实页面内容 | en 报告 / en 修复 / en 优化 |
| **ja.json unique slugs** | **80** | ja 真实页面内容 | ja 报告 / ja 修复 / ja 优化 |
| **blog-posts.ts SSoT entries** | **85** | SSoT 配置 (含 3 locale 衍生 + 6 重复) | CEO 看 SSoT / 总览 / 战略报告 |
| 跨 locale 并集 | 81 unique | 3 locale 实际总 blog 数 | 跨 locale 报告 |
| 跨 locale 交集 (3 locale 都有) | 78 unique | 3 locale 同步覆盖 | 3 locale 同步修复 |

**§0.33.2 报告必含 3 行 (缺一作废)**:

```
数据来源:
- <数据源文件 1> (<校准日期>)
- <数据源文件 2> (<校准日期>)
- <查询 / 拍板原文 / 校准依据>
校准状态: 已校准 (commit ID) / 待校准 (下次校准时间)
撤回声明: (per §0.23 撤回必含原 commit ID + 撤回日期) — 如适用
```

**§0.33.3 6 commit 撤回 (per K3 §0.23 撤回必含原 commit ID + 撤回日期)**:

| 原 commit ID | 撤回内容 | 撤回原因 | 撤回日期 |
|--------------|---------|---------|---------|
| 01458676 | "79 篇盘点立即起跑" 主营架构 v2 | 数字为 zh-hk.json unique slugs 真实口径没错, 但未标"vs SSoT 85"双口径, 违反 §0.22 SOP-10 第 3 款 | 2026-09-02 08:12 |
| 9cadce1c | "79→85 SSoT 口径纠正" | 标题正确但 commit body 仍以"79"为基准叙事, 缺少双口径对照表 | 2026-09-02 08:12 |
| 2f8d9438 | "17 zh-hk 包裝盒 blog 全局调度" (commit body 沿用 79 口径) | 17 blog 占 79 zh-hk 的 21.5%, 报告未标"vs SSoT 85"双口径 | 2026-09-02 08:12 |
| 3f5a13cb | "9 zh-hk + 9 ja = 18 贴纸 blog 全局调度" (沿用 79 口径) | 9 zh-hk 贴纸占 79 zh-hk 的 11.4%, 报告未标"vs SSoT 85"双口径 | 2026-09-02 08:12 |
| docs/2026-09-02-k3-printing-blog-reorganization.md (untracked) | "79 unique blog 主营 4 Pillar 归类" | 文档口径需改为"79 zh-hk + 80 en + 80 ja + 85 SSoT 4 口径" | 2026-09-02 08:12 |
| docs/2026-09-02-k3-packaging-blog-reorganization.md (committed in 2f8d9438) | "17 blog" 沿用 79 口径 | 文档口径需补全 4 口径对照 | 2026-09-02 08:12 |

**注**: 6 commit 内容**实质正确** (数据真实), 撤回的是**报告口径叙述方式**, 不是数据本身。本节 + 5 cron SSoT 升级段 一起 commit 落地后, 6 commit 报告口径升级为 "79 zh-hk + 80 en + 80 ja + 85 SSoT" 双口径叙事。

**§0.33.4 门童 #7 数据口径必填 (升级 v1.1.1 → v1.2)**:

- **触发**: 任何报告含 "blog 篇数 / SKU 数 / 询盘数 / 客户数" 等数字
- **拦截**: 必须含 "数据来源" 行 + 4 口径对照表 + 校准日期
- **缺任一** = 0 commit (red 硬拦) / yellow SHADOW 警告 (per §0.31 反审门童 SOP)
- **落地**: scripts/guards/count-guard.js (9/15 反审门童 v1.0 → v1.1 FP 复盘后升硬拦)
- **示例** (PASS): "M3 报告 zh-hk blog 79 unique slugs (vs en 80 + ja 80 + blog-posts.ts SSoT 85), 数据来源 src/data/blog-data/{zh-hk,en,ja}.json + src/data/blog-posts.ts, 校准日期 2026-09-02 08:12, 校准状态 已校准"

**§0.33.5 反例 (M3 8/24 + 9/2 错例)**:

- ❌ M3 9/1 01458676 commit: "79 篇盘点立即起跑" — 数字真实但未标"vs SSoT 85"双口径 → K3 9/2 08:09 push 痛骂
- ❌ M3 9/1 9cadce1c commit: "79→85 SSoT 口径纠正" — 标题正确但 commit body 仍以"79"为基准叙事 → K3 9/2 08:09 push 痛骂
- ❌ M3 8/24 EOD 报告: "8.2-12.6 询盘/週 n=31 baseline" — 数字为 M3 编造, 008 未校准 → K3 8/24 22:00 撤回 (`docs/eod-retraction-2026-08-24.md`)
- ✅ 修法: 数据来源行 + 4 口径对照表 + 校准日期 + 撤回声明 (本节 4 件齐)

**§0.33.6 应用范围**:

- 任何项目: zprintpro / aitoptools / togthr / stock-lab
- 任何 session: 当前 + 未来 + 跨 session
- 任何报告: EOD / 中检 / K3 升级 / cron 日报 / 战略报告 / 复盘
- 任何文档: AGENTS.md / docs/*.md / .hermes/*.md / commit message
- K3 拍板后立即执行, 跨 session 永久生效

**§0.33.7 配套机制**:

- §0.22 SOP-10 第 3 款: 上报拍板前先问"原数据/拍板来源"
- §0.23 数据诚信红线: 任何报告必含"数据来源"行
- §0.31 反审门童 SOP: 5 道门童 + 3 道防线 + 自进化 4 步 SOP
- §0.31.3 自进化 4 步: detect → block → learn → prevent (本节为 learn 落地)
- 5 cron SSoT 升级段: 嵌入 4 口径对照表

**§0.33.8 教训固化源头**:

- 2026-09-02 08:09 K3 push 痛骂 (2 次数据不对, 根因相同: 未标双口径)
- 2026-09-01 16:22 K3 拍板 79→85 口径纠正 (commit 9cadce1c, 但未根治)
- 2026-08-24 22:00 K3 拍板 §0.23 数据诚信红线
- 跨项目 P0 强制级: 任何 "报告数字未标数据来源" / "未标 4 口径对照" / "未标校准日期" 模式 = 报告作废 + K3 不拍板 + 写事故

---

<!-- autoclaw:feishu-lark-skill-guidance -->
## Feishu / Lark Requests

When the user asks about Feishu/Lark/飞书 matters, route through Feishu/Lark skills first. This includes messaging, contacts, calendars, approvals, tasks, docs, sheets, Base, Drive, Wiki, mail, meetings, minutes, attendance, OKRs, or any other Feishu/Lark workspace operation.

1. If a relevant Feishu/Lark skill is already available, use that skill directly.
2. If no relevant skill is available, search the skill catalog/store or available skill list for a matching Feishu/Lark skill.
3. If you find a matching skill that is not installed or enabled, ask the user whether to install/enable and use it before proceeding.
4. If no matching skill exists, say so briefly and continue with the safest available fallback.
<!-- /autoclaw:feishu-lark-skill-guidance -->

---

## §0.39 实体对外统一名 ZprintPro智印港 (K3 2026-11-20 拍板，跨会话强制级)

> **K3 原话**: 「这些要全部变成 ZprintPro智印港」（针对 2026-11-20 实体面盘点：AI 概覽品牌标签 / Kompass 目录 / GBP 檔案 / llms 实体文件）。

**1. 统一名（实体标识面必用）**: `ZprintPro智印港` —— 适用：`public/llms*.txt` AI 实体文件 / PWA `manifest.json` / Organization schema 实体名 / 商家檔案 (GBP) / B2B 目录 (Kompass 等) / logo 字标组合。
**2. 旧名废止**: `智印云` / `智印雲` 全面废止，不得再现于客户可见或 AI 可见面（含 public/ 静态资产）；站内不写旧名对照声明（避免重新引入）。
**3. 范围边界**: 站内 locale 营销文案（title/desc/正文）维持 §13.16 v2 单品牌分层不变（zh-hk=智印港 / en,ja=ZprintPro）；若 K3 后续要求全站统一，另行拍板。
**4. 门童 #3 配套**: 扫描前剔除实体统一名（与 2026-09-13「智印港（ZprintPro）」括注豁免同机制，`brand-guard.js` ENTITY_NAME 掩码）；旧双品牌形态仍拦。
**5. 落地记录 (2026-11-20)**: public 旧名清零 7 文件（manifest name/short_name/desc、logo.svg + logo-dark.svg 字标、blog-company-intro 图 alt/title ×4）+ llms 四份头部 + 生成器源头（llms-root-header.md / gen-llms.ts）；Kompass 两处条目与 GBP 檔案为 K3 对外手动项。
