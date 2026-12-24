#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts/inquiry-entry-audit.py — 真实主链路「落地页 → 询盘入口」只读审计器

审计主链路第 3→4 环（规格与预期管理 → WhatsApp／邮件／报价表单）的可观测事实：
  1. 页面 HTTP 状态、H1、<main> 内 WhatsApp (wa.me/api.whatsapp.com) 链接数与去重预填文本；
     - 解码 text 预填，检测非预期碎片截断（href 中出现 # fragment 把参数挡在 fragment 里）；
     - 检测代码级未渲染占位符（{PRODUCT} / ${...} / undefined / NaN / {{ }}）——注意区分客户填空标签【數量】；
     - 按 7 个询盘维度（产品/SKU、数量、尺寸规格、材质、交货地、交期期限、稿件状态）评估预填覆盖数；
     - 检测手机号是否统一为 +86 198 8085 1334（wa.me 数字 8619880851334）。
  2. mailto: 收件邮箱是否统一为 zprintpro@outlook.com（检测遗留/错配邮箱）及其预填字段。
  3. 页内报价/联系入口（/quote、/contact）存在性；外链 CTA 与内部询价链接分开计数。
  4. C109 专题页附加真值扫描：距官方会期 2026-12-29~12-31 剩余天数 vs 页面当前日期/生产天数表述。

纯只读 GET（UA 固定 ZP-TruthAudit/1.0），绝不点支付、绝不提交表单、绝不写 src。
用法:
  python scripts/inquiry-entry-audit.py --selftest
  python scripts/inquiry-entry-audit.py --run --out-dir docs/assets/2026-12-24

退出码: 0 = 审计完成（页面非 200 作为事实写入 JSON，不伪装成功） / 2 = 参数或脚本内部错误
"""
from __future__ import annotations

import argparse
import csv
import html as html_mod
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (compatible; ZP-TruthAudit/1.0)"}
EXPECTED_WA_PHONE = "8619880851334"
EXPECTED_EMAILS = {"zprintpro@outlook.com"}

UNRESOLVED_PATTERNS = [
    (r"\$\{[^}]+\}", "${...}"),
    (r"\{\{[^}]+\}\}", "{{...}}"),
    (r"\bundefined\b", "undefined"),
    (r"\bNaN\b", "NaN"),
    (r"\{(?:PRODUCT|PRODUCT_NAME|SKU|QTY|MOQ)[^}]*\}", "{PLACEHOLDER}"),
]

DIM_PATTERNS = {
    "product_or_sku": r"(?:產品|产品|品名|品類|品类|category|SKU|product|item name|品目|商品名)",
    "quantity": r"(?:數量|数量|起訂|qty|quantity|\bpcs?\b|\bpc\b|\bMOQ\b|枚数|部数|冊数|部数)",
    "size_spec": r"(?:尺寸|规格|規格|size|dimension|仕様|サイズ|\d+\s*[×x]\s*\d+|\bA[0-9]\b)",
    "material": r"(?:材質|材质|紙質|纸质|紙張|纸张|material|paper|stock|用紙|紙質|素材)",
    "delivery_location": r"(?:交貨地|交货|收貨|收货|送貨|送货|配送地|目的地|delivery\s*location|destination|ship\s*to|delivery\s*country|お届け先|配送先)",
    "deadline": r"(?:交期|期限|希望日|期望日期|希望日期|預期日期|交貨日期|交貨期|deadline|delivery\s*date|expected\s*date|by\s*when|target\s*date|納期|希望納期|いつまで)",
    "artwork_file": r"(?:檔案|档案|文件|稿件|稿狀態|artwork|file\s*status|print-ready|design\s*file|データ|原稿|入稿)",
}

# Technical button-label strings mistakenly passed as productName into WhatsApp prefill
TECH_LABEL_RE = re.compile(
    r"(?:WhatsApp\s+CTA|WhatsApp\s+Float|Site\s+Header\s+WhatsApp|Site\s+Footer\s+WhatsApp"
    r"|Mobile\s+Footer\s+WhatsApp|Category\s+Sidebar\s+WhatsApp|Hot\s+Products\s+WhatsApp)",
    re.I,
)

# Raw URL slug used as product name in localized template sentence (e.g. doujinshi-printing)
RAW_SLUG_PRODUCT_RES = [
    re.compile(r"inquire about\s+([a-z0-9]+(?:-[a-z0-9]+)+)", re.I),
    re.compile(r"諮詢([a-z0-9]+(?:-[a-z0-9]+)+)的"),
    re.compile(r"咨询([a-z0-9]+(?:-[a-z0-9]+)+)的"),
    re.compile(r"サイトより\s*([a-z0-9]+(?:-[a-z0-9]+)+)の"),
]


def decode_cfemail(cf_hex: str) -> str:
    s = re.sub(r"[^0-9a-fA-F]", "", cf_hex or "")
    if len(s) < 4 or len(s) % 2 != 0:
        return ""
    try:
        key = int(s[:2], 16)
        return "".join(chr(int(s[i:i + 2], 16) ^ key) for i in range(2, len(s), 2))
    except ValueError:
        return ""


def extract_email_entries(fragment_html: str) -> dict:
    raw_mailtos = [h for h in re.findall(r'href\s*=\s*["\']([^"\']+)["\']', fragment_html, re.I) if h.lower().startswith("mailto:")]
    cf_hrefs = re.findall(r"/cdn-cgi/l/email-protection#([0-9a-fA-F]+)", fragment_html, re.I)
    cf_attrs = re.findall(r'data-cfemail\s*=\s*["\']([0-9a-fA-F]+)["\']', fragment_html, re.I)
    mailto_parsed = [parse_mailto(h) for h in raw_mailtos]
    cf_emails = [e for e in (decode_cfemail(x) for x in cf_hrefs + cf_attrs) if e and "@" in e]
    all_emails = sorted({e.lower() for m in mailto_parsed for e in m["emails"]} | {e.lower() for e in cf_emails})
    bad = [e for e in all_emails if e not in EXPECTED_EMAILS and not e.endswith((".png", ".jpg"))]
    return {
        "mailto_raw_count": len(raw_mailtos),
        "cf_email_protection_count": len(cf_hrefs) + len(cf_attrs),
        "distinct_decoded_emails": all_emails,
        "email_entry_count": len(all_emails) + sum(1 for m in mailto_parsed if not m["emails"]),
        "bad_email_count": sum(1 for m in mailto_parsed if not m["email_ok"]) + sum(1 for e in cf_emails if e.lower() not in EXPECTED_EMAILS),
        "unexpected_emails": bad,
    }


def prefill_quality_flags(text: str) -> tuple[bool, str]:
    label_leak = bool(TECH_LABEL_RE.search(text))
    raw_slug = ""
    for pat in RAW_SLUG_PRODUCT_RES:
        m = pat.search(text)
        if m:
            raw_slug = m.group(1)
            break
    return label_leak, raw_slug


def decode_href(href: str) -> str:
    return html_mod.unescape(href).strip()


def parse_wa_link(href: str) -> dict:
    raw = decode_href(href)
    split = urllib.parse.urlsplit(raw)
    host = (split.hostname or "").lower()
    path_digits = re.sub(r"\D", "", split.path or "")
    qs = urllib.parse.parse_qs(split.query)
    text_vals = qs.get("text", [])
    text = text_vals[0] if text_vals else ""
    frag_text = ""
    if "#" in raw:
        frag = split.fragment or ""
        # Detect query-like params (text=... or &...) trapped after '#'
        fqs = urllib.parse.parse_qs(frag.lstrip("?#"))
        if fqs.get("text"):
            frag_text = fqs["text"][0]
    phone = path_digits if host in ("wa.me", "api.whatsapp.com") else ""
    if host == "api.whatsapp.com" and qs.get("phone"):
        phone = re.sub(r"\D", "", qs["phone"][0])

    placeholders = sorted({label for pat, label in UNRESOLVED_PATTERNS if re.search(pat, text)})
    dims = {k: bool(re.search(p, text, re.I)) for k, p in DIM_PATTERNS.items()}
    label_leak, raw_slug = prefill_quality_flags(text)
    return {
        "href_host": host,
        "phone_digits": phone,
        "phone_ok": (phone == EXPECTED_WA_PHONE),
        "has_text_param": bool(text_vals),
        "text_length": len(text),
        "prefill_text": text,
        "component_label_leak": label_leak,
        "raw_slug_product": raw_slug,
        "fragment_present": bool(split.fragment),
        "fragment_contains_text_param": bool(frag_text),
        "fragment_text_sample": frag_text[:160] if frag_text else "",
        "unresolved_code_placeholders": placeholders,
        "dimension_flags": dims,
        "dimensions_covered": sum(1 for v in dims.values() if v),
        "has_newline_structure": "\n" in text,
    }


def parse_mailto(href: str) -> dict:
    raw = decode_href(href)
    rest = raw[len("mailto:"):]
    addr_part, _, query = rest.partition("?")
    emails = [e.strip().lower() for e in addr_part.split(",") if e.strip()]
    qs = urllib.parse.parse_qs(query)
    subject = qs.get("subject", [""])[0]
    body = qs.get("body", [""])[0]
    combined = (subject + "\n" + body).strip()
    dims = {k: bool(re.search(p, combined, re.I)) for k, p in DIM_PATTERNS.items()}
    return {
        "emails": emails,
        "email_ok": bool(emails) and all(e in EXPECTED_EMAILS for e in emails),
        "subject": subject,
        "body": body,
        "dimensions_covered": sum(1 for v in dims.values() if v),
    }


def analyze_html(page_url: str, html: str, status: int) -> dict:
    main_m = re.search(r"<main\b[^>]*>([\s\S]*?)</main>", html, re.I)
    main_html = main_m.group(1) if main_m else html
    h1s = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<h1\b[^>]*>([\s\S]*?)</h1>", html, re.I)]
    title_m = re.search(r"<title>([\s\S]*?)</title>", html, re.I)
    all_hrefs = [decode_href(x) for x in re.findall(r'href\s*=\s*["\']([^"\']+)["\']', main_html, re.I)]
    wa_hrefs = [h for h in all_hrefs if "wa.me/" in h or "api.whatsapp.com" in h]
    wa_parsed = [parse_wa_link(h) for h in wa_hrefs]
    distinct_texts = sorted({w["prefill_text"] for w in wa_parsed if w["prefill_text"]})
    richest_wa = max(wa_parsed, key=lambda w: w["dimensions_covered"] * 1000 + w["text_length"], default=None)
    first_wa = wa_parsed[0] if wa_parsed else None

    tel_hrefs = [h for h in all_hrefs if h.startswith("tel:")]
    tel_digits = [re.sub(r"\D", "", h) for h in tel_hrefs]
    tel_bad = [d for d in tel_digits if not d.endswith(EXPECTED_WA_PHONE)]

    mailtos = [parse_mailto(h) for h in all_hrefs if h.lower().startswith("mailto:")]
    email_main = extract_email_entries(main_html)
    email_full = extract_email_entries(html)
    quote_links = sorted({h for h in all_hrefs if re.search(r"https?://zprintpro\.com/[^\"]*(?:/quote|/contact)|^/(?:[a-z]{2}(?:-[a-z]{2})?/)?(?:quote|contact)", h, re.I)})

    # Deduplicate WA metrics by distinct prefill text for coverage distribution
    dedup_wa_by_text = {}
    for w in wa_parsed:
        t = w["prefill_text"]
        if t and t not in dedup_wa_by_text:
            dedup_wa_by_text[t] = w
    dedup_wa = list(dedup_wa_by_text.values())
    dims_coverage_dist = sorted({w["dimensions_covered"] for w in dedup_wa})
    leak_texts = sorted({w["prefill_text"] for w in dedup_wa if w["component_label_leak"]})
    raw_slug_texts = sorted({w["prefill_text"] for w in dedup_wa if w["raw_slug_product"]})
    full_wa_hrefs = [decode_href(x) for x in re.findall(r'href\s*=\s*["\']([^"\']+)["\']', html, re.I) if "wa.me/" in x or "api.whatsapp.com" in x]
    full_wa_parsed = [parse_wa_link(h) for h in full_wa_hrefs]
    full_leak_texts = sorted({w["prefill_text"] for w in full_wa_parsed if w["component_label_leak"]})

    # Also scan visible main text for non-whitelisted mailto/email-looking addresses
    visible_text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", main_html))
    visible_emails = sorted(set(e.lower() for e in re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", visible_text)))
    unexpected_visible_emails = [e for e in visible_emails if e not in EXPECTED_EMAILS and not e.endswith(".png") and not e.endswith(".jpg")]

    return {
        "url": page_url,
        "http_status": status,
        "h1_count": len(h1s),
        "h1": h1s[0] if h1s else "",
        "title": html_mod.unescape(title_m.group(1)).strip() if title_m else "",
        "wa_links_in_main": len(wa_hrefs),
        "wa_distinct_prefills": len(dedup_wa),
        "wa_first_prefill": first_wa["prefill_text"] if first_wa else "",
        "wa_first_dimensions_covered": first_wa["dimensions_covered"] if first_wa else 0,
        "wa_richest_dimensions_covered": richest_wa["dimensions_covered"] if richest_wa else 0,
        "wa_dimension_coverage_values_distinct": dims_coverage_dist,
        "wa_phone_numbers_seen": sorted({w["phone_digits"] for w in wa_parsed}),
        "wa_phone_all_whitelist": all(w["phone_ok"] for w in wa_parsed) if wa_parsed else None,
        "wa_links_with_unresolved_code_placeholders": sum(1 for w in wa_parsed if w["unresolved_code_placeholders"]),
        "wa_placeholder_samples": [w["unresolved_code_placeholders"] for w in wa_parsed if w["unresolved_code_placeholders"]][:3],
        "wa_links_with_fragment": sum(1 for w in wa_parsed if w["fragment_present"]),
        "wa_links_with_fragment_text_param": sum(1 for w in wa_parsed if w["fragment_contains_text_param"]),
        "wa_fragment_sample_hrefs": [w for w in wa_parsed if w["fragment_present"]][:2] and [x["prefill_text"] for x in wa_parsed if x["fragment_present"]][:2],
        "distinct_wa_prefill_samples": [
            {"text": w["prefill_text"][:300], "dims": w["dimensions_covered"], "dim_flags": w["dimension_flags"]}
            for w in sorted(dedup_wa, key=lambda x: -x["dimensions_covered"])[:4]
        ],
        "wa_component_label_leak_count": sum(1 for w in wa_parsed if w["component_label_leak"]),
        "wa_component_label_leak_texts": [t[:220] for t in leak_texts[:6]],
        "wa_links_full_page": len(full_wa_hrefs),
        "wa_full_page_label_leak_count": sum(1 for w in full_wa_parsed if w["component_label_leak"]),
        "wa_full_page_label_leak_texts": [t[:220] for t in full_leak_texts],
        "wa_full_page_phone_all_whitelist": all(w["phone_ok"] for w in full_wa_parsed) if full_wa_parsed else None,
        "wa_raw_slug_prefill_count_distinct": len(raw_slug_texts),
        "wa_raw_slug_prefill_samples": [t[:200] for t in raw_slug_texts[:4]],
        "tel_links_in_main": len(tel_hrefs),
        "tel_non_whitelist_count": len(tel_bad),
        "mailto_count_in_main": len(mailtos),
        "email_main": email_main,
        "email_full_page": email_full,
        "mailto_bad_email_count": email_full["bad_email_count"],
        "visible_unexpected_emails": unexpected_visible_emails[:5],
        "has_quote_form_mount_marker": ("quote-form" in html or "ContactFormWrapper" in html or "Loading form…" in html or 'name="quantity"' in main_html),
        "internal_quote_or_contact_links": len(quote_links),
        "internal_quote_link_samples": quote_links[:4],
        "is_pdp": "/product/" in page_url,
        "visible_main_chars_no_space": len(re.sub(r"\s+", "", visible_text)),
    }


def fetch(url: str, timeout: int = 25) -> tuple[int, str]:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return int(resp.status), resp.read().decode("utf-8", errors="replace")


def fetch_cached(url: str, cache_dir: Path | None, refresh: bool, timeout: int = 25) -> tuple[int, str, bool]:
    import hashlib
    key = hashlib.sha256(url.encode("utf-8")).hexdigest()[:20] + ".html"
    meta_path = cache_dir / (key + ".meta.json") if cache_dir else None
    html_path = cache_dir / key if cache_dir else None
    if cache_dir and not refresh and html_path.exists() and meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        return int(meta["status"]), html_path.read_text(encoding="utf-8"), True
    status, body = fetch(url, timeout=timeout)
    if cache_dir:
        cache_dir.mkdir(parents=True, exist_ok=True)
        html_path.write_text(body, encoding="utf-8")
        meta_path.write_text(json.dumps({"url": url, "status": status, "fetched_at": time.strftime("%Y-%m-%d %H:%M:%S")}), encoding="utf-8")
    return status, body, False


def evaluate_form_contract(frontend_tsx: str, backend_route_ts: str, schema_marker: str = "QuoteRequestSchema = z.object(") -> dict:
    """Pure static check: compare frontend JSON.stringify payload keys with zod object required keys."""
    m_body = re.search(r"JSON\.stringify\(\s*\{([\s\S]*?)\}\s*\)", frontend_tsx)
    payload_keys: list[str] = []
    if m_body:
        # top-level keys before ':' (handles shorthand `name` too)
        body_txt = re.sub(r"//[^\n]*", "", m_body.group(1))
        for part in body_txt.split(","):
            part = part.strip()
            if not part:
                continue
            if ":" in part:
                payload_keys.append(part.split(":")[0].strip().strip("\"'"))
            else:
                payload_keys.append(part.split("(")[0].strip().strip("\"'"))

    req_fields: dict[str, bool] = {}
    idx = backend_route_ts.find(schema_marker)
    if idx >= 0:
        open_p = backend_route_ts.find("(", idx)
        depth = 0
        end_p = -1
        for i in range(open_p, len(backend_route_ts)):
            if backend_route_ts[i] == "(":
                depth += 1
            elif backend_route_ts[i] == ")":
                depth -= 1
                if depth == 0:
                    end_p = i
                    break
        block = backend_route_ts[open_p + 1:end_p]
        block = re.sub(r"//[^\n]*", "", block)
        block = re.sub(r"z\.object\(\{.*?\}\)", "z.object({})", block, flags=re.S)
        for line in block.splitlines():
            s = line.strip().rstrip(",")
            m = re.match(r"^(\w+)\s*:\s*z\.", s)
            if m:
                req_fields[m.group(1)] = (".optional()" not in s and ".default(" not in s)
    required = sorted(k for k, r in req_fields.items() if r)
    missing = [k for k in required if k not in payload_keys]
    unknown = [k for k in payload_keys if k not in req_fields]
    company_input_present = bool(re.search(r'name\s*=\s*["\']company["\']', frontend_tsx))
    company_in_payload = "company" in payload_keys or "customerCompany" in payload_keys
    backend_sends_email = ("api.resend.com" in backend_route_ts) or ("quote-notify" in backend_route_ts)
    mismatch = bool(required) and bool(missing)
    return {
        "backend_required_fields": required,
        "frontend_payload_keys": payload_keys,
        "missing_required_keys_in_frontend": missing,
        "frontend_keys_unknown_to_schema": unknown,
        "company_input_dropped_from_payload": bool(company_input_present and not company_in_payload),
        "backend_route_triggers_email_notification": backend_sends_email,
        "static_schema_contract_status": "MISMATCH_GUARANTEED_400" if mismatch else ("PASS_SCHEMA_KEYS" if req_fields else "SCHEMA_NOT_PARSED"),
    }


def extract_object_literal_keys(src: str, pattern: str) -> list[str]:
    m = re.search(pattern, src)
    if not m:
        return []
    op = src.find("{", m.end() - 1)
    if op < 0:
        return []
    d = 0
    end = -1
    for i in range(op, len(src)):
        if src[i] == "{":
            d += 1
        elif src[i] == "}":
            d -= 1
            if d == 0:
                end = i
                break
    if end < 0:
        return []
    block = re.sub(r"//[^\n]*", "", src[op + 1:end])
    keys = []
    pd = 0
    cur = []
    for ch in block:
        if ch in "({[":
            pd += 1
        elif ch in ")}]":
            pd = max(0, pd - 1)
        if ch == "," and pd == 0:
            keys.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    keys.append("".join(cur))
    out = []
    for k in keys:
        ks = k.strip()
        if not ks:
            continue
        km = re.match(r"^(\w+)\s*:", ks)
        out.append(km.group(1) if km else ks.split()[0].strip("'\""))
    return out


def evaluate_rush_form_channels(rush_form_tsx: str, quote_form_tsx: str, notify_route_ts: str) -> dict:
    """Verify RushCtaForm now uses the proven QuoteForm Supabase quotes + /api/quote-notify/ channels."""
    calls_broken_api_quote = bool(re.search(r"fetch\s*\(\s*['\"]\/api\/quote\/?['\"]", rush_form_tsx))
    uses_supabase_quotes = bool(re.search(r"\.from\s*\(\s*['\"]quotes['\"]\s*\)\s*\.insert", rush_form_tsx))
    rush_insert_keys = extract_object_literal_keys(rush_form_tsx, r"\.from\s*\(\s*['\"]quotes['\"]\s*\)\s*\.insert\s*\(")
    qf_insert_keys = extract_object_literal_keys(quote_form_tsx, r"\.from\s*\(\s*['\"]quotes['\"]\s*\)\s*\.insert\s*\(")
    unknown_insert_cols = [k for k in rush_insert_keys if qf_insert_keys and k not in qf_insert_keys]

    notify_idx = rush_form_tsx.find("/api/quote-notify/")
    notify_keys = []
    if notify_idx >= 0:
        seg = rush_form_tsx[notify_idx:notify_idx + 1800]
        notify_keys = extract_object_literal_keys(seg, r"JSON\.stringify\s*\(")

    m_destruct = re.search(r"const\s*\{([^}]+)\}\s*=\s*body", notify_route_ts)
    allowed_notify_keys = []
    if m_destruct:
        allowed_notify_keys = [x.strip() for x in m_destruct.group(1).split(",") if x.strip()]
    unknown_notify = [k for k in notify_keys if allowed_notify_keys and k not in allowed_notify_keys]
    has_phone_email = ("phone" in notify_keys and "email" in notify_keys) if notify_keys else False

    company_in_formdata = 'fd.get("company")' in rush_form_tsx or "fd.get('company')" in rush_form_tsx
    uses_wa_sheet_fallback = "generateQuoteSheetLink" in rush_form_tsx

    ok = (
        not calls_broken_api_quote
        and uses_supabase_quotes
        and len(rush_insert_keys) > 0
        and not unknown_insert_cols
        and not unknown_notify
        and has_phone_email
        and company_in_formdata
        and uses_wa_sheet_fallback
    )
    return {
        "static_schema_contract_status": "PASS_PROVEN_SUPABASE_AND_NOTIFY_CHANNELS" if ok else "CONTRACT_CHECK_FAIL",
        "calls_broken_api_quote_endpoint": calls_broken_api_quote,
        "uses_supabase_quotes_insert": uses_supabase_quotes,
        "rush_supabase_insert_keys": rush_insert_keys,
        "quote_form_reference_insert_keys": qf_insert_keys,
        "unknown_supabase_columns_vs_quoteform": unknown_insert_cols,
        "notify_payload_keys": notify_keys,
        "unknown_notify_keys_vs_route_destructure": unknown_notify,
        "company_field_included_in_formdata": company_in_formdata,
        "wa_quote_sheet_fallback_present": uses_wa_sheet_fallback,
    }


def audit_static_source_contracts() -> dict:
    rush_form_path = ROOT / "src/components/services/RushCtaForm.tsx"
    route_path = ROOT / "src/app/api/quote/route.ts"
    qf_path = ROOT / "src/components/quote/QuoteForm.tsx"
    notify_path = ROOT / "src/app/api/quote-notify/route.ts"
    form_contract = evaluate_rush_form_channels(
        rush_form_path.read_text(encoding="utf-8"),
        qf_path.read_text(encoding="utf-8"),
        notify_path.read_text(encoding="utf-8"),
    )

    comp_results = []
    for p in sorted((ROOT / "src/components/services").glob("Rush*.tsx")):
        src = p.read_text(encoding="utf-8")
        sig_m = re.search(r"\(\s*\{\s*locale\s*\}\s*:\s*[^)]+\)", src)
        accepts_prop = bool(sig_m)
        sig_removed = (src[:sig_m.start()] + src[sig_m.end():]) if sig_m else src
        sig_removed = re.sub(r"data-locale\s*=\s*['\"][^'\"]*['\"]", "", sig_removed)
        locale_uses = len(re.findall(r"\blocale\b", sig_removed))
        comp_results.append({
            "file": p.name,
            "accepts_locale_prop": accepts_prop,
            "locale_refs_after_signature": locale_uses,
            "hardcoded_data_locale_zh_hk_count": src.count('data-locale="zh-hk"'),
            "uses_global_rush_whatsapp_hardcoded": "RUSH.whatsapp" in src,
        })

    rd = (ROOT / "src/components/services/rush-data.ts").read_text(encoding="utf-8")
    m_wa = re.search(r'whatsapp:\s*"([^"]+)"', rd)
    rush_wa_url = decode_href(m_wa.group(1)) if m_wa else ""
    rush_wa_text = urllib.parse.parse_qs(urllib.parse.urlsplit(rush_wa_url).query).get("text", [""])[0] if rush_wa_url else ""
    page_tsx = (ROOT / "src/app/[locale]/services/rush-printing-delivery/page.tsx").read_text(encoding="utf-8")
    bottom_block_hardcoded_zh = "最後更新：</strong>2026" in page_tsx and 'href="/zh-hk/category/posters/"' in page_tsx

    return {
        "rush_form_submission_check": form_contract,
        "rush_components_locale_audit": comp_results,
        "rush_components_ignoring_locale": [c["file"] for c in comp_results if c["accepts_locale_prop"] and c["locale_refs_after_signature"] == 0],
        "rush_hardcoded_whatsapp_prefill_text": rush_wa_text,
        "rush_hardcoded_whatsapp_prefill_missing_zi_consult": ("我想詢" in rush_wa_text and "諮詢" not in rush_wa_text),
        "rush_page_bottom_related_links_hardcoded_zh_hk": bottom_block_hardcoded_zh,
        "note": "Static source audit only; no POST requests were sent to production APIs. Form check now verifies RushCtaForm uses Supabase quotes columns subset of QuoteForm + /api/quote-notify/ contract.",
    }


def build_default_urls() -> list[str]:
    csv_path = ROOT / "docs/assets/2026-12-24/gsc-page-28d.csv"
    top: dict[str, list[tuple]] = {"zh-hk": [], "en": [], "ja": []}
    with open(csv_path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            u = r.get("热门查询", "")
            if not u.startswith("https://zprintpro.com/") or u.rstrip("/") in ("https://zprintpro.com/zh-hk", "https://zprintpro.com/en", "https://zprintpro.com/ja"):
                continue
            loc = "zh-hk" if "/zh-hk/" in u else ("en" if "/en/" in u else ("ja" if "/ja/" in u else None))
            if loc:
                top[loc].append((int(float(r.get("点击次数", 0) or 0)), int(float(r.get("展示", 0) or 0)), u))
    urls: list[str] = []
    for loc in ("zh-hk", "en", "ja"):
        for _c, _i, u in sorted(top[loc], key=lambda x: (-x[0], -x[1]))[:10]:
            if u not in urls:
                urls.append(u)
    extra = [
        "https://zprintpro.com/zh-hk/product/food-boxes/",
        "https://zprintpro.com/zh-hk/product/removable-stickers/",
        "https://zprintpro.com/zh-hk/product/waterproof-stickers/",
        "https://zprintpro.com/zh-hk/product/custom-calendars/",
        "https://zprintpro.com/zh-hk/product/certificates/",
        "https://zprintpro.com/zh-hk/comiket-c109/",
        "https://zprintpro.com/en/product/catalog-printing/",
        "https://zprintpro.com/en/product/certificates/",
        "https://zprintpro.com/en/product/custom-calendars/",
        "https://zprintpro.com/en/services/rush-printing-delivery/",
        "https://zprintpro.com/ja/product/certificates/",
        "https://zprintpro.com/ja/product/removable-stickers/",
        "https://zprintpro.com/ja/services/rush-printing-delivery/",
    ]
    for u in extra:
        if u not in urls:
            urls.append(u)
    return urls


def scan_c109_truth(url: str, html: str) -> dict:
    m = re.search(r"<main\b[^>]*>([\s\S]*?)</main>", html, re.I)
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1) if m else html))
    dates = sorted(set(re.findall(r"(?:2026\s*年\s*12\s*月\s*\d{1,2}\s*日|12\s*月\s*\d{1,2}\s*日|12/\d{1,2}|Dec(?:ember)?\.?\s*\d{1,2}|\d{1,2}\s*Dec(?:ember)?)", text, re.I)))
    day_phrases = []
    for m2 in re.finditer(r".{0,35}(?:\d+\s*[-–~〜]\s*\d+\s*(?:個)?(?:工作天|営業日|天|日)|\d+\s*(?:business\s*days?|working\s*days?|工作日|個工作天|営業日)).{0,35}", text, re.I):
        day_phrases.append(m2.group(0).strip())
    days_until_open = (date(2026, 12, 29) - date.today()).days
    mentions_official_29 = any(k in text for k in ("12月29", "12 月 29", "12/29", "Dec 29", "December 29", "29 Dec"))
    return {
        "url": url,
        "days_until_2026_12_29_from_run_date": days_until_open,
        "date_tokens_sample": dates[:20],
        "mentions_official_dec_29": mentions_official_29,
        "production_leadtime_phrases_sample": list(dict.fromkeys(day_phrases))[:15],
        "delivery_or_cutoff_context_samples": [
            s.strip() for s in re.findall(r"[^。\n]{0,50}(?:截[單止]|締[切め]|截止|deadline|last\s*day|最終締|お急ぎ|急行)[^。\n]{0,60}", text, re.I)
        ][:12],
    }


def selftest() -> int:
    checks = []
    def ck(n, cond):
        checks.append((n, bool(cond)))

    # 1. Basic prefill with 7 dims encoded & HTML entity decoding
    p1 = parse_wa_link("https://wa.me/8619880851334?text=" + urllib.parse.quote("產品: 盒\n數量: 500\n尺寸: A4\n材質: 250g紙\n交貨地: 香港\n交期: 12/30\n檔案: ready"))
    ck("seven_dimensions_detected", p1["dimensions_covered"] == 7 and p1["phone_ok"] is True and p1["unresolved_code_placeholders"] == [])
    # 2. Short prefill has 0 dims
    p2 = parse_wa_link("https://wa.me/8619880851334?text=" + urllib.parse.quote("我想諮詢即日印刷"))
    ck("short_generic_prefill_low_dims", p2["dimensions_covered"] == 0 and p2["text_length"] == 8)
    # 3. HTML entity href decoding (&amp; and &#x27;)
    p3 = parse_wa_link("https://wa.me/8619880851334?text=Hi%2C%20I&#x27;d%20like%20a%20quote&amp;foo=1")
    ck("html_entity_amp_decoded_before_query_parse", p3["prefill_text"] == "Hi, I'd like a quote" and p3["fragment_present"] is False)
    # 4. # fragment trap detection
    p4 = parse_wa_link("https://wa.me/8619880851334?text=Hi%20there#src=cta&amp;text=TRAPPED")
    ck("fragment_text_param_trap_detected", p4["fragment_present"] is True and p4["fragment_contains_text_param"] is True)
    # 5. Unresolved code placeholder detection vs intentional 【fill-in】 label
    p5 = parse_wa_link("https://wa.me/8619880851334?text=" + urllib.parse.quote("產品: {PRODUCT_NAME} 數量: 【請填數量】"))
    ck("code_placeholder_detected_and_fill_label_not_flagged", "undefined" not in p5["unresolved_code_placeholders"] and p5["unresolved_code_placeholders"] == ["{PLACEHOLDER}"])
    p5b = parse_wa_link("https://wa.me/8619880851334?text=" + urllib.parse.quote("產品: 【請填產品名】 數量: 【數量】"))
    ck("customer_fill_brackets_not_false_flagged", p5b["unresolved_code_placeholders"] == [] and p5b["dimensions_covered"] >= 2)
    # 6. Non-whitelist WA phone flagged
    p6 = parse_wa_link("https://wa.me/85212345678?text=hi")
    ck("non_whitelist_wa_phone_flagged", p6["phone_ok"] is False)
    # 7. mailto ok / bad email detection
    m_ok = parse_mailto("mailto:zprintpro@outlook.com?subject=Quote&body=" + urllib.parse.quote("Quantity: 100\nSize: A4"))
    m_bad = parse_mailto("mailto:old-sales@example.com?subject=Quote")
    ck("mailto_email_whitelist_and_dims", m_ok["email_ok"] is True and m_ok["dimensions_covered"] == 2 and m_bad["email_ok"] is False)
    # 8. analyze_html integration: dedupe same prefill, count tel bad, exclude footer emails outside main
    fixture = """<html><head><title>T</title></head><body><main>
    <h1>Food Box</h1>
    <a href="https://wa.me/8619880851334?text=hi">wa1</a>
    <a href="https://wa.me/8619880851334?text=hi">wa2</a>
    <a href="tel:+85299999999">tel</a>
    <a href="mailto:zprintpro@outlook.com">mail</a>
    <a href="/zh-hk/quote/">quote</a>
    </main><footer>other@legacy.com</footer></body></html>"""
    r = analyze_html("https://zprintpro.com/zh-hk/product/food-boxes/", fixture, 200)
    ck("analyze_html_dedup_and_main_scope", r["wa_links_in_main"] == 2 and r["wa_distinct_prefills"] == 1 and r["tel_non_whitelist_count"] == 1 and r["mailto_bad_email_count"] == 0 and r["visible_unexpected_emails"] == [])

    # 9. CF email obfuscation decoding (zprintpro@outlook.com with key 0x13)
    cf_hex = "136963617a7d6763617c537c66677f7c7c783d707c7e"
    ck("cfemail_decodes_to_official_email", decode_cfemail(cf_hex) == "zprintpro@outlook.com")
    # 10. Expected date + Category dimension patterns (standard PDP prefill shape)
    p10 = parse_wa_link("https://wa.me/8619880851334?text=" + urllib.parse.quote("Hi, I'd like to inquire about A2 Poster Printing.\nQuantity: 10 pc\nCategory: Posters\nSKU: PO-001\nDelivery location: to be confirmed\nExpected date: to be confirmed\nArtwork status: to be confirmed"))
    ck("pdp_category_expected_date_dimensions", p10["dimension_flags"]["product_or_sku"] and p10["dimension_flags"]["deadline"] and p10["dimensions_covered"] == 6)
    # 11. Component technical label leak detection
    p11 = parse_wa_link("https://wa.me/8619880851334?text=" + urllib.parse.quote("你好，我想諮詢Site Header WhatsApp CTA的報價。\n來源：header-top"))
    ck("component_label_leak_flagged", p11["component_label_leak"] is True and p11["raw_slug_product"] == "")
    # 12. Raw hyphenated slug as product name detection (localized sentence)
    p12 = parse_wa_link("https://wa.me/8619880851334?text=" + urllib.parse.quote("お世話になっております。ZprintPro サイトよりdoujinshi-printingのお見積もりをお願いいたします。"))
    ck("raw_slug_product_detected", p12["raw_slug_product"] == "doujinshi-printing" and p12["component_label_leak"] is False)
    # 13. analyze_html email extraction via cf_email_protection inside main
    r13 = analyze_html("https://zprintpro.com/zh-hk/contact/", f'<main><a href="/cdn-cgi/l/email-protection#{cf_hex}">mail</a></main>', 200)
    ck("analyze_html_counts_cfemail_entry_in_main", r13["email_main"]["email_entry_count"] == 1 and r13["email_main"]["distinct_decoded_emails"] == ["zprintpro@outlook.com"] and r13["mailto_bad_email_count"] == 0)
    # 14. Form schema contract checker: mismatch vs matched fixtures
    fe_bad = 'fetch("/api/quote", { body: JSON.stringify({ name, email, phone, product, qty: String(x) }) })'
    be = """const QuoteRequestSchema = z.object({
  productSlug: z.string().min(1),
  quantity: z.number(),
  finishes: z.array(z.string()).default([]),
  customerName: z.string().min(1),
  phone: z.string().optional(),
});"""
    ev_bad = evaluate_form_contract(fe_bad, be)
    ev_ok = evaluate_form_contract('body: JSON.stringify({ productSlug: "rush", quantity: 10, customerName: name })', be)
    ck("form_contract_checker_detects_mismatch_and_pass", ev_bad["static_schema_contract_status"] == "MISMATCH_GUARANTEED_400" and ev_bad["missing_required_keys_in_frontend"] == ["customerName", "productSlug", "quantity"] and ev_ok["static_schema_contract_status"] == "PASS_SCHEMA_KEYS")

    # 16. Repaired rush form channel evaluator detects pass vs legacy broken pattern
    qf_ref = "const r = await supabase.from('quotes').insert({ customer_name: a, customer_email: b, quantity: 1 });"
    nt_ref = "const { ref, name, phone, email, product } = body; if (!phone || !email) {}"
    fe_new = """const { supabase } = await import("@/lib/supabase");
      await supabase.from("quotes").insert({ customer_name: name, customer_email: email, quantity: 2 });
      await fetch("/api/quote-notify/", { method: "POST", body: JSON.stringify({ name, phone, email }) });
      generateQuoteSheetLink(loc, sheet);
      const company = String(fd.get("company") || "");"""
    ev_new = evaluate_rush_form_channels(fe_new, qf_ref, nt_ref)
    ev_old = evaluate_rush_form_channels('await fetch("/api/quote", { body: JSON.stringify({ name }) })', qf_ref, nt_ref)
    ck("repaired_rush_channel_evaluator_pass_and_catches_broken", ev_new["static_schema_contract_status"] == "PASS_PROVEN_SUPABASE_AND_NOTIFY_CHANNELS" and ev_old["static_schema_contract_status"] == "CONTRACT_CHECK_FAIL")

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
    ap.add_argument("--out-dir", type=Path, default=ROOT / "docs/assets" / date.today().isoformat())
    ap.add_argument("--cache-dir", type=Path, default=ROOT / ".hermes/tmp/inquiry-html-cache")
    ap.add_argument("--refresh", action="store_true", help="Bypass HTML cache and refetch live pages (also refresh cache)")
    ap.add_argument("--no-cache", action="store_true", help="Neither read nor write HTML cache")
    ap.add_argument("--delay", type=float, default=0.3)
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    if not args.run:
        return 2

    cache_dir = None if args.no_cache else args.cache_dir
    urls = build_default_urls()
    results = []
    c109_scans = []
    cache_hits = 0
    fetched_at_map = {}
    for i, u in enumerate(urls, 1):
        from_cache = False
        try:
            status, html, from_cache = fetch_cached(u, cache_dir, args.refresh)
            cache_hits += 1 if from_cache else 0
            if cache_dir:
                import hashlib
                mp = cache_dir / (hashlib.sha256(u.encode("utf-8")).hexdigest()[:20] + ".html.meta.json")
                if mp.exists():
                    fetched_at_map[u] = json.loads(mp.read_text(encoding="utf-8")).get("fetched_at", "")
            row = analyze_html(u, html, status)
            row["html_fetched_at_local"] = fetched_at_map.get(u, "")
            row["from_local_cache"] = from_cache
            if "/comiket-c109/" in u:
                c109_scans.append(scan_c109_truth(u, html))
            results.append(row)
            print(f"[{i}/{len(urls)}] {status}{'(cache)' if from_cache else ''} WA={row['wa_links_in_main']}(dims {row['wa_first_dimensions_covered']}/{row['wa_richest_dimensions_covered']}) emailMain={row['email_main']['email_entry_count']} labelLeak={row['wa_component_label_leak_count']} {u}")
        except Exception as e:
            results.append({"url": u, "http_status": None, "error": f"{type(e).__name__}: {e}"})
            print(f"[{i}/{len(urls)}] FETCH_ERROR {u} {e}")
        if not from_cache:
            time.sleep(args.delay)

    ok_pages = [r for r in results if r.get("http_status") == 200]
    pdp_pages = [r for r in ok_pages if r["is_pdp"]]
    non200 = [{"url": r["url"], "status": r.get("http_status"), "error": r.get("error")} for r in results if r.get("http_status") != 200]
    summary = {
        "generated_at_local": time.strftime("%Y-%m-%d %H:%M:%S %z"),
        "scope_note": "Read-only SSR HTML of <main> on top clicked GSC pages (page CSV) + G2 priority URLs; WhatsApp prefill in href is static SSR snapshot (JS click handlers not executed). CTA counts != qualified inquiries.",
        "sample_total": len(results),
        "http_200_count": len(ok_pages),
        "non_200_pages": non200,
        "zero_wa_in_main_count": sum(1 for r in ok_pages if r["wa_links_in_main"] == 0),
        "zero_wa_urls": [r["url"] for r in ok_pages if r["wa_links_in_main"] == 0],
        "mailto_present_pages": sum(1 for r in ok_pages if r["mailto_count_in_main"] > 0),
        "internal_quote_contact_link_present_pages": sum(1 for r in ok_pages if r["internal_quote_or_contact_links"] > 0),
        "pdp_count": len(pdp_pages),
        "pdp_with_zero_wa": [r["url"] for r in pdp_pages if r["wa_links_in_main"] == 0],
        "wa_wrong_phone_pages": [r["url"] for r in ok_pages if r["wa_phone_all_whitelist"] is False],
        "tel_wrong_number_pages": [r["url"] for r in ok_pages if r["tel_non_whitelist_count"] > 0],
        "mailto_wrong_email_pages": [r["url"] for r in ok_pages if r["mailto_bad_email_count"] > 0],
        "visible_unexpected_email_pages": [{"url": r["url"], "emails": r["visible_unexpected_emails"]} for r in ok_pages if r["visible_unexpected_emails"]],
        "unresolved_code_placeholder_pages": [{"url": r["url"], "samples": r["wa_placeholder_samples"]} for r in ok_pages if r["wa_links_in_main"] and r["wa_links_with_unresolved_code_placeholders"] > 0],
        "fragment_href_pages": [{"url": r["url"], "count": r["wa_links_with_fragment"], "with_text_in_fragment": r["wa_links_with_fragment_text_param"]} for r in ok_pages if r.get("wa_links_with_fragment", 0) > 0],
        "avg_first_wa_dims_on_pdp": round(sum(r["wa_first_dimensions_covered"] for r in pdp_pages) / len(pdp_pages), 3) if pdp_pages else None,
        "avg_richest_wa_dims_on_pdp": round(sum(r["wa_richest_dimensions_covered"] for r in pdp_pages) / len(pdp_pages), 3) if pdp_pages else None,
        "low_first_prefill_pdp_urls_dims_le_2": [r["url"] for r in pdp_pages if r["wa_first_dimensions_covered"] <= 2],
        "low_all_prefill_pages_richest_dims_le_2": [r["url"] for r in ok_pages if r["wa_links_in_main"] > 0 and r["wa_richest_dimensions_covered"] <= 2],
        "quote_links_zero_pages": [r["url"] for r in ok_pages if r["internal_quote_or_contact_links"] == 0],
        "email_entry_present_in_main_pages": sum(1 for r in ok_pages if r["email_main"]["email_entry_count"] > 0),
        "email_entry_present_full_page_pages": sum(1 for r in ok_pages if r["email_full_page"]["email_entry_count"] > 0),
        "email_non_whitelist_pages": [r["url"] for r in ok_pages if r["email_full_page"]["bad_email_count"] > 0],
        "email_extraction_note": "Raw mailto: count is ~0 on live pages because Cloudflare Email Obfuscation rewrites them to /cdn-cgi/l/email-protection#<hex> and decodes via email-decode.min.js in browser. email_main/email_full_page decode those hex strings and verify recipients.",
        "wa_component_label_leak_page_count": sum(1 for r in ok_pages if r["wa_component_label_leak_count"] > 0),
        "wa_component_label_leak_distinct_texts_global": sorted({t for r in ok_pages for t in r["wa_component_label_leak_texts"]}),
        "wa_full_page_label_leak_page_count": sum(1 for r in ok_pages if r.get("wa_full_page_label_leak_count", 0) > 0),
        "wa_full_page_label_leak_distinct_texts_global": sorted({t for r in ok_pages for t in r.get("wa_full_page_label_leak_texts", [])}),
        "wa_full_page_wrong_phone_pages": [r["url"] for r in ok_pages if r.get("wa_full_page_phone_all_whitelist") is False],
        "wa_raw_slug_prefill_page_urls": [r["url"] for r in ok_pages if r["wa_raw_slug_prefill_count_distinct"] > 0],
        "cache": {"cache_dir": str(cache_dir) if cache_dir else None, "cache_hits": cache_hits, "live_fetches": len(results) - cache_hits, "html_fetched_at_min": min(fetched_at_map.values()) if fetched_at_map else None, "html_fetched_at_max": max(fetched_at_map.values()) if fetched_at_map else None},
    }
    static_contracts = audit_static_source_contracts()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "inquiry-entry-audit-pages.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    (args.out_dir / "inquiry-entry-audit-summary.json").write_text(json.dumps({"summary": summary, "static_form_and_rush_contracts": static_contracts, "c109_truth_scan": c109_scans}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    with open(args.out_dir / "inquiry-entry-audit-pages.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["url", "http_status", "is_pdp", "h1", "wa_links", "wa_first_dims", "wa_richest_dims", "mailto_count", "quote_links", "wa_phone_ok"])
        for r in results:
            w.writerow([r["url"], r.get("http_status"), r.get("is_pdp"), r.get("h1", ""), r.get("wa_links_in_main", 0), r.get("wa_first_dimensions_covered", 0), r.get("wa_richest_dimensions_covered", 0), r.get("mailto_count_in_main", 0), r.get("internal_quote_or_contact_links", 0), r.get("wa_phone_all_whitelist")])
    print(json.dumps(summary, ensure_ascii=False, indent=2)[:4000])
    print("C109 scan entries:", len(c109_scans))
    return 0


if __name__ == "__main__":
    sys.exit(main())
