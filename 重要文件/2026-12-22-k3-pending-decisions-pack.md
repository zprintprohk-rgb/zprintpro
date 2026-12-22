# 2026-12-22 · K3 待拍板清單（12-20 战略剩余阻塞项 + F 盘）

> 背景：12-20 战略 §5 P0/P1/P2 中，P0-1/P0-3/P0-4、P1-1..P1-4、P2-1（含 P2-1b/c）、P2-2、P2-3 已执行/验收；以下 5 项为当前无法自动继续的阻塞项，每项附推荐方案与证据。

## 1. P2-4 GEO 固定引擎面（阻塞：引擎不可达）

- 实测（12-22 13:13–13:16Z，詳 `重要文件/2026-12-22-p2-4-geo-fixed-engine-availability-test.md`）：
  - Google AI Overviews：zh-HK Q1 常規 SERP 無 AI 摘要區塊；`udm=50` 顯示「裝置或賬戶目前不支援 AI 模式」；
  - Perplexity：登入牆（`Sign up and repeat your request`）；
  - Bing Copilot：重定向 `copilot.com` 登入頁；
  - 12 問維持 `NO_COMPARABLE_BASELINE`（不造假引用）。
- **推薦 A**：K3 提供 Perplexity API key（env var 不入庫）→ weekly lane 可腳本化跑 12 問並解析 citations；備選 B（登入態 browser 手動）、C（Google organic 位置代理，不冒充 GEO）。
- 另一 background：CF AI Bots Protection=block 仍生效（§0.38-4），即使引擎可查，PerplexityBot 對本站仍 403；是否恢復 allow verified AI bots 亦待 K3 一句話（12-22 版本未變）。

## 2. P2-5 指紋輪換接入 monthly-matrix（阻塞：共享 prompt 待拍板）

- 已手動補跑 12 月輪換：`4dacb37`（ZP-OC-2610 → ZP-OC-2612），線上三語頁腳探針 **3/3 PASS**（CF `690946f` success 13:25:26Z）。
- 接入方式待 K3：建議在 `.hermes/cron-prompts/harness-weekly-monthly-review-20261120.md` 每月首週五段加「`node scripts/rotate-copy-fingerprint.mjs` dry-run 檢查；非當月則記 1 卡交 daily/host `--apply`」（weekly lane 只報告，不自行改 src）。原 `scripts/rotate-copy-fingerprint.mjs` 註釋與 AGENTS §0.38-1 均標「待 K3 拍板」。

## 3. P0-5 GSC xlsx 三窗（阻塞：需 K3 GSC UI 導出）

- 事實：`GSC数据/` 最新工作簿為 2026-12-06 14:22（24h/7d/28d × 3 站 × 關鍵詞/網頁 = 21 個 xlsx）；72h 門自 12-06 BREACHED。API 側 12-20 bundle 新鮮（3,112 行），但 12-11 weekly 已裁決 API 檔不能代替工作簿三窗。
- **需 K3**：在 GSC UI 導出 24h/7d/28d 工作簿放 `GSC数据/`（保持現有命名）；或授權按 GSC UI 模板從 API 生成同構 xlsx 並標來源為 API。

## 4. P0-2 daily/watchdog 錯峰（阻塞：DSH schedule 調整）

- 12-19 紀錄：18:07 watchdog 持鎖撞 18:17 daily（preflight_exit=10 ×2）。建議把 `ZP-daily-content` DSH schedule 由 18:17 改為 18:37（或 watchdog 18:07→17:52），需 K3 同意改 DSH schedule（涉及 C 盤 profile，§0.26.0 寫入需同意）。

## 5. CT-D1 posters `a1_offset=KEEP HK$20` vs 引擎 HK$45（阻塞：真值衝突）

- P2-1 記錄註記：CT-D1 JSON 仍記 `a1_offset=KEEP HK$20`，但引擎/12-20 批 2 已把 zh meta 對齊 `A1 HK$45 起/張`（a1-posters price table config 0 1 張=HK$45）。需 K3 一句確認以引擎 45 為準並更新 CT-D1 記錄（避免下輪正確性回退）。

## 6. 環境項（非業務）：F 盤磁盤故障

- `F:\zprintpro-nextjs` 盤 0（ST2000NM0011）持續 `disk 51`；`.git` 對象庫不可讀（`git` exit 127），本會話 `Admin=False` 無法 `chkdsk /f`。
- 暫在 C 盤副本 `C:\Users\Administrator\AppData\Local\Temp\zp-1222` 繼續、推送同一遠端 main；F 盤修好後以遠端 main 恢復 `F:\zprintpro-nextjs`，並從 `.zwork-tmp/f-drive-backup-20261222/` 復制回新記錄與探針。
- **需 K3/管理員**：管理員運行 `chkdsk F: /f` 或更換磁盤；修好後告知我恢復 F 盤工作目錄。
