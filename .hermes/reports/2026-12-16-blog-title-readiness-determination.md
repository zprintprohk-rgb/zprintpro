# 2026-12-16 · Blog 长文标题可否动 — 裁定（READY_WITH_GATES）

VERDICT: READY_WITH_GATES（可动，但有硬门；当前只有 2 页够格，且须先锁定标题源字段）
CONSUMED: `docs/assets/2026-12-16/gsc-page-28d.csv`（page 维度，API 窗口 11-18..12-15，实际数据末日 12-14）| `docs/assets/2026-12-16/gsc-query-page-28d.csv` | `src/data/blog-data/{zh-hk,en,ja}.json` | `src/data/blog-posts.ts`（live title 源）| `src/data/title-window-freeze.ts`（SKU 冻结集：certificates / foil-stickers）| `docs/2026-09-08-title-rules-and-deep-blog-standard.md` §第二部分 | `scripts/guards/title-equiv.js`（50–57）| `scripts/guards/blog-standard-guard.js` | `docs/assets/2026-12-16` live 标题实测（4 URL）| 2026-12-13 战略 §4.3 / §10.1 / §11.4
DELIVERED: 本裁定 + 候选标题实测当量 + 契约 §〇之四「Blog 标题变更门」
NEXT: 可动候选 2 页（en paper-bag-buying-guide / zh 2027-monthly-calendar-printing-timetable）→ 查清 live title 源字段 → 一页一变量只改 title → 部署后 7d 观察、14/28d 判；design-file-specs 必须等 12-19（D7）/12-26（D14）

数据来源:
- GSC：`docs/assets/2026-12-16/`（page 28d，11-18..12-15，data end 12-14）
- live title/H1：2026-12-16 直连 `zprintpro.com`（urllib + UA，代理 7890），4 URL HTTP 200/301 实测
- 标题当量：`scripts/guards/title-equiv.js`（TITLE_MIN=50 / TITLE_MAX=57，58 阻断）
- 冻结集：`src/data/title-window-freeze.ts`（仅 SKU slug：certificates / foil-stickers）

---

## 1. 裁定：可以动，但不是「全站洗牌」

**允许动**——因为 blog 长文标题不在冻结机制内：
- `title-window-freeze.ts` 冻结集只有 `certificates` / `foil-stickers` 两个 **SKU** slug（K3 2026-09-23「排名前 10 且有点击的 SKU 标题才冻结」）；**没有任何 blog slug**。
- blog 标题规则 = `docs/2026-09-08-title-rules-and-deep-blog-standard.md` §第二部分：**50–57 半角当量、主关键词前置、品牌后置一次**；守卫 = `blog-standard-guard.js` 检查 3。

**必须同时满足四道门**：

| 门 | 内容 | 现状 |
|---|---|---|
| G1 规则 | 当量 50–57、主词前置、品牌一次、防撞词 | 候选已实测当量（§3） |
| G2 实验窗 | 不得在活跃复测窗内动标题（同批不叠变量） | design-file-specs HOLD；四 hub/transparent 非 blog |
| G3 证据 | 只在「展示高 + 近首页 + 零点击 + 标题本身是瓶颈」时动；深位页标题不是解药 | 只有 2 页够格（§3） |
| G4 源字段 | 改的必须是 live `<title>` 的那一层 | **未统一，见 §2** |

## 2. 先决条件：live title 与 blog-data.title 是两套字段（与 live 不一致）

| 页 | blog-data.title 当量 | live `<title>` 当量 | 说明 |
|---|---:|---:|---|
| zh-hk food-packaging-printing-guide | 46 FILL | **57 OK**（`…材質、安全、法規與設計實務 \| 智印港`） | live 来自 `blog-posts.ts` |
| en calendar-printing-guide | 65 TRIM | **56 OK**（`2027 Calendar Printing Guide: Wall & Desk Calendar Sizes`） | live 来自 `blog-posts.ts` |
| zh-hk design-file-specs | — | 54 OK | — |

⇒ **不要拿 blog-data.title 的当量当线上标题**。改动前必须先从 `blog-posts.ts`（`getBlogPostMetaBySlug`）与 `src/app/[locale]/blog/[slug]/page.tsx` 的 inline `posts` 定位该 slug 的 live 源字段；blog-data.title 若是 H1/旧字段，同步改或明确保留，不能改错层。

## 3. 候选（page 级，12-16 档：展示 ≥100、点击 0、加权位次 ≤20）

| 页 | 展示/点击/位次 | live title 当量 | 判定 | 建议 |
|---|---|---:|---|---|
| **en/blog/paper-bag-buying-guide** | 409 / 0 / 16.63 | **59 TRIM（>57 违规）** | ✅ 可动 | 只剪 title 到带内：`Paper Bag Buying Guide: Materials & Sizes \| ZprintPro`（**53 OK**）。保持「Buying Guide」身份——**不要**改成「Printing Guide」（C2/C3 主承接 = `paper-bag-printing-guide`，P1-006 审计），避免撞词蚕食 |
| **zh-hk/blog/2027-monthly-calendar-printing-timetable** | 104 / 0 / 11.88 | **60 TRIM** | ✅ 可动 | `2027 月曆印刷攻略：幾時印？起印量？4 種紙材大對 \| 智印港`（**56 OK**）；不要改打「月曆尺寸」（那是 calendar-sizes 资产的词） |
| zh-hk/blog/design-file-specs | 353 / 0 / 7.06 | 54 OK | ⛔ **HOLD** | 12-12 已改 body+meta；EXP-1212 D7=12-19、D14=12-26；另有 EXP-1130 到 12-28 → 标题叠第三个变量 |
| en/blog/eco-paper-bag-gsm | 134 / 0 / 15.12 | — | ⛔ 非 blog 标题面 | live 已 **301 → /en/guide/eco-paper-bag-gsm/**（200） |
| en/blog/catalog-printing-china-supplier-guide | 619 / 0 / 23.78 | 在位 | ⛔ 不动 | P0-005 明写不改 title/canonical；且深位 23.8，标题不是瓶颈 |
| 其余深位零点击页（roll-up 24.95、book-buying 43.33…） | — | — | ⛔ 不动 | 深位靠内容/主承接/内链，标题改不出首页 |

## 4. 执行纪律（若放行）

1. **一页一变量**：只改 `<title>`（及同源 H1 若同步），不并改 meta/正文/内链。
2. 改后先部署（`verify-deploy` + 线上 `<title>` 实测），再以 GSC CTR 同词同页 cohort 观察：7d 只方向、14/28d 判。
3. 任一轮只能进 1 页（与 daily/blog 车道避让）；改过的页 14 天内不再动。
4. 不进 blog-data.title 的「当量违规」清洗（那不是线上标题，避免制造第二套不一致）。
