# 2026-12-27 Batch-R2 基线刷新（12-27 GSC 新包，actual_data_end 12-25）

- 新包：`docs/assets/2026-12-27/gsc-query-page-28d.csv` sha `6741a6514ebac406…f38b`；请求窗 2026-11-29..2026-12-26，actual_data_end 2026-12-25，effective 11-29..12-25（27 数据日）
- 刷新产物：`docs/assets/2026-12-27/batch-r2-baseline-pack-20261227.json` + `-rows-20261227.csv` + `batch-r2-summary-20261227.json`（生成器 `build_batch_r2_baseline_1227.py`）
- 对比 12-26 基线（sha faad2cdd）：20 个 query 中 14 个曝光数字小幅滚动（窗口 +1 天），无结构变化；保护词 `包裝食品 裡印` 104→103（PDP 48@3.40 稳定）、`c109 doujin` 76→83 曝光/3→2 点击（活动资产）
- 结论：12-30 冻解后开工前应再刷新一次；本文件只作「窗口滚动」记录，不作因果。
