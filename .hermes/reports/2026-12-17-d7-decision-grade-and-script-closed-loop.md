# 2026-12-17 · D7 决策级复测（EXP-1208-HUB-4）+ Python 复测引擎 5 步闭环修复

VERDICT: HOLD（方向改善；多变量批；SCALE 只能由 ZP-k3-review 签）· 引擎缺陷已修并回归通过
CONSUMED: `docs/assets/2026-12-17/gsc-bundle-manifest.json`（请求窗 11-19..12-16，**实际数据末日 2026-12-15 = D7**）| `docs/assets/2026-12-17/gsc-query-page-28d.csv`（3,073 行 / 78 点击 / 22,576 展示）| `.hermes/tmp/pre-EXP-1208-HUB-4.csv`（28d 止 12-07）| `.hermes/tmp/post-EXP-1208-HUB-4.csv`（12-08..12-15，1,494 行）| `.hermes/tmp/pre8-EXP-1208-HUB-4.csv`（8d 止 12-07）| `2026-12-17-ZP-{k3-review,cron-watchdog,daily-content}.md`
DELIVERED: `scripts/same-query-same-page-cohort.py` 抗噪修复（`--pre-days` 窗长守卫 + 展示加权 lost mass + 显著消失对；selftest 6→8）+ 3 份 D7 / 滚动 cohort JSON + `pre8-*.csv` + 本报告

数据来源:
- GSC API（service account）：`docs/assets/2026-12-17/`（property 538/39,552/21.2193；page 545/44,119/21.9176；query×page 3,073/78/22,576/32.3775；双方法 agree）
- 运行：本会话 19:12-19:25 实跑（exit code + 秒表见 §2）
- 部署：`origin_ssh/main` = `e1a06034`（19:12:33 推）；CF Pages **success 19:16:02**

---

## 1. 今日（12-17）车道结果

| 实体 | 结果 | 证据 |
|---|---|---|
| k3-review（12:05） | PARTIAL，`lane-bus start+finish`，bus 185→… | `2026-12-17-ZP-k3-review.md` |
| watchdog（18:07-18:11） | PARTIAL，`dsh` 总线行 | `2026-12-17-ZP-cron-watchdog.md` |
| daily（18:17-18:50） | `a81057a2` **可移貼紙 zh-hk G1 直答塊 +31/−0**（批2 剩餘 5 頁之 1，單變量）+ `e7a4fd04` / `e1a06034` docs | 报告首段 |
| host（本轮） | 推 `4a1727f0..e1a06034`（4 commit：21ebb4d6 blog 标题裁定 + a81057a2 + e7a4fd04 + e1a06034）；**CF success 19:16:02**；线上自探 `/zh-hk/product/removable-stickers/` HTTP 200，`data-direct-answer` ×2、`可移貼紙 · 直接答案` ×2 | verify-deploy + urllib 探针 |

## 2. 5 步闭环（执行 → 归因 → 策略 → 重构 → 回归）

### 步 1 执行与评估（实跑，exit + 计时）

| 脚本 | exit | 耗时 | 结论 |
|---|---|---|---|
| `lane-git-commit.py --self-test` | 0 | 105 ms | PASS 3/3 · 8/8 · 4/4 |
| `dsh-lane-bus.py selftest` | 0 | 100 ms | PASS 4/4 |
| `same-query-same-page-cohort.py --selftest`（修前） | 0 | 77 ms | PASS 6/6 |
| `lane-status.mjs --days=7` | 1（ATTENTION，设计如此） | 0.64 s（`--no-sched`）/ 2.0 s（含 schtasks） | 无异常 |
| `dsh-lane-bus.py reconcile --date 2026-12-17` | 0 | 124 ms | with_bus_row 3 / bus_partial 0 |
| `cron-watchdog.py` | 1（有新告警） | 10.1 s | 告警为历史 bus 缺口 + PARTIAL，非崩溃 |
| `gsc-three-dimension-bundle.py --date 2026-12-17` | 0 | 7.1 s | 三档 OK，actual_end 12-15 |
| `hub-experiment-live-assert.py` | 0 | 12.4 s | 16/16 PASS |
| `fetch_gsc_data.py`（8d post 窗） | 0 | 2.4 s | 1,494 行 |
| `gsc-query-page-daily.py --date 2026-12-17` | 0 | 6.4 s | 端到端 OK（仅 manifest 时间戳变化） |
| **`same-query-same-page-cohort.py` D7 pre28/post8** | 0 | — | **decision = FIX_SIGNAL，lost 40/74（54%）** ← 缺陷 |

### 步 2 错误归因（根因，不是表面）

- **表因**：D7 数据（data_end 12-15 = D7）到了，引擎却报 `FIX_SIGNAL: 40 of 74 baseline pairs disappeared (54%)`，挡住 `23 改善 / 10 恶化` 的方向读数。
- **根因 1（逻辑错误）**：`lost_pairs` 规则是在**等长滚动窗（28d vs 28d）**口徑下写的；pre/post 对比是 **pre 28d vs post 8d**，低频 query×page 行在短窗天然不出现 → 54% 「消失」是窗长差产物，不是路由退化。
- **根因 2（第二层，实测才现形）**：即便拿**等长 8d/8d** 窗，lost 仍 21/48（44%）——其中 **16 对 pre 只有 1 次展示**、3 对 2 次；展示加权消失质量仅 **7.2%**，`pre≥5 展示`的显著对只消失 **1/23（4.3%）**。raw 计数被 1-impression 噪声主导 → 单方法计数陷阱。
- **不是**：API 超时 / 依赖缺失 / 方法 A/B 复算不一致（`methods_agree: true` 全程）。

### 步 3 策略

1. 新增 `--pre-days N` → 算 `post_days = window_days + 1`；|pre−post| > 20% 判 `window_mismatch` → **窗长不匹配时 lost 不得触发 FIX_SIGNAL**（只作信息字段 + reason 写明 `LOST_PAIRS_UNRELIABLE`）。
2. 抗噪路由信号：**展示加权消失质量 `lost_mass_ratio > 20%`** 或 **pre≥5 展示的显著对消失率 `significant_lost_ratio > 20%`** 才判 FIX_SIGNAL（且窗长匹配）。
3. 输出 `matched_window_recipe`（pre = 与 post 等长、止于 deploy−1 的窗），杜绝下次再拿 28d 与 8d 直接比。
4. selftest 增 2 条：mismatch 不得 FIX_SIGNAL；matched 仍能 FIX_SIGNAL。

### 步 4 重构（`scripts/same-query-same-page-cohort.py`，完整文件已提交）

- `run_experiment(..., pre_days=None)`；新增字段 `pre_days/post_days/window_mismatch/lost_pairs_ratio/lost_mass_ratio/significant_lost_pairs/significant_base_pairs/significant_lost_ratio/routing_loss_signal/lost_pairs_unreliable_due_to_window_mismatch` + `matched_window_recipe`。
- FIX_SIGNAL 分支改为 `routing_loss_signal and not window_mismatch`；reason 补齐两类噪音说明。
- CLI 新增 `--pre-days`；滚动模式（不传）行为不变。

### 步 5 回归验证（改后实跑）

| 用例 | 改前 | 改后 |
|---|---|---|
| `--selftest` | 6/6 | **8/8 PASS** |
| D7 pre28/post8（`--pre-days 28`） | FIX_SIGNAL | **HOLD** + `LOST_PAIRS_UNRELIABLE`（window_mismatch=True） |
| D7 matched 8d/8d（`--pre-days 8`） | — | **HOLD**（lost_mass 7.17%、sig 1/23 → 非路由信号） |
| rolling `--all`（12-17 档） | — | 三个实验仍 MEASURE（行为不变） |
| 其余脚本 exit | — | 与改前一致（lane-status/watchdog exit 1 是 ATTENTION/告警设计） |

## 3. D7 决策级结果（data_end 2026-12-15 = D7）

| 口径 | cohort | 改善/恶化/持平 | 展示加权位次 | 展示 | 判定 |
|---|---:|---|---:|---:|---|
| **等长 8d/8d**（pre 11-30..12-07 vs post 12-08..12-15） | 27 | 16 / 8 / 3 | **45.60 → 38.17**（−7.43） | 466 → 593（+27%） | **HOLD** |
| 28d pre vs 8d post（次级对照） | 34 | 23 / 10 / 1 | 43.75 → 37.83 | 1,328 → 609（窗长不同不可比） | HOLD（lost 已标注不可靠） |
| 滚动 28d（12-08 档 vs 12-17 档） | 65 | 18 / 16 / 31 | 44.01 → 42.43 | 1,256 → 1,661 | MEASURE（混合） |

- 路由退化检查：lost mass **7.17%**（<20%）、显著消失对 **1/23**（4.3%）→ **无路由退化信号**。
- 点击：pre 1 → post 0（27 对合计），CTR 仍近零；**不是排名胜利**，是位次方向改善。
- 为什么 HOLD 不是 SCALE：四 hub 首屏直答 + 四 PDP→hub 回链同窗（多变量）；12-08 spam update 同窗；仅 ZP-k3-review 可签 SCALE。
- 姊妹实验（D7=12-19 未到）：EXP-1212-TRANSPARENT 17 对 1/3/13 MEASURE；EXP-1212-DESIGN-FILE-ZH 4 对 0/0/4 MEASURE。

## 4. 下一步

1. ZP-k3-review 独立复核本 HOLD 与 27 对明细 → 决定是否 SCALE（本轮不代签）。
2. 12-19：EXP-1212 两支 D7 复测（transparent / design-file-specs）。
3. blog 标题两候选（en paper-bag-buying-guide 59→53；zh 2027-monthly-calendar-printing-timetable 60→56）按契约 §〇之四 单变量执行（每轮 1 页）。
4. 仍等 K3：D1 posters 三套价 / D3 ja 无源声明。
