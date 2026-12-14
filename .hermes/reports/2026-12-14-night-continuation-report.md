# 2026-12-14 夜間接續報告 — 讀近 1 日車道結果 → 修 DSH 收尾鏈 → 備 12-15 D7

VERDICT: PARTIAL
CONSUMED: `2026-12-13-ZP-k3-review.md`、`2026-12-13-ZP-cron-watchdog.md`(12-14 08:59, +887min)、`2026-12-14-ZP-k3-review.md`(12:18)、`2026-12-14-ZP-cron-watchdog.md`(18:07 按點)、`2026-12-14-ZP-daily-content.md`(19:32) | `.hermes/logs/lane-runs.jsonl`(178 行) | `.hermes/logs/lane-status.json` | `.hermes/logs/run-context-ZP-daily-content.json`(12-14 19:26) | DSH `schedule.json` | `docs/assets/2026-12-14/gsc-query-page-28d.csv`
DELIVERED: 推送 `c72d37b7..a2299648` · `scripts/lane-bus.cmd`(解釋器自適應入口) · 契約 STEP -2 升版(5 車道全適用 + 三檔 GSC) · **k3-review 與 cron-watchdog 兩條 DSH prompt 加第 -2 步**(schedule_edit) · cohort 引擎 `<d7` 規則 + pre/post 窗預抓 · AGENTS §0.35.1 觸發層過期更正 · 12-14 三檔 bundle · push-gate 權威時間戳 (push-events) · 本報告
NEXT: 12-15 12:05 k3 與 18:07 watchdog 是「修完後第一次自然輪」的檢驗點；12-15 D7 只會是 MEASURE（data_end < d7），足窗讀數約 12-17

資料來源:
- 車道結果：`.hermes/logs/2026-12-1{3,4}-ZP-*.md`（逐份讀）、`.hermes/logs/lane-runs.jsonl`（178 條；12-14 只有 1 條：`dsh` finish 19:30:52）
- DSH 觸發：`C:\Users\Administrator\.dsh\storages\schedule.json`（五實體 active；12-14 投遞：daily 10:17Z 按點、k3 04:18Z +13m23s、watchdog 10:07Z +0.35s）
- GSC：`docs/assets/2026-12-14/{gsc-property-28d.csv,gsc-page-28d.csv,gsc-query-page-28d.csv,gsc-bundle-manifest.json}`（請求窗 11-16..12-13，**實際數據末日 12-12**）
- 遠端：`origin_ssh/main = a2299648`（本輪已推）

---

## 1. 近 1 日車道實況（先看事實，不聽播報）

| 實體 | 12-13 / 12-14 做了什麼 | 證據鏈狀態 |
|---|---|---|
| **daily-content** | 12-14 早腿（delayed 12-13 投放）改 `CategoryIndustries.tsx` 紙袋行業卡 MOQ 100→10 → `c72d37b7` 已推；18:17 腿 19:26 起跑、19:30 `finish` 寫入 bus 178 行（**第一條真正自足的 DSH 收尾**） | ✅ 完整（run-context + 鎖 + bus + 報告） |
| **k3-review** | 12-14 12:18 交報告 + `independent-verify-2026-12-14.json` | ❌ 無 preflight / 鎖 / bus → `CONTENT_DELIVERED_BUT_BUS_PARTIAL` |
| **cron-watchdog** | 12-14 18:07 按點（+0.35s）交報告 + facts JSON + state v13 | ❌ 無 preflight / 鎖 / bus |
| **weekly-meta** | 12-11 交付，下次 12-18 | ❌ 無 bus |
| **blog-deepfix** | 12-12 交付，下次 12-19 | ❌ 無 bus |

**結論**：內容交付是真的、盤面仍未閉環。12-14 daily 證明「契約 + 腳本」這條路能走通；k3 與 watchdog 兩條還沒走。

## 2. 根因與本輪修法（不再是「提醒一次」）

| # | 根因 | 本輪動作 |
|---|---|---|
| 1 | **watchdog prompt 根本不讀契約**（它的第 -1 步清單沒有 `lane-results-bus-contract.md`）→ 看門狗永遠不知道 STEP -2 | `schedule_edit` 給 watchdog prompt 加「第 -2 步 start/finish」並把契約加進 -1 步第 2 項；k3 prompt 同樣加第 -2 步 |
| 2 | **裸 `python` shim 在車道會話 spawn 失敗**（12-14 daily 報告自述改用 `py -3` 才成功）→ 車道跑了命令、失敗了、就跳過 | 新增 `scripts/lane-bus.cmd`（內建固定解釋器），契約與 prompt 全部改指它；契約明寫「命令失敗先換解釋器再試，跑不了才寫 BUS: UNAVAILABLE」 |
| 3 | 契約寫「5 條車道」但沒點名，k3/watchdog 當成 host 的事 | 契約 STEP -2 明確點名 **daily / weekly / blog / k3-review / cron-watchdog 全適用**，並寫「不跑 finish = 本輪只算 BUS_PARTIAL」 |
| 4 | 12-14 早腿沒收尾 + 鎖泄漏 9h+ | `dsh-lane-bus.py finish` 改用 start 記帳檔的 `started_at` 當 `fired_at`（原本寫 finish 時間，4 小時的輪在盤面上像 1 秒）；鎖陳舊由下輪 preflight 接管（已實測） |
| 5 | daily 同日三檔只交了 query×page | 契約加 `gsc-three-dimension-bundle.py` 指令；本輪補跑 12-14 三檔（見 §3） |
| 6 | AGENTS §0.35.1 仍寫「Windows 是唯一真觸發層」（12-09 已切 DSH） | 加 2026-12-14 事實更新註記（不刪舊文，per §0.34.2 保留史實） |
| 7 | **push 門禁被 CF 重建 check-run 重置**：20:22 實測同一 head 的 CF check-run 在 20:20 建立、20:22 被替換 → `push-gate` 的「上次 push」跟著刷新，10 分鐘窗永遠走不完 | `safe-push.mjs` 成功後寫 `.hermes/logs/push-events.jsonl`（sha + pushed_at）；`push-gate-check.mjs` 優先讀該權威記錄，沒有才回退 CF check-run。當前 head `a2299648` 依 20:20:35 的 CF 觀測時間補種一行（已在 note 註明是保守錨點，實際 push ≈20:19:50） |

> 本輪**沒有**補造任何歷史 bus 行；12-10…12-14 的缺口保持原樣（那是事實）。

## 3. 12-14 GSC 三檔（補齊 P0-002）

| 維度 | 行 | 點擊 | 展示 | 展示加權位次 | 雙方法 |
|---|---:|---:|---:|---:|---|
| property(date) | 27 | 524 | 38,414 | 20.8905 | agree ✅ |
| page | 597 | 530 | 43,077 | 21.7065 | agree ✅ |
| query×page | 3,020 | 70 | 22,028 | 32.0504 | agree ✅ |

請求窗 2026-11-16…2026-12-13，**實際數據末日 2026-12-12**（`ACTUAL_DATA_ENDS_BEFORE_REQUESTED_END`）。
三檔不可互相加減、不算 coverage。

## 4. 12-15 D7 的現實（重要）

- 本輪用 12-14 新檔（data_end 12-12）跑 cohort：**EXP-1208-HUB-4 cohort 68 對**（原 69，丟 3 對、增若干），
  改善 20 / 惡化 14 / 持平 34 → **MEASURE**（`data_end < d7`）。
- 其他兩支：transparent 18 對（1 改善 / 4 惡化）、design-file 4 對（全持平）→ 皆 MEASURE。
- **12-15 當天仍會是 MEASURE**（GSC 晚 2 天，12-15 只能拿到 ≤12-13 資料）。足窗的 D7 讀數落在 **12-17 前後**。
  → 12-15 的正確產出＝技術 16/16 + 方向描述，**不是** SCALE。
- 已預抓 pre 窗（`.hermes/tmp/pre-EXP-1208-HUB-4.csv` 11-10..12-07、`pre-EXP-1212.csv` 11-14..12-11），
  12-15 只需抓 post 窗 + 跑 cohort。
- cohort 引擎 `<7 天 / data_end < d7` 規則已改為一律 MEASURE（原本 <5 天），避免 12-15 提前出方向詞。

## 5. 12-14 預跑一次「乾乾淨淨的 pre/post」讀數（只是方向，MEASURE）

用預抓的 pre 窗（28 天，止 12-07）與 post 窗（12-08..12-12，5 天）跑 EXP-1208-HUB-4：

| 項 | 值 |
|---|---|
| cohort（兩窗都出現的四 hub query×page 對） | **33 對**（比滾動窗的 68 少：post 只有 5 天，很多長尾對未出現） |
| 位次方向 | 改善 24 / 惡化 7 / 持平 2 |
| 展示加權位次 | 43.69 → **37.29**（同 33 對） |
| 展示量 | 1,325 → 430（**窗長不同，不可比**） |
| 決策 | **MEASURE**（data_end 12-12 < d7 12-15） |

這是 12-15 前唯一的「乾淨 pre/post」方向讀數：位次在動，但樣本 33 對、post 僅 5 天、而且 12-08 批是四 hub + 四回鏈同窗的多變量批 → **只作方向，不作結論**。

## 6. 11-30 Q22 與 12-13 戰略 D2 的口徑衝突（請 K3 一句話定案）

- 12-14 daily 的 `c72d37b7`（紙袋行業卡 100→10）依據是 **K3 2026-11-30 Q22「纸袋 10 个起」** + `products.ts` 6/6 SKU `minQuantity: 10`。
- 但 12-13 戰略 §13 仍把 D2「paper-bags 10 vs 100」列為待拍板，k3 12-14 報告也仍列 WAITING_K3。
- 實際剩餘 6 處（`CategoryPillarContent.tsx` L139 的三語 `100 張起印/100枚から/From 100 pcs` + zh 2 / en 1 / ja 1）在產品真值上是 MOQ-100，與 Q22 衝突。
- **建議**：K3 確認「Q22 仍有效 → D2 關閉，剩 6 處可清；或 Q22 已改 → 撤 c72d37b7」。本輪不代拍。

## 7. 下一步（按優先序）

1. **12-15 12:05 / 18:07**：k3 與 watchdog 是修完 prompt 後第一次自然輪 → 看它們是否寫出 bus 行（這是 P0-001 第 7 日驗收的關鍵）。
2. **12-15 D7**：`hub-experiment-live-assert.py` + post 窗 fetch + cohort（EXP-1208-HUB-4），寫 MEASURE。
3. **12-16…12-18**：en catalog PDP / zh rush / zh certificates 單變量批（戰略 §10.1）。
4. **仍等 K3**：D1 posters 三套價、D2（Q22 口徑，見 §5）、D3 ja 無源聲明。
