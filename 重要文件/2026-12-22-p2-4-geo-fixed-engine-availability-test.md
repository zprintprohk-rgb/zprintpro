# 2026-12-22 · P2-4 GEO 引用監控通道（固定引擎面）可用性測試與決策項

> 基準：`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` §5 P2-4（固定 12 問 + 固定引擎面 Google AIO／Perplexity／Bing Copilot 每周記錄 citation_domains/urls，消除 NO_COMPARABLE_BASELINE）；weekly 2026-12-18 §8

## 1. 結論

**固定引擎面在當前執行環境不可得，P2-4 無法在本輪誠實落地為可比較基線**。依 12-18 政策，12 問全部維持 `NO_COMPARABLE_BASELINE`（不是 0 引用、不是「未被引用」），**不編造 citation_domains / citation_urls**。

| 引擎面 | 測試方式 | 結果 |
|---|---|---|
| Google AI Overviews（zh-HK Q1） | browser 打開 `google.com.hk/search?q=香港少量 A1／A2 海報即日印刷，落單前要確認甚麼？&hl=zh-HK` | HTTP 正常、有常規網頁結果，**無 AI 摘要區塊** |
| Google AI 模式 | 同 URL + `&udm=50` | 頁面顯示「你的裝置或帳戶目前不支援『AI 模式』」 |
| Perplexity（en Q5） | browser 打開 `perplexity.ai/search?q=What should I compare when choosing small batch sticker printing from China?` | 頁面加載，但答案被登入牆阻擋：「Sign up and repeat your request」／「登入以繼續使用 Perplexity」；無答案、無引用 |
| Bing Copilot（en Q5） | browser 打開 `bing.com/chat?q=...` | 重定向至 `copilot.com/zh-hans/?...`「Microsoft Copilot | 登录」；無答案、無引用 |
| Bing 普通 SERP | curl `bing.com/search?q=small+batch+sticker+printing+china` | HTTP 200 48KB；HTML `b_ans=0`、`zprintpro=0`，只有 10 條 organic `b_algo`，非 Copilot 答案面 |

> 輔助觀察（**只屬普通 Google SERP，不作 GEO 引用**）：12-22 13:13-13:14Z browser 觀測：
> - en `small batch sticker printing china` → zprintpro.com/product/small-batch-stickers 排 organic 第 2；
> - zh-HK Q1「香港少量 A1／A2 海報即日印刷，落單前要確認甚麼？」→ zprintpro.com blog 海報印刷指南 organic 第 2。
> 兩項都**不計入 citation_domains**（非 AI 答案引用）。

## 2. 不改口徑 / 紅線

- 不用普通 WebSearch 冒充 GEO（weekly 2026-12-18 policy 第 5 條）。
- 不把普通頁面 HTTP fetch（AEO 證據）當 GEO 答案（policy 第 4 條）。
- 不從缺席推導引用率（policy 第 2 條）。
- 背景：CF AI Bots Protection=block 未恢復（§0.38-4），即使引擎可查，PerplexityBot 對本站仍 403；該項已記錄為平台側不可達。

## 3. 待 K3 拍板的三個可選方案

| 方案 | 做法 | 優點 | 代價/前置 |
|---|---|---|---|
| A（推薦先做） | 提供 Perplexity API key（env var，不入庫）→ weekly lane 可用腳本跑 12 問並解析 citations | 可腳本化、每周同引擎同口徑、可消除 NO_COMPARABLE_BASELINE | 需 K3 開 API key + 少量費用 |
| B | 由登入態 browser 手跑 12 問（Google AIO 帳戶／Perplexity／Copilot），結果寫 `.hermes/geo/` JSON，每周手動一次 | 零新增服務 | 需人工帳號登入；非 lane 自動化 |
| C | 以「Google 普通 SERP organic 位置」作 **代理指標** 每周記錄（可 browser 自動化） | 今天即可跑 | **不是 GEO 引用**，名字必須叫 organic 位置；不得消除 NO_COMPARABLE_BASELINE 的 GEO 欄位 |

**建議**：A（若要每周自動）+ 在 A 到位前保留 12 問 NO_COMPARABLE_BASELINE；C 可另建「搜索面位置」欄位，不冒充 AI 引用。

## 4. 驗證

- 測試時間：2026-12-22 13:13–13:16Z（browser_tool 真實頁面 + curl）。
- 未改任何 src／未改 weekly prompt；本檔為決策材料（docs only）。
