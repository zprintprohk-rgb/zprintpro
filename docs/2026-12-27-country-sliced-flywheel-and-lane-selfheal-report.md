# 2026-12-27 三语带钱词首页飞轮：国家切片复盘、车道自愈修复与统一 P0 决策包

> **状态**：车道脚本修复已在本地磁盘生效（未 push）；`src/` 零改动、`strategy-task-queue.json` 零改动、队列状态未批准、无 git commit、无生产测试 POST。
> **执行依据**：`重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md`（主）与 `2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md`（辅），并兼容最新 AGENTS §0.37（主 KPI 看 GSC 四指标／带钱词排名／首页词数／关键词行数，不引入 GA4/订单数据当日常 KPI）与契约 §12（2026-12-27 新增审批死锁协议）。
> **数据来源**：① DSH `lane-runs.jsonl`（至 row 218+）、当日五车道报告、host `git log` 与取证文件 `docs/assets/2026-12-27/blog-lane-hang-forensics-2026-12-27.md`；② 12-27 18:17 `ZP-daily-content` 拉取的 GSC bundle `docs/assets/2026-12-27/`（property/page/query×page CSV，`query×page` SHA-256 `6741a6514ebac406f4d8a8aeb499aa66bbf693c3061e4d034f09983911f7c38b`）；③ 本轮通过 GSC 官方 Search Analytics API（只读 `webmasters.readonly`）实时拉取的 `country=hkg / jpn / usa` 过滤切片（原始 CSV 存 `docs/assets/2026-12-27/country-slices/`，SHA 见下）；④ 本轮本地源码审计与线上 HTML 串行 GET（UA `ZP-TruthAudit/1.0`）；⑤ 并发复现压测与自检脚本实跑输出。
> **校准状态 / 日期**：校准日期 **2026-12-27**。GSC 12-27 bundle 请求窗 `2026-11-29..2026-12-26`，实际数据末日 **`actual_data_end=2026-12-25`**（27 个有效数据日 `2026-11-29..2026-12-25`）。国家切片同取 `2026-11-29..2026-12-25`，三个国家 `date` 维度实测均有 27 天数据（min 11-29、max 12-25）。**口径三条铁律**：(a) GSC 点击／曝光不是询盘、订单或营收；(b) `country` 是搜索者所在国家，不是语言 `locale`；(c) GSC API 的 query 明细行会省略匿名低频查询，因此「某具体有行查询的曝光/点击/位次」精确，但「所有查询相加」只是可见子集，不能当国家总量（国家总量只认 `date` 维度）。此外 API `query+page` 默认 `aggregationType` 与日导出 CSV 略有差异（如 `月曆訂製` HKG 339 vs 全站 CSV 318），主承接页与排序不受影响，绝对行数差异已如实标注。

---

## 0. 一页给 K3 的核心结论

1. **过去 24 小时最大的卡点是“投递延迟 → 并发锁/preflight 冲突 → 沙箱 commit approval 死锁”三连，不是 DeepSeek 欠费，也不是模型能力问题**。
   - 12-26 20:17 的 blog 排程延迟 **1170 分钟**、直到 12-27 15:46:48 才投递；12-27 12:05 的 k3-review 延迟 **222 分钟**、在 **15:46:47** 几乎同一秒投递。两车道撞车：blog 抢锁完成内容与 guard 后卡在 `danger-full-access` commit 的 `approval/asked`（MSYS signal pipe）；k3-review 在 preflight 因 `build-coordination-board` 失败（`WinError 32` 共享冲突 + GBK 解码 UTF-8 报错）exit 10 BLOCKED。
   - 按新契约 §12 与 K3“3 天没部署要继续推进”指令，host 透明接管 blog 已验证内容（commit `5235bdab`，17:18 push、17:21 CF success、线上探针 PASS，`5fa53389` 已把月曆卡记为 `DONE_DEPLOYED`）。15:50 挂起的那条 blog approval **现在只需 K3 在 DSH 桌面端拒绝（reject）或忽略**，**不要再点批准**（内容已上线，再批准只会让空 commit / finish 逻辑空跑）。
   - **本轮已根治 preflight 层面的两致病因子**（改前 8 并发 7 个报错，改后 12 并发进程＋并发读线程 12/12 exit 0、0 读撕裂、0 临时残留，详见 §2），直接保障下一自然窗（12-28 12:05 k3-review、18:17 daily）在本地磁盘上跑修复版脚本。沙箱 commit approval 死锁属 DSH 沙箱与权限设置问题，按契约 §12 与 host 机制处理，未擅自改 prompt 或绕钩子。
2. **用 GSC `country` 过滤把“语言站”还原成“目标国家用户”后，流量重心极其清晰**：27 天全站共 **529 次点击**，其中**香港用户贡献 385 次（72.8%）**、CTR 1.64%、平均排名 20.92；日本用户 **60 次（11.3%）**、CTR 1.07%；美国用户 **21 次（4.0%）**、CTR 0.46%、平均排名 17.56。**香港市场是点击主引擎，而美国 en 市场 27 天仅 21 次点击**。
3. **香港带钱词的词↔页对应揭示三类真问题（不是简单“多写标题”）**：
   - **页内真值冲突直接拖累承接**：`戶外貼紙` 香港用户 **481 曝光 0 点击**，主行 `waterproof-stickers` PDP 163 曝光 @**18.17**（第 2 页头部）——但该页同时显示 4 种单价、3 种耐候寿命。这类页修好真值比盲目改 title 更有价值。
   - **近义词／异体字路由分裂**：`月曆印刷`（759 曝光，PDP 325 @24.14 为主）与异体字 `月歷印刷`（300 曝光，主落 **category/calendars** 114 @29.21，PDP 99 @31.86，另有 4 篇 Blog 分走 87 曝光）把同一搜索需求拆到不同页型；泛海报词 `海報印刷`（422）与 `印海報`（389）主落 **A2 尺寸 SKU**（`a2-posters` 90@35.82 / 83@29.43），而 `poster 印刷`（313）主落 `category/posters`（76@30.3），泛词被尺寸子 SKU 分走且全在 3–4 页。
   - **商业意图词被 Blog 吞掉且卡在 40–52 名**：`易拉架`（200）＋`易拉架印刷`（219）共约 419 香港曝光主落 Blog `roll-up-banner-printing-guide`（@43–52）；对应 PDP `roll-up-banners` 的 H1 只有「易拉寶」没有「易拉架」。队列里早有修复卡 `FIX-20261126-ROLLUP-NAMING-ALIGNMENT`，但它 **`SCHEDULED` 卡在 2026-11-27、`owner` 写成 `"ZP-weekly-meta → ZP-daily-content"` 交接字符串**（车道按单车道 `owner_lane` 匹配永远匹配不上）。
4. **美国 en 用户搜索习惯**：可见曝光高度集中在**尺寸信息词与长尾商业词**，且 **USA 用户在 GSC 可见 query 明细行里对 en213 固定钱词贡献的可见点击为 0**（注意全站 USA 属性总点击 21，其余 18 次点击来自 GSC 省略的匿名查询，不能反推为 0，但可见头部词确实零点击）。最突出的美国机会与警示：
   - `small batch stickers`（USA 58 曝光，PDP 主行 55 @**8.62**）＋`small batch sticker printing`（21 曝光主行 20 @**6.75**）**已在美国第 1 页却 0 点击**——但 small-batch 处于既有 HOLD 保护，**只建议查美国 SERP 摘要与价格竞争力，严禁擅自改 title**。
   - `peel and stick posters wholesale`（USA 49 曝光，主行 PDP @**42.04**）与同 PDP 的短词 `adhesive posters`（USA 18 曝光 @9.0）位次差 33 位，B2B 批发限定词严重靠后；按 v2 维持 adhesive 的 A→B 学习依赖，不抢跑独立卡。
   - `china catalog printing`（USA 58 曝光 → Blog @12.98）与 `catalogue printing china`（USA 39 曝光 → PDP @25.15）按拼写分落 Blog 与 PDP，正好由既有 catalog 卡（12-31 到期）处理，不重复建卡。
   - `buy custom book reports`（USA 18 曝光 @1.0、0 点击）确认是**买读书报告代写的错位意图**，建议标 `INTENT_MISMATCH` 排除出 CTR 改写池。
5. **日本用户事实**：`ステッカー印刷`／`シール印刷`／`ラベル印刷`（含空格变体）在 GSC **全球及日本切片均无可见行**——我们 ja 贴纸的可见流量完全靠 `小ロット` 长尾词撑着，裸行业大词尚未建立可见排名。`透明ステッカー` 日本用户 21 曝光、主行 @**2.81**、**0 点击**（日本本地用户同样高位零点击，支持 SERP 购物／DIY／价格分流诊断）。日本可见曝光最大的簇其实是 **`教材` 教材印刷簇**（90/86/76/75 曝光落在 `textbooks` PDP @40–50），属长期权威与选题结构问题，不适合当速赢。
6. **诚实重排 P0 修复优先级（PM 视角）**：
   - **pet-food Blog 当前 page 维度只有 1 次曝光、1 次点击**（zh-hk；en/ja 未进 page 列表）。它的价值是**去掉假认证/坏 HTML 的合规排雷**，**不是流量杠杆**。`pet 貼紙`（8+5 曝光）指的是 **PET 塑料材质**并落 `transparent-stickers`，与宠物无关。
   - **真流量页在 `waterproof`（zh PDP 351 曝光 5 点击，`戶外貼紙` 香港 481 曝光）与 `removable`（zh PDP 385 曝光 2 点击）以及季节正当时的 `custom-calendars`（zh PDP 813 曝光仅 3 点击）**。
   - 已合并昨天我们的审计与今天 host 的审计，产出**一份不冲突的 v2 统一逐字批准稿** `docs/2026-12-27-unified-p0-verbatim-approval.md`（修正昨天稿中只链 MOQ-10 贴纸、漏掉食品标签 SKU `fruit-food-label-stickers`（500 起）的问题；去掉所有「無殘膠/residue-free」锚文本表述；新增可选 `fruit-food` meta 去 `**` 项 P0-Fm）。所有稿仍按 v2 与 12-30 D7 冻结约束**等 K3 批准后再动 `src/`**。

---

## 1. 近 1 天执行日志与定时任务结果复盘

### 1.1 五车道与 host 事实时间线（2026-12-26 晚 → 2026-12-27 18:20）

| 时间 (+08) | 事件 | 事实证据与判读 |
|---|---|---|
| 12-25 19:26 | `ZP-weekly-meta` 清理 selftest 残留目录触发 `approval/asked` 后冻结 | 12-26 15:19 被记 stale-lock recovery FAILED（row 210）；host `40da3cf4`（12-26 15:51）已修 selftest 临时目录与 verifier EPERM。下一自然窗 `2027-01-01 19:23`，**不补跑** |
| 12-26 18:17 | `ZP-daily-content` 12-26 自然轮 | `NO_OP completed`，四步 GSC 链 exit 0，合法通过（watchdog 报告已核 `VERIFIED_PASS`） |
| 12-26 20:17（原排程） | blog 周窗排程未准时投递 | DSH schedule 实际 **12-27 15:46:48** 才投递，延迟 **1170 分钟**（DSH 桌面/宿主休眠或调度延迟，非 402） |
| 12-27 15:46:47–15:46:54 | blog 与 k3-review **同一秒级并发投递与 start** | k3-review 原定 12:05（迟到 222 分钟）。k3 preflight `build-coordination-board` 子进程 exit 1、伴随 GBK `UnicodeDecodeError`；k3 `lane-bus start` 返回 exit 10，按契约停手，15:48:25 `finish --verdict BLOCKED` 并释锁检查（未持锁）。同日 15:47:23 手动直接重跑 builder 却 exit 0（111 tasks）——典型瞬时并发文件冲突而非数据坏档 |
| 12-27 15:49–15:50:22 | blog 完成 `calendar-printing-guide` 尺寸模块并通过 guard | `single-blog-module-guard.js` PASS、`JSON_PARSE=PASS`、`META_UNCHANGED` true；15:50:22 在 pwsh「Commit staged delivery outside sandbox」发起 **`approval/asked`（danger-full-access，原因：pre-commit 在 workspace-write 沙箱内无法创建 MSYS signal pipe）→ 无应答冻结** |
| 12-27 16:59–18:15 | host 取证、接管上线、写 §12 协议与 R3 审计 | `6f3f611f` 审计与取证 → K3 指出 3 天未部署 → `8c09b1f5` 记录接管决定 → `5235bdab`（17:17）提交 staged 7 文件 → 17:18:43 push（合并 25 commits 为 1 次 CF build）→ **17:21:38 CF success** → 线上探针 PASS（title 未变、FAQPage/Article/BreadcrumbList 齐、首页 3 语 200）→ `5fa53389` 卡置 `DONE_DEPLOYED` → `26907c64` 落 D7 基线 → `86bcabe8` 冻解计划与 K3 决策清单 → `af287375` 补 waterproof/removable 冲突矩阵与 D4 页型 → `797e6cd4` 用 12-27 GSC 刷新 R2 基线（仅窗口滚动，无结构变化） |
| 12-27 18:07–18:10 | `ZP-cron-watchdog` 自然轮 | `PARTIAL`：自动回收 blog 陈旧锁写真实 **row 216 FAILED**（不能改写成 OK）；确认 CF success 与 k3 BLOCKED；提出部署连续性监控 |
| 12-27 18:17–18:19 | `ZP-daily-content` 自然轮 | 合法 `NO_OP completed`（start exit 0、无重复幂等 key、锁正常释放）；12-27 四步 GSC 链全部 exit 0，产出新 bundle SHA `6741a651…`；明确 12-30 冻解前继续只读，不抢跑 host 已接管卡 |

### 1.2 队列（queue）里能直接执行的钱词卡现状（只读盘点）

`strategy-task-queue.json` 共 100 卡：`DONE` 46、`SCHEDULED` 22、`WAITING_K3` 10、`BLOCKED_INFRA` 6、`DONE_DEPLOYED` 6、`READY` 5、`CLOSED_*` 5。5 张 `READY` 卡的 `approval_gate_satisfied` 均为 `None` 且多数受 12-30 D7 冻解约束——所以 **daily 连续 `NO_OP` 符合 v2 与 D7 规则，不是车道偷懒**。

但队列治理存在 3 个可被 K3 一句话清理的结构性堵点（本轮**未改 queue**）：
1. **4 张 `SCHEDULED` 卡 `next_check` 已过期**（早于 12-27）：`GEO-20261103-AI-PROBE-S1`（11-03，owner `ZP-gsc-feedback`——该车道已不在 5 车道内）、`REVIEW-20261101-MONTHLY`（11-01，owner `ZP-monthly-matrix`——非现役 5 车道）、`FIX-20261126-ROLLUP-NAMING-ALIGNMENT`（`next_check` 为 `"2026-11-27 weekly 19:23"`，owner 为 `"ZP-weekly-meta → ZP-daily-content"`）、`TASK-20261225-WEEKLY-FIXED-SET-AND-GEO-GSC`（`next_check=2026-12-25`，随 12-25 weekly FAILED 未闭合）。前两张挂在非现役车道名下永远不会被 5 车道领走；rollup 卡的复合 owner 字符串也永远过不了 `owner_lane == 本车道` 过滤。
2. **10 张 `WAITING_K3` 中有 7 张 `next_check` 停在 `2026-12-15`**（已过期 12 天），问题涉及 rush 真值、small-batch、removable、证书、首页 HK 词等。
3. **真实带钱词需求与既有卡错位重叠风险**：host 新增的 12-31 waterproof 桥接卡 `TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE`（SCHEDULED、gate=False）写范围是「防水 vs 可移应用边界模块」，而我们 W1 修的是「价格/年限/材质/假声明真值」——两者目的不同但落在同一 URL。**若两批同时或紧挨着改同一 URL，会把 `quality_repair_package` 与排名桥接变量混在一起**。建议把顺序定为：**先批 P0 真值修复上线验收 → 再另开干净窗跑 12-31 桥接卡（或要求 12-31 卡开工前先读 P0 探针记录并刷新基线）**。

---

## 2. 本轮已完成的递归自进化工程修复：preflight UTF-8 与 board 并发原子写

### 2.1 根因实证（改前复现 + 源码链闭合）

1. **共享 `.tmp` 文件并发冲突**（`scripts/build-coordination-board.py` 原 `main()`）：
   - 原代码写死 `temp = output + ".tmp"` 后 `os.replace(temp, output)`。多车道同时 start 时，进程 A 的 `os.replace` 把 `.tmp` 搬走，进程 B 打开/替换同一个 `.tmp` 立即冲突。
   - **改前压测实测**：8 个并发进程跑同一输出 → **7 个 exit 1**，stderr 为 `PermissionError: [WinError 32] 另一个程序正在使用此文件，进程无法访问。: '...board.json.tmp' -> '...board.json'`。
   - 附带小 bug：`rel(repo, output)` 在 `--output` 与 `repo` 不同盘符时抛 `ValueError: path is on mount 'C:', start on mount 'F:'`（压测中 1 个进程命中）。
2. **GBK 解码 UTF-8 stderr ＋ 异常类型漏捕 ＋ 真错误被吞**（`scripts/lane-preflight.py`）：
   - 项目 Python 脚本均 `sys.stderr.reconfigure(encoding="utf-8")`，中文 Windows 系统错误（如 `另一个程序正在使用此文件`）输出的是 **UTF-8 字节**。
   - `lane-preflight.py` 调用 builder / strategy-feedback / lane-status / git 时用裸 `text=True`（Windows 默认 GBK `cp936`）解码 → 抛 `UnicodeDecodeError`；而 `UnicodeDecodeError` 继承自 **`ValueError`**，不在 `except (OSError, subprocess.SubprocessError)` 内！
   - 即使 builder 正常返回 exit≠0，`board_detail` 也写死 `output suppressed`，丢弃 stderr，导致事后无法一眼定位 WinError 32。

### 2.2 修改内容（仅非 `src/` 车道脚本；未 commit、未 push，本地磁盘已生效）

- **`scripts/lane-preflight.py`**：
  - 新增 `run_utf8()`（统一 `capture_output=True, text=True, encoding="utf-8", errors="replace"`）与 `compact_tail()`。
  - 4 处子进程调用（git branch、lane-status refresh、strategy-feedback、build-coordination-board）全部改走 `run_utf8()`；异常捕获补 `ValueError`；失败 detail 附带压缩后的 stderr/stdout 尾部（≤300 字符），不再只写 `output suppressed`。
- **`scripts/build-coordination-board.py`**（本地未跟踪文件，见下方重要提醒）：
  - 新增 `atomic_write_json()`：同目录 `tempfile.mkstemp()` 唯一临时文件（`.coord-board-*.tmp`），`finally` 清理残留；`os.replace` 遇 Windows `PermissionError` 做 8 次递增退避重试（总计约 3.6s 上限内，远低于 120s timeout）。
  - `rel()` 捕获跨盘符 `ValueError` 回退绝对路径。
- **新增自检脚本 `scripts/selftest-lane-board-preflight.py`**（幂等、不拿真锁、不写总线、自清理临时目录、无需提权审批）。

### 2.3 自检与验收结果（实跑通过）

```text
$ python scripts/selftest-lane-board-preflight.py
- AST 检查：lane-preflight.py 内全部 subprocess.run 调用点 100% encoding="utf-8" + errors="replace" → PASS
- UTF-8 中文 WinError stderr 实解码：原文完整保留，不再丢 stderr；反证同字节序列 strict GBK 解码必抛 UnicodeDecodeError → PASS
- 并发压测：12 个真实子进程并发替换同一 board.json + 1 个后台线程持续读取该文件：
    exit 0 = 12 / 12
    reader 读到半截 JSON / 文件丢失错误 = 0
    残留 .tmp 文件 = 0
- 自检临时目录自清理：无残留（不产生 weekly 那种清理提权审批死锁）
$ python scripts/build-coordination-board.py --repo F:/zprintpro-nextjs --date 2026-12-27
{"ok": true, "tasks": 111, ...}  exit 0（未触碰 lane.lock 或总线）
```

- **备份与防丢**：`scripts/build-coordination-board.py` 被 `.gitignore` L200 的 `scripts/build-*.py` 规则忽略（从未入库），这本身是个隐患——换 worktree 或重装环境会缺这个 preflight 必需文件。为避免 hook 全库 `check-encoding.js --fix` 改动他人脏文件，本轮**未执行 git commit**。已把补丁与两个完整脚本副本存到 `docs/assets/2026-12-27/preflight-fix-backup/`（`lane-preflight.patch`、`build-coordination-board.py`、`selftest-lane-board-preflight.py`）。**建议 host 后续显式在 `.gitignore` 加 `!scripts/build-coordination-board.py` 并单独提交这 3 个脚本（本地攒批 push），防止任何会话 checkout 把本地修复冲掉**。在此之前，本地 `scripts/` 中的修复对后续在本机启动的 DSH 车道立即生效。

---

## 3. 目标国家真实用户切片（country=hkg / usa / jpn）——语言站 ≠ 国家市场

### 3.1 三国总量（`date` 维度，含匿名查询点击，27 天 `11-29..12-25`）

| 国家过滤 | 属性总点击 | 属性总曝光 | CTR | 加权平均排名 | 占全站总点击（529）比例 | query 明细行可见点击合计（子集口径） |
|---|---:|---:|---:|---:|---:|---:|
| **香港 `country=hkg`** | **385** | **23,454** | **1.6415%** | **20.92** | **72.8%** | 56（仅覆盖约 14.6% 点击，其余为匿名省略查询） |
| **日本 `country=jpn`** | **60** | **5,596** | **1.0722%** | **23.91** | **11.3%** | 6（可见行覆盖约 10% 点击） |
| **美国 `country=usa`** | **21** | **4,608** | **0.4557%** | **17.56** | **4.0%** | 3（可见行覆盖约 14% 点击） |

（全站 12-27 bundle property 维度 27 天总量：529 点击 / 41,922 曝光 / CTR 1.2619% / 平均排名 20.22。三国合计点击 466，其余 63 来自其他国家和地区。）

**固定集 KPI 对照（同一固定成员，官方 `query_weighted_position ≤10` 公式在国家切片上复算）**：

| 固定集 | 全球官方 `T1_le10`（12-27） | 目标国家切片内 `wpos≤10` | 说明 |
|---|---:|---:|---|
| zh126 | 18 | HKG **16**（observed 122，可见行点击 12） | 与全球 18 差距小；另有固定词在香港内靠多页加权略高于 10，属口径与地域共同影响 |
| en213 | 11 | USA **12**（observed 90，可见行点击 **0**／可见曝光 1,153） | 全球 en213 的 2 次可见点击并非来自美国切片；USA 用户另有 18 次匿名查询点击不计入词明细 |
| ja12 | 2 | JPN **2**（observed 12，可见行点击 0／曝光 428） | 一致 |

原始文件与 SHA-256（均在 `docs/assets/2026-12-27/country-slices/`，CSV 回读复算 `csv_recount_agrees=true`）：
- `hkg-query-page.csv`（1,575 行）SHA `0ebcb0aad25276419086570b5b7852aaf19e427817f3264ceb6be210c6d6e3c2`
- `jpn-query-page.csv`（520 行）SHA `7f3d54cb452b4c904fc225658087c38b1a402e6b5fd893f3fe474849787396f2`
- `usa-query-page.csv`（646 行）SHA `351146974f05a864bff1bdb2b50916e113176367802280775f52036ddcd419ff`
- 国家总量与固定集复算：`property-by-country.json`、`fixed-set-by-country-kpi.json`、`query-only-summary.json`、`country-slices-summary.json`；拉取脚本 `docs/assets/2026-12-27/fetch_country_slices.py`（纯只读 GSC API）。

### 3.2 zh-hk 香港用户：重点行业大词／带钱词“词↔页”精确对应（HKG 真实用户）

| 香港搜索词 | 香港可见 曝光/点击 | 主承接页（主行 曝光@位次） | 同词其它主要承接页 | 词页诊断与优先级 |
|---|---:|---|---|---|
| `月曆印刷` | **759 / 0** | `/zh-hk/product/custom-calendars/`（PDP）**325 @24.14** | `category/calendars/` 245 @39.83；Blog `calendar-printing-guide` 147 @44.58；`corporate-calendar-customization-2027` 35 @71.86 | 正值 2027 月曆采购季！PDP 是香港用户最大主行且位次优于 category，但仍在第 3 页（@24.14）→ **D4 建议 PDP 为主候选，页型仍按 v2 走冻解后 K3 终裁** |
| `月歷印刷`（异体「歷」） | **300 / 0** | `/zh-hk/category/calendars/` **114 @29.21** | PDP `custom-calendars` 99 @31.86；Blog `calendar-printing-guide` 71 @45.41；Blog timetable 8 @18.38；另两篇 Blog 各 2/6 | **异体字分流实锤**：`月曆` 主落 PDP、`月歷` 主落 category、另有 4 篇 Blog 分摊。D4 方案必须同时处理两个异体字变体，不能只管 `月曆` 一个写法 |
| `訂制月曆` / `月曆訂製` | 133 / 0；339 / 0 | PDP `custom-calendars` 74 @29.45；PDP 197 @27.87 | `category/calendars` 30 @57.3；83 @47.76 | 两个主变体词都以 PDP 为主行，位次 27–29（第 3 页）。季节性窗口优先于泛长尾 |
| `戶外貼紙` | **481 / 0** | `/zh-hk/product/waterproof-stickers/` **163 @18.17** | （query×page 多页分摊，总加权位次更低） | **第 2 页顶部的真钱词**（全球口径被稀释成 @40.99，但香港用户主行是 @18.17）！直接连接 P0-W1 防水真值修复 → 再另窗跑 12-31 `戶外貼紙` 桥接卡 |
| `可移貼紙`（12-27 全局口径） | 90（全局）/ 0 | `/zh-hk/product/removable-stickers/` 主行 63 @13.1（全局） | — | 页级 385 曝光 2 点击 @24.94；removable 有「無殘膠」绝对词待 K3 拍（见 §5.3），对应既有 `P1-20261208-ZH-REMOVABLE-STICKERS`（`WAITING_K3`） |
| `海報印刷` | **422 / 0** | `/zh-hk/product/a2-posters/`（A2 尺寸 SKU）**90 @35.82** | 跨 8 个页面分摊（含 `category/posters`） | 泛词主落 **A2 特定尺寸 SKU** 且在第 4 页。查内链：`category-seo-content.ts`、首页 `MainCategoryEntry.tsx`、Footer、rush 页的大锚文本 `海報印刷` 多数已指 `category/posters/`，但 SKU 内容里「量販標準規格回落 A2 海報」与导航权重仍把权重分给 a2 → **需只读 SERP 确认 Google 更偏好类目还是单品后，再由 K3 终裁主承接，不盲目互改** |
| `印海報` / `poster 印刷` | 389 / 0；313 / 0 | `印海報` 主落 `a2-posters` 83 @29.43；`poster 印刷` 主落 `category/posters` 76 @30.3 | 均多页分摊 | 同簇 3 种写法主承接页不一致、位次全在 29–36，典型的多页竞争信号。页级：`a2-posters` 672 曝光 2 点击 @20.15；`category/posters` 419 曝光 4 点击 @31.67 |
| `食品包裝印刷` | **393 / 0** | `/zh-hk/product/food-boxes/` **193 @14.66** | Blog 等分摊（页级 food-boxes 887 曝光 3 点击 @19.28） | 香港用户主行已进第 2 页（@14.66），是 **G2 冲首页的优质既有对象**；但须遵守既有卡 `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE`（SCHEDULED、gate=False、`next_check=2027-01-01`）与 12-30 冻解约束，不提前改 |
| `食品包裝訂製` / `食品印刷` / `包裝盒印刷` | 202/0；193/0；193/0 | 均主落 `food-boxes` PDP（104@21.77；99@18.31；90@25.44） | 部分落 category | 全部集中由 `food-boxes` 单一 PDP 承接（页型一致，无页型分裂），但位次集中在 18–25，适合冻解后沿用既有 food 卡体系冲 G2 |
| `包裝盒訂製` / `紙盒印刷` | 372 / 0；193 / 0 | `category/packaging` 201 @32.6；74 @45.3 | `包裝盒印刷` 又主落 food-boxes PDP | category/packaging 页级 **766 曝光 0 点击 @37.22**——大曝光、0 点击、深位次，且与 food-boxes 分抢包装盒词，后续冻解后需归簇分工（本轮不动作） |
| `紙袋印刷` / `印刷紙袋` / `訂做紙袋` | 354/0；265/0；208/0 | 全部主落 `/zh-hk/category/paper-bags/`（160@30.95；113@36.57；173@26.93） | 多页分摊但主行一致 | **页型归一做得好**的正面样本：问题是整簇位次在 27–37 第 3–4 页。页级 769 曝光 2 点击 @26.28。走权威性＋类目深度＋内链，不换承接页 |
| `貼紙印刷` | **252 / 0** | `/zh-hk/category/stickers/` **117 @44.42** | 多页分摊（页级 category/stickers 534 曝光 2 点击 @49.44） | 行业大词在第 5 页，短期非速赢，先保 waterproof／removable／小批量等子类首页词 |
| `易拉架` / `易拉架印刷` | **200 / 0；219 / 0** | 主落 Blog `roll-up-banner-printing-guide`（101@43.22；93@52.39） | 少量落 `roll-up-banners` PDP（PDP 对该族几乎无可见主行） | 商业词被 Blog 吞且卡 4–5 页。PDP `roll-up-banners` H1 只有「易拉寶」（title `展示易拉寶 防水...`），与搜索词「易拉架」不对口。既有卡 `FIX-20261126-ROLLUP-NAMING-ALIGNMENT` 自 11-27 起过期卡死（owner 复合字符串），建议 K3 清理队列后明确由谁做哪一变量 |
| 其它大曝光参考 | 書刊印刷 328/1（main category/books 128@54.63）、宣傳單張印刷 319/0（main category/flyers 147@38.85）、膠裝書印刷 160/0（Blog book-buying-guide 61@52.66）、騎馬釘印刷 211/0（Blog saddle-stitch guide 57@46.39） | — | — | 书刊／单张／骑马钉／胶装书的大词也多被 Blog 或深页承接在 38–55 位，属于结构性中期工程，不应挤占 12-30 后首批 2–3 个独立 URL WIP 额度 |

### 3.3 en 美国用户：搜索习惯与品类关键词“词↔页”对应（USA 用户）

| 品类 | 美国搜索词（用户习惯特征） | USA 可见 曝光/点击 | 主承接页（主行 曝光@位次） | 对比／洞察 | 动作建议 |
|---|---|---:|---|---|---|
| 贴纸小批量 | `small batch stickers` / `small batch sticker printing`（美式简洁小批量） | 58 / 0；21 / 0 | `/en/product/small-batch-stickers/` 主行 **55 @8.62**；20 @**6.75**（均第 1 页） | 页级该 PDP 206 曝光 0 点击 @12.60。**美国第 1 页却零点击**，最可能是 SERP 摘要/价格锚点与本土卖家吸引力差距 | small-batch 在 HOLD／`P1-20261208-EN-SMALLBATCH-NEARP1` `WAITING_K3` 保护中 → **只做只读美国 SERP 摘要与报价竞争力核查，不改 title** |
| 贴纸材质/大词 | `waterproof stickers`、`custom waterproof stickers`、`custom stickers` 等裸词 | 在 USA 跟踪列表**无可见行或极低**（未出现在有可见行的 tracked 集合） | — | 美国用户对裸头部大词我们几乎无可见展现 | 不强攻裸大词，先做有主行可见度的长尾 |
| 可移/自粘海报 | `peel and stick posters wholesale` / `... supplier` | **49 / 0**；24 / 0 | `/en/product/adhesive-posters/` 主行 **49 @42.04**；24 @41.5 | 同 PDP 短词 `adhesive posters`（USA 18 曝光）却在 **@9.0**；页级 344 曝光 0 点击 @26.19 | 加 wholesale/supplier 后位次从 9 掉到 42，说明 B2B 批发意图相关性/页面信任信号不足。**遵守 v2 adhesive A→B 学习依赖，不独立开卡** |
| 画册印刷 China | `china catalog printing` vs `catalogue printing china`（美式 China 词序 vs 英式 catalogue 词序） | 58 / 0；46 / 0（另有 `catalogue` 39 / 0） | `china catalog printing` 主落 Blog `catalog-printing-china-supplier-guide` 50 @12.98；`catalogue printing china` 主落 PDP 20 @25.15 | 同一 PDP 页级 catalog Blog 224 曝光 0 点击 @18.47；Blog 在美式主词上更强（@12.98） | 直接由既有 `TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION`（12-31 到期，owner `ZP-k3-review`）处理，不新建卡 |
| 同人志印刷 | `doujinshi printing` / `doujin printing` | 72 / 0；3 / 0 | `/en/product/doujinshi-printing/` PDP 61 @**12.89**；3 @7.67 | 页级 doujinshi PDP **265 曝光 3 点击 @12.61**——它是 en 少数有真实点击的钱词页！美国可见词主行在第 2 页顶（@12.89） | 已有 `TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE`（SCHEDULED、next_check 2027-01-01），按既有卡门控执行，不重复建卡 |
| 书籍/食品盒 | `food grade boxes supplier`、`school exercise book printing` | 1 / 0（USA 对该词可见仅 1）；21 / 0（exercise-books 20@11.05） | food-boxes 页级 45 曝光 0 点击但平均位次 **8.00**（小样本长尾第 1 页） | 页级平均位次 8.0 会掩盖“主词量小”的事实，不能拿 page avg position 宣称食品盒大词进首页 | 保持精确到 query×page 的评价方式 |
| 月曆尺寸（信息→商业桥） | `calendar sizes` / `standard calendar size` / `best paper for calendar printing` | 68/0；59/0；21/0 | 前两者主落 **`calendar-printing-guide` Blog**（40@15.9；32@11.0）；后者同 Blog 21@2.14 | `how big is a standard wall calendar`（39 曝光）主落另一篇 `calendar-sizes-print-reference`（32@46.06）→ **两篇尺寸 Blog 互抢尺寸意图** | **host 今天刚上线的 `calendar-printing-guide` 尺寸模块正对 `calendar sizes`（68 曝光）和 `standard calendar size`（59 曝光）这两个美国主力查询所在页**！建议 D7（2027-01-03）复测时把这两词在该页的具体 query×page 位次与曝光列为一等观测指标（当前预注册卡已存在，只需观测时点名这两词） |
| 错位警示 | `buy custom book reports` | **18 / 0** | `/en/product/perfect-bound-books/` **18 @1.00** | 美国用户同样第 1 名 0 点击，进一步坐实“代写书评”意图错位 | 队列治理时标 `INTENT_MISMATCH` 排除 CTR 池（需 K3 批准改 queue） |

### 3.4 ja 日本用户：裸行业大词缺席与 7 个保护词真值

- **裸行业大词缺席（全球 CSV 与 JPN CSV 双重核实）**：`ステッカー印刷`、`シール印刷`、`ラベル印刷`、`ラベル 印刷`、`ステッカー 印刷` 在 GSC **均无可见 query×page 行**。ja 贴纸的可见曝光高度依赖 `小ロット`（小批量）修饰词长尾：`ステッカー印刷 小ロット ロゴ`（19）、`ステッカー印刷 小ロット`（18 曝光但主行 small-batch PDP 在**另一个词行上 @26.44**——注意：裸组合 `ステッカー印刷 小ロット` 18 曝光位次 26.44，而空格分隔的 `ラベル 印刷 小ロット` 主行位次却 7.97，词形差异导致位次差异巨大，不要把它们当成同一个词！）。
  - 校正提醒：上段 `ステッカー印刷 小ロット`（18 曝光 @26.44）与 `ラベル 印刷 小ロット`（JPN 72 曝光，主行 68 @7.97）是**两个不同 query**，前者在小批量 PDP 上其实排第 26 名而非第 8 名。此前只看 `ラベル 印刷 小ロット` 容易产生“小批量贴纸词已进前 10”的错觉，精确到每个 query 字符串看就清楚了。

| ja 关键词（JPN 日本用户） | JPN 可见 曝光/点击 | 主承接页 | 主行 曝光@位次 | 判读 |
|---|---:|---|---|---|
| `ラベル 印刷 小ロット` | 72 / 0 | `/ja/product/small-batch-stickers/` | 68 @7.97 | 日本本地用户位次第 8，0 点击；SERP 低价与 1 枚锚点竞争强 |
| `ステッカー印刷 小ロット ロゴ` | 19 / 0 | `/ja/product/small-batch-stickers/` | 19 @10.89 | 日本切片已略超 10（与全球 10.63 同向波动） |
| `ステッカー印刷 小ロット`（紧连无空格） | 全球 18 / 0 | `/ja/product/small-batch-stickers/` | 18 @26.44（全球口径） | 同义不同分词位次差 18 名——说明 PDP 对该紧凑词形相关性弱，不是全局第 8 |
| `型抜きステッカー` | 20 / 0 | `/ja/product/die-cut-stickers/` | 20 @6.90 | 第 1 页保护词 |
| `透明ステッカー` | 21 / 0 | `/ja/product/transparent-stickers/` | 21 @2.81 | 日本用户同样第 3 位 0 点击（页级 36 曝光 0 点击 @3.58）；先查 SERP 功能与 DIY 意图，不改 title |
| `食品パッケージ 製作` / `パッケージ 印刷 食品` | 12/0；11/0 | `/ja/product/food-boxes/` | 12 @7.25；11 @5.00 | 日本切片曝光略小于全局 ja（部分来自非日本日语搜索者） |
| `防水ステッカー` | 32 / 0 | `/ja/product/waterproof-stickers/` | 32 @14.25 | G2 观察，必须等中文 waterproof P0 真值修复验收后再考虑日语排名窗 |
| 日本曝光最大簇 `教材` 系：`教材 テキスト印刷`(90)、`教材 印刷製本`(86)、`教材 印刷`(76)、`教科書 印刷`(75) | 合计约 327 / 0 | `/ja/product/textbooks/` | 主行位次 **40.1–49.9**（页级 512 曝光 0 点击 @51.85） | 日本可见曝光最大的单一簇，却全员卡在第 4–5 页。这是 ja 真正的“行业大词量级”机会，但难度高、非近期快赢，建议列入 1–2 月中期 ja 权威与教材落地页专项预研（只读立项，不在本轮开写） |

---

## 4. D4 月曆最新判断（基于 HKG 国家切片 + host 已上线 en 模块）

1. **香港用户是月曆词的主要人群**：HKG `月曆印刷` 759 曝光（全站 CSV 该词 764 曝光，几乎全部来自香港）0 点击，PDP 主行 325 @24.14 对比 category 245 @39.83——在真实香港数据上，**PDP `custom-calendars` 作为主承接候选的地位比此前更稳**。但位次 @24 仍在第 3 页，仅靠页型二选一不够，还需要规格/尺寸/装订/数量/年度档期的商业内容深度与内链权重（正是 v2 §539 指定的要素）。
2. **D4 方案必须把异体字 `月歷印刷`（HKG 300 曝光）一起纳入承接一致性检查**：目前 `月歷印刷` 主落 category（114@29.21），PDP 只有 99@31.86，另有 4 篇 Blog 分走约 87 曝光。若 K3 终裁选 PDP，应该让两个变体的内链锚与规格入口都指向同一主承接，而不是让 `月歷` 继续落在 category。
3. **保护 Blog 清单明确**：`calendar-sizes-print-reference`（zh 版 HKG 可见行少但全局 `月曆尺寸` 有过点击，页型纯尺寸参考；`calendar sizes` 美国词则主要落 `calendar-printing-guide`）继续保护；host 今天刚上线的 `calendar-printing-guide` 尺寸模块已开启 D7 观察窗（起点 `2026-12-27 17:21`，D7 = **`2027-01-03`**），冻结期内不得再改它。

---

## 5. P0 真值合并审计（我们 12-26 R3 + host 12-27 R3 互相补全后的统一事实）

### 5.1 waterproof：统一口径后的真值矩阵与争议澄清

- **host 写 `PRICE-MOQ-CONSISTENT`（无需改价）与我们写「一页四种单价」并不矛盾，是检查层级不同**：host 核对的是 `products.ts` 的 `basePrice`（0.22／0.32／41）与 `sku-seo-data` title 里的数字一致（确实一致）。但在**线上实际渲染**的首屏，用户同时看到：阶梯表 10 张 `HK$7.10`（整批 71）、摘要卡 `HK$0.42 起` 配 `10個起批整批 HK$71`、计算器 `HK$0.22 × 10 = HK$2.20`、title `HK$0.22`。**所以 `basePrice` 源值一致不等于页面显示一致**，`priceDisplay` 把 1000 张档最低单价（0.42）和 10 张档整批价（71）拼在一起的问题仍需 W2 单独处理。v2 批准稿在 W1 内先把 FAQ 与正文里的固定单价删掉，降低正文层冲突。
- **W1 v2 稿相比昨天又做了两处安全升级**：
  1. 去掉所有可移内链锚文本与相邻句里的「無殘膠／residue-free／残糊なし」表述（连否定句里的字面也清掉），配合 host 发现的 removable 真值源自身含绝对词问题——在 K3 对 removable 拍板前，我们新增的正文绝不替「无残胶」背书，也不写「不留残胶」对比承诺。
  2. `stickersFAQs` 的 2 条答案改为**页面中性措辞**（去掉「本頁防水貼紙」字样），因为这些通用 FAQ 也会出现在 `fruit-food-label-stickers`（MOQ 500）的 FAQ schema 里，不能写死「本页」指代错误。
  - 保留 QA 原则：`product-faqs.ts` 只改答案、不改问题文本、不改 FAQ 数量；正文 `body` 为 TS 权威域直接改 `sku-seo-data.ts`；meta description（W1m）为 CSV 权威域先改 CSV 再跑 `csv-to-sku-seo.mjs` 同步（`body` 不会被覆盖，dry-run 已证 0 字节变化）。

### 5.2 pet-food：为什么要改用 `fruit-food-label-stickers`，以及它的真实流量定位

- **两个不同贴纸产品族被旧 Blog 混在了一起**：
  - `fruit-food-label-stickers`（ST-009）：`products.ts` `minQuantity=500`、`specs.material` 标 `食品級 BOPP／PE／PLA；大豆油墨`、尺寸约 20×20mm–200×300mm，线上 title 明确写 **500 張起**——这才是旧 Blog 里「防水 500 張起／大豆油墨」说法的来源（旧 Blog 拿了食品标签 SKU 的参数，却只在文末链了 MOQ 10 的普通防水贴 PDP，把用户预期搞乱）。
  - `waterproof-stickers`（ST-001）：MOQ **10**，PVC 防水／PP 合成紙；`transparent-stickers` MOQ 10（透明 PET）；`die-cut-stickers` MOQ 10。
  - 旧 Blog 又写「模切 100 張起」（与 die-cut PDP 的 10 起不符）、「定制形状 1,000 張起」（无 SKU 来源）→ 是旧文把不同 SKU 的 MOQ 混写了。
- **W3 v2 改法**：面材对照表第一行放 `fruit-food-label-stickers`（标清 **500 张起**、面材 BOPP／PE／PLA），后三行放一般防水／透明／模切贴（各标清 **10 张起**并注明属一般外标／装饰用途）；FAQ Q1 专门解释两类起订量不同，彻底消除跨页 MOQ 误导。合规主张（FDA 认证、Siegwerk、FSC、食环署强制五项、冰包温控送贴纸）全部清除；`page.tsx` 的 4 个重复键清理方案不变（删 L219–224 与 L535–540，改 L328 与 L627 块 description，`blog-posts.ts` title 换 53/52/52 当量稿）。

### 5.3 新发现的 `fruit-food-label-stickers` 页面自身冲突（给 K3 知情的附加项）

实测三语线上页全部 HTTP 200，但：
- **zh meta description 里直接有字面 `**`**（原文片段：`...順豐香港本地派送)。**智印港 香港本地印刷 多年自有品牌**: 耐低溫防霧氣...`——可见正文里没有 `**` 是因为它是 meta 标签，但 **SERP 摘要里用户会亲眼看到这两个星号**）；且该 meta 写 `採用防水 PVC 或 PP 合成紙`，与 `products.ts` `specs.material` 的 `BOPP／PE／PLA` 不一致。
- **同页 MOQ 自相矛盾（三语 schema 都中招）**：该页 9 条 FAQ JSON-LD 全部来自通用 `stickersFAQs`，第 1 条问答写「最低 10 張起訂」（en `minimum order of 10 pieces`），而本页阶梯与正文写 **MOQ 500**。
- **ja 页额外冲突**：正文出现 `¥32/枚` 而数量选择器显示 `¥4 × 500 = ¥2,000`；ja meta 写 `剥がしやすく糊残なし特殊粘着`、`DHL配送2-4日`（hero 标准交期却写「見積りで確認」）；body 写 `版代・型代ゼロ` 同时有模切工序。
- **处理边界**：已在 v2 批准稿加入**独立可选小项 `P0-Fm`**（只改该页三语 meta description，去 `**` 并按 BOPP/PE/PLA＋500 MOQ 写干净文案，title 不动）。正文与通用 FAQ 第 1 条的 10/500 冲突需要 SKU 级逻辑（不能简单全局把 `stickersFAQs[0]` 改成 500 或留 10，否则会误伤其它 MOQ-10 或 MOQ-500 SKU），列为后续单独方案，不塞进 W1 里。

### 5.4 诚实优先级排序（给 K3 的资源分配建议）

1. **P0-W1＋W1m（防水真值修复）= P0 第一优先**：直接作用于 `戶外貼紙`（香港 481 曝光、主行 @18.17 第 2 页顶）与 `waterproof-stickers` zh PDP（351 曝光 5 点击），去掉 4 价矛盾的正文部分、4 套寿命、洗碗机 80°C、Sticker Mule 比价与 ja LINE 引导，为 12-31 既有桥接卡（`TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE`）创造干净真值基础。W1m 顺手把 SERP 摘要里的 `HK$0.22` 与「3 年不褪色」清掉（不动 title）。
2. **W2（价格引擎配置与 priceDisplay 拼接逻辑）= 必须先查明再批，不阻塞 W1**：W1 删掉正文/FAQ 固定单价后，`priceDisplay` 摘要卡 `0.42 配 71` 与 title `0.22` 仍会显示（已列入验收的“W2 挂账项”）。建议 K3 指派报价引擎负责人确认 PVC 防水对应成本 config，再定 `priceDisplay` 显示口径与 title 是否去价格（备选 54/53/51 当量稿已备）。
3. **W3 v2（pet-food 排雷）与 P0-Fm（水果食品标签 meta 去 `**`）**：合规止损价值高、直接流量价值低（pet Blog 1 曝光），适合与 W1 合并为一次 `quality_repair_package` 上线省构建配额，或单独排在 W1 之后，不应挤占 12-30 冻解后的排名实验卡 WIP。
4. **removable「無殘膠」真值源决策（合并 host 决策 #3）**：`products.ts` 的 name/title/description/features 本身写了「無殘膠／leaves no residue」，并扩散到 11+ 文件。建议 K3 拍板把真值源措辞改为「可移除背膠（殘膠情況視表面、張貼時間與移除方式，按訂單確認）」，title/H1 是否改另出逐字稿走 50–57 校验——在拍板前，本轮 W1 稿已保证不新增任何此类表述。

---

## 6. 下一步最优执行顺序（明确谁做、何时做、卡在哪道门）

### A. 现在到 12-28 12:05（不需要 K3 写 `src/` 批准就能跑的）
1. **保留本地 preflight／board 修复**（已在 `scripts/` 生效）。12-28 12:05 `ZP-k3-review` 若准点投递（需 DSH 桌面/电脑不休眠、不推迟触发），将首次使用 UTF-8 解码 + 唯一临时文件原子写的 preflight 与 builder；12-28 18:17 daily 同理。
2. **K3 在 DSH 桌面端对 15:50 挂起的 blog approval（session `4d2e6c0c...`）点拒绝（reject）或忽略**（host 已接管上线该卡，不应批准旧会话再去 commit）。
3. 保持 Windows `\ZP-*` 为 Disabled、DSH schedule 五实体为唯一触发层，不改模型/provider 配置。

### B. 需要 K3 本轮一次性拍板的合并决策清单（把 host `86bcabe8` 的 5 项与 P0 合并成 1 份，不再让 K3 看两套重复清单）

| # | 决策项 | 推荐选项 | 解锁什么 |
|---|---|---|---|
| 1 | **D7 冻结（至 12-30）与 P0 真值修复的关系** | 二选一：A) 明确授权 `quality_repair_package`（W1+W1m 等）作为真值止损豁免冻解（host 月曆接管卡已有先例）；B) 严格遵守 12-30 冻解，W1/W3 排队到 12-30 后执行。**我们推荐 B（等 12-30 冻解后单批干净上线，避免与 12-27 刚上线的月曆卡污染彼此观察窗），若 K3 更看重立即排雷则选 A 单批执行。** | 决定 P0 批次上线时间 |
| 2 | **P0 修复范围勾选** | 首选批 **W1＋W1m**（防水正文/FAQ/卡片 description/meta desc，title 不动）；可同时勾选 **P0-Fm**（去食品标签页 meta `**`）；pet-food **W3 v2** 作为合规止损可同批或单列。逐字稿全部在 `docs/2026-12-27-unified-p0-verbatim-approval.md` | 解锁 quality repair 写入 `src/` |
| 3 | **W2 价格显示与配置**（合并 host 决策 #2） | 不直接改数字。授权报价引擎负责人核查 `digital-stickers-cost.json` 中 waterproof 对应的真实 PVC 成本 config（当前默认阶梯显示铜版纸标签 config），并决定 `priceDisplay` 是否改为显示起订档单价（`batchPrice/qty`）及 title 是否去价格（备选 title 已备） | 消除一页 4 价与 `0.05`/`0.42` 系列争议 |
| 4 | **removable 无残胶绝对词**（host 决策 #3） | 同意把 `products.ts` 真值源绝对表述改为风险边界措辞；title/H1 改动另列逐字稿走 `title-equiv.js`；并清理 `P1-20261208-ZH-REMOVABLE-STICKERS`（`WAITING_K3` 已过期 12 天） | 解锁 12-31 waterproof 桥接卡与 removable 相关卡 |
| 5 | **host 清单 #1（支付可见措辞）与 #5（DSH 挂起 approval）** | #1 沿用 host 推荐 A（只改可见词说明在线结算未开通，绝不删 checkout/cart/Airwallex；具体上线同样等 12-30 后）；#5 选 **reject/忽略**挂起 approval（卡已 DONE_DEPLOYED） | 清理 W1 支付卡与 DSH 僵尸 approval |
| 6 | **队列陈旧卡一次性治理授权（不碰 `src/`）** | 授权 host 做 queue-only 整理：① 4 张过期 `SCHEDULED` 中非现役车道的 2 张（`GEO-20261103-AI-PROBE-S1` 归口改 `ZP-cron-watchdog` 或关闭、`REVIEW-20261101-MONTHLY` 合并到月报节奏）改为有效单车道 owner＋ISO `next_check`；② `FIX-20261126-ROLLUP-NAMING-ALIGNMENT` 的 owner 改为单一车道、ISO 日期，并与 `CONTENT-20261126-DEEP-BLOG-QUEUE-QPAGE`（`WAITING_K3`）去重；③ 12-15 的 7 张 `WAITING_K3` 逐项 yes/no/close（`buy custom book reports` 可顺批标 `INTENT_MISMATCH` 排除 CTR 池） | 恢复 coordination board 任务可派发率，减少 NO_OP |

### C. 12-30 冻解后的排名飞轮执行优先级（v2 §8–§9 口径，WIP 2–3 个独立 URL）

1. **先做**：刷新各卡 query×page 基线（用 `actual_data_end` 最新数据，不再用旧窗口），把日历卡 D7 锚在 `2027-01-03`，月曆 PD＋category＋`月曆/月歷` 双变体 SERP 用香港真实地区源复核后交 K3 终裁 D4。
2. **P0 真值已验收上线的前提下**（顺序不可颠倒，否则归因污染）：
   - 第一梯队（香港高曝光临门一脚）：waterproof／`戶外貼紙`（等 P0 真值窗后另开干净窗接 `TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE`）；food-boxes／`食品包裝印刷`（HKG 393 曝光、主行 @14.66，严格走既有卡 `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE` 的 `2027-01-01` 检查日）。
   - 第二梯队（按既有卡到期日与依赖）：doujinshi PDP（既有 01-01 卡，页级已有 3 点击）；catalog（既有 12-31 卡，Blog 已 @12.98）；adhesive 维持 **catalog→adhesive 的 A→B 学习依赖**（美国 wholesale 词 @42 是观察项不是抢跑理由）。
   - 保护线不动：ja `透明ステッカー` @2.81、`ラベル 印刷 小ロット` 主行 @7.97（裸大词无可见行是长期权威问题，不硬改 title）；en `small batch stickers` USA @6.75–8.62（HOLD 保护中，只做美国 SERP 摘要只读诊断）；21 项保护注册继续按入册保护；`outdoor poster` 与 `環境配慮素材 紙袋` 昨日越线仍保留保护身份，不因单日跨线重写。

---

## 7. 本批产物清单（全部位于工作区，未 push；`src/` 零改动）

| 路径 | 说明 |
|---|---|
| `docs/2026-12-27-country-sliced-flywheel-and-lane-selfheal-report.md` | 本主报告 |
| `docs/2026-12-27-unified-p0-verbatim-approval.md` | v2 统一逐字批准稿（W1／W1m／W3 v2／可选 P0-Fm／备选 W2-C） |
| `docs/assets/2026-12-27/unified-p0-approval-v2.json` 与 `build_unified_approval_pack.py` | 同源机器 JSON 与生成自检脚本（HTML 配对、FAQ 正则、内链、禁词含无残胶、title 当量全部 PASS） |
| `scripts/lane-preflight.py`（已改）＋ `scripts/build-coordination-board.py`（已改，本地未跟踪）＋ `scripts/selftest-lane-board-preflight.py`（新增自检） | 已实跑通过的 preflight UTF-8 与 board 并发修复（本地磁盘生效） |
| `docs/assets/2026-12-27/preflight-fix-backup/` | `lane-preflight.patch` 与两个脚本完整副本（防覆盖备份） |
| `docs/assets/2026-12-27/fetch_country_slices.py` | GSC 国家切片只读拉取脚本 |
| `docs/assets/2026-12-27/country-slices/` | `hkg/jpn/usa` query×page 原始 CSV 与 query-only CSV、`country-slices-summary.json`、`property-by-country.json`、`fixed-set-by-country-kpi.json`、`query-only-summary.json` |
| `docs/assets/2026-12-27/p0-merged-audit/` | `fruit-food-label-stickers` 三语线上 HTML 原件与 `fruit-food-live-check.json` |

数据来源行汇总：GSC Search Analytics API（12-27 实时只读拉取 country 切片与既有 18:17 bundle，窗口 2026-11-29..2026-12-25，实际数据末日 2026-12-25）＋ DSH lane-runs／session 取证／当日报告 ＋ git log 与线上生产 HTML（UA `ZP-TruthAudit/1.0`）＋ 本地并发压测与自检输出。校准日期：2026-12-27。所有点击/曝光数据均为搜索表现，非询盘或订单证据。
