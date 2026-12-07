# 2026-12-08 四 hub 首屏直答組件獨立批 + P0/P1 任務卡落盤

## VERDICT / CONSUMED / DELIVERED / NEXT

- **VERDICT**: OK（本地全項預檢通過；commit／CF／生產探針結果見文末，push 後補記）
- **CONSUMED**: `重要文件/2026-12-08-two-week-seo-aeo-geo-strategy.md`（P0/P1 清單 + 四 SPLIT hub 觀察表）；`docs/assets/2026-12-08/slot-audit-28d.json`（SPLIT 判定）；`.hermes/logs/2026-12-08-query-page-cron-and-split-hub-links.md`（今日四 PDP 回鏈批，本批不重複）；`src/app/[locale]/category/[slug]/v9/CategoryPageV9.tsx`；`src/data/category-conversion-blocks.ts`
- **DELIVERED**: ① 5 張 P0/P1 任務卡追加進 `strategy-task-queue.json`（全部 WAITING_K3，未翻 READY）；② `CategoryHubFirstAnswer` 組件 + V9 首屏掛載（posters/stickers/calendars/packaging × zh-hk）
- **NEXT**: 12-15（D7）與四 PDP 回鏈同窗口復測四詞展示份額；復測前不再疊加新變量

## 一、P0/P1 任務卡（僅落盤，待 K3 拍板）

隊列 70 → 75 張。全部 `status=WAITING_K3`，`status_policy` 未動，無任何卡被翻 READY：

| task_id | target | baseline（28d 聯合檔） | gate 要點 |
|---|---|---|---|
| P0-20261208-RUSH-TRUTH | /zh-hk/services/rush-printing-delivery/ | 即日印刷：blog 31@9.74 vs 服務頁 1@57.00 | MOQ/單位、11:00/18:00 條件、確稿付款、A4≤200/A5≤400、當日/翌日邊界、無自取？、附加費、報價入口 |
| P1-20261208-EN-SMALLBATCH-NEARP1 | /en/product/small-batch-stickers/ | 28@6.96，0 點擊 | 先線上冪等復核 FIX-20261125-SMALLBATCH-WORDING-RESIDUAL；單變量二選一須 K3 點名 |
| P1-20261208-ZH-REMOVABLE-STICKERS | /zh-hk/product/removable-stickers/ | 可移貼紙 82@11.35，0 點擊 | 表面材質/使用時長/移除條件/曲面限制/打樣；禁「絕不殘膠」 |
| P1-20261208-ZH-CERTIFICATES | /zh-hk/product/certificates/ | 證書印刷 blog 13@9.54 vs PDP 5@19.20 | PDP 規格/紙張/數量/工藝/打樣；blog 只補精準錨 |
| P1-20261208-ZH-HOME-HKPRINT | /zh-hk/ | 香港印刷 21@11.43，0 點擊 | 深圳實體/跨境服務/香港交付邊界/報價路徑核對 |

P2（書刊印刷 catalog 線、books/folded/roll-up hub 重構）依方案不混入本批。

## 二、四 hub 首屏直答組件批（本批授權執行）

### 缺口判定（上線前事實）

- V9 模板第 1 區 quickAnswers 直答卡位於 **hero 圖之下**；桌面首屏（導航 + 文字塊 + 525px hero）內無任何直答。
- 生產 HTML 實測（2026-12-08 06:40）：四 hub 的直答問句均存在，但位於 28k–36k 字符處，即首屏以下。
- SPLIT 審計：海報印刷 510 imp、貼紙印刷 400、月曆印刷 349、包裝盒印刷 165+禮盒訂製 35，承接 hub 首屏無直答。

### 實現（單變量：只加位置，內容零改寫）

- 新組件 `src/components/category/CategoryHubFirstAnswer.tsx`：只接 `locale/slug`；門控 `zh-hk` + `['posters','stickers','calendars','packaging']`；讀同一數據源 `getConversionBlocks(slug, locale).quickAnswers.slice(0,3)`；`parseInlineLinks` 渲染（SOP-10 第 5 款）；`data-hub-first-answer={slug}` 供探針。
- 掛載點：`CategoryPageV9.tsx` banner 文字塊內、caps 之後、hero 圖之前 → 全部視口首屏可見。
- 未動：title/H1/meta、價格/MOQ/交期、Blog、canonical/301、下單與 WhatsApp CTA、hero 圖、第 1 區原卡（保留，純新增不搬遷）。
- 與今日四 PDP→hub 回鏈（commit `b2595edd`）互為獨立批次；D7 復測時分別歸因。

### 預檢（全過）

- `npx tsc --noEmit` ✅ 0 錯
- `check-brand-mentions.mjs --strict` ✅ A 類 0 命中
- `check-content-guard.js` ✅ red=0（🟠 173 為存量 K3 拍板數據，非本批引入）
- `gsc-leak-guard.js` ✅ exit 0；`title-v5-guard` ✅ HARD=0；`title-band-guard` ✅ 存量 1 條不攔
- `git diff --check` ✅

### 上線記錄（push 後補記）

- commit: _待補_
- CF check-run: _待補_
- 生產探針（4 URL）：HTTP 200、`data-hub-first-answer` 對應 slug 存在、首屏直答文本存在、原報價/WhatsApp CTA 未丟、title/H1 未變、en/ja 同 hub 無此組件 —— _待補_

## 三、邊界聲明

- 自然調度（query×page cron）未因此恢復，GSC 供給恢復與本批無因果。
- 排名未因此已改善；D7=2026-12-15、D14=2026-12-22、D28=2027-01-05 復測前不作任何改善宣稱。
