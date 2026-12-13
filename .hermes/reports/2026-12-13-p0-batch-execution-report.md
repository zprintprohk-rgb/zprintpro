# 2026-12-13 · 战略落地批次（P0-006 / P0-001 / P1-008 / P0-002 / P0-004 / P0-005 / P1-009）

VERDICT: PARTIAL
CONSUMED: `重要文件/2026-12-13-three-site-money-keyword-ranking-and-next-stage-strategy.md`（全 479 行）| `重要文件/2026-12-13/next-stage-task-cards.json`（全 668 行）| `query-page-analysis-summary.json` | `.hermes/logs/lane-status.json` @ 2026-12-09 20:22（DSH 腿接入前）| `.hermes/logs/lane-runs.jsonl`（176 行基线）| `.hermes/cron-prompts/lane-results-bus-contract.md` | `.hermes/logs/2026-12-12-ZP-{blog-deepfix,daily-content,k3-review,cron-watchdog}.md` | `scripts/{lane-git-commit.py,lane-preflight.py,lane-status.mjs,cron-watchdog.py}`
DELIVERED: 6 张任务卡落地（P0-001/P0-002/P0-004/P0-005/P0-006/P1-008）+ 1 张审计（P1-009）；src 改动仅 `src/data/blog-data/en.json`（1 文件 1 行，5 处内部编辑引用清零，title/desc/canonical 未动）；新增 3 个脚本 + 2 处脚本加固 + 契约文件 STEP -2 段；`docs/assets/2026-12-13/` 三档 GSC + manifest
NEXT: ① 已部署并线上复探（§8/§9）；仍按 §11 打开 D1/D2/D3；② 12-15 四 hub D7 只能写 MEASURE（GSC 数据实际末日 12-10，见 §3 边界）；③ 纸袋 64 处 MOQ-100 在 D2 拍板前一律不动；④ 12-16…12-18 才轮到 en catalog PDP / zh rush / zh certificates 单变量批（战略 §10.1 表）；⑤ DSH 总线自然轮 7 天验证，首次复盘 2026-12-20

数据来源:
- GSC Search Analytics API（service account `zprintpro-gsc-reader@...`，`sc-domain:zprintpro.com`），本批 2026-12-13 08:3x 拉取，请求窗 2026-11-15…2026-12-12，实际数据末日 **2026-12-10**
- `.hermes/logs/lane-runs.jsonl`（177 行；含本批 1 条 08:22:52 自检行，见 §6）
- DSH schedule store `C:\Users\Administrator\.dsh\storages\schedule.json`（111 条记录，5 条 ZP 车道 active）
- 子审计：`.hermes/reports/2026-12-13-P0-004-residual-audit.{md,json}`、`.hermes/reports/2026-12-13-P1-009-ja-protective-audit.{md,json}`
- 线上探针：`web_fetch` 于 2026-12-13 08:4x（en catalog 文章 HTTP 200；文中 5 处内部标记仍在，因本批尚未部署）

---

## 1. 执行顺序与理由（为什么这样排）

战略 §10.1 已给出 14 天顺序，本批只做**当天可独立验收、且不被 D7 窗口污染**的项：

| 顺序 | 卡片 | 为什么排这里 | 结果 |
|---|---|---|---|
| 1 | P0-006 白名单 | 零内容风险、纯代码，且是 P0-005 / 后续所有 lane 提交的前置（分类组件此前根本提交不了） | ✅ 完成 |
| 2 | P0-001 + P1-008 证据链 | 没有总线，后面每一批都无法证明「跑过、跑出了什么」；战略 §0.1 第 1 条 | ✅ 完成（代码+口径），自然轮验证待 7 天 |
| 3 | P0-002 同日三档 | 12-15 / 12-19 复测都依赖它；同日供给缺失时「报告互相矛盾」会复发 | ✅ 完成 |
| 4 | P0-004 残留复核 | 只审计不改真值，为 P0-005 与 D2 决策提供当前计数 | ✅ 完成（结论推翻 12-12 的 8） |
| 5 | P0-005 catalog 清理 | 依赖 4 的计数；bounded 单页，不叠变量 | ✅ 源清理完成，线上待部署 |
| 6 | P1-009 ja 审计 | 只读，不动 ja 内容（D3 未决） | ✅ 完成 |

**明确未做（不是漏做）**：P0-003（D7=12-15）、P0-007（D7=12-19）是日期门；P1-001/002/003 战略写明 12-16…12-18；P1-004/005 依赖 P0-003/P0-007；P1-006 排 12-20…12-26。今天动这些＝提前叠变量，违反战略 §11.4 与 §5 停止条件。

## 2. P0-006（host 白名单）— 完成

- `scripts/lane-git-commit.py`：`ALLOWED_PATHS` 增三条**精确路径**（`src/components/category/CategoryIndustries.tsx`、`src/components/CategoryPillarContent.tsx`、`src/components/quote/QuoteCalculator.tsx`），未加任何目录通配。
- **顺带修掉一个真实漏洞**：旧匹配对文件条目用 `startswith()`，`X.tsx.bak` / `X.tsx.orig` 会顺带被选进 lane commit。改为「目录尾 `/` 才作前缀，其余精确相等」。
- 选择逻辑抽成纯函数 `select_allowed_paths()`，新增 `--self-test`（无 git 调用、无真仓依赖）：
  - `positives selected 3/3`；`negatives rejected 8/8`；`runtime-only skipped 4/4`；`PASS` exit 0。
  - 负例含 `.bak`、`Extra`、`Legacy`、`middleware.ts`、`wrangler.toml`、`next.config.js`。
- 独立审计（P0-004 子报告）复核：`ALL_THREE_SELECTED_TODAY`；12-12 报告的「缺三条」在 08:20:40 首读时**成立**，08:21 本补丁后过期 —— 结论具时效性，已如实记录。

## 3. P0-002（同日三档 GSC）— 完成

新增 `scripts/gsc-three-dimension-bundle.py`（三档 + manifest + 双方法复算 + 采样时点）。

| 维度 | 文件 | 行 | 点击 | 展示 | 展示加权位次 | 双方法 |
|---|---|---:|---:|---:|---:|---|
| property(date) | `docs/assets/2026-12-13/gsc-property-28d.csv` | 26 | 516 | 36,428 | 20.6817 | agree ✅ |
| page | `gsc-page-28d.csv` | 595 | 524 | 40,860 | 21.5571 | agree ✅ |
| query×page | `gsc-query-page-28d.csv` | 2,893 | 66 | 20,377 | 32.3626 | agree ✅ |

- manifest `gsc-bundle-manifest.json`：请求窗 2026-11-15…12-12，**实际数据末日 2026-12-10**（`window_note: ACTUAL_DATA_ENDS_BEFORE_REQUESTED_END`），三档各自 SHA-256 / bytes / `generated_at` / `sampled_at`，`coverage_status: COVERAGE_NOT_COMPARABLE`，`duplicate_pairs` 检测。
- **口径差异必须记住**：12-12 战略用的联合档是 2,933 行 / 68 点击 / 21,108 展示（窗 11-14…12-11）。本批是 2,893 / 66 / 20,377（窗 11-15…12-12）。**窗口不同，不可与战略表逐项相减**。
- **对 12-15 D7 的硬含义**：GSC 发布滞后 2–3 天，12-15 那天能拿到的数据约到 12-12…12-13；对 12-08 部署的四 hub 只有 4–5 天数据，**D7 判定只能写 MEASURE，不能 SCALE**（战略 §11.2 已定，此为本批实测证据）。

## 4. P0-004（残留卫生复核）— 完成，且**推翻了 12-12 的计数**

- 纸袋旧 MOQ-100 语境：**64 处**（zh-hk 10 / en 38 / ja 16），另有 3 条边界项。双方法最终 agree（A=逐行判读，B=距离扫描 + 数字边界），B 首轮仅 48 → 表格格被切断，属**测量口径错误**（§0.23.2 闸门 1），修正后收敛。
- 12-12 的「8 处（5/2/3）」**不可复现且自身算术矛盾**（5+2+3=10≠8）；它只覆盖单篇文章的 CTA 级字串，不是全量。
- `products.ts` 纸袋 6 SKU 全为 **10**（现真值），0 处纸袋 MOQ-100 → 冲突全部在内容层。
- 线上 6 页 HTTP 200，`INVALID_RESPONSE = 0`；线上实见 **11 处** 100-MOQ（en 产品页 7、zh-hk 分类页 2、ja 分类页 2）。en 分类页响应在 Industries 段前被截断 → 记 `NOT_ZERO`，不记 0。
- **一处结构性发现**：zh-hk/ja 分类页那 4 处「100 個起 / 100枚から」的来源正是 `CategoryIndustries.tsx`，而该文件此前不在 lane 白名单 → P0-006 与 D2 清理是同一根链条；白名单已通，但**值仍须等 K3 的 D2**。

## 5. P0-005（en catalog 内部编辑引用）— 源清理完成，线上待部署

清理前线上（08:4x web_fetch，HTTP 200）5 处内部标记：

| # | 原文 | 处置 |
|---|---|---|
| 1 | `…does not apply to the product. 【evidence over badge】` | 删括号，保留原句 |
| 2 | `…the name of the entity that issued it. 【issuer and date】` | 删括号，保留原句 |
| 3 | `Figures in this profile are to be calibrated against the case library before they are quoted as results.` | 改写为面向客户的边界句：「The figures in this profile describe scope, not a quoted price: production dates, freight and duty are confirmed in the written quotation.」 |
| 4 | `The 3mm bleed default follows the print-truth decision recorded on 13 November 2026.` | 改写为：「The 3mm bleed default is the specification applied to every catalogue file we print.」 |
| 5 | Sources 行 `the 2026-11-13 print-truth decision for the 3mm bleed default` | 改写为：「ZprintPro's current print specification for the 3mm bleed default」（保留实质出处，去掉内部流程黑话） |

- 改动范围：`src/data/blog-data/en.json` 单文件，净 1 行（JSON 单行巨型串）。title / description / slug / canonical / schema / 价格 / MOQ 全部未动。
- 校验：`JSON.parse` OK；`research` 四串各 0 命中；本文 `【` = 0；`blog-data-integrity-guard` 3 档严格校验通过；`gsc-leak-guard` 0；`npx tsc --noEmit` exit 0。
- **未命中不等于已上线**：部署前线上仍是旧串，必须部署后独立复探（§7）。

## 6. P0-001 + P1-008（DSH 证据链接回）— 代码与口径完成，自然轮 7 天待验

**问题复核（与战略一致）**：Windows 五任务自 2026-12-09 20:20:47 Disabled（防双跑，既定设计）；DSH 五实体 active（daily 18:17 / weekly Fri 19:23 / blog Sat 20:17 / k3 12:05 / watchdog 18:07）。DSH 只投 prompt 给会话，不经 `.hermes/cron-run/*.cmd` → 12-10…12-12「报告有、run-context 无、锁无、bus 0 行、host finalize 无」。

落地（全部为本批新增/修改，均无 git 写入能力）：

1. `scripts/dsh-delivery-index.mjs`（新）— 读 DSH store（`$DSH_HOME/storages/schedule.json`），按 prompt 内的 `ZP-<lane>` token 映射车道。实测 `active_lanes=5`，并**独立复现** 12-12 k3 的 136 分钟延迟（战略写 2h16m12s）。
2. `scripts/dsh-lane-bus.py`（新）— `start`（preflight+锁+run-context）、`finish`（校验当日报告→追加 `trigger=dsh` 总线行→释放锁）、`status`、`reconcile`、`selftest`。**不做 git**（避免第二提交者）。
   - `selftest` 4/4 PASS（缺报告拒收 / 四字段 OK 接受 / verdict 读取 / AUTO-FILL 拒收），夹具在 `.hermes/tmp` 内建后自清，**不碰生产总线**。
   - `finish` 无当日报告 → exit 6，且不写 OK 行（已实测）。
3. `scripts/lane-preflight.py` — 新增 `--runtime {schtasks,dsh}`：DSH 会话的凭据由 DSH 持有，wrapper 专属的 `DEEPSEEK_API_KEY`/provider 检查不适用；**声明式跳过**（写 `trigger_runtime: DSH_SESSION`），不用 test-only 开关。总线行 `trigger` 跟随 runtime。
4. `scripts/lane-status.mjs` — ① 读 DSH 为第一等触发腿（`trigger_layers.dsh`，每 lane 带 `last_delivery / delay`）；② 新判定 `CONTENT_DELIVERED_BUT_BUS_PARTIAL`（有报告/有 DSH 投递但无总线，既不是 OK 也不是 MISSING）；③ Windows Disabled 在 DSH active 时**不再误报**为故障；④ 修掉「无 run 时把 report 丢成 null」的旧 bug（正是它让「报告存在」在盘面上消失）；⑤ 当日的 pre-window preflight 记录不再把整天判死（改 PENDING）。
5. `scripts/cron-watchdog.py` — 打印触发层归属；`BUS_PARTIAL` 独立标签；新增 `check_dsh_leg()`：DSH store 不可读 / 今日投递但总线无行 / 投递延迟 ≥30 min 三类告警。
6. `.hermes/cron-prompts/lane-results-bus-contract.md` — 顶部加 **STEP -2**（5 条车道 prompt 都读本文件，无需改 5 条长 prompt）：开工 `start`、收尾 `finish`、失败 `--verdict BLOCKED --reason`、报告加 `BUS:` 行、shell 不可用时写 `BUS: UNAVAILABLE(...)`。

**盘面变化（机器判据，非自我播报）**：

- `node scripts/lane-status.mjs --days=7` → problems 从「5 条 Windows Disabled 假故障」变为 **4 条真实缺口**：
  `daily 12-12 / weekly 12-11 / blog 12-12 / k3 12-12 -> CONTENT_DELIVERED_BUT_BUS_PARTIAL`，历史行不再被抹成 MISSING。
- `python scripts/cron-watchdog.py` → 打印 `DSH=OK active_lanes=5 | Windows=DISABLED_BY_DESIGN`，5 条新告警 = 4 条 bus 缺口 + 1 条 k3 136 分钟延迟。
- 逐日对账落盘：`.hermes/logs/dsh-reconcile-2026-12-12.json`（bus_partial=4）。

**本批的自我污染（如实登记）**：08:22:52 我用 `--runtime schtasks` 误跑了一次 `start`，preflight 按 Windows 口径判 `DEEPSEEK_API_KEY` 缺失并写了 1 条 BLOCKED 总线行（177 行里那一行）+ 一份 `2026-12-13-ZP-daily-content.md` AUTO-FILL 占位报告。**总线行不删不改**（append-only 证据）；占位报告会被今晚 18:17 自然轮覆盖；lane-status 已按「窗口未到」判 PENDING，不会把它当成今天的失败。08:23:06 以 `--runtime dsh` 复跑通过（`preflight_exit=0`，锁正常获取/释放）。

## 7. P1-009（ja 保护性审计）— 完成，发现 1 个必须先解的真值冲突

- ja 查询 ≥10 展示 **73 条**；子集 498 行 / 473 查询 / 74 页 / 2,848 展示 / 加权位次 31.4117（与任务卡 baseline 一致）。
- `{PRODUCT_NAME}` 残留 **0**（grep / python / node 三法一致）；用户可见 `{...}` 残留 0（85 处 `{locale}` 由渲染器替换）；简中字符 raw 56 / user-facing 16。
- 真值核对 24 项：MATCH 5 / **MISMATCH 8** / NO_SOURCE 11。
- **Top D3 blocker（TB-06）**：ja textbooks PDP 同屏出现 **¥1,288** 与 **¥100–1,000** 两套价格，叠加 157g/250g 与 MOQ 口径冲突 → 必须 K3 裁决后才能动（本批不动）。
- **D3 编号冲突**：SSoT 里 D3 = `en_small_batch_stickers`，ja 无源声明实际对应 D5/D6。已标 `D3-ID-COLLISION`，建议 K3 一次性正名，否则后续每个车道都会引错。

## 8. 部署 / push 判定（已执行成功）

- 本批 commit 使用**精确 pathspec**，不 `git add -A`；未夹带会话前既有的 150 项未跟踪/已修改脏文件（含 `public/sitemap-image.xml`、`cron-lanes.json`、`lane-runs.jsonl` 等历史遗留）。
- 提交：`5f39471e`（32 文件，+8,268 / −27）。pre-commit 钩子实际跑过：`DoD 铁律 通过 / Encoding 通过 / Simplified Chinese 通过`；pre-push 钩子跑了 12 段 blog 骨架 + 规则翻译层等 21 道门童，全绿。
- 远端：`8cf32eaa..5f39471e  main -> main`（连带 12-12 的 2 个未推 docs commit，仍只 1 次 CF build）。
- `node scripts/verify-deploy.mjs 5f39471e` → **CF Pages: success**（run 150864036670），`PASS — deploy is live`。

## 9. 线上独立验收（部署后，2026-12-13 08:3x）

`https://zprintpro.com/en/blog/catalog-printing-china-supplier-guide/` → HTTP 200：

| 检查 | 结果 |
|---|---|
| `【evidence over badge】` / `【issuer and date】` | **0** |
| `to be calibrated` / `print-truth decision` | **0** |
| 改写句 1 | 已渲染：「The figures in this profile describe scope, not a quoted price: production dates, freight and duty are confirmed in the written quotation.」 |
| 改写句 2 | 已渲染：「The 3mm bleed default is the specification applied to every catalogue file we print.」 |
| Sources 行 | 已渲染：「ZprintPro's current print specification for the 3mm bleed default」 |
| `<title>` | `China Catalogue Printing Supplier Guide 2026 \| ZprintPro`（未动） |

→ P0-005 的「源 0 / 线上 0」双条件**同时成立**。这是卫生修复，**不附带任何排名结论**。

## 10. 未验证边界（不许外推）

- 无本批改动导致的排名/点击变化证据：en catalog 是卫生修复，**不带来排名结论**（战略 §P0-005 retest 明写）。
- 四 hub D7（12-15）与 transparent / design-file-specs D7（12-19）都还没到，且受 §3 的 GSC 滞后约束（12-15 可测数据约止于 12-12）。
- 无 country×page；无 GA4/008/订单/询盘数据（§0.37 已关闭，本批不接）。
- DSH 总线接回的自然轮验证要 **7 个连续日**（任务卡 P0-001 retest：首次复盘 2026-12-20）。本批只证明了「代码可用 + 盘面判定正确」，**不是** 7 天自然轮已通过。
- 全仓 `【` 仍有 143 处（其他 en 文章的内部标记），本卡范围只含 catalog 一篇；其余需另立 bounded 卡，不在本批擅自扩围。

## 11. 需要 K3 的（只列真值，不塞回已关闭的数据接入）

1. **D2 纸袋 MOQ**：现内容层 64 处写 100，`products.ts` 写 10。先定真值，再谈 64 处批量清理（一次性 bounded 批，不逐条改）。
2. **D1 posters 三套价**：A1/A2 近首页页在真值未决前只做技术验收 + HOLD。
3. **D3 ja 无源声明 + 编号正名**：含 TB-06 双价冲突（¥1,288 vs ¥100–1,000）与 `D3-ID-COLLISION`。
