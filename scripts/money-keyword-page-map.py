#!/usr/bin/env python3
"""三语带钱词词页映射 — canonical 周更生成器（2026-12-13 战略 10.2#6「数据产品化」）。

从 2026-12-13 交付快照 analyze_money_keywords.py 搬运全部业务逻辑，修复三点工程缺陷：
1. ROOT 不再用 parents[3]（位置敏感，复制到 重要文件/ 后指向 F:\\ 导致 FileNotFoundError），
   改为向上查找仓库标记（AGENTS.md + src/）。
2. CURRENT/PREVIOUS/OUT 不再硬编码日期：默认自动取 docs/assets 下最新两个
   gsc-query-page-28d.csv 档；--current/--previous/--out 可覆盖。
3. 数据窗从 bundle 的 gsc-query-page-manifest.json 读取，不再写死。

新增（per §12 三件套 / §0.23 数据诚信）：
- 写盘前形状断言门：必需列、zh/en 行数>0、action_band/window 非空、en 摘要 16 类齐全。
- 12-12 档保留 12-13 交付的焦点值回归锚点（impressions + 加权位次逐词断言）。
- --selftest 纯合成数据离线自检，不依赖 GSC 导出。
- summary 记录 source/sha256/window/generated_at（数据来源行）。

口径边界（不变）：
- query×page 是联合维度子集，不是 property 总量；缺行≠零需求；
- locale en 不是国家过滤；GSC 可见性指标 ≠ 合格询盘/订单/营收。
"""
from __future__ import annotations

import argparse
import os
import shutil
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd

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

GENERIC_CATEGORY_QUERIES = {
    "海報印刷", "印海報", "poster 印刷", "月曆印刷", "月曆訂製", "貼紙印刷",
    "紙袋印刷", "印刷紙袋", "訂做紙袋", "書刊印刷", "印書", "宣傳單張印刷",
    "宣傳單張", "包裝盒訂製", "包裝盒印刷", "紙盒印刷", "紙盒訂製", "小冊子印刷",
    "摺頁印刷", "利是封印刷", "學校印刷", "喜帖印刷", "禮盒訂製",
}

HUBS = ["posters", "stickers", "calendars", "packaging"]

MAP_COLUMNS = [
    "locale", "query", "topic", "intent_class", "clicks", "impressions",
    "query_ctr_pct", "query_weighted_position", "observed_main_page", "main_page_type",
    "main_clicks", "main_impressions", "main_ctr_pct", "main_position",
    "main_impression_share", "all_candidate_pages", "cross_locale_candidate_pages",
    "recommended_primary_page", "action_band", "priority_reason", "data_status", "window",
]

FIXED_EXTRA_COLUMNS = [
    "status", "synthetic_mm_pattern",
    "baseline_1213_impressions", "baseline_1213_clicks", "baseline_1213_weighted_position",
    "position_delta_vs_1213_positive_is_worse", "impressions_delta_vs_1213",
]
MM_SYNTHETIC_RE = re.compile(r"\d{2,3}\s*[x×]\s*\d{2,3}\s*mm\b", re.I)
BRAND_RE = re.compile(r"(?:智印港|智印印港|zprint|z\s+print)", re.I)

# 12-13 交付（docs/assets/2026-12-12 档）焦点值回归锚点
FOCUS_ANCHOR_BUNDLE = "2026-12-12"
FOCUS_VALUES = {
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


# ============ 仓库根自动发现（位置无关） ============
def find_repo_root(start: Path | None = None) -> Path:
    p = (start or Path(__file__)).resolve().parent
    for cand in (p, *p.parents):
        if (cand / "AGENTS.md").exists() and (cand / "src").is_dir():
            return cand
    raise RuntimeError(f"repo root not found (no AGENTS.md + src/ marker) upward from {p}")


def discover_bundles(root: Path) -> tuple[Path, Path]:
    """docs/assets/*/gsc-query-page-28d.csv 按目录名排序，取最新两档。"""
    files = sorted(root.glob("docs/assets/*/gsc-query-page-28d.csv"), key=lambda p: p.parent.name)
    if len(files) < 2:
        raise FileNotFoundError(f"need >=2 GSC query×page bundles under docs/assets/, found {len(files)}")
    return files[-1], files[-2]


def resolve_bundle_arg(arg, repo_root: Path, default_path: Path | None = None) -> Path:
    """把 --current / --previous 解析成真实的 gsc-query-page-28d.csv 文件。

    支持: 直接 CSV 路径 / docs/assets/<dir> / 目录名 '2026-12-23' / 短日期 '12-23'。
    修复旧版直接 Path('12-23') -> F:\\zprintpro-nextjs\\12-23 FileNotFoundError 的坑。
    """
    if arg is None:
        assert default_path is not None
        return default_path.resolve()
    raw = Path(arg)
    if raw.is_absolute() and raw.is_file():
        return raw.resolve()
    s = str(arg).strip().replace("\\", "/").rstrip("/")
    candidates: list[Path] = []
    if raw.is_absolute():
        candidates.append(raw)
    else:
        candidates.extend([repo_root / raw, Path.cwd() / raw])
    names: list[str] = []
    if re.fullmatch(r"\d{1,2}-\d{1,2}", s):
        mm, dd = s.split("-")
        names.append(f"{datetime.now().year}-{int(mm):02d}-{int(dd):02d}")
    elif re.fullmatch(r"\d{4}-\d{1,2}-\d{1,2}", s):
        yy, mm, dd = s.split("-")
        names.append(f"{int(yy):04d}-{int(mm):02d}-{int(dd):02d}")
    for n in names:
        candidates.append(repo_root / "docs/assets" / n)
        candidates.append(repo_root / "docs/assets" / n / "gsc-query-page-28d.csv")
    for c in candidates:
        if c.is_file():
            return c.resolve()
        if c.is_dir() and (c / "gsc-query-page-28d.csv").is_file():
            return (c / "gsc-query-page-28d.csv").resolve()
    raise FileNotFoundError(
        f"bundle argument {arg!r} could not be resolved to gsc-query-page-28d.csv "
        f"(accepted: full CSV path, docs/assets/YYYY-MM-DD dir, YYYY-MM-DD, MM-DD). "
        f"Tried: {[str(c) for c in candidates[:8]]}"
    )


def load_fixed_baselines(root: Path) -> tuple[dict[str, pd.DataFrame], dict[str, str]]:
    """读取版本化的 2026-12-13 冻结词表 (126 / 213 / 12)。"""
    tracked = root / "docs/assets/2026-12-13/fixed-keyword-baseline"
    fallback = root / "重要文件/2026-12-13"
    mapping = {
        "zh-hk": "zh-hk-money-keyword-page-map.csv",
        "en": "en-money-keyword-page-map.csv",
        "ja": "ja-protective-keyword-page-map.csv",
    }
    out: dict[str, pd.DataFrame] = {}
    srcs: dict[str, str] = {}
    for loc, name in mapping.items():
        cand = tracked / name
        if not cand.is_file():
            cand = fallback / name
        if not cand.is_file():
            raise FileNotFoundError(f"fixed 2026-12-13 baseline missing for {loc}: tried {tracked / name} and {fallback / name}")
        df = pd.read_csv(cand)
        out[loc] = df
        srcs[loc] = str(cand.relative_to(root)).replace("\\", "/") if cand.is_relative_to(root) else str(cand)
    return out, srcs


def read_window(csv_path: Path) -> str:
    manifest = csv_path.parent / "gsc-query-page-manifest.json"
    if manifest.exists():
        try:
            m = json.loads(manifest.read_text(encoding="utf-8"))
            w = m.get("requested_window") or {}
            if w.get("start_date") and w.get("end_date"):
                return f'{w["start_date"]}..{w["end_date"]}'
        except (json.JSONDecodeError, OSError):
            pass
    return "UNKNOWN_SEE_BUNDLE_MANIFEST"


# ============ 纯函数（与 12-13 快照逐字同逻辑） ============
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


_GUIDE_CLUSTER_CACHE: set[str] | None = None


def guide_cluster_slugs(repo_root: Path | None = None) -> set[str]:
    """9 个永久归 /guide/ 的集群 slug（与 next.config.js GUIDE_CLUSTER_SLUGS 同口径）。"""
    global _GUIDE_CLUSTER_CACHE
    if _GUIDE_CLUSTER_CACHE is not None:
        return _GUIDE_CLUSTER_CACHE
    rr = repo_root or find_repo_root(Path(__file__))
    content = (rr / "src/data/pillar-content.ts").read_text(encoding="utf-8")
    all_slugs = re.findall(r"slug:\s*'([^']+)'", content)
    pillar_slugs = set()
    for pname in ("stickerGuidePillar", "flyerGuidePillar", "packagingGuidePillar"):
        im = content.index("export const " + pname)
        m = re.search(r"slug:\s*'([^']+)'", content[im:im + 400])
        if m:
            pillar_slugs.add(m.group(1))
    clusters = set(all_slugs) - pillar_slugs
    _GUIDE_CLUSTER_CACHE = clusters
    return clusters


def normalize_target_path(path: str) -> str:
    """把推荐行动目标中的集群旧 /blog/<slug> 归一化为 /guide/<slug>，避免指向 308 源链。

    仅用于 recommended_primary（行动目标），绝不改写 GSC 原始观测 observed_main_page。
    """
    if not path:
        return path
    m = re.fullmatch(r"/(zh-hk|en|ja)/blog/([^/]+)/?", path)
    if m and m.group(2) in guide_cluster_slugs():
        return f"/{m.group(1)}/guide/{m.group(2)}/"
    return path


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
    # 规格问题优先落在最佳答案资产上，即使 query 同时含 print/price/cost。
    if is_info:
        return "SPEC_INFORMATIONAL"
    if is_money:
        return "TRANSACTIONAL_MONEY"
    return "CATEGORY_OR_DISCOVERY"


def weighted(rows: pd.DataFrame) -> float:
    imps = rows["impressions"].sum()
    return float((rows["position"] * rows["impressions"]).sum() / imps) if imps else float("nan")


def recommended_primary(locale: str, query: str, main_page: str, query_topic: str, query_intent: str) -> str:
    key = query.lower()
    if key in EXACT_RECOMMENDATIONS:
        return normalize_target_path(EXACT_RECOMMENDATIONS[key])
    if query_intent == "SPEC_INFORMATIONAL" and page_type(main_page) in {"BLOG", "GUIDE", "PDP"}:
        return normalize_target_path(path_of(main_page))
    if query in GENERIC_CATEGORY_QUERIES and query_topic in CATEGORY_PATHS:
        return normalize_target_path(f"/{locale}/category/{CATEGORY_PATHS[query_topic]}/")
    # 不因 query 主题相同就把具体产品/服务/活动页硬塞进泛类目。
    if page_type(main_page) in {"PDP", "SERVICE", "OTHER"}:
        return normalize_target_path(path_of(main_page))
    if query_topic in CATEGORY_PATHS:
        return normalize_target_path(f"/{locale}/category/{CATEGORY_PATHS[query_topic]}/")
    if query_topic == "rush":
        return normalize_target_path(f"/{locale}/services/rush-printing-delivery/")
    return normalize_target_path(path_of(main_page))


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


def build_map(df: pd.DataFrame, locale: str, curated: set[str], min_imps: int, window: str) -> pd.DataFrame:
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
            "window": window,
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
                "visible_queries": 0, "mapped_queries_in_map": 0, "clicks": None, "impressions": None,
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
            "visible_queries": int(sub["query_key"].nunique()), "mapped_queries_in_map": int(qrows["query"].nunique()), "clicks": int(sub["clicks"].sum()),
            "impressions": int(sub["impressions"].sum()),
            "weighted_position": round(weighted(sub), 4) if sub["impressions"].sum() else None,
            "top_money_query": top_money.iloc[0]["query"] if not top_money.empty else "NO_VISIBLE_MONEY_QUERY_ROW_NOT_ZERO",
            "top_informational_query": top_info.iloc[0]["query"] if not top_info.empty else "NO_VISIBLE_INFO_QUERY_ROW_NOT_ZERO",
            "observed_or_recommended_primary_page": chosen.iloc[0]["recommended_primary_page"] if not chosen.empty else f"/en/category/{cat}/",
            "next_action": "见逐词 CSV；先按意图保留正确 Blog／PDP，再处理主承接分流与采购信息。",
        })
    return pd.DataFrame(rows)


def build_fixed_map(df: pd.DataFrame, locale: str, baseline_df: pd.DataFrame, window: str) -> pd.DataFrame:
    """固定词集映射：严格输出 len(baseline_df) 行，缺行写 NO_VISIBLE_QUERY_ROW_NOT_ZERO（≠0 需求）。"""
    loc = df[df["locale"] == locale]
    rows = []
    for b in baseline_df.itertuples():
        q_text = str(b.query)
        group = loc[loc["query_key"] == q_text.lower()].copy()
        b_imps = float(b.impressions)
        b_clicks = float(b.clicks)
        b_pos = float(b.query_weighted_position)
        if not group.empty:
            main_idx = group.sort_values(["impressions", "position"], ascending=[False, True]).index[0]
            main = group.loc[main_idx]
            imps = group["impressions"].sum()
            clicks = group["clicks"].sum()
            candidates = group.sort_values(["impressions", "position"], ascending=[False, True])
            all_pages = " ; ".join(
                f"{path_of(r.page)}| clicks={int(r.clicks)}| imps={int(r.impressions)}| ctr={r.ctr_pct:.2f}%| pos={r.position:.2f}"
                for r in candidates.itertuples()
            )
            cross = df[(df["query_key"] == q_text.lower()) & (df["locale"] != locale)].sort_values(
                ["impressions", "position"], ascending=[False, True]
            )
            cross_pages = " ; ".join(
                f"{path_of(r.page)}| clicks={int(r.clicks)}| imps={int(r.impressions)}| ctr={r.ctr_pct:.2f}%| pos={r.position:.2f}"
                for r in cross.itertuples()
            ) or "NO_CROSS_LOCALE_QUERY_PAGE_ROW"
            query_intent = intent(q_text)
            tp = topic(q_text)
            rec = recommended_primary(locale, q_text, main["page"], tp, query_intent)
            wpos = round(weighted(group), 4)
            r = {
                "locale": locale, "query": q_text, "topic": tp, "intent_class": query_intent,
                "clicks": int(clicks), "impressions": int(imps),
                "query_ctr_pct": round(100 * clicks / imps, 4) if imps else 0,
                "query_weighted_position": wpos,
                "observed_main_page": path_of(main["page"]), "main_page_type": page_type(main["page"]),
                "main_clicks": int(main["clicks"]), "main_impressions": int(main["impressions"]),
                "main_ctr_pct": round(main["ctr_pct"], 4), "main_position": round(main["position"], 4),
                "main_impression_share": round(main["impressions"] / imps, 4) if imps else 0,
                "all_candidate_pages": all_pages, "cross_locale_candidate_pages": cross_pages,
                "recommended_primary_page": rec,
                "action_band": action_band(wpos, path_of(main["page"]), rec, page_type(main["page"]), query_intent),
                "priority_reason": "",
                "data_status": "OBSERVED_QUERY_PAGE_ROWS", "window": window,
                "status": "OBSERVED_QUERY_PAGE_ROWS",
            }
            r["priority_reason"] = priority_reason(pd.Series(r))
        else:
            q_int = intent(q_text)
            tp = topic(q_text)
            rec = recommended_primary(locale, q_text, f"/{locale}/", tp, q_int)
            r = {
                "locale": locale, "query": q_text, "topic": tp, "intent_class": q_int,
                "clicks": None, "impressions": None, "query_ctr_pct": None, "query_weighted_position": None,
                "observed_main_page": "NO_VISIBLE_QUERY_ROW", "main_page_type": "NONE",
                "main_clicks": None, "main_impressions": None, "main_ctr_pct": None, "main_position": None,
                "main_impression_share": None,
                "all_candidate_pages": "NO_VISIBLE_QUERY_ROW", "cross_locale_candidate_pages": "NOT_COMPUTED_FOR_NO_ROW",
                "recommended_primary_page": rec, "action_band": "NO_VISIBLE_ROW",
                "priority_reason": "本窗 query×page 無可見行；NO_VISIBLE_QUERY_ROW_NOT_ZERO（≠零需求），下窗繼續同詞追蹤",
                "data_status": "NO_VISIBLE_QUERY_ROW_NOT_ZERO", "window": window,
                "status": "NO_VISIBLE_QUERY_ROW_NOT_ZERO",
            }
        cur_pos = r["query_weighted_position"]
        cur_imps = r["impressions"]
        r["synthetic_mm_pattern"] = bool(MM_SYNTHETIC_RE.search(q_text))
        r["baseline_1213_impressions"] = int(b_imps)
        r["baseline_1213_clicks"] = int(b_clicks)
        r["baseline_1213_weighted_position"] = round(b_pos, 4)
        r["position_delta_vs_1213_positive_is_worse"] = round(float(cur_pos) - b_pos, 4) if cur_pos is not None else None
        r["impressions_delta_vs_1213"] = int(cur_imps - b_imps) if cur_imps is not None else None
        rows.append(r)
    cols = MAP_COLUMNS + [c for c in FIXED_EXTRA_COLUMNS if c not in MAP_COLUMNS]
    out = pd.DataFrame(rows, columns=cols)
    # 可見行在前（G1→G4、按曝光降序），NO_ROW 統一置尾，方便人工閱讀且行數恆定
    obs = out[out["status"] == "OBSERVED_QUERY_PAGE_ROWS"].copy()
    miss = out[out["status"] == "NO_VISIBLE_QUERY_ROW_NOT_ZERO"]
    band_order = {"G1": 1, "G2": 2, "G3": 3, "G4": 4}
    obs["_band"] = obs["action_band"].str[:2].map(band_order).fillna(9)
    obs = obs.sort_values(["_band", "impressions", "query_weighted_position"], ascending=[True, False, True]).drop(columns="_band")
    return pd.concat([obs, miss], ignore_index=True)


def fixed_set_summary(fixed_df: pd.DataFrame) -> dict:
    obs = fixed_df[fixed_df["status"] == "OBSERVED_QUERY_PAGE_ROWS"]
    non_brand = obs[~obs["query"].map(lambda q: bool(BRAND_RE.search(str(q))))]
    imps = float(obs["impressions"].sum())
    clicks = float(obs["clicks"].sum())
    pos = obs["query_weighted_position"].astype(float)
    nb_imps = float(non_brand["impressions"].sum())
    nb_clicks = float(non_brand["clicks"].sum())
    mm = fixed_df[fixed_df["synthetic_mm_pattern"]]
    mm_obs = mm[mm["status"] == "OBSERVED_QUERY_PAGE_ROWS"]
    wpos = round(float((pos * obs["impressions"].astype(float)).sum() / imps), 4) if imps > 0 else None
    return {
        "fixed_total": int(len(fixed_df)),
        "observed": int(len(obs)),
        "no_row": int(len(fixed_df) - len(obs)),
        "T1_le10": int((pos <= 10).sum()),
        "T2_11_20": int(((pos > 10) & (pos <= 20)).sum()),
        "T3_21_50": int(((pos > 20) & (pos <= 50)).sum()),
        "T4_gt50": int((pos > 50).sum()),
        "clicks": int(clicks),
        "impressions": int(imps),
        "ctr_pct": round(100.0 * clicks / imps, 4) if imps > 0 else None,
        "impression_weighted_position": wpos,
        "non_brand_observed": int(len(non_brand)),
        "non_brand_T1_le10": int((non_brand["query_weighted_position"].astype(float) <= 10).sum()),
        "non_brand_clicks": int(nb_clicks),
        "non_brand_impressions": int(nb_imps),
        "mm_pattern_fixed_queries": int(len(mm)),
        "mm_pattern_observed_rows": int(len(mm_obs)),
        "mm_pattern_observed_impressions": int(mm_obs["impressions"].sum()) if len(mm_obs) else 0,
        "position_band_rule": "bands use cross-page query_weighted_position; check main_position for the specific landing page's own position",
    }


def assert_fixed_shapes(df: pd.DataFrame, expected_n: int, window: str, label: str) -> None:
    assert len(df) == expected_n, f"{label} fixed map must have exactly {expected_n} rows, got {len(df)}"
    assert df["query"].is_unique, f"{label} fixed map has duplicate query rows"
    for c in MAP_COLUMNS + FIXED_EXTRA_COLUMNS:
        assert c in df.columns, f"{label} fixed map missing column {c}"
    assert (df["window"] == window).all(), f"{label} window mismatch"
    obs = df[df["status"] == "OBSERVED_QUERY_PAGE_ROWS"]
    miss = df[df["status"] == "NO_VISIBLE_QUERY_ROW_NOT_ZERO"]
    assert obs["impressions"].gt(0).all(), f"{label} observed rows must have positive impressions"
    assert miss["impressions"].isna().all(), f"{label} NO_ROW rows must keep null impressions (never fake 0)"


def build_comparison(cur: pd.DataFrame, prev: pd.DataFrame, cur_label: str, prev_label: str) -> pd.DataFrame:
    hub_pat = "|".join(f"/category/{h}/" for h in HUBS)
    cur = cur[(cur["locale"] == "zh-hk") & cur["page"].str.contains(hub_pat, regex=True)].copy()
    prev = prev[(prev["locale"] == "zh-hk") & prev["page"].str.contains(hub_pat, regex=True)].copy()
    keys = ["query_key", "page"]
    c = cur[keys + ["query", "clicks", "impressions", "position"]].rename(
        columns={"clicks": "clicks_current", "impressions": "impressions_current", "position": "position_current"})
    p = prev[keys + ["clicks", "impressions", "position"]].rename(
        columns={"clicks": "clicks_previous", "impressions": "impressions_previous", "position": "position_previous"})
    merged = c.merge(p, on=keys, how="inner")
    merged["impressions_delta"] = merged["impressions_current"] - merged["impressions_previous"]
    merged["position_delta_negative_is_better"] = merged["position_current"] - merged["position_previous"]
    merged["current_bundle"] = cur_label
    merged["previous_bundle"] = prev_label
    merged["comparison_scope"] = "SAME_QUERY_SAME_PAGE_ONLY_NOT_CAUSAL"
    return merged.sort_values(["page", "impressions_current"], ascending=[True, False])


# ============ 校验 ============
def validate_focus_anchor(zh: pd.DataFrame, en: pd.DataFrame) -> None:
    """12-13 交付锚点：仅在 current 档为 2026-12-12 时运行（历史回归保护）。"""
    for locale, frame, mapping in [("zh-hk", zh, FOCUS_VALUES["zh-hk"]), ("en", en, FOCUS_VALUES["en"])]:
        indexed = frame.set_index("query")
        for query, (imps, pos) in mapping.items():
            assert query in indexed.index, f"missing focus query: {locale} {query}"
            row = indexed.loc[query]
            assert int(row["impressions"]) == imps, f"impressions mismatch: {query}"
            assert abs(float(row["query_weighted_position"]) - pos) < 0.00011, f"position mismatch: {query}"


def assert_shapes(zh: pd.DataFrame, en: pd.DataFrame, ja: pd.DataFrame,
                  en_cat: pd.DataFrame, comparison: pd.DataFrame, window: str) -> None:
    """写盘前形状断言门（断言未过不得写盘，per §12 三件套）。"""
    for name, df in (("zh-hk", zh), ("en", en), ("ja", ja)):
        if df.empty:
            if name in ("zh-hk", "en"):
                raise AssertionError(f"{name} map is empty — input bundle broken or wrong columns")
            continue  # ja 允许空（合法零行）
        missing = [c for c in MAP_COLUMNS if c not in df.columns]
        assert not missing, f"{name} map missing columns: {missing}"
        assert df["action_band"].astype(str).str.len().gt(0).all(), f"{name} action_band has empty values"
        assert (df["window"] == window).all(), f"{name} window field inconsistent"
        assert df["impressions"].gt(0).all(), f"{name} has non-positive impressions row"
    assert len(zh) > 0 and len(en) > 0, "zh/en maps must be non-empty"
    assert len(en_cat) == len(EN_CATEGORIES), f"en category summary must have {len(EN_CATEGORIES)} rows, got {len(en_cat)}"
    assert set(en_cat["data_status"]) <= {"OBSERVED_QUERY_PAGE_ROWS", "NO_VISIBLE_QUERY_ROW_NOT_ZERO"}
    if not comparison.empty:
        need = {"query_key", "page", "impressions_delta", "position_delta_negative_is_better", "comparison_scope"}
        assert need <= set(comparison.columns), f"comparison missing columns: {need - set(comparison.columns)}"


# ============ 离线自检（纯合成数据，不依赖 GSC 导出） ============
def selftest() -> int:
    checks: list[tuple[str, bool]] = []

    def t(name: str, fn) -> None:
        try:
            fn()
            checks.append((name, True))
        except Exception as e:  # noqa: BLE001
            checks.append((name, False))
            print(f"  [{name}] ERROR: {e}")

    def _root() -> None:
        r = find_repo_root(Path(__file__))
        assert (r / "AGENTS.md").exists() and (r / "src").is_dir(), f"bad root: {r}"
    t("root_discovery", _root)

    def _locale() -> None:
        assert page_locale("https://zprintpro.com/zh-hk/") == "zh-hk"
        assert page_locale("https://zprintpro.com/en/product/x/") == "en"
        assert page_locale("https://zprintpro.com/") == "other"
    t("page_locale", _locale)

    def _ptype() -> None:
        assert page_type("https://zprintpro.com/zh-hk/category/stickers/") == "CATEGORY"
        assert page_type("https://zprintpro.com/en/product/small-batch-stickers/") == "PDP"
        assert page_type("https://zprintpro.com/ja/blog/x/") == "BLOG"
        assert page_type("https://zprintpro.com/zh-hk/guide/x/") == "GUIDE"
        assert page_type("https://zprintpro.com/en/") == "HOME"
        assert page_type("https://zprintpro.com/en/services/rush-printing-delivery/") == "SERVICE"
    t("page_type", _ptype)

    def _guide_set() -> None:
        cs = guide_cluster_slugs()
        assert len(cs) == 9, f"expected 9 guide clusters, got {len(cs)}: {sorted(cs)}"
        assert "eco-paper-bag-gsm" in cs and "sticker-materials" in cs
        assert "sticker-guide" not in cs and "flyer-guide" not in cs and "packaging-guide" not in cs
    t("guide_cluster_slugs_set", _guide_set)

    def _guide_norm() -> None:
        got = recommended_primary("en", "paper bag thickness guide",
                                  "https://zprintpro.com/en/blog/eco-paper-bag-gsm/",
                                  "paper-bags", "SPEC_INFORMATIONAL")
        assert got == "/en/guide/eco-paper-bag-gsm/", got
        assert normalize_target_path("/zh-hk/blog/sticker-materials") == "/zh-hk/guide/sticker-materials/"
        assert normalize_target_path("/en/blog/calendar-printing-guide/") == "/en/blog/calendar-printing-guide/"
        assert normalize_target_path("/en/product/catalog-printing/") == "/en/product/catalog-printing/"
    t("recommended_target_guide_normalize", _guide_norm)

    def _intent() -> None:
        assert intent("paper bag thickness guide") == "SPEC_INFORMATIONAL"
        assert intent("cheap custom stickers printing") == "TRANSACTIONAL_MONEY"
        assert intent("stickers") == "CATEGORY_OR_DISCOVERY"
    t("intent", _intent)

    def _topic() -> None:
        assert topic("紙袋印刷") == "paper-bags"
        assert topic("doujinshi printing") == "japan-doujin"
        assert topic("exercise book printing") == "educational"
        assert topic("月曆訂製") == "calendars"
    t("topic", _topic)

    def _band() -> None:
        assert action_band(8, "/a/", "/a/", "PDP", "TRANSACTIONAL_MONEY") == "G1_NEAR_OR_ON_PAGE1+INTENDED_HOLDS"
        assert action_band(15, "/blog/x/", "/en/category/stickers/", "BLOG", "TRANSACTIONAL_MONEY") == "G2_PAGE1_TO_PAGE2+BLOG_SWALLOWS_OR_ASSISTS"
        assert action_band(15, "/blog/x/", "/blog/x/", "BLOG", "SPEC_INFORMATIONAL") == "G2_PAGE1_TO_PAGE2+INTENDED_HOLDS"
        assert action_band(25, "/a/", "/b/", "PDP", "TRANSACTIONAL_MONEY") == "G3_PAGE2_TO_PAGE3+ROUTE_SPLIT_OR_MISMATCH"
        assert action_band(45, "/a/", "/a/", "PDP", "TRANSACTIONAL_MONEY") == "G4_DEEP_REBUILD+INTENDED_HOLDS"
    t("action_band", _band)

    def _weighted() -> None:
        df = pd.DataFrame({"position": [10.0, 30.0], "impressions": [1.0, 3.0]})
        assert abs(weighted(df) - 25.0) < 1e-9
    t("weighted_position", _weighted)

    def _build_map() -> None:
        df = pd.DataFrame({
            "query": ["紙袋印刷", "紙袋印刷", "小小眾詞"],
            "page": ["https://zprintpro.com/zh-hk/category/paper-bags/",
                     "https://zprintpro.com/zh-hk/product/kraft-paper-bags/",
                     "https://zprintpro.com/zh-hk/blog/x/"],
            "clicks": [2.0, 0.0, 0.0],
            "impressions": [50.0, 20.0, 1.0],
            "ctr_pct": [4.0, 0.0, 0.0],
            "position": [12.0, 30.0, 60.0],
        })
        df["query_key"] = df["query"].str.lower()
        df["locale"] = df["page"].map(page_locale)
        m = build_map(df, "zh-hk", set(), min_imps=10, window="W")
        assert len(m) == 1, "low-imps non-curated query must be filtered"
        r = m.iloc[0]
        assert r["observed_main_page"] == "/zh-hk/category/paper-bags/"
        assert r["recommended_primary_page"] == "/zh-hk/category/paper-bags/"
        assert r["window"] == "W"
    t("build_map_filter_and_main", _build_map)

    def _comparison() -> None:
        def mk(rows: list[dict]) -> pd.DataFrame:
            d = pd.DataFrame(rows)
            d["query_key"] = d["query"].str.lower()
            d["locale"] = "zh-hk"
            return d
        cur = mk([
            {"query": "海報印刷", "page": "https://zprintpro.com/zh-hk/category/posters/", "clicks": 1, "impressions": 10, "position": 20},
            {"query": "新詞", "page": "https://zprintpro.com/zh-hk/category/posters/", "clicks": 0, "impressions": 5, "position": 30},
        ])
        prev = mk([
            {"query": "海報印刷", "page": "https://zprintpro.com/zh-hk/category/posters/", "clicks": 0, "impressions": 8, "position": 25},
            {"query": "消失詞", "page": "https://zprintpro.com/zh-hk/category/posters/", "clicks": 0, "impressions": 9, "position": 40},
        ])
        cmp_df = build_comparison(cur, prev, "CUR", "PREV")
        assert len(cmp_df) == 1, "cohort = intersection only; new/lost rows excluded"
        r = cmp_df.iloc[0]
        assert r["impressions_delta"] == 2 and abs(r["position_delta_negative_is_better"] - (-5.0)) < 1e-9
        assert r["current_bundle"] == "CUR" and r["previous_bundle"] == "PREV"
    t("comparison_cohort_semantics", _comparison)

    def _en_cat() -> None:
        df = pd.DataFrame({
            "query": ["cheap stickers", "stickers"],
            "page": ["https://zprintpro.com/en/product/small-batch-stickers/"] * 2,
            "clicks": [1.0, 0.0], "impressions": [30.0, 10.0],
            "ctr_pct": [3.3, 0.0], "position": [9.0, 14.0],
        })
        df["query_key"] = df["query"].str.lower()
        df["locale"] = df["page"].map(page_locale)
        en_map = build_map(df, "en", set(), min_imps=5, window="W")
        cat = build_en_category_summary(df, en_map)
        assert len(cat) == len(EN_CATEGORIES)
        stickers = cat[cat["category"] == "stickers"].iloc[0]
        assert stickers["data_status"] == "OBSERVED_QUERY_PAGE_ROWS"
        paper = cat[cat["category"] == "paper-bags"].iloc[0]
        assert paper["data_status"] == "NO_VISIBLE_QUERY_ROW_NOT_ZERO"
    t("en_category_summary_16_rows", _en_cat)

    def _shape_gate() -> None:
        empty = pd.DataFrame(columns=MAP_COLUMNS)
        try:
            assert_shapes(empty, empty, empty,
                          pd.DataFrame(columns=["category", "data_status"]), pd.DataFrame(), "W")
        except AssertionError:
            return
        raise AssertionError("shape gate must reject empty zh/en maps")
    t("shape_gate_blocks_empty_zh_en", _shape_gate)

    def _selftest_tempdir() -> Path:
        """K3-20261226-01: lane-safe selftest temp selection.

        优先系统 temp；系统 temp 不可写（DSH lane 沙箱曾出现）才回退 workspace
        .hermes/tmp。创建失败 fail-safe 抛 RuntimeError，由调用方决定是否跳过。
        """
        import tempfile
        try:
            return Path(tempfile.mkdtemp(prefix="wm-selftest-"))
        except OSError:
            fallback_root = find_repo_root(Path(__file__)) / ".hermes" / "tmp"
            fallback_root.mkdir(parents=True, exist_ok=True)
            return Path(tempfile.mkdtemp(prefix="wm-selftest-", dir=str(fallback_root)))

    def _selftest_rmtree(p: Path) -> bool:
        """清理 selftest 临时目录；失败时尽力恢复 ACL 后重试一次，仍失败只告警不阻塞。"""
        import stat as _stat
        import sys as _sys

        def _onerror(func, path, _exc):
            try:
                os.chmod(path, _stat.S_IWRITE | _stat.S_IREAD | _stat.S_IEXEC)
                func(path)
            except OSError:
                raise

        try:
            shutil.rmtree(p, onerror=_onerror)
            return True
        except OSError as exc:
            print(f"[selftest] RESIDUE_WARNING: {p} ({exc.__class__.__name__}); lane 无需提权, 后续 selftest 启动时自动重清",
                  file=_sys.stderr)
            return False

    def _selftest_clean_residue() -> None:
        """启动时尽力清掉本脚本历史 selftest 残留（仅 wm-selftest-* 前缀, 忽略失败）。"""
        import tempfile
        roots = [Path(tempfile.gettempdir()), find_repo_root(Path(__file__)),
                 find_repo_root(Path(__file__)) / ".hermes" / "tmp"]
        for root in roots:
            try:
                for d in root.glob("wm-selftest-*"):
                    if d.is_dir():
                        _selftest_rmtree(d)
            except OSError:
                pass

    _selftest_clean_residue()

    def _resolve_bundle() -> None:
        tmp_root = _selftest_tempdir()
        try:
            d = tmp_root / "docs" / "assets" / "2026-12-23"
            d.mkdir(parents=True)
            csv_p = d / "gsc-query-page-28d.csv"
            csv_p.write_text("q,p\n", encoding="utf-8")
            assert resolve_bundle_arg("12-23", tmp_root) == csv_p.resolve()
            assert resolve_bundle_arg("2026-12-23", tmp_root) == csv_p.resolve()
            assert resolve_bundle_arg("docs/assets/2026-12-23", tmp_root) == csv_p.resolve()
            assert resolve_bundle_arg(csv_p, tmp_root) == csv_p.resolve()
            raised = False
            try:
                resolve_bundle_arg("12-99", tmp_root)
            except FileNotFoundError:
                raised = True
            assert raised
        finally:
            _selftest_rmtree(tmp_root)
    t("resolve_bundle_arg_short_and_dir", _resolve_bundle)

    def _fixed_map_shape() -> None:
        df = pd.DataFrame({
            "query": ["月曆印刷"], "page": ["https://zprintpro.com/zh-hk/product/custom-calendars/"],
            "clicks": [0.0], "impressions": [10.0], "ctr_pct": [0.0], "position": [8.0],
        })
        df["query_key"] = df["query"].str.lower()
        df["locale"] = df["page"].map(page_locale)
        b = pd.DataFrame([
            {"query": "月曆印刷", "impressions": 20, "clicks": 0, "query_weighted_position": 30.0},
            {"query": "證書印刷", "impressions": 15, "clicks": 0, "query_weighted_position": 11.0},
        ])
        fm = build_fixed_map(df, "zh-hk", b, "W")
        assert len(fm) == 2
        st = fixed_set_summary(fm)
        assert st["fixed_total"] == 2 and st["observed"] == 1 and st["no_row"] == 1
        assert st["T1_le10"] == 1 and st["impressions"] == 10 and st["impression_weighted_position"] == 8.0
        no_row = fm[fm["query"] == "證書印刷"].iloc[0]
        assert no_row["status"] == "NO_VISIBLE_QUERY_ROW_NOT_ZERO" and pd.isna(no_row["impressions"])
        assert_fixed_shapes(fm, 2, "W", "test")
        try:
            assert_fixed_shapes(fm, 3, "W", "test")
        except AssertionError:
            return
        raise AssertionError("assert_fixed_shapes must reject wrong row count")
    t("build_fixed_map_no_row_and_summary", _fixed_map_shape)

    def _mm_flag() -> None:
        assert bool(MM_SYNTHETIC_RE.search("export 190x260mm school textbook printing"))
        assert not bool(MM_SYNTHETIC_RE.search("海報印刷"))
    t("synthetic_mm_pattern_flag", _mm_flag)

    passed = sum(1 for _, ok in checks if ok)
    for n, ok in checks:
        print(f"[selftest] {'PASS' if ok else 'FAIL'} {n}")
    print(json.dumps({"status": "PASS" if passed == len(checks) else "FAIL", "checks": passed}, ensure_ascii=False))
    return 0 if passed == len(checks) else 1


# ============ 主流程 ============
def main() -> int:
    if sys.stdout and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(description="三语带钱词词页映射周更生成器")
    ap.add_argument("--current", default=None, help="当前档 CSV 路径 / docs/assets/<dir> / 目录名 / 短日期 MM-DD（默认最新档）")
    ap.add_argument("--previous", default=None, help="对照档（支持 MM-DD / 目录名 / CSV 路径；默认次新档）")
    ap.add_argument("--out", type=Path, default=None, help="输出目录（默认 docs/assets/<今天>）")
    ap.add_argument("--selftest", action="store_true", help="离线自检（不读 GSC 数据）")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    root = find_repo_root(Path(__file__))
    cur_b, prev_b = discover_bundles(root)
    cur_path = resolve_bundle_arg(args.current, root, cur_b)
    prev_path = resolve_bundle_arg(args.previous, root, prev_b)

    def rel(p: Path) -> str:
        try:
            return str(p.relative_to(root))
        except ValueError:
            return str(p)

    out = args.out or (root / "docs/assets" / datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d"))
    if not out.is_absolute():
        out = (Path.cwd() / out).resolve()
    out.mkdir(parents=True, exist_ok=True)

    cur = load(cur_path)
    prev = load(prev_path)
    window_c = read_window(cur_path)
    cur_label, prev_label = cur_path.parent.name, prev_path.parent.name

    zh = build_map(cur, "zh-hk", ZH_CURATED, min_imps=10, window=window_c)
    en = build_map(cur, "en", EN_CURATED, min_imps=5, window=window_c)
    ja = build_map(cur, "ja", set(), min_imps=10, window=window_c)
    en_cat = build_en_category_summary(cur, en)
    comparison = build_comparison(cur, prev, cur_label, prev_label)
    baselines, baseline_srcs = load_fixed_baselines(root)
    fixed_zh = build_fixed_map(cur, "zh-hk", baselines["zh-hk"], window_c)
    fixed_en = build_fixed_map(cur, "en", baselines["en"], window_c)
    fixed_ja = build_fixed_map(cur, "ja", baselines["ja"], window_c)
    assert_fixed_shapes(fixed_zh, len(baselines["zh-hk"]), window_c, "zh-hk")
    assert_fixed_shapes(fixed_en, len(baselines["en"]), window_c, "en")
    assert_fixed_shapes(fixed_ja, len(baselines["ja"]), window_c, "ja")
    fixed_summary = {
        "zh-hk": fixed_set_summary(fixed_zh),
        "en": fixed_set_summary(fixed_en),
        "ja": fixed_set_summary(fixed_ja),
    }

    # 历史回归锚点：只有 current 档是 2026-12-12 时才校验 12-13 交付焦点值
    if cur_label == FOCUS_ANCHOR_BUNDLE:
        validate_focus_anchor(zh, en)

    # 写盘前形状断言门：断言未过不得写盘
    assert_shapes(zh, en, ja, en_cat, comparison, window_c)

    zh.to_csv(out / "zh-hk-money-keyword-page-map.csv", index=False, encoding="utf-8-sig")
    en.to_csv(out / "en-money-keyword-page-map.csv", index=False, encoding="utf-8-sig")
    en_cat.to_csv(out / "en-category-opportunity-summary.csv", index=False, encoding="utf-8-sig")
    # ja 主文件固定输出 12 个保护词（含 NO_ROW 状态行），消除动态 min_imps 过滤导致 W-JA-GUARD 基线对不上
    fixed_ja.to_csv(out / "ja-protective-keyword-page-map.csv", index=False, encoding="utf-8-sig")
    ja.to_csv(out / "ja-dynamic-discovered-keyword-map.csv", index=False, encoding="utf-8-sig")
    fixed_zh.to_csv(out / "fixed-zh126-keyword-page-map.csv", index=False, encoding="utf-8-sig")
    fixed_en.to_csv(out / "fixed-en213-keyword-page-map.csv", index=False, encoding="utf-8-sig")
    comparison.to_csv(out / "hub-experiment-same-query-page-comparison.csv", index=False, encoding="utf-8-sig")

    summary = {
        "generated_for": "2026-12-13 strategy · weekly keyword page-map refresh (10.2#6)",
        "generated_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "source": {
            "current_bundle": cur_label,
            "current": rel(cur_path),
            "current_sha256": hashlib.sha256(cur_path.read_bytes()).hexdigest(),
            "previous_bundle": prev_label,
            "previous": rel(prev_path),
            "previous_sha256": hashlib.sha256(prev_path.read_bytes()).hexdigest(),
            "current_window": window_c,
            "method": "sum(position*impressions)/sum(impressions); observed main = highest impressions within locale, ties by better position",
        },
        "joined_dimension_totals": {
            "rows": int(len(cur)), "queries": int(cur["query_key"].nunique()), "pages": int(cur["page"].nunique()),
            "clicks": int(cur["clicks"].sum()), "impressions": int(cur["impressions"].sum()),
            "coverage_status": "COVERAGE_NOT_COMPARABLE",
        },
        "locales": {loc: locale_summary(cur, loc) for loc in ("zh-hk", "en", "ja")},
        "map_rows": {"zh-hk": int(len(zh)), "en": int(len(en)), "ja": int(len(fixed_ja)), "ja_dynamic_discovered": int(len(ja))},
        "kpi_rule": "T1/T2/T3/T4 and page-1 keyword counts MUST be read from fixed_set_summary (same query membership across windows); dynamic map_rows T1 counts mix membership changes and must not be compared across windows as SEO effect (lesson: 2026-12-20 false 'en T1 9->15' from member drift).",
        "fixed_baseline_sources": baseline_srcs,
        "fixed_set_summary": fixed_summary,
        "en_category_scope_note": "en-category-opportunity-summary.visible_queries counts ALL visible query rows matching topic regex (incl. <min_imps and spec/other queries); mapped_queries_in_map counts queries present in filtered en_money map. Different scopes, not an error.",
        "focus_anchor": "validated against 2026-12-13 delivery" if cur_label == FOCUS_ANCHOR_BUNDLE else "not applicable (current bundle != 2026-12-12)",
        "en_categories_no_visible_rows": en_cat.loc[en_cat["data_status"] == "NO_VISIBLE_QUERY_ROW_NOT_ZERO", "category"].tolist(),
        "same_query_page_comparison": {
            "rows": int(len(comparison)),
            "cohort": f"intersection of {cur_label} x {prev_label} hub pages; new rows excluded; descriptive only, not causal",
        },
        "boundaries": [
            "NO_VISIBLE_QUERY_ROW_NOT_ZERO",
            "query×page subset must not be compared as a coverage ratio to property or page dimensions",
            "locale en is not a country filter; no US-only query×page claim",
            "observed_main_page and recommended_primary_page are separate fields",
            "GSC visibility metrics are not qualified inquiries, orders, revenue, or ROI",
            "fixed_set_summary cross-page weighted position != specific page's own position (main_position); report both",
            "synthetic_mm_pattern flags mechanical size-combination queries (e.g. 190x260mm) whose disappearance shifts dynamic averages without SEO action",
        ],
    }
    (out / "query-page-analysis-summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
