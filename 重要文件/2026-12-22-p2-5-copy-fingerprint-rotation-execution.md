# 2026-12-22 · P2-5 反爬文案指紋輪換補跑 + monthly-matrix 接入待拍板

> 依據：`重要文件/2026-11-04-scraper-war-r1-cpu-causality-dmca-package.md` §指紋月輪換；`重要文件/2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md` §5 P2-5；AGENTS §0.38-1

## 1. 結論先行

| 項 | 結果 |
|---|---|
| Commit | `4dacb37`（chore(anti-scrape): ZP-OC-2610 → ZP-OC-2612） |
| Push | ✅ `a8d253c..690946f`（13:21:44Z，`scripts/safe-push.mjs`） |
| 現狀 | 線上頁腳原創檔號仍為 `ZP-OC-2610`（10 月檔）→ 本批輪換至 `ZP-OC-2612`（2026-12-22 發出） |
| monthly-matrix 接入 | **未改共享 prompt**（原「接入建議（待 K3 拍板）」口徑 + AGENTS §0.38-1 仍列待拍板；本批只補跑 overdue 輪換，接入方式待 K3 一句拍板） |

**數據來源**:
- `src/data/copy-fingerprints.ts`（輪換前 `COPY_FINGERPRINT_CODE='ZP-OC-2610'`, `ISSUED_AT='2026-10-16'`）
- `scripts/rotate-copy-fingerprint.mjs`（K3 2026-10-16 拍板；`--apply` 寫入 + `.hermes/logs/copy-fingerprint-rotation.jsonl` 賬本）
- 線上 `/zh-hk/blog/retail-shop-poster-printing-guide/`（12-22 HTML）頁腳 `ZP-OC-2610` 1 處
- 校準狀態：源碼已輪換（commit `4dacb37`）；線上頁腳探針待 CF 構建

## 2. 本批動作

1. `node scripts/rotate-copy-fingerprint.mjs`（dry-run）→ `[rotate] ZP-OC-2610 -> ZP-OC-2612 (dry-run)`
2. `node scripts/rotate-copy-fingerprint.mjs --apply` → 寫入 `src/data/copy-fingerprints.ts`（CODE `ZP-OC-2612` / ISSUED_AT `2026-12-22`）+ 賬本 1 行
3. commit `4dacb37`（1 file +2/−2；pre-commit 門童 0 red）

## 3. 未決 / 待 K3

- monthly-matrix 車道接入方式（在 `.hermes/cron-prompts/harness-weekly-monthly-review-20261120.md` 每月首週五段加 `rotate-copy-fingerprint.mjs --apply` 步驟）為原「待拍板」項；本批未動共享 prompt。若 K3 拍板，建議下一步：monthly 首週五 lane 先 dry-run 檢查，非當月則記為待 daily/host 執行的 1 卡（不讓 weekly lane 自改 src）。
- 線上驗證：CF Pages `690946f` success（13:25:26Z）；三語頁腳探針 **3/3 PASS**（zh-hk / en / ja 各含 `ZP-OC-2612` 1 處、`ZP-OC-2610` 0 命中；`.hermes/tmp/verify-p25-fingerprint-online.py`）。
