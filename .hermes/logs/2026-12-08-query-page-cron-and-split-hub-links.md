# 2026-12-08 query×page 定时闭环 + SPLIT 四 PDP 回链执行报告

VERDICT: OK_WITH_DATA_BLOCK — 提示词、数据管线与四页回链已提交、推送、Cloudflare 部署成功并完成生产探针；今日 GSC API 因 SSL 中断未取得新 CSV。
CONSUMED: DeepSeek Harness 12-08 上传执行结果；2026-12-07 query×page 28d CSV 与 slot audit；12-07／12-08 lane-runs、wrapper 与车道报告；K3 已拍板 SPLIT 主承接；2026-12-08 新 manifest 的 NETWORK_FETCH_FAILED。
DELIVERED: 5 个定时提示词文件接入共享 query×page 契约；数据管线固定请求窗口并输出 hash／指标／失败 manifest；host 白名单补 9 条；a2-posters／small-batch-stickers／custom-calendars／food-boxes 的 zh-hk PDP 各增加一个自然回链到已拍板 hub。未改 title、价格、MOQ、交期、canonical、redirect、Blog 或下单 CTA。本批 commit=`b2595edd`，经 `safe-push` 推送；CF Pages check-run=`146967874411` conclusion=success；四个生产 URL 均 200，marker／预期 hub href／锚文本／30 秒 AI 报价／WhatsApp 全部实测存在。
NEXT: 等待下一次自然调度复跑并以 lane-runs／wrapper／当日报告验收；GSC 网络恢复后重新生成 12-08 联合档；四 hub 的 pillar 首屏组件留下一批，不与本批混改。

## 最终交付证据（2026-12-08 复验）

- 本批提交 `b2595edd`；安全入口显示窗口开放（距上次 push 162 分钟），实际远端范围 `f84e9db9..b2595edd`，携带本批与此前未推的 `3bd65bae` 共 2 个 commit；`origin/main` 随后 fetch 对齐到 `b2595edd`。
- 初次探针发生在部署前：四页虽 200 且原 CTA 存在，但 `data-split-hub-link` 与新锚文本均为 false，故当时未称上线。
- CF Pages 后续返回 success 后复验：a2-posters、small-batch-stickers、custom-calendars、food-boxes 全部 `status=200 / marker=true / hub_href=true / label=true / quote_cta=true / whatsapp=true`。
- `.hermes/logs/pdp-first-fix-queue-20261207.json` 已按上述线上事实更新；该队列更新与本最终报告段是 push 后的本地证据补记，未再单独消耗一次 build。

数据来源:
- `docs/assets/2026-12-07/gsc-query-page-28d.csv`，2,729 行、65 点击、20,589 展示；SHA256 `2e8aad22103030377debe3fc8f17bd35707efbaaf7d735c6a14cf4073babc00e`。
- `docs/assets/2026-12-07/slot-audit-28d.json`：52 个重点词；BLOG_SWALLOWS=12、INTENDED_HOLDS=18、SPLIT=6、INTENDED_ABSENT=3、NO_DATA=13。
- `docs/assets/2026-12-08/gsc-query-page-manifest.json`：请求窗口 2026-11-10…2026-12-07；两次 API 拉取均为 `ssl.SSLEOFError`，最终 `status=BLOCKED_DATA_SUPPLY`、`blocked_reason=NETWORK_FETCH_FAILED`；未生成今日 CSV，未回退旧档。
- `GSC数据/` 2026-12-06 全站 28d Excel：542 点击／36,379 展示，窗口 2026-11-07…12-04；与 12-07 API 联合档不是同窗口、同聚合范围，未计算伪覆盖率。
- Git 实证：本轮开始时 HEAD=`3bd65bae`、origin/main=`5641cc47`，本地 ahead 3；上传报告中的“全部已上线”不能替代本会话部署与生产探针。

## 一、为什么这一批这样改

12-07 联合档证明重点词存在真实词页错配，而不是只凭关键词清单猜页面：

| 词 | 联合档事实 | 已拍板主承接 | 本批动作 |
|---|---|---|---|
| 海報印刷 | 总展示 516；a2 PDP 124、posters hub 74 | `/zh-hk/category/posters/` | a2-posters 增加回 hub 自然锚 |
| 貼紙印刷 | 总展示 412；small-batch PDP 131、stickers hub 112 | `/zh-hk/category/stickers/` | small-batch-stickers 增加回 hub 自然锚 |
| 月曆印刷 | 总展示 363；custom-calendars 199、calendars hub 132 | `/zh-hk/category/calendars/` | custom-calendars 增加回 hub 自然锚 |
| 包裝／禮盒 | 按 SPLIT 队列执行 | `/zh-hk/category/packaging/` | food-boxes 增加回 hub 自然锚 |
| 書刊印刷 | Blog 120 展示、books hub 116 | `/zh-hk/category/books/` | 沿用 Harness books hub 批；本批不重复改 |

目标不是“一切只能 PDP”，而是每个带钱词只有一个可直接询价／WhatsApp／邮件联系的主转化 URL。四页仍保留下单路径；没有删 Blog、做 Blog→转化页 canonical／301，或新建近义文章。

## 二、定时任务真实改动

1. `lane-results-bus-contract.md` 新增 §九：每轮先生成并消费当日 query×page manifest／CSV／slot audit；逐词记录 `keyword → actual top URL → intended conversion URL → verdict → bounded action`。
2. daily 每轮先跑管线，再选唯一 bounded task；当日数据非 OK 时不得把旧档包装成新优化批。
3. weekly 按同词、同 URL、同窗口复盘；不得把独立 query 与 page 表拼成联合关系。
4. k3 独立核对实际 top URL 与主转化 URL，不改 src。
5. Blog 只补决策证据与精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。
6. `scripts/lane-git-commit.py` 补入已批准 9 条转化／真值文件白名单，避免自然轮被 host gate 无差别拦截。
7. 已用 `scripts/register-cron-tasks.ps1 -ArtifactsOnly` 再生成 4 条 lane wrapper + watchdog；未创建或修改 Windows Task Scheduler 实体。生成器与全部 `ZP-*.cmd` 均实测纯 ASCII、无空 prompt，引用上述 prompt 路径正确。
8. **新提示词尚未经下一次自然调度实跑**；只能称“配置已落盘”，不能称“定时任务已验证恢复”。

## 三、数据管线改动与今日失败边界

- 固定 `end=run_date-1` 并显式传给 fetcher，避免两个进程跨日产生不同窗口。
- 成功时写 manifest：请求窗口、CSV SHA256、行数、distinct queries／pages、点击／展示、slot verdicts。
- 缺凭据、网络失败或空响应写 `BLOCKED_DATA_SUPPLY`，不 fallback 旧档。
- 无同窗 property 总量时写 `COVERAGE_NOT_COMPARABLE`，不计算伪覆盖率。
- 修正错误分类：网络 SSL 失败现在记 `NETWORK_FETCH_FAILED`，不再因日志含 proxy／key 字样误报 `NO_PROXY_OR_KEY`。
- 今日两次请求均失败，因此没有 12-08 新排名结论；12-07 的 12／18 等数字只是基线，`12→≤3、18→≥26` 是后续管理目标，不是当前成果。

## 四、验收记录

- `python -m py_compile scripts/gsc-query-page-daily.py scripts/lane-git-commit.py`：PASS。
- `npx tsc --noEmit`：PASS。
- `node scripts/check-brand-mentions.mjs --strict`：PASS，A 类 0 命中。
- `node scripts/guards/gsc-leak-guard.js`：PASS。
- `node scripts/guards/title-v5-guard.js`：HARD=0；WARN=4（BAND_FILL 1、FROZEN_FILLER_WORD 2、LONGTAIL_SOURCE 1）。
- `node scripts/guards/title-band-guard.js`：252 槽；存量 <50 一条、>57 零条，不拦。
- `git diff --check`：PASS。
- 编码门禁在精确 pathspec stage 后执行；本批未 stage 其他会话、车道、GSC 锁文件、旧备份或 sitemap 改动。

## 五、仍需证据的后续

- commit、push、Cloudflare 部署与四个生产 URL 探针须另行记录实际结果。
- 下一轮 daily／weekly／Blog／k3 的自然运行结果须由 lane-runs、wrapper 和当日报告共同证明。
- GSC 数据供给恢复后才生成 12-08 联合档；不得用 12-07 或 12-06 Excel 冒充今日新数据。
- 四 hub 挂载 pillar 首屏组件属于下一批，不混入本次单变量回链实验。
