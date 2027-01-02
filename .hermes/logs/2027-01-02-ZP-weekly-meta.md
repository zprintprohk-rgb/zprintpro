# 2027-01-02 ZP-weekly-meta — 延迟周复盘：固定集 T1 31→33（en +2 为低样本词）、GEO 无官方基线、0 个 CTR/title 提案；首周五追加 1 月资源档

VERDICT: OK
CONSUMED: `scripts\lane-bus.cmd start --lane ZP-weekly-meta` @ 2027-01-02 13:28:50 +08（exit 0、run_id `ZP-weekly-meta-20270102T132850-20956`、idempotency_key `28252a235c64f0f1`、preflight_exit 0、stale_lock_recovery=NO_LOCK、day=2027-01-02）｜`.hermes/logs/run-context-ZP-weekly-meta.json`（previous_run=12-25 recovered FAILED；retry_queue 仅该历史恢复记录；coordination.ready_tasks=[]；sibling 为 daily/blog PENDING、k3 MISSING）｜`.hermes/cron-prompts/lane-results-bus-contract.md`（§§〇／〇之二／〇之三／六／十二／十三／十四：四步链、固定集、GEO 官方口径、12-30 冻解门、禁 git 写、deliverables 清单与 host finalize）｜`.hermes/logs/lane-status.md` / `.json`（2027-01-02 13:29 生成；verdict=ATTENTION，problems 为 weekly 2027-01-01 MISSING、k3 2027-01-02 MISSING；DSH active_lanes=5、Windows DISABLED_BY_DESIGN）｜`.hermes/logs/strategy-task-queue.json`（105 卡、READY=0、gate_true=8：7 张 DONE_DEPLOYED＋1 张 SCHEDULED 的 doujin B）｜`docs/assets/2027-01-02/priority-action-queue.json`（351 项、`ANALYSIS_ONLY_NOT_EXECUTION_APPROVAL`、actual_data_end=2026-12-31）｜最近车道报告 `.hermes/logs/2026-12-31-ZP-k3-review.md`、`2026-12-31-ZP-daily-content.md`、`2026-12-31-ZP-cron-watchdog.md`｜最新进度增补 `重要文件/2026-12-30-three-site-money-keyword-homepage-flywheel-v2-progress-and-pdp-title-governance.md`（§1／§5／§7／§7.9）＋主战略 `重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md`（§0–§3／§6／§11–§12／§18–§19）＋背景 `重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md`、`重要文件/2026-12-24-three-site-money-word-review-and-recursive-flywheel-strategy.md`（冲突以 12-30 增补、v2、契约 §十三／§十四与 K3 最新拍板为准）｜`docs/assets/2027-01-02/` 本轮重拉并复算的 GSC bundle／query×page／slot audit／money keyword maps／固定集 summary／priority queue｜`.hermes/logs/periodic-review-weekly-2027-01-02.json/.md` 与 `periodic-review-monthly-2027-01-02.json/.md`｜`GSC数据/` 文件名清点（最新仍为 2026-12-06 的普通 Performance 导出；无官方 Generative AI performance／Insights）｜只读 `git log`、`git status --porcelain -- src/`、`host-finalize-runs.jsonl`｜`node scripts/rotate-copy-fingerprint.mjs` dry-run。
DELIVERED: `.hermes/logs/2027-01-02-ZP-weekly-meta.md`｜`.hermes/logs/periodic-review-weekly-2027-01-02.json`｜`.hermes/logs/periodic-review-weekly-2027-01-02.md`｜`.hermes/logs/periodic-review-monthly-2027-01-02.json`｜`.hermes/logs/periodic-review-monthly-2027-01-02.md`｜`docs/assets/2027-01-02/en-category-opportunity-summary.csv`｜`docs/assets/2027-01-02/en-money-keyword-page-map.csv`｜`docs/assets/2027-01-02/fixed-en213-keyword-page-map.csv`｜`docs/assets/2027-01-02/fixed-zh126-keyword-page-map.csv`｜`docs/assets/2027-01-02/ga4-organic-landing-28d.csv`｜`docs/assets/2027-01-02/gsc-bundle-manifest.json`｜`docs/assets/2027-01-02/gsc-page-28d.csv`｜`docs/assets/2027-01-02/gsc-property-28d.csv`｜`docs/assets/2027-01-02/gsc-query-page-28d.csv`｜`docs/assets/2027-01-02/gsc-query-page-manifest.json`｜`docs/assets/2027-01-02/hub-experiment-same-query-page-comparison.csv`｜`docs/assets/2027-01-02/independent-gsc-recount.json`｜`docs/assets/2027-01-02/ja-dynamic-discovered-keyword-map.csv`｜`docs/assets/2027-01-02/ja-protective-keyword-page-map.csv`｜`docs/assets/2027-01-02/priority-action-queue.json`｜`docs/assets/2027-01-02/query-page-analysis-summary.json`｜`docs/assets/2027-01-02/slot-audit-28d.json`｜`docs/assets/2027-01-02/slot-audit-digest.md`｜`docs/assets/2027-01-02/zh-hk-money-keyword-page-map.csv`；`PRODUCTION_DEPLOY: PENDING_HOST_FINALIZE`（纯报告／docs，无 src、无 push、不触发 CF build）。
NEXT: ① host 在本轮 finish 释锁后跑 `python scripts/host-lane-finalize.py --lane ZP-weekly-meta --date 2027-01-02`（默认 dry-run，核对 24 文件后 `--apply`；纯 docs 预期 `SKIPPED_NON_SRC_LOCAL_BATCH`）｜② k3／host：GSC 最新 `actual_data_end=2026-12-31` 已越过剩余 8 个实验的 D7 数据门 `>=2026-12-30`，但仍须由 k3 在 2027-01-02 轮逐个单跑并落盘；本车不代跑、不把“数据已到”写成“8 个实验已读”；Batch A `QUALITY-20270101-PDP-OG-METADATA-SYNC` 仍 SCHEDULED/gate=false，8 个读数全部完成或另获 K3 明确豁免后才归 host 执行｜③ W1 户外桥等新清洁窗，W1 正式 D7 需 `actual_data_end>=2027-01-05`；三品类导航只读 D7／D14 需 `>=2027-01-06`／`>=2027-01-13`，不得提前改 title／回滚｜④ daily/host：P2-5 dry-run 已提示 `ZP-OC-2612 -> ZP-OC-2701`，在写窗口由 daily/host 执行 `node scripts/rotate-copy-fingerprint.mjs --apply`；weekly 未执行｜⑤ K3：补导官方 GSC Generative AI performance／Insights 到 `GSC数据/`，下一周五才能做官方 GEO 环比；普通 SERP／AI 回答不冒充｜⑥ 本周只读结论：`TASK-20261225-WEEKLY-FIXED-SET-AND-GEO-GSC`、`TASK-20270101-CERT-ZH-TSV-META-SINGLE-VAR`、`TASK-20270101-CERT-EN-4DAY-PROOF-TITLE` 仍 SCHEDULED/gate=false；本车 0 个新 CTR/title 提案、0 新卡、0 审批变更。
数据来源: DSH 触发／总线以 `run-context-ZP-weekly-meta.json`（2027-01-02 13:28:50）、`lane-status.json/.md`（13:29）与本轮 `lane-bus start/finish` 为准；周复盘请求日 2027-01-02，对应延迟投递的 2027-01-01 19:23 周五 occurrence（lane-status 记 DSH delivery delayed 1086 min）。GSC 官方 Search Analytics API：`docs/assets/2027-01-02/gsc-bundle-manifest.json`（status OK、请求窗 2026-12-05..2027-01-01、**actual_data_end=2026-12-31**、27 个有数据 PT 日、property/page/query×page 三档 `methods_agree=true`）；`gsc-query-page-manifest.json`（OK；3,206 行／2,433 查询／369 页／80 点击／25,873 曝光；CSV SHA-256 `0200cef2784c387f874cec9e13bebd4f7e948d4d49448bf0c2d0666dcfd9b1d2`）；`slot-audit-28d.json`／`slot-audit-digest.md`；`query-page-analysis-summary.json.fixed_set_summary`（固定成员 zh126／en213／ja12）；`priority-action-queue.json`（351 项、ANALYSIS_ONLY_NOT_EXECUTION_APPROVAL）；对照为 `docs/assets/2026-12-31/`（actual_data_end=2026-12-29）。执行健康来自 `strategy-feedback.py --period weekly|monthly --date 2027-01-02` 的两份 `periodic-review-*.json/.md`。队列门禁与近期待办来自 `strategy-task-queue.json` 与 12-30 增补 §7／§7.9。GEO 检查来自 `GSC数据/` 文件清点：最新 2026-12-06，无 Generative／AI performance／Insights 官方导出；`PERPLEXITY_API_KEY_PRESENT=false`，无受支持探针，不用 WebSearch／SERP 冒充 GEO。经营终态仍为 `UNKNOWN`：无新的合格询盘、人工报价、确认订单或线下收款一手台账。

BUS: started=2027-01-02 13:28:50；finished=13:34:30 verdict=OK；finish record run_id `ZP-weekly-meta-20270102T133430-20372`；锁归属并发事实见文末 Post-finish。

---

## 0. 一句话结论与 VERDICT 边界

1. **这是延迟周轮，不是 2027-01-01 准时自然轮。** DSH schedule 的 2027-01-01 19:23 occurrence 被延迟到 2027-01-02 13:28 左右投递；本报告按实际运行日 2027-01-02 命名，并明确保留应触发日 2027-01-01。Windows `\ZP-*` 仍 Disabled；未手工触发、未改排程。
2. **本轮自身工作完整，故 VERDICT=OK，仅表示车道交付与数据契约完成。** GSC 四步链、三档 bundle、周／月反馈、固定集／词页 map、分析队列、报告、清单均已落盘；无 402／余额错误、无未解决脚本失败、无 src 写入、无 git 写操作。OK 不表示全队交通灯全绿（lane-status 仍为 ATTENTION），也不表示 GEO 有可比增量或经营有增长。
3. **GSC 28d 三层分开：** property 502 点击／42,230 曝光／CTR 1.1887%／位次 20.3347；page 508／47,857／1.0615%／21.7783；query×page 80／25,873／0.3092%／32.5041。三层不可互算覆盖率。
4. **固定集 T1 合计 31→33：** zh-hk 20→20、en 9→11、ja 2→2。英文新增两个 T1 词 `a4 flyer`、`best paper for book printing wholesaler` 仅 2／5 曝光且 0 点击，总数还伴随 3 个可见行退出；这是低样本边界变动，不能写成改版成果、SCALE 或 title 修改许可。
5. **实际主行严格保留：** `食品包裝印刷` 主行 food-boxes PDP 218 曝光 @13.84，但保护 Blog 157 曝光 @7.44；`china catalog printing` 实际主行仍是 supplier Blog 65 曝光 @14.95，PDP 26 曝光 @14.54，不能把 PDP 14.54 写成主行；`月曆印刷` 实际主行是 custom-calendars PDP 351 曝光 @23.64，category 244 曝光 @39.52。
6. **CTR／title 提案 = 0。** 12 个 CTR 队列项均为分析候选；缺少同国家／设备 SERP 的 Google 实际 title link、snippet、搜索功能、TOP10 页型与截图，且多页处于实验／保护窗或真值未闭环。按约束宁缺毋造；未改任何 title/meta/H1，未改审批。
7. **GEO = `NO_COMPARABLE_GEO_BASELINE`。** `GSC数据/` 无官方 Generative AI performance／Insights 导出；只有 2026-12-06 的旧普通 Performance xlsx，且未用于本轮 KPI。没有受支持探针（PERPLEXITY_API_KEY 不存在）。
8. **首周五追加月度档：** weekly 脚本 runs=17，monthly 脚本 runs=61；两者 attention 均为 weekly 与 k3 当时的 MISSING，new_tasks=0、learning=0。月度资源档见 §7：先投 host/k3 的门禁与 D7 读数，不投未获批 title／模块。

---

## 1. 触发、总线、锁与执行健康

- 开工第一动作：`scripts\lane-bus.cmd start --lane ZP-weekly-meta`，exit 0；`preflight_exit=0`、`status=OK`；`same_day_bus_rows=[]`、`duplicate_idempotency_key=false`；`stale_lock_recovery.status=NO_LOCK`。本轮正常取得 `lane.lock`。
- `run-context.previous_run` 为 2026-12-25 weekly 的 host recovery FAILED（历史 approval 死锁、无 finish）；该历史只读保留，不重跑、不 approve、不把历史故障算作本轮错误。`retry_queue` 仅该历史恢复条；`suppressed_retry_queue=[]`；`coordination.ready_tasks=[]`。
- 固定 Python：PATH 上的裸 `python` 是失效 uv trampoline，首个命令报 `entity not found (os error 2)` exit 1；随后全部改用合同指定的 `C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe`（Python 3.12.10），正式步骤均 exit 0。未改解释器、环境或模型配置。
- `periodic-review-weekly-2027-01-02`：窗口 2026-12-27..2027-01-02，runs=17，verdicts `{BLOCKED:2, FAILED:1, PARTIAL:9, NO_OP:5}`；attention=2（weekly 2027-01-01 MISSING、k3 2027-01-02 MISSING）；new_tasks=0（未带 `--write-queue`）、learning_candidates=0、scale_allowed=[]。
- `periodic-review-monthly-2027-01-02`：窗口 2026-12-04..2027-01-02，runs=61，verdicts `{PARTIAL:40, BLOCKED:7, FAILED:5, NO_OP:9}`；same attention=2；new_tasks=0、learning=0。脚本没改 `.hermes/logs/strategy-task-queue.json` 的任务状态；本轮也未手改任何队列／审批／learning ledger。
- 本轮开始时尚无 2027-01-01 的 daily／k3 正式报告；sibling lanes 在 run-context 里为 PENDING／MISSING。lane-status 的 weekly／k3 MISSING、weekly delivery 迟到 1086 min 是真实触发事实，不能写“准时”。本轮 finish 后由总线再写本轮终态。

---

## 2. GSC 数据供给、窗口与复算

| 步骤 | 命令 | 最终结果 |
|---|---|---|
| 1 | `python scripts/gsc-query-page-daily.py --date 2027-01-02 --days 28` | exit 0；fetch OK；3,206 行／80 点击／25,873 曝光；slot audit OK；GA4 organic landing rows=204；manifest OK |
| 2 | `python scripts/gsc-three-dimension-bundle.py --date 2027-01-02 --days 28` | exit 0；property/page/query×page 三档 OK；`methods_agree=true`；actual_data_end=2026-12-31 |
| 3 | `python scripts/strategy-feedback.py --period weekly --date 2027-01-02 --repo F:\zprintpro-nextjs` | exit 0；runs=17；attention=2；new_tasks=0；learning=0 |
| 4 | `python scripts/strategy-feedback.py --period monthly --date 2027-01-02 --repo F:\zprintpro-nextjs` | exit 0；runs=61；attention=2；new_tasks=0；learning=0（首周五追加） |
| 5 | `python scripts/money-keyword-page-map.py --current 2027-01-02 --previous 2026-12-31` | 首次短日期 `12-31` 被解析成 2027-12-31 而 FileNotFound；改用完整日期后 exit 0；固定集与 mapping 落盘 |
| 6 | `python scripts/build-priority-action-queue.py --date 2027-01-02 --previous 2026-12-31` | exit 0；status PASS；351 项；CSV SHA 与 manifest 一致 |

- 请求窗 `2026-12-05..2027-01-01`（28d），**actual_data_end=2026-12-31**，effective `2026-12-05..2026-12-31`（27 个有数据 PT 日）；`actual_data_end_source=gsc-bundle-manifest.json:dimensions.property.actual_data_end`。
- query×page CSV SHA-256 `0200cef2784c387f874cec9e13bebd4f7e948d4d49448bf0c2d0666dcfd9b1d2`；与同日 query×page manifest、bundle manifest、priority queue `source_csv_sha256` 一致。
- 双方法：同日 manifest `method_a` 逐行加权与 `method_b` 先聚合再求和，property／page／query×page 全部 `methods_agree=true`；固定集与映射由同一 bundle 生成。没有用旧日期文件、旧 xlsx 或动态映射行数冒充当日读数。
- 上游异常均已恢复并留痕：裸 python 失败、跨年短日期解析失败；最终正式数据命令均 exit 0。没有 402／Insufficient Balance／QUOTA 事件。
- `coverage_status=COVERAGE_NOT_COMPARABLE`；property／page／query×page 不互算覆盖率；`en` 是语言站，不是美国国家切片。本次没有国家×设备拆分，因此不提出“同国家／设备 SERP 已完成”的伪声明。

---

## 3. SEO KPI：三层与固定集

### 3.1 property／page／query×page（不混算）

| 层 | 行数 | 点击 | 曝光 | CTR | 曝光加权位次 |
|---|---:|---:|---:|---:|---:|
| property（date）28d | 27 个有数据日 | 502 | 42,230 | 1.1887% | 20.3347 |
| page 28d | 592 | 508 | 47,857 | 1.0615% | 21.7783 |
| query×page 28d | 3,206／2,433 queries／369 pages | 80 | 25,873 | 0.3092% | 32.5041 |

相邻 28d 滚动窗描述（12-31 档 actual_data_end=2026-12-29 → 本轮 2026-12-31）：property 509→502 点击、42,091→42,230 曝光、位次 20.4564→20.3347；page 515→508、47,480→47,857、21.6666→21.7783；query×page 77→80、25,266→25,873、32.5493→32.5041。点击在不同层出现相反方向不矛盾（三套可见集合不同），**不能相加、相减或解释为单页改版因果**。

### 3.2 固定集 `fixed_set_summary`（唯一 T1 口径）

固定成员 zh-hk 126／en 213／ja 12 不变；缺行保留为 `NO_VISIBLE_QUERY_ROW_NOT_ZERO` 并计入 `no_row`，不踢出分母。以下数字均实读本轮 `query-page-analysis-summary.json.fixed_set_summary`。

| 固定集 | observed／no_row | T1≤10 | T2 11–20 | T3 21–50 | T4>50 | 点击 | 曝光 | CTR | 跨页加权位次 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| zh-hk 126 | 122／4 | **20** | 21 | 64 | 17 | 14 | 12,967 | 0.1080% | 36.7035 |
| en 213 | 99／114 | **11** | 31 | 51 | 6 | 3 | 1,896 | 0.1582% | 25.4896 |
| ja 12 | 12／0 | **2** | 2 | 4 | 4 | 0 | 474 | 0% | 47.2021 |

- T1 合计 **31→33**（12-31 对照：zh 20／en 9／ja 2）。T1 变动全部在英文：`a4 flyer` 14.67→10.0（2 曝光、0 点击）、`best paper for book printing wholesaler` 19.56→7.2（5 曝光、0 点击）从 T2 进 T1。
- 同时 en observed 102→99、no_row 111→114；`double sided flyer`、`how to import paper bags`、`sizes of paper bags` 各仅 1–3 曝光退出可见行。因此 T1 +2 不能被解释为稳定的整体进步或改版效果。
- 其他 band 变化：zh `易拉架size` T3→T2（24→21 曝光，20.4996→16.0）；`櫥窗貼紙印刷` T3→T4（12→10 曝光，48.83→50.3）；`a1 poster print` T4→T3（9→3 曝光）；`打印label紙` T3→NO_ROW（1→0 曝光）。en `laminated stitched menus` T3→T2（27→16 曝光，44.22→14.0，0 点击）、`double sided flyers` T4→T3（11→8 曝光）、`paper bag sizes` T3→T2（2→1 曝光）。全部小样本，只作描述。
- 固定集点击合计 14／3／0（与上档相同），曝光 12,867→12,967、1,948→1,896、460→474。`NO_ROW` 不是零需求，T1 是业务近似，不是询盘或订单。

---

## 4. 词页关系与保护（实际主行、目标、跨页位次分开）

队列仍为 `ANALYSIS_ONLY_NOT_EXECUTION_APPROVAL`；下表的 `observed_main_page`、`main_position` 和 `main_impressions` 属于实际主行，`cross_page_position` 是跨页查询加权位次，不是任何单页位次。

| locale／query | 实际主行（观测） | 主行曝光／位次 | 目标／其他行 | 词总曝光／跨页位次 | 保护与判断 |
|---|---|---|---:|---:|---|
| zh-hk `食品包裝印刷` | `/zh-hk/product/food-boxes/` | 218／13.84 | Blog `food-packaging-printing-guide` 157／7.44；队列 target 为 food-boxes PDP | 455／22.9319 | PDP 为最大曝光主行，但 Blog 高位资产必须保护；自然报价桥与 PDP 整页工程分开，不能因“PDP 优先”删／改 Blog。 |
| zh-hk `月曆印刷` | `/zh-hk/product/custom-calendars/` | 351／23.64 | queue `target_url` 仍 `/zh-hk/category/calendars/`，category 自身 244／39.52 | 856／35.6397 | 12-30 增补 §1.2 已定 PDP 为目标主承接；保留 queue 事实但不把 category 位次写给 PDP，也不把 23.64 写成目标位次。D4 卡 gate=false。 |
| en `china catalog printing` | `/en/blog/catalog-printing-china-supplier-guide/` | 65／14.95 | 目标 PDP `/en/product/catalog-printing/` 26／14.54 | 91／14.8329 | 实际主行仍是 Blog；PDP 位次数值更好但曝光较小，不能据此改写主行。catalog 卡已 `HOLD_NO_MODULE_REPLICATION`，不复制模块。 |
| en `doujinshi printing` | `/en/product/doujinshi-printing/` | 69／12.28 | `/en/category/japan-doujin/` 14／33.29 | 83／15.8239 | 单 PDP 主承接；等 Batch A 完成并验收后至少约 48h，再由 host 执行已批准逐字稿；weekly 不抢跑。 |
| ja `教材 テキスト印刷` | `/ja/product/textbooks/` | 79／51.73 | 同路径为目标 | 92／55.0393 | 深位整页工程，不是标题小修；既有 01-05 数据门与保护不变。 |
| zh-hk `戶外貼紙` | `/zh-hk/product/removable-stickers/` | 223／31.07 | 队列 target 同 removable PDP；跨页远差 | 673／40.8069 | 仍是主行保护＋桥接观察；W1 户外桥 gate=false、新清洁窗未满。 |

- 本轮发生 7 个 `observed_main_page` 观测切换，其中 3 个是小样本／缺行变化，不能写成路由迁移；其余有曝光的主行切换另含低样本项：`印月曆` 从 PDP 切到 `/zh-hk/blog/2027-monthly-calendar-printing-timetable/`（12 曝光，4 曝光主行 @14.0）；`防水貼紙印刷` 从 PDP 切到 `/zh-hk/blog/sticker-materials/`（7 曝光，1 曝光主行 @18.0）；`騎馬釘印刷` 从一篇 Blog 切到另一篇 `/zh-hk/blog/zine-small-batch-booklet-printing-guide/`（225 曝光，58 曝光主行 @17.53），但跨页位次 49.5082→49.9252 反而略差，不能把局部主行切换写成整体改善。
- 队列动作变化：CTR 12→12（成员有进出）、DEPTH 115→111、OBSERVE 187→191、BRIDGE 18→18、HOLD 19→19；权威字段始终 `ANALYSIS_ONLY_NOT_EXECUTION_APPROVAL`。滚动窗重分类不等于执行批准。

---

## 5. 本周 CTR／title 提案与 12-30 标题门

- **本轮提案数：0（合法上限内）。** 12 个 CTR 项包括 en `adhesive posters`（76 曝光、0 点击、主行 10.34）、zh `包裝食品 裡印`（91 曝光、0 点击、主行 2.42）、zh `食品印刷`（206 曝光、1 点击、主行 16.88）、zh `膠片餐牌`（65 曝光、0 点击、主行 8.96）等；这些只是 `priority-action-queue` 的分析标签，不是 title 批准。
- 不提案的硬原因：① 本轮没有同国家、同设备、同语言、同日期／登录／个性化条件下的实际 Google SERP title link、snippet、品牌展示、搜索功能、TOP10 页型、首屏 URL 顺序与截图；② 多个候选处于尚未结束的 D7／D14／D28 或保护窗，或同 URL 存在未清的正文／FAQ／meta／真值变量；③ 高位零点击可能是小样本、意图错位、搜索功能吸收或摘要／页型问题，不能直接归因于 title；④ `CTR`、`FILL`、`next_retest`、`eligible_after` 均不是批准。宁缺毋造，且未写任何新提案卡。
- 本周仍受门禁约束的 weekly 自有卡（只读核对，状态未改）：
  - `TASK-20261225-WEEKLY-FIXED-SET-AND-GEO-GSC`：SCHEDULED、gate=false（固定集＋GEO 治理卡，非新 title 授权）。
  - `TASK-20270101-CERT-ZH-TSV-META-SINGLE-VAR`：SCHEDULED、gate=false；仍待证书 D7 读数、同 URL FAQ 与 meta 串行／明确 coupled 裁决、K3 最终字符串与生成器门。
  - `TASK-20270101-CERT-EN-4DAY-PROOF-TITLE`：SCHEDULED、gate=false；仍待 `EXP-1223-CERT-PDP-EN` D7 读数、同 URL meta/FAQ 隔离、K3 最终 title 字符串、title-equiv 50–57（58 硬拦）与生成器门。
- 任何未来 title 提案仍须：同国家／设备 SERP 证据、单 URL 单查询簇、逐字旧新稿、K3 授权、20 个 HOLD＋21 个实验级保护项＋低样本保护注册、清洁 PT 窗、源 CSV＋生成器、50–57 半当量、线上验收与 D7／D14／D28。当前不满足，故不执行、不改审批、不改 src。
- 不因 `DIRECTION_IMPROVING` 或高位零点击批量重写 PDP title；12-31 calendar D7 的 `DIRECTION_IMPROVING` 仍 `scale_allowed=false`，只作既有读数，不能外推成新实验许可。

---

## 6. GEO、GSC 导出与 P2-5

- GEO 官方优先：`GSC数据/` 最新文件均为 2026-12-06 的普通 `Performance-on-Search` xlsx（28 天／7 天／24 小时、日／关键词；无 Generative／AI performance／Insights 文件名与内容）。本轮记 **`NO_COMPARABLE_GEO_BASELINE`**；无官方窗口、无官方 hash 可记，因为没有可比官方档。不会把普通 WebSearch、普通 SERP、GSC 点击或没有原文的 AI 答案冒充 GEO 基线。
- 本轮没有固定 12 问的受支持探针：`PERPLEXITY_API_KEY_PRESENT=false`；不调用登录墙、不重复撞不可用引擎。下一轮若 K3 从 GSC UI 导出官方 Generative AI performance／Insights，再记录窗口、hash、clicks／impressions／CTR 与 Pages／Countries／Dates／Devices（Insights 的 query groups／impression share 另列，不与逐词排名混算）。
- P2-5：`node scripts/rotate-copy-fingerprint.mjs`（不加 `--apply`）exit 0，输出 `ZP-OC-2612 -> ZP-OC-2701 (dry-run)`；本轮 **未 apply**，交 daily/host 在写窗口处理。该提示不是排名或询盘成果。
- 普通 GSC API 28d 是本轮唯一的 SEO KPI 来源；2026-12-06 的 xlsx 只作陈旧清点，不与 API 混用。无新增 GA4 转化、008、订单或 ROI 真值，经营结果 `UNKNOWN`。

---

## 7. 首周五追加：2027-01 月度资源档

> 口径：本节是资源优先级建议，不是新任务卡、不是 READY、不是 src 授权，也不改任何审批。monthly 脚本 2027-01-02 结果：窗口 2026-12-04..2027-01-02，61 runs（PARTIAL 40／BLOCKED 7／FAILED 5／NO_OP 9），attention=2（采样时 weekly／k3 MISSING），new_tasks=0、learning=0。脚本不替经营者分配人力；以下按当前队列实际门禁排序。

| 资源档 | 承接收口 | 1 月先投什么 | 触发／停止条件 |
|---|---|---|---|
| **P0 门禁与读数** | host＋`ZP-k3-review` | 先逐个只读剩余 8 个 D7 实验；本轮 `actual_data_end=2026-12-31` 已满足其数据门 `>=2026-12-30`，但必须由 k3 真实产出 8 个结果后才算读数完成 | 不抢跑；不把“数据已到”写成已读；batch A 未完成／未获豁免前一页不写。 |
| **P0 保护窗** | host＋k3／daily | W1 D7 须 `actual_data_end>=2027-01-05`；导航 D7／D14 须 `>=2027-01-06`／`>=2027-01-13`；导航只读、不得提前改 title 或回滚 | 未满窗只 HOLD／观察；不追加变量。 |
| **P1 已批准队列** | host-manual-session（按卡） | Batch A `QUALITY-20270101-PDP-OG-METADATA-SYNC` 在 8 个读数齐后由 host 独立批次；Batch B 等 A `DONE_DEPLOYED`＋≥12 PDP 验收后 ≥48h；W1 户外桥等新窗；D4（01-04）／GSM guide（01-02）等各自 gate 到期后才可 | 均仍 SCHEDULED；除 doujin B 的 gate=true 但受依赖与 ≥48h 顺序门约束外，其余 gate=false；gate=false 的容量不投 src，不用“周排期”替代批准。 |
| **P2 分析与提案** | `ZP-weekly-meta` + K3 数据 | 继续每周固定集、GEO 官方导出、词页实际主行核对；只有同国家／设备 SERP 证据完整才发最多 1 个单 URL 单变量 CTR／title 提案 | 本周 0 提案；不批量重写 PDP title，不改 canonical／301，不删 Blog。 |
| **P3 维护** | daily／host | P2-5 指纹轮换已 dry-run 提示 `ZP-OC-2701`，在干净写窗口 `--apply`；纯 docs 归 host 收口 | weekly 不执行 apply；不触发不必要 CF build；所有 `src` 仍须已批准卡。 |

- **1 月不投什么：** 没有 READY 卡的日更不投新 `src`；不把 CATALOG 的 `HOLD_NO_MODULE_REPLICATION` 扩展成 adhesive／exercise-books 自动复制；不对证书／月曆／D4／W1 户外桥补写未批准文案；不因 `FILL`／`CTR`／`next_retest`／`eligible_after` 开跑。
- **容量结论：** 2027-01 前半月的主要瓶颈是门禁读数与清洁窗，不是“缺新标题”或“缺新文章”。可安全并行的是 host/k3 的只读读数与保护验证；任何 net-new 内容容量都应等对应 gate=true＋READY＋逐字稿＋清洁窗，否则维持合法 NO_OP／HOLD。

---

## 8. 交付、边界与收尾

- 本轮 `git status --porcelain -- src/` 为空（只读检查 exit 0）；未改 `src/`、`public/`、title／meta／H1／价格／MOQ／交期／canonical／301／sitemap；未改任何任务状态、审批状态或 learning ledger；未启用 Windows 任务、未新建或修改 schedule。
- 本轮没有执行任何 `git add`／`git commit`／`git push`／`safe-push.mjs`，未申请 `danger-full-access`；未向生产发测试 POST／邮件；未绕 Cloudflare；未把 CTA、点击、曝光写成询盘、订单或营收。
- 交付清单 `.hermes/logs/deliverables-ZP-weekly-meta-2027-01-02.json` 列本轮 24 个精确相对路径，与本报告 DELIVERED 同集合；`PRODUCTION_DEPLOY: PENDING_HOST_FINALIZE`。由 host 非沙箱 finalizer 统一精确提交；纯报告／docs 本地攒批，不触发 CF 构建。
- 本轮报告输出后仍按防死锁铁律执行 `scripts\lane-bus.cmd finish --lane ZP-weekly-meta` 释锁；完成 finish 即完成车道工作。没有伪造 bus、GEO、询盘、订单、金额或营收。

---

## Post-finish

- `scripts\lane-bus.cmd finish --lane ZP-weekly-meta` 已真实执行，**exit 0**；`action=finish`、`day=2027-01-02`、`verdict=OK`、`state=completed`、`report_auto_generated=false`、`key_consumed=true`、`guard.ok=true`。总线终态 record：`run_id=ZP-weekly-meta-20270102T133430-20372`、`fired_at=2027-01-02 13:29:15`、`ended_at=2027-01-02 13:34:30`、`idempotency_key=28252a235c64f0f1`、`report=.hermes/logs/2027-01-02-ZP-weekly-meta.md`、`files=24`（与本报告 DELIVERED 与清单同集合）、`deliverables_manifest=.hermes/logs/deliverables-ZP-weekly-meta-2027-01-02.json`、`manifest_error=""`、`pushed=false`、`host_finalize=PENDING_HOST_FINALIZE`。
- **并发锁事实（如实登记，不冒充本车已释锁）**：finish 的 `release_exit=0`，但 `release_tail=["[preflight] 锁属于 ZP-k3-review, 本 lane 不释放"]`。只读实查 `.hermes/locks/lane.lock`：`lane=ZP-k3-review`、`pid=20944`、`acquired_at=2027-01-02 13:28:50`、`host=JEROME`；而本车 start 的 run-context 记录 lock 为 `pid=21216`、`acquired_ts=1798867755.7121315`。多条延迟 DSH 车道在本轮同一时段同时开工，出现锁归属并发／覆盖；本车 finish 只对自己的记录收尾，**没有删除、修改或强夺 k3 的锁**，也不把 `release_exit=0` 写成“本车成功释放了自己的锁”。k3 当前锁的最终释放由其自身 finish 负责；若 watchdog/host 需处置，应以 lane-runs、当前锁文件和 DSH delivery 事实为据，不得杀会话或伪造释锁。
- 本轮全程未执行 `git add`／`git commit`／`git push`／`safe-push.mjs`，未申请 `danger-full-access`；交付为纯报告／docs，等待 host 非沙箱 `scripts/host-lane-finalize.py --lane ZP-weekly-meta --date 2027-01-02` 统一精确提交。`PRODUCTION_DEPLOY: PENDING_HOST_FINALIZE`。
