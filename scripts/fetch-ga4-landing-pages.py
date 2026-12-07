#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GA4 organic landing-page fetch (REST API, no google-analytics-data dependency).

Why REST: the google-analytics-data client pulls aiohttp and breaks on this box
(aiohttp.ClientResponse missing). google-auth + httplib2 are already working for GSC.

Config (.env, gitignored):
  GA4_KEY_FILE     = C:\\Users\\Administrator\\secrets\\ga4-key.json   (OUTSIDE the repo)
  GA4_PROPERTY_ID  = 123456789            (numeric property id, NOT the G-XXXX measurement id)
  GA4_PROXY        = optional; falls back to GSC proxy picker logic

Prereq (one-time, K3 in GA4 UI):
  GA4 → Admin → Property access management → Add user → paste service account email
  (from the key JSON "client_email") as Viewer. Without this the API returns 403.

Usage:
  python scripts/fetch-ga4-landing-pages.py --days 28 --out docs/assets/2026-12-07/ga4-organic-landing-28d.csv
  python scripts/fetch-ga4-landing-pages.py --days 7 --dry-run
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import socket
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_env() -> dict:
    env = {}
    p = ROOT / ".env"
    if p.exists():
        try:
            content = p.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            content = p.read_text(encoding="gbk", errors="replace")
        for line in content.splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    for k in ("GA4_KEY_FILE", "GA4_PROPERTY_ID", "GA4_PROXY", "GSC_PROXY"):
        if os.environ.get(k):
            env[k] = os.environ[k]
    return env


def pick_proxy(env: dict) -> str:
    candidates = []
    if env.get("GA4_PROXY"):
        candidates.append(env["GA4_PROXY"])
    elif env.get("GSC_PROXY"):
        candidates.append(env["GSC_PROXY"])
    candidates += ["http://127.0.0.1:7892", "http://127.0.0.1:7890"]
    for c in candidates:
        if not c or c.lower() == "off":
            continue
        try:
            hostport = c.split("://", 1)[-1]
            host, port = hostport.rsplit(":", 1)
            with socket.create_connection((host, int(port)), timeout=0.8):
                return c
        except (OSError, ValueError):
            continue
    return "off"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=28)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    env = load_env()
    key_file = env.get("GA4_KEY_FILE", "")
    prop = env.get("GA4_PROPERTY_ID", "").strip()
    if not key_file or not Path(key_file).exists():
        print("CONFIG_MISSING: GA4_KEY_FILE not set or file not found.")
        print("  Put the key OUTSIDE the repo, e.g. C:\\Users\\Administrator\\secrets\\ga4-key.json")
        print("  then add GA4_KEY_FILE=<path> to .env (gitignored).")
        return 0
    if not prop.isdigit():
        print("CONFIG_MISSING: GA4_PROPERTY_ID must be the numeric property id (not G-XXXX).")
        return 0

    proxy = pick_proxy(env)
    if proxy != "off":
        os.environ.setdefault("HTTPS_PROXY", proxy)
        os.environ.setdefault("HTTP_PROXY", proxy)
        print(f"[ga4] proxy = {proxy}")
    else:
        print("[ga4] proxy = off (direct)")

    import httplib2
    from google.oauth2 import service_account
    from google_auth_httplib2 import AuthorizedHttp
    from googleapiclient.discovery import build

    SCOPES = ["https://www.googleapis.com/auth/analytics.readonly"]
    creds = service_account.Credentials.from_service_account_file(key_file, scopes=SCOPES)

    http = None
    if proxy != "off":
        try:
            import socks
            proto, rest = proxy.split("://", 1)
            host, port = rest.rstrip("/").split(":")
            http = httplib2.Http(proxy_info=httplib2.ProxyInfo(socks.PROXY_TYPE_HTTP, host, int(port)))
            authed = AuthorizedHttp(creds, http=http)
            svc = build("analyticsdata", "v1beta", http=authed, cache_discovery=False)
        except Exception as e:
            print(f"[ga4] proxy setup failed: {e}; falling back to direct")
            svc = build("analyticsdata", "v1beta", credentials=creds, cache_discovery=False)
    else:
        svc = build("analyticsdata", "v1beta", credentials=creds, cache_discovery=False)

    start = f"{args.days}daysAgo"
    body = {
        "dateRanges": [{"startDate": start, "endDate": "yesterday"}],
        "dimensions": [{"name": "landingPagePlusQueryString"}, {"name": "sessionDefaultChannelGroup"}],
        "metrics": [
            {"name": "sessions"},
            {"name": "engagedSessions"},
            {"name": "averageSessionDuration"},
            {"name": "keyEvents"},
        ],
        "dimensionFilter": {
            "filter": {
                "fieldName": "sessionDefaultChannelGroup",
                "stringFilter": {"matchType": "EXACT", "value": "Organic Search"},
            }
        },
        "limit": 1000,
        "orderBys": [{"metric": {"metricName": "sessions"}, "desc": True}],
    }

    try:
        resp = svc.properties().runReport(property=f"properties/{prop}", body=body).execute()
    except Exception as e:
        msg = str(e)
        if "403" in msg or "PERMISSION_DENIED" in msg:
            print("PERMISSION_DENIED: add the service account email as Viewer in GA4 → Admin → Property access management.")
            print(f"  SA email = {creds.service_account_email}")
        else:
            print(f"GA4_API_ERROR: {msg[:300]}")
        return 0

    rows = resp.get("rows", [])
    out_rows = []
    for r in rows:
        dims = [d.get("value", "") for d in r.get("dimensionValues", [])]
        mets = [m.get("value", "0") for m in r.get("metricValues", [])]
        out_rows.append({
            "landing_page": dims[0] if len(dims) > 0 else "",
            "channel": dims[1] if len(dims) > 1 else "",
            "sessions": float(mets[0]) if len(mets) > 0 else 0,
            "engaged_sessions": float(mets[1]) if len(mets) > 1 else 0,
            "avg_session_duration": float(mets[2]) if len(mets) > 2 else 0,
            "key_events": float(mets[3]) if len(mets) > 3 else 0,
        })

    print(f"[ga4] organic landing rows = {len(out_rows)} (last {args.days} days)")
    if args.dry_run:
        for r in out_rows[:10]:
            print("  ", r)
        return 0

    out = args.out
    if out is None:
        out = ROOT / "docs" / "assets" / date.today().isoformat() / f"ga4-organic-landing-{args.days}d.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(out_rows[0].keys()) if out_rows else [
        "landing_page", "channel", "sessions", "engaged_sessions", "avg_session_duration", "key_events"
    ], lineterminator="\n")
    w.writeheader()
    w.writerows(out_rows)
    out.write_text(buf.getvalue(), encoding="utf-8")
    print("[ga4] written:", out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
