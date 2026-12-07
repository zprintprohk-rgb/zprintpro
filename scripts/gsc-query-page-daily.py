#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Daily query×page pipeline: fetch GSC join -> slot audit -> dated digest.

Steps (all idempotent, safe to run every day):
  1) fetch_gsc_data.py --days 28 --dimensions query,page -> docs/assets/<date>/gsc-query-page-28d.csv
  2) gsc-query-page-slot-audit.py -> docs/assets/<date>/slot-audit-28d.json + digest md
  3) print DIGEST lines for the lane report (VERDICT / BLOG_SWALLOWS / PDP_HOLDS)

Exit codes:
  0 = ran, or skipped cleanly (NO_PROXY / NO_KEY / NO_DATA) — lanes must not fail on data supply
  1 = unexpected internal error

Usage:
  python scripts/gsc-query-page-daily.py
  python scripts/gsc-query-page-daily.py --date 2026-12-07 --days 28
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable


def run(cmd: list[str]) -> tuple[int, str]:
    p = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=date.today().isoformat())
    ap.add_argument("--days", type=int, default=28)
    args = ap.parse_args()

    try:
        run_date = date.fromisoformat(args.date)
    except ValueError:
        print("DIGEST: QUERY_PAGE = INVALID_DATE (expected YYYY-MM-DD)")
        return 2
    if args.days < 1:
        print("DIGEST: QUERY_PAGE = INVALID_DAYS")
        return 2

    # Pin the requested API window instead of relying on a second process's clock.
    end_date = run_date - timedelta(days=1)
    start_date = end_date - timedelta(days=args.days - 1)
    outdir = ROOT / "docs" / "assets" / args.date
    outdir.mkdir(parents=True, exist_ok=True)
    csv_path = outdir / "gsc-query-page-28d.csv"
    json_path = outdir / "slot-audit-28d.json"
    md_path = outdir / "slot-audit-digest.md"
    manifest_path = outdir / "gsc-query-page-manifest.json"

    manifest = {
        "schema_version": 1,
        "run_date": args.date,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "status": "PENDING",
        "source_type": "GSC Search Analytics API dimensions=query,page",
        "requested_window": {
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "days": args.days,
        },
        "files": {
            "csv": str(csv_path.relative_to(ROOT)),
            "audit_json": str(json_path.relative_to(ROOT)),
            "digest": str(md_path.relative_to(ROOT)),
        },
        "coverage_status": "COVERAGE_NOT_COMPARABLE",
        "coverage_note": "query×page is a joined-dimension subset; no same-window property total was supplied, so no coverage percentage is claimed.",
    }

    def save_manifest(**updates) -> None:
        manifest.update(updates)
        manifest["generated_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    save_manifest()
    print(f"[pipeline] date={args.date} days={args.days} window={start_date}..{end_date}")

    rc, out = run([PY, "scripts/fetch_gsc_data.py", "--days", str(args.days),
                   "--end", end_date.isoformat(), "--dimensions", "query,page", "--out", str(csv_path)])
    tail = "\n".join(out.strip().splitlines()[-6:])
    print("[fetch]", "OK" if rc == 0 else f"FAIL rc={rc}")
    print(tail)
    if rc != 0:
        lower_out = out.lower()
        if "auth fail" in lower_out:
            msg = "NO_KEY_OR_AUTH_CONFIG"
        elif any(token in lower_out for token in ("ssl:", "unexpected_eof", "timed out", "10061", "10060", "connectionerror")):
            msg = "NETWORK_FETCH_FAILED"
        else:
            msg = "FETCH_FAILED"
        save_manifest(status="BLOCKED_DATA_SUPPLY", blocked_reason=msg)
        print(f"DIGEST: QUERY_PAGE = {msg} (no silent fallback; do not substitute older window)")
        print("[manifest]", manifest_path.relative_to(ROOT))
        return 0
    if not csv_path.exists() or csv_path.stat().st_size < 100:
        save_manifest(status="BLOCKED_DATA_SUPPLY", blocked_reason="EMPTY_RESPONSE")
        print("DIGEST: QUERY_PAGE = EMPTY_RESPONSE")
        print("[manifest]", manifest_path.relative_to(ROOT))
        return 0

    csv_bytes = csv_path.read_bytes()
    with csv_path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        save_manifest(status="NO_DATA", blocked_reason="ZERO_JOINED_ROWS", csv_sha256=hashlib.sha256(csv_bytes).hexdigest())
        print("DIGEST: QUERY_PAGE = NO_DATA (zero joined rows; not zero market demand)")
        return 0

    rc, out = run([PY, "scripts/gsc-query-page-slot-audit.py", "--csv", str(csv_path), "--json", str(json_path)])
    print("[audit]", "OK" if rc == 0 else f"FAIL rc={rc}")
    if rc != 0:
        save_manifest(status="FAILED", blocked_reason="SLOT_AUDIT_FAILED")
        print(out.strip()[-800:])
        return 1

    data = json.loads(json_path.read_text(encoding="utf-8"))
    verdicts = data.get("verdicts", {})
    swallow = [r for r in data.get("results", []) if r.get("verdict") == "BLOG_SWALLOWS"]
    holds = [r for r in data.get("results", []) if r.get("verdict") == "INTENDED_HOLDS"]
    stats = {
        "rows": len(rows),
        "distinct_queries": len({(r.get("热门查询") or "").strip() for r in rows if (r.get("热门查询") or "").strip()}),
        "distinct_pages": len({(r.get("页面") or "").strip() for r in rows if (r.get("页面") or "").strip()}),
        "clicks": sum(float(r.get("点击次数") or 0) for r in rows),
        "impressions": sum(float(r.get("展示") or 0) for r in rows),
    }

    # --- optional: GA4 organic landing pages (traffic-only, never order attribution; §0.37) ---
    ga4_rows = []
    ga4_csv = outdir / "ga4-organic-landing-28d.csv"
    rc4, out4 = run([PY, "scripts/fetch-ga4-landing-pages.py", "--days", str(args.days), "--out", str(ga4_csv)])
    if rc4 == 0 and ga4_csv.exists() and ga4_csv.stat().st_size > 60:
        with ga4_csv.open(encoding="utf-8") as f:
            ga4_rows = list(csv.DictReader(f))
        print(f"[ga4] organic landing rows = {len(ga4_rows)}")
    else:
        print("[ga4] skipped (config/user/network) — non-fatal")

    lines = []
    lines.append(f"# query×page 承接审计 · {args.date} (窗口 {args.days}d)")
    lines.append("")
    lines.append(f"- 源: `{csv_path.relative_to(ROOT)}`  (GSC API dimensions=query,page)")
    lines.append(f"- 实际请求窗口: {start_date.isoformat()}…{end_date.isoformat()}")
    lines.append(f"- CSV sha256: `{hashlib.sha256(csv_bytes).hexdigest()}`")
    lines.append(f"- 覆盖: {stats['rows']} 行 / {stats['distinct_queries']} 查询 / {stats['distinct_pages']} 页面 / {stats['clicks']:.0f} 点击 / {stats['impressions']:.0f} 展示")
    lines.append("- 口径: 联合维度子集；无同窗 property 总量，COVERAGE_NOT_COMPARABLE，不计算伪覆盖率")
    lines.append(f"- 判定: {verdicts}")
    lines.append(f"- BLOG_SWALLOWS = {len(swallow)} · INTENDED_HOLDS = {len(holds)}")
    lines.append("")
    lines.append("## BLOG 压过转化页的带钱词（P0 修复）")
    lines.append("")
    lines.append("| 词 | 实际 top 页 | pos | imps | 应有承接页 | 承接页 pos |")
    lines.append("|---|---|---|---|---|---|")
    for r in sorted(swallow, key=lambda x: -(x.get("total_impressions") or 0)):
        top = r["pages"][0]
        ir = next((p for p in r["pages"] if p["page"] == r["intended"]), None)
        lines.append(f"| {r['keyword']} | {top['page']} | {top['avg_position']} | {top['impressions']:.0f} | {r['intended']} | {ir['avg_position'] if ir else 'absent'} |")
    lines.append("")
    lines.append("## 转化页已守住的词（保护）")
    lines.append("")
    for r in sorted(holds, key=lambda x: -(x.get("total_impressions") or 0)):
        lines.append(f"- {r['keyword']} → {r['intended']} (pos {r['pages'][0]['avg_position']}, imps {r['pages'][0]['impressions']:.0f})")
    lines.append("")
    if ga4_rows:
        lines.append("## GA4 自然流量落地页 Top 10（流量口径，不含订单归因）")
        lines.append("")
        lines.append("| 落地页 | sessions | engaged |")
        lines.append("|---|---|---|")
        for r in sorted(ga4_rows, key=lambda x: -float(x.get('sessions') or 0))[:10]:
            lines.append(f"| {r['landing_page']} | {r['sessions']} | {r['engaged_sessions']} |")
        lines.append("")
    lines.append("> 纪律: 先强主转化页并补 Blog 精准锚；主转化页上线满 7 天且已有拍板后才削 Blog 标题。不得删 blog、不得 canonical 到 PDP、不得用旧窗冒充本轮。")
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    save_manifest(status="OK", csv_sha256=hashlib.sha256(csv_bytes).hexdigest(), stats=stats, verdicts=verdicts)
    print(f"DIGEST: QUERY_PAGE = OK (rows={stats['rows']}, clicks={stats['clicks']:.0f}, impressions={stats['impressions']:.0f}, verdicts={verdicts})")
    print(f"DIGEST: BLOG_SWALLOWS = {len(swallow)} | INTENDED_HOLDS = {len(holds)}")
    for r in sorted(swallow, key=lambda x: -(x.get("total_impressions") or 0))[:5]:
        print(f"  - {r['keyword']}: {r['pages'][0]['page']} (pos {r['pages'][0]['avg_position']}) vs intended {r['intended']}")
    print("[digest]", md_path.relative_to(ROOT))
    print("[manifest]", manifest_path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
