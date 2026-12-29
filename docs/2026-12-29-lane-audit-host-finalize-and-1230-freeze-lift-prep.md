# 2026-12-29 近 1 日车道审计、Host 收口与 12-30 冻解放行准备报告

> 生成时间：2026-12-29 20:30 +08（host 非沙箱主会话）
> 执行依据：`重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md`（最新主战略 v2，§0 授权边界、§1.2 顺序、§7.4/§8.6 隔离规则）+ K3 2026-12-27 20:16 拍板（W1＋W1m＋P0-Fm 严格等 2026-12-30 00:00 +08 冻解后由 host 执行）。
> 边界声明：本轮**真实 `src/`、`public/`、CSV 零改动**，队列卡 `status`／`approval_gate_satisfied`／`next_check`／`owner_lane`／`write_scope` **零改动**（仅新增非门禁说明字段 `host_note_2026_12_29`）。

---

## 一、近 1 日定时任务执行结果（DSH 原生调度器唯一真触发层）

独立证据：直接解码 DSH 会话 `session.v4.jsonl.zstd` 事件流（非只看报告自述）+ `schedule.json` `lastDelivery` + `lane-runs.jsonl` + 锁检查。

| 车道 | 计划→实投（+08） | 投递延迟 | 目标会话 | 模型头（首帧实测） | approval/asked | turn/end | 402/QUOTA | 总线 start→finish / verdict | 释锁 | 交付文件 |
|---|---|---|---|---:|---|---|---|---|---|---|
| ZP-k3-review（12-29） | 12:05:00.000 → 12:05:00.350 | +0.350s | `session-6b138863-fa1c-43ad-bece-27191c5c30ac` | `deepseek-official / deepseek-flash / high` | 0 | `completed` (12:10:22) | 无 | 12:05:04 → 12:09:59 `PARTIAL` | 已释 | 73（清单已列） |
| ZP-cron-watchdog（12-29） | 18:07:00.000 → 18:07:00.203 | +0.203s | `session-15506091-e66e-40ed-8414-6e07d5179309` | `deepseek-official / deepseek-flash / high` | 0 | `completed` | 无 | 18:07:09 → 18:10:05 `PARTIAL` | 已释 | 1（本车报告） |
| ZP-daily-content（12-29） | 18:17:00.000 → 18:17:00.142 | +0.142s | `session-a62b582c-5f8c-41e1-951e-33157c3acd88` | `deepseek-official / deepseek-flash / high` | 0 | `completed` | 无 | 18:17:04 → 18:19:21 `NO_OP` | 已释 (`release_exit=0`) | 0（`NO_FILES_DECLARED`，但其刷新的 GSC 产物/账本已由 host 另行本地收口） |

补充事实：
- **三个 PARTIAL/NO_OP 的真实含义**：k3 自判 `PARTIAL` 是因为到期只读卡 `TASK-20261223-VERIFY-T1T2-AND-1215-1222-D7` 的精确窗口复测返回 `DATA_NOT_YET_COMPLETE`（数据窗未满），其自身 GSC 四步全 exit 0、复探全 PASS、会话 `turn/end=completed`；watchdog 判 `PARTIAL` 是因为取样时 k3 仍为 PARTIAL 且 73 文件待 host 收口；daily `NO_OP` 完全合法（READY=0、唯一 `gate=true` 卡为 host-only W1 且 `next_check=2026-12-30`）。
- **沙箱 git approval 死锁治理持续有效**：自 12-28 契约 §十四生效后，近 1 日三轮 `approval/asked=0`、零沙箱 git 写命令、零卡死。12-28 k3 尾帧那一次 402 为充值前余额 ¥0.84 耗尽的历史事件，12-29 未复发。
- **DeepSeek 余额**：2026-12-29 20:05:26 官方接口实测 `total_balance=8.07 CNY`、`is_available=true`（12-28 19:56 为 9.21 CNY，12-29 三轮合计约消耗 1.14 CNY）。足以支撑 12-30 车道运行，无需切换模型。
- **DSH 宿主在线与五实体下次触发**：DSH 桌面主进程 PID 29712 自 2026-12-28 15:24:52 +08 在线（自动更新 `--updated` 重启后持续运行），登录自启保活快捷方式已存在。`schedule.json` active=5，下次触发：k3 `2026-12-30T04:05:00Z`（12-30 12:05）、watchdog `2026-12-30T10:07:00Z`（18:07）、daily `2026-12-30T10:17:00Z`（18:17）、weekly `2027-01-01T11:23:00Z`（元旦 19:23）、blog `2027-01-02T12:17:00Z`（01-02 20:17，仅做月曆线上幂等核验）。Windows `\ZP-*` 保持 Disabled 未动。

### Host 非沙箱收口回执（全部本地精确提交，真实跑 pre-commit 门童，无 `--no-verify`、无 sitemap）

| 提交 SHA | 范围 | 文件数 | push 状态 |
|---|---|---:|---|
| `6e4e5df0` | `host-lane-finalize.py --lane ZP-k3-review --apply` | 73 | `SKIPPED_NON_SRC_LOCAL_BATCH` |
| `838d3560` | `host-lane-finalize.py --lane ZP-cron-watchdog --apply` | 1 | `SKIPPED_NON_SRC_LOCAL_BATCH` |
| `4088c1ff` | daily 12-29 报告、recount/layers JSON、`flywheel-learning-ledger.json`（核对仅追加 12-25～29 五轮 `data_supply` 与 5 条 `update_log`，原 56 条全同）、4 份交付清单与 finalizer 回执 | 10 | 本地提交 |

`flywheel-learning-ledger.json` 原文件被之前未提交的 12-25～29 五轮回写留在工作区，本轮已核语义后一并收进 `4088c1ff`，避免继续悬空。

---

## 二、最新 GSC 数据与词页事实（12-29 当日包）

- **数据终点**：请求窗 `2026-12-01..2026-12-28`，`actual_data_end=2026-12-27`（27 个有数据日，`ACTUAL_DATA_ENDS_BEFORE_REQUESTED_END`）。12-29 18:17 daily 重拉与 12:05 k3 拉取的 query×page CSV **SHA256 完全相同**（`e69839afe8f3e86bc0c396ff94bf0867f0297e697a081b714a73fb1c5a27ec71`），即 12:05 后 GSC 未再前移新行，只有 `generated_at` 时间戳更新。
- **query×page 层（不与 property/page 层混算）**：3,175 行、2,391 distinct queries、363 pages、76 clicks、24,728 impressions、CTR 0.3073%、曝光加权位次 32.3774。
- **property 层 28d**（12-01..12-27）：518 clicks / 41,973 impressions / CTR 1.2341% / 加权位次 20.4292（上一包窗口为 11-30..12-26，滚动窗只作描述，不作因果）。
- **固定纵向词集 `fixed_set_summary`（同成员比较）**：

| 固定集 | T1 ≤10 | T2 11–20 | T3 21–50 | T4 >50 | observed / no_row | 点击 | 曝光 | CTR | 跨页曝光加权位次 |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|
| zh-hk 126 | **19**（前日 19） | 20 | 67 | 17 | 123 / 3 | 13 | 12,692 | 0.1024% | 36.3862 |
| en 213 | **10**（前日 11） | 34 | 53 | 7 | 104 / 109 | 3 | 1,975 | 0.1519% | 25.731 |
| ja 12 | **2**（前日 2） | 2 | 4 | 4 | 12 / 0 | 0 | 448 | 0.0% | 45.8137 |

- **固定集 T1 合计 32→31**，边界变动 3 条均为低曝光描述性抖动（action=OBSERVE，不 SCALE、不改页）：
  - zh `冊子印刷`：跨页 29.5→7.0（进 T1），target_url 与 `observed_main_page` 同为 `/zh-hk/category/books/`，主行位次 7.0，主行曝光仅 2。
  - zh `戶外可移貼紙`：跨页 9.9711→10.3939（出 T1），主行 `/zh-hk/product/removable-stickers/` 自身位次 8.39→8.92（主行曝光 25 / 词总 33）。
  - en `a4 flyer`：跨页 9.0→14.67（出 T1），`/en/product/a4-flyers/` 主行曝光仅 3。
- **主承接关系观察（来自当日只读 priority-action-queue，非执行授权）**：
  - `月曆印刷`：`observed_main_page=/zh-hk/category/calendars/`（35.38）与 K3 拍板的交易主承接 `target_url=/zh-hk/product/custom-calendars/`（24.11）仍不一致，且 PDP 主行位次优于 category 跨页加权值 —— 支持 K3 12-28 已拍板的「PDP 主承接、category 协同」方向（D4 卡门 `2027-01-04`，未批逐字稿不改码）。
  - `食品包裝印刷`：observed 与 target 均 `/zh-hk/product/food-boxes/`，词总 444 曝光/0 点击，跨页 20.78 / 主行 13.92。
  - `china catalog printing`：observed=`/en/blog/catalog-printing-china-supplier-guide/`（13.41），target PDP `/en/product/catalog-printing/` 跨页 14.36 —— 印证 v2 WP3「保 Blog、补桥接」而非强切 PDP 的判断。
  - `c109 doujin`：C109 活动页 `observed_main_page` 跨页 6.0（HOLD，83 曝光 3 点击）。**今天（12-29）是 C109 开幕日，会期 12-29～12-31**，已上线的临期预期管理模块正在发挥作用，会中不改 C109 页；会后卡 `TASK-20270104-C109-POSTEVENT-EVERGREEN-HANDOFF` 于 2027-01-04 只读盘点。
- **月曆 AEO 线上复探**：`/en/blog/calendar-printing-guide/` 于 12-29 12:08 用 UA `ZP-TruthAudit/1.0` 复探 **8/8 HTTP 200、`all_pass=true`**，HTML 212,350 bytes 与 12-28 完全一致，title/H1/canonical 未变，规格 9/9、FAQ 7/7 可见匹配、WA 4 条/邮件 3 条正常。这是**技术/可见性 PASS，不是排名效果证明**；D7=`2027-01-03`，按 lag2 最早约 2027-01-05 才有满窗数据，保护期内严禁重做。

---

## 三、精确 D7 复测（10 实验）：单实验分批评估方案（已实测命令可用）

12-29 12:06 `--all` 返回 exit 4 `DATA_NOT_YET_COMPLETE` 的原因：**脚本按 `allow_partial=false` 整批门禁判定，只要有实验未满 7 天就整体 exit 4**。但复测脚本本身支持 `--experiment`（且 `--all` 会覆盖 `--experiment`，单实验命令**绝不能带 `--all`**）。

host 已于 12-29 晚实测单实验只读命令（输出到 gitignored `.hermes/tmp/retest-single-check`）：只生成 1 个实验 JSON，正确返回 `EXP-1222-EN-CATALOG-PDP 6/7 MEASURE_INCOMPLETE_WINDOW`。

| 实验 ID | 观察 URL | 首个完整后测 PT 日 | 当前完整后测天数 | 满 7 天所需 `actual_data_end` | lag2 下预计满足日期（以机器值为准） |
|---|---|---|---|---|---|
| EXP-1222-EN-CATALOG-PDP | `/en/product/catalog-printing/` | 2026-12-22 | 6/7 | `>=2026-12-28` | 2026-12-30（12:05 GSC 刷新后） |
| EXP-1222-CALENDAR-PDP | `/zh-hk/product/custom-calendars/` | 2026-12-23 | 5/7 | `>=2026-12-29` | 2026-12-31（12:05 GSC 刷新后） |
| EXP-1222-RUSH-SVC | `/zh-hk/services/rush-printing-delivery/` | 2026-12-24 | 4/7 | `>=2026-12-30` | 2027-01-01（12:05 GSC 刷新后） |
| EXP-1222-CALENDAR-HUB | `/zh-hk/category/calendars/` | 2026-12-24 | 4/7 | `>=2026-12-30` | 2027-01-01（12:05 GSC 刷新后） |
| EXP-1222-BOOKS-HUB-ZH | `/zh-hk/category/books/` | 2026-12-24 | 4/7 | `>=2026-12-30` | 2027-01-01（12:05 GSC 刷新后） |
| EXP-1222-EN-STICKERS-HUB | `/en/category/stickers/` | 2026-12-24 | 4/7 | `>=2026-12-30` | 2027-01-01（12:05 GSC 刷新后） |
| EXP-1223-DEFERRED-POSTERS-HUB-ZH | `/zh-hk/category/posters/` | 2026-12-24 | 4/7 | `>=2026-12-30` | 2027-01-01（12:05 GSC 刷新后） |
| EXP-1223-CERT-PDP-ZH | `/zh-hk/product/certificates/` | 2026-12-24 | 4/7 | `>=2026-12-30` | 2027-01-01（12:05 GSC 刷新后） |
| EXP-1223-CERT-PDP-EN | `/en/product/certificates/` | 2026-12-24 | 4/7 | `>=2026-12-30` | 2027-01-01（12:05 GSC 刷新后） |
| EXP-1223-FOODBOX-TRUTH-PDP | `/zh-hk/product/food-boxes/` | 2026-12-24 | 4/7 | `>=2026-12-30` | 2027-01-01（12:05 GSC 刷新后） |

标准命令模板（`<DATE>` 为运行当日日期）：
`python scripts/cohort-exact-window-retest.py --run --experiment <EXP_ID> --days 7 --start-mode clean --out-dir .hermes/reports/exact-retest-<DATE>`

已将上述精确规则与门槛写入队列卡 `TASK-20261223-VERIFY-T1T2-AND-1215-1222-D7` 的 `host_note_2026_12_29`（门禁字段未动），明天 12:05 k3 自然窗读队列即可按单实验分批执行。

---

## 四、W1 包沙盒端到端 `--apply` 实测（真实 `src/` 零触碰）与重要耦合发现

### 4.1 隔离沙盒预检结果（全过）
- 在 gitignored 目录 `.hermes/tmp/w1-sandbox-20261229` 复制 5 个目标文件 + 官方生成器脚本，运行 `python scripts/apply-waterproof-w1-package.py --apply --sandbox-root <沙盒>`：**exit 0**。
- 脚本内置断言全 true：body 官方生成器再生成后逐字一致、meta description 精确且镜像一致、title/H1 未变、价格/MOQ 未变、FAQ 答案替换 12 条。
- 独立复核：官方 `csv-to-sku-seo.mjs` dry-run 与 `--apply` 在沙盒内均 rc=0；用 TypeScript `ts.transpileModule` 对 4 个改后 TS 文件做语法诊断，**0 错误**。
- 逐行 diff 范围审计：
  - `sku-seo-data.ts`：恰好 9 行变更（waterproof zh/en/ja 的 body+description 6 行 + `fruit-food-label-stickers` zh/en/ja 的 description 3 行），title/h1/keywords 零改动；`fruit-food-label-stickers` 的 body 未改。
  - `products.ts`：仅 `waterproof-stickers` 三语 description 3 个字段，`features`/价格/MOQ 零改动。
  - `products-content.ts`：仅 `waterproof-stickers` 三语 `longDescription`。
  - 真实仓库复跑后 `git status -- src zprintpro-sku-seo-data.csv` 全干净（除既有 sitemap 脏文件外无变化）；真实 `tsc --noEmit --incremental false` exit 0。
  - 真实仓库 `--apply` 日期门禁 `<2026-12-30` exit 20 硬拒绝保持有效；脚本**不包含** pet-food W3 或 W2。

### 4.2 重要耦合发现（明天上线后必须登记为混杂变量）
`product-faqs.ts` 中被替换的前 2 个 FAQ（「防水贴纸 vs PVC 贴纸区别」「小批量贴纸能否即日」）位于共享数组 `stickersFAQs`，而 `page.tsx` 第 246 行 `coreProductFAQMap[product.category_slug]` 把它映射为 `coreProductFAQMap['stickers']`，并合并进 **`stickers` 类目下所有 PDP** 的 `allFaqs` 与 FAQPage JSON-LD（`ProductPageV9.tsx` 亦消费 `coreProductFAQMap`）。
- **不受影响的**：`/en/category/stickers/` 分类 hub 页本身不引用 `product-faqs.ts`（grep 全 src 仅两个 PDP 文件引用），所以 `EXP-1222-EN-STICKERS-HUB` 的观察 URL `/en/category/stickers/` 不直接吃这 2 条 FAQ 变更。
- **受影响的**：所有 `category_slug='stickers'` 的 PDP（含 `/zh-hk/product/removable-stickers/`、en/ja 贴纸小批量 PDP 等）的 FAQ schema 与可见 FAQ 都会出现这 2 条答案变化（外加 W1 防水正文新增的指向 `removable-stickers` 和 `category/stickers` 的自然内链）。
- **战略结论**：W1 是 `quality_repair_package`（真值止损优先，v2 §7.2），其上线后 waterproof 及其他贴纸 PDP 的排名变化按 v2 只能记为 `confounder`，不能写成单一 SEO 模块因果；同时 12-30 后的 `removable-stickers`／`small-batch-stickers` 排名卡必须等 W1 干净窗或显式登记该耦合混杂。

---

## 五、12-30 冻解后的执行优先级与冲突避让（按 v2 规则严格排序）

### 第 0 步（12-30 00:00 后、DSH 无锁空窗、由 host 在沙箱外执行）
1. 确认 `lane.lock` 不存在、`SESSION_LOCK.md` 已释放；执行 `python scripts/apply-waterproof-w1-package.py --apply`（唯一 `gate=true`、`next_check=2026-12-30`、`owner_lane=host-manual-session` 的到期包）。
2. 跑 `npx tsc --noEmit --incremental false` + `node scripts/check-encoding.js` + 相关 guards + `node scripts/check-brand-mentions.mjs --strict`。
3. 精确提交该 W1 卡绑定的 src/CSV 变更，并通过 `node scripts/safe-push.mjs origin_ssh` 单次合并推送上线（连同已验证的非 src 批次）；随后用 `node scripts/verify-deploy.mjs <sha>` 轮询 CF Pages success，并用 UA `ZP-TruthAudit/1.0` 对三语 `waterproof-stickers`、`fruit-food-label-stickers` 及贴纸 FAQ 代表页跑线上探针（状态、title/H1 未变、规格真值、FAQ 可见/JSON-LD 一致、WA/邮件/报价链路）。
4. 登记实际发布时间（commit、CF deployment ID、UTC/PT 时间），作为 W1 后续 D7 复测的干净起点（归因为质量修复 confounder）。
5. **同日 12-30 只放行这一个 src 变量包**，不把其他 `next_check=2026-12-30` 但未获批（`gate=false`／`WAITING_K3`）的卡混入同批。

### 已查明的「到期日早于实验满窗数据可得日」冲突清单（已在队列卡写 `host_note_2026_12_29` 防误执行）

| 队列卡 | 当前 next_check / 门禁 | 冲突事实 | 最优推荐 |
|---|---|---|---|
| `TASK-20261230-CERT-GENERIC-FAQ-TRUTH` | 12-30 / gate=false | 与 `EXP-1223-CERT-PDP-ZH` 同 URL（`/zh-hk/product/certificates/`），该实验需 `actual_data_end>=2026-12-30`（预计 01-01 才有数据）；且 `page.tsx` 条件若不加 locale 限制还会误伤 `/en/product/certificates/`（`EXP-1223-CERT-PDP-EN`） | 推迟至两个证书实验 D7 单实验复测 exit 0（预计 01-01 后）＋K3 批逐字稿；若批 zh 卡，write_scope 必须限定 `locale==='zh-hk'` |
| `P1-20261208-ZH-CERTIFICATES`（WAITING_K3） | 12-30 / gate=null | 与上同一 URL 冲突，且与 `CERT-GENERIC-FAQ-TRUTH` 同 URL 双卡并发 | 同上延后，且与 FAQ 卡二选一单变量严格串行 |
| `P0-20261208-RUSH-TRUTH`（WAITING_K3） | 12-30 / gate=null | 目标 `/zh-hk/services/rush-printing-delivery/` 正是 `EXP-1222-RUSH-SVC` 观察 URL（需 `actual_data_end>=2026-12-30`） | 12-30 不执行；等 rush 实验 D7 读数完成＋K3 拍板逐字稿后再开干净窗 |
| `TASK-20261230-RUSH-EN-JA-LOCALE-FAQ-I18N` | 12-30 / gate=false | 改共享 `rush-data.ts`/`RushFaq.tsx`/`page.tsx`，若 zh 输出非字节级不变会波及 `EXP-1222-RUSH-SVC` | 保持 gate=false；若 K3 批，先做沙盒 HTML/JSON-LD diff 证明 zh 完全不变，否则同延至 rush D7 后 |
| `TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE` | 12-31 / gate=false | 与 W1 包完全同 URL `/zh-hk/product/waterproof-stickers/`；v2 §8.6 同 URL 严格串行、§7.4 P0 后另开干净窗、§9.1 列第二波；且 W1 正文已含防水/可移边界模块 | **强烈建议推迟到 W1 D7（约 2027-01-06）后**，届时用 W1 实测数据再决定是否需要（可能已被 W1 部分覆盖） |
| `TASK-20261229-FOOD-PACKAGING-G2-BRIDGE`（v2 WP1） | 2027-01-01 / gate=false | `food-boxes` PDP 正处 `EXP-1223-FOODBOX-TRUTH-PDP`（预计 01-01 12:05 后才可能满 `actual_data_end=2026-12-30`）；卡 target 同时写了 Blog 桥接 + PDP 模块，违反 v2 §8.1「首个变量只改 PDP」 | 01-01 上午不动；等 12:05 GSC 刷新＋`EXP-1223-FOODBOX-TRUTH-PDP` 单实验 exit 0 后，K3 批准**仅 PDP 规格—报价模块**逐字稿再执行；Blog 桥另立卡 |
| `TASK-20261230-RUSH-EXACT-QUERY-BRIDGE` | 2027-01-01 / gate=false | Blog→rush 服务页新增内链是跨 URL 耦合变量，叠加在未读数的 `EXP-1222-RUSH-SVC` 上 | 等 `EXP-1222-RUSH-SVC` D7 读数完成后再排（v2 §8.6） |

### 12-30 至 01-05 推荐时间线（v2 §1.2 顺序落地）

- **12-30（冻解日）**：
  - host 执行 **W1＋W1m＋P0-Fm**（唯一放行 src 包）＋线上验收＋推送。
  - 12:05 k3 自然窗：GSC 若 `actual_data_end>=2026-12-28`，单实验跑 `EXP-1222-EN-CATALOG-PDP` 读数；继续复探线上 URL；不改 status/gate。
  - 5 张 `WAITING_K3`（rush、en small-batch、zh removable、zh certificates、zh 首页 hkprint）：只有 K3 拍板且目标 URL 无在跑实验冲突时才放行。当前 `P0-20261208-RUSH-TRUTH` 与 `P1-20261208-ZH-CERTIFICATES` 有上述同 URL 实验冲突，建议 5 张里**优先审 en small-batch（注意 `small-batch` HOLD 词保护与 stickersFAQs 混杂登记）与 zh removable（须登记 W1 内链+FAQ 混杂）**；rush/zh-cert 顺延到 01-01 D7 读数后。
- **12-31**：
  - 不跑 `WATERPROOF-OUTDOOR-STICKER-BRIDGE`（同 URL 避让 W1）。
  - `TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION`（owner k3-review，`gate` 非 true）：按 v2 §8.3 路径 A，动作对象应落在 **Blog `/en/blog/catalog-printing-china-supplier-guide/` 的询价准备清单+指向 PDP 桥模块**（PDP 本轮不改 title/正文），且须等 `EXP-1222-EN-CATALOG-PDP` 复测读数完成＋K3 批准逐字稿后才可执行；adhesive posters（WP4）若复用该模块须走 A→B 串行。
  - 12:05 k3 单实验跑 `EXP-1222-CALENDAR-PDP`（若 `actual_data_end>=2026-12-29`）。
- **2027-01-01**：
  - 12:05 k3 跑 GSC 后，若 `actual_data_end>=2026-12-30`，一次性以 `--experiment` 列出其余 8 个实验（不带 `--all`）完成 D7 复测落账。**这是解开 rush／zh-cert／food WP1 互斥的关键节点**。
  - 相对最干净的第一波候选为 **WP2 en doujinshi PDP**（`TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE`，目标 PDP 不在 10 个复测实验内），但仍需 K3 批准 A 或 B 单变量逐字稿（禁 A+B），保护 `doujin printing` @7.60 与 C109 活动页。
  - weekly 元旦 19:23 自然窗：固定词集 KPI + 官方 GSC Generative AI 导出（无官方可比档写 `NO_COMPARABLE_GEO_BASELINE`）；其名下两张 certificates title/meta 卡（`next_check=2027-01-01`）仍须等证书 D7 读数完成与 K3 批准。
- **2027-01-02**：blog 20:17 自然窗只做月曆 `calendar-printing-guide` 线上幂等核验，不改月曆条目；`TASK-20270102-GUIDE-PAPER-BAG-GSM-AEO-BRIDGE`（`pillar-content.ts` 的 `eco-paper-bag-gsm` 克重直答模块，source 非 blog-data）是候选下一独立 URL，须 `gate=true` + 逐字稿批准。
- **2027-01-03～01-05**：月曆 blog D7=`01-03`（约 `01-05` 满数据窗后判效果）；D4 `TASK-20270104-D4-CUSTOM-CALENDAR-SPEC-MODULE`（01-04，须先备逐字稿经 K3 批准，此时 `custom-calendars` PDP 与 category hub 的实验数据均预计已读数完毕）；C109 会后常青交接只读盘点（01-04）。

---

## 六、数据来源与校准

数据来源：DSH `C:\Users\Administrator\.dsh\storages\schedule.json`、`C:\Users\Administrator\.dsh\sessions\--F-zprintpro-nextjs--\session-6b138863…/session-15506091…/session-a62b582c…\session.v4.jsonl.zstd` 事件流解码、`.hermes/logs/lane-runs.jsonl`、`host-finalize-runs.jsonl`、DeepSeek 官方 `https://api.deepseek.com/user/balance`（2026-12-29 20:05:26 实测）、`docs/assets/2026-12-29/gsc-bundle-manifest.json`（generated 18:17:58）、`gsc-query-page-manifest.json`（generated 18:18:07）、`query-page-analysis-summary.json`（`fixed_set_summary`，generated 18:18:11）、`.hermes/reports/exact-retest-2026-12-29/*.json`、`docs/assets/2026-12-29/calendar-guide-reprobe-raw-2026-12-29.json`、W1 沙盒实测与 TypeScript transpile/diff 审计、`.hermes/logs/strategy-task-queue.json` 与 `重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md`。

校准日期：2026-12-29，校准状态：已校准。

---

## 七、本轮合并推送回执（2026-12-29 晚）

- 推送入口：`node scripts/safe-push.mjs origin_ssh`（预推送全部门童通过，12 段骨架检查 PASS=324 FAIL=0 WARN=0）。
- 推送范围：`69118549..7dea998b main -> main`（5 个非 src 提交：`7a8f882c` 与本轮 `6e4e5df0`、`838d3560`、`4088c1ff`、`7dea998b`；推送前断言 `git diff --name-only origin_ssh/main..HEAD -- src public` 为空，无页面代码变更）。
- Cloudflare Pages：首次轮询 `in_progress`（构建约 7–8 分钟），最终 `verify-deploy.mjs 7dea998b…` 返回 **`CF Pages: success`**（最终部署 check-run `runs/162482552654`）。
- 线上探针（UA `ZP-TruthAudit/1.0`）：`/zh-hk/`、`/en/`、`/ja/`、`/en/blog/calendar-printing-guide/`、`/zh-hk/product/waterproof-stickers/` 5/5 HTTP 200，`cf-cache-status=DYNAMIC`。
- 远端 `main` 现为 `7dea998be6f0795a2826b060360a0f952e4038d8`；本节回执与 `push-events.jsonl` 仅做**本地**留档提交、不二次推送（攒批纪律，避免纯文档回执多烧 1 次 CF 构建），将随明日 W1 上线批次一并推远端。

数据来源：本节同前文（`safe-push.mjs` 输出、`verify-deploy.mjs` 对 GitHub check-run API 实测轮询结果与线上 HTTP 实测）。校准日期：2026-12-29，校准状态：已校准。
