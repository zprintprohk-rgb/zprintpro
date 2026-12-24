# 2026-12-24 K3.2 Flash 首个自然轮验收与递归门禁执行审计

> **报告性质**：承接并更新 `2026-12-24-three-site-money-word-review-and-recursive-flywheel-strategy.md` 的执行后补篇；不覆盖原报告历史快照。
> **校准时间**：2026-12-24 12:22（Asia/Shanghai）。后续 18:07 watchdog、18:17 daily 尚未到点，不预判结果。
> **数据来源（强制行）**：DSH `schedule.json`、目标会话 `session.v4.jsonl.zstd` 多帧解压、`.hermes/logs/lane-runs.jsonl`、`run-context-ZP-k3-review.json`、`.hermes/logs/2026-12-24-ZP-k3-review.md`、`.hermes/logs/lane-status.json`；GSC 12:06 API bundle `docs/assets/2026-12-24/gsc-bundle-manifest.json` 与 property／page／query×page CSV；K3 落盘的 38 URL 生产 HTML。无估算业务数字。
> **边界**：本轮 host 写入为只读验收脚本、非 src 队列脚本修正、契约、SCHEDULED 任务卡与报告／JSON 证据。`src/` 改动 **0**，未改调度时间、未 Enable Windows `\ZP-*`、未改 DSH 凭据或 C 盘配置、未改 W1／W2／301／贺卡资产。

---

## 一、直接结论：K3.2 Flash 自然轮已真实跑通，并完成闭环交付

**验收结论：`VERIFIED_PASS`，不是隔离测试，也不是 PENDING。**

| 五证据 | 实测结果 | 判定 |
|---|---|---|
| ① 模型请求头 | 投递后 `request/header.config`＝`provider: kimi-coding`、`model: k3d2-flash`、`reasoningEffort: low` | PASS |
| ② 当日总线终态 | `run_id=ZP-k3-review-20261224T121601-24796`，12:05:06→12:16:01，`VERDICT=PARTIAL`、`state=completed`、`report_auto_generated=false`、`source=dsh-lane-bus.py` | PASS |
| ③ 当日真实报告 | `.hermes/logs/2026-12-24-ZP-k3-review.md`，首段 VERDICT／CONSUMED／DELIVERED／NEXT／数据来源齐全，非 AUTO-FILL | PASS |
| ④ DSH 调度投递 | `schedule-a06b8b25…` 于 `2026-12-24T04:05:01.971Z` 投递，对应目标 session `session-24295761-90a6-4455-a3f6-9bd37bb0a513` | PASS |
| ⑤ 锁释放 | finish 后 `.hermes/locks/lane.lock` 不存在，`release_exit=0` | PASS |

- 正式机器结果：`docs/assets/2026-12-24/k32-natural-run-k3-review-verification.json`。
- 只读验收器：`scripts/verify-k32-natural-run.mjs`，自检 **5/5 PASS**（全证据通过、未到期不误判、错模型拒绝、AUTO-FILL 报告拒绝、锁未释放拒绝）。支持 `PENDING/RUNNING` 退出码 3，避免把运行中误判为成功或失败。
- 本轮 `PARTIAL` 的含义是“已有真实交付，仍有 NEXT／外部输入待跟进”，不是假执行，也不等于全站问题已修复。
- `node scripts/lane-status.mjs --days=7 --quiet` 全局退出码仍为 1，原因是其它车道／历史问题仍在 problems；其中 k3 12-24 已为 `PARTIAL`、state=completed，daily 与 watchdog 今天因未到点仍为 `PENDING`。

### 1.1 它在首次自然轮里实际做了什么

1. 完成 lane-bus `start`／`finish`、checkpoint 与 GSC 三维 bundle 新抓（12:06）；所有任务卡状态均未越权提升。
2. 独立实抓 38 个 URL 与 72 个 hreflang 目标：38/38 HTTP 200、canonical 自指、H1=1、x-default 在位，72 个 hreflang 目标全 200；353 条 FAQ Q/A 去空白比对 mismatch=0；WhatsApp 号码指向一致。
3. 核对昨日 T1／T2／证书批：核心真值清理已在线上；同时指出 en／ja rush FAQ 通过“两边都变中文”实现 mm=0，语种品质仍未过。
4. 未把多变量真值批写成 SCALE；learning-candidates 仍为 0 字节，只向 ledger 追加一条 note。
5. 对队列脚本 `actual_data_end` 的错误提出非 src T1 修复，并给出两个 D7 后执行的真值／i18n 卡。

---

## 二、口径纠错：请求窗到 12-23，不等于实际数据到 12-23

### 2.1 三方交叉证据

| 证据 | 值 |
|---|---|
| qxp manifest／bundle requested window | 2026-11-26…**2026-12-23**（28 天请求） |
| bundle `dimensions.property.actual_data_end` | **2026-12-22** |
| bundle 顶层 `actual_data_end` 与 `effective_data_window` | **2026-12-22**；有效窗 2026-11-26…2026-12-22（27 天） |
| `gsc-property-28d.csv` 最后日期 | **2026-12-22**（21 clicks／1,835 impressions／CTR 1.14%／pos 20.42） |

query×page CSV 首抓（09:44）与 K3 重抓（12:06）都是同一 SHA-256 `99f464ea24859430ac1c7195d2db93aadcfe3550c88e89b90aa815b4a2e6f769`，3,065 行／84 点击／23,377 曝光未变；固定词集 KPI 也未变。错误只在“实际数据截止”标签，不在固定词数值。

### 2.2 已落地的修复

- `scripts/build-priority-action-queue.py` 新增 `resolve_actual_data_end()`：必须读取同日 `gsc-bundle-manifest.json` 的 property `actual_data_end`，核对顶层一致、property 状态与双方法一致、CSV SHA-256、CSV 最后日期及 effective window；缺 bundle 直接失败，**绝不回退 requested end**。
- 请求窗与有效窗分开写入：`source_window = "2026-11-26..2026-12-23"`、`requested_end_date = "2026-12-23"`、`actual_data_end = "2026-12-22"`、`effective_data_window = "2026-11-26..2026-12-22"`。
- `--selftest` 通过：正确读取 12-22／请求 12-23，缺 bundle fail-closed。正式重算 PASS。
- 该 T1 已写入契约 `ALREADY_DONE`：今晚 daily 只读核验，不得重复改脚本制造新 diff。

### 2.3 今日 GSC 三层参考值（三套集合不相加、不算覆盖率）

| 层级 | 有效数据日／行 | 点击 | 曝光 | CTR | 加权位次 |
|---|---|---:|---:|---:|---:|
| Property date | 27 天（止 12-22） | 547 | 40,964 | 1.3353% | 20.0520 |
| Page | 603 行（页面汇总，不标单日） | 553 | 45,971 | 1.2029% | 21.0709 |
| Query×Page 联合子集 | 3,065 行／2,298 查询 | 84 | 23,377 | 0.3593% | 31.8195 |

固定词集 T1 仍为 zh-hk 20／126、en 11／213、ja 3／12。UI xlsx 最新仍是 12-06（`UI_XLSX_STALE`），官方 Generative AI 导出仍未提供（`NO_COMPARABLE_GEO_BASELINE`）；这两项都不再让 k3 空转自锁。

---

## 三、本轮深挖新增的真值风险：证书页不止“50–100”三条 FAQ

### 3.1 FAQ 合并的精确构成

模块转译实读结果：

- `skuMoneyFAQs.certificates`＝**2 条**专属 FAQ（价格／MOQ／交期与烫金／可变数据）。
- `coreProductFAQMap.educational` 指向 `generalProductFAQs`，实际 **8 条**（源码注释写“6 个”已过时）。
- 线上 10 条＝2＋8。共享数组直接挂载的类目有 greeting-cards、books、menus、banners、red-packets、educational；未注册类目还可能经 `|| coreProductFAQMap['educational']` 回退到它。**因此全局改共享文本影响面很大，必须按 slug 隔离。**

对 K3 保存的线上 HTML（BeautifulSoup `main` 可见文本）复核：

| 问题串（线上实测） | zh-hk | en | ja | 风险说明 |
|---|---:|---:|---:|---|
| `50–100`／`50〜100` | 1 | 1 | 1 | 与本页 MOQ 10 冲突 |
| `NET 30` | 1 | 1 | 1 | 共享泛用企业月结账期，本报告未见证书适用拍板来源 |
| 全纸 FSC 句（按语言模式） | 1 | 1 | 1 | 与项目既有真值“FSC 仅部分纸袋 SKU”冲突 |
| 泛用急件／时效／硬国际运时句 | 存在 | 存在 | 存在 | 与报价确认口径不一致 |
| school `習題欄`／`exercise fields` | 1 | 1 | 1 | 来自 educational 6 步 conversion orderFlow，对证书不准确 |
| comparisonTable 源码的 `100 pcs` | **0** | **0** | **0** | 线上未渲染，不当作线上缺陷派修 |

### 3.2 为什么收敛到两个写入点更安全

- `src/app/[locale]/product/[slug]/page.tsx` L246–252：`coreFaqs` 与 `moneyFaqs` 合并后，同时驱动 `faqItems` 和 `faqJsonLd`。只对 `product.slug === 'certificates'` 令 `coreFaqs=[]`，即可保留 2 条真实专属 FAQ，且 schema／可见仍同源。
- `ProductPageV9.tsx` 的 `conv` 在组件内只用于 `conv?.orderFlow`（L350、L921–938）；只对 `certificates` 令 `conv=null`，即可隐藏 school 流程，JSX 可选链天然兼容。
- 不需要改 `product-faqs.ts` 或 `category-conversion-blocks.ts` 共享文本，不会误伤 exercise-books、textbooks、school-flyers、graduation-yearbook 或其它通用类目。
- 已把精确范围写入 SCHEDULED 卡与 `docs/assets/2026-12-24/cert-faq-d7-prep-audit.json`，**12-30 D7 前禁止改 src**。

---

## 四、rush O2 根因与拆卡：不把旧英文／日文硬时效原样恢复

源码 `git show 00e4e6ec` 与组件实读证明：

1. 12-23 为了消除 FAQ schema 与可见不一致，`page.tsx` schema 从原先三套 locale 数组改成了 `RUSH.faqs.map(...)`。
2. 但 `RushFaq.tsx` 本身虽然声明了 `locale` 参数，**完全没使用它**：直接渲染 `RUSH.faqs`，标题也是中文。
3. `RUSH.faqs` 在 `rush-data.ts` 中就是 zh-hk 粤语文案，于是英文页和日文页的可见 FAQ 与 schema 都变成中文；这是 mm=0、语种错误。
4. 直接恢复 00e4e6ec 前的 en／ja schema 文本也不安全，因为旧串含未拍或需条件化的生产／配送硬承诺。

因此拆成先后两个独立阶段：

- **第一阶段（`TASK-20261230-RUSH-EN-JA-LOCALE-FAQ-I18N`，SCHEDULED，12-30 门）**：在 `rush-data.ts` 建立 `getRushFaqs(locale)`，zh 保持现数组，en／ja 按现行条件化真值新译；`RushFaq.tsx` 和 `page.tsx` schema 都调用同一函数，组件显示 locale 对应标题。验收只看 FAQ 区语种、mm=0、zh 零回归与数值不变，不承诺整页 CJK 一次归零。
- **第二阶段（`TASK-20270106-RUSH-EN-RESIDUAL-BODY-I18N`，SCHEDULED，2027-01-06 再评估）**：先读剩余 CJK 属于哪些组件，再只改对应 locale 文案。门槛是 FAQ 批上线满 7 天、独立探针 PASS、无回滚，并由 K3／主控核準升级；执行器不得自行升 READY。

---

## 五、优先级队列与共享契约的递归升级

### 5.1 双 T1 保护修复

复核前 23 项 BRIDGE 时发现 5 个词本身跨页和主行都已首页，却因 Blog 辅助标签进入 BRIDGE：

- `a1 印刷 即日`：跨页 6.17／主行 4.29 → HOLD
- `a2 印刷 即日`：6.59／6.09 → HOLD
- `利是封2027`：8.29／8.29 → HOLD
- `2027利是封`：8.17／8.17 → HOLD
- `同人本印刷`：4.25／2.50 → HOLD

最终分类规则是：**跨页 T1 且主行 T1，或跨页 T1 且官方 INTENDED_HOLDS，先 HOLD；再判断近首页 BRIDGE／CTR／DEPTH；低曝光优先 OBSERVE。** 队列总数 351 不变，最终 **HOLD 23／BRIDGE 18／CTR 14／DEPTH 117／OBSERVE 179**。

### 5.2 内联 prompt 与共享契约冲突覆盖

- k3 内联“Task Scheduler／wrapper 对账”在 DSH 下由契约明确改写为 DSH delivery＋会话 header／turn end＋bus＋报告。
- 内联“GSC 无新档”不再把 12-06 UI xlsx 当成无新数据；当日 API bundle 优先。首轮自然轮已按此执行并完成。
- Blog 内联示例 URL 只是候选示例；活跃 cohort、D7 冻结、HOLD 和 `SKIPPED_DUE_TO_D7_FREEZE_WINDOW` 页面不可写。无合格页时写 `NO_OP`，不为“每周一篇”硬写。
- daily 消费最新 k3 卡的范围由 T1／T2 扩为 T1／T2／T3，并明确 D7 卡只读。

### 5.3 队列卡状态安全

- `strategy-task-queue.json` 从 **85 → 88** 张：新增 2 张 12-30 卡和 1 张 2027-01-06 顺序依赖卡。
- 全部是 **SCHEDULED、approval_gate_satisfied=false**。
- 原有 **85 张任务逐字段深比较未变**；`READY` 仍为 **5 张**（1 张 ALREADY_VERIFIED_LIVE 跳过、4 张冻结跳过）不变。

---

## 六、下一阶段最优执行顺序

1. **今天 18:07／18:17**：分别观察 `ZP-cron-watchdog`、`ZP-daily-content` 的首个 K3.2 自然轮。到点后复制目标 session 日志与 schedule 到只读证据副本，运行：
   `node scripts/verify-k32-natural-run.mjs --date=2026-12-24 --lane=<车道> --schedule=<副本> --sessions-dir=<副本目录>`。
   宽限期或运行中退出码 3，不催跑、不手删锁。
2. **今晚 daily**：队列 actual_data_end T1 应幂等 `ALREADY_DONE`；两个新 T2／T3 为 SCHEDULED 且 12-30 前只读，**不得写 src**。若它声称改了队列脚本或提前改了证书／rush 页面，应由下一 k3 判为越界并复盘契约。
3. **12-25 weekly**：先跑新包的三维与 fixed_set_summary、ja 12 行、W-GEO-GSC。再次核对 `actual_data_end` 来自当次 bundle property，不沿用 12-22；官方 GEO 文件仍缺时写 `NO_COMPARABLE_BASELINE`。
4. **12-26 前后**：`design-file-specs` 等实验继续按账本窗口复测，Blog 不因内联示例名单去动冻结页。
5. **12-29／12-30 D7 后**：先读复测数据，再按卡过门。证书 TSV meta／en title 与证书 FAQ 真值卡属于不同变量，分批次或按页面单变量串行；rush FAQ 阶段与整页正文 CJK 严格分开。之后才是 food-boxes 采购桥与贴纸锚对称。
6. **W1／W2／UI 导出仍是 K3 真人事项**：W1 推荐 A（只改可见付款预期文案）；W2 给 waterproof 与 A1 数值；GSC 后台导出 Generative AI 与新 xlsx。执行层不代拍、不代点。

---

## 七、验证清单与交付索引

| 检查 | 结果 |
|---|---|
| `verify-k32-natural-run.mjs --selftest` | 5/5 PASS |
| 自然轮正式验收（exit 0） | `VERIFIED_PASS`，五项全 True |
| `build-priority-action-queue.py --selftest` | PASS（fail-closed 与双窗口分离） |
| 队列正式重算 | PASS；actual_data_end=12-22、requested_end_date=12-23、351 词 |
| 队列分类计数 | 23 HOLD／18 BRIDGE／14 CTR／117 DEPTH／179 OBSERVE |
| `strategy-task-queue.json` 形状与旧任务保护 | 88 张；原 85 张不变；READY 5；新增 3 张均 SCHEDULED／approval_gate_satisfied=false |
| `rule-translation-guard.js` | 0 命中，SHA 绑定一致 |
| `dsh-lane-bus.py selftest` | 10/10 PASS |
| 本轮 `src/` 写入 | **0** |

主要文件：

- [机器自然轮验收结果](../docs/assets/2026-12-24/k32-natural-run-k3-review-verification.json)
- [自然轮验收器](../scripts/verify-k32-natural-run.mjs)
- [证书与 rush D7 只读影响面审计](../docs/assets/2026-12-24/cert-faq-d7-prep-audit.json)
- [修正后的优先级队列](../docs/assets/2026-12-24/priority-action-queue.json)
- [K3.2 首自然轮原始报告](../.hermes/logs/2026-12-24-ZP-k3-review.md)
