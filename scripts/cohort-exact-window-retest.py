#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts/cohort-exact-window-retest.py — 非重叠等长 pre/post GSC 精确窗口复测引擎

为什么需要（2026-12-24 实测取证）:
  1. 既有 same-query-same-page-cohort.py 默认 baseline 是 docs/assets/<deployed_date>/gsc-query-page-28d.csv
     （滚动 28 天窗），与当前 28d 档重叠约 21–26 天；且其 D7 门只看 data_end >= 日历 D7 日期。
  2. GSC date 维度按 America/Los_Angeles（Pacific Time）切日，发布滞后约 2–3 天。2026-12-24 实抓
     请求到 12-23、实际数据末日 actual_data_end = 2026-12-22（相对上海日历日滞后 2 天）。
  3. 12-22 批次并非全部在 12-22 上线：7 个 P2-1b/P2-3 src 提交（1f754584/031e73dc/3d57624d 等）
     实际随 0dbdb735 于 2026-12-23 12:26:06(+08) 首次 push、CF 12:28:26(+08) 上线；且 00e4e6ec
     随 e87581ad 于 12-23 20:09:55(+08) 上线，又改动了 rush / books 分类 / stickers / food-boxes。
  4. 因此在日历 12-29/12-30 直接做「D7 判定」通常只有 4–6 个完整后测日，不是 7 个完整 PT 日。

本引擎铁律:
  - 后测起点 S = 最后一次触及该实验页面集合的 CF 上线完成时刻换算成 PT 后的「次一完整 PT 日历日」
    （--start-mode=batch 可只看 batch 自身 touch，不看 later_overlap；clean 默认最保守）。
  - pre 窗 = [S - N, S - 1]（N 个完整 PT 日），post 窗 = [S, S + N - 1]（N 个完整 PT 日），
    等长、首尾相接、零重叠；pre/post 窗长差 = 0，因此 lost-pair 展示质量比不受窗长差污染。
  - actual_data_end 只信 GSC API 实时 date 维度最大日期（并与本地同日 bundle 交叉取保守 min）。
    CLI --data-end 只能往下收窄，绝不能把 actual_data_end 往上伪造成日历日期。
  - 完整后测日不足 N 天：decision 恒为 MEASURE_INCOMPLETE_WINDOW（即使加 --allow-partial 也绝不
    输出方向判定，只给描述性原始统计）；不加 --allow-partial 时退出码 = 4（fail-closed）。
  - 决策词仅为 MEASURE_INCOMPLETE_WINDOW / INVALID / CHECK_ROUTING_LOSS / DIRECTION_IMPROVING /
    DIRECTION_DEGRADED / DIRECTION_MIXED；永不输出 SCALE（SCALE 只能 ZP-k3-review 人工签核）。

用法:
  python scripts/cohort-exact-window-retest.py --selftest
  python scripts/cohort-exact-window-retest.py --plan --plan-out docs/assets/2026-12-24/exact-d7-retest-plan.json
  python scripts/cohort-exact-window-retest.py --run --all --days 7            # 完整 7d 未齐 -> exit 4
  python scripts/cohort-exact-window-retest.py --run --experiment EXP-1222-EN-CATALOG-PDP --allow-partial

退出码: 0 = 完整窗口产出（或 --allow-partial 明示只读描述产出） / 2 = 参数、鉴权或 API 拉取失败 /
        3 = 双方法复算不一致或 property 日期缺口（INVALID） / 4 = 后测完整日未达 N 天（MEASURE_INCOMPLETE_WINDOW）
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import io
import json
import sys
from collections import defaultdict
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "scripts" / "cohort-exact-experiments.json"

UTC = timezone(timedelta(hours=0))
# Windows 上 Python zoneinfo 依赖外部 tzdata 包，车道解释器未必安装；用纯标准库美国 DST 规则精确计算 PT 偏移。
# 规则：3 月第 2 个周日 02:00 本地（= 10:00 UTC）进入 PDT(UTC-7)；11 月第 1 个周日 02:00 PDT（= 09:00 UTC）回到 PST(UTC-8)。
def _nth_weekday(year: int, month: int, weekday: int, n: int) -> date:
    d = date(year, month, 1)
    shift = (weekday - d.weekday()) % 7
    return d + timedelta(days=shift + 7 * (n - 1))


def pt_utc_offset_hours(utc_dt: datetime) -> int:
    if utc_dt.tzinfo is None:
        utc_dt = utc_dt.replace(tzinfo=UTC)
    u = utc_dt.astimezone(UTC)
    y = u.year
    dst_start = datetime.combine(_nth_weekday(y, 3, 6, 2), time(10, 0), tzinfo=UTC)
    dst_end = datetime.combine(_nth_weekday(y, 11, 6, 1), time(9, 0), tzinfo=UTC)
    return -7 if dst_start <= u < dst_end else -8


def utc_iso_to_pt(utc_iso: str) -> datetime:
    s = utc_iso.strip().replace("Z", "+00:00")
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    u = dt.astimezone(UTC)
    return (u + timedelta(hours=pt_utc_offset_hours(u))).replace(tzinfo=timezone(timedelta(hours=pt_utc_offset_hours(u))))


def first_full_pt_day_after(utc_iso: str) -> date:
    pt = utc_iso_to_pt(utc_iso)
    naive_time = pt.time().replace(tzinfo=None)
    if naive_time == time(0, 0, 0):
        return pt.date()
    return pt.date() + timedelta(days=1)


def compute_schedule(exp: dict, days: int = 7, start_mode: str = "clean") -> dict:
    if days < 1:
        raise ValueError("days must be >= 1")
    touches = exp["touches"]
    if start_mode == "batch":
        touches = [t for t in touches if t.get("kind", "batch") == "batch"]
    if not touches:
        raise ValueError(f"no touches for mode {start_mode} in {exp['id']}")
    last_touch = max(touches, key=lambda t: t["cf_completed_at_utc"])
    last_utc = last_touch["cf_completed_at_utc"]
    s = first_full_pt_day_after(last_utc)
    pre_start = s - timedelta(days=days)
    pre_end = s - timedelta(days=1)
    post_start = s
    post_end = s + timedelta(days=days - 1)
    batch_touches = [t for t in exp["touches"] if t.get("kind", "batch") == "batch"]
    batch_s = first_full_pt_day_after(max(batch_touches, key=lambda t: t["cf_completed_at_utc"])["cf_completed_at_utc"])
    last_utc_dt = datetime.fromisoformat(last_utc.replace("Z", "+00:00")).astimezone(UTC)
    return {
        "start_mode": start_mode,
        "window_days": days,
        "last_touch_label": last_touch["label"],
        "last_touch_cf_completed_at_utc": last_utc,
        "last_touch_live_at_pt": utc_iso_to_pt(last_utc).strftime("%Y-%m-%d %H:%M:%S %z"),
        "last_touch_live_at_shanghai": last_utc_dt.astimezone(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S +0800"),
        "batch_first_full_pt_day": batch_s.isoformat(),
        "first_full_post_pt_day": s.isoformat(),
        "pre_window_pt": {"start": pre_start.isoformat(), "end": pre_end.isoformat(), "days": days},
        "post_window_pt": {"start": post_start.isoformat(), "end": post_end.isoformat(), "days": days},
        "post_end_minus_pre_end_days": (post_end - pre_end).days,
        "projected_earliest_shanghai_data_ready_lag2": (post_end + timedelta(days=2)).isoformat(),
        "projected_earliest_shanghai_data_ready_lag3": (post_end + timedelta(days=3)).isoformat(),
        "projection_disclaimer": "lag2/lag3 日期是按 2026-12-24 实测滞后推算的最早到达日（非承诺）；正式判定只认执行当日 API 实测 actual_data_end。",
        "strategy_calendar_d7": exp.get("strategy_calendar_d7"),
    }


def full_post_days_available(post_start_iso: str, actual_data_end_iso: str) -> int:
    s = date.fromisoformat(post_start_iso)
    end = date.fromisoformat(actual_data_end_iso)
    return max(0, (end - s).days + 1)


def local_bundle_actual_end(run_date: date | None = None) -> str | None:
    d = run_date or date.today()
    p = ROOT / "docs" / "assets" / d.isoformat() / "gsc-bundle-manifest.json"
    if not p.exists():
        return None
    try:
        m = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    v = m.get("actual_data_end") or ((m.get("dimensions") or {}).get("property") or {}).get("actual_data_end")
    return v if isinstance(v, str) and len(v) == 10 else None


def resolve_effective_data_end(api_latest_date: str, local_bundle_end: str | None = None,
                               cli_data_end: str | None = None) -> tuple[str, bool]:
    """Return (effective_actual_data_end, cli_override_ignored_flag). Never raises data end above observed."""
    candidates = [date.fromisoformat(api_latest_date)]
    if local_bundle_end:
        candidates.append(date.fromisoformat(local_bundle_end))
    verified = min(candidates)
    ignored = False
    if cli_data_end:
        cli_d = date.fromisoformat(cli_data_end)
        if cli_d > verified:
            ignored = True
        else:
            verified = cli_d
    return verified.isoformat(), ignored


def _row_metrics(rows: list[dict]) -> dict:
    clk = sum(float(r["clicks"]) for r in rows)
    imp = sum(float(r["impressions"]) for r in rows)
    pos_im = sum(float(r["pos_im"]) for r in rows)
    return {
        "rows": len(rows),
        "clicks": round(clk, 4),
        "impressions": round(imp, 4),
        "ctr_pct": round(clk / imp * 100, 4) if imp else 0.0,
        "weighted_position": round(pos_im / imp, 4) if imp else None,
    }


def aggregate_records(records: list[dict], key_fn) -> dict:
    """Method A: aggregate records by key, then sum key aggregates (not row positions)."""
    buckets: dict = defaultdict(lambda: {"clicks": 0.0, "impressions": 0.0, "pos_im": 0.0})
    for r in records:
        b = buckets[key_fn(r)]
        b["clicks"] += float(r["clicks"])
        b["impressions"] += float(r["impressions"])
        b["pos_im"] += float(r["pos_im"])
    return {k: v for k, v in buckets.items()}


def agg_map_totals(m: dict) -> dict:
    rows = list(m.values())
    clk = sum(v["clicks"] for v in rows)
    imp = sum(v["impressions"] for v in rows)
    pos_im = sum(v["pos_im"] for v in rows)
    return {
        "clicks": round(clk, 4),
        "impressions": round(imp, 4),
        "weighted_position": round(pos_im / imp, 4) if imp else None,
    }


def _totals_agree(a: dict, b: dict) -> bool:
    if abs(a["clicks"] - b["clicks"]) > 0.01 or abs(a["impressions"] - b["impressions"]) > 0.01:
        return False
    pa, pb = a["weighted_position"], b["weighted_position"]
    if pa is None or pb is None:
        return pa is None and pb is None
    return abs(pa - pb) <= 0.0002


def compare_windows(pre_records: list[dict], post_records: list[dict],
                    pre_prop_dates: set[str] | None, post_prop_dates: set[str] | None,
                    pre_start: date, pre_end: date, post_start: date, post_end: date,
                    actual_data_end: str, days: int, allow_partial: bool,
                    watch_queries: list[str] | None = None,
                    page_records_pre: list[dict] | None = None,
                    page_records_post: list[dict] | None = None) -> dict:
    """Core pure comparison. pre_records/post_records are query×page daily rows with date/query/page/pos_im."""
    eff_end = date.fromisoformat(actual_data_end)
    post_days_avail = max(0, min((post_end - post_start).days + 1, (eff_end - post_start).days + 1))
    complete = eff_end >= post_end and (post_end - post_start).days + 1 == days
    window_status = "COMPLETE_DISJOINT_PRE_POST" if complete else "INCOMPLETE_POST_WINDOW"

    # Property date-gap check: every calendar day in windows (that is <= eff_end) must exist in global property date rows.
    prop_gap_dates: list[str] = []
    if pre_prop_dates is not None and post_prop_dates is not None:
        all_prop_dates = pre_prop_dates | post_prop_dates
        d = pre_start
        while d <= min(pre_end, eff_end):
            if d.isoformat() not in all_prop_dates:
                prop_gap_dates.append(d.isoformat())
            d += timedelta(days=1)
        d = post_start
        while d <= min(post_end, eff_end):
            if d.isoformat() not in all_prop_dates:
                prop_gap_dates.append(d.isoformat())
            d += timedelta(days=1)

    pre_pair = aggregate_records(pre_records, lambda r: (r["query"], r["page"]))
    post_pair = aggregate_records(post_records, lambda r: (r["query"], r["page"]))

    # Method A: sum pair aggregates; Method B: group raw records by query (or page), then sum query/page totals.
    pre_m_a = agg_map_totals({k: pre_pair[k] for k in sorted(set(pre_pair) & set(post_pair))})
    post_m_a = agg_map_totals({k: post_pair[k] for k in sorted(set(pre_pair) & set(post_pair))})
    coh_keys = sorted(set(pre_pair) & set(post_pair))
    pre_coh_recs = [r for r in pre_records if (r["query"], r["page"]) in set(coh_keys)]
    post_coh_recs = [r for r in post_records if (r["query"], r["page"]) in set(coh_keys)]
    pre_m_b = _row_metrics(pre_coh_recs)
    post_m_b = _row_metrics(post_coh_recs)
    methods_agree = _totals_agree(pre_m_a, pre_m_b) and _totals_agree(post_m_a, post_m_b)

    improved = degraded = flat = 0
    for k in coh_keys:
        b, c = pre_pair[k], post_pair[k]
        if not b["impressions"] or not c["impressions"]:
            flat += 1
            continue
        d_pos = c["pos_im"] / c["impressions"] - b["pos_im"] / b["impressions"]
        if d_pos <= -0.5:
            improved += 1
        elif d_pos >= 0.5:
            degraded += 1
        else:
            flat += 1

    pre_keys, post_keys = set(pre_pair), set(post_pair)
    lost_keys, added_keys = sorted(pre_keys - post_keys), sorted(post_keys - pre_keys)
    pre_all_tot = agg_map_totals(pre_pair)
    pre_all_rows_imp = sum(v["impressions"] for v in pre_pair.values())
    lost_imp = sum(pre_pair[k]["impressions"] for k in lost_keys)
    lost_mass_ratio = lost_imp / pre_all_rows_imp if pre_all_rows_imp else 0.0
    sig_base = [k for k in pre_keys if pre_pair[k]["impressions"] >= 5]
    sig_lost = [k for k in lost_keys if pre_pair[k]["impressions"] >= 5]
    sig_lost_ratio = len(sig_lost) / len(sig_base) if sig_base else 0.0
    routing_loss_signal = (lost_mass_ratio > 0.2) or (sig_lost_ratio > 0.2)

    # Page dimension totals (all queries incl. anonymized, no intersection filtering)
    p_pre_map = aggregate_records(page_records_pre or [], lambda r: r["page"])
    p_post_map = aggregate_records(page_records_post or [], lambda r: r["page"])
    page_pre_tot = _row_metrics(page_records_pre or [])
    page_post_tot = _row_metrics(page_records_post or [])
    page_pos_delta = (round(page_post_tot["weighted_position"] - page_pre_tot["weighted_position"], 4)
                      if page_pre_tot["weighted_position"] is not None and page_post_tot["weighted_position"] is not None else None)

    watch_out = {}
    for q in (watch_queries or []):
        pk = [k for k in pre_pair if k[0] == q]
        ck = [k for k in post_pair if k[0] == q]
        a = agg_map_totals({k: pre_pair[k] for k in pk}) if pk else None
        b = agg_map_totals({k: post_pair[k] for k in ck}) if ck else None
        watch_out[q] = {
            "pre_present_in_query_page_rows": bool(pk),
            "post_present_in_query_page_rows": bool(ck),
            "pre": a,
            "post": b,
            "position_delta_negative_is_better": (round(b["weighted_position"] - a["weighted_position"], 4)
                                                 if a and b and a["weighted_position"] is not None and b["weighted_position"] is not None else None),
            "note": None if (pk and ck) else "NO_VISIBLE_PAIR_IN_ONE_WINDOW_NOT_ZERO_DEMAND",
        }

    if prop_gap_dates:
        decision = "INVALID"
        reason = f"global property date series missing {len(prop_gap_dates)} expected dates: {prop_gap_dates[:5]}"
        decision_grade = False
    elif not methods_agree:
        decision = "INVALID"
        reason = "two recount methods disagree; do not read direction"
        decision_grade = False
    elif not complete:
        decision = "MEASURE_INCOMPLETE_WINDOW"
        reason = (f"post full PT days available = {post_days_avail}/{days} at verified actual_data_end {actual_data_end}; "
                  f"need actual_data_end >= {post_end.isoformat()} before reading any direction")
        decision_grade = False
    elif routing_loss_signal:
        decision = "CHECK_ROUTING_LOSS"
        reason = (f"matched-length windows but impression-weighted lost mass {lost_mass_ratio:.1%} / "
                  f"significant lost ratio {sig_lost_ratio:.1%} exceeds 20%; check page routing before reading direction")
        decision_grade = False
    else:
        decision_grade = True
        if page_pos_delta is not None and page_pos_delta <= -0.5 and improved >= degraded:
            decision = "DIRECTION_IMPROVING"
            reason = f"page weighted position improved by {page_pos_delta} ({improved} pair improved / {degraded} degraded); direction only, not SCALE"
        elif page_pos_delta is not None and page_pos_delta >= 0.5 and degraded >= improved:
            decision = "DIRECTION_DEGRADED"
            reason = f"page weighted position degraded by {page_pos_delta} ({improved} improved / {degraded} degraded); pause further stacking and recheck intent"
        else:
            decision = "DIRECTION_MIXED"
            reason = f"mixed page/pair signals (pos delta {page_pos_delta}, {improved}/{degraded}/{flat})"

    return {
        "window_status": window_status,
        "decision": decision,
        "decision_grade_direction_only": decision_grade,
        "scale_allowed": False,
        "requires_k3_signoff_for_any_scale": True,
        "reason": reason,
        "actual_data_end": actual_data_end,
        "full_post_pt_days_available": post_days_avail,
        "full_post_pt_days_required": days,
        "missing_full_post_pt_days": max(0, days - post_days_avail),
        "pre_days": (pre_end - pre_start).days + 1,
        "post_window_defined_days": (post_end - post_start).days + 1,
        "windows_disjoint_and_equal_length": (post_start - pre_end).days == 1 and (pre_end - pre_start).days == (post_end - post_start).days,
        "methods_agree": methods_agree,
        "property_date_gap_count": len(prop_gap_dates),
        "property_date_gaps_sample": prop_gap_dates[:10],
        "page_metrics_all_queries": {"pre": page_pre_tot, "post": page_post_tot,
                                     "position_delta_negative_is_better": page_pos_delta,
                                     "ctr_delta_pp": round(page_post_tot["ctr_pct"] - page_pre_tot["ctr_pct"], 4)},
        "page_metrics_by_url": {
            u: {"pre": _row_metrics([r for r in (page_records_pre or []) if r["page"] == u]),
                "post": _row_metrics([r for r in (page_records_post or []) if r["page"] == u])}
            for u in sorted(set(list(p_pre_map) + list(p_post_map)))
        },
        "query_page_cohort_intersection": {
            "pairs": len(coh_keys), "pre": pre_m_a, "post": post_m_a,
            "direction_counts": {"improved": improved, "degraded": degraded, "flat": flat},
        },
        "pair_churn_matched_window": {
            "pre_unique_pairs": len(pre_keys), "post_unique_pairs": len(post_keys),
            "lost_pairs": len(lost_keys), "added_pairs": len(added_keys),
            "lost_impression_mass_ratio": round(lost_mass_ratio, 4),
            "significant_lost_ratio": round(sig_lost_ratio, 4),
            "routing_loss_signal": routing_loss_signal,
            "window_mismatch_present": False,
            "pre_all_selected_query_page_sums": pre_all_tot,
            "note": "pre/post 等长且均为完整 PT 日；lost/added 只作结构变化参考，绝不把新增行算作同词同对增长",
        },
        "watch_queries": watch_out,
    }


# ---------------- Live GSC API layer ----------------

def _load_fetcher():
    spec = importlib.util.spec_from_file_location("zp_fetch_gsc_data", str(ROOT / "scripts" / "fetch_gsc_data.py"))
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def api_query(client, site_url: str, start: date, end: date, dimensions: list[str],
              page_url: str | None = None) -> list[dict]:
    body = {
        "startDate": start.isoformat(),
        "endDate": end.isoformat(),
        "dimensions": dimensions,
        "rowLimit": 25000,
        "startRow": 0,
        "type": "web",
    }
    if page_url:
        body["dimensionFilterGroups"] = [{
            "groupType": "and",
            "filters": [{"dimension": "page", "operator": "equals", "expression": page_url}],
        }]
        body["aggregationType"] = "byPage"
    out: list[dict] = []
    while True:
        resp = client.searchanalytics().query(siteUrl=site_url, body=body).execute()
        rows = resp.get("rows", [])
        out.extend(rows)
        if len(rows) < body["rowLimit"]:
            break
        body["startRow"] += len(rows)
    return out


def write_csv_rows(path: Path, rows: list[dict], kind: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        if kind == "date_page":
            w.writerow(["date", "page", "clicks", "impressions", "position"])
            for r in rows:
                w.writerow([r["date"], r["page"], r["clicks"], r["impressions"], f"{r['pos_im'] / r['impressions']:.4f}" if r["impressions"] else "0"])
        else:
            w.writerow(["date", "query", "page", "clicks", "impressions", "position"])
            for r in rows:
                w.writerow([r["date"], r["query"], r["page"], r["clicks"], r["impressions"], f"{r['pos_im'] / r['impressions']:.4f}" if r["impressions"] else "0"])


def parse_api_rows(raw: list[dict], kind: str, fixed_url: str | None = None) -> list[dict]:
    out = []
    for r in raw:
        keys = r.get("keys", [])
        imp = float(r.get("impressions", 0))
        pos = float(r.get("position", 0))
        if kind == "date":
            out.append(keys[0])
        elif kind == "date_page":
            out.append({"date": keys[0], "page": fixed_url or keys[1], "clicks": float(r.get("clicks", 0)),
                        "impressions": imp, "pos_im": pos * imp})
        else:
            out.append({"date": keys[0], "query": keys[1], "page": fixed_url or keys[2], "clicks": float(r.get("clicks", 0)),
                        "impressions": imp, "pos_im": pos * imp})
    return out


def run_live(exps: list[dict], days: int, start_mode: str, allow_partial: bool,
             cli_data_end: str | None, out_dir: Path) -> tuple[list[dict], int]:
    fetcher = _load_fetcher()
    env = fetcher.load_env()
    ok, info, key_path, site_url = fetcher.ensure_auth(env)
    if not ok:
        print(f"[exact-retest] AUTH FAIL: {info}", file=sys.stderr)
        return [], 2
    try:
        client = fetcher.build_client(key_path, info)
        today_local = date.today()
        date_rows_raw = api_query(client, site_url, today_local - timedelta(days=12), today_local, ["date"])
        prop_latest_dates = sorted(set(parse_api_rows(date_rows_raw, "date")))
        if not prop_latest_dates:
            print("[exact-retest] API returned zero property date rows in last 12 days", file=sys.stderr)
            return [], 2
        api_latest = prop_latest_dates[-1]
        local_bundle_end = local_bundle_actual_end()
        eff_actual_end, cli_ignored = resolve_effective_data_end(api_latest, local_bundle_end, cli_data_end)
        # Fetch global property dates spanning all needed pre windows up to eff_actual_end for date-gap integrity check.
        min_pre_start = min(date.fromisoformat(compute_schedule(e, days, start_mode)["pre_window_pt"]["start"]) for e in exps)
        global_date_rows = api_query(client, site_url, min_pre_start, date.fromisoformat(eff_actual_end), ["date"])
        all_prop_dates = set(parse_api_rows(global_date_rows, "date"))
        print(f"[exact-retest] API latest date={api_latest}, local bundle end={local_bundle_end}, "
              f"effective actual_data_end={eff_actual_end}, cli_override_ignored={cli_ignored}")
    except Exception as e:
        print(f"[exact-retest] initial GSC API call failed: {type(e).__name__}: {e}", file=sys.stderr)
        return [], 2

    results = []
    worst_exit = 0
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "generated_at_local": datetime.now(timezone(timedelta(hours=8))).isoformat(),
        "timezone": "America/Los_Angeles (PT) for date buckets",
        "api_latest_date": api_latest,
        "local_bundle_actual_data_end": local_bundle_end,
        "actual_data_end": eff_actual_end,
        "cli_data_end_override_ignored_above_actual": cli_ignored,
        "days": days,
        "start_mode": start_mode,
        "allow_partial": allow_partial,
    }

    for exp in exps:
        sched = compute_schedule(exp, days, start_mode)
        pre_start, pre_end = date.fromisoformat(sched["pre_window_pt"]["start"]), date.fromisoformat(sched["pre_window_pt"]["end"])
        post_start, post_end = date.fromisoformat(sched["post_window_pt"]["start"]), date.fromisoformat(sched["post_window_pt"]["end"])
        eff_end_d = date.fromisoformat(eff_actual_end)
        # Fetch post up to min(defined post_end, eff_actual_end); if eff_actual_end < post_start, no post rows exist.
        fetch_post_end = min(post_end, eff_end_d)
        pre_qxp, post_qxp, pre_pg, post_pg = [], [], [], []
        try:
            for url in exp["page_urls"]:
                pre_qxp += parse_api_rows(api_query(client, site_url, pre_start, pre_end, ["date", "query", "page"], url), "qxp", url)
                pre_pg += parse_api_rows(api_query(client, site_url, pre_start, pre_end, ["date", "page"], url), "date_page", url)
                if fetch_post_end >= post_start:
                    post_qxp += parse_api_rows(api_query(client, site_url, post_start, fetch_post_end, ["date", "query", "page"], url), "qxp", url)
                    post_pg += parse_api_rows(api_query(client, site_url, post_start, fetch_post_end, ["date", "page"], url), "date_page", url)
        except Exception as e:
            print(f"[exact-retest] {exp['id']} API fetch failed: {type(e).__name__}: {e}", file=sys.stderr)
            worst_exit = max(worst_exit, 2)
            continue

        core = compare_windows(
            pre_qxp, post_qxp, all_prop_dates, all_prop_dates,
            pre_start, pre_end, post_start, post_end,
            eff_actual_end, days, allow_partial, exp.get("watch_queries"),
            pre_pg, post_pg,
        )
        res = {
            "experiment": exp["id"],
            "title": exp["title"],
            "locale": exp["locale"],
            "page_urls": exp["page_urls"],
            "schedule": sched,
            "actual_data_end_meta": dict(manifest),
            "scope": "DISJOINT_MATCHED_WINDOW_PAGE_AND_QUERY_PAGE_NOT_CAUSAL",
            "multi_variable_confounders": exp.get("confounders", []),
            **core,
        }
        if core["decision"] in ("INVALID",) :
            worst_exit = max(worst_exit, 3)
        elif core["decision"] == "MEASURE_INCOMPLETE_WINDOW" and not allow_partial:
            worst_exit = max(worst_exit, 4)

        write_csv_rows(out_dir / f"{exp['id']}-pre-qxp.csv", pre_qxp, "qxp")
        write_csv_rows(out_dir / f"{exp['id']}-post-qxp.csv", post_qxp, "qxp")
        write_csv_rows(out_dir / f"{exp['id']}-pre-page.csv", pre_pg, "date_page")
        write_csv_rows(out_dir / f"{exp['id']}-post-page.csv", post_pg, "date_page")
        (out_dir / f"{exp['id']}.json").write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        results.append(res)
        print(f"[exact-retest] {exp['id']}: {core['decision']} | post full days {core['full_post_pt_days_available']}/"
              f"{core['full_post_pt_days_required']} (S={sched['first_full_post_pt_day']}) | {core['reason'][:120]}")

    (out_dir / "summary.json").write_text(json.dumps({
        "manifest": manifest,
        "summary": [{"experiment": r["experiment"], "decision": r["decision"], "window_status": r["window_status"],
                     "full_post_days_available": r["full_post_pt_days_available"],
                     "first_full_post_pt_day": r["schedule"]["first_full_post_pt_day"],
                     "page_pos_delta": r["page_metrics_all_queries"]["position_delta_negative_is_better"]} for r in results],
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return results, worst_exit


def selftest() -> int:
    checks = []
    def ck(name, cond):
        checks.append((name, bool(cond)))

    # 1. PST/PDT DST math (pure stdlib)
    ck("dec_is_pst_minus8", pt_utc_offset_hours(datetime(2026, 12, 22, 10, tzinfo=UTC)) == -8)
    ck("jul_is_pdt_minus7", pt_utc_offset_hours(datetime(2026, 7, 1, 10, tzinfo=UTC)) == -7)
    ck("dst_start_boundary", pt_utc_offset_hours(datetime(2026, 3, 8, 9, 59, tzinfo=UTC)) == -8
       and pt_utc_offset_hours(datetime(2026, 3, 8, 10, 0, tzinfo=UTC)) == -7)
    ck("dst_end_boundary", pt_utc_offset_hours(datetime(2026, 11, 1, 8, 59, tzinfo=UTC)) == -7
       and pt_utc_offset_hours(datetime(2026, 11, 1, 9, 0, tzinfo=UTC)) == -8)

    # 2. UTC -> PT date rollover & first full PT day (regression against Shanghai-date assumption)
    ck("catalog_push_pt_still_dec21", utc_iso_to_pt("2026-12-22T04:53:48Z").strftime("%Y-%m-%d %H:%M") == "2026-12-21 20:53")
    ck("catalog_first_full_pt_day_dec22", first_full_pt_day_after("2026-12-22T04:53:48Z") == date(2026, 12, 22))
    ck("calendar_pdp_first_full_pt_day_dec23", first_full_pt_day_after("2026-12-22T10:25:09Z") == date(2026, 12, 23))

    reg = json.loads(REGISTRY.read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in reg["experiments"]}
    b_clean = compute_schedule(by_id["EXP-1222-BOOKS-HUB-ZH"], 7, "clean")
    b_batch = compute_schedule(by_id["EXP-1222-BOOKS-HUB-ZH"], 7, "batch")
    ck("books_clean_vs_batch_start", b_batch["first_full_post_pt_day"] == "2026-12-22" and b_clean["first_full_post_pt_day"] == "2026-12-24")
    p_batch = compute_schedule(by_id["EXP-1223-DEFERRED-POSTERS-HUB-ZH"], 7, "batch")
    ck("posters_deferred_push_batch_start_is_dec23", p_batch["first_full_post_pt_day"] == "2026-12-23")
    ck("disjoint_adjacent_equal_windows", b_clean["windows_disjoint_and_equal_length"] if "windows_disjoint_and_equal_length" in b_clean else
       (date.fromisoformat(b_clean["post_window_pt"]["start"]) - date.fromisoformat(b_clean["pre_window_pt"]["end"])).days == 1)

    # 3. CLI data-end can never forge a later actual_data_end
    eff, ignored = resolve_effective_data_end("2026-12-27", "2026-12-26", "2026-12-29")
    ck("cli_cannot_forge_actual_data_end", eff == "2026-12-26" and ignored is True)
    eff2, ignored2 = resolve_effective_data_end("2026-12-27", None, "2026-12-25")
    ck("cli_can_narrow_conservatively", eff2 == "2026-12-25" and ignored2 is False)

    # 4. Complete vs incomplete fixtures: partial must NEVER emit direction even with allow_partial=True
    url = "https://zprintpro.com/zh-hk/product/custom-calendars/"
    def mkrecs(start_d, n_days, pos_base, with_lost=False):
        rows, prows = [], []
        for d_off in range(n_days):
            ds = (start_d + timedelta(days=d_off)).isoformat()
            prows.append({"date": ds, "page": url, "clicks": 1.0, "impressions": 10.0, "pos_im": pos_base * 10})
            rows.append({"date": ds, "query": "月曆印刷", "page": url, "clicks": 1.0, "impressions": 10.0, "pos_im": pos_base * 10})
            if with_lost and d_off == 0:
                rows.append({"date": ds, "query": "消失词", "page": url, "clicks": 0.0, "impressions": 2.0, "pos_im": 50 * 2})
        return rows, prows

    s = date(2026, 12, 23)
    pre_start = s - timedelta(days=7)
    pre_end = s - timedelta(days=1)
    post_end = s + timedelta(days=6)
    pre_q, pre_p = mkrecs(pre_start, 7, 20.0, with_lost=True)
    post_q_full, post_p_full = mkrecs(s, 7, 10.0)
    all_dates = {(pre_start + timedelta(days=i)).isoformat() for i in range(7)} | {(s + timedelta(days=i)).isoformat() for i in range(7)}

    r_part = compare_windows(pre_q, post_q_full[:4], all_dates, all_dates, pre_start, pre_end, s, post_end,
                             (s + timedelta(days=3)).isoformat(), 7, False, ["月曆印刷"], pre_p, post_p_full[:4])
    r_part_allow = compare_windows(pre_q, post_q_full[:4], all_dates, all_dates, pre_start, pre_end, s, post_end,
                                   (s + timedelta(days=3)).isoformat(), 7, True, ["月曆印刷"], pre_p, post_p_full[:4])
    ck("incomplete_never_emits_direction_even_with_allow_partial",
       r_part["decision"] == "MEASURE_INCOMPLETE_WINDOW" and r_part_allow["decision"] == "MEASURE_INCOMPLETE_WINDOW"
       and r_part_allow["decision_grade_direction_only"] is False and r_part_allow["scale_allowed"] is False)
    ck("incomplete_counts_exact_available_full_days", r_part["full_post_pt_days_available"] == 4 and r_part["missing_full_post_pt_days"] == 3)

    # Drop a date from PAGE filtered rows (0 impressions day omitted by API): must still be complete if global property has that date!
    post_q_sparse = [r for r in post_q_full if r["date"] != s.isoformat()]
    post_p_sparse = [r for r in post_p_full if r["date"] != s.isoformat()]
    r_sparse = compare_windows(pre_q, post_q_sparse, all_dates, all_dates, pre_start, pre_end, s, post_end,
                               post_end.isoformat(), 7, False, ["月曆印刷"], pre_p, post_p_sparse)
    ck("page_zero_impression_day_omission_not_false_incomplete", r_sparse["window_status"] == "COMPLETE_DISJOINT_PRE_POST" and r_sparse["decision"] == "DIRECTION_IMPROVING")

    # Property-wide missing date in complete window -> INVALID
    gap_dates = set(all_dates)
    gap_dates.discard(s.isoformat())
    r_gap = compare_windows(pre_q, post_q_full, gap_dates, gap_dates, pre_start, pre_end, s, post_end,
                            post_end.isoformat(), 7, False, [], pre_p, post_p_full)
    ck("property_date_gap_is_invalid", r_gap["decision"] == "INVALID" and r_gap["property_date_gap_count"] == 1)

    # Method B mismatch detection via forged inconsistent recs check (compare recs with NaN-free but altered totals)
    bad_post_q = [dict(r) for r in post_q_full]
    bad_post_q[0]["impressions"] += 1  # page_records left unchanged -> page vs qxp not compared in methods_agree; verify pair agg vs direct agree on normal
    ck("methods_agree_on_clean_fixture", r_sparse["methods_agree"] is True)
    ck("lost_pair_reported_with_zero_window_mismatch", r_sparse["pair_churn_matched_window"]["lost_pairs"] == 1 and r_sparse["pair_churn_matched_window"]["window_mismatch_present"] is False)
    ck("scale_never_allowed_by_script", r_sparse["scale_allowed"] is False and r_sparse["requires_k3_signoff_for_any_scale"] is True)
    ck("full_post_days_arithmetic", full_post_days_available("2026-12-23", "2026-12-29") == 7 and full_post_days_available("2026-12-23", "2026-12-27") == 5)

    ok = all(v for _, v in checks)
    for n, v in checks:
        print(f"[selftest] {'PASS' if v else 'FAIL'} {n}")
    print(json.dumps({"status": "PASS" if ok else "FAIL", "passed": sum(1 for _, v in checks if v), "total": len(checks)}))
    return 0 if ok else 1


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            try:
                s.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass
    ap = argparse.ArgumentParser(description="Non-overlapping equal-length PT-window GSC cohort retest")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--plan", action="store_true", help="offline schedule plan from registry (no API calls)")
    ap.add_argument("--plan-out", type=Path, help="write plan JSON to this path")
    ap.add_argument("--run", action="store_true", help="fetch GSC API live and evaluate windows")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--experiment", action="append", default=[], help="experiment id (repeatable or comma-separated)")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--start-mode", choices=["clean", "batch"], default="clean")
    ap.add_argument("--allow-partial", action="store_true",
                    help="allow exit 0 on incomplete window for data-supply inspection; decision STILL stays MEASURE_INCOMPLETE_WINDOW")
    ap.add_argument("--data-end", help="optional conservative upper bound on data end (cannot exceed verified API/bundle actual_data_end)")
    ap.add_argument("--out-dir", type=Path, help="default .hermes/reports/exact-retest-YYYY-MM-DD")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    reg = json.loads(REGISTRY.read_text(encoding="utf-8"))
    all_exps = reg["experiments"]
    if args.plan:
        bundle_end = local_bundle_actual_end()
        plans = []
        for e in all_exps:
            s = compute_schedule(e, args.days, args.start_mode)
            avail = full_post_days_available(s["first_full_post_pt_day"], bundle_end) if bundle_end else None
            plans.append({
                "experiment": e["id"], "locale": e["locale"], "page_urls": e["page_urls"],
                "strategy_calendar_d7": e.get("strategy_calendar_d7"),
                "batch_first_full_pt_day": s["batch_first_full_pt_day"],
                "clean_first_full_post_pt_day": s["first_full_post_pt_day"],
                "post_window_pt": s["post_window_pt"], "pre_window_pt": s["pre_window_pt"],
                "last_touch_shanghai": s["last_touch_live_at_shanghai"], "last_touch_pt": s["last_touch_live_at_pt"],
                "projected_earliest_data_ready_lag2": s["projected_earliest_shanghai_data_ready_lag2"],
                "projected_earliest_data_ready_lag3": s["projected_earliest_shanghai_data_ready_lag3"],
                "full_post_days_available_at_local_bundle_end": avail,
                "local_bundle_actual_data_end": bundle_end,
                "ready_at_local_bundle_end_for_full_Nd": (avail is not None and avail >= args.days),
            })
        payload = {
            "generated_for_plan_only": True,
            "local_bundle_actual_data_end": bundle_end,
            "days": args.days, "start_mode": args.start_mode,
            "rule": "日历 D7 到期 ≠ GSC 已满 N 个完整后测 PT 日；正式判定只认执行当日 API actual_data_end >= post_window.end",
            "plans": plans,
        }
        text = json.dumps(payload, ensure_ascii=False, indent=2)
        if args.plan_out:
            args.plan_out.parent.mkdir(parents=True, exist_ok=True)
            args.plan_out.write_text(text + "\n", encoding="utf-8")
            print(f"[plan] written {args.plan_out}")
        print(f"{'experiment':34} {'calD7':11} {'batchS':11} {'cleanS':11} {'postEnd':11} {'availN':6} {'ready':5} {'lag2Ready'}")
        for p in plans:
            print(f"{p['experiment']:34} {str(p['strategy_calendar_d7']):11} {p['batch_first_full_pt_day']:11} "
                  f"{p['clean_first_full_post_pt_day']:11} {p['post_window_pt']['end']:11} "
                  f"{str(p['full_post_days_available_at_local_bundle_end']):6} {str(p['ready_at_local_bundle_end_for_full_Nd']):5} {p['projected_earliest_data_ready_lag2']}")
        return 0

    if args.run:
        ids = [x for item in args.experiment for x in item.split(",") if x.strip()]
        if args.all:
            chosen = all_exps
        elif ids:
            wanted = set(ids)
            chosen = [e for e in all_exps if e["id"] in wanted]
            missing = wanted - {e["id"] for e in chosen}
            if missing:
                print(f"[exact-retest] unknown experiment ids: {sorted(missing)}", file=sys.stderr)
                return 2
        else:
            print("[exact-retest] pass --all or --experiment <id>", file=sys.stderr)
            return 2
        out_dir = args.out_dir or (ROOT / ".hermes" / "reports" / f"exact-retest-{date.today().isoformat()}")
        _results, code = run_live(chosen, args.days, args.start_mode, args.allow_partial, args.data_end, out_dir)
        print(f"[exact-retest] results written under {out_dir}")
        return code

    print("[exact-retest] choose --selftest, --plan or --run", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
