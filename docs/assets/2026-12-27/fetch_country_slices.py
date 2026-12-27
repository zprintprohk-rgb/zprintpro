# -*- coding: utf-8 -*-
"""Read-only GSC API country slices (hkg, jpn, usa) for D4 / zh-hk / ja / en money keyword mapping.

Uses existing scripts/fetch_gsc_data.py auth + client builder (read-only scope).
Writes ONLY into docs/assets/2026-12-27/country-slices/. No src/ or queue writes.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
import fetch_gsc_data as gsc  # noqa: E402  (import sets proxy env as in production script)

OUT = ROOT / "docs" / "assets" / "2026-12-27" / "country-slices"
OUT.mkdir(parents=True, exist_ok=True)

START = "2026-11-29"  # matches 2026-12-27 bundle effective window
END = "2026-12-25"    # verified global actual_data_end in 12-27 bundle


def fetch_filtered(client, site_url, country, dimensions):
    body = {
        "startDate": START,
        "endDate": END,
        "dimensions": dimensions,
        "rowLimit": 25000,
        "startRow": 0,
        "dimensionFilterGroups": [{"filters": [{"dimension": "country", "operator": "equals", "expression": country}]}],
    }
    rows = []
    while True:
        resp = client.searchanalytics().query(siteUrl=site_url, body=body).execute()
        batch = resp.get("rows", [])
        rows.extend(batch)
        if len(batch) < 25000:
            break
        body["startRow"] += len(batch)
    return rows


def locale_of(url: str):
    p = url.split("zprintpro.com", 1)[-1]
    for loc in ("zh-hk", "en", "ja"):
        if p == f"/{loc}/" or p.startswith(f"/{loc}/"):
            return loc
    return None


def summarize_items(items):
    imps = sum(x["impressions"] for x in items)
    clicks = sum(x["clicks"] for x in items)
    wpos = sum(x["position"] * x["impressions"] for x in items) / imps if imps else None
    main = max(items, key=lambda x: (x["impressions"], -x["position"], x["page"]))
    return {
        "query_impressions": imps,
        "query_clicks": clicks,
        "query_ctr_pct": round(clicks * 100 / imps, 4) if imps else 0.0,
        "query_weighted_position": round(wpos, 2) if wpos is not None else None,
        "main_page": main["page"],
        "main_impressions": main["impressions"],
        "main_clicks": main["clicks"],
        "main_position": round(main["position"], 2),
        "page_rows": [
            {"page": x["page"], "impressions": x["impressions"], "clicks": x["clicks"], "position": round(x["position"], 2)}
            for x in sorted(items, key=lambda x: -x["impressions"])[:8]
        ],
    }


def main():
    env = gsc.load_env()
    ok, info, key_path, site_url = gsc.ensure_auth(env)
    if not ok:
        raise SystemExit(f"auth failed: {info}")
    client = gsc.build_client(key_path, info)

    countries = ["hkg", "jpn", "usa"]
    raw_by_country = {}
    manifest = {
        "generated_at": datetime.now(timezone(timedelta(hours=8))).isoformat(),
        "window": f"{START}..{END}",
        "method": "Google Search Console Search Analytics API searchanalytics.query with dimensionFilterGroups country equals (read-only). country=country of search user (Hong Kong / Japan / United States), NOT locale.",
        "countries": {},
    }

    for c in countries:
        rows = fetch_filtered(client, site_url, c, ["query", "page"])
        parsed = []
        with (OUT / f"{c}-query-page.csv").open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["query", "page", "clicks", "impressions", "ctr_pct", "position"])
            for r in rows:
                q, u = r["keys"][0], r["keys"][1]
                cl, im, po = int(r["clicks"]), int(r["impressions"]), float(r["position"])
                parsed.append({"query": q, "page": u, "clicks": cl, "impressions": im, "position": po})
                w.writerow([q, u, cl, im, round(r["ctr"] * 100, 4), round(po, 4)])
        # independent recount of written CSV
        with (OUT / f"{c}-query-page.csv").open("r", encoding="utf-8-sig") as f:
            rr = list(csv.DictReader(f))
        csv_im = sum(int(x["impressions"]) for x in rr)
        csv_cl = sum(int(x["clicks"]) for x in rr)
        api_im = sum(x["impressions"] for x in parsed)
        api_cl = sum(x["clicks"] for x in parsed)
        assert (csv_im, csv_cl) == (api_im, api_cl)
        raw_by_country[c] = parsed
        manifest["countries"][c] = {
            "rows": len(parsed),
            "clicks": api_cl,
            "impressions": api_im,
            "ctr_pct": round(api_cl * 100 / api_im, 4) if api_im else 0,
            "sha256": hashlib.sha256((OUT / f"{c}-query-page.csv").read_bytes()).hexdigest(),
            "csv_recount_agrees": True,
        }

    # Country date coverage check (property per-date filtered by country)
    for c in countries:
        drows = fetch_filtered(client, site_url, c, ["date"])
        dates = sorted(r["keys"][0] for r in drows)
        manifest["countries"][c]["actual_min_date"] = dates[0] if dates else None
        manifest["countries"][c]["actual_max_date"] = dates[-1] if dates else None
        manifest["countries"][c]["date_rows"] = len(dates)

    summary = {"manifest": manifest, "hkg": {}, "jpn": {}, "usa": {}}

    # HKG analysis
    hkg = raw_by_country["hkg"]
    hkg_zh = [x for x in hkg if locale_of(x["page"]) == "zh-hk"]
    hkg_zh_q = defaultdict(list)
    for x in hkg_zh:
        hkg_zh_q[x["query"]].append(x)
    hkg_all_q = defaultdict(list)
    for x in hkg:
        hkg_all_q[x["query"]].append(x)

    cal_words = [q for q in hkg_all_q if ("月曆" in q or "年曆" in q or "日历" in q or "calendar" in q.lower())]
    cal_list = sorted(
        [{"query": q, **summarize_items(hkg_all_q[q])} for q in cal_words],
        key=lambda r: -r["query_impressions"],
    )
    tracked_cal = {q: summarize_items(hkg_all_q[q]) for q in ["月曆印刷", "月曆訂製", "訂制月曆", "訂製月曆", "月曆尺寸", "月曆"] if q in hkg_all_q}

    # HKG top zh-hk money queries by impressions (exclude brand home? keep brand flag)
    top_hkg_zh = sorted(
        [{"query": q, "is_brand": ("智印" in q or "zprintpro" in q.lower()), **summarize_items(v)} for q, v in hkg_zh_q.items()],
        key=lambda r: -r["query_impressions"],
    )[:50]
    # HKG words where position <= 20 and impressions >= 5
    hkg_striking = [r for r in top_hkg_zh if r["main_position"] <= 20]
    summary["hkg"] = {
        "tracked_calendar_words": tracked_cal,
        "all_calendar_queries_top25": cal_list[:25],
        "top50_zh_hk_landing_queries": top_hkg_zh,
        "striking_within_top50_pos_le20": hkg_striking,
    }

    # JPN analysis
    jpn = raw_by_country["jpn"]
    jpn_q = defaultdict(list)
    for x in jpn:
        if locale_of(x["page"]) == "ja":
            jpn_q[x["query"]].append(x)
    ja_targets = [
        "ラベル 印刷 小ロット", "ステッカー印刷 小ロット ロゴ", "型抜きステッカー", "透明ステッカー",
        "食品パッケージ 製作", "パッケージ 印刷 食品", "防水ステッカー", "ステッカー印刷", "シール印刷",
        "ラベル印刷", "ラベル 印刷", "オリジナルステッカー", "ステッカー 印刷 小ロット", "冊子印刷", "ポスター印刷",
    ]
    summary["jpn"] = {
        "tracked_ja_words": {q: summarize_items(jpn_q[q]) for q in ja_targets if q in jpn_q},
        "top40_ja_landing_queries": sorted(
            [{"query": q, **summarize_items(v)} for q, v in jpn_q.items()], key=lambda r: -r["query_impressions"]
        )[:40],
    }

    # USA analysis
    usa = raw_by_country["usa"]
    usa_q = defaultdict(list)
    for x in usa:
        if locale_of(x["page"]) == "en":
            usa_q[x["query"]].append(x)
    en_targets = [
        "waterproof stickers", "custom waterproof stickers", "removable stickers", "custom stickers",
        "die cut stickers", "clear stickers", "stickers bulk", "small batch stickers",
        "custom food boxes", "food boxes", "food grade boxes supplier",
        "doujinshi printing", "doujin printing", "china catalog printing", "catalog printing china", "bulk catalog printing",
        "adhesive posters", "self adhesive poster printing", "custom book printing", "paperback book printing",
        "buy custom book reports", "custom paper bags", "custom brochures", "flyer printing",
    ]
    summary["usa"] = {
        "tracked_en_words": {q: summarize_items(usa_q[q]) for q in en_targets if q in usa_q},
        "top50_usa_en_landing_queries": sorted(
            [{"query": q, **summarize_items(v)} for q, v in usa_q.items()], key=lambda r: -r["query_impressions"]
        )[:50],
    }

    (OUT / "country-slices-summary.json").write_text(
        json.dumps({"manifest": manifest, **{k: summary[k] for k in ("hkg", "jpn", "usa")}}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    print("\nHKG tracked calendar words:")
    for q, v in summary["hkg"]["tracked_calendar_words"].items():
        print(q, "tot_imps=", v["query_impressions"], "clicks=", v["query_clicks"], "main=", v["main_page"], f"{v['main_impressions']}@{v['main_position']}", "rows=", [(p["page"].split('zprintpro.com')[-1], p["impressions"], p["position"]) for p in v["page_rows"][:4]])


if __name__ == "__main__":
    main()
