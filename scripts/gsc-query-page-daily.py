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
import json
import subprocess
import sys
from datetime import date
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

    outdir = ROOT / "docs" / "assets" / args.date
    outdir.mkdir(parents=True, exist_ok=True)
    csv_path = outdir / "gsc-query-page-28d.csv"
    json_path = outdir / "slot-audit-28d.json"
    md_path = outdir / "slot-audit-digest.md"

    print(f"[pipeline] date={args.date} days={args.days}")

    rc, out = run([PY, "scripts/fetch_gsc_data.py", "--days", str(args.days),
                   "--dimensions", "query,page", "--out", str(csv_path)])
    tail = "\n".join(out.strip().splitlines()[-6:])
    print("[fetch]", "OK" if rc == 0 else f"FAIL rc={rc}")
    print(tail)
    if rc != 0:
        msg = "NO_PROXY_OR_KEY" if ("proxy" in out.lower() or "key" in out.lower() or "10061" in out or "10060" in out) else "FETCH_FAILED"
        print(f"DIGEST: QUERY_PAGE = {msg} (no silent fallback; do not substitute older window)")
        return 0
    if not csv_path.exists() or csv_path.stat().st_size < 100:
        print("DIGEST: QUERY_PAGE = EMPTY_RESPONSE")
        return 0

    rc, out = run([PY, "scripts/gsc-query-page-slot-audit.py", "--csv", str(csv_path), "--json", str(json_path)])
    print("[audit]", "OK" if rc == 0 else f"FAIL rc={rc}")
    if rc != 0:
        print(out.strip()[-800:])
        return 1

    data = json.loads(json_path.read_text(encoding="utf-8"))
    verdicts = data.get("verdicts", {})
    swallow = [r for r in data.get("results", []) if r.get("verdict") == "BLOG_SWALLOWS"]
    holds = [r for r in data.get("results", []) if r.get("verdict") == "INTENDED_HOLDS"]

    # --- optional: GA4 organic landing pages (traffic-only, never order attribution; §0.37) ---
    ga4_rows = []
    ga4_csv = outdir / "ga4-organic-landing-28d.csv"
    rc4, out4 = run([PY, "scripts/fetch-ga4-landing-pages.py", "--days", str(args.days), "--out", str(ga4_csv)])
    if rc4 == 0 and ga4_csv.exists() and ga4_csv.stat().st_size > 60:
        import csv as _csv
        with ga4_csv.open(encoding="utf-8") as f:
            ga4_rows = list(_csv.DictReader(f))
        print(f"[ga4] organic landing rows = {len(ga4_rows)}")
    else:
        print("[ga4] skipped (config/user/network) — non-fatal")

    lines = []
    lines.append(f"# query×page 承接审计 · {args.date} (窗口 {args.days}d)")
    lines.append("")
    lines.append(f"- 源: `{csv_path.relative_to(ROOT)}`  (GSC API dimensions=query,page)")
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
    lines.append("> 纪律: BLOG_SWALLOWS 的词只做「blog 去目标 + 内链指 PDP + PDP 强化」三件套；不得删 blog、不得 canonical 到 PDP。")
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"DIGEST: QUERY_PAGE = OK (rows_csv={csv_path.stat().st_size} bytes, verdicts={verdicts})")
    print(f"DIGEST: BLOG_SWALLOWS = {len(swallow)} | INTENDED_HOLDS = {len(holds)}")
    for r in sorted(swallow, key=lambda x: -(x.get("total_impressions") or 0))[:5]:
        print(f"  - {r['keyword']}: {r['pages'][0]['page']} (pos {r['pages'][0]['avg_position']}) vs intended {r['intended']}")
    print("[digest]", md_path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
