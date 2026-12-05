# 2026-12-04 ZP-daily-content — 运行面双断（调度 12-03/12-04 无运行 · dsh QUOTA）· GSC 证据更新（11-28 批 / 数据日 11-25）· 0 个可消费 READY · 零 src

VERDICT: BLOCKED
CONSUMED: `.hermes/logs/run-context-ZP-daily-content.json` @ **2026-12-02 18:17:01**（stale，非 12-04；key `e42e71a55deae554`）| `.hermes/logs/lane-status.json` @ **2026-12-02T10:07:04Z**（bus 168，problems 5，verdict=ATTENTION；非 12-04）| `.hermes/logs/lane-runs.jsonl`（末条 `ZP-daily-content-20261202T181708-20360` FAILED；**无 12-03/12-04 记录**）| `.hermes/logs/cron-ZP-daily-content.log`（末次 `run start 2026/12/02 18:17:01` → `dsh: QUOTA: Insufficient Balance` ×2 → `exit=1`）| `.hermes/cron-prompts/lane-results-bus-contract.md` §一–§八 | `.hermes/logs/strategy-task-queue.json`（70 任务，READY=5，其中 owner=daily 3 张）| `.hermes/logs/flywheel-learning-ledger.json`（window_math + data_supply + retest gate，只读后回写 update_log）| `.hermes/logs/2026-12-04-ZP-k3-review.md`（同期独立产出，19:49）| `GSC数据/24小时|7天|28天…2026-11-28.xlsx` ×3 | `.hermes/logs/gsc-2026-11-28-four-window-analysis.json` | `.hermes/logs/gsc-2026-11-28-money-table.json` | `scripts/lane-git-commit.py` L45-58（ALLOWED_PATHS 实读）
DELIVERED: `.hermes/logs/2026-12-04-ZP-daily-content.md`（本报告）· `.hermes/logs/gsc-2026-12-04-recount.json`（三窗 KPI + 双方法复算 + 带钱词分层 + 缺行清单，机器可读）· `.hermes/logs/flywheel-learning-ledger.json`（update_log 头部追加 1 条 + updated_at；**未改任何 experiment verdict**）· `.hermes/logs/_bak-flywheel-ledger-1204.json`（回写前备份）。**零 `src/`、零共享队列/看板/历史报告改写、零 push。**
NEXT: ①（K3-admin）恢复 dsh 额度并做一次受控 smoke：`powershell -NoProfile -ExecutionPolicy Bypass -File scripts\repair-dsh-scheduler-credential.ps1`；②（K3-admin）查 12-03/12-04 为何无触发：`schtasks /query /tn "ZP-daily-content" /v /fo LIST` + `Get-ScheduledTaskInfo -TaskName ZP-daily-content`，必要时以 `scripts/register-cron-tasks.ps1` 重建；③（K3）补导出 **12-04**（及缺的 12-01/02/03）24h/7d/28d 到 `GSC数据/`，再按 ledger `data_supply.k3_actions` 跑 detector + `rebuild-gsc-index.mjs --write`；④（K3/host）裁决白名单：`product-faqs.ts` / `pillar-content.ts` / `products-content.ts` / `category-conversion-blocks.ts` / `ProductPageV9.tsx` / `category-seo-content.ts` 是否放行；⑤ k3-review 恢复后先翻 SB / G1 / DOUJIN 的 `online_verify`，**之后**才谈新批。
数据来源: `.hermes/logs/gsc-2026-12-04-recount.json`（openpyxl 实读 2026-11-28 三档 + 国家/设备维度独立复算）· `GSC数据/*2026-11-28.xlsx`（图表 sheet=KPI 权威；查询/网页为 top-1000 可见样本）· `.hermes/logs/gsc-2026-11-28-four-window-analysis.json`（G1–G4 聚合、7d 分段）· `.hermes/logs/gsc-2026-11-28-money-table.json`（95 行，含 18 缺行）· 结果总线 `lane-runs.jsonl` + wrapper `cron-ZP-daily-content.log` + `cron-execution-report.md` · `scripts/lane-git-commit.py` L45-58 实读 · `strategy-task-queue.json`（70 任务 / READY 5，其中 owner=daily 3 张）· `.hermes/logs/2026-12-04-ZP-k3-review.md`（独立同期证据）。**无 GA4/008/订单数据**（K3 §0.37 已关闭，未接入、未请求）。

> **VERDICT 释义**：`BLOCKED` = 运行前提不成立（无 12-04 preflight/锁、调度 12-03/12-04 无运行、dsh 额度耗尽、GSC 无 12-04 批、白名单未解、验收车道同日 BLOCKED），按 prompt 停止条件停手。**不是**「今天没有值得做的事」，也**不是**「已完成体检=已修复」。

---

## 0. 一句话结论

1. **12-03、12-04 两天没有任何调度器运行记录**：`lane-runs.jsonl` 末条仍是 12-02 18:17（daily FAILED）；`cron-execution-report.md`、全部 `cron-ZP-*` wrapper 均停在 12-02；`2026-12-03/04` 无任何车道报告（k3-review 的 12-04 报告是 19:48 的提醒会话写的，不是 12:05 调度）。看门狗最后一跑 12-02 18:07，之后无日志 → 不是单车道问题，是**整条自动化在 12-02 18:20 后停摆**。
2. **12-01/12-02 三次失败的同一根因 = dsh 额度**：wrapper 明写 `dsh: QUOTA: Insufficient Balance`，`dsh exit=1`（12-01 daily、12-02 k3、12-02 daily）。preflight 10/10 全过、锁也拿到了 → **不是凭据缺失、不是锁冲突、不是代码**。
3. **GSC 仍停在 11-28 批，数据日 11-25**：三档图表实读 24h 16/1,204/1.3289%/21.11、7d 127/10,253/1.2387%/25.37、28d 544/33,312/1.6330%/18.32；导出文件龄 **160.1h**（>72h 门 88.1h），无 12-01/02/03/04 导出。**本轮不把旧批当新读数**（§0.23 / 契约 §八.8）。
4. **12-04 的「28d 82.1% 经营判决门」不可读**：该门假设 12-04 导出（数据日约 12-01）；用 11-28 导出只有 **64.3%** → `BACKGROUND_ONLY`，**本轮不出 SCALE/HOLD/FIX/STOP**，也不改任何 experiment verdict。
5. **3 张 READY 卡一张都不可消费**：`write_scope` 均不完整（主体在 host `ALLOWED_PATHS` 外），且队列**根本没有 `approval_gate_satisfied` 字段**（70/70 缺）；k3-review 验收车道同日 BLOCKED → 单变量纪律禁止叠加新批。本轮 **0 src**。

---

## 1. STEP 0 · 身份、总线消费、为什么本会话不写 src

| 项 | 事实 | 本轮处置 |
|---|---|---|
| 本会话身份 | GUI 定时提醒投递，**不是** Windows 调度车道；无 `run start`、无 preflight、无 `lane.lock`、无 host finalize | 按只读证据模式执行；**不写 src、不自称车道成功**（契约 §6.3 四方证据不成立） |
| `run-context` | 生成于 **12-02 18:17**，非 12-04；`preflight.verdict=ok` 但日期已过期 | 只作「上一轮事实账本」，不作 12-04 前置通过证明 |
| `lane-status` | 生成于 12-02 18:07；bus 168；problems 5 | 同上；不把 12-02 的 `PENDING` 读成 12-03/04 正常 |
| 幂等键 | 本轮无车队键（无 preflight）→ **不消费任何 key**（`key_consumed:false`） | 不在 `lane-runs.jsonl` 造记录 |
| 并发对端 | 19:48:09–19:49:09 另一提醒会话写完 `periodic-review-weekly|monthly-2026-12-04.*`、`independent-verify-2026-12-04.json`、`2026-12-04-ZP-k3-review.md`；`lane.lock` 仍不存在 | 触发 §0.35.7 条件②**失败**（peer <15 min 有写入）→ 明确不写 `src/` |
| 11-30 事故教训 | 同一 occurrence 被 GUI 与车队并行执行，GUI 的 `blog-data` 改动被车队 `git add -A` 卷入 `3aa9895b`，报告与提交不一致 | 本轮**只写本报告 + recount JSON + 账本 1 条**，全部在 `.hermes/logs/`，不碰队友产物 |

> 判据纪律：本报告**不计入** 12-04 车道成功。12-04 的真实状态仍是「无调度运行」，见 §2。

---

## 2. 运行面取证（12-03/12-04 无运行 · 额度耗尽）

| 证据 | 读到的内容 |
|---|---|
| `lane-runs.jsonl` | 末 3 条：12-01 18:20 daily FAILED / 12-02 12:05 k3 FAILED / 12-02 18:17 daily FAILED；**grep `2026-12-03|2026-12-04` = 0 命中** |
| `cron-ZP-daily-content.log` | `run end 2026/12/02 18:17:09 exit=1` 后**再无 run start**；两次 `QUOTA: Insufficient Balance (request_id: 0bdf8409… / d6d25a1d…)` |
| `cron-ZP-cron-watchdog.log` | 末次写 **12-02 18:07:15**；12-03/12-04 18:07 无记录 → 看门狗也没跑 |
| `cron-execution-report.md` | 末条 12-02 18:17 |
| 12-04 新文件 | 仅 19:48–19:49 的提醒会话产物（weekly/monthly review、k3-review 报告、independent-verify）；**无 12-03 任何文件** |
| 调度器直查 | `Get-ScheduledTask` / `Get-ScheduledTaskInfo` → **拒绝访问**（非提升会话）→ 无法读 `LastTaskResult/NextRunTime`；只能由「总线 + wrapper + 文件缺失」三方推定 |

**推定**：12-03 与 12-04 的 18:17 触发**没有发生**（不是跑了失败）。这与 12-02 的「跑了但额度失败」是**两种不同故障**，`lane-status` 目前把两者都收敛成 `PENDING/FAILED`，见 §8 教训 ②。

---

## 3. GSC 证据更新（A 项）

### 3.1 数据档、窗口、双方法复算

| 窗 | 文件（GSC数据/…2026-11-28.xlsx） | 数据窗口 | 行 | 点击 | 展示 | CTR | 平均排名（展示加权） |
|---|---|---|---|---|---|---|---|
| 24h | `24小时三站点汇总数据…` | 2026-11-27 01:00–24:00 | 24 | 16 | 1,204 | 1.3289% | 21.1145 |
| 7d | `7天三站点汇总数据…` | 2026-11-19 – 2026-11-25 | 7 | 127 | 10,253 | 1.2387% | 25.3679 |
| 28d | `28天三站点汇总数据…` | 2026-10-29 – 2026-11-25 | 28 | 544 | 33,312 | 1.6330% | 18.3190 |

- **方法 M1**：openpyxl 读「图表」sheet 逐行求和；CTR=点击/展示；排名=按展示量加权（只取 pos>0 且 imp>0 的行）。
- **方法 M2**：同一工作簿「国家_地区」与「设备」两个独立维度 sheet 求和。
- **复算结果：3/3 窗、6/6 次维度比对全部一致**（24h 16/1,204；7d 127/10,253；28d 544/33,312）。与 `gsc-2026-11-28-four-window-analysis.json` 的既有值也逐位一致（544/33,312/1.6330%/18.3190 等）。
- 导出日 2026-11-28 03:39，至 12-04 19:47 = **160.1h**；数据日 11-25 至 12-04 = **9 天**。**无 12-01/02/03/04 导出**。

### 3.2 三窗读法（24h 预警 / 7d 风险 / 28d 方向）

- **24h（只作预警，不与 28d 比排名）**：16 点击 / 1,204 展示 / 1.3289% / 21.11。相对 7d 日均 18.14 点击略低 11.8%，CTR 略高 0.09pp，排名好 4.26 位。末行 11-28 00:00 = 0/0 是导出切点，**不是零流量警报**。
- **7d（看风险）**：相对 11-03–11-09 基准周，点击 158→127（**-19.6%**）、展示 7,528→10,253（**+36.2%**）、CTR 2.099%→1.239%（**-0.86pp**）、排名 13.95→25.37（**+11.42 位，变差**）。窗内形态：11-20–11-22 急坠（39 点击 / 5,105 展示 / 0.764% / 33.69），11-23–11-25 反弹（75 / 4,062 / 1.846% / 17.55）。**风险定性：曝光扩张型下滑（不是失曝光），主因是 11-20 起排名骤降；末 3 日已回一半，但整窗 CTR 仍低于基准 0.86pp。**
- **28d（看方向）**：对上一导出（11-25，窗口 10-27–11-23）：点击 544→544（**持平**）、展示 32,483→33,312（**+2.6%**）、CTR 1.6747%→1.6330%（**-0.042pp**）、排名 18.13→18.32（**+0.19，略退**）。**方向定性：平，无改善也无崩塌；不足以支持任何经营判决。**

### 3.3 数据质量异常（登记，不据此下结论）

1. **「网页」sheet 合计 ≠ 图表**：24h +0 点击/+152 展示；7d +2/+1,080；28d **+10/+5,973**。同期国家、设备两 sheet 与图表**完全一致** → KPI 仍以图表为准；网页维度差额原因未查，**本轮不用网页 sheet 做任何总量结论**。
2. **「查询数」sheet 被截断**：7d、28d 均恰好 1,000 行（top-1000 上限），其合计（17/5,619；69/14,595）明显小于总量 → 证实「查询表只是样本」，不可当 KPI。
3. **简繁成对是不同查询串**：`书籍印刷`（简）有 G1 行 5 imp，`書籍印刷`（繁）为缺行；`宣传单张`（简）缺行，`宣傳單張`（繁）在 G4。**不得合并、不得把缺行当 0**。

### 3.4 缺行（B 项口径）

**18 条 market×query = `NO_VISIBLE_QUERY_ROW_NOT_ZERO`**（zh-hk 2 / en 10 / ja 6）：`宣传单张`、`書籍印刷`；`sticker printing`、`custom packaging`、`custom packaging boxes`、`book printing china`、`booklet printing`、`saddle stitch booklet printing`、`flyer printing`、`poster printing`、`calendar printing`、`gift box printing`；`小ロット ステッカー`、`ステッカー印刷`、`シール印刷`、`ポスター印刷`、`チラシ印刷`、`カレンダー印刷`。全量清单见 `gsc-2026-12-04-recount.json.missing_rows`。

---

## 4. 带钱词分层（B 项）

| 层 | 行 | 展示 | 点击 | CTR | 展示加权排名 | 读法 |
|---|---|---|---|---|---|---|
| **G1**（pos ≤10.5） | 24 | 707 | 8 | 1.1315% | 8.527 | 先保有效点击：**707 展示只换 8 点击** |
| **G2**（10.5–16） | 8 | 363 | 2 | 0.5509% | 13.8845 | 定主 URL，不新建页 |
| **G3**（16–25） | 13 | 927 | 4 | 0.4315% | 21.7429 | 只做诊断 + 现有页增强 |
| **G4**（>25） | 32 | 2,619 | 2 | 0.0764% | 34.5378 | 同上，禁 doorway |
| **合计** | **77** | **4,616** | **16** | **0.3466%** | **26.36** | 带钱词 CTR 仅为全站 1.6330% 的 **1/4.7** |

**G1 零点击 = 16 行 / 490 展示（占 G1 展示 69.3%）**——排名已在首屏（加权 8.53）却拿不到点击，是摘要/承接问题，不是排名问题。按展示排序（前 10）：

| 查询 | 市场 | 展示 | 排名 |
|---|---|---|---|
| 食品包裝印刷 | zh-hk | 167 | 9.78 |
| doujinshi printing | en | 64 | 10.30 |
| 即日急件 | zh-hk | 46 | 8.98 |
| ステッカー 小ロット | ja | 44 | 8.32 |
| ステッカー印刷 小ロット | ja | 35 | 10.06 |
| a2 印刷 即日 | zh-hk | 34 | 5.82 |
| 戶外可移貼紙 | zh-hk | 21 | 9.62 |
| 透明貼紙印刷 | zh-hk | 20 | 4.75 |
| small batch sticker printing | en | 20 | 6.25 |
| 2027利是封 | zh-hk | 17 | 6.18 |

其余：`海報印刷一張` 14 / 5.71、`印刷公司報價` 14 / 7.43、`證書印刷` 9 / 10.11、`doujin printing` 8 / 9.00、`a2印刷` 6 / 7.00、`书籍印刷` 5 / 7.60。**G2 主 URL 待定 8 行**：`catalog printing china`、`catalogue printing china`、`school exercise book printing`、`small batch stickers`、`カタログ印刷`、`可移貼紙`、`防水ステッカー`、`香港印刷`（本轮无新证据，不选主 URL）。

---

## 5. 任务选择审计（C 项）：3 张 READY，0 张可消费

| 卡 | 分 | 声明 write_scope 与 host `ALLOWED_PATHS` 对照 | 结论 |
|---|---|---|---|
| `FIX-20261125-SMALLBATCH-WORDING-RESIDUAL` | 92 | 7 档中仅 `blog-posts.ts`、`blog-data/en.json` 在白名单；5 档（`product-faqs.ts` / `pillar-content.ts` / `products-content.ts` / `category-conversion-blocks.ts` / `ProductPageV9.tsx`）在外 | ❌ 主残留面不可提交。队列 `result` 另提的「`products.ts` 17 行 + `seo.ts:861`」属**声明范围之外**，按「不得扩权」不取 |
| `FIX-20261126-DOUJIN-SEMANTIC-FIX` | 90 | 以 audit 锚点表为范围（`products-content.ts` / 组件层 / `PdpPurchaseButtons.tsx`），后者已由 K3 D-2 排除；`blog-data` 部分 11-30 已交付 | ❌ 无干净切片 |
| `FIX-20261125-G1-DIRECT-ANSWER-BLOCKS` | 88 | `ProductPageV9.tsx` + `product-faqs.ts` + `products-content.ts` + `category-conversion-blocks.ts` **全部在白名单外** | ❌ 0 可提交面 |

另外两条硬门槛（不是借口，是机器事实）：

1. **`approval_gate_satisfied` 字段不存在**：`strategy-task-queue.json` 70 个任务**没有一个**带该布尔字段（只有文字 `approval_gate`）。契约 §7.2 明禁「自行批准或扩权」→ 本轮**不替 K3 把它推定成 `true`**。
2. **验收车道同日 BLOCKED**：`2026-12-04-ZP-k3-review.md` 同为 BLOCKED（19:49），SB/G1/DOUJIN 三张卡的 `exit_criteria` 都要求「k3-review 独立翻转 online_verify，lane 不得自翻」→ 在验收恢复前叠加新批，等于**在同一页同一窗加第二个变量**，违反单变量铁律（契约 §八.5）。3 张卡自 11-25/26 起已连续 READY 8–9 天未翻转，根因就是验收车道挂了。

---

## 6. 28d 经营判决门（window math）

- ledger `window_math.dilution_table` 的 `2026-12-04 / 28d=82.1% / usable=28D` 是一个**条件行**：它假设 12-04 当天有导出（数据日约 12-01）。
- 实际最新导出 = 11-28（数据日 11-25）→ 变更后覆盖 **64.3%**（ledger 11-28 行），**<82% 门**。
- 故 12-04 的 28d 判决 **不可读**；本轮 28d 只作方向（§3.2），**不发行 SCALE/HOLD/FIX/STOP**。这一条正是为了防止 11-09 A46 的「窗口稀释」错误重演：**没有 12-04 的批，就没有 12-04 的判决**。

---

## 7. Blog 支援（D 项）：本轮不写选题卡

- 「食品包裝印刷」（G1 167 展示 / 0 点击 / 9.78）**已有登记在案**的 `EXP-FOODBOX-OPP01`（PROPOSED，附 SERP 取证 + prep pack B 组 P-a/P-b/P-c 待 K3 三选一）。再写一张同簇 Blog 卡 = 同 target 重复造单，违反契约 §7.3.7。
- 其余 G1 零点击簇（即日 / A1·A2 即日 / 透明·可移貼紙 / small batch / ステッカー 小ロット）是**交易页摘要与承接**问题，不是「交易页不能承载」的内容缺口 → 属 G1 snippet/直答块工作面，应由 G1 卡与 weekly-meta 处理，**不应转成 Blog 选题**。
- 本轮无新 GSC 批，任何新卡都会建立在 11-28 旧读数上 → 不造卡。**结论：0 张新卡。**

---

## 8. 自进化（E 项）：已回写，4 条 PROPOSE_ONLY

**已回写**：`flywheel-learning-ledger.json` update_log 头部 1 条（本轮的运行面事实、GSC 双方法数值、缺行 18、判决门不可读、0 src），`updated_at` → 2026-12-04T19:52+08:00；**未改任何 experiment 的 verdict / production_deploy / online_verify / retest**（无部署、无线上核验 → 按「无 online_verify 不进学习」停留原状）。

| # | 提议（仅建议，未改任何 prompt/脚本/权限） | 证据 |
|---|---|---|
| ① | **提醒投递会话默认只读证据模式**：同一 occurrence 的 GUI 提醒会话无 preflight/无锁，与车队并行会重演 11-30 归属事故。建议 prompt 明确「提醒会话不得写 `src/`，只出证据报告」 | 本会话 + 12-04 k3-review（19:48 写文件、无锁）；11-30 `3aa9895b` 事故 |
| ② | **`lane-status` 需区分「触发缺失」与「跑失败」**：12-03/12-04 无跑，但快照停在 12-02，读者会把 `PENDING` 误读成「还没到点」。建议增加 `TRIGGER_MISSING` / `no_run_record` 判定，并由看门狗独立刷新状态（不依赖车道运行） | `lane-runs` 无 12-03/04；`cron-ZP-*` 无 run start；`lane-status` 生成于 12-02 |
| ③ | **数据供给闸门前移**：把「导出龄 >72h → `data_supply != OK` → 复测一律 BLOCKED」做成脚本级硬断言（现在靠人读），避免旧批被当新读数 | 本次 160.1h；`data_supply` 仍为 11-19 的 `BROKEN_DAY6` 旧文 |
| ④ | **带钱词表补 `variant_of`**：简繁/异体成对（`书籍印刷`↔`書籍印刷`、`宣传单张`↔`宣傳單張`）应显式归一，否则「有行 + 缺行」会把同一意图拆成两条账 | `gsc-2026-11-28-money-table.json` 18 缺行中含两组简繁对 |

---

## 9. 停止条件审计

| 条件 | 状态 | 证据 |
|---|---|---|
| preflight blocked / 缺失 | **触发** | 无 12-04 preflight（stale 12-02）；无 `lane.lock` |
| 调度触发缺失 | **触发** | 12-03/12-04 无 run record / 无 wrapper run start / 无报告 |
| dsh 额度 | **触发** | 三次 `QUOTA: Insufficient Balance` |
| 数据供给 | **触发** | 最新 11-28，龄 160.1h，无 12-04 批 |
| 真值未决 | **仍在** | A1 五价、SB 类目 HK$200–350、paper-bags en `$1.84` vs `basePrice_en 1.02`（k3-review 11-30/12-01 NEXT）→ 本轮不写价 |
| title 冻结 | 未触碰 | 0 src |
| 核心更新门禁 | **不可读**（无 gate 标记文件） | 未作为阻断依据；本轮 0 src 不依赖它 |
| guard / tsc / encoding / 品牌 | **未执行** | 零 src、无 diff 可验 → **不宣称通过** |

---

## 10. 与 k3-review 12-04 报告的交叉核对

| 项 | 本报告 | k3-review 12-04 | 处置 |
|---|---|---|---|
| 总判定 | BLOCKED | BLOCKED | 一致（两条独立会话、同一证据链） |
| 12-03/12-04 无运行 | 是 | 是 | 一致 |
| dsh 额度根因 | 是 | 是 | 一致 |
| 最新 GSC | 11-28 | 11-28 | 一致 |
| **28d 数据日** | **11-25**（图表 28 行末行实读） | 记 11-26 | **以实读 11-25 为准**；11-26 未在图表出现。两者都 <82% 门，判决结论不受影响 |
| 白名单缺口 | 3 张卡 6 个非白名单档 | 记 9 条路径 | 口径不同（本报告只核 3 张卡的 `write_scope`，k3-review 含 components 系）；不矛盾 |

---

## 11. 本轮未做的（明确边界）

- 未改任何 `src/`（无 preflight/无锁/白名单未解/验收未恢复）。
- 未改 `strategy-task-queue.json`、`coordination-board.json`、`lane-status.*`、`lane-runs.jsonl`、历史报告。
- 未 push、未 commit（本会话无 host finalize；`git status` 的 `.hermes/` 现有 M 项为 11-30 以来遗留，与本轮无关）。
- 未跑 tsc/guard/build（无 diff 可验，跑了也只是空转，不能当验收）。
