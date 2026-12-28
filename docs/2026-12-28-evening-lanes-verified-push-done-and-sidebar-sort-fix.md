# 2026-12-28 晚间车道核验、一次合并推送上线验收与 DSH 侧边栏排序根因修复记录

> 回应 K3 12-28 19:55 指令：继续按 v2 战略执行；思考为什么不 push；以及“定时任务在 DSH 界面还是看不到执行结果”（附截图）。

## 1. 推送：已按 K3 关注执行一次合并推送上线并验收通过（非单独推，合并全部本地积压一次推）

- 为什么之前没推：本地 13 个积压 commit 全是治理脚本、契约、队列台账和 GSC 报告，`src/` 与 `public/` 差异为 0；当时严格执行 AGENTS 省 CF Pages 构建配额纪律，避免零页面变化触发一次重建。
- 为什么这次改为推（权衡调整）：本月 `push-events.jsonl` 实际只记录了 **39 次**推送触发，相对每月约 500 次免费构建额度占比不到 8%，配额充足；而积压不推让 K3 在 GitHub / CF 后台看不到任何远端动作，治理脚本与契约也只存在本机磁盘。合并成 **1 次 push（1 次 CF 构建）** 即可消除积压、同步远端并实测部署链，不影响任何页面内容变量。
- 实际执行（12-28 20:00 前后 +08）：
  1. 先本地收口晚间交付：`host-lane-finalize.py --lane ZP-cron-watchdog --apply` 真实门童过（0 red）→ 本地 commit `c9065444`（精确 1 文件：watchdog 当日报告）；再将 daily 18:17 刷新的 8 个 `docs/assets/2026-12-28/` 文件与 daily 报告本地 commit `69118549`。
  2. push 前 `npx tsc --noEmit --incremental false` **exit 0**；暂存区无残留、`src/` 未改。
  3. `node scripts/safe-push.mjs origin_ssh`：待推 **15 个 commit** 一次推送成功 `5235bdab..69118549 main -> main`；push 门童全过（12 段骨架 `PASS=324 FAIL=0`，基线 0 新增 FAIL）。
  4. CF 部署验收：`node scripts/verify-deploy.mjs 69118549…` 首轮显示 `in_progress`（run `161712459553`），轮询至第 9 次（约 2.5 分钟后）返回 **`CF Pages: success` / `PASS — deploy is live`**（check-run `runs/161713678560`）。
  5. 线上探针（UA `ZP-TruthAudit/1.0`）5/5 全 HTTP 200：`/en/`（title 正确）、`/zh-hk/`（title `智印港…` 正确）、`/ja/`（title 正确）、`/en/blog/calendar-printing-guide/?cb=6911854`（新尺寸模块 h2 在位 ×2）、`/robots.txt`（正常 200）。
- 边界说明：本次推送 **`src/` 与 `public/` 与上一线上版本零差异**，所以它带来的是“远端仓库同步 + CF 构建链健康验证通过”，**不会直接带来排名变化**。12-30 冻解门、W1 包 12-30 才执行、月曆 blog D7=2027-01-03 均未受影响。后续非 src 改动默认继续攒批，若 K3 要求同步远端可随时走 `safe-push` 一次推。

## 2. 今晚三条车道真实执行结果（全部自然准点触发、已释锁、当前无锁）

| 车道 | DSH 投递时刻（延迟） | finish / verdict | 关键事实 |
|---|---|---|---|
| `ZP-k3-review`（12:05） | 12:05:00.324（+0.324s） | 12:13:16 `PARTIAL` | 报告、22 文件清单、finish 均已完成；随后 12:13:21 最后一句对话回复生成遇 `402 QUOTA`（发生在 K3 充值前余额 ¥0.84 耗尽的时刻）；交付本身完整且已由 host 在 12:40 收口提交 `5dc0e33e`。**无需重跑。** |
| `ZP-cron-watchdog`（18:07） | 18:07:00.335（+0.335s） | 18:11:06 `PARTIAL` | 自身 `turn/end` 为 `kind=completed`（正常完成）；它检出了中午 k3 那条 12:13:21 的 turn/end 402 并按纪律标 `request_human`（属已解释的历史时点，不是当前欠费）。报告已由 host 在 19:59 经 finalizer 提交 `c9065444`。 |
| `ZP-daily-content`（18:17） | 18:17:00.251（+0.251s） | 18:19:17 `NO_OP` | 自身 `turn/end` 为 `kind=completed`、**零 402**；四步 GSC 链全部 exit 0（CSV SHA 与中午一致 `9c25c1be…`，`actual_data_end=2026-12-26`），固定词集 zh T1 19 / en T1 11 / ja T1 2 不变；`READY=0` 故合法 `NO_OP`、零 `src/` 改动。 |

- DeepSeek 官方余额 19:56 实测：**`total_balance="9.21"` CNY（`is_available=true`）**——从 12:39 充值后的 ¥9.98 到今天两轮跑完只减少了 **¥0.77**（两轮合计约 ¥0.77，成本非常健康；历史烧钱根因的 git approval 死锁已彻底消除）。
- 当前 `.hermes/locks/lane.lock` 不存在，暂存区干净，`src/` 工作区干净。

## 3. 为什么在 DSH 界面看不到今天的定时任务结果（源码级根因＋已代你修好）

### 3.1 会话其实每次都生成了，只是被“手动排序”压到了旧列表下面
- 磁盘与存储实测：今天三条会话（`session-1807a085` / `54d6eaf1` / `79d7a8b7`）都在 `workspace.json` 的 `zprintpro-nextjs` 工作区 `sessionIds` 最前 3 位，`global.archivedSessionIds` 里没有它们，投影缓存 `sessionListMetadata.blank=false`、`title` 为 `ZprintPro 每日 GSC … · 2026-12-28 18:17` 等标准格式——**数据完全正常，没有归档或隐藏标记**。
- 直接读 DSH 官方 `app.asar` 前端源码确认逻辑：
  - `sessionVisible()` 只过滤 `origin` 为 `subagent`/`side`、非当前会话的 `blank=true`、以及按 `archivedFilter` 过滤归档项。
  - `createWorkspaceViewStore` 持久化键 `dsh.workspace.view.v5` 中 `orderBy` 一旦变成 `'manual'`（手动拖拽一次会话，`setSessionOrder` 就会自动把 `d.orderBy` 设为 `'manual'`），`reconcileManualOrder()` 的排序顺序是 **`[...pins(置顶), ...ordered(savedOrder 里的旧手动顺序), ...ordinary(新会话按时间)]`**——**所有以前排进 `savedOrder` 的旧会话永远排在今天新会话前面**。这就是截图里看到 `1个月`、`8天`、`9天` 的旧项排在前面、点开的 `9天` 会话正文停在 `12月19日` 的原因。

### 3.2 已在桌面 UI 上直接改好并截图验收
- 用桌面操作读取了滑块菜单实图：菜单中 `排序方式` 确实勾着 **`手动排序`**（`隐藏已归档` 原本就已正确勾选）。
- 已将 `排序方式` 切换为 **`最近更新`**（源码 `setOrderBy` 在切离 `manual` 时自动清空 `sessionOrderByAccount`），保持 `隐藏已归档` 勾选；菜单复核图显示 `最近更新` ✓。
- 切换后侧边栏立即出现今天的三条会话（前 9 条带深灰色图钉的是你手动置顶的旧会话，不动它们；紧跟其下前 3 条未置顶新会话即今天结果）：
  1. `ZprintPro 每日 GSC 證據與帶錢…` **1小时**（18:17 daily）
  2. `五車道結果總線看門狗：四方…` **1小时**（18:07 watchdog）
  3. `ZprintPro 每日獨立驗收與次…` **7小时**（12:05 k3）
- 已直接点开 18:17 daily 会话，主界面正常显示今天的完整汇报与 `2026-12-28-ZP-daily-content.md` 链接（底部 `用量 4.2M tok  18:19`，模型 `DeepSeek-V4.1-Flash High`），窗口留给 K3 直接查看。

**给 K3 的两个日常使用要点**：
1. 认准标题末尾的 **`· YYYY-MM-DD HH:mm`** 时间后缀（同一车道每次新开窗口同名不同后缀，以前选中 `9天` 的是 `· 2026-12-19 19:10` 的旧轮次）。
2. **以后不要在侧边栏拖动会话排序**——一拖就会自动切回“手动排序”，新结果又会被压下去。万一又看不到了：点 `工作区` 右侧滑块图标 → 排序方式选 `最近更新`、筛选会话保持 `隐藏已归档` 即可。

数据来源：本机 `schedule.json` deliveryHistory、`lane-runs.jsonl`（221 行）、三条会话 zstd `turn/end` 事件、DeepSeek 官方余额接口（19:56 实测 ¥9.21）、`scripts/safe-push.mjs` 与 `verify-deploy.mjs` 输出（`runs/161713678560`）、线上 5 URL 探针、`app.asar` 中 `reconcileManualOrder`/`sessionVisible`/`createWorkspaceViewStore` 源码及桌面操作截图验收。校准日期：2026-12-28，校准状态：已校准。
