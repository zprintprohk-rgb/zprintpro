# 为什么 v2 战略文件未推 Cloudflare Pages：事实核查、死锁根因治理与下一步（2026-12-27）

> 回答 K3 20:34 问题：「为什么 `2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md` 战略文件指令没有 push 推送到 Cloudflare Pages」。
> 本轮严格守住 K3 20:16 拍板（P0 质量修复严格等 2026-12-30 冻解），零 `src/` 改动、零推送、零额外 CF 构建。

## 1. 事实结论（截至 2026-12-27 21:40 +08 实测）

1. **战略 `.md` 文件本身未提交、未 push**：`重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md` 在 git 中仍是 untracked。且即便 push，CF Pages 只按 Next.js 构建产物渲染页面，`重要文件/` 下的 Markdown 不会改变任何线上页面。战略生效必须经过「获批卡 → 改 `src/` → 沙箱外 commit/push → CF 构建成功 → 线上探针」。
2. **远端 main 并非停在三天前，今天已部署过一次**：实时 `git ls-remote origin main` 与 `git ls-remote origin_ssh main` 均为 `5235bdabe50f3e508b333b392957fc2050970aef`（两个 remote 实为同一仓库同一 SSH URL）。host 于 `17:18:43` 合并 25 个本地 commit 一次推送，CF Pages check-run 于 **17:21:38 success**（12-24 13:13 后 3 天来的首次部署）。本地 `origin/main` tracking ref 停在 `5d196719` 只是本地未 fetch 该 ref 的显示滞后，不影响线上。
3. **线上探针 4/4 实证月曆 AEO 模块已生效**：带 UA `ZP-TruthAudit/1.0` GET `/en/blog/calendar-printing-guide/?cb=verify20261227` → HTTP 200、`cf-cache-status: DYNAMIC`、211,904 B；`Quick answer: what size should a printed calendar be?` ×2（SSR HTML＋RSC 各一）、`What calendar sizes are available for printing?` ×2、`href="/en/blog/calendar-sizes-print-reference/"` ×1、尺寸串 ×4；title 未变。`/en/`、`/zh-hk/` 均 200。（不带 UA 的默认脚本 UA 会拿到 403 CF 挑战页，属防护策略，不是站点故障。）
4. **本地领先远端 9 个 commit 全部是 docs/台账/工具/契约，未推 `src/` 差异 = 0**：推送前实测 `git diff --name-only origin_ssh/main..HEAD -- src` 为空（其中原 7 个 commit 为纯 docs/基线，刻意标注 `local, no push` 攒批省 CF 月度配额；本轮新增 2 个工具链 commit 同样 0 `src/`）。
5. **队列当前没有可被执行的过期获批卡**：101 张任务卡中，`approval_gate_satisfied is True 且 next_check ≤ 2026-12-27` 的卡为 **0 张**。唯一 gate=true 的开放卡是 `QUALITY-20261230-WATERPROOF-TRUTH-W1-PACKAGE`（`next_check=2026-12-30`、只归 host 沙箱外执行）。其余 SCHEDULED 的 `next_check` 分布在 `2026-12-29`～`2027-01-06` 且 `gate=false`；10 张 WAITING_K3 均未放行。因此 daily 12-26、12-27 合法 `NO_OP` 是遵守门禁，不是漏执行。
6. **P0（W1＋W1m＋P0-Fm）今晚没上线是 K3 20:16 刚拍板的排期**：已备好一键脚本 `scripts/apply-waterproof-w1-package.py`（内置 `<2026-12-30` 硬拒绝 exit 20）与统一逐字稿，12-30 前不碰 `src/`。
7. **v2 自身 §0.2 明确「本文件不构成代码或上线批准」**：v2 直接授权的只有只读与 docs-only（Batch-R1/R2/R3），这三批 host 已于 12-26～12-27 完成（Batch-R2 基线已用 12-27 GSC bundle 刷新）；WP1/WP2/WP3/WP4 改页仍需 `gate=true` + `eligible_after` + 清洁窗。

## 2. “写了也不部署”的真正技术根因（已根治）

- 自 12-09 切到 DSH schedule 五实体触发后，Windows `\ZP-*` 保持 Disabled，原本由 host wrapper 在沙箱外调用的 `scripts/lane-git-commit.py` 不再被调用。
- 总线契约原 §〇.3 却写「提交仍走会话自己的 safe-push 口径」，`lane-bus finish` 写死 `host_finalize="DEFERRED_TO_SESSION_SAFE_PUSH"` 且 `files=[]`，把提交推回给 DSH `workspace-write` 沙箱会话。
- 沙箱内 `git commit` 要写 `.git/index` 并跑 `#!/bin/bash` pre-commit（需 MSYS pipe/fork 权限），必触发 `approval/asked`（`danger-full-access`）。headless/schedule 无人批准 → 会话永久冻结、不 finish、不释锁、无 commit、无 push、CF 无 build。
  - 12-25 weekly：selftest 临时目录清理触发 `approval/asked`（该脚本问题已由 `40da3cf4` 修复）。
  - 12-27 blog：内容 guard 15:49:14 全 PASS、15:50:22 发起 `approval/asked` 后永久挂起；若 host 16:57 不取证接管，今晚仍不会上线。而 17:18 host 接管推送后，挂起会话也未再自行完成任何提交。
- 附带发现：`scripts/lane-git-commit.py` 原逻辑用 raw `git push origin main`、比对陈旧 `origin/main` tracking ref、且把 `docs/`、`scripts/` 当作 src 提交并扫 `git status` 白名单——即便重新接回也不安全，保持其随 Windows 任务退役状态，不重新启用。

## 3. 本轮落地的治理（全部非 src、本地提交、不触发 CF 构建）

1. **新脚本 `scripts/host-lane-finalize.py`（host 非沙箱收口器）**：
   - 只按 `.hermes/logs/deliverables-<lane>-<date>.json`（或 `--files`）精确 pathspec `git add` + `git commit -- <清单>`，绝不扫 `git status` 凑文件，绝不 `--no-verify`。
   - 永远拒绝 `public/sitemap*.xml`、`middleware.ts`、`.git/`、锁文件、共享运行时状态（`lane-runs.jsonl`/`lane-status*`/`run-context-*` 等）和他人车道报告；存在他人 staged 文件时 `FOREIGN_STAGED_FILES_ABORT`。
   - 清单含 `src/` 时必须绑定 `--card` / `card_id`，且队列中 `approval_gate_satisfied is True`、`next_check` 含 `≤执行日` 的 ISO 日期；任一路径被拒或文件缺失即整批拒提（exit 10），不半包上线。
   - 提交真实跑 pre-commit 全部门童；默认**仅含 `src/` 才调 `node scripts/safe-push.mjs`**（纯报告/docs 本地攒批 `SKIPPED_NON_SRC_LOCAL_BATCH`）；`lane.lock` 存在时拒绝执行（exit 11）。
   - 回执写独立 `host-finalize-runs.jsonl` 与 `host-finalize-latest.json`，**不往 `lane-runs.jsonl` 追加重复行**；无 diff 幂等返回 `ALREADY_COMMITTED_NO_DIFF`。
2. **`scripts/dsh-lane-bus.py`**：`finish` 自动读取交付清单填入总线 `files` 并标 `host_finalize=PENDING_HOST_FINALIZE`（无清单标 `NO_FILES_DECLARED`），照常写 bus + 释锁；沙箱内 `finish` 全程不碰 git。
3. **契约更新（`lane-results-bus-contract.md`）**：§〇.3 与 §九 UA 条改为禁止车道会话内 `git add/commit/push/safe-push`；新增 §十四 完整协议；§十二.3「车道可自行 commit/push」被 §十四 明确取代。
4. **DSH 五车道内联 prompt 热更新（官方 RPC）**：同步修改仓库 5 个 `harness-*.md` 与运行中 DSH schedule 实体——经官方 `schedule/view → schedule/edit → schedule/view`（`scripts/update-dsh-lane-prompts.py`，新增 `--evidence-dir` 防覆盖 12-25 历史证据）应用，**5/5 UPDATED + VERIFIED**，排程、target、lastDelivery 均未变，未手动触发任何车道。主要变化：
   - 全部加入最新主战略 `2026-12-25-...-v2-execution-strategy.md` 为最高战略输入（保留 12-20/12-24 背景文件但冲突以 v2 + 契约 §十三/§十四 为准）。
   - 全部加入「沙箱内禁 git 写、写 `deliverables-` 清单、`finish` 即完成、host finalizer 收口」收尾铁律。
   - blog 移除硬编码 12-26 月曆预放行卡，明确其已 `DONE_DEPLOYED`、D7 冻结至 `2027-01-03`、2027-01-02 只做线上幂等核验。
   - daily/blog 卡筛选显式要求 `next_check` 为 `≤今天` 的 ISO 日期，杜绝自由文本 `next_check` 误触发。
   - watchdog / k3-review 纳入 `host-finalize-runs.jsonl` 与远端 main 对账。
5. **preflight 与协同板并发修复入库**：`scripts/lane-preflight.py`（统一 UTF-8 `errors=replace` 子进程解码与 stderr 摘要）与 `scripts/build-coordination-board.py`（原子写 + 重试，已 `git add -f` 跟踪）＋ `scripts/selftest-lane-board-preflight.py`。
6. **队列状态对齐（非 src）**：把 5 张残留 `READY` 但 `result` 早已写明冻结避让或已上线的卡对齐——`ASSET-20261030-PACKAGING-PROCUREMENT-ASSETS`（线上 4/4 已验证）→ `DONE`；其余 4 张（BLOG-CERT、SMALLBATCH-WORDING、G1-DIRECT-ANSWER、DOUJIN-SEMANTIC）→ `SCHEDULED + approval_gate_satisfied=false + next_check=2026-12-30`（保留原 `approval_gate` 与历史记录，12-30 后仍须 K3 复核显式 gate=true）。全部 `READY` 自由文本 `next_check` 已消除。

## 4. 验证结果

- `python scripts/host-lane-finalize.py --self-test` → **6/6 PASS**。
- `python scripts/dsh-lane-bus.py selftest` → **13/13 PASS**（含新增 3 项清单测试）。
- `python scripts/selftest-lane-board-preflight.py` → **PASS**（UTF-8 断言、GBK 反证、12 并发进程＋并发读 12/12 exit 0、0 撕裂、0 临时残留）。
- `host-lane-finalize.py` 三组真实 dry-run 子进程实测：普通 docs 清单 exit 0 `DRY_RUN_OK`；W1 质量卡改 `src/data/products.ts`（next_check 12-30）exit 10 拒提；`public/sitemap.xml` exit 10 拒提；执行后 staged 集合为空。
- `python scripts/update-dsh-lane-prompts.py --evidence-dir docs/assets/2026-12-27/dsh-prompt-update`（PREPARE）与 `--apply` 全过，5/5 在线核对一致，`last_delivery_unchanged=true`。
- 协同板正确路径重建后 `tasks=112`、`gsc_available=true`（注：bash 中传未加引号的 `F:\zprintpro-nextjs` 会吞反斜杠成非法路径导致生成空板，已立即用 `F:/zprintpro-nextjs` 重建恢复）。
- 本地两个 commit 真实 pre-commit 门童全过（0 red；docs 证据文件仅 shadow 提示不拦截），`src/` 与 6 个 `public/sitemap*.xml` 均未被本次触碰；未执行 push，远端 `main` 仍为 `5235bdab`。

## 5. 后续部署节奏（不违背 CF 配额与冻解纪律）

- 本地现有 9 个纯非 src commit 攒批不推——它们不会让网站任何页面产生变化，单独推送只会浪费 1 次 Cloudflare Pages build。
- **12-28 12:05** `ZP-k3-review` 是更新 prompt 后的首个自然窗（只读验收车道，预期合法产出报告并 `finish` 释锁，不再尝试沙箱 git commit）。
- **12-30 冻解后**：由 host 在沙箱外跑 `python scripts/apply-waterproof-w1-package.py`（先 dry-run 再 `--apply`）+ guards + `npx tsc --noEmit` → 精确提交 W1＋W1m＋P0-Fm `src/` 改动 → `node scripts/safe-push.mjs` 合并本地攒批一次推送 → CF verify-deploy 与线上探针，并在队列登记 `DONE_DEPLOYED`（实际部署时间作为新观察窗起点）。
- food / doujin 排名实验卡在 v2 与既有卡中为 `2027-01-01` 门禁（且当前 `gate=false` 未获批）；catalog 门 `2026-12-31`（`gate=false`）；月曆 D4 主承接 PDP vs category 仍待 K3 终裁。12-30 冻解只是必要条件之一，不会自动放行未获批页面。

数据来源：`git ls-remote` / `git log` / `git diff` 实测、`scripts/update-dsh-lane-prompts.py` RPC 返回（`docs/assets/2026-12-27/dsh-prompt-update/`）、`docs/assets/2026-12-27/blog-lane-hang-forensics-2026-12-27.md`、`.hermes/logs/lane-runs.jsonl` 与 `dsh-run-*.json`、CF Pages check-run 记录（前次 host 验收 17:21:38 success）与线上 UA `ZP-TruthAudit/1.0` 实时探针（2026-12-27 21:3x +08 实测）；自检与 dry-run 输出为本轮实跑。已校准日期：2026-12-27。
