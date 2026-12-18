# 2026-12-18 主会话脚本闭环（5 步）记录 — money-keyword 分析管线

> 依据：K3 指令「针对当前 Python/Node.js 脚本执行闭环优化」+ 2026-12-13 战略 10.2#6（数据产品化：每周固定生成三语词页 CSV）+ 今日 `2026-12-18-ZP-k3-review.md` NEXT①。
> 数据来源：`docs/assets/2026-12-17/gsc-query-page-28d.csv`（窗 2026-11-19..2026-12-16，manifest OK）+ `docs/assets/2026-12-12` / `2026-12-08` 历史档。

## 1. 执行与评估（发现的错误）

| # | 错误 | 位置 |
|---|---|---|
| 1 | `FileNotFoundError: F:\docs\assets\2026-12-12\gsc-query-page-28d.csv` — `重要文件/2026-12-13/analyze_money_keywords.py` 从交付位置运行必崩 | `ROOT = parents[3]` 位置敏感 |
| 2 | `render_strategy_charts.py` 同病（4 份快照同款） | 同上 |
| 3 | 无法周更：`CURRENT/PREVIOUS/窗口` 三处硬编码 12-12/12-08/11-14..12-11 | 违反 10.2#6 每周刷新要求 |
| 4 | （回归中抓到）`--current` 传相对路径时 `relative_to(root)` ValueError | canonical 新脚本 |

## 2. 归因

- parents[3] 在原位置 `docs/assets/2026-12-13/` 恰好=仓库根，复制到 `重要文件/2026-12-13/` 后层级+1 即指向 `F:\`——**脚本可移植性缺陷**，非数据问题。
- 硬编码输入日期使「周更」变成手工改代码，违背战略的产品化要求。

## 3. 策略

1. 建 canonical `scripts/money-keyword-page-map.py`：仓库根自动发现（AGENTS.md + src/ 标记向上查找）＋ `--current/--previous/--out` 参数（默认自动取最新两档）＋ 窗口从 bundle manifest 读取 ＋ **写盘前形状断言门** ＋ `--selftest` 11 用例离线自检 ＋ summary 含 sha256/window/数据来源行。
2. 4 份快照脚本最小修补 ROOT（备份至 `.hermes/tmp/root-patch-backup-20261218/`，断言未过不写盘）。
3. 12-12 档保留 12-13 交付焦点值回归锚点（逐词 impressions+加权位次断言，仅当 current=12-12 时运行）。

## 4. 重构（代码）

- 新增 `scripts/money-keyword-page-map.py`（业务逻辑与 12-13 快照逐字同源）。
- 修补 `重要文件/2026-12-13/{analyze_money_keywords,render_strategy_charts}.py` + `docs/assets/2026-12-13/` 同名两份（共 4 文件，各替换 1 行 ROOT → 发现函数）。
- 修复回归抓到的相对路径 Bug（resolve + 安全 rel 助手）。

## 5. 回归验证（全部 PASS）

| 检查 | 结果 |
|---|---|
| canonical `--selftest` | **11/11 PASS** |
| 12-13 重放（12-12 vs 12-08 档） | 行数 **zh 126 / en 213 / ja 12** 与交付一致；焦点锚点断言通过 |
| 双方法复算 | 重放 4 份 CSV 与 `docs/assets/2026-12-13/` 交付 **SHA-256 逐字节一致** |
| 周更刷新（12-17 vs 12-16 档 → `docs/assets/2026-12-18/`） | exit 0；总行 3,073/点击 78/展示 22,576 与 12-17 manifest **独立吻合**；词表 zh 132 / en 217 / ja 9（窗 11-19..12-16；ja 12→9 为窗口切换后 min_imps 过滤合法变化）；en 无可见行类目仅剩 place-cards |
| 修补后快照重放（`重要文件/` 位置） | analyze + charts 双双 exit 0（此前必崩）；4 张 PNG 幂等重生成 |
| cohort `same-query-same-page-cohort.py` | `--selftest` **8/8 PASS**；`--all` 干跑 3 实验（HUB-4 / TRANSPARENT / DESIGN-FILE-ZH）全走通，12-19 前正确判 **MEASURE** 不提前判胜败 → 明日复测链路就绪 |

## 6. 交付与边界

- 新周更词表：`docs/assets/2026-12-18/`（5 CSV + summary JSON）。
- 未改任何 src/、未改真值、未动实验变量；cohort 干跑结果只写 `.hermes/tmp/cohort-dryrun/`（不冒充车道产物）。
- 明日（12-19）k3 lane 复测命令（干跑已验证）：`python scripts/same-query-same-page-cohort.py --all --current docs/assets/<当日>/gsc-query-page-28d.csv`。
