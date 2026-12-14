# 2026-12-13 · 固定同词同页决策表（P1-007）+ 12-15 / 12-19 复测运行手册

VERDICT: PARTIAL
CONSUMED: `重要文件/2026-12-13-three-site-money-keyword-ranking-and-next-stage-strategy.md` §10.1/§11 | `docs/assets/2026-12-08/gsc-query-page-28d.csv` | `docs/assets/2026-12-13/gsc-query-page-28d.csv` + `gsc-bundle-manifest.json` | `docs/assets/2026-12-13/hub-experiment-same-query-page-comparison.csv`（战略 69 对基线）| `scripts/cohort-experiments.json`
DELIVERED: `scripts/cohort-experiments.json`（实验注册表，口径冻结）· `scripts/same-query-same-page-cohort.py`（复测引擎，selftest 6/6）· `scripts/hub-experiment-live-assert.py`（线上技术断言，16/16 PASS）· 三份 cohort JSON · 本决策表
NEXT: 12-15 D7 跑两条命令（§5）；12-19 同法跑 transparent / design-file-specs；SCALE 只能由 ZP-k3-review 签

数据来源:
- GSC query×page 档：`docs/assets/2026-12-08/gsc-query-page-28d.csv`（部署前档）与 `docs/assets/2026-12-13/gsc-query-page-28d.csv`（实际数据末日 **2026-12-10**）
- 线上断言：2026-12-13 11:0x 直连 `zprintpro.com`（经 127.0.0.1:7890），16 条全 PASS、INVALID 0
- 分析引擎：`scripts/same-query-same-page-cohort.py`（双方法复算，三份输出 `methods_agree: true`）

---

## 1. 为什么要固化成引擎（不是再手搓一份 CSV）

战略 §11.3 已写明：12-08→12-12 的同词同页变化「只能描述，不能判因果」。但**每次手搓对比**时，
「哪些 pair 算同一对、新行怎么排除、位次怎么合、窗口差多少」这些口径会漂移，于是同一实验两次复测
可以得出不同结论。本批把口径写死成代码 + 注册表：

| 口径 | 冻结方式 |
|---|---|
| cohort | 基线档与当前档**都存在**的 (query, page) 对，且属实验 locale + page 集合；新行不参与增量 |
| 消失行 | 单列 `lost_pairs`；>20% 直接判 `FIX_SIGNAL`（路由/索引可能退化），绝不当改善 |
| 位次 | 两侧各算 `Σ(position×impressions)/Σimpressions`，不是行平均 |
| 双方法 | A=逐 pair 聚合，B=先按 query 聚合再求和；不一致 → `INVALID`，不读方向 |
| 决策词 | 只有 `MEASURE / HOLD / FIX_SIGNAL / STOP_SIGNAL`；**SCALE 脚本永不输出**，须 k3 签字 |
| 窗口 | `当前档实际数据末日 − 部署日`；<5 天一律 `MEASURE` |

**独立复现验证**：引擎对 `EXP-1208-HUB-4` 算出的 cohort = **69 对**，与战略 §11.3 的 69 对完全一致
（zh-hk query×page 交集 ∩ 四个 hub 类目 URL）。这是对战略口径的一次外部校验，不是自证。

## 2. 当前读数（滚动 28 天档，仅描述）

| 实验 | cohort | 新增/消失 | 改善/恶化/持平 | 基线 → 当前（同 cohort 展示 / 点击 / 加权位次） | 决策 |
|---|---:|---|---:|---|---|
| EXP-1208-HUB-4（四 hub 首屏直答） | 69 | +6 / −2 | 16 / 13 / 40 | 1,263 → 1,407 / 1 → 1 / 43.83 → 43.29 | **MEASURE** |
| EXP-1212-TRANSPARENT（透明貼紙 G1） | 18 | +0 / −0 | 1 / 3 / 14 | 144 → 138 / 0 → 0 / 23.86 → 23.80 | **MEASURE** |
| EXP-1212-DESIGN-FILE-ZH（文件規格重寫） | 4 | +0 / −0 | 0 / 1 / 3 | 18 → 17 / 0 → 0 / 16.34 → 16.65 | **MEASURE** |

**必须同时念的三条边界**：
1. 这是**滚动窗**（两档 28 天重叠约 26 天）→ 展示增量被窗口位移污染，**位次才是可用描述信号**。
2. 数据末日 12-10，对 12-08 部署只有 2 天、对 12-12 部署是 **−2 天**（部署后数据尚未产生）。
3. 12-08 批是**多变量**（四 hub × 直答条 + 四条 PDP→hub 回链同窗），且 12-08 撞 December spam update（1d4h）→ 只判方向，不讲单变量因果。

## 3. 线上技术断言（12-15 的「另一半」）

`scripts/hub-experiment-live-assert.py` → **PASS 16 / FAIL 0 / INVALID 0**（2026-12-13 11:0x）：

| 断言组 | 内容 | 结果 |
|---|---|---|
| 正样本 ×4 | zh-hk posters / stickers / calendars / packaging 首屏含 `data-hub-first-answer="<slug>"` | 4/4 PASS |
| 正样本 ×4 | zh-hk a2-posters→posters、small-batch-stickers→stickers、custom-calendars→calendars、food-boxes→packaging 的 href 在位 | 4/4 PASS |
| **负样本 ×8** | en / ja 四个 hub **不得**出现该属性（12-08 批只做 zh-hk，防越界） | 8/8 PASS |
| 有效性 | HTTP 200 + 正文 ≥20KB 才算有效；否则 INVALID，既不记 PASS 也不记 FAIL | 0 INVALID |

这是**技术在位**，不是排名结论。战略 §10.1 要求 12-15 把「技术验证」与「GSC 方向」分开写，本批已把两半都做成可重复命令。

## 4. 决策词定义（与战略 §11.2 对齐，脚本强制）

| 词 | 触发条件（代码里） | 谁能输出 |
|---|---|---|
| `MEASURE` | 窗口 <5 天、双方法一致但方向混杂、或多变量批 | 脚本自动 |
| `HOLD` | 方向一致改善（improved ≥ 3 且 > degraded×1.5），但多变量 → 只记方向 | 脚本自动，k3 确认 |
| `FIX_SIGNAL` | 基线 pair 消失 >20%（路由/索引可能退化） | 脚本自动 |
| `STOP_SIGNAL` | 方向一致恶化（degraded ≥ 3 且 > improved×1.5） | 脚本自动 |
| `SCALE` | **脚本永不输出**；须 k3 在技术验收 + 方向一致 + 无路由退化三者齐备后签字 | ZP-k3-review |

## 5. 12-15 / 12-19 运行手册（照抄即可）

```bash
# ① 技术半：线上断言（D7 当天再跑一次，证明测量窗内没有并发改动）
python scripts/hub-experiment-live-assert.py

# ② 数据半：先拉「部署前 28 天」与「部署后至今」两段不重叠的窗（避免滚动窗污染）
#    pre 已 2026-12-14 预抓（.hermes/tmp/ 已 gitignore，可重抓同命令复现）：
#    pre-EXP-1208-HUB-4.csv = 窗 2026-11-10..2026-12-07（2,881 行）
#    pre-EXP-1212.csv       = 窗 2026-11-14..2026-12-11（3,035 行）
python scripts/fetch_gsc_data.py --days 28 --end 2026-12-07 --dimensions query,page --out .hermes/tmp/pre-EXP-1208-HUB-4.csv
python scripts/fetch_gsc_data.py --days 3  --end <data_end>  --dimensions query,page --out .hermes/tmp/post-EXP-1208-HUB-4.csv

# ③ 跑 cohort（--data-end 必填，post 档没有 manifest；数据末日 2026-12-14 时为 12-12）
python scripts/same-query-same-page-cohort.py --experiment EXP-1208-HUB-4 \
  --baseline .hermes/tmp/pre-EXP-1208-HUB-4.csv \
  --current  .hermes/tmp/post-EXP-1208-HUB-4.csv --data-end <data_end>

# ④ 12-19 同法：EXP-1212-TRANSPARENT / EXP-1212-DESIGN-FILE-ZH（后者的 confounder 必须写进报告：
#    meta description 与正文同批改动 → 永不能宣称单变量因果）
```

**2026-12-14 实测校准**：GSC 数据末日比"昨天"晚 2 天（12-14 采样 → 末日 12-12）。故 **12-15 当天跑 D7 只能拿到 ≤12-13 的数据，
按 `data_end < d7` 规则依旧是 `MEASURE`；真正的 D7 足窗读数落在 data_end ≥ 2026-12-15 的那天（约 12-17）**。

**门禁（缺一不签）**：技术 16/16 PASS · 双方法 `methods_agree=true` · `lost_pairs` ≤20% · 窗口 ≥D7 ·
报告里写清 confounders · 只有 k3 能把 `HOLD` 翻成 `SCALE`。

## 6. 本轮不做（避免提前叠变量）

- 不在 12-15 前改四个 hub 的 title / snippet / 价格 / MOQ。
- 不在 12-19 前再动 transparent-stickers 与 design-file-specs。
- 不为任何 query 变体新建落地页（战略 §9.1：不为每个 fan-out 变体造页）。
- 不把 `MEASURE` 读成「没效果」，也不把滚动窗展示增长读成「排名提升」。
