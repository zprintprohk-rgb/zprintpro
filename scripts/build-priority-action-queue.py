#!/usr/bin/env python3
"""Build an evidence-only, non-authorizing keyword/page action queue.

Input is a fixed GSC query×page bundle produced by money-keyword-page-map.py.
The output never approves a source change: D7/K3/freeze gates remain authoritative.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import math
import shutil
import tempfile
from collections import Counter
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "zh-hk": "fixed-zh126-keyword-page-map.csv",
    "en": "fixed-en213-keyword-page-map.csv",
    "ja": "ja-protective-keyword-page-map.csv",
}
EXPECTED_TOTAL = {"zh-hk": 126, "en": 213, "ja": 12}
def normalize_target_url(url: str | None) -> str | None:
    if not url:
        return url
    spec = importlib.util.spec_from_file_location("mkpm_for_norm", ROOT / "scripts" / "money-keyword-page-map.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    norm = mod.normalize_target_path(urlparse(url).path if url.startswith("http") else url)
    return norm if norm else None


MANUAL = {
    ("zh-hk", "海報印刷即日"): ("HOLD", "跨页位次跌出 T1，但 same-day-flyers 自身仍为 9.21；不得误改目标页标题。"),
    ("zh-hk", "透明貼紙印刷"): ("HOLD", "PDP 自身位次 5.25，保护现有首页资产。"),
    ("zh-hk", "食品包裝印刷"): ("BRIDGE", "PDP 自身 13.67；保留 Blog，D7 后只做一个采购/比价桥变量。"),
    ("zh-hk", "可移貼紙"): ("BRIDGE", "PDP 自身 12.98；D7 后做内链锚对称，不先改 title。"),
    ("zh-hk", "戶外貼紙"): ("BRIDGE", "跨页 39.89 与 PDP 自身 18.29 背离；先修正错配分流。"),
    ("zh-hk", "防水貼紙"): ("BRIDGE", "跨页深位但 PDP 自身 15.88；按目标页自身行判断，不按跨页均值重写。"),
    ("zh-hk", "即日印刷"): ("BRIDGE", "rush Blog 自身 10.61；保留答案页并桥接服务页，不删 Blog。"),
    ("zh-hk", "證書印刷"): ("CTR", "Blog 自身 9.62；D7 后仅在已拍窗口做证书 TSV meta 单变量。"),
    ("en", "china catalog printing"): ("BRIDGE", "Blog 15.42、PDP 26.93；保留供应商指南并强化到 PDP 的采购桥。"),
    ("en", "catalog printing china"): ("BRIDGE", "Blog 16.32、PDP 29.50；保留供应商指南并强化到 PDP 的采购桥。"),
    ("en", "doujinshi printing"): ("BRIDGE", "PDP 自身 12.83；优先内链锚与规格相关性，不先改 title。"),
    ("en", "calendar sizes"): ("BRIDGE", "主指南自身 15.48；只理顺尺寸资产主次与内链，不并改两篇文章。"),
    ("en", "paper bag print file requirements"): ("BRIDGE", "文件要求词由两篇指南分流；先确定唯一主答案页与报价参数桥。"),
    ("en", "paper bag thickness guide"): ("CTR", "克重指南自身 16.56；优化首屏答案和询价参数，不批量新建薄内容。"),
    ("en", "importing paper bags faq"): ("CTR", "进口 FAQ 自身 12.94；保留一手进口问答并连接规格报价。"),
    ("ja", "中 綴じ 冊子 印刷 激安"): ("OBSERVE", "虽在首页但仅 4 次曝光，不能据此 SCALE。"),
}


def fnum(value: str | None) -> float | None:
    if value is None or value == "":
        return None
    return float(value)


def inum(value: str | None) -> int:
    return int(float(value or 0))


def summarize_raw(rows: list[dict[str, str]]) -> dict:
    out = {"rows": len(rows), "queries": len({r["query"] for r in rows}),
           "pages": len({r["page"] for r in rows}),
           "clicks": sum(inum(r.get("clicks")) for r in rows),
           "impressions": sum(inum(r.get("impressions")) for r in rows)}
    out["ctr_pct"] = round(100 * out["clicks"] / out["impressions"], 4) if out["impressions"] else 0.0
    out["impression_weighted_position"] = round(
        sum(float(r["position"]) * inum(r["impressions"]) for r in rows) / out["impressions"], 4
    ) if out["impressions"] else None
    return out


def fixed_summary(rows: list[dict[str, str]]) -> dict:
    observed = [r for r in rows if r["data_status"] == "OBSERVED_QUERY_PAGE_ROWS"]
    imps = sum(inum(r.get("impressions")) for r in observed)
    clicks = sum(inum(r.get("clicks")) for r in observed)
    bands = Counter()
    for r in observed:
        p = float(r["query_weighted_position"])
        bands["T1_le10" if p <= 10 else "T2_11_20" if p <= 20 else "T3_21_50" if p <= 50 else "T4_gt50"] += 1
    return {
        "fixed_total": len(rows), "observed": len(observed), "no_row": len(rows) - len(observed),
        **{k: bands[k] for k in ("T1_le10", "T2_11_20", "T3_21_50", "T4_gt50")},
        "clicks": clicks, "impressions": imps,
        "ctr_pct": round(100 * clicks / imps, 4) if imps else 0.0,
        "impression_weighted_position": round(sum(float(r["query_weighted_position"]) * inum(r["impressions"]) for r in observed) / imps, 4) if imps else None,
    }


def classify(locale: str, r: dict[str, str]) -> tuple[str, str]:
    key = (locale, r["query"])
    if key in MANUAL:
        return MANUAL[key]
    if r["data_status"] != "OBSERVED_QUERY_PAGE_ROWS" or r.get("synthetic_mm_pattern") == "True":
        return "OBSERVE", "缺行不等于零需求；机械尺寸组合词只观察，不建页、不据此判 SEO 效果。"
    imps = inum(r.get("impressions"))
    pos = float(r["query_weighted_position"])
    main_pos = fnum(r.get("main_position"))
    band = r.get("action_band", "")
    if imps < 10:
        return "OBSERVE", "曝光低于 10，只记录方向，避免把低展示波动当放大信号。"
    if pos <= 10 and ((main_pos is not None and main_pos <= 10) or "INTENDED_HOLDS" in band):
        return "HOLD", "跨页 T1 且（观测主行也在首页或官方裁决保护主承接）；保护现有搜索资产，不因 Blog 辅助标签误做桥接或深位改造。"
    if "BLOG_SWALLOWS_OR_ASSISTS" in band and (main_pos is not None and main_pos <= 20):
        return "BRIDGE", "答案页在近首页/首页；保留答案意图并建立到主转化页的规格报价桥。"
    if "ROUTE_SPLIT_OR_MISMATCH" in band and min(x for x in (pos, main_pos) if x is not None) <= 20:
        return "BRIDGE", "至少一条主承接行在近首页且存在分流；先理顺词页分工，不删页、不改 canonical。"
    if pos <= 20 and imps >= 20:
        return "CTR", "近首页且有一定曝光；先改善首屏答案、采购预期与询价吸引力，单变量复测。"
    return "DEPTH", "目标页仍处深位；需要整页竞争力、独特资产与权重工程，不承诺短期首页。"


def build_queue(all_rows: dict[str, list[dict[str, str]]], source_date: str) -> list[dict]:
    queue = []
    for locale, rows in all_rows.items():
        for r in rows:
            action, reason = classify(locale, r)
            observed = r["data_status"] == "OBSERVED_QUERY_PAGE_ROWS"
            pos = fnum(r.get("query_weighted_position"))
            main_pos = fnum(r.get("main_position"))
            imps = inum(r.get("impressions"))
            wave = "PROTECT" if action == "HOLD" else "MONITOR" if action == "OBSERVE" else "WAVE_3_DEPTH" if action == "DEPTH" else "WAVE_1_NEAR_PAGE1" if imps >= 30 and min(x for x in (pos, main_pos) if x is not None) <= 20 else "WAVE_2_CONTROLLED"
            queue.append({
                "locale": locale, "query": r["query"], "topic": r["topic"], "intent_class": r["intent_class"],
                "action": action, "recommended_wave": wave, "target_url": normalize_target_url(r.get("recommended_primary_page") or None),
                "observed_main_page": r.get("observed_main_page") or None,
                "clicks": inum(r.get("clicks")) if observed else None,
                "impressions": imps if observed else None,
                "query_ctr_pct": fnum(r.get("query_ctr_pct")) if observed else None,
                "cross_page_position": pos, "main_page_position": main_pos,
                "main_page_impressions": inum(r.get("main_impressions")) if observed else None,
                "action_band": r.get("action_band"), "data_status": r["data_status"],
                "eligible_after": None if action in {"HOLD", "OBSERVE"} else "2027-01-05" if action == "DEPTH" else "2026-12-30",
                "next_retest": "2026-12-27" if locale == "ja" else "2026-12-30",
                "reason": reason,
                "forbidden": "D7 前不改 title/meta/H1；不删页、不改 canonical/301；不发明价格、MOQ、交期或 AI 引用；READY 不等于授权。",
                "acceptance": "同词同页复测并分别报告跨页位次与目标页自身位次；记录点击/曝光/CTR，技术上线与排名效果分开验收。",
                "source_date": source_date,
            })
    order = {"HOLD": 0, "BRIDGE": 1, "CTR": 2, "DEPTH": 3, "OBSERVE": 4}
    queue.sort(key=lambda x: (order[x["action"]], x["recommended_wave"], -(x["impressions"] or 0), x["cross_page_position"] if x["cross_page_position"] is not None else math.inf, x["locale"], x["query"]))
    for i, item in enumerate(queue, 1):
        item["priority_rank"] = i
    return queue


def resolve_actual_data_end(asset: Path, manifest: dict, run_date: str, raw_path: Path) -> tuple[str, str]:
    """Resolve effective data end from property date rows; never fall back to requested end."""
    bundle_path = asset / "gsc-bundle-manifest.json"
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    assert bundle.get("run_date") == run_date and bundle.get("status") == "OK", (bundle.get("run_date"), bundle.get("status"))
    prop = bundle["dimensions"]["property"]
    assert prop.get("status") == "OK" and prop.get("methods_agree") is True, prop
    requested = manifest["requested_window"]
    assert bundle["requested_window"] == requested, "qxp/bundle requested windows differ"
    candidates = {str(bundle.get("actual_data_end")), str(prop.get("actual_data_end"))}
    assert len(candidates) == 1 and None not in candidates, candidates
    actual_data_end = next(iter(candidates))
    assert actual_data_end != "None" and requested["start_date"] <= actual_data_end <= requested["end_date"], (actual_data_end, requested)
    prop_path = asset / Path(prop["file"]).name
    assert hashlib.sha256(prop_path.read_bytes()).hexdigest() == prop["sha256"], "property CSV SHA-256 mismatch"
    with prop_path.open(encoding="utf-8-sig", newline="") as fh:
        prop_rows = list(csv.DictReader(fh))
    assert prop_rows, "property CSV has no date rows"
    last_date = max(next(iter(row.values())) for row in prop_rows)
    assert last_date == actual_data_end, ("property last date != actual_data_end", last_date, actual_data_end)
    assert bundle.get("effective_data_window", {}).get("end_date", actual_data_end) == actual_data_end
    return actual_data_end, requested["end_date"]


def _selftest_dir_cleanup(p: Path) -> bool:
    """K3-20261226-01: hardened rmtree (ACL retry once, fail-safe warn, never raise)."""
    import os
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
    """启动时尽力清掉本脚本历史 selftest 残留（仅 priority-queue-* 前缀目录, 忽略失败）。"""
    import os
    repo_root = Path(__file__).resolve().parent.parent
    roots = {Path(tempfile.gettempdir()), repo_root, repo_root / ".hermes" / "tmp"}
    for root in roots:
        try:
            for d in root.glob("priority-queue-*"):
                if d.is_dir():
                    _selftest_dir_cleanup(d)
        except OSError:
            pass


def _selftest_writable_root() -> Path:
    """K3-20261226-01: 可写可删的临时根；系统 temp 探测通过才用，否则回退 .hermes/tmp。"""
    import os
    probe_parent = Path(tempfile.gettempdir())
    try:
        probe = probe_parent / "priority-queue-probe-fs7s9a"
        probe.mkdir(parents=True, exist_ok=True)
        marker = probe / ".w"
        marker.write_text("x", encoding="utf-8")
        marker.unlink()
        probe.rmdir()
        return probe_parent
    except OSError:
        root = Path(__file__).resolve().parent.parent / ".hermes" / "tmp"
        root.mkdir(parents=True, exist_ok=True)
        return root


def _selftest() -> int:
    _selftest_clean_residue()
    td_path = Path(tempfile.mkdtemp(prefix="priority-queue-", dir=str(_selftest_writable_root())))
    try:
        td = td_path
        asset = td
        raw = asset / "gsc-query-page-28d.csv"
        raw.write_text("query\n", encoding="utf-8")
        prop = asset / "gsc-property-28d.csv"
        prop.write_text("date,clicks\n2026-12-21,10\n2026-12-22,21\n", encoding="utf-8")
        sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        requested = {"start_date": "2026-11-26", "end_date": "2026-12-23", "days": 28}
        manifest = {"run_date": "2026-12-24", "status": "OK", "csv_sha256": sha(raw), "requested_window": requested}
        prop_info = {"file": "gsc-property-28d.csv", "status": "OK", "methods_agree": True, "sha256": sha(prop), "actual_data_end": "2026-12-22"}
        bundle = {"run_date": "2026-12-24", "status": "OK", "requested_window": requested, "actual_data_end": "2026-12-22", "effective_data_window": {"start_date": "2026-11-26", "end_date": "2026-12-22", "days_with_data": 27}, "dimensions": {"property": prop_info}}
        bundle_path = asset / "gsc-bundle-manifest.json"
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        got = resolve_actual_data_end(asset, manifest, "2026-12-24", raw)
        assert got == ("2026-12-22", "2026-12-23"), got
        bundle_path.unlink()
        try:
            resolve_actual_data_end(asset, manifest, "2026-12-24", raw)
            raise SystemExit("selftest: missing bundle must fail closed")
        except FileNotFoundError:
            pass
        assert normalize_target_url("/en/blog/eco-paper-bag-gsm/") == "/en/guide/eco-paper-bag-gsm/"
        assert normalize_target_url("/zh-hk/blog/sticker-materials/") == "/zh-hk/guide/sticker-materials/"
        assert normalize_target_url("/en/blog/calendar-printing-guide/") == "/en/blog/calendar-printing-guide/"
        assert normalize_target_url(None) is None
    finally:
        _selftest_dir_cleanup(td_path)
    print("selftest PASS: actual_data_end=property date end; requested end separated; missing bundle fails closed; guide target_url normalized")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default="2026-12-24")
    ap.add_argument("--previous", default="2026-12-23")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return _selftest()
    asset = ROOT / "docs" / "assets" / args.date
    previous_path = ROOT / "docs" / "assets" / args.previous / "query-page-analysis-summary.json"
    raw_path = asset / "gsc-query-page-28d.csv"
    source_rows = list(csv.DictReader(raw_path.open(encoding="utf-8-sig", newline="")))
    raw = [{"query": r["热门查询"], "page": r["页面"], "clicks": r["点击次数"],
            "impressions": r["展示"], "position": r["排名"]} for r in source_rows]
    raw_locale = {loc: summarize_raw([r for r in raw if urlparse(r["page"]).path.startswith(f"/{loc}/") or urlparse(r["page"]).path == f"/{loc}"]) for loc in FILES}
    all_rows = {loc: list(csv.DictReader((asset / fn).open(encoding="utf-8-sig", newline=""))) for loc, fn in FILES.items()}
    fixed = {loc: fixed_summary(rows) for loc, rows in all_rows.items()}
    for loc, rows in all_rows.items():
        assert len(rows) == EXPECTED_TOTAL[loc], (loc, len(rows))
        assert len({r["query"] for r in rows}) == EXPECTED_TOTAL[loc], (loc, "duplicate query")
    expected = json.loads((asset / "query-page-analysis-summary.json").read_text(encoding="utf-8"))
    manifest = json.loads((asset / "gsc-query-page-manifest.json").read_text(encoding="utf-8"))
    assert manifest["run_date"] == args.date, (manifest["run_date"], args.date)
    assert manifest["status"] == "OK", manifest["status"]
    assert manifest["csv_sha256"] == hashlib.sha256(raw_path.read_bytes()).hexdigest(), "source SHA-256 mismatch"
    actual_data_end, requested_end = resolve_actual_data_end(asset, manifest, args.date, raw_path)
    requested_window_text = f'{manifest["requested_window"]["start_date"]}..{requested_end}'
    assert expected["source"]["current_window"] == requested_window_text, "summary/manifest requested window mismatch"
    for loc in FILES:
        for key, value in fixed[loc].items():
            assert expected["fixed_set_summary"][loc][key] == value, (loc, key, value, expected["fixed_set_summary"][loc][key])
        locale_key_map = {"rows": "query_page_rows", "queries": "distinct_queries", "pages": "distinct_pages",
                          "clicks": "clicks", "impressions": "impressions", "ctr_pct": "ctr_pct",
                          "impression_weighted_position": "impression_weighted_position"}
        for key, value in raw_locale[loc].items():
            expected_value = expected["locales"][loc][locale_key_map[key]]
            assert math.isclose(expected_value, value, abs_tol=0.00011), (loc, key, value, expected_value)
    previous = json.loads(previous_path.read_text(encoding="utf-8")) if previous_path.exists() else None
    deltas = None
    if previous:
        deltas = {loc: {k: round(fixed[loc][k] - previous["fixed_set_summary"][loc][k], 4) for k in ("T1_le10", "T2_11_20", "clicks", "impressions", "ctr_pct", "impression_weighted_position")} for loc in FILES}
    queue = build_queue(all_rows, args.date)
    now = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")
    recount = {
        "generated_at": now, "source_csv": str(raw_path.relative_to(ROOT)),
        "source_sha256": hashlib.sha256(raw_path.read_bytes()).hexdigest(),
        "window": requested_window_text, "requested_end_date": requested_end, "actual_data_end": actual_data_end,
        "effective_data_window": f'{manifest["requested_window"]["start_date"]}..{actual_data_end}',
        "actual_data_end_source": "gsc-bundle-manifest.json:dimensions.property.actual_data_end (cross-checked against property CSV last date and SHA-256)",
        "method": "Independent csv.DictReader recomputation; position=sum(position×impressions)/sum(impressions).",
        "joined_dimension_subset": summarize_raw(raw), "locales": raw_locale,
        "fixed_set_summary": fixed, "fixed_set_delta_vs_previous": deltas,
        "validation": "PASS: all raw-locale and fixed-set fields match query-page-analysis-summary.json; 126/213/12 unique queries preserved.",
        "limitations": [f"28-day rolling query×page subset, not {actual_data_end} single day or property total", "NO_VISIBLE_QUERY_ROW_NOT_ZERO", "GSC visibility is not inquiry/order/revenue", "en is a locale, not a country filter"],
    }
    queue_doc = {
        "schema_version": 1, "generated_at": now, "source_date": args.date,
        "source_window": requested_window_text, "requested_end_date": requested_end, "actual_data_end": actual_data_end,
        "effective_data_window": f'{manifest["requested_window"]["start_date"]}..{actual_data_end}',
        "actual_data_end_source": "gsc-bundle-manifest.json:dimensions.property.actual_data_end",
        "source_csv_sha256": manifest["csv_sha256"],
        "authority": "ANALYSIS_ONLY_NOT_EXECUTION_APPROVAL",
        "consumer_rule": "Classify by target-page row and cross-page row first. Observe only during freeze. One page/one variable per round; record action, evidence and retest date.",
        "counts": dict(Counter(x["action"] for x in queue)), "fixed_query_count": len(queue), "items": queue,
    }
    (asset / "independent-gsc-recount.json").write_text(json.dumps(recount, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (asset / "priority-action-queue.json").write_text(json.dumps(queue_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "fixed": fixed, "queue_counts": queue_doc["counts"], "items": len(queue)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
