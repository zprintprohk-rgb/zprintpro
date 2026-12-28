# 2026-12-28 k3 自然窗四方闭环核验与协同板假 READY 治理报告

> 回应 K3 12:39「已充」与继续按 v2 战略最优执行、复核未推 commit 是否全推上线。本轮严格零 `src/` 改动、零 push、零 CF 构建。

## 1. 充值与 12:05 首个新 prompt 自然窗核验结论：全链路闭环 PASS

### 1.1 余额与调度
- DeepSeek 官方余额接口实时实测（12:39:42 +08）：`is_available=true`，`total_balance="9.98"`（CNY，`granted_balance=0.00`、`topped_up_balance=9.98`），已从上午 11:08 的 ¥0.84 恢复，可供后续自然轮使用。
- DSH 主 GUI 进程自 10:59:57 持续在线，`ZP-k3-review` 原生 schedule 下一次已自动排至 `2026-12-29T04:05:00Z`（明天 12:05）。

### 1.2 本轮五方证据逐项实核（会话 `session-1807a085-3988-47e0-ae5e-d77249f5ecad`）
| 核验项 | 实测结果 | 判定 |
|---|---|---|
| DSH 投递准时性 | scheduled `2026-12-28T04:05:00.000Z` → delivered `04:05:00.324Z`（**12:05:00.324 +08，延迟 0.324 秒**） | PASS |
| preflight 与协同板 | `lane-bus.cmd start` @12:05:05 exit 0、`preflight_exit=0`、run `ZP-k3-review-20261228T120505-9384`、key `14b80296d378358c`、幂等重复 false、`NO_LOCK` 取锁；原子写协同板修复生效 | PASS |
| 模型头 | 会话事件解析：`model="deepseek-flash"`、`reasoningEffort="high"` | PASS |
| `approval/asked` 与 git 写 | zstd 会话日志按事件 `type` 精确统计：`approval/policy` 1（开局策略声明），**`approval/asked` 事件 = 0 个**；解析工具调用参数，`git add/commit/push` 或 `safe-push` 执行型命令 = **0**（仅有写报告文本含「no git add/commit/push」字样，非执行） | PASS（零死锁） |
| turn 闭合与释锁 | `turn/start=1` → `turn/end=1`、`step/start=97`/`step/end=97`；12:13:16 `lane-bus finish` 写总线（第 219 行，`verdict=PARTIAL`）并释放锁；12:40 复核 `.hermes/locks/lane.lock` 不存在 | PASS |
| GSC 数据与线上复探 | 4 个 GSC 脚本全 exit 0，`actual_data_end=2026-12-26`、query×page SHA `9c25c1be…`；昨日部署 URL 带 `ZP-TruthAudit/1.0` UA 复探 8/8 HTTP 200、`all_pass=true`（FAQ 7/7、尺寸模块 9/9 规格标记、单向链目标 200、规格真值与 `products.ts` 一致） | PASS（技术上线证据；不作排名/转化因果结论） |
| 报告与派单纪律 | 报告四栏＋`数据来源`＋`BUS` 行齐全，`READY=0`、冻解期只读，**0 新 bounded 卡、0 自批**；`VERDICT=PARTIAL` 为保守边界（本地 HEAD 未推记 `DEPLOY_NOT_VERIFIED`、GSC 窗口未覆盖 12-27 部署） | 合规（诚实边界） |

- 小瑕疵记录（不改写车道原报告）：车道报告文末 §8 标题写「Post-finish 回填」但 `finish` 后未再追加正文就 `turn/end`；总线与报告首段字段均已完整，不影响机器判定。
- 附带说明协同板 `ready_tasks`：本轮 preflight 注入了一条历史派生的 `VERIFY-FIX-20261113-...`（status=READY、priority 99）与若干分给已退役 `ZP-gsc-feedback` 的派生 READY 项，车道按 §十三 和队列 `READY=0` 正确跳过、未执行（安全）。根治见下节。

## 2. host 非沙箱 finalizer 首次生产级闭环验收（真实车道交付）
- 车道写入 `.hermes/logs/deliverables-ZP-k3-review-2026-12-28.json`（22 个精确文件：1 份当日报告＋21 份 `docs/assets/2026-12-28/` 数据证据，全部纯非 src），总线自动标 `host_finalize=PENDING_HOST_FINALIZE`。
- `python scripts/host-lane-finalize.py --lane ZP-k3-review` dry-run：`DRY_RUN_OK`、22/22 允许、0 拒绝、`would_push=false`。
- `--apply`（12:40:48 实测，exit 0）：
  - 真实跑完 pre-commit 全部门童（0 red），本地 commit `5dc0e33e122e56f5c138eefe2346266359a07514`，提交文件集合与清单 **22/22 完全一致**，暂存区事后为空。
  - `has_src=false` → **`pushed=false`、`push_status=SKIPPED_NON_SRC_LOCAL_BATCH`**（未触发 CF build，未 raw push）。
  - 回执写独立 `host-finalize-runs.jsonl` / `host-finalize-latest.json`；`lane-runs.jsonl` 总条数保持 **219 行未增加**（没有重复 run 行）。
- 幂等二次 `--apply`：返回 `ALREADY_COMMITTED_NO_DIFF`、exit 0、`committed=false`、`HEAD` 仍为 `5dc0e33e`，未产生新 commit。契约 §十四 闭环在真实生产车道产物上跑通。

## 3. 协同板「假 READY」与并发读锁修复（非 src 工具链）
### 3.1 根因与修复（`scripts/build-coordination-board.py`）
- 原脚本会把 GSC 派生建议（`derive_gsc_tasks`）与旧 `online_verify="PENDING"` 派生验收项标成 `status="READY"` 塞进 `lane_assignments`（导致退役的 `ZP-gsc-feedback` 分到 9 条 `GSC-MEASURE-*`，k3 分到 priority 99 的旧 `VERIFY-FIX-*`），同时 `normalize_queue_task` 没把 `approval_gate_satisfied` 写进板对象，与板自身 `policy.no_self_approval=true` 矛盾。
- 修复：
  1. `LANES` 与 `LANE_CONTRACT` 收敛为现役 5 条 DSH 车道（移除已退役的 `gsc-feedback` 与 `monthly-matrix`）；测量派生建议的 owner 从退役 `ZP-gsc-feedback` 改归 `ZP-daily-content`。
  2. 所有派生项统一标 `status="PROPOSED"`、`approval_gate_satisfied=false`（仍保留在板 `tasks` 供人查阅，但**永不进入 `lane_assignments` / preflight `ready_tasks`**）。
  3. `normalize_queue_task` 透传 `approval_gate_satisfied` 与 `next_check`，队列里 `status=READY` 但 gate 非 true 的也降级为 `PROPOSED`；`build()` 派工循环显式要求 `status=="READY"` 且 `approval_gate_satisfied is True`。
- 同步把 `lane-preflight.py` `instructions_to_lane` 文案改为「`status=READY 且 approval_gate_satisfied=true` 且 owner_lane 本车道才可执行（PROPOSED 一律不可执行）」。
- 修复后真实协同板重建：`lane_assignments` 五条现役车道全部为 `[]`（与队列真实 READY=0 一致），`PROPOSED` 11 条仅供只读参考。

### 3.2 Windows 并发 `os.replace` 读取瞬时锁修复
- 压测中抓到偶发 `reader` 打开文件 `PermissionError`（Windows 上别人 `os.replace` 替换目标文件瞬间，默认共享标志打开会短暂失败几毫秒），而 preflight 的 `read_json` 一次失败就返回 `None` → `coordination_board` 判 false → 车道 `BLOCKED exit 10`（正是 12-27 k3 preflight 失败的同类并发诱因）。
- 修复：`lane-preflight.py` 板读取增加最多 20 次 × 30ms 有界重试，仍失败再补跑一次 builder 后复读，最终仍无有效 JSON 才判 `coordination_board` 失败；压测 reader 只对 `PermissionError`/`FileNotFoundError` 做最多 25 次 × 10ms 瞬时锁重试，**`JSONDecodeError`（内容撕裂）一律立即判失败**。

### 3.3 顺手修复的既有测试夹具问题
- `test-lane-runtime.py` 中 6 个 `lane-status.mjs` 测试失败与本次改动无关：临时夹具只拷了 `lane-status.mjs`，漏拷它 12-25 起依赖的 `./dsh-delivery-index.mjs`，导致临时 repo 内 node 报 `ERR_MODULE_NOT_FOUND`。已在 6 处夹具同步拷入该依赖，并让测试覆盖新的 gate 规则（新增 `READY-NO-GATE` 必须降级为 `PROPOSED` 且不进 `lane_assignments` 的断言）。

### 3.4 测试结果
- `python scripts/tests/test-lane-runtime.py`：**Ran 28 tests — OK（28/28 全过）**（修复前为 1 failure＋5 errors，全部由缺失夹具依赖引起；协同板 3 个测试修复前后逻辑均核对）。
- `python scripts/selftest-lane-board-preflight.py`：连续 **3 轮**全 PASS（12 并发进程全部 exit 0、0 撕裂、0 残留 `.tmp`）。
- `python scripts/host-lane-finalize.py --self-test`：**6/6 PASS**。

## 4. 未推 commit 是否全部推送上线：再次复核后维持原推荐（不单独全推）
- 截至本轮核验：远端 `origin_ssh/main` 实时仍为 `5235bdab`；本地在 `5dc0e33e` 上再加本批工具脚本 commit 后，所有未推 commit 的 `src/` 与 `public/` 差异仍为 **0**（已实测复核）。
- 结论不变：不为了「把本地提交推干净」而单独触发一次 Cloudflare Pages 构建。这些本地提交在本机已被车道直接使用，推远端只产生一次页面内容零变化的重建。统一在 **12-30 W1 真实页面包上线时一次 `safe-push`**，既上线真改动又把本地工具/报告/基线攒批同步到远端。
- 今晚及后续车道预期：`18:07` watchdog 与 `18:17` daily 将在 DSH 在线与余额 ¥9.98 下自然运行；若本轮无已过门新卡，daily 合法 `NO_OP` 并走 §十四 清单交 host 收口；12-30 前所有车道不写 P0 `src/`，W1 只归 host 于 12-30 执行。

数据来源：DeepSeek 官方余额接口实时返回（2026-12-28 12:39:42 +08）、DSH `schedule.json` deliveryHistory、`session-1807a085` zstd 会话日志按事件类型精确解析、`.hermes/logs/lane-runs.jsonl` 与 `.hermes/logs/host-finalize-runs.jsonl`、`docs/assets/2026-12-28/` manifest/复探 JSON、`git ls-remote`/`git diff`/`git commit` 实测、`test-lane-runtime.py` 与 `selftest-lane-board-preflight.py` 实跑输出。校准日期：2026-12-28；校准状态：已校准。
