# 2026-12-22 · P2-1 zh 大词信息架构重构（海報／印海報／貼紙印刷／宣傳單張）— 第一批：hub 证据卫生

> 基准：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` §5 P2-1「zh 大词信息架构重构（海報/印海報/貼紙印刷/宣傳單張）：单一主承接 + 规格对比表 + 价格梯度 + FAQPage + hub-spoke 内链——整页竞争力，不是写满标题」

---

## 1. 结论先行

| 项 | 结果 |
|---|---|
| Commit | `d1f45c30`（fix(hubs): P2-1 zh 大词 hub 证据卫生；1 文件 +14/−14） |
| Push | `528300dc..d1f45c30` main → main（`scripts/safe-push.mjs`，门童全绿；push 时间 2026-12-22T11:07:24Z） |
| CF Pages | ⏳ **部署待确认**：push 后 45+ 分钟 `verify-deploy` 仍报 `CF Pages: in_progress`（run 157591581095），live 页仍为旧版；其后 GitHub API 触发 rate-limit 无法继续查询。**线上探针待构建完成后复跑**（脚本已备好） |
| 类型检查 | `npx tsc --noEmit` exit 0 |

**数据来源**:
- `.hermes/logs/commercial-truth-decisions-2026-11-13.json` — **CT-D1**（posters `orders_satisfaction_weathering`: DELETE unsourced statistics and weathering-life guarantees）+ **CT-D2**（stickers_and_flyers `statistics`: DELETE unsourced orders, average delivery, satisfaction, customer ratios）（2026-12-22 读数）
- `docs/assets/2026-12-20/zh-hk-money-keyword-page-map.csv`（2026-12-20）— 海報印刷 508 imps 主承接 a2-posters 127@33.5 / category/posters 83@52.46；印海報 416；貼紙印刷 316 主承接 category/stickers 121@46.18；宣傳單張印刷 287 主承接 category/flyers 157@34.67
- `.hermes/tmp/p21b-*.html`（12-22 线上快照）— 三 hub 页可见无源统计
- 校准状态：**源码已校准（commit d1f45c30）；线上探针 PENDING_DEPLOY**

---

## 2. 4 大词族承接图谱（12-20 数据）与 P2-1 判断

| 词族 | 展示 | 主承接（观测） | rec 主承接 | 现状判断 |
|---|---:|---|---|---|
| 海報印刷 | 508 | a2-posters PDP 127@33.5；blog poster-printing-guide 104@38.0；retail-shop 87@48.3；category/posters 83@52.5 | `/zh-hk/category/posters/` | hub 已有 2 表 + FAQPage 12 Q + 4 blog 链；**分流严重**（PDP+3 blog）—— 整页竞争力仍未起来 |
| 印海報 | 416 | a2-posters 96@27.5；category/posters 76@50.3；retail-shop 67@43.4；首页 65@36.2 | `/zh-hk/category/posters/` | 同上（首页也吃 65 展示） |
| poster 印刷 | 344 | a2-posters 78@33.4；category/posters 75@29.7；retail-shop 61@37.4；poster-printing-guide 60@23.6 | `/zh-hk/category/posters/` | 同上 |
| 貼紙印刷 | 316 | category/stickers 121@46.18；small-batch-stickers 99@28.34；sticker-guide 71@55.8 | `/zh-hk/category/stickers/`（已持有） | hub 已是主承接；FAQPage 21 Q；待提位次 |
| 宣傳單張印刷 | 287 | category/flyers 157@34.67；a4-flyers 64@53.1；a5-flyers 42@56.8 | `/zh-hk/category/flyers/`（已持有） | hub 已是主承接；FAQPage 12 Q |

审计（`.hermes/tmp/p21b-audit.py`）：三 hub 均有 `规格对比表`（tables 2）、`FAQPage` schema（12 / 21 / 12 题）、`hub-spoke` 链接（posters ↔ poster-printing-guide / retail-shop / real-estate ; flyers ↔ restaurant-opening / real-estate / a5-vs-a6 ; stickers ↔ sticker-guide 等）。

**本轮切入点**：结构件（表 / FAQPage / 内链）已在，但三 hub 的 socialProof / quickAnswer 仍带 **CT-D1/D2 明令删除的无源统计/保证** —— 属于「整页竞争力/证据」的直接扣分项，先行清理；更深的主承接归一与价格梯度扩展留下一批。

---

## 3. 改了什么（`d1f45c30`，`src/data/category-conversion-blocks.ts`，zh-hk 三 hub）

### 3.1 stickers zh-hk（CT-D2）

| 位置 | 修前 | 修后 |
|---|---|---|
| quickAnswer「貼紙印刷最快幾日有貨？」 | `常規 2-3 天交貨，平均出貨 2.3 天，加急可聯絡 WhatsApp 安排，累計 4820+ 訂單實證。` | `常規 2-3 天交貨，加急可聯絡 WhatsApp 安排，急件時效以報價確認為準。` |
| socialProof #1 | `stat: 4820+` / `累計訂單 真實客戶信賴` | `stat: 30 秒` / `AI 即時報價，免註冊` |
| socialProof #2 | `stat: 2.3 天` / `貼紙平均出貨速度` | `stat: 1 小時` / `免費數碼打稿（時效以報價確認）` |
| orderFlow step 5 | `廠房直接印刷，平均 2.3 日出貨` | `廠房直接印刷，出貨時效以報價確認` |

### 3.2 flyers zh-hk（CT-D2）

| 位置 | 修前 | 修后 |
|---|---|---|
| socialProof #1 | `stat: 4820+` / `香港累計訂單，餐飲零售樓上舖都用` | `stat: 30 秒` / `AI 即時報價，免註冊` |

### 3.3 posters zh-hk（CT-D1）

| 位置 | 修前 | 修后 |
|---|---|---|
| socialProof #1 | `stat: 4820+` / `香港累計訂單，展覽活動、零售餐飲都幫襯` | `stat: 30 秒` / `AI 即時報價，免註冊` |
| socialProof #3 | `stat: 2-3 年` / `防 UV PVC 戶外海報日曬雨淋唔褪色`（weathering guarantee） | `stat: 18:00` / `即日急件每日截單（截稿與送達以報價確認）` |
| socialProof #4 | `stat: 95%+` / `Pantone 專色匹配，品牌色一致有保證` | `stat: ICC` / `ISO 12647 色彩管理，專色可選` |

未改：title / H1 / URL / 其他 locale / 对比表里的价格与规格。

---

## 4. 验证状态

- 本地：`npx tsc --noEmit` exit 0；pre-commit 门童 0 red；编码/繁体通过。
- 线上：**PENDING** — push `d1f45c30`（2026-12-22T11:07:24Z）后 CF Pages 构建长期 `in_progress`（19:51 HKT live 仍为旧版：`4820` 仍在）；GitHub API 随后 rate-limit（403），`verify-deploy` 无法继续读状态。
- 探针已备好：`.hermes/tmp/verify-p21-hubs-online-20261222.py`（3 检查项：posters / stickers / flyers 的旧无源统计归零 + 新 stat 在场）。构建完成后复跑。

---

## 5. 下一步（P2-1 续 + P2 余项）

- **P2-1 下一批**（待 P2-1 第一批 live 验证后）：① 海報族「单一主承接」——`a2-posters` PDP(127) + blog `poster-printing-guide`(104) + `retail-shop-poster`(87) 的链接锚文本/上下文向 `category/posters` 归一（不改 canonical）；② 三 hub 的「价格梯度」模块扩展（现仅 quickAnswer/对比表零散价，缺明确的 数量×单价 阶梯表）；③ flyers/stickers 对比表内竞赛对手无源数字（如「網上自助平台 5-7 天」）复核。
- **P2-3** en books CTR；**P2-4** GEO 引用监控；**P2-5** 指纹轮换接入 monthly-matrix；**P1-5** ja 12-27 复测门。
- 注：`CT-D1` posters `a1_offset=KEEP HK$20` 与引擎 45 冲突记录（见 12-22 批 3 报告 §4）仍待 K3 复核。
