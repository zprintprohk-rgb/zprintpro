#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts/seo-foundation-audit.py — 三语 SEO/AEO 技术地基 + GSC 钱词多 URL 路由只读审计器

两大模块（纯只读，绝不写 src，绝不 POST 任何生产接口）：
  A. GSC query×page（本地 CSV）钱词多 URL 分流与意图错配诊断：
     - 复用 money-keyword-page-map.py 已核实的同口径：同 locale 页面行求和、破平局按 (曝光降序, 位次升序)；
       并在有固定词表 CSV 时做逐词交叉核对（main page / imps / clicks 一致性）；
     - 每个 (query, url_locale) 桶计算：URL 数、top1/top2 URL 与曝光份额、加权平均排名、商业页（PDP/分类/服务/专题）
       合计曝光与最佳位次、首页曝光、跨 locale 曝光分流；
     - 输出确定性 action_class 与 freeze_eligible_after（复用 cohort-exact-window-retest.compute_schedule 计算
       D7 清洁窗口 lag2 最早就绪日，默认保守基线 2027-01-01）。
  B. 三语高流量承接页线上技术地基审计（HTML 与链接状态双缓存，支持秒级复算）：
     - hrefLang/canonical（属性解析大小写不敏感、正确排除 rel=manifest 的 hrefLang）：自身 canonical 一致、自引用、
       目标 HTTP 非 200/重定向、目标 canonical 不一致、双向回链（return link）缺失；
     - <main> 内链：404/410 死链、301/308 跳转链（记录 Location）、非 https 内链、跨 locale 正文内链；
     - JSON-LD：FAQPage 问题与答案是否都在可见 <main> 文本中（去标签去空白比对）、Product offers 币种与
       aggregateRating、Organization/LocalBusiness telephone 与 addressLocality、BreadcrumbList item URL；
     - meta description 语种错配（zh 英文 meta、en 含 CJK、ja 无假名纯汉字）与 title 品牌分层错配。

用法:
  python scripts/seo-foundation-audit.py --selftest
  python scripts/seo-foundation-audit.py --run --out-dir docs/assets/2026-12-24
  python scripts/seo-foundation-audit.py --run --refresh-links --out-dir docs/assets/2026-12-24
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import html as html_mod
import importlib.util
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (compatible; ZP-SeoFoundationAudit/1.0)"}
EXPECTED_PHONE_DIGITS = "8619880851334"
DEFAULT_D7_ELIGIBLE_AFTER = "2027-01-01"

COMMERCIAL_TYPES = {"pdp", "category", "service", "special_landing"}

MONEY_PATTERNS = [
    re.compile(r"(?:印刷|印製|印咭|訂製|訂做|訂造|定制|製作|制作|批發|起印|報價|报价|價錢|價格|价钱|价格|幾錢|特急|急件|即日|速印|快印)"),
    re.compile(r"\b(?:print(?:s|ing)?|custom(?:i[sz]e[ds])?|personalised|personalized|buy|order(?:ing)?|quote|pricing|price|wholesale|bulk|cheap|rush|same[- ]day|manufacturer|supplier|factory|moq|low\s+minimum)\b", re.I),
    re.compile(r"(?:プリント|オリジナル|注文|購入|価格|料金|見積|格安|特急|急ぎ|当日|翌日)"),
]
BRAND_QUERY_RE = re.compile(r"智印港|zprintpro|智印印港", re.I)


def url_locale(url: str) -> str:
    p = urllib.parse.urlsplit(url).path
    if p.startswith("/zh-hk/") or p == "/zh-hk":
        return "zh-hk"
    if p.startswith("/en/") or p == "/en":
        return "en"
    if p.startswith("/ja/") or p == "/ja":
        return "ja"
    return "root_other"


def classify_page(url: str) -> str:
    p = urllib.parse.urlsplit(url).path
    if p in ("/", "/zh-hk/", "/en/", "/ja/", "/zh-hk", "/en", "/ja"):
        return "home"
    if "/product/" in p:
        return "pdp"
    if "/category/" in p:
        return "category"
    if "/blog/" in p:
        return "blog"
    if "/services/" in p:
        return "service"
    if p.strip("/") in ("zh-hk/comiket-c109", "en/comiket-c109", "ja/comiket-c109", "zh-hk/nengajo-2027", "en/nengajo-2027", "ja/nengajo-2027") or "/comiket-" in p:
        return "special_landing"
    if "/quote" in p or "/contact" in p:
        return "conversion_utility"
    if any(k in p for k in ("/faq", "/about", "/legal", "/privacy", "/terms")):
        return "utility_info"
    return "other_page"


def is_money_query(q: str) -> bool:
    if BRAND_QUERY_RE.search(q):
        return False
    return any(p.search(q) for p in MONEY_PATTERNS)


INFO_SPEC_RE = re.compile(r"(\b(?:best|requirements?|how\s+to|what\s+are|what\s+is|templates?|sizes?|specs?|specifications?)\b|尺寸|大小|規格表|规格表|模板|點樣整|怎么印)", re.I)


def query_intent_subtype(q: str) -> str:
    return "INFO_SPEC" if INFO_SPEC_RE.search(q) else "TRANSACTIONAL_OR_HEAD"


def parse_attrs(tag: str) -> dict:
    m = re.match(r"<\s*([a-zA-Z0-9:-]+)", tag)
    body = tag[m.end():] if m else tag
    out = {}
    for am in re.finditer(r'([a-zA-Z_:][-\w:.]*)\s*(?:=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s"\'<>]+)))?', body):
        k = am.group(1).lower()
        if k == "/":
            continue
        v = next((g for g in am.groups()[1:] if g is not None), "")
        out[k] = html_mod.unescape(v)
    return out


def strip_html_to_text(s: str) -> str:
    s = re.sub(r"<script\b[^>]*>[\s\S]*?</script>", " ", s or "", flags=re.I)
    s = re.sub(r"<style\b[^>]*>[\s\S]*?</style>", " ", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html_mod.unescape(s)).strip()


def norm_compact(s: str) -> str:
    return re.sub(r"\s+", "", s or "")


def clean_internal_url(href: str, base_url: str) -> str:
    u = urllib.parse.urljoin(base_url, href.strip())
    sp = urllib.parse.urlsplit(u)
    if sp.hostname not in ("zprintpro.com", "www.zprintpro.com"):
        return ""
    if sp.path.startswith("/cdn-cgi/"):
        # Cloudflare Email Obfuscation etc.: handled in-browser by CF script, not a navigable page URL
        return ""
    scheme_host = "https://zprintpro.com"
    return f"{scheme_host}{sp.path}"


def extract_hreflang_entries(head_html: str) -> list[tuple[str, str]]:
    pairs = []
    for t in re.findall(r"<link\b[^>]*>", head_html, re.I):
        a = parse_attrs(t)
        rel_tokens = (a.get("rel") or "").lower().split()
        if "alternate" in rel_tokens and a.get("hreflang"):
            pairs.append((a["hreflang"].strip(), a.get("href", "").strip()))
    return pairs


def meta_lang_flag(locale: str, meta: str) -> str:
    if not meta:
        return "meta_missing"
    cjk = len(re.findall(r"[一-鿿]", meta))
    kana = len(re.findall(r"[぀-ヿ]", meta))
    latin = len(re.findall(r"[A-Za-z]", meta))
    if locale == "zh-hk" and cjk < 15 and latin > 40:
        return "zh_meta_mostly_english"
    if locale == "en" and cjk >= 5:
        return "en_meta_has_cjk"
    if locale == "ja" and kana == 0 and cjk >= 10:
        return "ja_meta_no_kana_pure_han"
    return "OK"


def title_brand_flag(locale: str, title: str) -> str:
    if locale == "zh-hk" and "ZprintPro" in title:
        return "zh_title_has_zprintpro"
    if locale != "zh-hk" and "智印港" in title:
        return "nonzh_title_has_zhiyingang"
    return "OK"


def _iter_jsonld_objects(data):
    items = data if isinstance(data, list) else [data]
    for it in items:
        if isinstance(it, dict) and isinstance(it.get("@graph"), list):
            for g in it["@graph"]:
                if isinstance(g, dict):
                    yield g
        elif isinstance(it, dict):
            yield it


def _offer_list(offers):
    if isinstance(offers, dict):
        return [offers]
    if isinstance(offers, list):
        return [o for o in offers if isinstance(o, dict)]
    return []


def _item_url(it) -> str:
    if isinstance(it, str):
        return it
    if isinstance(it, dict):
        return it.get("@id") or it.get("url") or ""
    return ""


def parse_page_foundation(url: str, html: str, status: int) -> dict:
    hm_end = html.lower().find("</head>")
    head_html = html[:hm_end] if hm_end >= 0 else html[:20000]
    links = re.findall(r"<link\b[^>]*>", head_html, re.I)
    canonical = ""
    for t in links:
        a = parse_attrs(t)
        if "canonical" in (a.get("rel") or "").lower().split():
            canonical = a.get("href", "")
            break
    hl_entries = extract_hreflang_entries(head_html)
    hl_map = {}
    dup_hl_langs = []
    for lang, href in hl_entries:
        if lang in hl_map:
            dup_hl_langs.append(lang)
        hl_map[lang] = href

    title = ""
    tm = re.search(r"<title\b[^>]*>([\s\S]*?)</title>", html, re.I)
    if tm:
        title = html_mod.unescape(tm.group(1)).strip()
    meta_desc = ""
    for t in re.findall(r"<meta\b[^>]*>", head_html, re.I):
        a = parse_attrs(t)
        if (a.get("name") or "").lower() == "description":
            meta_desc = a.get("content", "")
            break

    main_m = re.search(r"<main\b[^>]*>([\s\S]*?)</main>", html, re.I)
    main_html = main_m.group(1) if main_m else html
    main_text_compact = norm_compact(strip_html_to_text(main_html))

    loc = url_locale(url)
    lang_prefix = {"zh-hk": "zh", "en": "en", "ja": "ja"}.get(loc, loc)
    self_lang_match = next((v for k, v in hl_map.items() if k.lower().startswith(lang_prefix) and v.rstrip("/") == url.rstrip("/")), None)

    # JSON-LD extraction
    jsonld_parse_errors = 0
    faq_blocks = 0
    faq_q_total = faq_q_missing = 0
    faq_a_total = faq_a_missing = 0
    faq_missing_samples = []
    product_count = 0
    product_currencies = set()
    product_aggregate_rating_pages = 0
    telephones = set()
    addr_localities = set()
    breadcrumb_urls = []
    jsonld_types = Counter()

    for sm in re.finditer(r"(<script\b[^>]*>)([\s\S]*?)</script>", html, re.I):
        if parse_attrs(sm.group(1)).get("type", "").lower() != "application/ld+json":
            continue
        body = sm.group(2).strip()
        data = None
        for cand in (body, html_mod.unescape(body)):
            try:
                data = json.loads(cand)
                break
            except Exception:
                continue
        if data is None:
            jsonld_parse_errors += 1
            continue
        for obj in _iter_jsonld_objects(data):
            t = obj.get("@type")
            t_str = ",".join(t) if isinstance(t, list) else str(t)
            jsonld_types[t_str] += 1
            types_set = set(t if isinstance(t, list) else [t])
            if "FAQPage" in types_set:
                faq_blocks += 1
                for ent in obj.get("mainEntity", []) or []:
                    if not isinstance(ent, dict):
                        continue
                    q = str(ent.get("name") or "").strip()
                    ac = ent.get("acceptedAnswer") or {}
                    if isinstance(ac, list):
                        ac = ac[0] if ac else {}
                    ans = str((ac.get("text") if isinstance(ac, dict) else "") or "").strip()
                    if q:
                        faq_q_total += 1
                        if norm_compact(strip_html_to_text(q)) not in main_text_compact:
                            faq_q_missing += 1
                            if len(faq_missing_samples) < 3:
                                faq_missing_samples.append("Q:" + q[:100])
                    if ans:
                        faq_a_total += 1
                        if norm_compact(strip_html_to_text(ans)) not in main_text_compact:
                            faq_a_missing += 1
                            if len(faq_missing_samples) < 3:
                                faq_missing_samples.append("A:" + ans[:100])
            if "Product" in types_set:
                product_count += 1
                for o in _offer_list(obj.get("offers")):
                    cur = o.get("priceCurrency")
                    if not cur and isinstance(o.get("priceSpecification"), list) and o["priceSpecification"] and isinstance(o["priceSpecification"][0], dict):
                        cur = o["priceSpecification"][0].get("priceCurrency")
                    if cur:
                        product_currencies.add(str(cur))
                if obj.get("aggregateRating"):
                    product_aggregate_rating_pages += 1
            if types_set & {"Organization", "LocalBusiness", "Store", "ProfessionalService", "Corporation"}:
                if obj.get("telephone"):
                    telephones.add(str(obj["telephone"]))
                ad = obj.get("address")
                if isinstance(ad, dict):
                    for k in ("addressLocality", "addressRegion"):
                        if ad.get(k):
                            addr_localities.add(f"{k}:{ad[k]}")
            if "BreadcrumbList" in types_set:
                for el in obj.get("itemListElement", []) or []:
                    if isinstance(el, dict):
                        u = _item_url(el.get("item"))
                        cu = clean_internal_url(u, url) if u else ""
                        if cu:
                            breadcrumb_urls.append(cu)

    # Main internal links
    raw_main_hrefs = re.findall(r"<a\b[^>]*\bhref\s*=\s*['\"]([^'\"]+)['\"]", main_html, re.I)
    main_internal_urls = set()
    http_scheme_links = []
    for h in raw_main_hrefs:
        hd = html_mod.unescape(h).strip()
        if hd.startswith("http://"):
            u_abs = urllib.parse.urljoin(url, hd)
            if urllib.parse.urlsplit(u_abs).hostname in ("zprintpro.com", "www.zprintpro.com"):
                http_scheme_links.append(hd)
        cu = clean_internal_url(hd, url)
        if cu:
            main_internal_urls.add(cu)
    cross_locale_main = sorted(u for u in main_internal_urls if url_locale(u) not in (loc, "root_other"))
    same_locale_main = sorted(u for u in main_internal_urls if url_locale(u) == loc)

    canon_norm = canonical.rstrip("/") if canonical else ""
    url_norm = url.rstrip("/")
    return {
        "url": url,
        "http_status": status,
        "locale": loc,
        "page_type": classify_page(url),
        "title": title,
        "title_brand_flag": title_brand_flag(loc, title),
        "canonical": canonical,
        "canonical_matches_self": bool(canon_norm and canon_norm == url_norm),
        "hreflang_map": hl_map,
        "hreflang_langs": sorted(hl_map.keys()),
        "hreflang_duplicate_langs": sorted(set(dup_hl_langs)),
        "hreflang_has_self_url": any(v.rstrip("/") == url_norm for v in hl_map.values()),
        "hreflang_has_self_lang_target": bool(self_lang_match and self_lang_match.rstrip("/") == url_norm),
        "meta_description": meta_desc,
        "meta_description_len": len(meta_desc),
        "meta_lang_flag": meta_lang_flag(loc, meta_desc),
        "jsonld_parse_errors": jsonld_parse_errors,
        "jsonld_types": dict(jsonld_types),
        "faq_blocks": faq_blocks,
        "faq_questions_total": faq_q_total,
        "faq_questions_missing_in_main": faq_q_missing,
        "faq_answers_total": faq_a_total,
        "faq_answers_missing_in_main": faq_a_missing,
        "faq_missing_samples": faq_missing_samples,
        "product_count": product_count,
        "product_offer_currencies": sorted(product_currencies),
        "product_aggregate_rating_count": product_aggregate_rating_pages,
        "entity_telephones": sorted(telephones),
        "entity_telephone_non_whitelist": sorted(t for t in telephones if not re.sub(r"\D", "", t).endswith(EXPECTED_PHONE_DIGITS)),
        "entity_addr_locality_tokens": sorted(addr_localities),
        "breadcrumb_internal_urls": sorted(set(breadcrumb_urls)),
        "main_internal_urls": sorted(main_internal_urls),
        "same_locale_main_internal_count": len(same_locale_main),
        "cross_locale_main_internal_urls": cross_locale_main,
        "http_scheme_main_internal_links": sorted(set(http_scheme_links))[:10],
        "http_scheme_main_internal_count": len(set(http_scheme_links)),
    }


def evaluate_hreflang_targets(page_url: str, canonical: str, hl_map: dict, target_info: dict) -> dict:
    """Pure evaluator: target_info[url] = {status, location, canonical, hreflang_values(list), html_available}."""
    non200 = []
    redirect = []
    noncanonical = []
    no_return = []
    missing_hreflang_on_target = []
    src_norm = (canonical or page_url).rstrip("/")
    for lang, href in sorted(hl_map.items()):
        info = target_info.get(href)
        if info is None:
            non200.append({"lang": lang, "href": href, "status": "NOT_CHECKED"})
            continue
        st = info.get("status")
        if st != 200:
            non200.append({"lang": lang, "href": href, "status": st, "location": info.get("location")})
            if st and 300 <= int(st) < 400:
                redirect.append(href)
            continue
        tcanon = (info.get("canonical") or "").rstrip("/")
        if tcanon and tcanon != href.rstrip("/"):
            noncanonical.append({"lang": lang, "href": href, "target_canonical": info.get("canonical")})
        if info.get("html_available"):
            vals = info.get("hreflang_values") or []
            if not vals:
                missing_hreflang_on_target.append({"lang": lang, "href": href})
            elif src_norm not in [v.rstrip("/") for v in vals] and page_url.rstrip("/") not in [v.rstrip("/") for v in vals]:
                no_return.append({"lang": lang, "href": href})
    return {
        "hreflang_target_non200": non200,
        "hreflang_target_redirect_count": len(redirect),
        "hreflang_target_noncanonical": noncanonical,
        "hreflang_missing_return_link": no_return,
        "hreflang_target_missing_hreflang_block": missing_hreflang_on_target,
        "hreflang_all_targets_ok": not (non200 or noncanonical or no_return or missing_hreflang_on_target),
    }


def load_cohort_url_gates() -> dict[str, str]:
    """Reuse compute_schedule from cohort-exact-window-retest.py to get per-URL D7 lag2 ready dates."""
    path = ROOT / "scripts/cohort-exact-window-retest.py"
    spec = importlib.util.spec_from_file_location("cohort_exact_ret", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    reg = json.loads((ROOT / "scripts/cohort-exact-experiments.json").read_text(encoding="utf-8"))
    gates = defaultdict(list)
    for exp in reg["experiments"]:
        try:
            sch = mod.compute_schedule(exp, days=7, start_mode="clean")
            ready = sch["projected_earliest_shanghai_data_ready_lag2"]
        except Exception:
            continue
        for u in exp.get("page_urls", []):
            gates[u.rstrip("/") + "/"].append(ready)
    return {u: max(ds) for u, ds in gates.items()}


def analyze_gsc_routing(csv_path: Path) -> tuple[list[dict], dict]:
    qrows = defaultdict(list)
    with open(csv_path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            u = (r.get("页面") or "").strip()
            q = (r.get("热门查询") or "").strip()
            if not u or not q:
                continue
            imps = float(r.get("展示") or 0)
            clicks = float(r.get("点击次数") or 0)
            pos = float(r.get("排名") or 0)
            qrows[q].append({"url": u, "loc": url_locale(u), "type": classify_page(u), "imps": imps, "clicks": clicks, "pos": pos})

    q_totals = {q: sum(x["imps"] for x in rs) for q, rs in qrows.items()}
    buckets = []
    for q, rs in qrows.items():
        if not is_money_query(q):
            continue
        by_loc = defaultdict(list)
        for x in rs:
            by_loc[x["loc"]].append(x)
        for loc, lrs in by_loc.items():
            imps = sum(x["imps"] for x in lrs)
            clicks = sum(x["clicks"] for x in lrs)
            if imps <= 0:
                continue
            wpos = round(sum(x["imps"] * x["pos"] for x in lrs) / imps, 2)
            ranked = sorted(lrs, key=lambda x: (-x["imps"], x["pos"], x["url"]))
            top = ranked[0]
            second = ranked[1] if len(ranked) > 1 else None
            top_share = round(top["imps"] / imps, 4)
            second_share = round(second["imps"] / imps, 4) if second else 0.0
            crs = [x for x in lrs if x["type"] in COMMERCIAL_TYPES]
            c_imps = sum(x["imps"] for x in crs)
            best_c = sorted(crs, key=lambda x: (-x["imps"], x["pos"], x["url"]))[0] if crs else None
            home_imps = sum(x["imps"] for x in lrs if x["type"] == "home")
            other_loc_imps = q_totals[q] - imps

            flags = []
            if second and second["imps"] >= 5 and second_share >= 0.2 and imps >= 10:
                flags.append("SPLIT_TWO_URLS")
            if top["type"] == "blog" and c_imps > 0 and imps >= 5:
                flags.append("BLOG_TOP_OVER_COMMERCIAL")
            if top["type"] == "blog" and c_imps == 0 and imps >= 5:
                flags.append("BLOG_TOP_COMMERCIAL_ABSENT")
            if c_imps == 0 and imps >= 10:
                flags.append("NO_COMMERCIAL_IMPRESSIONS")
            if other_loc_imps >= 5 and other_loc_imps / q_totals[q] >= 0.15:
                flags.append("CROSS_LOCALE_IMPRESSION_SHARE")

            subtype = query_intent_subtype(q)
            if subtype == "INFO_SPEC":
                action = "PROTECT_INFO_GUIDE_AND_GEO_BRIDGE" if top["type"] == "blog" and top["pos"] <= 30 else "WATCH_LOW_VOLUME_OR_OTHER"
            elif top["type"] in COMMERCIAL_TYPES and top_share >= 0.6 and imps >= 10:
                action = "PROTECT_COMMERCIAL_WINNER"
            elif ("BLOG_TOP_OVER_COMMERCIAL" in flags or "BLOG_TOP_COMMERCIAL_ABSENT" in flags or ("NO_COMMERCIAL_IMPRESSIONS" in flags and top["type"] in ("blog", "other_page", "utility_info"))) and imps >= 10:
                action = "ROUTE_FROM_BLOG_OR_FIX_INTENT"
            elif "SPLIT_TWO_URLS" in flags and imps >= 15:
                action = "DIFFERENTIATE_MULTI_URL_INTENT"
            else:
                action = "WATCH_LOW_VOLUME_OR_OTHER"

            buckets.append({
                "query": q,
                "intent_subtype": subtype,
                "url_locale": loc,
                "query_total_imps_all_locales": int(q_totals[q]),
                "bucket_imps": int(imps),
                "bucket_clicks": int(clicks),
                "bucket_ctr_pct": round(clicks / imps * 100, 2),
                "weighted_pos": wpos,
                "other_locale_imps": int(other_loc_imps),
                "url_count": len(lrs),
                "top_url": top["url"],
                "top_url_type": top["type"],
                "top_imps": int(top["imps"]),
                "top_pos": round(top["pos"], 2),
                "top_share": top_share,
                "second_url": second["url"] if second else "",
                "second_imps": int(second["imps"]) if second else 0,
                "second_share": second_share,
                "commercial_imps": int(c_imps),
                "commercial_share": round(c_imps / imps, 4),
                "best_commercial_url": best_c["url"] if best_c else "",
                "best_commercial_imps": int(best_c["imps"]) if best_c else 0,
                "best_commercial_pos": round(best_c["pos"], 2) if best_c else None,
                "home_imps": int(home_imps),
                "flags": "|".join(flags),
                "action_class": action,
            })
    summary = {
        "csv_path": str(csv_path.relative_to(ROOT) if csv_path.is_relative_to(ROOT) else csv_path),
        "total_query_page_rows_read": sum(len(v) for v in qrows.values()),
        "unique_queries_total": len(qrows),
        "money_buckets_with_imps_gt_0": len(buckets),
        "unique_money_queries": len({b["query"] for b in buckets}),
    }
    return buckets, summary


def crosscheck_fixed_maps(buckets_csv_path: Path, zh_fixed: Path, en_fixed: Path) -> dict:
    qrows = defaultdict(list)
    with open(buckets_csv_path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            u = r["页面"]
            qrows[r["热门查询"]].append((u, url_locale(u), float(r["展示"]), float(r["点击次数"]), float(r["排名"])))
    res = {}
    for name, p, loc in (("zh126", zh_fixed, "zh-hk"), ("en213", en_fixed, "en")):
        if not p.exists():
            res[name] = {"present": False}
            continue
        with open(p, encoding="utf-8-sig", newline="") as fh:
            fixed = list(csv.DictReader(fh))
        overlap = mm = mi = mc = 0
        for f in fixed:
            cand = [x for x in qrows.get(f["query"], []) if x[1] == loc]
            if not cand:
                continue
            overlap += 1
            best = sorted(cand, key=lambda x: (-x[2], x[4], x[0]))[0]
            exp = f["observed_main_page"]
            exp_full = "https://zprintpro.com" + exp if exp.startswith("/") else exp
            mm += 1 if best[0] == exp_full else 0
            mi += 1 if abs(sum(x[2] for x in cand) - float(f["impressions"])) < 0.01 else 0
            mc += 1 if abs(sum(x[3] for x in cand) - float(f["clicks"])) < 0.01 else 0
        res[name] = {"present": True, "overlap": overlap, "main_match": mm, "imps_match": mi, "clicks_match": mc, "all_match": overlap > 0 and overlap == mm == mi == mc}
    return res


def fetch_raw_no_redirect(url: str, timeout: int = 25) -> tuple[int, str | None, str]:
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None
    opener = urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, headers=UA)
    try:
        with opener.open(req, timeout=timeout) as resp:
            return int(resp.status), None, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        loc = e.headers.get("Location") if e.headers else None
        body = ""
        try:
            body = e.read().decode("utf-8", errors="replace")
        except Exception:
            pass
        return int(e.code), (urllib.parse.urljoin(url, loc) if loc else None), body
    except Exception as e:
        return -1, f"{type(e).__name__}: {e}", ""


class CachedIO:
    def __init__(self, html_cache_dir: Path, status_cache_path: Path, refresh_html: bool, refresh_links: bool):
        self.html_cache_dir = html_cache_dir
        self.status_cache_path = status_cache_path
        self.refresh_html = refresh_html
        self.refresh_links = refresh_links
        self.html_cache_dir.mkdir(parents=True, exist_ok=True)
        self.status_cache = {}
        if status_cache_path.exists():
            try:
                self.status_cache = json.loads(status_cache_path.read_text(encoding="utf-8"))
            except Exception:
                self.status_cache = {}
        self._lock_time = 0.0

    def _paths(self, url: str) -> tuple[Path, Path]:
        k = hashlib.sha256(url.encode("utf-8")).hexdigest()[:20]
        return self.html_cache_dir / (k + ".html"), self.html_cache_dir / (k + ".html.meta.json")

    def get_html(self, url: str) -> tuple[int, str, bool]:
        hp, mp = self._paths(url)
        if not self.refresh_html and hp.exists() and mp.exists():
            try:
                meta = json.loads(mp.read_text(encoding="utf-8"))
                if int(meta.get("status", 0)) == 200:
                    return 200, hp.read_text(encoding="utf-8"), True
            except Exception:
                pass
        st, loc, body = fetch_raw_no_redirect(url)
        if st == 200 and body:
            hp.write_text(body, encoding="utf-8", newline="\n")
            mp.write_text(json.dumps({"url": url, "status": st, "fetched_at": time.strftime("%Y-%m-%d %H:%M:%S")}, ensure_ascii=False), encoding="utf-8", newline="\n")
        return st, body, False

    def get_status(self, url: str) -> dict:
        ent = self.status_cache.get(url)
        if not self.refresh_links and ent and ent.get("status", -1) != -1:
            return ent
        st, loc, body = fetch_raw_no_redirect(url)
        ent = {"status": st, "location": loc, "fetched_at": time.strftime("%Y-%m-%d %H:%M:%S")}
        self.status_cache[url] = ent
        # Opportunistically store 200 HTML into html cache for reciprocity reuse
        if st == 200 and body:
            hp, mp = self._paths(url)
            if not hp.exists():
                hp.write_text(body, encoding="utf-8", newline="\n")
                mp.write_text(json.dumps({"url": url, "status": st, "fetched_at": time.strftime("%Y-%m-%d %H:%M:%S")}, ensure_ascii=False), encoding="utf-8", newline="\n")
        time.sleep(0.12)
        return ent

    def save(self):
        self.status_cache_path.write_text(json.dumps(self.status_cache, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")


def run_live(out_dir: Path, top_n_per_locale: int, refresh_html: bool, refresh_links: bool, delay: float) -> dict:
    gsc_csv = ROOT / "docs/assets/2026-12-24/gsc-query-page-28d.csv"
    buckets, gsc_summary = analyze_gsc_routing(gsc_csv)
    fixed_cc = crosscheck_fixed_maps(
        gsc_csv,
        ROOT / "docs/assets/2026-12-24/fixed-zh126-keyword-page-map.csv",
        ROOT / "docs/assets/2026-12-24/fixed-en213-keyword-page-map.csv",
    )
    cohort_gates = load_cohort_url_gates()

    for b in buckets:
        gate_dates = [DEFAULT_D7_ELIGIBLE_AFTER]
        for u in (b["top_url"], b["best_commercial_url"]):
            if u:
                norm = u.rstrip("/") + "/"
                if norm in cohort_gates:
                    gate_dates.append(cohort_gates[norm])
        b["d7_eligible_after_no_exemption"] = max(gate_dates)

    io = CachedIO(
        html_cache_dir=ROOT / ".hermes/tmp/inquiry-html-cache",
        status_cache_path=ROOT / ".hermes/tmp/seo-foundation-link-status-cache.json",
        refresh_html=refresh_html,
        refresh_links=refresh_links,
    )

    # Seed URL selection: top money-impression URLs per locale + homepages + inquiry-audit 42 URLs
    money_imps_by_url = defaultdict(int)
    for b in buckets:
        money_imps_by_url[b["top_url"]] += b["bucket_imps"]
    seed: list[str] = []
    for loc in ("zh-hk", "en", "ja"):
        cand = sorted([u for u in money_imps_by_url if url_locale(u) == loc], key=lambda u: -money_imps_by_url[u])[:top_n_per_locale]
        for u in cand:
            if u not in seed:
                seed.append(u)
    for u in ("https://zprintpro.com/zh-hk/", "https://zprintpro.com/en/", "https://zprintpro.com/ja/"):
        if u not in seed:
            seed.append(u)
    inq_pages_path = ROOT / "docs/assets/2026-12-24/inquiry-entry-audit-pages.json"
    if inq_pages_path.exists():
        for r in json.loads(inq_pages_path.read_text(encoding="utf-8")):
            u = r.get("url", "")
            if u and u not in seed:
                seed.append(u)

    print(f"[live] seed pages: {len(seed)}", flush=True)
    page_rows = []
    cache_hits = 0

    def _fetch_one(u):
        st, html, cached = io.get_html(u)
        time.sleep(delay if not cached else 0)
        if st == 200 and html:
            return parse_page_foundation(u, html, st), cached
        return {"url": u, "http_status": st, "locale": url_locale(u), "page_type": classify_page(u), "error": "non_200_or_fetch_failed"}, cached

    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = {ex.submit(_fetch_one, u): u for u in seed}
        for i, fut in enumerate(as_completed(futs), 1):
            try:
                row, cached = fut.result()
                cache_hits += 1 if cached else 0
                page_rows.append(row)
                print(f"[live page {i}/{len(seed)}] {row['http_status']} cache={cached} {row['url']}", flush=True)
            except Exception as e:
                u = futs[fut]
                page_rows.append({"url": u, "http_status": -1, "error": f"{type(e).__name__}: {e}"})
    io.save()

    ok_pages = [r for r in page_rows if r.get("http_status") == 200]
    seed_by_url = {r["url"]: r for r in ok_pages}
    # Also map canonical URL -> row for reciprocity checks
    seed_by_canon = {(r.get("canonical") or r["url"]).rstrip("/"): r for r in ok_pages}

    internal_urls = sorted({u for r in ok_pages for u in r["main_internal_urls"]})
    hl_urls = sorted({href for r in ok_pages for href in r["hreflang_map"].values() if href.startswith("http")})
    all_status_targets = sorted(set(internal_urls) | set(hl_urls) | set(r["url"] for r in ok_pages))
    print(f"[live] unique internal links={len(internal_urls)}, unique hreflang targets={len(hl_urls)}, total status checks={len(all_status_targets)}", flush=True)

    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(io.get_status, u): u for u in all_status_targets}
        for i, fut in enumerate(as_completed(futs), 1):
            u = futs[fut]
            try:
                st = fut.result()["status"]
            except Exception:
                st = -1
            if i % 25 == 0 or i == len(all_status_targets):
                print(f"[status {i}/{len(all_status_targets)}] last={st} {u}", flush=True)
            # persist incrementally every 50
            if i % 50 == 0:
                io.save()
    io.save()

    # Ensure target HTML available for hreflang targets returning 200 (for reciprocity + canonical)
    target_html_map = {}
    need_html = [u for u in hl_urls if io.status_cache.get(u, {}).get("status") == 200]
    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = {ex.submit(io.get_html, u): u for u in need_html}
        for fut in as_completed(futs):
            u = futs[fut]
            try:
                st, body, _ = fut.result()
                if st == 200 and body:
                    target_html_map[u.rstrip("/")] = body
            except Exception:
                pass

    # Build target_info for each page's hreflang evaluation
    page_results = []
    for r in sorted(ok_pages, key=lambda x: x["url"]):
        t_info = {}
        for lang, href in r["hreflang_map"].items():
            st_ent = io.status_cache.get(href, {"status": "UNKNOWN", "location": None})
            trow = seed_by_url.get(href) or seed_by_canon.get(href.rstrip("/"))
            body = target_html_map.get(href.rstrip("/"))
            if trow is not None:
                canon = trow["canonical"]
                vals = list(trow["hreflang_map"].values())
                avail = True
            elif body:
                tr = parse_page_foundation(href, body, 200)
                canon = tr["canonical"]
                vals = list(tr["hreflang_map"].values())
                avail = True
            else:
                canon, vals, avail = "", [], False
            t_info[href] = {
                "status": st_ent.get("status"),
                "location": st_ent.get("location"),
                "canonical": canon,
                "hreflang_values": vals,
                "html_available": avail,
            }
        hl_eval = evaluate_hreflang_targets(r["url"], r["canonical"], r["hreflang_map"], t_info)
        broken_links = []
        redirect_links = []
        other_error_links = []
        for u in r["main_internal_urls"]:
            se = io.status_cache.get(u, {"status": "UNKNOWN"})
            st = se.get("status")
            if st in (404, 410):
                broken_links.append({"url": u, "status": st})
            elif isinstance(st, int) and 300 <= st < 400:
                redirect_links.append({"url": u, "status": st, "location": se.get("location")})
            elif st == "UNKNOWN" or st == -1 or (isinstance(st, int) and st >= 400):
                other_error_links.append({"url": u, "status": st})
        out = dict(r)
        out.pop("main_internal_urls", None)
        out.update(hl_eval)
        out["broken_main_internal_links"] = broken_links
        out["redirecting_main_internal_links"] = redirect_links
        out["other_error_main_internal_links"] = other_error_links
        out["canonical_or_hreflang_self_issue"] = (not r["canonical_matches_self"]) or (not r["hreflang_has_self_lang_target"] and len(r["hreflang_map"]) > 0) or bool(r["hreflang_duplicate_langs"])
        page_results.append(out)

    # Aggregate summaries
    def pages_with(pred):
        return [r["url"] for r in page_results if pred(r)]

    broken_url_sources = defaultdict(list)
    for r in page_results:
        for b in r["broken_main_internal_links"]:
            broken_url_sources[b["url"]].append((r["url"], b["status"]))
    redirect_url_map = {}
    for r in page_results:
        for b in r["redirecting_main_internal_links"]:
            redirect_url_map[b["url"]] = (b["status"], b.get("location"), redirect_url_map.get(b["url"], (0, "", []))[2] + [r["url"]])

    live_summary = {
        "pages_selected_seed": len(seed),
        "pages_http_200_analyzed": len(page_results),
        "seed_html_cache_hits": cache_hits,
        "seed_non_200_urls": [{"url": r["url"], "status": r["http_status"]} for r in page_rows if r.get("http_status") != 200],
        "hreflang_all_targets_ok_pages": len(pages_with(lambda r: r["hreflang_all_targets_ok"])),
        "hreflang_pages_with_non200_target": pages_with(lambda r: len(r["hreflang_target_non200"]) > 0),
        "hreflang_pages_with_redirect_target": pages_with(lambda r: r["hreflang_target_redirect_count"] > 0),
        "hreflang_pages_with_noncanonical_target": pages_with(lambda r: len(r["hreflang_target_noncanonical"]) > 0),
        "hreflang_pages_with_missing_return_link": pages_with(lambda r: len(r["hreflang_missing_return_link"]) > 0),
        "hreflang_pages_missing_self_lang_target": pages_with(lambda r: not r["hreflang_has_self_lang_target"] and len(r["hreflang_map"]) > 0),
        "canonical_mismatch_pages": pages_with(lambda r: not r["canonical_matches_self"]),
        "internal_broken_unique_urls": sorted(broken_url_sources.keys()),
        "internal_broken_page_count": len(pages_with(lambda r: len(r["broken_main_internal_links"]) > 0)),
        "internal_broken_instances": [
            {"target": u, "status": v[0][1], "linking_pages_sample": sorted({x[0] for x in v})[:8], "linking_pages_total": len({x[0] for x in v})}
            for u, v in sorted(broken_url_sources.items(), key=lambda kv: -len(kv[1]))
        ][:40],
        "internal_redirecting_unique_urls": [
            {"url": u, "status": v[0], "location": v[1], "linking_pages_total": len(set(v[2])), "linking_pages_sample": sorted(set(v[2]))[:5]}
            for u, v in sorted(redirect_url_map.items(), key=lambda kv: -len(set(kv[1][2])))
        ][:40],
        "internal_redirecting_page_count": len(pages_with(lambda r: len(r["redirecting_main_internal_links"]) > 0)),
        "meta_lang_issue_pages": [{"url": r["url"], "flag": r["meta_lang_flag"], "meta": r["meta_description"][:160]} for r in page_results if r["meta_lang_flag"] != "OK"],
        "title_brand_issue_pages": [{"url": r["url"], "flag": r["title_brand_flag"], "title": r["title"]} for r in page_results if r["title_brand_flag"] != "OK"],
        "faq_schema_visible_mismatch_pages": [{"url": r["url"], "q_total": r["faq_questions_total"], "q_missing": r["faq_questions_missing_in_main"], "a_total": r["faq_answers_total"], "a_missing": r["faq_answers_missing_in_main"], "samples": r["faq_missing_samples"]} for r in page_results if r["faq_questions_missing_in_main"] > 0 or r["faq_answers_missing_in_main"] > 0],
        "product_aggregate_rating_pages": [{"url": r["url"], "count": r["product_aggregate_rating_count"]} for r in page_results if r["product_aggregate_rating_count"] > 0],
        "entity_non_whitelist_phone_pages": [{"url": r["url"], "phones": r["entity_telephone_non_whitelist"]} for r in page_results if r["entity_telephone_non_whitelist"]],
        "entity_addr_tokens_seen": sorted({t for r in page_results for t in r["entity_addr_locality_tokens"]}),
        "jsonld_parse_error_pages": [{"url": r["url"], "errors": r["jsonld_parse_errors"]} for r in page_results if r["jsonld_parse_errors"] > 0],
        "pages_with_cross_locale_main_links": len(pages_with(lambda r: len(r["cross_locale_main_internal_urls"]) > 0)),
        "pages_with_http_scheme_main_links": len(pages_with(lambda r: r["http_scheme_main_internal_count"] > 0)),
        "hreflang_zh_lang_tag_variants": dict(Counter(k for r in page_results for k in r["hreflang_map"] if k.lower().startswith("zh"))),
        "hreflang_x_default_target_locales": dict(Counter(url_locale(v) for r in page_results for k, v in r["hreflang_map"].items() if k.lower() == "x-default")),
    }

    # Routing summary aggregates
    def bucket_filter(b, pred):
        return [x for x in b if pred(x)]

    by_loc_action = {}
    for loc in ("zh-hk", "en", "ja"):
        sub = [b for b in buckets if b["url_locale"] == loc]
        by_loc_action[loc] = {
            "money_buckets": len(sub),
            "money_bucket_imps_sum": sum(b["bucket_imps"] for b in sub),
            "money_bucket_clicks_sum": sum(b["bucket_clicks"] for b in sub),
            "action_class_counts": dict(Counter(b["action_class"] for b in sub)),
            "action_class_imps": {k: sum(b["bucket_imps"] for b in sub if b["action_class"] == k) for k in sorted({x["action_class"] for x in sub})},
            "split_two_urls_count": sum(1 for b in sub if "SPLIT_TWO_URLS" in b["flags"]),
            "blog_top_over_commercial_count": sum(1 for b in sub if "BLOG_TOP_OVER_COMMERCIAL" in b["flags"]),
            "cross_locale_share_count": sum(1 for b in sub if "CROSS_LOCALE_IMPRESSION_SHARE" in b["flags"]),
        }

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "seo-foundation-page-audit.json").write_text(json.dumps(page_results, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

    routing_fields = ["query", "intent_subtype", "url_locale", "query_total_imps_all_locales", "bucket_imps", "bucket_clicks", "bucket_ctr_pct", "weighted_pos", "other_locale_imps", "url_count", "top_url", "top_url_type", "top_imps", "top_pos", "top_share", "second_url", "second_imps", "second_share", "commercial_imps", "commercial_share", "best_commercial_url", "best_commercial_imps", "best_commercial_pos", "home_imps", "flags", "action_class", "d7_eligible_after_no_exemption"]
    with open(out_dir / "gsc-money-query-routing-map.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=routing_fields)
        w.writeheader()
        for b in sorted(buckets, key=lambda x: (-x["bucket_imps"], x["query"], x["url_locale"])):
            w.writerow({k: b[k] for k in routing_fields})

    flagged = [b for b in buckets if b["action_class"] in ("ROUTE_FROM_BLOG_OR_FIX_INTENT", "DIFFERENTIATE_MULTI_URL_INTENT")]
    with open(out_dir / "gsc-money-query-action-queue.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=routing_fields)
        w.writeheader()
        for b in sorted(flagged, key=lambda x: (-x["bucket_imps"], x["query"], x["url_locale"])):
            w.writerow({k: b[k] for k in routing_fields})

    summary = {
        "generated_at_local": time.strftime("%Y-%m-%d %H:%M:%S"),
        "source_gsc": {
            "csv": "docs/assets/2026-12-24/gsc-query-page-28d.csv",
            "requested_window_pt": "2026-11-26..2026-12-23 (actual_data_end=2026-12-22 per 12-24 crosscheck)",
            "joined_dimension_caveat": "query×page is an anonymized/joined subset; sums of bucket impressions do not equal property total clicks. CTA/impressions != orders.",
        },
        "money_definition_note": "Brand queries containing 智印港/ZprintPro excluded; commercial modifier/printing terms per locale; buckets grouped by URL locale (cross-locale impressions reported separately as other_locale_imps). Same-locale sum and (-imps, pos) tie-break verified against fixed maps.",
        "gsc_routing_summary": {**gsc_summary, "by_locale": by_loc_action, "fixed_map_crosscheck": fixed_cc},
        "routing_action_examples": {
            "route_from_blog_or_intent_top30": [{k: b[k] for k in ("query", "url_locale", "bucket_imps", "top_url", "top_pos", "best_commercial_url", "best_commercial_pos", "commercial_share", "d7_eligible_after_no_exemption")} for b in sorted([x for x in buckets if x["action_class"] == "ROUTE_FROM_BLOG_OR_FIX_INTENT"], key=lambda x: -x["bucket_imps"])[:30]],
            "multi_url_split_top25": [{k: b[k] for k in ("query", "url_locale", "bucket_imps", "top_url", "top_share", "second_url", "second_share", "d7_eligible_after_no_exemption")} for b in sorted([x for x in buckets if x["action_class"] == "DIFFERENTIATE_MULTI_URL_INTENT"], key=lambda x: -x["bucket_imps"])[:25]],
            "cross_locale_top20": [{k: b[k] for k in ("query", "url_locale", "bucket_imps", "other_locale_imps", "top_url")} for b in sorted([x for x in buckets if "CROSS_LOCALE_IMPRESSION_SHARE" in x["flags"] and x["url_locale"] == "zh-hk" or ("CROSS_LOCALE_IMPRESSION_SHARE" in x["flags"] and x["url_locale"] == "en")], key=lambda x: -x["other_locale_imps"])[:20]],
        },
        "live_foundation_summary": live_summary,
        "boundaries": "Read-only SSR HTML + link status GET (redirects NOT followed for status classification). No form POST, no browser rendering of client-only accordions (FAQ visibility compared against <main> DOM text), no src changes. Recommendations frozen by d7_eligible_after_no_exemption unless K3 explicitly exempts.",
    }
    (out_dir / "seo-foundation-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return summary


def selftest() -> int:
    checks = []

    def ck(n, cond):
        checks.append((n, bool(cond)))

    # 1. Attribute parser case-insensitive keys & order independence
    a = parse_attrs('<link href="https://zprintpro.com/en/x/" hrefLang="en" rel="alternate"/>')
    ck("parse_attrs_hrefLang_camelcase_and_order", a["hreflang"] == "en" and a["rel"] == "alternate" and a["href"].endswith("/en/x/"))
    # 2. extract_hreflang_entries excludes manifest links with hrefLang
    hl = extract_hreflang_entries('<link rel="manifest" href="/m.json" hrefLang="zh-HK"/><link rel="alternate" href="https://zprintpro.com/ja/x/" hrefLang="ja"/><link hrefLang="en" href="https://zprintpro.com/en/x/" rel="alternate" />')
    ck("extract_hreflang_excludes_manifest_and_handles_unquoted_or_order", hl == [("ja", "https://zprintpro.com/ja/x/"), ("en", "https://zprintpro.com/en/x/")])
    # 3. page type classifier
    ck("classify_page_types", classify_page("https://zprintpro.com/zh-hk/") == "home" and classify_page("https://zprintpro.com/en/product/a2-posters/") == "pdp" and classify_page("https://zprintpro.com/ja/category/posters/") == "category" and classify_page("https://zprintpro.com/en/comiket-c109/") == "special_landing" and classify_page("https://zprintpro.com/zh-hk/blog/x/") == "blog")
    # 4. money & brand query classification
    ck("money_query_regex_and_brand_exclusion", is_money_query("貼紙印刷") and is_money_query("custom sticker printing") and is_money_query("同人誌 印刷") and not is_money_query("智印港") and not is_money_query("zprintpro") and not is_money_query("weather forecast"))
    # 5. meta language flags
    ck("meta_lang_flag_rules", meta_lang_flag("zh-hk", "Detailed specifications and strategies for MTR advertising across Hong Kong.") == "zh_meta_mostly_english" and meta_lang_flag("en", "專業印刷高品質貼紙") == "en_meta_has_cjk" and meta_lang_flag("ja", "貼紙印刷専門店高品質製作") == "ja_meta_no_kana_pure_han" and meta_lang_flag("ja", "貼紙をオーダー印刷いたします") == "OK")
    # 6. title brand flags
    ck("title_brand_flag_rules", title_brand_flag("zh-hk", "貼紙印刷 | ZprintPro") == "zh_title_has_zprintpro" and title_brand_flag("en", "貼紙印刷 智印港") == "nonzh_title_has_zhiyingang" and title_brand_flag("zh-hk", "貼紙印刷 | 智印港") == "OK")
    # 7. rich HTML page fixture: FAQ answer with link HTML vs visible text, missing Q, internal cross-locale & http links
    fixture = """<!doctype html><html><head>
    <link rel="canonical" href="https://zprintpro.com/zh-hk/product/food-boxes/"/>
    <link rel="alternate" hrefLang="zh-Hant-HK" href="https://zprintpro.com/zh-hk/product/food-boxes/"/>
    <link rel="alternate" hrefLang="en" href="https://zprintpro.com/en/product/food-boxes/"/>
    <meta name="description" content="食品盒印刷報價，十個起訂，專人報價。"/>
    <script type="application/ld+json">{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":"最少幾個起訂？","acceptedAnswer":{"@type":"Answer","text":"十個起訂，<a href='/zh-hk/quote/'>聯絡報價</a>"}},{"@type":"Question","name":"隱藏問題？","acceptedAnswer":{"@type":"Answer","text":"隱藏答案內容"}}]}</script>
    <script type="application/ld+json">{"@type":"Product","name":"Food Box","offers":{"priceCurrency":"HKD","price":"3.00"}}</script>
    </head><body><main><h1>食品盒印刷</h1><p>最少幾個起訂？ 十個起訂， 聯絡報價</p>
    <a href="/zh-hk/category/packaging/">內鏈</a><a href="http://zprintpro.com/zh-hk/blog/x/">http鏈</a><a href="/en/product/food-boxes/">cross</a>
    </main></body></html>"""
    pf = parse_page_foundation("https://zprintpro.com/zh-hk/product/food-boxes/", fixture, 200)
    ck("faq_question_and_answer_visible_comparison", pf["faq_questions_total"] == 2 and pf["faq_questions_missing_in_main"] == 1 and pf["faq_answers_total"] == 2 and pf["faq_answers_missing_in_main"] == 1)
    ck("page_foundation_canonical_hreflang_currency_flags", pf["canonical_matches_self"] and pf["hreflang_has_self_lang_target"] and pf["meta_lang_flag"] == "OK" and pf["product_offer_currencies"] == ["HKD"])
    ck("internal_links_http_and_cross_locale_detected", pf["http_scheme_main_internal_count"] == 1 and pf["cross_locale_main_internal_urls"] == ["https://zprintpro.com/en/product/food-boxes/"] and "https://zprintpro.com/zh-hk/category/packaging/" in pf["main_internal_urls"])
    # 8. Hreflang target evaluator: non200, redirect, noncanonical, missing return, all-ok
    hl_map = {"zh-Hant-HK": "https://zprintpro.com/zh-hk/x/", "en": "https://zprintpro.com/en/x/", "ja": "https://zprintpro.com/ja/x/", "x-default": "https://zprintpro.com/zh-hk/x/"}
    tinfo = {
        "https://zprintpro.com/zh-hk/x/": {"status": 200, "canonical": "https://zprintpro.com/zh-hk/x/", "hreflang_values": list(hl_map.values()), "html_available": True},
        "https://zprintpro.com/en/x/": {"status": 301, "location": "https://zprintpro.com/en/y/", "canonical": "", "hreflang_values": [], "html_available": False},
        "https://zprintpro.com/ja/x/": {"status": 200, "canonical": "https://zprintpro.com/ja/other/", "hreflang_values": ["https://zprintpro.com/ja/x/"], "html_available": True},
    }
    ev = evaluate_hreflang_targets("https://zprintpro.com/zh-hk/x/", "https://zprintpro.com/zh-hk/x/", hl_map, tinfo)
    ck("hreflang_target_evaluator_flags_301_noncanonical_and_no_return", len(ev["hreflang_target_non200"]) == 1 and ev["hreflang_target_redirect_count"] == 1 and len(ev["hreflang_target_noncanonical"]) == 1 and len(ev["hreflang_missing_return_link"]) == 1 and not ev["hreflang_all_targets_ok"])

    # 9. GSC routing synthetic CSV (temp dir)
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "gsc.csv"
        rows = [
            # Query A: 40 imps, blog top 25 vs pdp 10 -> tie? blog 25, pdp 10 (25%), plus en url 15 -> bucket zh imps=35, other=15
            ["貼紙印刷", "https://zprintpro.com/zh-hk/blog/s/", 1, 25, 8.5],
            ["貼紙印刷", "https://zprintpro.com/zh-hk/product/s/", 2, 10, 5.0],
            ["貼紙印刷", "https://zprintpro.com/en/product/s/", 0, 15, 9.0],
            # Query B: tie on imps 6 vs 6 -> lower pos wins; commercial winner protected
            ["custom stickers", "https://zprintpro.com/en/product/a/", 0, 6, 7.5],
            ["custom stickers", "https://zprintpro.com/en/product/b/", 0, 6, 12.0],
        ]
        with open(p, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["热门查询", "页面", "点击次数", "展示", "点击率(%)", "排名"])
            w.writerows(rows)
        bs, _ = analyze_gsc_routing(p)
        bA = [b for b in bs if b["query"] == "貼紙印刷" and b["url_locale"] == "zh-hk"][0]
        bB = [b for b in bs if b["query"] == "custom stickers"][0]
        ck("routing_bucket_same_locale_sum_and_cross_locale_split", bA["bucket_imps"] == 35 and bA["other_locale_imps"] == 15 and bA["commercial_imps"] == 10 and "CROSS_LOCALE_IMPRESSION_SHARE" in bA["flags"])
        ck("routing_flags_blog_over_commercial_and_tiebreak_position", bA["action_class"] == "ROUTE_FROM_BLOG_OR_FIX_INTENT" and "BLOG_TOP_OVER_COMMERCIAL" in bA["flags"] and bB["top_url"].endswith("/a/") and bB["action_class"] == "WATCH_LOW_VOLUME_OR_OTHER")

    ck("clean_internal_url_excludes_cdn_cgi_links", clean_internal_url("/cdn-cgi/l/email-protection#abcdef", "https://zprintpro.com/zh-hk/") == "" and clean_internal_url("/zh-hk/quote/?utm=1#top", "https://zprintpro.com/") == "https://zprintpro.com/zh-hk/quote/")
    pf_reg = parse_page_foundation("https://zprintpro.com/en/product/x/", '<html><head><link rel="canonical" href="https://zprintpro.com/en/product/x/"/><link rel="alternate" hrefLang="en-US" href="https://zprintpro.com/en/product/x/"/><link rel="alternate" hrefLang="en-GB" href="https://zprintpro.com/en/product/x/"/></head><body><main>x</main></body></html>', 200)
    ck("regional_hreflang_codes_count_as_self_lang_target", pf_reg["hreflang_has_self_lang_target"] is True and pf_reg["hreflang_has_self_url"] is True)

    ck("info_spec_intent_not_misrouted_to_pdp", query_intent_subtype("best paper for calendar printing") == "INFO_SPEC" and query_intent_subtype("paper bag print file requirements") == "INFO_SPEC" and query_intent_subtype("貼紙印刷") == "TRANSACTIONAL_OR_HEAD" and query_intent_subtype("餐牌製作") == "TRANSACTIONAL_OR_HEAD")

    ok = all(v for _, v in checks)
    for n, v in checks:
        print(f"[selftest] {'PASS' if v else 'FAIL'} {n}")
    print(json.dumps({"status": "PASS" if ok else "FAIL", "passed": sum(1 for _, v in checks if v), "total": len(checks)}))
    return 0 if ok else 1


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--top-n-per-locale", type=int, default=30)
    ap.add_argument("--out-dir", type=Path, default=ROOT / "docs/assets" / date.today().isoformat())
    ap.add_argument("--delay", type=float, default=0.12)
    ap.add_argument("--refresh-html", action="store_true")
    ap.add_argument("--refresh-links", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    if not args.run:
        return 2
    summary = run_live(args.out_dir, args.top_n_per_locale, args.refresh_html, args.refresh_links, args.delay)
    ls = summary["live_foundation_summary"]
    print(json.dumps({"live_pages_ok": ls["pages_http_200_analyzed"], "broken_unique_internal": len(ls["internal_broken_unique_urls"]), "redirect_unique_internal": len(ls["internal_redirecting_unique_urls"]), "meta_lang_issues": len(ls["meta_lang_issue_pages"]), "faq_mismatch_pages": len(ls["faq_schema_visible_mismatch_pages"]), "hl_non200_pages": len(ls["hreflang_pages_with_non200_target"]), "hl_no_return_pages": len(ls["hreflang_pages_with_missing_return_link"]), "fixed_crosscheck": summary["gsc_routing_summary"]["fixed_map_crosscheck"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
