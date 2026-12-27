# -*- coding: utf-8 -*-
"""Batch-R3 generator (read-only): P0-C pet-food truth audit + P0-B waterproof/removable
truth audit + D4 calendar page-type matrix. Per v2 strategy §7.2/§7.3/§9.1/§9.5/§19.

All findings are pre-registered repair packages only. Zero src change: fixes are
quality_repair_package, gated by the 12-30 D7 freeze + K3 authorization + card flow.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
A = ROOT / "docs" / "assets" / "2026-12-27"

PET_FOOD = "pet-food-sticker-printing-guide"


def load_blog(loc, slug):
    d = json.loads((ROOT / f"src/data/blog-data/{loc}.json").read_text(encoding="utf-8"))
    return d.get(slug)


def pdp_truth(slug):
    t = (ROOT / "src/data/products.ts").read_text(encoding="utf-8")
    i = t.find(f"slug: '{slug}'")
    if i < 0:
        return None
    s = t.rfind("{", 0, i)
    d = 0
    j = s
    while j < len(t):
        if t[j] == "{":
            d += 1
        elif t[j] == "}":
            d -= 1
            if d == 0:
                break
        j += 1
    blk = t[s:j + 1]
    import re
    out = {"slug": slug}
    for k in ("basePrice", "basePriceEn", "basePriceJa", "minQuantity", "material"):
        m = re.search(rf"\b{k}\s*:\s*(['\"]?)([^'\",]+)\1", blk)
        if m:
            out[k] = m.group(2)
    return out


def main() -> int:
    A.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader((ROOT / "docs/assets/2026-12-26/gsc-query-page-28d.csv").open(encoding="utf-8-sig")))

    # ------------------------------------------------------------------
    # P0-C pet-food-sticker three-language audit
    # ------------------------------------------------------------------
    pet = {"schema_version": "batch-r3-p0c-pet-food-audit-v1", "slug": PET_FOOD,
           "audit_date": "2026-12-27", "read_only": True,
           "pdp_truth": pdp_truth("fruit-food-label-stickers"),
           "locales": {}, "guard_evidence": "check-brand-mentions.mjs --strict A-class 0 hits (Siegwerk not in watchlist -> manual §0.23 judgment still applies)"}

    for loc in ("zh-hk", "en", "ja"):
        e = load_blog(loc, PET_FOOD)
        c = (e or {}).get("content") or ""
        item = {"present": bool(e), "content_chars": len(c),
                "meta_in_blog_posts_ts": None,
                "findings": []}
        # literal markdown tables
        tbl = [m.group(0)[:60].replace("\n", " ⏎ ") for m in
               (c and __import__("re").finditer(r"\|[^\n]*\n\|\s*-{2,}[^\n]*", c)) or []]
        if tbl:
            item["findings"].append({"id": f"{loc}-MD-TABLE", "severity": "high",
                                     "type": "literal_markdown_table",
                                     "count": len(tbl), "evidence": tbl[:3],
                                     "note": "blog renderer has no markdown-table converter; clients see raw pipe rows"})
        # broken sentence
        import re as _re
        broken = _re.findall(r"[^\n]{0,30}提供 / EU LFGB[^\n]{0,40}|[^\n]{0,30}provide / EU LFGB[^\n]{0,40}", c)
        if broken:
            item["findings"].append({"id": f"{loc}-BROKEN-SLASH", "severity": "high",
                                     "type": "broken_sentence",
                                     "evidence": broken[:2],
                                     "note": "orphan '/ EU LFGB' — likely stripped cert name left half-sentence"})
        # malformed h2 (artifact from stripped link)
        malformed = _re.findall(r"<h2>[^<]*\s\.\s[^<]*</h2>", c)
        if malformed:
            item["findings"].append({"id": f"{loc}-MALFORMED-H2", "severity": "medium",
                                     "type": "malformed_heading",
                                     "evidence": [m[:80] for m in malformed[:3]]})
        # unsourced claims
        claims = []
        for pat, name in [
            (r"Siegwerk", "third_party_ink_brand"),
            (r"過到 FDA 21 CFR|meet FDA 21 CFR|FDA / EU LFGB 認證|FDA / EU LFGB certified|LFGB 認證油墨證書", "certification_assertion"),
            (r"25% 主人|25% of pet parents", "unsourced_survey_number"),
            (r"US\$140\s?billion|1400\s?亿|140 billion", "unsourced_market_stat"),
            (r"EU EFSA|APAC regulators require", "regulatory_citation_unverified"),
            (r"FSC Mix Credit", "fsc_product_claim"),
        ]:
            hits = _re.findall(pat, c)
            if hits:
                claims.append({"type": name, "count": len(hits)})
        if claims:
            item["findings"].append({"id": f"{loc}-UNSOURCED-CLAIMS", "severity": "high",
                                     "type": "unsourced_claims", "claims": claims,
                                     "note": "§0.23/§0.36.2: no verifiable source; certify claims must become order-confirmation wording or be removed"})
        # MOQ / price vs PDP truth
        moq_claims = _re.findall(r"[^\n]{0,20}(?:100 張起|500 張起|1,000 張起|from 500 pieces|100 pieces|1,000 pieces)[^\n]{0,40}", c)
        if moq_claims:
            item["findings"].append({"id": f"{loc}-MOQ-MISMATCH", "severity": "high",
                                     "type": "moq_truth_mismatch",
                                     "evidence": [m.strip()[:80] for m in moq_claims[:4]],
                                     "pdp_truth_minQuantity": item.get("pdp_truth") or None,
                                     "note": "逐 SKU 对照：「標準防水貼紙 500 張起」与 fruit-food-label-stickers PDP minQuantity=500 一致；「模切貼紙 100 張起」与 die-cut-stickers PDP minQuantity=10 不一致；「定制形狀 1,000 張起」无对应 SKU 真值。修复须逐条对齐 products.ts 或删除，不得批量猜改"})
        pet["locales"][loc] = item

    pet["pdp_truths"] = {s: pdp_truth(s) for s in
                         ("fruit-food-label-stickers", "die-cut-stickers", "waterproof-stickers")}
    pet["repair_gate"] = ("quality_repair_package draft only; src/data/blog-data/*.json frozen until 2026-12-30 D7 lift; "
                          "meta/title fixes need separate K3 approval per §7.3; blog lane currently owns en.json (calendar card)")

    # ------------------------------------------------------------------
    # P0-B waterproof / removable truth audit
    # ------------------------------------------------------------------
    p0b = {"schema_version": "batch-r3-p0b-waterproof-removable-audit-v1", "audit_date": "2026-12-27",
           "read_only": True,
           "removable_stickers": {
               "pdp_truth": pdp_truth("removable-stickers"),
               "findings": [
                   {"id": "REM-ABS-RESIDUE", "severity": "high", "type": "absolute_promise",
                    "claim": "移除後不留殘膠 / no residue（zh ×3、en ×2、ja ×1 处）",
                    "rule": "TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE write_scope 明文禁写『绝不残胶』类绝对承诺；v2 §9.1 removable 只写可移除场景与残胶风险边界",
                    "repair_direction": "改为风险边界表述（表面/时间/移除条件按订单确认），逐句重写不整批替换"},
                   {"id": "REM-SUPERLATIVE", "severity": "medium", "type": "superlative_claim",
                    "claim": "「最X/best」类表述 ×2（en/zh）", "repair_direction": "撤除或改为可验证描述"},
               ],
           },
           "waterproof_stickers": {
               "pdp_truth": pdp_truth("waterproof-stickers"),
               "findings": [
                   {"id": "WP-DURABILITY-UNQUALIFIED", "severity": "medium", "type": "unqualified_durability",
                    "claim": "「防水防曬耐磨，適合戶外使用」未限定寿命/条件（zh 1 处主描述，en/ja 同步）",
                    "repair_direction": "户外寿命按真值并加使用边界（表面/时长/订单确认）；不写无来源年限"},
               ],
           },
           "baseline_route_note": "戶外貼紙 12-24 基线：waterproof PDP 151@18.29 / removable PDP 132@31.31（既有卡 write_scope 证据）",
           "repair_gate": "quality_repair_package draft; src frozen until 2026-12-30; second-wave A experiment needs P0 online acceptance + clean PT window + K3"}

    # ------------------------------------------------------------------
    # D4 calendar page-type matrix (read-only prep)
    # ------------------------------------------------------------------
    def qrow(q):
        sub = [r for r in rows if r["热门查询"].strip() == q]
        out = {"query": q, "total_impressions": int(sum(float(r["展示"]) for r in sub)),
               "total_clicks": int(sum(float(r["点击次数"]) for r in sub)),
               "rows": [{"page": r["页面"].replace("https://zprintpro.com", ""),
                         "impressions": int(float(r["展示"])), "position": float(r["排名"])}
                        for r in sorted(sub, key=lambda x: -float(x["展示"]))[:6]]}
        return out

    d4 = {"schema_version": "batch-r3-d4-calendar-matrix-v1", "audit_date": "2026-12-27", "read_only": True,
          "skus": ["calendars", "custom-calendars", "desk-calendars", "magnetic-calendars",
                   "mini-calendars", "photo-frame-calendars", "wall-calendars"],
          "queries": [qrow("月曆印刷"), qrow("月曆訂製"), qrow("訂做月曆"), qrow("月曆")],
          "drift_note": "12-25 基线 PDP 346@22.62 → 12-26 341@23.03；category 241@40.26 → 245@40.07（窗口滚动，结构未变）",
          "page1_asset_note": "/zh-hk/blog/2027-monthly-calendar-printing-timetable/ 7 imp @8.29（唯一月曆词首页行）",
          "decision_status": "D4 = 先 SERP 复核后 K3 终裁（v2 §9.5）；SERP 待合规源；本矩阵只预注册页型分工",
          "page_type_matrix": [
              {"page_type": "PDP custom-calendars", "role": "主词主承接（月曆印刷/月曆訂製 PDP 行）", "constraint": "PDP/category 不同轮改（v2 §9.5 硬保护）"},
              {"page_type": "category/calendars", "role": "泛词与品类导航", "constraint": "不同轮改"},
              {"page_type": "blog calendar-printing-guide", "role": "信息词与答案资产", "constraint": "月曆尺寸/大小 Blog 为硬保护词"},
              {"page_type": "blog 2027 timetable", "role": "时效/档期词（首页行 @8.29）", "constraint": "D7 冻结，9/15 类硬截止语言季资产"},
          ]}

    (A / "batch-r3-p0c-pet-food-truth-audit.json").write_text(json.dumps(pet, ensure_ascii=False, indent=1), encoding="utf-8")
    (A / "batch-r3-p0b-waterproof-removable-truth-audit.json").write_text(json.dumps(p0b, ensure_ascii=False, indent=1), encoding="utf-8")
    (A / "batch-r3-d4-calendar-page-type-matrix.json").write_text(json.dumps(d4, ensure_ascii=False, indent=1), encoding="utf-8")

    summary = {"pet_food_findings": {loc: [f["id"] for f in v["findings"]] for loc, v in pet["locales"].items()},
               "p0b_findings": [f["id"] for f in p0b["removable_stickers"]["findings"] + p0b["waterproof_stickers"]["findings"]],
               "d4_queries": [q["query"] for q in d4["queries"]]}
    (A / "batch-r3-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
