# 2026-12-28 未推 commit 是否全推上线裁决、月曆 D4 主承接拍板与车道宿主健康核查

> 回应 K3 2026-12-28 11:06 指令：按最新 v2 战略（`2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md`）最优优先级继续执行；判断未 push 提交是否要全部推送上线；结合 12-28 12:05 首个新 prompt 自然窗与月曆 D4 排期给出最优执行。

## 1. 未 push 的 commit 是否要全部推送上线：裁决 = 现在不单独全推，12-30 随 W1 合并一次 push

- 实测截至 2026-12-28 11:07：
  - 远端 `origin_ssh/main` 实时为 `5235bdab`（昨天 17:18 推送、17:21 CF 构建 success，线上月曆 AEO 模块已在生产）。
  - 本地 `HEAD=cd43b775` 领先远端 10 个 commit，`git diff --name-only origin_ssh/main..HEAD -- src` 与 `-- public` **均为空**（`src/` 工作区也全干净）。
- 为什么现在不单独全推：
  1. 推上去后 Cloudflare Pages 会重新构建部署，但**页面 HTML/内容零变化**，对 GSC 点击、CTR、关键词位次没有任何正向改变，还白耗一次 CF Pages 月度构建配额并刷新一次部署记录时间戳。
  2. 这 10 个 commit 里的脚本修复（`host-lane-finalize.py`、`dsh-lane-bus.py`、`lane-preflight.py`、原子写协同板脚本）**在本机磁盘上已经生效**，DSH 车道执行时直接读本机文件，不需要 push 到 GitHub 才能用。
  3. v2 §0.2 与 AGENTS 攒批纪律都禁止把纯 docs/脚本当理由单独消耗一次生产构建。
- 最优落地：12-30 冻解后执行 W1＋W1m＋P0-Fm（已获批 `QUALITY-20261230-WATERPROOF-TRUTH-W1-PACKAGE`）时，用 `node scripts/safe-push.mjs` **把这批本地 commit 与 W1 合并成一次 push、一次 CF 构建上线**。本批新产生的非 src 改动也继续本地攒批，同样 0 `src/` 差异。

## 2. 月曆 D4（PDP vs category 主承接）拍板与排期

### 2.1 方向拍板：PDP `/zh-hk/product/custom-calendars/` 主承接核心交易词

香港国家切片（`country=hkg`，28d 实际数据末日 2026-12-25，取自 12-27 切片）逐词精确数据：

| 查询词 | custom-calendars PDP 曝光 / 加权位次 / 点击 | category/calendars 曝光 / 加权位次 / 点击 | PDP 领先幅度 |
|---|---|---|---|
| 月曆印刷 | 325 / 24.14 / 0 | 245 / 39.83 / 0 | 15.7 位（且曝光更高） |
| 月曆訂製 | 197 / 27.87 / 0 | 83 / 47.76 / 0 | 19.9 位（且曝光更高） |
| 訂制月曆 | 74 / 29.45 / 0 | 30 / 57.30 / 0 | 27.9 位 |
| 月歷印刷（异体字） | 99 / 31.86 / 0 | 114 / 29.21 / 0 | category 小幅领先 2.65 位 |

- **决策**：`月曆印刷／月曆訂製／訂制月曆` 由 `custom-calendars` PDP 主承接；category 保留泛品类导航，并在 PDP 正文模块里自然做一次「月曆／月歷」异体字规格表达来协同 `月歷印刷`，**不为了异体字把主承接换给 category**。
- **SERP 页型诊断（12-26 手工快照，仅作诊断不作 R2 过门依据，因 Google 当时判定 IP 在深圳）**：
  - `月曆印刷` 前 9 名以产品/系列页为主（#1 E-print 座檯月曆标「1本起 HK$38」、#5 tinyko 相片掛曆标「HK$156」、#6 E-print 座檯月曆、#7 Photobook 相片日曆），纯类目 hub 为 fotomax、print100；页内同时有 Shopping 轮播、图片轮播与本地商家包，我方不在有机 H3 前 9 中。
  - `月曆訂製` 前 9 同样以产品页/系列页与礼品定制页为主。与 GSC 一致：用户点这类词预期直接看到「可买款式规格＋起订量/价格锚点＋交期＋报价入口」的落地页，PDP 结构更贴合。
  - 注意边界：核心词 HKG 均为 0 点击，位次在 24–29 区间，说明 CTR 瓶颈不只在位次，也在 SERP 富媒体与价格锚点展示——**本轮 D4 不动 title/meta/H1**（守 title 冻结与 12-22 批次观察窗），只加单变量规格—报价决策模块与指向 category 的自然内链。

### 2.2 排期拍板：排在 12-30 之后，但具体到 `2027-01-04` 清洁窗（不挤 12-30 当天）

- 已写入队列卡 `TASK-20270104-D4-CUSTOM-CALENDAR-SPEC-MODULE`：
  - `status=SCHEDULED`、`approval_gate_satisfied=false`（单变量逐字稿尚未批）、`next_check="2027-01-04"`、`owner_lane="host-manual-session"`。
  - 这样写的原因：K3 拍板了方向与排期原则，但 v2 §10/§16 要求逐字稿、写域、退出条件齐备后才放行代码；`gate=false` + `next_check` 未来日期双重保证**任何车道都不会提前自动改它**。
- 为什么不放 12-30 当天：
  1. 12-30 当天只做已获批的 W1 质量真值包，避免新旧变量混入同一观察窗。
  2. en 月曆 blog D7 节点是 `2027-01-03`（冻结保护至该节点），12-31 catalog 门与 2027-01-01 food/doujin 门集中在年初第一周，WIP 需限流；`2027-01-04`（周一）是最近的不撞 D7 落点的干净起点。
  3. 执行卡另加硬约束：PDP 与 category **不同轮改**，只动 PDP 单 URL；上线前补一次合规同地区 SERP 只读记录。

## 3. 12:05 自然窗前的两个重大运维发现与已落地处置

### 3.1 DeepSeek 官方余额只剩 ¥0.84（高危，需要 K3 尽快处理）

- 实时官方接口 `GET https://api.deepseek.com/user/balance` 实测（2026-12-28 约 11:08 +08）：
  - `is_available: true`，`total_balance: "0.84"`，`granted_balance: "0.00"`，`topped_up_balance: "0.84"`（CNY）。
  - 12-25 11:21 切换 deepseek-flash 时余额还是 **¥9.97**——不到 3 天用掉 **¥9.13**。
- 账单构成核查（按会话事件 epoch 时间 ≥ 12-25 11:21 去重实解 zstd 会话日志）：
  - 非缓存输入约 **2,011,835** tokens、缓存命中输入约 **116,858,624** tokens、输出约 **568,213** tokens。
  - 对照官方 V4.1 Flash（`deepseek-flash`）峰谷价（高峰缓存命中 ¥0.04／未命中 ¥2／输出 ¥8 每百万；闲时减半为 ¥0.02／¥1／¥4），按各事件发生时段换算与 ¥9.13 实扣量级一致。
  - 正常单轮完成的车道成本其实很低（实测 12-27 18:20 daily 一轮 38 步在闲时约 ¥0.4–0.5 量级，watchdog 一轮约 ¥0.6 量级，高峰翻倍）；烧钱大头是**卡在 `approval/asked` 的会话、多轮长上下文反复重试，以及 DSH 关闭后集中补跑导致多车道重叠轮次**。昨天已落地的「沙箱内禁 git 写」与今天注入的 402 熔断正好针对这两块浪费。
- **今天风险与已做保护**：
  - ¥0.84 处于「可能勉强够 12:05 一轮（12:00–14:00 属闲时），但之后 18:07／18:17 大概率余额耗尽触发 402」的边缘。
  - 已给缺内联提示的 daily／weekly／blog 三条内联 prompt 补入明确 402 熔断规则（`402／Insufficient Balance 立即停手：报告写 FAILED／BLOCKED 与 recovery_plan.action=request_human，直接跑 finish --verdict FAILED --reason 402 释锁，不重试 API、不改模型配置、不烧剩余余额`），并通过官方 `schedule/edit` RPC **5/5 热更新核对通过**（排程、target、lastDelivery 全部不变）。
  - **未擅自把模型切回 K3.2 Flash**：12-25 K3 明确拍板五车道用 DeepSeek 官方 `deepseek-flash`（`58e81205`），切换涉及计费归属变更，留给 K3 选择：
    - 推荐 A：给 DeepSeek 官方账户充值（建议 ≥¥30，足够五车道低耗跑 1–2 周），维持现行模型与验收脚本不变。
    - 备选 B：若不想给 DeepSeek 充值，明确授权切回 `kimi-coding / k3d2-flash`（K3.2 Flash，`cordis.patch.yml` 已有该 provider 配置）并同步更新 `dsh-provider-switch-state.json` 与 `verify-k32-natural-run.mjs` 的期望模型窗口。

### 3.2 12:05 漏跑根因：DSH 桌面没开（调度器在桌面进程里，不在后台服务里）

- 实测证据：
  - 当前 `DeepSeek Harness.exe` 主进程（PID 26492）**CreationDate = 2026-12-28 10:59:57**——是今天 10:59 才打开的。
  - 近几次投递历史：k3 12-22～12-25 准点 12:05 投递（延迟 0.0 分钟），**12-26 延迟 194.7 分钟到 15:19:40、12-27 延迟 221.8 分钟到 15:46:47**；blog 12-26 20:17 延迟 1169.8 分钟到 **12-27 15:46:48**（与 k3 相隔 0.4 秒一起放出）。而 watchdog 18:07、daily 18:17 每次都 0.2 秒内准点投递。
  - 结论：DSH 原生 `schedule` 由桌面进程内定时器执行；DSH 被关闭（退出）时，到点任务不会触发，等下午重新打开 App 时把欠账集中补发。Windows 五车道任务保持 Disabled（防双跑设计，不动），所以 DSH 不开就没人触发 12:05。
  - 另：Windows AC 电源闲置睡眠设为 600 秒（10 分钟），但近三日系统日志未见进入 S3 睡眠（Kernel-Power 42）事件；主因就是 DSH 桌面被退出。Windows 计划任务 `\ZP-ai-crawler-recheck-20261124` 处于 Ready 属历史一次性项，未改动。
- 已落地的零副作用宿主保活（不碰任何 `\ZP-*` 车道任务、绝不重复触发 lane）：
  - 新脚本 `scripts/ensure-dsh-desktop-running.ps1`（纯 ASCII 校验 0 非 ASCII 字节）：精确识别无 ` --` 参数的主 GUI 进程（避开 `--type=` 子进程与 `runner.js` 子进程），若主进程已存在则只写日志退出（实测输出 `DSH main process already running (pid=26492). No action.`，exit 0，未多拉起进程）；若不存在才 `Start-Process ... -WindowStyle Minimized` 拉起宿主 App。
  - 已在当前用户「启动」文件夹写入幂等快捷方式 `ZP-DSH-Desktop-Keepalive.lnk`（零提权创建成功，`HKCU Run` 里临时加的冗余项已清理避免重复拉起）。效果：**以后每次 Windows 登录，DSH 桌面会自动在后台常驻**，12:05 原生调度不会再因没开 App 而丢轮。
  - 另备好 `scripts/register-dsh-keepalive-task.ps1`（每日 11:50 与 17:50 双触发保活）。当前 Kimi 会话为非提升权限（`Register-ScheduledTask` 与 `schtasks /create` 均被系统拒绝 0x80070005，未擅自弹 UAC），因此 11:50 日间补拉任务需你方便时用管理员 PowerShell 跑一次该脚本即可（不跑也不影响今天 12:05——DSH 现在已在运行且今日排程指向 `2026-12-28T04:05:00Z` 即今天 12:05）。
  - 使用建议：平时不用 DSH 窗口时**最小化即可，不要点退出关闭进程**；关闭桌面 App 就会停掉原生定时器。

## 4. v2 其余门禁与 12-30 边界（防多变量混批污染）

- W1 一键包今日再测：`python scripts/apply-waterproof-w1-package.py`（默认 dry-run）**exit 0**（5 个目标文件、waterproof 3 语 body + 12 条 FAQ 答案 + CSV 源行全部锚点命中），硬时间闸仍守 `<2026-12-30` 拒写。
- TypeScript 基线：`npx tsc --noEmit --incremental false` **exit 0**（只读检查，不写 tsbuildinfo）。
- 队列中 `next_check=2026-12-30` 的其他卡（昨天刚对齐的 4 张遗留卡 + ROLLUP 同义词 + certificates 泛 FAQ + rush en/ja FAQ i18n + 5 张 WAITING_K3）全部 `approval_gate_satisfied=false` 或为 WAITING_K3。**推荐 12-30 冻解后只放行 W1 质量真值包**（单一已拍板变量包），其余 12-30 到点卡继续保持 gate=false 待 K3 单独挑选，避免一次性叠加多页多变量毁掉 12-30 之后的 D7 复测窗口。
- v2 §1.2 第一波排名卡：food（`TASK-20261229-FOOD-PACKAGING-G2-BRIDGE` 解析门 2027-01-01）、doujin（`TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE` 门 2027-01-01）均 `gate=false`；catalog（`TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION` 门 2026-12-31）`gate` 未满足。今天全部保持只读，不推进提前改页。

## 5. 今日后续观察点（不手动抢跑）

- 12:05：`ZP-k3-review` 按更新后的 prompt 自然触发。重点观察四件事：① 是否在 12:05 准点 delivery（DSH 当前在线，预期 0.2 秒内）；② 沙箱内是否零 `git` 写操作（不再出现 git approval 卡死）；③ 是否因余额 ¥0.84 耗尽触发 402 并走熔断收尾；④ 是否正常 `finish` 释锁。host 不提前手动跑它，避免与 12:05 调度撞车。
- 18:07 watchdog / 18:17 daily：若 DeepSeek 未充值，按新 402 熔断规则预期快速失败收尾并写清 `request_human`，不会空转烧钱或留死锁。

数据来源：实时官方余额接口 `https://api.deepseek.com/user/balance`（2026-12-28 11:08 实测）、`Get-CimInstance Win32_Process` 主进程 CreationDate 实测、`C:\Users\Administrator\.dsh\storages\schedule.json` deliveryHistory、`~/.dsh/sessions` zstd 会话日志按事件时间 ≥ 12-25 11:21 去重累计 usage、DeepSeek 官方 V4.1 Flash 峰谷价格表（¥0.02/¥1/¥4 闲时、¥0.04/¥2/¥8 高峰每百万 token）、`.hermes/logs/strategy-task-queue.json`、`docs/assets/2026-12-27/country-slices/hkg-query-page.csv`（实际数据末日 2026-12-25）、`docs/assets/2026-12-26/manual-serp-samples-2026-12-26.json`（诊断参考）、本地 `git ls-remote`/`git diff` 与 W1 dry-run、`tsc --noEmit` 输出。校准日期：2026-12-28；校准状态：已校准（非估算数字均来自上述实测来源；单次车道 CNY 成本为按官方单价与实测 token 的换算区间，已标区间口径）。
