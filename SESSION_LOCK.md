# SESSION_LOCK — 并发会话写锁（看门狗文件）

## 🔒 持有中 — 2026-11-29 13:0x 人手会话（批 Q19-B：K3 拍板 MOQ 三值落地）

| 项 | 值 |
|---|---|
| **持有者** | autoclaw 人手会话 |
| **K3 拍板（2026-11-29）** | ① 易拉宝 **1 套起印**；② small-batch 贴纸 **10 张起**；③ en catalog MOQ = **1 本起（数码）+ 100（柯式）「这没问题」** |
| **意图** | 把上述三值统一到 SKU 主数据 + 三语 PDP/SEO/FAQ/组件/博客层 |
| **写入范围** | `src/data/products.ts`、`src/data/sku-seo-data.ts`、`zprintpro-sku-seo-data.csv`、`src/data/products-content.ts`、`src/data/product-faqs.ts`、`src/data/category-seo-content.ts`、`src/data/blog-data/*.json`、`src/data/blog-posts.ts` |
| **预计时长** | 60 min（含门禁与线上验收） |
| **释放条件** | 本批 commit 完成 + 线上探针 5/5；或超时 60 min 无写入 |
| **锁纪律** | 改 `src/data/blog-data/*.json` 前仍须查 `.hermes/locks/lane.lock`（当前：无） |

> 教训来源：2026-11-29 12:44 `ZP-blog-deepfix` 以 `git add -A` 把尚未声明的人手改动卷入其提交 `7ae8271d`。**本批起，人手会话动手即声明。**
