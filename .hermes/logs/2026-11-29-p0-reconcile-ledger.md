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

### 4.1 K3 已拍板（2026-11-29，本条优先于下表）

| # | 项 | K3 原话 | 落地 |
|---|---|---|---|
| 1 | 易拉宝 MOQ | **「易拉宝 1套起印」** | ✅ Q19-B1：9 处（PDP 正文 / 类目 FAQ / blog zh·en·ja / 博客摘要）由「100 套」「10 套」「10 sets」「10 セット」→ **1 套起印 / 1 set / 1 セット**；引擎 `minQuantity=1` 已支持 |
| 2 | small-batch 贴纸 MOQ | **「small batch 贴纸 10张起」** | ✅ **已是 10 起，无需改动**：zh「10 張起印」/ en「10pcs」/ ja「10枚から」与 `products.ts minQuantity=10` 三面一致；经核，先前报的「ja 1 枚 ×28」绝大多数为**「1 枚単価」（单价）词组**，不是 MOQ 声明（同 en CJK 类误判） |
| 3 | en catalog MOQ | **「1本起（数码）+ 100（柯式）这没问题」** | ✅ Q19-B2（body/FAQ 层 7 处）：→「數碼快印第 1 本起（單價以報價確認），柯式 100 本起」/「デジタル1冊から、オフセット100冊から」/ en「digital orders start at 1 copy, unit price confirmed at quote」 |

> **引擎约束（已核）**：`price-tables/books.json` 档位从 **10 起**、`formulas/books.ts` `minQuantity=50` → **1 本无法在线即时报价**。故 1 本一律配「單價以報價確認」，不承诺在线价（否则客户选 1 本会拿到 10 本档单价，属错价风险）。若要 1 本在线可报价，需扩数码档（P1 工程项）。

### 4.3 K3 第二次拍板（2026-11-29 13:3x）

| # | 项 | K3 原话要点 | 落地 |
|---|---|---|---|
| 4a | 15 年限 | 「15年是正确的」 | ✅ 保留：`十五年來` 句与 `years: '15+'` 均未动 |
| 4b | 客户数 | 「全球客户」 | ✅ Q20：about 页句子「累計服務超過1000家」→「已服務」；三语 stats `clients` 1000+ → 全球 / Global / グローバル（标签同步）；zh `1,000+ 訂單累計`、ja `1,000+ 法人顧客`、ja `1,000+ 注文実績` 全部去数字 |
| 4c | small-batch from 价 | 「最低的是纸了」（交由执行层定） | ✅ Q20：from 价=**纸材 $0.45**（10 pcs）；title/desc/CSV/basePrice_en 0.55→0.45；表内 vinyl $0.60、foil $0.90 保持不变并在描述里注明 |
| 5 | 实体三值 | 「中文地址现在不是显示得很好了吗，本来就改了」 | ⛔ **不动**（已核：contact 页 `香港九龍新蒲崗大有街3號萬廣大廈15樓C室`、footer 大汉街 1 + 平湖 2 均在位）。本条为**误列**——属已完成项，执行层不得重复改（幂等铁律）。 |

### 4.4 仍待拍板

| # | 项 | 冲突值 | 需要 K3 给的一句话 |
|---|---|---|---|
| 7 | catalog title/description 的「10 本/10冊/10 MOQ」（共 4 个 title 槽 + 3 语描述） | 与已拍 1 本（数码）矛盾，但属 **CSV 权威域 + title 冻结窗** | 授权在下一轮冻结窗内按单变量改 title + CSV 描述同步 regen（需先修生成器吞注释 bug） |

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
- **反向撞车（本批 13:00 commit 04d3d007）**：`src/data/category-seo-content.ts` 同文件内含 `ZP-blog-deepfix` 车道的在制改动（如「DHL 2-4 工作天」→「DHL Express，时效以报价确认」），因整文件暂存被一并提交。判定：内容与真值口径一致、无破坏性，**不回滚**（避免毁对方在制），后续人手批改为「按 hunk 暂存」（`git add -p`）或先对该文件开独立副本。
- **自损事故（同批自查发现）**：本批首次提交用短锁声明覆盖了 `SESSION_LOCK.md` 历史 914 行 → 已从 `HEAD~1` 全量恢复并置顶追加，补记纪律「只追加不覆盖」（commit `8c42e9ff`）。

### 6.2 Q19-B 线上验收（2026-11-29 13:2x，部署 `b487c0d` success）

| 探针 | 结果 |
|---|---|
| `/zh-hk/product/roll-up-banners/` | `1 套起印`=2，`10/100 套起印`=**0** ✅ |
| `/zh-hk/blog/trade-show-banner-printing-guide/` | `1 套起印`=8，旧值=**0** ✅ |
| `/zh-hk/product/catalog-printing/` | `數碼快印第 1 本起`=2、`柯式 100 本起`=6 ✅ |
| `/ja/product/catalog-printing/` | `デジタルは1冊から`=5、`オフセットは100冊から`=2 ✅ |
| `/en/product/catalog-printing/` | `1 copy`=4 ✅ |
| `/zh-hk/product/small-batch-stickers/` | `10 張起印`=21（无需改，已一致）✅ |
| en/ja 易拉宝文章 | 探针首轮 FAIL —— **原因 = slug 不同**（en/ja 用 `roll-up-banner-printing-guide`，zh 用 `trade-show-banner-printing-guide`），非内容未生效；修正后该页正文已改，**标题** 10→1 在 commit `a9509b00`（待 push 窗口） |

> 三语标题改动（en `1 MOQ` / ja `1セット` / zh `1 個`）已过门童 #27（HARD=0，当量带内），仅因 §0.25 30 min 窗口留在本地。

### 6.3 Q20 线上验收（2026-11-29 13:5x，部署 `8702043` success）

| 探针 | 结果 |
|---|---|
| `/zh-hk/about/` | `服務本地及全球客戶`=2、`十五年來`=2、`15+`=2；`1,000+` / `1000+` = **0** ✅ |
| `/en/about/` `/ja/about/` | `Global` / `グローバル` 在场，旧数字 = **0** ✅ |
| `/en/product/small-batch-stickers/` | `from $0.45`=6，`from $0.55` = **0** ✅ |
| `/zh-hk/contact/`（实体不动项回归） | `大有街`=4 ✅（确认未被改动） |
| 三语易拉宝文章 title | 仍为旧值 —— **根因：博客 title 由 `blog-posts.ts` 渲染，`blog-data/*.json` 的 title 不生效**；已在 `8b464867` 两处同改，待下一个 ≥30min 窗口上线 |

> 技术要点（已入 memory）：博客标题必须 `blog-posts.ts` + `blog-data/*.json` 双改；同一文章三语 slug 可能不同（zh = `trade-show-banner-printing-guide`，en·ja = `roll-up-banner-printing-guide`）；`products.ts` 取字段须大括号配对，不能用 6000 字符窗口（会串到下一个 SKU）。

### 6.4 Q21（P0-RUSH-002）对账结论 + 落地（2026-11-29 14:4x）

**结论：文件标注的「100 张 vs 10 张」不是矛盾，是两档条件并存**——服务页与 `products.ts` 已写成：
- 标准数码：传单/贴纸 **10 张起**，3–5 个工作天；
- 即日急件：**100 张或以上 + HKT 11:00 前确认稿件** → 当天交付（A4 上限 200 / A5 上限 400）；
- 标准件 **18:00 截单** → 顺丰**翌日中午 12:00** 前送达。

**真正越界（已修 5 处）**：
| 位置 | 旧值 | 新值 |
|---|---|---|
| `product-faqs.ts` 三语（zh/en/ja） | 「即日小批量急件可低至 10 张起」 | 「标准件 10 张起（3–5 工作天）；即日需 100 张或以上 + HKT 11:00 前确认；18:00 截单翌日中午」 |
| `blog-data/zh-hk.json` 即日传单文 | 「即日数码方案以 10 张起印、4-6 小时特急」 | 「10 张起为标准件（3–5 工作天），急件需 100 张+ 且 HKT 11:00 前定稿」 |
| `blog-data/ja.json` 即日チラシ文 ×2 | 「当日 4-6 時間で受け取り、10枚から」 | 「10枚からは標準3〜5営業日、当日仕上げは100枚以上＋11時(HKT)確定」 |

**未动（留待标题窗）**：`same-day-flyers` SKU 的 title/H1「即日傳單印刷 A4/A5 雙面 10張起」（正文已明写 100 张条件；标题改名会影响 GSC 主词「即日傳單印刷」，需单变量授权）；ja 同文 title「4-6時間特急、10枚〜」。

**验证**：`tsc` 0=0；encoding PASS；断言（计数 3/3、残留 0、JSON 可解析、字节形状）全过。
**线上验收（2026-11-29 15:1x，部署 `77c21a7a` success）**：
| 探针 | 结果 |
|---|---|
| `/zh-hk/services/rush-printing-delivery/` | `100 張或以上`=5、`HKT 11:00`=5、`18:00`=34、`10 張起印`=10 → **两档条款并存属实** ✅ |
| `/zh-hk/blog/same-day-flyers-printing-hong-kong-guide/` | 旧句「4-6 小時特急填補空檔」=**0** ✅ |
| `/ja/blog/same-day-flyers-printing-hong-kong-guide/` | 旧句「当日 4-6 時間で受け取り可能」=**0** ✅ |
| `/zh-hk/product/roll-up-banners/`（FAQ 组渲染页） | 新句「標準件 10 張起印」=4，旧句「即日小批量急件可低至 10 張起」=**0** ✅ |
| 三语易拉宝文章 title（上一批） | `1 MOQ` / `1セットから` / `報價 1 個起` 全部**已上线** ✅ |

### 6.5 Q22（2026-11-30 K3 三项拍板）落地 + 验收

**K3 拍板原话要点**：① 纸袋「这里是10个起，纸袋急件也可以10个起的」（表格原写 100 個／3-5 天／翌日 12:00 前，视后工，HK$3/個 起）；② 即日「可以做到 1000 张没问题，无论是 A4 还是 A5，数码印刷很快的」；③ 传单标准件「是 2 天，然后即日印刷是 18:00 截单翌日中午收货」。

**落地范围**：
| 项 | 改动 |
|---|---|
| 纸袋 MOQ 100→10 | 6 个 SKU（PB-001/002/003/004/005/007）`minQuantity` 100→10；文案 131 处（product/SKU/品类/FAQ/博客/服务页）+ 补漏 17 处正文段 + en/ja「100 MOQ／100枚から」52 处 + CSV 镜像 38+6 处 + price-tables(en/zh paper-bags) + seo.ts 品类 title/desc |
| 即日上限 200/400→1,000 | 三语 53 处（products / sku-seo / products-content / product-faqs / 服务页）+ `price-tables/flyers.json` rush 文案 + `components/services/rush-data.ts` FAQ 正文源 |
| 传单标准件 3-5 天→2 天 | 传单**专属**句 31 处（常規訂單/常規/10〜99枚 口径）；全站通用「標準 3-5 個工作天」（海报/信封/盒子等 400+ 处）**不动** |
| 纸袋急件口径 | 服务页三语 AEO 块 + FAQ：由「紙袋等需後加工品類不適用」改为「紙袋 10 個起可安排翌日中午檔（視乎後工序）；包裝盒等重後加工品類不適用當日交付」 |

**关键发现（未拍板项，供 K3 参考）**：
- 纸袋报价引擎 `formulas/bags.ts` 档位仍从 100 起（`TIER_PRICING[0].min=100`），10–99 个走兜底档计价（setup 摊销后单价自然偏高，不会错价）。若要 10–99 独立档价，属 P1 工程项。
- 门童 #27 会以 `products.ts minQuantity` 为真值校 MOQ 标题：本次先改 minQuantity 再改文案，`HARD=0`；MOQ 门童（`moq10-books-context-scan --gate`）最终 `新漂移 0`（待裁決 99 为存量已登錄，不阻断）。

**验收（2026-11-30 03:5x，CF success `5f0deda6`）**：7/7 PASS —— 纸袋 zh PDP `10 個起`=31／`100 個起`=0；纸袋品类页 42；纸袋 en PDP `100 MOQ`=0；即日服务页 zh `1,000 張`=5／`上限 200/400`=0；ja/en 各 4-5；传单 PDP `2 個工作天`=11／`常規訂單 3–5`=0。
`tsc` 0=0 · 编码 PASS · 生成器镜像 `0 漂移`（仅剩 place-cards 3 行 K3 注释差异 = 已知吞注释 bug，未 regen 故无丢失）。
### 6.6 P0 询盘链路与客户可见支付口径（2026-11-30，真实成交模型重定基后第一批）

**依据**：战略文件 §0（K3 2026-11-30 重定基）——定制品未启用在线支付；主链路 = 询盘 → 人工报价 → 人工确认 → 线下收款；北极星 = 每周合格询盘数。

**已改（commit `ebb86f65` + `9627a379`，CF success）**：
| 文件/页面 | 改动 |
|---|---|
| `payment-methods/page.tsx`（三语，17 处） | meta desc / hero subtitle / 信任徽章 / `線上支付`→`付款通道` / `全程在線透明` / `即時到賬訂單自動投產`×2 / 流程卡「全球 72 小時交付」 → 全部改为「人工报价与确认→按确认通道付款→收款后安排生产；交期以报价确认」 |
| `components/product/PdpPurchaseButtons.tsx` | quoteOnly 裸 `wa.me` → `getWhatsAppLinkProps`（预填 品类名／MOQ 数量／SKU／`src=pdp-quote-only`）；购物车/立即購買下加一行「線上結算尚未開通：下單以 WhatsApp 或書面報價確認為準」 |
| `components/layout/Footer.tsx`（三语） | `在線文件上傳、安全結算`／`secure settlement`／`PayPal決済を提供` → 人工报价确认 + 4 种收款 |
| `lib/tracking.ts` | 新增 `email-click` 事件类型 + `trackEmailClick()`（此前无邮件归因） |
| `lib/quote-tracking.ts` | `quote_requests.status`：仅 `quote-form` 写 `new`；WhatsApp／PDP／footer 等点击写 `micro_click`（点击与询盘分离） |
| `docs/2026-11-30-p0-inquiry-chain-and-payment-wording-audit.md` | 新增逐文件/逐页面审计清单（18 项） |

**未动（纪律）**：cart／checkout／Airwallex／`create-payment-session` **零改动**；`help-center` 付款 FAQ、`QuoteForm` 强声明（15,000+/4.9★/2 小時回覆）、全站 `72 小時全球交付` 承诺均**未擅自改**，进审计清单待 K3。

**线上验收（5/5 PASS）**：`/zh-hk/payment-methods/` `人工報價與確認`=6／`線上支付`·`全程在線`·`即時到賬`=0；`/en/` `quoted and confirmed`=6／`Online Channels`·`End-to-end online`·`secure settlement`=0；`/ja/` `入金確認を経て製造`=4／`オンライン決済`=0；首页 footer zh/en `安全結算`·`secure settlement`=0；PDP quote-only `?text=` 命中 9、纸袋 PDP `線上結算尚未開通`=1。`tsc` 0=0、编码/门童 PASS。

**报表口径提醒**：本批之前的 `quote_requests` 行把 WhatsApp 点击记为 `status='new'`，历史区间与真实询盘混算，统计须标 `CONFLATED_BEFORE_2026-11-30`。
### 6.7 P0-4 询盘承接 2.0 与内容链接归因（2026-11-30，本地完成待推）

**依据**：战略文件 §0.3 第 2–3 项（承接 / 送达与归因）；P0 审计第 14 项（213 处裸 `wa.me`，实测按 `<a href>` 计为 **354** 条）。

**已改（本地 commit 待窗口，未 push）**：
| 文件 | 改动 |
|---|---|
| `src/lib/whatsapp-content.ts`（新） | 渲染层统一改写：裸链补三语预填（文章/指南主题 + 来源）、已有 `?text=` 只补 `#src=`、附加 `data-zp-content-link`/`data-cf-source`/`data-zp-topic`；幂等、纯函数 |
| `src/app/[locale]/blog/[slug]/page.tsx`、`guide/[slug]/page.tsx` | 两处渲染点接入（`blog-<slug>` / `guide-<slug>`） |
| `src/components/analytics/TrackingEvents.tsx` | 点击来源取 `#src=`/`data-cf-source`；仅内容链接写 `quote_requests`（`status='micro_click'`），防与组件级双计 |
| `src/components/quote/QuoteForm.tsx` | 三语新增选填「交貨地 / 期望日期 / 檔案狀態」；并入 message/design_notes/quote_requests/通知邮件；通知失败不再静默 |
| `src/app/api/quote-notify/route.ts` | 邮件新增三行；全字段 HTML 转义 |

**覆盖**：blog-data 104×3 + buying-guides 42 = **354 条锚点**，7 条原有预填、347 条补预填，354 条全部补 `src`。

**验收（本地）**：`tsc` 0；`next build` Compiled successfully / 5/5 静态页 / exit 0；改写器单测 **19/19**（真实三语 JSON：链接数不变、0 裸链、全有 src、二次渲染不变）；brand/encoding/gsc-leak/content guard exit 0；dev 渲染 zh/en/ja blog 200 + bare=0；headless DOM 三语 quote 三字段各 1。

**送达/归因实测**：`GET /api/quote-notify/` 405；honeypot 200 skipped=bot；正常字段 200 `{"ok":true}`（RESEND 已配置）；`quote_requests` anon INSERT `status='micro_click'` **201**（留 1 行 `source='p0-4-verification'` 测试行，不计询盘，待 K3 删/忽略）。

**未动**：cart/checkout/Airwallex、全站 72h 承诺、QuoteForm 15,000+/4.9★/2 小時、价格/MOQ/交期真值、blog-data JSON 正文、middleware/redirect/sitemap。

**未决**：仍为 49 条真值 FAIL（G1 硬前提）+ K3 三件裁决（72h / QuoteForm 强声明 / cart 去留）。

### 6.8 P0-5 真值收口第一批（2026-11-30，K3 三项裁决 + en small-batch + 品类/首页 chrome）

**K3 裁决**：① 72h 按品类拆（真能 72h 保留，其余交期以报价确认）；② QuoteForm 无证据声明先撤/改条件句，2 小时排班能保证可保留；③ cart/checkout 保留并加提示。

**已改（27 文件，+117/−112）**：
- 72h：`layout.tsx` OG / `seo.ts` / `schema-extensions.ts` / `Footer.tsx` / `GeoFooterText.tsx` / `contact` / `services` / 教科书正文三语 → 全部改「交期以報價確認」；services 保留「符合條件品類最快 72 小時出貨」条件句；HeroBanner en 袋子 slide 去 72h。
- QuoteForm：socialProof 三语去 `15,000+ / 4.9★ / 100+ countries`，改「免費報價・無隱藏收費｜PDF/AI 免費預檢」；`2 小時` 按 K3 保留。
- cart：保留全部代码，`CartClient` 顶部加三语「線上結算尚未開通…」提示。
- en small-batch：`INDEPENDENT_PRICES` en 0.55→0.45 / 1.10→0.90；删 `(50+)` 后缀；direct answer 改 $0.45 纸 / $0.60 vinyl @10、50 pcs $0.40/$0.55；`1-2 working day` 改「after artwork approval, confirmed at quote」。
- sticker 品类：H1 `Free Shipping $99+`；`From 50 pcs`→`10 pcs`；title/meta `US$0.32`→`US$0.45`；`2.3 days`→`1-2 business days (digital) / 3-5 days (standard)`；PillarDecisionCard `50 個起印`→`10 個起印`。
- 首页 chrome：三语 hero slide href 去 locale 前缀（修 `/zh-hk/zh-hk/`）；StatsBar 去 15,000+/99.5%/4.9；WhyChooseUs/HotProducts/CategorySidebar/EmailPopup 去 15,000；MobileValueStrip `一張起印`→`10 張起印`、`100 pcs`→`10 pcs`；`getProductImageAlt` 渲染层修 `印刷印刷`；contact ja 去双品牌与 15,000。

**验收**：`tsc` 0；`next build` Compiled successfully / exit 0；品牌 A 类 0；GSC leak 0；本地 SSR：EN PDP `US$0.55/pc (50+)`=0、`1-2 working day`=0；EN sticker `US$0.32`=0、`From 50 pcs`=0、`2.3 days`=0；zh 首页 15,000/印刷印刷/双 locale=0；ja contact 双品牌/15,000/72時間=0；services `72 小時出貨`=4 全部条件句。

**未做**：G1 design-file-specs（需先部署+7 天基线）；食品包装（等合规/价格真值）；blog-data 17 处 15,000（文章级下批）；sku-seo CSV 源 alt（渲染层已收口）；其他品类 H1 的 Free Shipping（下批统一 `$99+`）。

**G1 卡**：`docs/2026-11-30-g1-design-file-specs-experiment-card.md`（zh-hk 685 imp / 0 click / pos 6.07；单变量 title+desc，候选 title 当量 54；Phase 2 可下载检查表另开变量）。

### 6.9 P0-5 线上复验 + G1 部署 + 下一批真值（2026-11-30 04:0x–04:3x）

**P0-5 线上 5/5 PASS**（CF 部署后实测）：
- EN PDP：`US$0.55/pc (50+)`=0、`1-2 working day`=0、`US$0.45/pc`=10。
- zh 首页：`15,000`=0、`印刷印刷`=0、`zh-hk/zh-hk`=0、`99.5`=0、`4.9/5`=0。
- EN sticker 品类：`US$0.32`=0、`From 50 pcs`=0、`2.3 days`=0、`US$0.45`=18。
- zh services：`72 小時出貨`=4（全部「符合條件品類」条件句）、`交期以報價確認`=22。
- cart 三语提示：部署 chunk 命中 zh `線上結算尚未開通` / en `Online checkout is not yet enabled` / ja `オンライン決済は未開通`。

**G1 已部署并线上复验（2026-11-30 04:3x）**：`bf54ae48`（独立 commit，仅 4 文件）：zh-hk `design-file-specs` title → `印刷文件檢查表：300 DPI、CMYK、3mm 出血免退件 | 智印港`（当量 54），desc 同步；**附带修复** zh legacyPosts 重复 key（英文条目覆盖中文）导致 meta description 长期英文的 bug。线上实测：新 title 命中、新中文 desc 命中 6、旧标题 **0**、`Master bleed settings` **0**；en/ja 未动。T0=2026-11-30，复测 12-07 / 12-14 / 12-28。

**下一批真值（已 push `f8a6f39a`，CF 构建中）**：
- 品类 H1 `Free Shipping` → `Free Shipping $99+` ×11（paper-bags/menus/posters/banners/books/school/envelopes/greeting/doujin/wedding/place-cards）。
- greeting cards H1 `Same Day 24h Rush USA` → `Rush Available`；doujin H1 `Comiket 24h 特急` → `Comiket 特急（報價確認）`（对齐 products.ts 同人誌描述）。
- H1 MOQ 对 products.ts：paper-bags `100 MOQ`→`10 MOQ`；place-cards en/ja `100`→`50`（SKU minQuantity=50）。
- ja `poster-printing-price-guide` 撤 `100 以上の国と地域で 15,000 以上の顧客` 声明 → `世界各国のお客様`。
- `zprintpro-sku-seo-data.csv` 源修 `傳單印刷印刷`×10 / `禮盒印刷印刷`×1，并按关键词列去重（消除 `傳單印刷,傳單印刷`），`csv-to-sku-seo.mjs --apply` 两次重生成（断言 A–E PASS，key 数守恒 84，`title` diff=0），`sku-seo-data.ts` `印刷印刷`=0。
- `products.ts` alt 去 `傳單/海報/畫冊印刷印刷` ×8；移除临时渲染层 sanitizer（源已清）。
- 本地 `tsc` 0、`next build` PASS；**线上复验 6/6 + 11 H1 全过**（2026-11-30 05:0x）：paper-bags `10 MOQ FSC`=2／`100 MOQ`=0；greeting `Rush Available`=2／`Same Day 24h Rush`=0；doujin `Comiket 特急（報價確認）`=2／`24h 特急`=0；place-cards `50 MOQ Foil`=2／`100 MOQ`=0；ja poster `世界各国のお客様`=2／`15,000 以上の顧客`=0；A4 alt 无 `A4傳單印刷印刷`；11 个 en 品类 H1 `Free Shipping $99+` 全部命中、H1 `Free Shipping ·`=0（body 仍有旧 `Free Shipping ·` 文案，列入下一批）。
- 注：`check-sku-csv-sync` 报 DRIFTED 是 `place-cards` TS-only 存量（非本批新增）；生成器断言 C 保留 TS-only key，且 `sku-seo-data.ts` title diff=0，故本批安全。

**下一个 G1 候选卡（WAITING_WINDOW）**：`docs/2026-11-30-g1-en-small-batch-stickers-experiment-card.md`。en `small batch sticker printing`（20 imp / 0 clk / pos 6.25）单变量 title；候选 `Small Batch Sticker Printing $0.45+ | 10 Pcs | ZprintPro`（当量 56）；**等 design-file-specs 12-07 7 天读数后再部署**，不与它同窗。`small batch stickers`（63 imp / pos 14.98）为同簇 G2，分开判读。

**新发现（下一批）**：11 个 en 品类 H1 已改 `$99+`，但 **body 仍有旧 `Free Shipping ·`**（banners 16 / greeting 24 / wedding 8 / doujin 4 / place-cards 4 处），来源在 category 内容/产品卡，下一批按渲染层或数据源统一。

### 6.10 body Free Shipping 收口 + 食品包装接触口径（2026-11-30 05:1x，已 push `8bce4f51`）

**body Free Shipping 根因**：不是页面数据，是 `src/lib/h1-builder.ts` 的 EN hook —— `banners: 'Free Shipping'` + `getHookEn()` 对未命中品类的 fallback `'Free Shipping'`，产品卡 alt/title 由 `buildProductH1En` 生成。已统一改 `Free Shipping $99+`；另修 `seo.ts` 3 处标题：homepage `Free Shipping $99+ · Free Proof`、flyers `+ Free Shipping $99+`、doujin 标题去掉无条件 `Free Shipping`。本地实测 categories `Free Shipping ·`=0（banners/greeting/wedding/place-cards/posters/books/doujin）。

**食品包装接触口径（K3 2026-11-30 澄清）**：主要纸质产品，食品包装盒绝大部分**非直接接触**；包装纸张食品级；接触处有过膜，**BOPP 膜可直接接触食品**；**证书客户订货时才按材质提供**。已改：
- `products-content.ts` food-boxes PDP 三语：新增「食品接觸說明」→ 多数非直接接触 / 直接接触用食品级 BOPP / 证书随订单；EN 删「boxes are food-grade for direct contact」绝对句与 `Certified Food Safety` 绝对 bullet；JA 删「食品衛生法・Food-grade 準拠」绝对句。
- `product-faqs.ts` food-boxes 两条 FAQ 三语同步（非直接接触 / BOPP 直接接触 / 证书随订单）。
- 未动：food packaging 深度 blog 的 222 处 FDA/GB 细节（下一批按文章级重写，需 K3 具体证书清单/适用市场）。

**状态**：`tsc` 0、`next build` PASS；已 push `8bce4f51`，CF 构建中；线上复验待做（banners/doujin `Free Shipping ·`=0；food-boxes 三语含「非直接接触 / BOPP / 证书随订单」）。

## 7. 下一步（按文件优先级）

1. 12-01 盘点日：11-25→12-01 vs 11-03→11-09（A 段）描述性报表，标注 December rollout 覆盖；需 K3 导出 query×page（第三次提出）与 国家×日期 / 设备×日期。
2. 五条件门开后：S3（design-file-specs hub，机会分 27.5 全站第一）→ G1 snippet 单变量（食品包裝印刷 167 imp / 0 clk 为首）。
3. RSC payload 裁剪（工程项）：与 §0.38 CF CPU 治理同批评估。
