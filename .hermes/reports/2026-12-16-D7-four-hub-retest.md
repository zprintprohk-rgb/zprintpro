# 2026-12-16 · P0-003 四 hub D7 复测（EXP-1208-HUB-4）· 结论 MEASURE

VERDICT: MEASURE
CONSUMED: `docs/assets/2026-12-15/gsc-bundle-manifest.json`（窗口 11-17..12-14，**实际数据末日 12-13**）| `docs/assets/2026-12-15/gsc-query-page-28d.csv`（3,027 行 / 72 点击 / 22,226 展示）| `.hermes/tmp/pre-EXP-1208-HUB-4.csv`（部署前 28 天：11-10..12-07，2,881 行）| `.hermes/tmp/post-EXP-1208-HUB-4.csv`（部署后 6 天：12-08..12-13，1,259 行）| `scripts/cohort-experiments.json`（EXP-1208-HUB-4 口径冻结：四 hub category URL、D7=12-15、多变量批）
DELIVERED: 技术断言 16/16 PASS · 干净 pre/post cohort（34 对）· 滚动窗 cohort（68 对）· 机器可读 JSON：`.hermes/reports/2026-12-16-D7-EXP-1208-HUB-4.json` + `.hermes/reports/2026-12-16-cohort-*.json`
NEXT: 真正决策级 D7 窗口要等 data_end ≥ 2026-12-15（约 12-17 出数据）；D14=12-22 复测（data_end≈12-20）；**本轮到点仍写 MEASURE，不 SCALE**

数据来源:
- GSC query×page：`docs/assets/2026-12-15/gsc-query-page-28d.csv`（API 窗口 11-17..12-14；实际数据末日 12-13）
- 部署事实：`87753d70`（四 hub 首屏直答条）+ `b2595edd`（四 PDP→hub 回链），2026-12-08
- 口径：`scripts/same-query-same-page-cohort.py`（冻结 cohort，双方法复算；预抓 pre 窗 + 现抓 post 窗）
- 线上：`scripts/hub-experiment-live-assert.py` 2026-12-16 18:2x（16 条断言，HTTP 200 + 正文 ≥20KB）

---

## 1. 技术半（独立于排名）

`python scripts/hub-experiment-live-assert.py` → **PASS 16 / FAIL 0 / INVALID 0**：

- zh-hk posters / stickers / calendars / packaging 首屏 `data-hub-first-answer="<slug>"`：4/4
- zh-hk a2-posters→posters、small-batch-stickers→stickers、custom-calendars→calendars、food-boxes→packaging 回链：4/4
- en / ja 四个 hub **无**该属性（单变量护栏）：8/8

## 2. 数据半（同词同页，只描述）

### 2.1 部署前 28 天 vs 部署后 6 天（干净 pre/post）

| 项 | 值 |
|---|---|
| cohort（两窗都出现的四 hub query×page 对） | **34 对** |
| 位次方向 | 改善 24 / 恶化 8 / 持平 2 |
| 展示加权位次 | 43.75 → **37.64**（同 34 对） |
| 展示量 | 1,328 → 496（**窗长不同，不可比**） |
| 消失/新增对 | 40 / 11（**消失是 post 窗只有 6 天的产物，不是路由退化**） |
| 决策 | **MEASURE**（`data_end 12-13 < D7 12-15`） |

### 2.2 滚动 28 天窗（12-08 档 vs 12-15 档）

| 实验 | cohort | 改善/恶化/持平 | 展示加权位次 | 决策 |
|---|---:|---|---|---|
| EXP-1208-HUB-4 | 68 | 21 / 15 / 32 | 43.85 → 42.29 | MEASURE |
| EXP-1212-TRANSPARENT | 17 | 1 / 3 / 13 | 23.00 → 23.77 | MEASURE（D7=12-19 未到） |
| EXP-1212-DESIGN-FILE-ZH | 4 | 0 / 1 / 3 | 16.34 → 16.94 | MEASURE（D7=12-19 未到） |

> 滚动窗两档重叠 ~26 天 → 展示增量受窗口位移污染；**位次才是 D7 前可用信号**。

## 3. 为什么是 MEASURE（不是 HOLD / SCALE）

1. **窗口未到 D7**：GSC 发布滞后 2 天，12-15 当天能拿到的最新数据只到 12-13；`data_end < d7` 硬规则 → MEASURE。
2. **多变量批**：四 hub 首屏直答 + 四 PDP 回链同窗，只判方向，不做单变量因果。
3. **外部干扰**：2026-12-08 December spam update（1d4h）与部署同窗，仅作注释。
4. **干净 pre/post 的消失对 40** 是窗长差异（28d vs 6d），不能读成路由退化；真正的 `FIX_SIGNAL` 要等足窗。

## 4. 下一步

- **12-17 前后**：再取一次 data_end ≥ 12-15 的 GSC 档 → 用同 34 对（或足窗 69 对）重跑，才有资格谈 HOLD/SCALE。
- **12-19**：EXP-1212-TRANSPARENT / EXP-1212-DESIGN-FILE-ZH 复测（transparent 已有独立验收待做；design 的 meta+正文同批 = 永久 confounder）。
- 只有 **ZP-k3-review** 能把本表翻成 SCALE；本报告不预称排名改善。
