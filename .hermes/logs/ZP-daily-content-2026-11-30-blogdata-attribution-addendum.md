# ADDENDUM（非车道报告）— 2026-11-30 ZP-daily-content 提交内的 blog-data doujin 价格口径改动归属

> **本文件不是车道报告**。当日权威车道报告 = `.hermes/logs/2026-11-30-ZP-daily-content.md`（run `ZP-daily-content-20261130T182254-22780`，VERDICT PARTIAL，pushed `3aa9895b`），本文件**不覆盖、不改写**它，只补两件事：① 该提交里 **2 个 blog-data 文件的实际改动内容与归属**（权威报告的 DELIVERED 只写了 `src/lib/seo.ts`）；② 本会话（重复投递的 GUI 提醒会话）的 GSC 双方法复算与带钱词分层证据。
>
> 写入时间：2026-11-30 18:2x（+08）· 作者：DSH GUI 会话（schedule reminder 重复投递，**未持有** `.hermes/locks/lane.lock`）· 状态：**未提交**（当日 host 收尾已于 18:22:28 结束，本文件留给下一自然轮/人工提交）

---

## 0. 一句话

当日 18:22:09 的 host 收尾 commit `49e82f74`（消息 = `cron(ZP-daily-content): lane 产物自动提交`）实际包含 **3 个文件**：`src/lib/seo.ts`（headless 车道自己做的纸袋 MOQ 元数据批）+ `src/data/blog-data/en.json` + `src/data/blog-data/zh-hk.json`（**本 GUI 会话 18:21:50/18:21:56 写入、尚未提交的 doujin 价格口径批，被白名单顺手卷入**）。3 个文件已在 `3aa9895b` 推到 `origin/main`。总线 `files` 字段记录完整（3 个文件），但**报告正文只声明了 seo.ts**，故补此归属记录。

---

## 1. 事实链（可机器复核）

| 时刻 (+08) | 事件 | 证据 |
|---|---|---|
| 18:17:02 | 车道 preflight 生成 run-context，持锁 pid 43740，key `baad1ec53a24018c` | `.hermes/logs/run-context-ZP-daily-content.json` |
| 18:20:25 | `src/lib/seo.ts` 被改（paper-bags 三语 title/desc MOQ 100→10） | 文件 mtime；commit `49e82f74` diff |
| 18:21:50 / 18:21:56 | 本会话写 `en.json` / `zh-hk.json`（doujin 价格口径，8 处） | 文件 mtime；commit `49e82f74` diff |
| 18:22:09 | host 收尾 commit `49e82f74` = seo.ts + en.json + zh-hk.json（3 文件，+8/−8） | `git show --stat 49e82f74` |
| 18:22:28 | 报告 commit `3aa9895b`（含车道报告 + watchdog 日志 + 本会话临时复算 JSON + blog-12seg checklist） | `git show --stat 3aa9895b` |
| 18:22:54 | 总线记录：PARTIAL / `files`=3 / `pushed`=true / head `3aa9895b` | `.hermes/logs/lane-runs.jsonl` 末行 |

**结论**：本会话是同一 occurrence（`schedule-9a8c0290…`，18:17）的**第二个执行者**（GUI 提醒投递 + Windows 车道 headless 并行）。车道侧不知情地卷入了在途改动；这不是内容缺陷，是**并发归属缺陷**（与 11-29 `git add -A` 误捆同族，只是这次"误捆方"是 host 白名单而不是 `-A`）。

---

## 2. 被卷入的 blog-data 改动（8 处 / 4 篇）

依据：`FIX-20261126-DOUJIN-SEMANTIC-FIX`（READY, owner=daily, prio 90）approval_gate ①「zh/en 页不得出现 `¥7,500` 字面」（K3 10-30 #5）+ audit `B10–B13` 锚点；write_scope 明含 `src/data/blog-data/{zh-hk,en}.json（doujin 相关 blog 段落）`；渲染侧 doujinshi-printing 已于 11-27 D2-C 转 quote-only（PdpPurchaseButtons = 「按規格報價」），故"報價確認"口径与线上 PDP 行为一致。**未新增任何数字、未改 title/meta、未改 ja（ja 的 `¥7,500〜/注文` 为合规订单起价，保持不动）**。

| # | 文件 / slug | before | after |
|---|---|---|---|
| 1–2 | `en.json` `doujin-circle-printing-guide`（Quick Answer + How pricing works，2 处同串） | `from ¥7,500 per copy` | `priced per specification and quantity — confirmed in your quote` |
| 3 | `en.json` `comiket-printing-prep-guide`（FAQ 答案） | `starts at ¥7,500 per copy` | `is priced per specification and quantity — confirmed in your quote` |
| 4 | `en.json` `comiket-printing-prep-guide`（价格表 cell） | `from ¥7,500/copy` | `quoted per order` |
| 5 | `zh-hk.json` `doujin-circle-printing-guide`（Quick Answer） | `單價 每本 ¥7,500 起（產品頁價格表口徑…）` | `單價 按規格與數量報價確認（按頁數／部數／規格浮動，報價時確認）` |
| 6 | `zh-hk.json` `doujin-circle-printing-guide`（價格點計段） | `單價按產品頁價格表 每本 ¥7,500 起。` | `單價 按規格與數量報價確認。` |
| 7 | `zh-hk.json` `comiket-printing-prep-guide`（Quick Answer） | `價格帶以產品頁牌價為準：¥7,500／部〜` | `價格按規格與數量報價確認` |
| 8 | `zh-hk.json` `comiket-printing-prep-guide`（价格表 cell） | `¥7,500／部〜` | `按規格報價` |

### 2.1 静态验收（本会话实跑）

| 项 | 结果 |
|---|---|
| `JSON.parse`（en / zh-hk / ja） | OK；键数 en 102 / zh-hk 101 / ja 101（**改前后一致**） |
| `¥7,500` 计数 | en **0**、zh-hk **0**、ja 4（合规订单起价，不动） |
| 新串计数 | en「priced per specification and quantity…」3 处；「quoted per order」1 处；zh「按規格與數量報價確認」3 处 |
| `node scripts/check-encoding.js` | exit 0（另做字节检查：无 BOM、无 CRLF；en 1,256,259 B / zh-hk 1,258,351 B） |
| `node scripts/guards/blog-data-integrity-guard.js` | exit 0（3 语 JSON 严格校验全过） |
| `node scripts/check-regression-guard.js --commit` | **🔴 0** / 🟠 653 / 🟡 1291（全部 shadow，exit 0）；门童 #15/#16/#17/#18/#19/#20/#30 均 0 命中 |
| `npx tsc --noEmit` | exit **0**（无类型错误） |

### 2.2 线上验收

| 项 | 结果 |
|---|---|
| 改前基线（2026-11-30 18:2x） | 4 个 URL 各 200，`7,500` 各 **4 次**（2 处正文 + RSC 副本） |
| push 后复探（`3aa9895b` 已进 origin/main） | 仍为旧串（4 次）→ **CF Pages build 未完成** |
| `online_verify` | **PENDING**，由 `2026-12-01 12:05 ZP-k3-review` 独立复探 4 URL（en/zh × doujin-circle / comiket-prep）后翻转；本会话不自翻 PASS |

---

## 3. GSC 证据更新（A 段 · 双方法复算）

**导出档**：`GSC数据/24小时三站点汇总数据zprintpro.com-Performance-on-Search-2026-11-28.xlsx`、`7天…2026-11-28.xlsx`、`28天…2026-11-28.xlsx`（导出时间 2026-11-28 03:38–03:39）。**无 2026-11-29 / 11-30 导出** → 本轮不生成新 baseline，不用旧档冒充当日读数（契约 §八.8）。

| 窗 | 数据窗 | 行 | 点击 | 展示 | CTR | 展示加权排名 |
|---|---|---:|---:|---:|---:|---:|
| 24h | 2026-11-27T01:00 → 2026-11-28T00:00 | 24 | 16 | 1,204 | 1.3289% | 21.1145 |
| 7d | 2026-11-19 → 2026-11-25 | 7 | 127 | 10,253 | 1.2387% | 25.3679 |
| 28d | 2026-10-29 → 2026-11-25 | 28 | 544 | 33,312 | 1.6330% | 18.3190 |

- **方法一**：`.hermes/logs/gsc-2026-11-28-four-window-analysis.json`（pandas 读 6 表，`dual_read` = MATCH）。
- **方法二**（本会话独立复算）：bundled python + openpyxl 直读 3 个 workbook 的「图表」sheet，逐行累加 clicks/impressions、排名按展示加权 → 与上表**四位一致 MATCH**（明细 `.hermes/logs/tmp-gsc-recount-2026-11-30.json`）。
- **口径纪律**：24h 只作预警（数据日 11-27，16 点击样本小）；7d 看风险（11-19→11-25）；28d 看方向。`window_math` 判 11-28 导出 = `usable_for_verdict: 7D`（28d 变更后覆盖 64.3%）→ **不出 SCALE/HOLD/FIX/STOP**。
- **缺行**：95 条带钱词中 18 条在 11-28 档无可见行 = `NO_VISIBLE_QUERY_ROW_NOT_ZERO`（zh-hk 2 / en 11 / ja 5），**不当 0**。

## 4. 带钱词分层（B 段，11-28 28d 档，同一口径 all-country）

| 层 | 定义 | 行数 | 点击 | 展示 | 说明 |
|---|---|---:|---:|---:|---|
| **G1** | pos ≤ 10.5 | 24 | 8 | 707 | 先保有效点击（当日 CTR 1.13%） |
| **G2** | 10.5 < pos ≤ 16 | 8 | 2 | 363 | 定主 URL / 承接校正 |
| G3 | 16 < pos ≤ 25 | 13 | 4 | 927 | 只诊断 + 现有页增强 |
| G4 | pos > 25 | 32 | 2 | 2,619 | 只诊断，不新建 doorway |
| — | 无可见行 | 18 | — | — | NOT_ZERO |

**G1 零点击池（按展示降序，前 8）**：`食品包裝印刷` zh 167/0/9.78 · `doujinshi printing` en 64/0/10.3 · `即日急件` zh 46/0/8.98 · `ステッカー 小ロット` ja 44/0/8.32 · `ステッカー印刷 小ロット` ja 35/0/10.06 · `a2 印刷 即日` zh 34/0/5.82 · `戶外可移貼紙` zh 21/0/9.62 · `透明貼紙印刷` zh 20/0/4.75。

**与本批相关的一条 query×page 证据**（`GSC数据/gsc-query-page-28d-freshest-api-2026-11-26.csv`，28d 数据日 11-26，仅方向）：`/zh-hk/blog/doujin-circle-printing-guide/` 10 行合计 40 展示 0 点击，其中 `同人誌印刷` pos **4.0**/6 imp、`同人本印刷` pos **2.75**/2、`同人誌 印刷` pos **4.25**/4 —— 该页在首頁位带却零点击，而其 Quick Answer 当时给香港读者的是 **JPY** 单价；`en doujinshi printing`（64 imp）实际落 `/en/product/doujinshi-printing/`（57 imp/0 clk/pos 10.25），PDP 已 quote-only → 本批只清 blog 层残基。**样本 n<30 = DIRECTIONAL_ONLY，不作因果结论。**

---

## 5. 并发缺陷记录（PROPOSE_ONLY，供账本/规则改进）

1. **形态**：同一 schedule occurrence 被投递两次（GUI 提醒会话 + Windows 车道 headless），两个执行者对同一 `lane|day` 并行。GUI 会话**没有** preflight、**没有** `lane.lock`，因此现有锁机制对它零约束。
2. **后果**：GUI 会话的在途 `src/` 改动被车道 host 收尾白名单卷入并推送，报告却只声明另一文件 → **报告与提交不一致、归属缺失**；同时车厢式提交把两个互不相关的单变量批（纸袋 MOQ 元数据 / doujin 价格口径）绑进同一个 build，削弱单变量归因。
3. **建议（待 K3 拍板，未自行落地）**：
   - a. 提醒投递到交互会话时，强制 `duplicate_delivery=true` 标记：该会话默认**只读证据模式**（GSC/分层/诊断），禁止写 `src/`；仅在它持有 `lane.lock` 时可写。
   - b. host 收尾前比对「本 run 自己声明的 write log」与「白名单内 dirty 文件」，出现白名单内**未声明**文件时改为 `部分提交 + 记 UNATTRIBUTED_FILE`，而不是静默全卷。
   - c. 同一 build 内要求 commit message 列出全部文件与所属任务卡，避免两个单变量批共窗。
4. **不做**：不回滚、不改写 `49e82f74` / `3aa9895b` / 车道报告 / 总线；不改 `ALLOWED_PATHS`（契约 §7.4.3 禁自行扩权）。

---

## 6. 数据来源

```
- 结果总线: .hermes/logs/lane-runs.jsonl 末行 ZP-daily-content-20261130T182254-22780 (PARTIAL, files=3, pushed=true, head 3aa9895b)
- 车道报告: .hermes/logs/2026-11-30-ZP-daily-content.md (18:22, 仅声明 seo.ts)
- commit: 49e82f74 (3 files: seo.ts + en.json + zh-hk.json) / 3aa9895b (report commit); origin/main HEAD == HEAD == 3aa9895b
- GSC: GSC数据/{24小时,7天,28天}三站点汇总数据zprintpro.com-Performance-on-Search-2026-11-28.xlsx (图表 sheet 权威)
         .hermes/logs/gsc-2026-11-28-four-window-analysis.json (方法一) / .hermes/logs/tmp-gsc-recount-2026-11-30.json (方法二 openpyxl 复算)
         .hermes/logs/gsc-2026-11-28-money-keyword-baseline-delta.json (95 词分层) ; GSC数据/gsc-query-page-28d-freshest-api-2026-11-26.csv (query×page 方向)
- 拍板/审计: K3 2026-10-30 #5 (¥7,500 = 订单起价; zh/en 不得出现字面) ; FIX-20261126-DOUJIN-SEMANTIC-FIX approval_gate ① + write_scope
            .hermes/logs/audit-20261126-doujin-semantic-sweep.md B10–B13 ; 11-27 D2-C (doujinshi-printing quote-only)
- 门禁: check-encoding / guards/blog-data-integrity-guard / check-regression-guard --commit / npx tsc --noEmit (本会话实跑, 全 0 red)
- 校准状态: 🟡 静态校准（源串 + JSON + 门禁 + tsc 已完成；线上 CF build 未完成，online_verify PENDING）
- 撤回/更正: 无数据撤回。一条归属更正：commit 49e82f74 的 2 个 blog-data 文件由本 GUI 会话写入，不属 headless 车道计划内交付。
```

*ADDENDUM end. 本文件不参与 lane verdict 判定；当日 verdict 以 `.hermes/logs/2026-11-30-ZP-daily-content.md` 的 `VERDICT: PARTIAL` 为准。*
