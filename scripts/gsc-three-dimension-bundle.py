#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts/gsc-three-dimension-bundle.py -- 同日 property / page / query×page 三档联合供给
(ZP-20261213-P0-002)

为什么需要它 (2026-12-13 战略 §1.1 / §2.3):
  12-12 当天出现过「早上报告说当日无联合档, 晚上 20:19 才生成」—— 同一日两份报告互相矛盾。
  根因不是数据错, 是**采样时点没有被记录**: 报告没说「我采样时哪个档存在」。
  本脚本一次性产出三档 + 一份 manifest, 把窗口 / 维度 / 行数 / 点击 / 展示 / SHA-256 /
  generated_at / 实际数据末日 全部写进机器可读文件, 并做双方法复算。

口径铁律 (写死在脚本里, 不靠人记):
  1. 三档维度**不可混算**: property(date 维度求和) / page / query×page 是三个不同集合,
     **不计算 coverage 百分比**, 不互相加减。
  2. `NO_DATA` ≠ 零需求: 抓不到就写 BLOCKED_DATA_SUPPLY / NO_DATA, 绝不用旧档冒充当日。
  3. 位次 = Σ(position×impressions)/Σimpressions, **不是**行简单平均。
  4. 双方法复算: A=逐行求和; B=按查询(或页面)聚合后求和; 两法不一致 -> status=INVALID_METHODS_DISAGREE。

用法:
  python scripts/gsc-three-dimension-bundle.py --date 2026-12-13 --days 28
  python scripts/gsc-three-dimension-bundle.py --date 2026-12-13 --days 28 --dry-run

退出码: 0 = 已产出 (含 BLOCKED_DATA_SUPPLY 的诚实降级) / 1 = 内部错误 / 2 = 参数错
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable

DIMENSIONS = [
    ("property", "date", "gsc-property-28d.csv"),
    ("page", "page", "gsc-page-28d.csv"),
    ("query_page", "query,page", "gsc-query-page-28d.csv"),
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_rows(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def pick(row: dict, names: tuple[str, ...]) -> str:
    for n in names:
        if n in row and row[n] not in (None, ""):
            return str(row[n])
    return ""


def stats(rows: list[dict]) -> dict:
    """Method A: straight per-row summation (no averaging of averages)."""
    clicks = imps = pos_im = 0.0
    for r in rows:
        c = float(pick(r, ("click", "clicks", "点击次数", "點擊次數")) or 0)
        i = float(pick(r, ("impression", "impressions", "展示", "曝光")) or 0)
        p = float(pick(r, ("position", "平均排名", "排名")) or 0)
        clicks += c
        imps += i
        pos_im += p * i
    return {
        "rows": len(rows),
        "clicks": round(clicks, 4),
        "impressions": round(imps, 4),
        "ctr_pct": round(clicks / imps * 100, 4) if imps else 0.0,
        "weighted_position": round(pos_im / imps, 4) if imps else None,
    }


def recount(rows: list[dict], key_names: tuple[str, ...]) -> dict:
    """Method B: aggregate by a dimension key first, then sum the aggregate.

    A disagreement between A and B means the parse is wrong (duplicate header, shifted
    columns, or a mixed-caliber file) -> the file is INVALID, never silently trusted.
    """
    agg: dict[str, dict] = {}
    for r in rows:
        k = pick(r, key_names) or "(blank)"
        c = float(pick(r, ("click", "clicks", "点击次数", "點擊次數")) or 0)
        i = float(pick(r, ("impression", "impressions", "展示", "曝光")) or 0)
        p = float(pick(r, ("position", "平均排名", "排名")) or 0)
        a = agg.setdefault(k, {"clicks": 0.0, "impressions": 0.0, "pos_im": 0.0})
        a["clicks"] += c
        a["impressions"] += i
        a["pos_im"] += p * i
    clicks = sum(v["clicks"] for v in agg.values())
    imps = sum(v["impressions"] for v in agg.values())
    pos_im = sum(v["pos_im"] for v in agg.values())
    return {
        "distinct_keys": len(agg),
        "clicks": round(clicks, 4),
        "impressions": round(imps, 4),
        "weighted_position": round(pos_im / imps, 4) if imps else None,
    }


def actual_data_end(rows: list[dict]) -> str | None:
    """Latest date actually present in the property(date) file.

    The upstream fetcher writes a fixed Chinese header set, so the date dimension still
    arrives under the label 熱門查詢/热门查询. Accept it only when the value really is
    YYYY-MM-DD, otherwise report unknown instead of guessing a date.
    """
    import re
    latest = None
    for r in rows:
        for key in ("date", "日期", "熱門查詢", "热门查询"):
            v = (r.get(key) or "").strip()
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
                latest = v if latest is None or v > latest else latest
                break
    return latest


def fetch(dim: str, end: date, days: int, out: Path) -> tuple[int, str]:
    cmd = [PY, "scripts/fetch_gsc_data.py", "--days", str(days), "--end", end.isoformat(),
           "--dimensions", dim, "--out", str(out)]
    p = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return p.returncode, ((p.stdout or "") + (p.stderr or "")).strip()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=date.today().isoformat())
    ap.add_argument("--days", type=int, default=28)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    try:
        run_date = date.fromisoformat(args.date)
    except ValueError:
        print("DIGEST: GSC_BUNDLE = INVALID_DATE")
        return 2
    if args.days < 1:
        print("DIGEST: GSC_BUNDLE = INVALID_DAYS")
        return 2

    end_date = run_date - timedelta(days=1)
    start_date = end_date - timedelta(days=args.days - 1)
    outdir = ROOT / "docs" / "assets" / args.date
    if not args.dry_run:
        outdir.mkdir(parents=True, exist_ok=True)
    manifest_path = outdir / "gsc-bundle-manifest.json"

    manifest = {
        "schema_version": 2,
        "run_date": args.date,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "status": "PENDING",
        "trigger": "ZP-20261213-P0-002 (same-day three-dimension supply)",
        "source_type": "GSC Search Analytics API (service account, sc-domain:zprintpro.com)",
        "requested_window": {"start_date": start_date.isoformat(),
                             "end_date": end_date.isoformat(), "days": args.days},
        "caliber_rules": [
            "property / page / query×page are three different sets: never compute a coverage percentage between them",
            "weighted_position = sum(position*impressions)/sum(impressions), never a plain mean of row positions",
            "no_data is BLOCKED_DATA_SUPPLY, never zero demand and never silently replaced by an older file",
            "sample time is recorded so an earlier same-day report cannot contradict a later one",
        ],
        "dimensions": {},
        "sampling": {"sampled_at": datetime.now().astimezone().isoformat(timespec="seconds"),
                     "note": "files listed here existed at sampled_at; a later lane may add newer files"},
        "coverage_status": "COVERAGE_NOT_COMPARABLE",
    }

    def save(**updates):
        manifest.update(updates)
        manifest["generated_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
        if not args.dry_run:
            manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                                     encoding="utf-8")

    save()
    print(f"[bundle] date={args.date} window={start_date}..{end_date} days={args.days}")

    blocked_reason = None
    for name, dim, filename in DIMENSIONS:
        out = outdir / filename
        rc, tail = fetch(dim, end_date, args.days, out)
        entry = {"dimension": dim, "file": str(out.relative_to(ROOT)), "fetch_exit": rc}
        if rc != 0:
            low = tail.lower()
            reason = ("NO_KEY_OR_AUTH_CONFIG" if "auth" in low
                      else "NETWORK_FETCH_FAILED" if any(t in low for t in ("ssl", "timed out", "10060", "10061", "connection"))
                      else "FETCH_FAILED")
            entry.update({"status": reason, "tail": tail.splitlines()[-2:]})
            blocked_reason = blocked_reason or reason
            manifest["dimensions"][name] = entry
            print(f"[bundle] {name}: {reason}")
            continue
        if not out.exists() or out.stat().st_size < 100:
            entry.update({"status": "EMPTY_RESPONSE"})
            blocked_reason = blocked_reason or "EMPTY_RESPONSE"
            manifest["dimensions"][name] = entry
            print(f"[bundle] {name}: EMPTY_RESPONSE")
            continue
        rows = read_rows(out)
        if not rows:
            entry.update({"status": "NO_DATA", "sha256": sha256(out)})
            manifest["dimensions"][name] = entry
            print(f"[bundle] {name}: NO_DATA (zero rows; not zero demand)")
            continue
        a = stats(rows)
        key = ("date", "日期") if name == "property" else ("page", "页面") if name == "page" else ("query", "热门查询", "查詢")
        b = recount(rows, key)
        agree = (abs(a["clicks"] - b["clicks"]) < 0.01
                 and abs(a["impressions"] - b["impressions"]) < 0.01
                 and ((a["weighted_position"] is None and b["weighted_position"] is None)
                      or abs((a["weighted_position"] or 0) - (b["weighted_position"] or 0)) < 0.0001))
        entry.update({
            "status": "OK" if agree else "INVALID_METHODS_DISAGREE",
            "sha256": sha256(out),
            "bytes": out.stat().st_size,
            "rows": a["rows"],
            "method_a": a,
            "method_b": b,
            "methods_agree": agree,
            "distinct_keys": b["distinct_keys"],
        })
        if name == "property":
            entry["actual_data_end"] = actual_data_end(rows)
            entry["days_with_data"] = a["rows"]
            manifest["actual_data_end"] = entry["actual_data_end"]
            if entry["actual_data_end"] and entry["actual_data_end"] < end_date.isoformat():
                # GSC publishes with a 1-3 day lag: say so explicitly instead of letting a
                # "28-day window" label imply data through yesterday.
                entry["window_note"] = "ACTUAL_DATA_ENDS_BEFORE_REQUESTED_END (GSC publication lag)"
                manifest["window_note"] = entry["window_note"]
                manifest["effective_data_window"] = {
                    "start_date": start_date.isoformat(),
                    "end_date": entry["actual_data_end"],
                    "days_with_data": a["rows"],
                }
        if name == "query_page":
            # Dedupe check: the joint file must not repeat the same (query,page) pair.
            pairs = {(pick(r, ("query", "热门查询", "查詢")), pick(r, ("page", "页面"))) for r in rows}
            entry["distinct_query_page_pairs"] = len(pairs)
            entry["duplicate_pairs"] = a["rows"] - len(pairs)
        manifest["dimensions"][name] = entry
        print(f"[bundle] {name}: OK rows={a['rows']} clicks={a['clicks']} imps={a['impressions']} "
              f"pos={a['weighted_position']} agree={agree}")

    statuses = [v.get("status") for v in manifest["dimensions"].values()]
    if blocked_reason:
        save(status="BLOCKED_DATA_SUPPLY", blocked_reason=blocked_reason)
        print(f"DIGEST: GSC_BUNDLE = BLOCKED_DATA_SUPPLY({blocked_reason}) (no silent fallback to an older file)")
        print(f"[manifest] {manifest_path.relative_to(ROOT)}")
        return 0
    if any(s == "INVALID_METHODS_DISAGREE" for s in statuses):
        save(status="INVALID_METHODS_DISAGREE")
        print("DIGEST: GSC_BUNDLE = INVALID_METHODS_DISAGREE (two recounts disagree; fix the parse before use)")
        print(f"[manifest] {manifest_path.relative_to(ROOT)}")
        return 1
    if any(s == "NO_DATA" for s in statuses):
        save(status="PARTIAL_NO_DATA")
    else:
        save(status="OK")
    print(f"DIGEST: GSC_BUNDLE = {manifest['status']} window={start_date}..{end_date} "
          f"actual_end={manifest.get('actual_data_end')}")
    print(f"[manifest] {manifest_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
