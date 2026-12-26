# -*- coding: utf-8 -*-
"""Batch-R1 generator: 48 dynamic candidate intent re-review + 21 protection registry mapping.

Per v2 strategy (2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md §19):
- 复核 48 项初审桶，标出产品商业／品牌／活动／支付／信息／错位／待核意图
- 将 ja 7 个重点商业词、food grade boxes supplier、buy custom book reports 纳入保护诊断／错位诊断
- 21 项保护注册按 URL／簇映射到候选卡
- 校验每张草稿卡无占位保护词、无缺失实际主资产

Read-only outputs only; no src/ or queue writes. Deterministic: reads the two 12-25 CSV evidence files
and the render-source registry produced by the asset check.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ASSETS = ROOT / "docs" / "assets" / "2026-12-26"

# ---------------------------------------------------------------------------
# Reviewed intent classification for the 48 dynamic (outside fixed-set) candidates.
# Base buckets = v2 strategy §5.2 initial table; review_result records confirm/revise.
# ---------------------------------------------------------------------------
# id: (reviewed_bucket, tag, cluster, priority, first_step)
REVIEW = {
    1: ("活动", "C109 活动", "c109-event", "P0-protect", "保护活动页与信息新鲜度，不并入产品钱词"),
    2: ("活动", "C109 活动", "c109-event", "P0-protect", "与 C109 同页保护"),
    3: ("品牌", "品牌主词", "brand-home", "P0-protect", "保护品牌路由，不与非品牌获客混算"),
    4: ("支付", "Alipay 支付", "payment-methods", "EXCLUDE", "排除出产品钱词优先级"),
    5: ("品牌", "品牌主词", "brand-home", "P0-protect", "保护品牌路由"),
    6: ("产品商业", "ja 第一波", "small-batch-stickers-ja", "P0-ja", "第一波只读 SERP＋首页保护"),
    7: ("支付", "Alipay 支付", "payment-methods", "EXCLUDE", "排除出产品钱词优先级"),
    8: ("产品商业", "本地购买", "paper-bags-gift-bags", "P1-protect", "保护并做实际摘要诊断"),
    9: ("活动", "季节产品 2027", "nengajo-seasonal", "P0-protect", "保护季节页，单独计季节指标"),
    10: ("活动", "官方信息", "c109-event", "P0-protect", "保护信息准确性，不硬转产品词"),
    11: ("活动", "季节产品 2027", "nengajo-seasonal", "P0-protect", "同 #9 季节页保护"),
    12: ("信息", "答案资产", "calendar-blog", "P1-answer", "保答案资产，评估自然规格报价桥"),
    13: ("产品商业", "ja 第一波", "die-cut-stickers-ja", "P0-ja", "第一波只读 SERP＋首页保护"),
    14: ("产品商业", "ja 第一波", "small-batch-stickers-ja", "P0-ja", "与小ロット词同页归簇，不另开冲突卡"),
    15: ("产品商业", "ja 第一波", "transparent-stickers-ja", "P0-ja", "高位零点击先查 SERP，不重写 title"),
    16: ("活动", "C109 活动", "c109-event", "P0-protect", "保护活动资产，与 doujin PDP 分开测量"),
    17: ("产品商业", "ja 第一波", "food-boxes-ja", "P0-ja", "与 #20 组成 ja 食品包装保护／诊断簇"),
    18: ("产品商业", "本地采购", "graduation-yearbook-zh", "P1-protect", "保护首页行，先查摘要与采购适配"),
    19: ("错位", "疑似错位", "perfect-bound-books-en", "DIAGNOSE-ONLY", "不强化销售文案；先查为何获得曝光"),
    20: ("产品商业", "ja 第一波", "food-boxes-ja", "P0-ja", "与食品パッケージ词同簇保护"),
    21: ("产品商业", "价格词", "stickers-category-ja", "P0-ja", "保护 category 行，不写“最安”承诺"),
    22: ("产品商业", "纸袋大词", "paper-bags-zh", "P1-protect", "查是否应由 large-bags 承接，先不改路由"),
    23: ("产品商业", "en 商业池", "food-boxes-en", "P0-en", "补入 en 商业池；保护＋SERP 诊断"),
    24: ("产品商业", "本地商业", "posters-zh-blog", "P1-protect", "保 Blog，核本地意图与真实服务范围"),
    25: ("产品商业", "同 PDP 归簇", "graduation-yearbook-zh", "P1-protect", "与毕业纪念册同 PDP 归簇保护"),
    26: ("信息", "答案资产", "calendar-blog", "P1-answer", "不编造比较名单；保答案与真实选择标准"),
    27: ("产品商业", "标签/卷标", "roll-stickers-ja", "P0-ja", "首页保护＋摘要诊断"),
    28: ("产品商业", "价格词", "saddle-stitch-ja", "P1-protect", "保护，不添加无来源低价比较"),
    29: ("信息", "信息研究", "desk-calendars-ja", "P1-answer", "核信息意图，不把 PDP 硬改销售标题"),
    30: ("活动", "C109 活动", "c109-event", "P0-protect", "与 C109 词同页保护"),
    31: ("产品商业", "工艺/贴纸", "foil-stickers-zh", "P1-protect", "首页保护＋摘要诊断"),
    32: ("产品商业", "价格词", "saddle-stitch-ja", "P1-protect", "与 #28 同页，不建空格变体页"),
    33: ("产品商业", "封筒", "large-envelopes-ja", "P1-protect", "首页保护＋摘要诊断"),
    34: ("品牌", "品牌变体", "brand-home", "P0-protect", "只保护品牌路由，不做非品牌成果"),
    35: ("产品商业", "ja G2 近首页", "waterproof-stickers-ja", "P1-ja-g2", "真值门后进入近首页候选"),
    36: ("信息", "尺寸指南", "flyer-sizes-guide", "P1-answer", "保答案页，评估自然商业桥"),
    37: ("品牌", "品牌变体", "brand-home", "P0-protect", "同 #34 品牌路由保护"),
    38: ("产品商业", "喜帖", "wedding-invitations-zh", "P1-protect", "只读归簇，不新增推荐门页"),
    39: ("产品商业", "户外海报", "outdoor-posters-zh", "P1-protect", "与防水／可移词分开核意图"),
    40: ("待核", "query 语义待核", "eco-flyers-zh", "DIAGNOSE-ONLY", "先核 query 含义与页面匹配，不直接优化"),
    41: ("产品商业", "行业大词", "home-industry-broad", "P0-protect", "首页保护；不另造香港印刷门页"),
    42: ("产品商业", "可移贴", "removable-stickers-zh", "P1-protect", "第二波与 removable 同簇处理"),
    43: ("产品商业", "空格变体", "roll-up-banner-zh-blog", "P1-protect", "保 Blog，核空格变体与真实落地分工"),
    44: ("产品商业", "封筒", "large-envelopes-ja", "P1-protect", "与大型封筒同 PDP 归簇"),
    45: ("产品商业", "工艺承接", "foil-stamping-zh-blog", "P1-protect", "保 Blog，先核工艺承接页"),
    46: ("产品商业", "化妆品盒", "cosmetic-boxes-ja", "P1-protect", "只读 SERP 与真值审查"),
    47: ("产品商业", "菜单/层压", "laminated-menus-ja", "P1-protect", "只读 SERP 与菜单词簇归并"),
    48: ("信息", "尺寸研究", "calendar-sizes-blog", "P1-answer", "保护尺寸 Blog，纳入 D4 页型矩阵"),
}

# 21 protection registry → candidate card mapping (per v2 §6.2 / §9 and by URL/cluster)
# key: id in protection CSV ; value: (card_id, card_scope, mapping_kind)
PROTECTION_CARD = {
    1: ("CARD-FOOD-ZH", "zh-hk food-boxes 规格/FAQ 包（WP1）", "same_url"),
    2: ("CARD-REMOVABLE-ZH", "zh-hk removable stickers（第二波 A，未开卡）", "same_url"),
    3: ("CARD-MENUS-ZH", "zh-hk pvc-menus", "same_url"),
    4: ("CARD-PAPERBAG-JA", "ja eco-paper-bags", "same_url"),
    5: ("CARD-PAPERBAG-ZH", "zh-hk kraft-paper-bags", "same_url"),
    6: ("CARD-CERTIFICATES-ZH", "zh-hk certificates（Blog 主行 + PDP 目标）", "cross_url_cluster"),
    7: ("CARD-PAPERBAG-JA", "ja eco-paper-bags", "same_url"),
    8: ("CARD-BOOKS-EN", "en books（Blog 主行 + category 目标）", "cross_url_cluster"),
    9: ("CARD-POSTERS-ZH", "zh-hk posters 簇（art-posters）", "same_url"),
    10: ("CARD-BANNERS-ZH", "zh-hk banners 簇（roll-up Blog）", "same_url"),
    11: ("CARD-POSTERS-ZH", "zh-hk posters 簇（outdoor-posters）", "same_url"),
    12: ("CARD-FLYERS-EN", "en flyers 簇（flyer-sizes-compared cluster + category）", "cross_url_cluster"),
    13: ("CARD-DOUJIN-EN", "en doujinshi-printing", "same_url"),
    14: ("CARD-BOOKS-EN", "en perfect-bound-books", "same_url"),
    15: ("CARD-CALENDAR-EN", "en calendar 簇（Blog 主行）", "same_url"),
    16: ("CARD-BOOKS-JA", "ja saddle-stitch-booklets", "same_url"),
    17: ("CARD-POSTERS-ZH", "zh-hk posters 簇（a1-posters）", "same_url"),
    18: ("CARD-FLYERS-EN", "en flyers 簇（a4-flyers）", "same_url"),
    19: ("CARD-BANNERS-ZH", "zh-hk banners 簇（首页主行 + category 目标）", "cross_url_cluster"),
    20: ("CARD-CALENDAR-EN", "en calendar 簇（Blog 主行）", "same_url"),
    21: ("CARD-STICKERS-EN", "en stickers 簇（die-cut-stickers）", "same_url"),
}

# ja 7 key commercial words (v2 §8.5 WP5) + 2 special diagnostic words (Batch-R1 checklist)
JA_SEVEN = [
    ("ラベル 印刷 小ロット", "/ja/product/small-batch-stickers/", "small-batch", "protect+diagnose", "64 @8.05 / 68",
     "同国家/设备记录 title link、snippet、搜索功能、前十页型；核小批量、logo、材料与报价输入匹配"),
    ("ステッカー印刷 小ロット ロゴ", "/ja/product/small-batch-stickers/", "small-batch", "protect+diagnose", "19 @10.16 / 19",
     "与小ロット词同页归簇，不拆两张冲突卡"),
    ("型抜きステッカー", "/ja/product/die-cut-stickers/", "die-cut", "protect+diagnose", "20 @7.55 / 20",
     "保护首页行，查刀模/形状/文件说明与实际摘要"),
    ("透明ステッカー", "/ja/product/transparent-stickers/", "transparent", "protect+diagnose", "18 @2.17 / 18",
     "高位零点击先查搜索功能、意图与实际摘要；不因 0 点击直接重写标题"),
    ("食品パッケージ 製作", "/ja/product/food-boxes/", "food-boxes", "protect+diagnose", "17 @6.65 / 17",
     "与 #20 组成 ja 食品包装保护/诊断簇，核真实规格与摘要"),
    ("パッケージ 印刷 食品", "/ja/product/food-boxes/", "food-boxes", "protect+diagnose", "16 @5.06 / 16",
     "同 ja 食品包装保护簇；不把中文食品包装文案直译为日语；不造认证"),
    ("防水ステッカー", "/ja/product/waterproof-stickers/", "waterproof", "protect+diagnose(G2)", "31 @14.00 / 31",
     "与中文 waterproof 共用真值来源，独立记录日语 SERP；中文质量修复未完成前不另开日语排名实验"),
]

SPECIAL_DIAG = [
    ("food grade boxes supplier", "en", "/en/product/food-boxes/", "产品商业", "en 商业池补入",
     "保护＋SERP 诊断"),
    ("buy custom book reports", "en", "/en/product/perfect-bound-books/", "错位(疑似)", "错位诊断",
     "不强化销售文案；先查为何获得曝光"),
]


def main() -> int:
    dyn_path = ROOT / "docs/assets/2026-12-25/independent-evaluation-dynamic-g1-g2-outside-fixed.csv"
    prot_path = ROOT / "docs/assets/2026-12-25/independent-evaluation-experiment-protection-registry.csv"
    dyn = list(csv.DictReader(dyn_path.open(encoding="utf-8-sig")))
    prot = list(csv.DictReader(prot_path.open(encoding="utf-8-sig")))
    assert len(dyn) == 48, f"dynamic rows expected 48, got {len(dyn)}"
    assert len(prot) == 21, f"protection rows expected 21, got {len(prot)}"

    render = json.loads((ASSETS / "batch-r1-render-source-registry.json").read_text(encoding="utf-8"))
    assert render.get("all_exist") is True, "render-source registry says some asset is missing"
    src_by_url = {r["page"]: r["render_source"] for r in render["dynamic48"]}
    prot_src_by_url = {(r["id"], r["field"]): r["render_source"] for r in render["protection21_urls"]}

    out48 = []
    counts = {}
    for idx, (row, i) in enumerate(zip(dyn, range(1, 49)), 1):
        bucket, tag, cluster, priority, first_step = REVIEW[i]
        counts[bucket] = counts.get(bucket, 0) + 1
        out48.append({
            "id": i,
            "locale": row["locale"],
            "query": row["query"],
            "band": row["band"],
            "observed_main_page": row["observed_main_page"],
            "observed_main_position": float(row["observed_main_position"]) if row["observed_main_position"] else None,
            "observed_main_impressions": int(float(row["observed_main_impressions"] or 0)),
            "observed_main_clicks": int(float(row["observed_main_clicks"] or 0)),
            "reviewed_bucket": bucket,
            "bucket_tag": tag,
            "cluster": cluster,
            "priority": priority,
            "first_step": first_step,
            "render_source": src_by_url.get(row["observed_main_page"], "UNRESOLVED"),
            "source_csv_line": row.get("source_csv_line"),
        })
    assert all(r["render_source"] != "UNRESOLVED" for r in out48), "some dynamic page render source unresolved"

    # bucket counts ordered
    order = ["产品商业", "品牌", "活动", "支付", "信息", "错位", "待核"]
    bucket_counts = {k: counts.get(k, 0) for k in order}
    assert sum(bucket_counts.values()) == 48

    out21 = []
    for i, row in enumerate(prot, 1):
        card_id, scope, kind = PROTECTION_CARD[i]
        out21.append({
            "id": i,
            "locale": row["locale"],
            "query": row["query"],
            "current_action": row["current_action"],
            "observed_main_page": row["observed_main_page"],
            "observed_main_position": float(row["observed_main_position"]),
            "observed_main_impressions": int(float(row["observed_main_impressions"] or 0)),
            "target_url": row["target_url"],
            "target_page_position": row["target_page_position"] or None,
            "query_impressions": int(float(row["query_impressions"] or 0)),
            "query_clicks": int(float(row["query_clicks"] or 0)),
            "required_registry": row["required_registry"],
            "card_id": card_id,
            "card_scope": scope,
            "mapping_kind": kind,
            "render_source_main": prot_src_by_url.get((i, "observed_main_page"), "UNRESOLVED"),
            "render_source_target": prot_src_by_url.get((i, "target_url"), "UNRESOLVED") if row["target_url"] else None,
        })
    assert all(r["render_source_main"] != "UNRESOLVED" for r in out21)
    # cross-URL target may have source unresolved for rows where target empty only; verify
    for r in out21:
        if r["target_url"] and r["render_source_target"] == "UNRESOLVED":
            raise AssertionError(f"protection target unresolved: {r['id']} {r['target_url']}")

    # cards summary
    cards = {}
    for r in out21:
        c = cards.setdefault(r["card_id"], {"card_id": r["card_id"], "scope": r["card_scope"],
                                            "queries_protected": [], "mapping_kinds": set()})
        c["queries_protected"].append(r["query"])
        c["mapping_kinds"].add(r["mapping_kind"])
    for c in cards.values():
        c["mapping_kinds"] = sorted(c["mapping_kinds"])
        c["placeholder_free"] = True  # no placeholder tokens in any queries list

    # placeholder check: strategy example placeholder must not appear
    PLACEHOLDER_TOKENS = ["<自动合并完整注册表命中项>", "USE_EXISTING_OR_REGISTRY_GENERATED_ID", "TBD", "待填"]
    for c in cards.values():
        for q in c["queries_protected"]:
            for tok in PLACEHOLDER_TOKENS:
                assert tok not in q, f"placeholder token {tok} in {c['card_id']}"

    # ja 7 + special
    ja_rows = [{"query": q, "target_url": u, "cluster": cl, "action": act, "baseline": base, "note": note}
               for q, u, cl, act, base, note in JA_SEVEN]
    special_rows = [{"query": q, "locale": loc, "target_url": u, "bucket": b, "diagnosis": d, "note": n}
                    for q, loc, u, b, d, n in SPECIAL_DIAG]

    (ASSETS / "batch-r1-intent-review-48.json").write_text(json.dumps({
        "schema_version": "batch-r1-intent-review-v1",
        "captured_at": "2026-12-26",
        "source_strategy": "重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md §5.2/§19",
        "source_csv": "docs/assets/2026-12-25/independent-evaluation-dynamic-g1-g2-outside-fixed.csv",
        "source_csv_sha256": render["source_csv_sha256"],
        "boundary": "48 candidates are NOT 48 money words; brand/event/payment/info/misaligned intents must not count as product-money-word wins",
        "bucket_counts": bucket_counts,
        "items": out48,
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    with (ASSETS / "batch-r1-intent-review-48.csv").open("w", newline="", encoding="utf-8-sig") as fh:
        cols = ["id", "locale", "query", "band", "observed_main_page", "observed_main_position",
                "observed_main_impressions", "observed_main_clicks", "reviewed_bucket", "bucket_tag",
                "cluster", "priority", "first_step", "render_source", "source_csv_line"]
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in out48:
            w.writerow({k: r[k] for k in cols})

    (ASSETS / "batch-r1-protection-mapping-21.json").write_text(json.dumps({
        "schema_version": "batch-r1-protection-mapping-v1",
        "captured_at": "2026-12-26",
        "source_strategy": "重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md §6.2/§9/§19",
        "source_csv": "docs/assets/2026-12-25/independent-evaluation-experiment-protection-registry.csv",
        "rule": "21 experiment-level protections are NOT global freezes; any card touching the same URL/cluster MUST list them in queries_protected with baseline/slices/rollback",
        "items": out21,
        "cards": [{**c, "queries_protected": c["queries_protected"]} for c in cards.values()],
        "ja_seven_key_words": ja_rows,
        "special_diagnosis": special_rows,
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    summary = {
        "generated_at": "2026-12-26",
        "dynamic_total": 48,
        "bucket_counts": bucket_counts,
        "protection_total": 21,
        "cards_count": len(cards),
        "cards": [c["card_id"] for c in cards.values()],
        "ja_seven": len(ja_rows),
        "special_diagnosis": len(special_rows),
        "assets_verified": True,
        "render_sources": render["render_sources"],
    }
    (ASSETS / "batch-r1-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")

    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
