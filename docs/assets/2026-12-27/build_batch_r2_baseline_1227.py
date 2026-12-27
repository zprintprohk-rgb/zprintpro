# -*- coding: utf-8 -*-
"""Batch-R2 baseline pack (read-only): WP1-WP4 baselines from 2026-12-26 GSC query×page,
existing card resolution, comparison-URL pre-registration, slices gap, five-state draft.

Sources:
- docs/assets/2026-12-26/gsc-query-page-28d.csv (sha faad2cdd..., actual_data_end 2026-12-25)
- docs/assets/2026-12-26/gsc-query-page-manifest.json / gsc-bundle-manifest.json
- .hermes/logs/strategy-task-queue.json (existing card states; read-only)
- 重要文件/2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md §8/§12/§19
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
A = ROOT / "docs" / "assets" / "2026-12-27"
CSV = A / "gsc-query-page-28d.csv"
QUEUE = ROOT / ".hermes" / "logs" / "strategy-task-queue.json"

KEY = {"query": "热门查询", "page": "页面", "clicks": "点击次数", "impressions": "展示", "ctr": "点击率(%)", "position": "排名"}


def norm_page(url: str) -> str:
    return url.replace("https://zprintpro.com", "").strip()


def load_rows():
    return list(csv.DictReader(CSV.open(encoding="utf-8-sig")))


def qstats(rows, q):
    sub = [r for r in rows if r[KEY["query"]].strip().lower() == q.lower()]
    if not sub:
        return {"query": q, "status": "NO_VISIBLE_QUERY_ROW_NOT_ZERO", "rows": []}
    imp = sum(float(r[KEY["impressions"]]) for r in sub)
    clk = sum(float(r[KEY["clicks"]]) for r in sub)
    wpos = sum(float(r[KEY["position"]]) * float(r[KEY["impressions"]]) for r in sub)
    out = {
        "query": q,
        "status": "OBSERVED_QUERY_PAGE_ROWS",
        "query_total_impressions": int(imp),
        "query_total_clicks": int(clk),
        "query_ctr_pct": round(clk / imp * 100, 4) if imp else None,
        "query_cross_page_weighted_position": round(wpos / imp, 4) if imp else None,
        "rows": [
            {"page": norm_page(r[KEY["page"]]), "impressions": int(float(r[KEY["impressions"]])),
             "clicks": int(float(r[KEY["clicks"]])),
             "ctr_pct": float(r[KEY["ctr"]]), "position": float(r[KEY["position"]])}
            for r in sorted(sub, key=lambda x: -float(x[KEY["impressions"]]))
        ],
    }
    return out


def main() -> int:
    rows = load_rows()
    sha = hashlib.sha256(CSV.read_bytes()).hexdigest()
    bundle = json.loads((A / "gsc-bundle-manifest.json").read_text(encoding="utf-8"))
    queue = json.loads(QUEUE.read_text(encoding="utf-8"))
    cards_q = queue.get("tasks") or queue.get("cards") or []
    card_by_id = {c.get("task_id"): c for c in cards_q}

    def card_meta(cid):
        c = card_by_id.get(cid, {})
        return {"id": cid, "status": c.get("status"), "approval_gate_satisfied": c.get("approval_gate_satisfied"),
                "next_check": c.get("next_check"), "owner_lane": c.get("owner_lane"), "target": c.get("target")}

    common_slices = ("NOT_AVAILABLE_IN_2026-12-27_EXPORT (csv has only query,page,clicks,impressions,ctr,position; "
                     "country/device/search_type must be pulled from same-slice export at execution; never infer)")
    common_window = ("baseline = GSC 28d effective 2026-11-29..2026-12-25 (27 data days, actual_data_end 2026-12-25); "
                     "post window = equal-length complete PT days after deploy; D7/D14/D28 are observation nodes, not causal gates")
    common_decision = ("SCALE | HOLD | FIX | STOP | INCONCLUSIVE per v2 §12.3: SCALE requires two independent windows same direction + "
                       "comparison group not moving equally + protection intact + truth/inquiry quality no regression + human signoff; "
                       "D28 never auto-SCALE")

    cards = []

    # WP1 zh food-boxes
    cards.append({
        "work_package_id": "WP1-ZH-FOOD-SPEC-RFQ",
        "existing_card": card_meta("TASK-20261229-FOOD-PACKAGING-G2-BRIDGE"),
        "existing_card_relation": "v2 §8.1 指定：队列 priority_rank 22 的 food G2 桥卡 = 同一唯一授权卡；不得另开第二张同 URL 卡",
        "target_url": "/zh-hk/product/food-boxes/",
        "observed_main_page": "/zh-hk/product/food-boxes/",
        "queries_primary": [qstats(rows, "食品包裝印刷")],
        "queries_secondary": [qstats(rows, "食品印刷"), qstats(rows, "食品包裝訂製")],
        "queries_protected": [qstats(rows, "包裝食品 裡印")],
        "route_guardrail_queries": [qstats(rows, "食品包裝袋印刷")],
        "comparison_urls": [
            {"url": "/zh-hk/blog/food-packaging-printing-guide/", "why": "同簇 Blog；本卡只改 PDP 时 Blog 不动（若未来另卡改 Blog 须移出比较组）"},
            {"url": "/zh-hk/category/packaging/", "why": "同品类 category；本卡不改"},
            {"url": "/zh-hk/product/kraft-paper-packaging-box/", "why": "同包装簇 sibling PDP；本卡不改"},
            {"url": "/zh-hk/product/fruit-food-label-stickers/", "why": "在 食品印刷 查询行出现但非目标 PDP；本卡不改"},
        ],
        "mde_draft": ("pre-register at execution from baseline noise: baseline primary 425 imp / 0 clicks (PDP row 215 @13.78); "
                      "zero-click baseline makes proportional CTR MDE undefined → early direction signal = PDP topmost position improves ≥2.0 "
                      "and PDP row clicks ≥1 in two independent equal-length PT windows; formal outcome still query×page clicks/imps/CTR/topmost_position"),
        "confounders": ["2026-12-30 D7 freeze lift / other deploy", "food-packaging Blog separate card (if created) = cross-URL confounder",
                        "Chinese New Year / year-end season", "price/MOQ truth change", "SERP/algorithm update"],
    })

    # WP2 en doujinshi
    cards.append({
        "work_package_id": "WP2-EN-DOUJIN-SPEC-ANCHOR",
        "existing_card": card_meta("TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE"),
        "existing_card_relation": ("v2 §8.2：执行既有 doujin 卡（2027-01-01 门）；精确卡 ID 本轮解析为 TASK-20270101-DOUJINSHI-PDP-ANCHOR-BRIDGE；"
                                   "另有 FIX-20261126-DOUJIN-SEMANTIC-FIX 为语义缺陷修复卡（非排名实验），在 D7 冻结期内不得与排名卡混批"),
        "target_url": "/en/product/doujinshi-printing/",
        "observed_main_page": "/en/product/doujinshi-printing/",
        "queries_primary": [qstats(rows, "doujinshi printing")],
        "queries_protected": [qstats(rows, "doujin printing"), qstats(rows, "c109 doujin"), qstats(rows, "c109 doujinshi")],
        "event_asset_isolation": {
            "assets": ["/en/comiket-c109/"],
            "queries": ["c109 doujin", "c109 doujinshi", "c109 doujinshi convention official website"],
            "rule": "C109 活动资产单独测量，不与 doujin PDP 合并、不编辑 C109 任何文件",
        },
        "comparison_urls": [
            {"url": "/en/category/japan-doujin/", "why": "同簇 category；仅当本卡选 B（只改 PDP）时不改；若选 A 改本页则必须移出比较组"},
            {"url": "/en/product/perfect-bound-books/", "why": "附近装订类 PDP（未改）"},
            {"url": "/en/product/saddle-stitch-booklets/", "why": "附近小册子 PDP（未改）"},
            {"url": "/en/blog/doujin-circle-printing-guide/", "why": "同域同人相关 Blog（未改）"},
        ],
        "mde_draft": ("baseline primary 76 imp / 0 clicks (PDP row 66 @12.36); early signal = PDP position into ≤10 sustained and clicks ≥1 "
                      "in two independent equal-length PT windows; formal outcome = query×page clicks/imps/CTR/topmost_position"),
        "confounders": ["C109 event traffic (isolated, not merged)", "D7 freeze lift", "year-end season",
                        "price/MOQ truth change", "SERP/algorithm update"],
    })

    # WP3 en catalog path A
    cards.append({
        "work_package_id": "WP3-EN-CATALOG-BLOG-RFQ-BRIDGE",
        "existing_card": card_meta("TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION"),
        "existing_card_relation": "v2 §8.3 指定 existing_experiment_id = TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION；按既有卡唯一范围执行",
        "target_url": "/en/product/catalog-printing/",
        "target_note": "PDP 仅作报价落点，不是本轮正文改写目标；不写 PDP title",
        "observed_main_page": "/en/blog/catalog-printing-china-supplier-guide/",
        "queries_primary": [qstats(rows, "china catalog printing")],
        "queries_secondary": [qstats(rows, "catalog printing china"), qstats(rows, "catalogue printing china"),
                              qstats(rows, "catalogs printing china")],
        "queries_protected": [qstats(rows, "bulk catalog printing"), qstats(rows, "wholesale catalog printing")],
        "comparison_urls": [
            {"url": "/en/product/catalog-printing/", "why": "桥接落点 PDP；本轮非正文改写目标（若未来轮改 PDP 须重新登记比较组）"},
            {"url": "/en/category/books/", "why": "同印品类 category（未改）"},
            {"url": "/en/product/perfect-bound-books/", "why": "同印品 sibling PDP（未改）"},
            {"url": "/en/blog/flyer-printing-guide/", "why": "同站 en 长文 Blog（未改，作季节对照）"},
        ],
        "mde_draft": ("baseline primary 96 imp / 0 clicks (Blog row 83 @13.46; PDP 11 @21.82); "
                      "primary outcome = Blog row query×page position/clicks; bridge click = secondary only (never an order); "
                      "early signal = Blog position into ≤10 or clicks ≥1 in two windows"),
        "confounders": ["PDP title/body not changed", "catalogue/catalogs spelling variants not separate pages",
                        "D7 freeze lift", "holiday season", "SERP/algorithm update"],
    })

    # WP4 en adhesive posters — conditional dependency
    cards.append({
        "work_package_id": "WP4-EN-ADHESIVE-SPEC-RFQ",
        "existing_card": {"id": None, "status": "CONDITIONAL_NO_SEPARATE_CARD",
                          "note": "v2 §8.4：与 TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION 路径关系先解析；不另建重复卡"},
        "dependency": {
            "verdict": "LEARNING_DEPENDENCY_ON_CATALOG_PATH_A (保留 A→B)",
            "evidence": ("TASK-20261231-EN-CATALOG-D7-GATED-EXPANSION write_scope ②: 若 PDP 行已进 ≤20 → 把同类「采购规格清单」"
                         "模块单变量复用到 adhesive-posters PDP；即 adhesive 复用 catalog 的已验收模块"),
            "consequence": "adhesive 不能独立过门；必须等 catalog 路径 A 达预定学习门后方可开卡；不得把 catalog 效果算给 adhesive",
        },
        "target_url": "/en/product/adhesive-posters/",
        "observed_main_page": "/en/product/adhesive-posters/",
        "queries_primary": [qstats(rows, "adhesive posters")],
        "queries_secondary": [qstats(rows, "self adhesive poster printing"), qstats(rows, "adhesive poster print"),
                              qstats(rows, "adhesive poster printing"), qstats(rows, "peel and stick posters wholesale")],
        "comparison_urls": [
            {"url": "/en/product/a2-posters/", "why": "同 category posters sibling PDP（未改）"},
            {"url": "/en/product/outdoor-posters/", "why": "同 category posters sibling PDP（未改）"},
            {"url": "/en/category/posters/", "why": "同 category（未改）"},
        ],
        "mde_draft": ("baseline primary 64 imp / 0 clicks (PDP 64 @11.14); 位次接近首页，clicks/CTR 为重要结果指标；"
                      "early signal = position ≤10 sustained + clicks ≥1 in two independent windows"),
        "confounders": ["catalog module reuse (A→B dependency)", "D7 freeze lift", "year-end season",
                        "price/MOQ truth change", "SERP/algorithm update"],
    })

    for c in cards:
        c["slices"] = common_slices
        c["window_plan"] = common_window
        c["decision_states"] = common_decision
        c["serp_status"] = "PENDING_APPROVED_SERP_CAPTURE (v2 禁止自动化 Google scraping；需合规人工/授权 SERP 记录)"
        c["status"] = "DRAFT_READ_ONLY (no src change; gate applies)"

    wp5 = {
        "status": "DRAFT_READ_ONLY_PROTECT_ONLY",
        "clusters": ["small-batch", "die-cut", "transparent", "food-boxes", "waterproof"],
        "words": [
            {"query": "ラベル 印刷 小ロット", "target": "/ja/product/small-batch-stickers/", "cluster": "small-batch", "baseline_v2": "64 @8.05 / 68"},
            {"query": "ステッカー印刷 小ロット ロゴ", "target": "/ja/product/small-batch-stickers/", "cluster": "small-batch", "baseline_v2": "19 @10.16 / 19"},
            {"query": "型抜きステッカー", "target": "/ja/product/die-cut-stickers/", "cluster": "die-cut", "baseline_v2": "20 @7.55 / 20"},
            {"query": "透明ステッカー", "target": "/ja/product/transparent-stickers/", "cluster": "transparent", "baseline_v2": "18 @2.17 / 18"},
            {"query": "食品パッケージ 製作", "target": "/ja/product/food-boxes/", "cluster": "food-boxes", "baseline_v2": "17 @6.65 / 17"},
            {"query": "パッケージ 印刷 食品", "target": "/ja/product/food-boxes/", "cluster": "food-boxes", "baseline_v2": "16 @5.06 / 16"},
            {"query": "防水ステッカー", "target": "/ja/product/waterproof-stickers/", "cluster": "waterproof", "baseline_v2": "31 @14.00 / 31"},
        ],
        "serp_status": "PENDING_APPROVED_SERP_CAPTURE (same-country / same-device)",
        "note": "本批只做保护与只读基线；不先改 title；中文质量修复未完成前不另开日语排名实验",
    }

    out = {
        "schema_version": "batch-r2-baseline-pack-v2-2026-12-27refresh",
        "captured_at": "2026-12-27",
        "source_csv": "docs/assets/2026-12-26/gsc-query-page-28d.csv",
        "source_csv_sha256": sha,
        "window": {"requested": "2026-11-29..2026-12-26", "actual_data_end": bundle.get("actual_data_end"),
                   "effective": bundle.get("effective_data_window")},
        "cards": cards,
        "wp5_ja": wp5,
        "read_only_boundary": "zero src change, zero queue status edit, zero SERP scraping, zero push",
    }
    (A / "batch-r2-baseline-pack-20261227.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # flat CSV for machine consumption
    flat = []
    for c in cards:
        for grp in ("queries_primary", "queries_secondary", "queries_protected", "route_guardrail_queries"):
            for item in c.get(grp, []) or []:
                flat.append({"work_package_id": c["work_package_id"], "group": grp, "query": item["query"],
                             "status": item["status"],
                             "query_total_impressions": item.get("query_total_impressions"),
                             "query_total_clicks": item.get("query_total_clicks"),
                             "rows_json": json.dumps(item.get("rows", []), ensure_ascii=False)})
    with (A / "batch-r2-baseline-rows-20261227.csv").open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=["work_package_id", "group", "query", "status",
                                           "query_total_impressions", "query_total_clicks", "rows_json"])
        w.writeheader()
        for r in flat:
            w.writerow(r)

    summary = {"cards": [c["work_package_id"] for c in cards], "queries_extracted": len(flat),
               "wp5_words": len(wp5["words"]), "csv_sha": sha}
    (A / "batch-r2-summary-20261227.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
