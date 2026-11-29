# P0 商业真值对账台账 · 2026-11-29

> 依据：`重要文件/2026-11-28-three-site-homepage-flywheel-four-file-alignment-and-money-word-action.md` §6 P0 表 + §7.1「0–72 小时：只批准真值与底座，不批量改 title」（要求保存「旧值—证据—新值—影响组件」清单，部署后核对可见文本 / 购物车试算 / FAQ / Offer JSON-LD / 三语模板）。
> 纪律：**不创造新 SLA、不发明新价格**；无法确认的强声明 → 撤下或改明确条件句；需拍板的进入 §5 K3 决议表。
> 数据来源：`src/data/products.ts`（SKU 主数据：minQuantity / basePrice / basePrice_en / basePrice_ja / price_range）+ 线上 8 页探针（2026-11-29 12:0x）。

---

## 1. 本轮已修（可逐项验收）

| P0 ID | 页面／模块 | 旧值（线上实测） | 证据 | 新值 | 影响组件 |
|---|---|---|---|---|---|
| P0-BANNER-008 | zh-hk 易拉宝 PDP 正文 | 「每套易拉寶 HK$85-300，**100 套起印**；批量訂購價格更優惠」 | `products.ts` roll-up-banners **minQuantity=1**、price_range HK$85-300/套；同站 category FAQ 写 10 套；en/ja blog 写 10 sets → 三值冲突（1/10/100），100 无任何来源 | 「每套易拉寶 HK$85-300；**起訂量與批量折扣以報價確認**」 | sku-seo-data.ts body |
| P0-BANNER-008 | zh-hk blog「香港貿易展易拉寶」 | 「5 大材質全套定制,**100 套起印**」；「全套定制,**100 套起印**,…3-7 個工作天」 | 同上 | 「起訂量以報價確認」×2 | blog-data/zh-hk.json |
| P0-BANNER-008 | 同上 FAQ | 「Roll-up 易拉寶 **100 套起印**,橫額 banner 50 套起印,背板舞台 20 套起印,網孔 Mesh 10 套起印」 | 同上；banner 类 SKU minQuantity 实测：outdoor-vinyl=1、adhesive=1、banners(100張)=10 | 「…的起訂量與批量折扣以報價確認」 | blog-data/zh-hk.json |
| 站级底座 | `layout.tsx` head 内联脚本 | 中文开发注释原文上线，含内部 commit 号（`95fae4e`）：「改造：禁用 SW 缓存…」「旧逻辑已删除（参考 commit…）」 | 线上 /en/ 与 /zh-hk/ 每页均出现；属内部信息外泄 + 页面体积 | 英文一行功能注释，删除 commit 引用 | 全站 layout（每个页面） |
| P0-EN-ST-003（子项） | PDP 图库 aria-label | `查看第 N 張圖片` 硬编码繁中，/en/ 与 /ja/ 亦出现 | 线上 en 页可见中文 31 字中占 4 处 | en `View image N` / ja `画像 N を表示` / zh 不变 | GalleryV9 + ProductPageV9 传 locale |

**门禁**：encoding PASS · `tsc --noEmit` **0 = 0** · 断言（计数 4/4、banner 语境残留 0、JSON 可解析、字节形状）全过 · 备份 `.hermes/tmp/q19a-backup-*`。

## 2. 重要更正：战略文件「en small-batch 有中文」的实际构成（双方法复算）

| 口径 | /en/product/small-batch-stickers/ | /en/product/catalog-printing/ |
|---|---|---|
| HTML 内 CJK 字符总数 | 3,389 | 2,505 |
| **可见（剔除 `<script>`）** | **31** | **130** |
| `<script>`（RSC flight payload）内 | 3,358（**99.1%**） | 2,375（94.8%） |

- **结论**：不是正文中文污染，而是**服务端把三语内容整包序列化进 RSC payload**（ja 段落、zh 段落都进了 `self.__next_f.push`）。可见中文仅 = 品牌名「智印港」、语言切换「繁/日」、图库 aria-label（本轮已修 en/ja 两处）。
- **性质变化**：从「locale 污染」改为「**页面体积/传输与 CPU 成本**」问题 —— /en/ PDP HTML 约 292KB，三语 payload 是主要组成。这与 §0.38（CF CPU 超限）同源，优先级应并入「结构治理」而非内容批。
- 仍需 K3/工程决策：是否在 PDP 层改为按 locale 裁剪 props（收益 = 体积与 CPU；风险 = 触及 PDP 渲染链）。

## 3. 已核无问题（不再重复投入）

| P0 ID | 检查 | 结果 |
|---|---|---|
| P0-CAL-007 | custom-calendars 线上「48 小時」 | **0 命中**（Q17 已清）；仅「7–10 個工作天」11 处，与 SKU 无冲突 |
| P0-CAL-007 | 1 本 HK$3–8 | 与 `products.ts` custom-calendars minQuantity=1 / HK$3-8/本 **一致** |
| P0-BANNER-008 | 「4 小時打稿」 | 该页 4 处，属其它 SKU 语境；易拉宝页打稿口径 = 1 小时（与 category FAQ 一致），本轮不动 |
| P0-RUSH-002 | 服务页 18:00 / 11:00 并存 | 二者分别属「截单」与「A2/A1 稿件确认」，需按品类拆句（见 §5），非简单删除 |

## 4. 待 K3 拍板（不自行决定，按 §7.1「运营证据确认」原则）

| # | 项 | 冲突值 | 需要 K3 给的一句话 |
|---|---|---|---|
| 1 | 易拉宝 MOQ | SKU master **1** / category FAQ + en·ja blog **10** / 原 zh 文案 **100** | 「1 套 / 10 套 / 按 10 套但可接 1 套試單」 |
| 2 | small-batch 贴纸价格档（en） | 标题/描述 **$0.55**、价格表 10 pcs **$0.45（纸）/ $0.60（胶）**、50 pcs $0.55 | 「$0.55 是哪个材质的 10 件价？」或「以 $0.45 纸材为 from 价，改标题」 |
| 3 | small-batch 贴纸 MOQ（ja） | 「1 枚」×28 与「100 枚」×9 并置；¥69 与「100+ 免运」并置 | 「1 枚仅技术打样 / 10 枚正式 MOQ」是否即正式口径 |
| 4 | 画册 MOQ（en catalog） | 10（数码）与 100（柯式）并置 | 是否统一为「10 MOQ digital / 100 MOQ offset」显式双档 |
| 5 | 实体三值（P0-ENTITY-001） | zh-hk 香港新蒲岗 / en·ja 深圳工厂 + HK Service Point | legal_entity / production_facility / service_point 三字段各自展示口径 |
| 6 | about 页「十五年來…服務超過1000家」 | 年限 + 无来源客户数 | 是否与实体一并改为「多年 / 全球客戶」 |

## 5. 竞品对照（结构参考，不抄价格）

- §10 已定原则：借鉴「采购信息结构」，不抄价格与承诺。
- 本轮抽检（2026-11-29 12:1x）：e-print 目标页返回的是**品类导航页**（未能取到易拉宝单品 MOQ）；Bannershop 目标 URL 返回 **404**。→ **不以此作为决策依据**，避免用不完整抓取下结论（§0.23.2）。
- 可借鉴的结构要点（来源：文件 §10 归纳）：竞品把「尺寸 → 材质 → 加工 → 数量阶梯 → 交期/送达区域」拆成可核对表；我方差距不在表格多少，而在**同一页内数字不一致**，故本轮优先「页内对账」而非新增表。

## 6. 部署与线上验收（2026-11-29 12:45 push → 12:52 探针）

| 探针 | 结果 |
|---|---|
| `/en/` 内联脚本 | `Disable legacy service worker caching`=**2**，`禁用 SW 缓存`=**0**，`95fae4e`=**0** ✅ |
| `/zh-hk/product/roll-up-banners/` | `起訂量與批量折扣以報價確認`=**2**，`100 套起印`=**0** ✅ |
| `/zh-hk/blog/trade-show-banner-printing-guide/` | `100 套起印`=**0**，`起訂量以報價確認`=4 ✅ |
| `/en/product/small-batch-stickers/` | `View image 1`=1，`查看第`=**0** ✅ |
| `/ja/product/small-batch-stickers/` | `を表示`=7，`查看第`=**0** ✅ |

### 6.1 并发事故记录（§0.35.5 / §0.35.7）

- 12:05–12:12 `ZP-k3-review` 车道运行，其 `blog-money-keyword-queue.json` 进入共享暂存区 → 本轮首次 `git commit` 被门童以 🔴1 拦下（红灯源于该队列文件的存量数字，非本批 5 文件）；已按「不代持他人暂存」退回该文件，未改其内容。
- 12:44 `ZP-blog-deepfix` 车道以 `git add -A` 方式提交，**把本批 5 个文件与台账一并带入其提交 `7ae8271d`**（提交信息未描述本批）。已逐条核验三处修复均在 HEAD（`git grep` 证据），无丢改动；12:45 推送 `be599117..7ae8271d`，30 min 窗口满足（上次 12:12）。
- 教训：人手会话暂存期间若遇车道 `add -A`，会失去提交归属。建议后续人手批在动手时先写 `SESSION_LOCK.md` 声明，或改用独立 worktree（待 K3 定）。

## 7. 下一步（按文件优先级）

1. 12-01 盘点日：11-25→12-01 vs 11-03→11-09（A 段）描述性报表，标注 December rollout 覆盖；需 K3 导出 query×page（第三次提出）与 国家×日期 / 设备×日期。
2. 五条件门开后：S3（design-file-specs hub，机会分 27.5 全站第一）→ G1 snippet 单变量（食品包裝印刷 167 imp / 0 clk 为首）。
3. RSC payload 裁剪（工程项）：与 §0.38 CF CPU 治理同批评估。
