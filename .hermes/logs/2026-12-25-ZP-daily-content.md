# 2026-12-25 ZP-daily-content 日报（GSC 证据更新＋至多一张已批准交易页小批）

VERDICT: NO_OP
CONSUMED: run-context-ZP-daily-content.json @ 2026-12-25 18:17:04 | lane-status.json @ 2026-12-25 18:10 | strategy-task-queue.json @ 2026-12-25 10:05 | docs/assets/2026-12-25/priority-action-queue.json @ 18:18:04 | 两张战略复盘文档（12-20、12-24 全文／最新补记）
DELIVERED: .hermes/logs/2026-12-25-gsc-recount.json, .hermes/logs/2026-12-25-money-word-layers.json, .hermes/logs/flywheel-learning-ledger.json（data_supply + update_log round-2026-12-25-daily）, docs/assets/2026-12-25/（当日重拉的 GSC 三维 bundle、query×page manifest/slot audit、固定词集映射、summary、priority-action-queue）, .hermes/logs/2026-12-25-ZP-daily-content.md（零 src 改动、零 push）
NEXT: 等 host/K3 在冻结解除并满足各卡 eligible_after（多数 2026-12-30、硬门卡更晚）后逐卡放行；下一自然轮按新鲜 GSC 与合格卡决定，当前合法 NO_OP，不自批 SCHEDULED／WAITING_K3。
BUS: started=18:17 finished=18:19 verdict=NO_OP

`production_deploy: NONE` — 零 `src/` 改动、零 commit/push、未部署 Cloudflare。
`online_verify: NONE（本轮无新上线变量）` — 仅做 GSC 数据供给与本地 artifact 双方法复算；未把 CTA 可到达、点击、曝光或 GSC 数据写成询盘、订单或收款。

## 1. 总线、锁、幂等与合法边界

- 开工第一命令 `scripts\lane-bus.cmd start --lane ZP-daily-content`：`preflight_exit=0`、`status=OK`、trigger_layer=`DSH`，run_id `ZP-daily-content-20261225T181703-4604`，idempotency_key `689f573ab2206363`，`duplicate_idempotency_key=false`，`same_day_bus_rows=[]`，NO_LOCK（未抢到孤儿锁，本轮正常取得 `lane.lock`）。checkpoint `started` → `data_supplied`（bundle 2026-12-25 / requested 2026-11-27..2026-12-24 / actual_data_end=2026-12-23 / qxp rows=3113 / sha 9048148d）→ `task_selected`（NO_OP）。
- 上一自然轮 12-24 `verdict=NO_OP`、`state=completed`、`key_consumed=true`、零 src/零 push；本轮不重做上轮已交付，只消费其可作为基线的冻结证据与队列状态。`retry_queue=[]`；`suppressed_retry_queue` 是已由后续真实终态闭合的历史项，不派发。兄弟车道 12-25 k3-review 的 `PARTIAL` 是其合法报告态，不影响本轮 preflight；weekly 在 19:23 开始、18:17 时 PENDING 属未到点。
- 契约 §十 两张 host 预执行 bounded 非 src 工具真值卡：`K3-20261225-01-STATUS-MD-DSH-TRIGGER-TRUTH`、`K3-20261225-02-VERIFIER-ZSTD-RUNTIME-DISCOVERY`，均 **ALREADY_DONE（host 12:33–12:38）**，证据 = 契约 §十 + git commit `13be1e56`（12-25 12:39:27 +0800，`scripts/lane-status.mjs` markdown header/table 与 `scripts/verify-k32-natural-run.mjs` DSH bundled Node 发现）。只读确认 `.hermes/logs/lane-status.md` 的头部/表头已写 DSH schedule 为唯一真触发层、Windows `DISABLED_BY_DESIGN`；不重跑、不再改这两个工具、不改 queue/schedule。
- 写边界：`git status --porcelain -- src/` 与 `git diff --stat -- src/` 均为空。没有硬写、没有新增/改写任何 title/meta/H1/内链/结构/价格/MOQ/交期变量；本轮不碰 pay/cart/Airwallex、不启用 Windows `\ZP-*`、不改 DSH 配置或定时任务、不向生产发测试 POST。

## 2. 当日 GSC 供给（先四步链，再读结果）

1. `python scripts/gsc-three-dimension-bundle.py --date 2026-12-25 --days 28`：EXIT 0；bundle `status=OK`，generated `2026-12-25T18:17:48+08:00`；property/page/query×page 三维 `methods_agree=true`。
2. `python scripts/gsc-query-page-daily.py --date 2026-12-25 --days 28`：EXIT 0（fetch OK、freshest 3113 rows、slot audit OK）；generated `2026-12-25T18:17:56+08:00`，`gsc-query-page-manifest.json status=OK`。
3. `python scripts/money-keyword-page-map.py --current 12-25 --previous 12-24`：EXIT 0；generated `2026-12-25T18:18:01+08:00`；自检口径 16/16 PASS，输出固定 zh126／en213／ja12 与动态 map、summary。
4. `python scripts/build-priority-action-queue.py --date 2026-12-25 --previous 12-24`：EXIT 0，`PASS`；generated `2026-12-25T18:18:04+08:00`。

**窗口／SHA 核验**：请求窗口 `2026-11-27..2026-12-24`（28d）；同日 bundle `actual_data_end=2026-12-23`（GSC 发布滞后，请求截止日不冒充实际数据日），effective `2026-11-27..2026-12-23`（27 个有数据日），`window_note=ACTUAL_DATA_ENDS_BEFORE_REQUESTED_END`。query×page CSV `sha256=9048148d128546c866f6b3828ba36ee19449f6fda14196e24918cef0e73b53ff`，同时等于 bundle query_page SHA、当日 query×page manifest `csv_sha256`、priority-action-queue `source_csv_sha256`（三方一致）。queue `actual_data_end=2026-12-23` 与 bundle 一致；`requested_end_date=2026-12-24` 单列。`coverage_status=COVERAGE_NOT_COMPARABLE`：property（date 维）、page、query×page 是不同集合，互不算覆盖率；无 country×page，en 是语言站不是美国国家过滤。

### 2.1 双方法复算（artifact，不是线上页面验收）

方法 A = 同日 manifest 的 `method_a` 与 `method_b`；方法 B = 本会话独立读取 CSV、按 `CTR=Σclicks/Σimpressions`、`位次=Σ(position×impressions)/Σimpressions` 重算（不是行平均），详见 `2026-12-25-gsc-recount.json`。全三维 `all_methods_agree=true`，独立复算与 manifest 一致。**对 12-24 档为上轮→本轮滚动窗描述，不是同窗因果或经营判断**：

| 维度 | 12-24 档 → 12-25 档（独立复算） | 行／键数 | 方法一致 |
|---|---|---|---:|---:|
| property(date) 28d | 547 → 537 clicks；40,964 → 41,431 imps；1.3353% → 1.2961% CTR；20.0520 → 20.1490 加权位次 | 27 日 | A==B==独立 |
| page 28d | 553 → 543 clicks；45,971 → 46,494 imps；1.2029% → 1.1679% CTR；21.0709 → 21.1799 位次 | 602 行 | A==B==独立 |
| query×page 28d | 84 → 81 clicks；23,377 → 23,759 imps；0.3593% → 0.3409% CTR；31.8195 → 31.9764 位次 | 3,113 行／2,335 distinct queries／364 pages（上轮 3,065／2,298／364） | A==B==独立 |

- property 最近 7 个有数据日（以 12-23 截止）独立汇总：120 clicks／11,628 imps／1.0320%／21.1016；最后单日 **12-23：11／1,661／0.6623%／20.9600**。它们只用于风险描述，不与 28d 或 query×page 子集混算。
- slot audit：`BLOG_SWALLOWS 13 / INTENDED_HOLDS 18 / SPLIT 5 / INTENDED_ABSENT 6 / NO_DATA 10`；是分流诊断，不是删页/noindex/301 清单。INTENDED_HOLDS 不重写。
- **旧 UI xlsx 未用于本轮结论**；主证据仅当日 API bundle＋query×page CSV＋slot audit。未拼接独立 query/page 表，未用不同窗口造新结论。GEO 官方生成式报告无新一手档，不拿普通 SERP 冒充（`NO_COMPARABLE_GEO_BASELINE`）。

## 3. 带钱词固定词集（只读 `query-page-analysis-summary.json.fixed_set_summary`）

固定成员 zh-hk 126／en 213／ja 12 不变；缺行保留 `NO_VISIBLE_QUERY_ROW_NOT_ZERO` 计 no_row，不踢出分母。动态 `*-money-keyword-page-map.csv` 行数随入池规则变化，**不拿来跨窗讲 T1 增量**。

| 固定集 | T1≤10 | T2 11–20 | T3 21–50 | T4>50 | observed／no_row | clicks | imps | CTR | 跨页曝光加权位次 |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|
| zh-hk 126：上轮 → 本轮 | 20→**19** | 20→21 | 66→65 | 19→19 | 125→124／1→2 | 15→15 | 12,208→12,320 | 0.1229%→0.1218% | 35.5462→35.8024 |
| en 213：上轮 → 本轮 | 11→**11** | 33→32 | 53→55 | 9→9 | 106→107／107→106 | 3→3 | 2,057→2,049 | 0.1458%→0.1464% | 26.0266→25.8959 |
| ja 12：上轮 → 本轮 | 3→**2** | 1→2 | 4→4 | 4→4 | 12→12／0→0 | 0→0 | 401→408 | 0%→0% | 44.3679→44.2475 |

- en 固定集 43 个 `mm` 规格合成词 observed rows=0，`NO_VISIBLE_QUERY_ROW_NOT_ZERO`，只单列、不进 SEO 效果归因。支付导航词同样不进 SEO 归因、不据此建页或改 title。
- 固定 T1 的相邻 28d 滚动窗发生边界换位，**不能据此写某页变差/改版失效，也不得当成扩量授权**。两个 T1 变动的逐词双位次（跨页位次是 query 级；主行位次只属 observed_main_page，不等于 target_url 自身位次）：

| 词（locale） | 本轮跨页位次／上轮 | 本轮主行位次／上轮 | observed_main_page | target_url | 曝光 | 点击 | 本轮 action／门 |
|---|---:|---:|---|---|---:|---:|---|
| 包裝食品 裡印（zh-hk） | 10.1769（上轮 9.7876，跌出 T1 边界） | 3.48（上轮 3.62，主行仍首页） | `/zh-hk/product/food-boxes/` | `/zh-hk/product/food-boxes/` | 103（上轮 102） | 0 | CTR；eligible_after 2026-12-30、next_retest 2026-12-30；冻结不改 |
| 環境配慮素材 紙袋（ja） | 10.43（上轮 9.57，跌出 T1 边界） | 10.43（上轮 9.57） | `/ja/product/eco-paper-bags/` | `/ja/product/eco-paper-bags/` | 23（上轮 21） | 0 | CTR；eligible_after 2026-12-30、next_retest 2026-12-27；低展示只观察 |

### 3.1 带钱词互斥分层（同一方法在 12-24 档复算已知总数一致，本轮同法）

`query → 最大曝光单页 → imps≥10 → G1 pos≤10.5／G2 (10.5,16]／G3 (16,30]／G4 >30`；Method B Counter 与分桶计数一致：`57+34+84+136=311=kept_queries`，与上轮 307 比仅滚动窗描述。

| 带 | queries（上轮→本轮） | clicks | impressions | 零点击词 |
|---|---:|---:|---:|---:|
| G1 | 55→57 | 40 | 1,914 | 45 |
| G2 | 39→34 | 0 | 1,120 | 34 |
| G3 | 79→84 | 0 | 3,261 | 84 |
| G4 | 134→136 | 2 | 5,660 | 134 |

## 4. 交易页候选与“为什么本轮不改”

`priority-action-queue.json` 共 351 items，`authority=ANALYSIS_ONLY_NOT_EXECUTION_APPROVAL`，`counts={HOLD:20, BRIDGE:20, CTR:14, DEPTH:115, OBSERVE:182}`（上轮 HOLD23／BRIDGE18／CTR14／DEPTH117／OBSERVE179；分类是滚动窗描述）。以下是供 host/K3 下轮复核的**只读候选表**，不是执行许可；逐词同时保留 observed_main_page 与 target_url，不能把 main 位次错配给 target_url。全部在本轮无合格卡、冻结期内只读。

| locale／query | action | target_url | observed_main_page | 跨页位次 | 主行位次 | 曝光／点击 | eligible_after／next_retest |
|---|---|---|---:|---:|---:|---:|---|
| zh-hk／戶外貼紙 | BRIDGE | `/zh-hk/product/waterproof-stickers/` | `/zh-hk/product/waterproof-stickers/` | 40.2521 | 18.2 | 472／0 | 2026-12-30／2026-12-30 |
| zh-hk／食品包裝印刷 | BRIDGE | `/zh-hk/product/food-boxes/` | `/zh-hk/product/food-boxes/` | 18.6654 | 13.8 | 417／0 | 2026-12-30／2026-12-30 |
| zh-hk／食品印刷 | CTR | `/zh-hk/product/food-boxes/` | `/zh-hk/product/food-boxes/` | 16.2843 | 17.03 | 206／0 | 2026-12-30／2026-12-30 |
| en／china catalog printing | BRIDGE | `/en/product/catalog-printing/` | `/en/blog/catalog-printing-china-supplier-guide/` | 15.3136 | 14.17 | 101／0 | 2026-12-30／2026-12-30 |
| en／paper bag thickness guide | CTR | `/en/guide/eco-paper-bag-gsm/` | `/en/blog/eco-paper-bag-gsm/` | 14.1821 | 16.48 | 76／0 | 2026-12-30／2026-12-30 |
| en／adhesive posters | CTR | `/en/product/adhesive-posters/` | `/en/product/adhesive-posters/` | 11.8 | 11.8 | 64／0 | 2026-12-30／2026-12-30 |
| en／small batch stickers | HOLD | `/en/product/small-batch-stickers/` | `/en/product/small-batch-stickers/` | 8.8265 | 8.02 | 52／0 | null（HOLD）／2026-12-30；T1 保护 |
| zh-hk／海報印刷即日 | HOLD | `/zh-hk/product/same-day-flyers/` | `/zh-hk/product/same-day-flyers/` | 11.511 | 9.21 | 39／1 | null（HOLD）／2026-12-30；跨页跌 T1 但目标主行仍首页 |

- **字段陷阱再次拦截**：`china catalog printing` 的 target 是 catalog PDP，但观测最多曝光 URL 是 supplier Blog（主行 14.17）；`paper bag thickness guide` 的 target 已归一 `/en/guide/...` 而 observed 仍保留 GSC 原观测 `/en/blog/...`；`戶外貼紙` 跨页 40.2521 与 PDP 主行 18.2 背离。以上都不得按 target_url 误改标题或正文。
- **工具文字观察（未改工具）**：queue 的 `reason` 示例叙述仍夹带上轮旧数值（例如 `戶外貼紙` 写 39.89/18.29，而本轮结构化字段为 40.2521/18.2；`食品包裝印刷` 写 13.67，而字段 13.8），以本轮 `cross_page_position`／`main_page_position` 数值为准；留 host/k3-review 处理生成器文案漂移，不在本车道自行扩权修脚本。
- 低展示（如 ja 23 imps）只 OBSERVE／HOLD，不 SCALE；深位大词属 DEPTH，不用一次 title 改替代整页竞争力工程；所有候选在 `eligible_after=2026-12-30` 前不得改，硬门卡更晚。

## 5. 本轮为何 `NO_OP`：合格执行卡 = 0

- `.hermes/logs/strategy-task-queue.json`（12-25 10:05）共 **100 卡**；`READY=6`。其中 `status=READY` 且 `approval_gate_satisfied=true` 的只有 **1 张**：`TASK-20261226-AEO-SPEC-CTR-CALENDAR-PAPERBAG`，但 `owner_lane=ZP-blog-deepfix`、`next_check=2026-12-26`（明日硬下限），非本车道、今天也不得执行；不得写 Blog。
- 本车道 owned `READY` 3 张：`FIX-20261125-SMALLBATCH-WORDING-RESIDUAL`、`FIX-20261125-G1-DIRECT-ANSWER-BLOCKS`、`FIX-20261126-DOUJIN-SEMANTIC-FIX`。三张的 `approval_gate_satisfied` 为 null（非 true），且 `result` 前缀均为 `SKIPPED_DUE_TO_D7_FREEZE_WINDOW`；`READY` 只是 host 记账，不构成授权。**满足 `owner_lane=ZP-daily-content + status=READY + approval_gate_satisfied=true + next_check 到期 + write_scope 完整` 的卡 = 0**。
- 其余 gate=true 的 3 张 `TASK-*` 为 `DONE_DEPLOYED`（rush 表单／WA 标签／C109），禁止重做；`TASK-20261230-CERT-GENERIC-FAQ-TRUTH`、`TASK-20261230-RUSH-EN-JA-LOCALE-FAQ-I18N` 等仍 `SCHEDULED` + gate false／未到期；不放行任何 `WAITING_K3`／`SCHEDULED`。因此证据充分合法 NO_OP，不为有产出而硬写或自批。
- Blog 支援：没有发现未被现有排程卡覆盖的新增一手决策缺口，不新增选题卡、不写 Blog；已有 food-packaging／rush／calendar 等由 host/K3 门控管理。

## 6. 学习账本与验收边界

- 已回写 `.hermes/logs/flywheel-learning-ledger.json` 的 `data_supply`（status=`API_OK_2026_12_25`、latest_api、query_page_join、note_1225、updated_at）并追加 `update_log` id `round-2026-12-25-daily`；未改任何实验的 `verdict`（本车道 5 项仍 DEPLOYED、窗口内只观察），未新增 learning candidate（无新 production_deploy／online_verify 四件齐证据），不写 SCALE，不改 prompt／权限／模型／schedule。
- 交付类型核对：本次交付是 **GSC 数据与证据重算**（artifact），不是页面部署（production_deploy NONE），更不是新线上变量验收（online_verify NONE）；真实主链路仍为搜索／AI→落地页→规格与预期→WhatsApp／邮件／报价表单→合格询盘→人工报价→人工确认订单→线下收款，GSC 只证明搜索表现，CTA/点击不等于询盘或订单，本轮无任何询盘/订单宣称。
- 收尾将真实执行 `scripts\lane-bus.cmd finish --lane ZP-daily-content`；以 bus 实际输出为准（本行 BUS 为开始写报告时填，完成输出核对见交付回执）。

## 7. 数据来源

数据来源:
- `scripts/lane-bus.cmd start` / `checkpoint` 输出（2026-12-25 18:17:03–18:18:09 +08）；`run-context-ZP-daily-content.json`（18:17:04）；`.hermes/logs/lane-status.json`（18:10，verdict ATTENTION，problems=2 为历史／兄弟车道合法态）。
- `.hermes/cron-prompts/lane-results-bus-contract.md`（§〇、§〇.五、§7.2、§八、§九、§十 host 两卡 ALREADY_DONE）；`.hermes/logs/strategy-task-queue.json`（12-25 10:05，100 卡）；git commit `13be1e56` + `.hermes/logs/lane-status.md` 只读 header。
- `重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md`（全文）；`重要文件/2026-12-24-three-site-money-word-review-and-recursive-flywheel-strategy.md`（全文 900 行，含 §20.1 主链路、§20.4 双位次字段纠正、§20.6 路线图、§20.7–20.8 模型与指令在线事实）。
- 当日 18:17 重拉：`docs/assets/2026-12-25/gsc-bundle-manifest.json`（generated 18:17:48，status OK，requested 11-27..12-24，actual_data_end 12-23）、`gsc-property-28d.csv`、`gsc-page-28d.csv`、`gsc-query-page-28d.csv`（sha 9048148d…b53ff）、`gsc-query-page-manifest.json`（18:17:56，status OK，coverage COVERAGE_NOT_COMPARABLE）、`slot-audit-28d.json`、`slot-audit-digest.md`；同日 `query-page-analysis-summary.json`（fixed_set_summary）、`priority-action-queue.json`（18:18:04，analysis-only）；上轮对照只有 `docs/assets/2026-12-24/query-page-analysis-summary.json`／同目录固定映射与 manifest（用于上轮→本轮滚动描述，不是拼窗结论）。
- 本会话产物：`.hermes/logs/2026-12-25-gsc-recount.json`（独立复算＋SHA／窗口交叉核）、`.hermes/logs/2026-12-25-money-word-layers.json`（fresh qxp 分层＋fixed_set 上轮→本轮）、`.hermes/logs/flywheel-learning-ledger.json`（data_supply/update_log）。
