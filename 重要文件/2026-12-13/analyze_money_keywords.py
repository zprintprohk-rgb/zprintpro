from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd

def _find_repo_root(start: Path) -> Path:
    p = start.resolve().parent
    for cand in (p, *p.parents):
        if (cand / "AGENTS.md").exists() and (cand / "src").is_dir():
            return cand
    raise RuntimeError(f"repo root not found from {start}")

ROOT = _find_repo_root(Path(__file__))
CURRENT = ROOT / "docs/assets/2026-12-12/gsc-query-page-28d.csv"
PREVIOUS = ROOT / "docs/assets/2026-12-08/gsc-query-page-28d.csv"
OUT = ROOT / "docs/assets/2026-12-13"
OUT.mkdir(parents=True, exist_ok=True)

COLS = {
    "热门查询": "query",
    "页面": "page",
    "点击次数": "clicks",
    "展示": "impressions",
    "点击率(%)": "ctr_pct",
    "排名": "position",
}

CATEGORY_PATHS = {
    "paper-bags": "paper-bags",
    "flyers": "flyers",
    "stickers": "stickers",
    "packaging": "packaging",
    "posters": "posters",
    "banners": "banners",
    "books": "books",
    "menus": "menus",
    "envelopes": "envelopes",
    "calendars": "calendars",
    "red-packets": "red-packets",
    "educational": "educational",
    "greeting-cards": "greeting-cards",
    "wedding-invitations": "wedding-invitations",
    "place-cards": "place-cards",
    "japan-doujin": "japan-doujin",
}
EN_CATEGORIES = list(CATEGORY_PATHS)

ZH_CURATED = {
    "海報印刷", "印海報", "poster 印刷", "月曆印刷", "月曆訂製", "貼紙印刷",
    "食品包裝印刷", "食品印刷", "紙袋印刷", "印刷紙袋", "訂做紙袋", "書刊印刷",
    "印書", "宣傳單張印刷", "宣傳單張", "包裝盒訂製", "包裝盒印刷", "紙盒印刷",
    "紙盒訂製", "騎馬釘印刷", "騎馬釘書刊", "戶外貼紙", "可移貼紙", "透明貼紙",
    "透明貼紙印刷", "透明貼紙 印刷", "即日印刷", "a1 印刷 即日", "a2 印刷",
    "證書印刷", "易拉架印刷", "印刷公司", "印刷", "小冊子印刷", "摺頁印刷",
    "利是封印刷", "學校印刷", "喜帖印刷", "禮盒訂製",
}

EN_CURATED = {
    "china catalog printing", "catalog printing china", "catalogue printing china",
    "catalogs printing china", "bulk catalog printing", "wholesale catalog printing",
    "small batch sticker printing", "small batch stickers", "small batch label printing",
    "cheap die cut stickers with unique custom shapes.", "doujinshi printing",
    "exercise book printing", "school exercise book printing",
    "cheap saddle stitch booklet printing wholesaler", "a2 poster printing",
    "double sided flyers", "paper bag thickness guide", "paper bag print file requirements",
    "importing paper bags faq", "calendar sizes", "bulk desk calendars",
}

EXACT_RECOMMENDATIONS = {
    "small batch sticker printing": "/en/product/small-batch-stickers/",
    "small batch stickers": "/en/product/small-batch-stickers/",
    "doujinshi printing": "/en/product/doujinshi-printing/",
    "doujin printing": "/en/product/doujinshi-printing/",
    "china catalog printing": "/en/product/catalog-printing/",
    "catalog printing china": "/en/product/catalog-printing/",
    "catalogue printing china": "/en/product/catalog-printing/",
    "catalogs printing china": "/en/product/catalog-printing/",
    "bulk catalog printing": "/en/product/catalog-printing/",
    "wholesale catalog printing": "/en/product/catalog-printing/",
    "騎馬釘印刷": "/zh-hk/product/saddle-stitch-booklets/",
    "騎馬釘書刊": "/zh-hk/product/saddle-stitch-booklets/",
    "可移貼紙": "/zh-hk/product/removable-stickers/",
    "透明貼紙": "/zh-hk/product/transparent-stickers/",
    "透明貼紙印刷": "/zh-hk/product/transparent-stickers/",
    "透明貼紙 印刷": "/zh-hk/product/transparent-stickers/",
    "證書印刷": "/zh-hk/product/certificates/",
    "即日印刷": "/zh-hk/services/rush-printing-delivery/",
    "a1 印刷 即日": "/zh-hk/product/a1-posters/",
    "a2 印刷": "/zh-hk/product/a2-posters/",
    "易拉架印刷": "/zh-hk/product/roll-up-banners/",
}

INFO_PATTERN = re.compile(
    r"guide|sizes?|thickness|requirements?|how|what|vs\b|faq|template|artwork|design|price|cost|"
    r"規格|尺寸|大小|材質|指南|點樣|如何|教學|設計|刀模|出血|檔案|文件",
    re.I,
)
MONEY_PATTERN = re.compile(
    r"print|printing|custom|wholesale|bulk|cheap|price|cost|supplier|china|small batch|"
    r"印刷|訂|订|印書|印海報|即日|急件|價錢|價格|報價|公司|廠|批發|定制|訂製|買|买",
    re.I,
)


def load(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path).rename(columns=COLS)
    for col in ["clicks", "impressions", "ctr_pct", "position"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0.0)
    df["query"] = df["query"].astype(str).str.strip()
    df["query_key"] = df["query"].str.lower()
    df["locale"] = df["page"].map(page_locale)
    return df


def page_locale(url: str) -> str:
    parts = urlparse(url).path.strip("/").split("/")
    return parts[0] if parts and parts[0] in {"zh-hk", "en", "ja"} else "other"


def path_of(url: str) -> str:
    return urlparse(url).path


def page_type(url: str) -> str:
    path = path_of(url)
    if "/category/" in path:
        return "CATEGORY"
    if "/product/" in path:
        return "PDP"
    if "/blog/" in path:
        return "BLOG"
    if "/guide/" in path:
        return "GUIDE"
    if "/services/" in path or "/service/" in path:
        return "SERVICE"
    if path.rstrip("/") in {"/zh-hk", "/en", "/ja"}:
        return "HOME"
    return "OTHER"


def topic(query: str) -> str:
    q = query.lower()
    rules = [
        ("japan-doujin", r"doujin|comiket|同人"),
        ("calendars", r"calendar|月曆|日历|掛曆|座枱曆"),
        ("paper-bags", r"paper\s*bags?|紙袋|纸袋"),
        ("educational", r"exercise\s*book|textbook|school|教材|練習簿|學校|學生"),
        ("wedding-invitations", r"wedding|invitation|喜帖|請帖|婚禮"),
        ("greeting-cards", r"greeting\s*cards?|賀卡|賀咭|聖誕卡"),
        ("place-cards", r"place\s*cards?|席位|座位卡|桌卡"),
        ("red-packets", r"red\s*packets?|利是|紅包|红包|ポチ袋"),
        ("menus", r"menus?|餐牌|菜單"),
        ("envelopes", r"envelopes?|信封"),
        ("banners", r"roll[\s-]*up|banners?|易拉架|易拉寶|展架"),
        ("posters", r"posters?|海報|\ba[012]\s*印刷"),
        ("flyers", r"flyers?|leaflets?|宣傳單張|傳單|單張|摺頁|折頁"),
        ("packaging", r"packag|paper\s*box|food\s*box|包裝|包装|紙盒|纸盒|紙箱|禮盒|礼盒"),
        ("stickers", r"stickers?|labels?|貼紙|贴纸|標籤|标签"),
        ("books", r"catalog|catalogue|booklet|book\s*printing|books?\s*print|saddle\s*stitch|perfect\s*bound|書刊|書籍|書本|书本|小冊子|冊子|騎馬釘|膠裝|畫冊|目錄|印書"),
        ("certificates", r"certificate|證書|证书"),
        ("rush", r"same[\s-]*day|rush|即日|急件|特急"),
    ]
    for name, pattern in rules:
        if re.search(pattern, q, re.I):
            return name
    return "other"


def intent(query: str) -> str:
    is_info = bool(INFO_PATTERN.search(query))
    is_money = bool(MONEY_PATTERN.search(query))
    # Keep specification questions on the best answer asset even when the
    # query also contains words such as print, price or cost.
    if is_info:
        return "SPEC_INFORMATIONAL"
    if is_money:
        return "TRANSACTIONAL_MONEY"
    return "CATEGORY_OR_DISCOVERY"


def weighted(rows: pd.DataFrame) -> float:
    imps = rows["impressions"].sum()
    return float((rows["position"] * rows["impressions"]).sum() / imps) if imps else float("nan")


GENERIC_CATEGORY_QUERIES = {
    "海報印刷", "印海報", "poster 印刷", "月曆印刷", "月曆訂製", "貼紙印刷",
    "紙袋印刷", "印刷紙袋", "訂做紙袋", "書刊印刷", "印書", "宣傳單張印刷",
    "宣傳單張", "包裝盒訂製", "包裝盒印刷", "紙盒印刷", "紙盒訂製", "小冊子印刷",
    "摺頁印刷", "利是封印刷", "學校印刷", "喜帖印刷", "禮盒訂製",
}


def recommended_primary(locale: str, query: str, main_page: str, query_topic: str, query_intent: str) -> str:
    key = query.lower()
    if key in EXACT_RECOMMENDATIONS:
        return EXACT_RECOMMENDATIONS[key]
    if query_intent == "SPEC_INFORMATIONAL" and page_type(main_page) in {"BLOG", "GUIDE", "PDP"}:
        return path_of(main_page)
    if query in GENERIC_CATEGORY_QUERIES and query_topic in CATEGORY_PATHS:
        return f"/{locale}/category/{CATEGORY_PATHS[query_topic]}/"
    # Do not force a specific product, service or event page to a generic
    # category merely because its query belongs to the same topic.
    if page_type(main_page) in {"PDP", "SERVICE", "OTHER"}:
        return path_of(main_page)
    if query_topic in CATEGORY_PATHS:
        return f"/{locale}/category/{CATEGORY_PATHS[query_topic]}/"
    if query_topic == "rush":
        return f"/{locale}/services/rush-printing-delivery/"
    return path_of(main_page)


def action_band(pos: float, observed: str, recommended: str, main_type: str, query_intent: str) -> str:
    if pos <= 10:
        band = "G1_NEAR_OR_ON_PAGE1"
    elif pos <= 20:
        band = "G2_PAGE1_TO_PAGE2"
    elif pos <= 30:
        band = "G3_PAGE2_TO_PAGE3"
    else:
        band = "G4_DEEP_REBUILD"
    if observed != recommended and main_type in {"BLOG", "GUIDE"} and query_intent != "SPEC_INFORMATIONAL":
        return band + "+BLOG_SWALLOWS_OR_ASSISTS"
    if observed != recommended:
        return band + "+ROUTE_SPLIT_OR_MISMATCH"
    return band + "+INTENDED_HOLDS"


def priority_reason(row: pd.Series) -> str:
    bits = []
    if row["impressions"] >= 100:
        bits.append("高展示")
    if row["clicks"] == 0:
        bits.append("零點擊")
    if row["query_weighted_position"] <= 10:
        bits.append("近首頁／首頁邊緣")
    elif row["query_weighted_position"] <= 20:
        bits.append("第2頁可推進")
    elif row["query_weighted_position"] > 30:
        bits.append("深位需重構")
    if row["observed_main_page"] != row["recommended_primary_page"]:
        bits.append("主承接與建議不同")
    if row["main_impression_share"] < 0.6:
        bits.append("主頁展示份額不足60%")
    if not bits:
        bits.append("保留觀察")
    return "；".join(bits)


def build_map(df: pd.DataFrame, locale: str, curated: set[str], min_imps: int) -> pd.DataFrame:
    loc = df[df["locale"] == locale].copy()
    rows = []
    for q, group in loc.groupby("query_key", sort=False):
        original_query = group["query"].iloc[0]
        t = topic(original_query)
        if original_query not in curated and not (group["impressions"].sum() >= min_imps and t != "other"):
            continue
        same_locale = group.copy()
        main_idx = same_locale.sort_values(["impressions", "position"], ascending=[False, True]).index[0]
        main = same_locale.loc[main_idx]
        imps = same_locale["impressions"].sum()
        clicks = same_locale["clicks"].sum()
        candidates = same_locale.sort_values(["impressions", "position"], ascending=[False, True])
        all_pages = " ; ".join(
            f"{path_of(r.page)}| clicks={int(r.clicks)}| imps={int(r.impressions)}| ctr={r.ctr_pct:.2f}%| pos={r.position:.2f}"
            for r in candidates.itertuples()
        )
        cross_locale = df[(df["query_key"] == q) & (df["locale"] != locale)].sort_values(
            ["impressions", "position"], ascending=[False, True]
        )
        cross_locale_pages = " ; ".join(
            f"{path_of(r.page)}| clicks={int(r.clicks)}| imps={int(r.impressions)}| ctr={r.ctr_pct:.2f}%| pos={r.position:.2f}"
            for r in cross_locale.itertuples()
        ) or "NO_CROSS_LOCALE_QUERY_PAGE_ROW"
        query_intent = intent(original_query)
        rec = recommended_primary(locale, original_query, main["page"], t, query_intent)
        row = {
            "locale": locale,
            "query": original_query,
            "topic": t,
            "intent_class": query_intent,
            "clicks": int(clicks),
            "impressions": int(imps),
            "query_ctr_pct": round(100 * clicks / imps, 4) if imps else 0,
            "query_weighted_position": round(weighted(same_locale), 4),
            "observed_main_page": path_of(main["page"]),
            "main_page_type": page_type(main["page"]),
            "main_clicks": int(main["clicks"]),
            "main_impressions": int(main["impressions"]),
            "main_ctr_pct": round(main["ctr_pct"], 4),
            "main_position": round(main["position"], 4),
            "main_impression_share": round(main["impressions"] / imps, 4) if imps else 0,
            "all_candidate_pages": all_pages,
            "cross_locale_candidate_pages": cross_locale_pages,
            "recommended_primary_page": rec,
            "action_band": "",
            "priority_reason": "",
            "data_status": "OBSERVED_QUERY_PAGE_ROWS",
            "window": "2026-11-14..2026-12-11",
        }
        row["action_band"] = action_band(row["query_weighted_position"], row["observed_main_page"], rec, row["main_page_type"], query_intent)
        row["priority_reason"] = priority_reason(pd.Series(row))
        rows.append(row)
    result = pd.DataFrame(rows)
    if result.empty:
        return result
    band_order = {"G1": 1, "G2": 2, "G3": 3, "G4": 4}
    result["_band"] = result["action_band"].str[:2].map(band_order)
    return result.sort_values(["_band", "impressions", "query_weighted_position"], ascending=[True, False, True]).drop(columns="_band")


def locale_summary(df: pd.DataFrame, locale: str) -> dict:
    sub = df[df["locale"] == locale]
    imps = sub["impressions"].sum()
    clicks = sub["clicks"].sum()
    return {
        "query_page_rows": int(len(sub)),
        "distinct_queries": int(sub["query_key"].nunique()),
        "distinct_pages": int(sub["page"].nunique()),
        "clicks": int(clicks),
        "impressions": int(imps),
        "ctr_pct": round(100 * clicks / imps, 4) if imps else None,
        "impression_weighted_position": round(weighted(sub), 4) if imps else None,
        "coverage_status": "JOINED_DIMENSION_SUBSET_NOT_PROPERTY_TOTAL",
    }


def build_en_category_summary(df: pd.DataFrame, en_map: pd.DataFrame) -> pd.DataFrame:
    en = df[df["locale"] == "en"].copy()
    en["topic"] = en["query"].map(topic)
    rows = []
    for cat in EN_CATEGORIES:
        sub = en[en["topic"] == cat]
        qrows = en_map[en_map["topic"] == cat]
        if sub.empty:
            rows.append({
                "locale": "en", "category": cat, "data_status": "NO_VISIBLE_QUERY_ROW_NOT_ZERO",
                "visible_queries": 0, "clicks": None, "impressions": None,
                "weighted_position": None, "top_money_query": "NO_VISIBLE_QUERY_ROW_NOT_ZERO",
                "top_informational_query": "NO_VISIBLE_QUERY_ROW_NOT_ZERO",
                "observed_or_recommended_primary_page": f"/en/category/{cat}/",
                "next_action": "不得把缺行当零需求；先核实现有类目覆盖与真实搜索需求，不批量造门户型页面。",
            })
            continue
        money = qrows[qrows["intent_class"].isin(["TRANSACTIONAL_MONEY", "MONEY_WITH_SPEC_INFO"])]
        info = qrows[qrows["intent_class"] == "SPEC_INFORMATIONAL"]
        top_money = money.sort_values(["impressions", "query_weighted_position"], ascending=[False, True]).head(1)
        top_info = info.sort_values(["impressions", "query_weighted_position"], ascending=[False, True]).head(1)
        top_any = qrows.sort_values(["impressions", "query_weighted_position"], ascending=[False, True]).head(1)
        chosen = top_money if not top_money.empty else top_any
        rows.append({
            "locale": "en", "category": cat, "data_status": "OBSERVED_QUERY_PAGE_ROWS",
            "visible_queries": int(sub["query_key"].nunique()), "clicks": int(sub["clicks"].sum()),
            "impressions": int(sub["impressions"].sum()),
            "weighted_position": round(weighted(sub), 4) if sub["impressions"].sum() else None,
            "top_money_query": top_money.iloc[0]["query"] if not top_money.empty else "NO_VISIBLE_MONEY_QUERY_ROW_NOT_ZERO",
            "top_informational_query": top_info.iloc[0]["query"] if not top_info.empty else "NO_VISIBLE_INFO_QUERY_ROW_NOT_ZERO",
            "observed_or_recommended_primary_page": chosen.iloc[0]["recommended_primary_page"] if not chosen.empty else f"/en/category/{cat}/",
            "next_action": "见逐词 CSV；先按意图保留正确 Blog／PDP，再处理主承接分流与采购信息。",
        })
    return pd.DataFrame(rows)


def build_comparison(cur: pd.DataFrame, prev: pd.DataFrame) -> pd.DataFrame:
    hubs = ["posters", "stickers", "calendars", "packaging"]
    cur = cur[(cur["locale"] == "zh-hk") & cur["page"].str.contains("|".join(f"/category/{h}/" for h in hubs), regex=True)].copy()
    prev = prev[(prev["locale"] == "zh-hk") & prev["page"].str.contains("|".join(f"/category/{h}/" for h in hubs), regex=True)].copy()
    keys = ["query_key", "page"]
    c = cur[keys + ["query", "clicks", "impressions", "position"]].rename(columns={"clicks": "clicks_1212", "impressions": "impressions_1212", "position": "position_1212"})
    p = prev[keys + ["clicks", "impressions", "position"]].rename(columns={"clicks": "clicks_1208", "impressions": "impressions_1208", "position": "position_1208"})
    merged = c.merge(p, on=keys, how="inner")
    merged["query"] = merged["query"]
    merged["impressions_delta"] = merged["impressions_1212"] - merged["impressions_1208"]
    merged["position_delta_negative_is_better"] = merged["position_1212"] - merged["position_1208"]
    merged["comparison_scope"] = "SAME_QUERY_SAME_PAGE_ONLY_NOT_CAUSAL_BEFORE_D7_2026-12-15"
    return merged.sort_values(["page", "impressions_1212"], ascending=[True, False])


def validate_focus_values(zh: pd.DataFrame, en: pd.DataFrame) -> None:
    expected = {
        "zh-hk": {
            "海報印刷": (520, 43.1183), "月曆印刷": (470, 31.7664),
            "印海報": (427, 38.7773), "貼紙印刷": (390, 44.4755),
            "食品包裝印刷": (386, 13.8754), "紙袋印刷": (348, 31.1753),
            "書刊印刷": (286, 48.1263), "可移貼紙": (105, 18.9687),
            "即日印刷": (35, 12.4831), "a1 印刷 即日": (67, 6.8057),
        },
        "en": {
            "china catalog printing": (127, 19.6789),
            "paper bag thickness guide": (94, 15.2443),
            "doujinshi printing": (72, 13.7525),
            "exercise book printing": (72, 34.90),
            "small batch sticker printing": (28, 6.75),
            "catalog printing china": (34, 17.5253),
        },
    }
    for locale, frame, mapping in [("zh-hk", zh, expected["zh-hk"]), ("en", en, expected["en"])]:
        indexed = frame.set_index("query")
        for query, (imps, pos) in mapping.items():
            assert query in indexed.index, f"missing focus query: {locale} {query}"
            row = indexed.loc[query]
            assert int(row["impressions"]) == imps, f"impressions mismatch: {query}"
            assert abs(float(row["query_weighted_position"]) - pos) < 0.00011, f"position mismatch: {query}"


def main() -> None:
    cur = load(CURRENT)
    prev = load(PREVIOUS)
    zh = build_map(cur, "zh-hk", ZH_CURATED, min_imps=10)
    en = build_map(cur, "en", EN_CURATED, min_imps=5)
    ja = build_map(cur, "ja", set(), min_imps=10)
    en_cat = build_en_category_summary(cur, en)
    comparison = build_comparison(cur, prev)
    validate_focus_values(zh, en)

    zh.to_csv(OUT / "zh-hk-money-keyword-page-map.csv", index=False, encoding="utf-8-sig")
    en.to_csv(OUT / "en-money-keyword-page-map.csv", index=False, encoding="utf-8-sig")
    en_cat.to_csv(OUT / "en-category-opportunity-summary.csv", index=False, encoding="utf-8-sig")
    ja.to_csv(OUT / "ja-protective-keyword-page-map.csv", index=False, encoding="utf-8-sig")
    comparison.to_csv(OUT / "hub-experiment-same-query-page-comparison.csv", index=False, encoding="utf-8-sig")

    summary = {
        "generated_for": "2026-12-13 strategy",
        "source": {
            "current": str(CURRENT.relative_to(ROOT)),
            "current_sha256": hashlib.sha256(CURRENT.read_bytes()).hexdigest(),
            "previous": str(PREVIOUS.relative_to(ROOT)),
            "previous_sha256": hashlib.sha256(PREVIOUS.read_bytes()).hexdigest(),
            "current_window": "2026-11-14..2026-12-11",
            "method": "sum(position*impressions)/sum(impressions); observed main = highest impressions within locale, ties by better position",
        },
        "joined_dimension_totals": {
            "rows": int(len(cur)), "queries": int(cur["query_key"].nunique()), "pages": int(cur["page"].nunique()),
            "clicks": int(cur["clicks"].sum()), "impressions": int(cur["impressions"].sum()),
            "coverage_status": "COVERAGE_NOT_COMPARABLE",
        },
        "locales": {loc: locale_summary(cur, loc) for loc in ["zh-hk", "en", "ja"]},
        "map_rows": {"zh-hk": int(len(zh)), "en": int(len(en)), "ja": int(len(ja))},
        "en_categories_no_visible_rows": en_cat.loc[en_cat["data_status"] == "NO_VISIBLE_QUERY_ROW_NOT_ZERO", "category"].tolist(),
        "same_query_page_comparison": {
            "rows": int(len(comparison)),
            "interpretation": "DESCRIPTIVE_ONLY_BEFORE_D7_2026-12-15; new rows excluded from deltas",
        },
        "boundaries": [
            "NO_VISIBLE_QUERY_ROW_NOT_ZERO",
            "query×page subset must not be compared as a coverage ratio to property or page dimensions",
            "locale en is not a country filter; no US-only query×page claim",
            "observed_main_page and recommended_primary_page are separate fields",
            "GSC visibility metrics are not qualified inquiries, orders, revenue, or ROI",
        ],
    }
    (OUT / "query-page-analysis-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
