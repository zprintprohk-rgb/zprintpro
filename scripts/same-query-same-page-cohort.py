#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts/same-query-same-page-cohort.py -- 固定同词同页复测引擎 (ZP-20261213-P1-007 / P0-003 / P0-007)

为什么需要:
  战略 §11.3 明确「12-08 到 12-12 的同词同页变化只能描述、不能判因果」; §11.4 又要求
  「同批出现 title/meta/正文/内链多个变量 -> 只判方向」。但每次手搓一份对比 CSV,
  口径（哪些 pair 算同一对、位次怎么合、新行怎么排除）都会漂移, 于是同一实验两次复测
  可以得出不同结论。本引擎把口径写死成代码: 冻结 cohort -> 逐 pair 增量 -> 加权聚合 ->
  方向判定 -> 决策词, 并强制「SCALE 只能由 ZP-k3-review 签」。

口径 (与 scripts/cohort-experiments.json 的 caliber_rules 一致):
  1. cohort = 基线档与当前档都存在的 (query, page) 对, 且属本实验 locale + page 集合;
     新行不参与增量; 消失的行单列 LOST_PAIR, 绝不当改善。
  2. 位次 = Σ(position×impressions)/Σimpressions (两侧各算一次), 不是行平均。
  3. 数据窗 = 当前档实际数据末日 - 部署日; < D7 一律 MEASURE。
  4. 多变量批次 (variables_changed >= 2 或 confounders >= 2) 只出方向, 不出单变量因果。
  5. 决策词只有 MEASURE / HOLD / FIX_SIGNAL / STOP_SIGNAL; SCALE 需 k3 签字。

用法:
  python scripts/same-query-same-page-cohort.py --experiment EXP-1208-HUB-4 \
      --baseline docs/assets/2026-12-08/gsc-query-page-28d.csv \
      --current  docs/assets/2026-12-13/gsc-query-page-28d.csv
  python scripts/same-query-same-page-cohort.py --all --current docs/assets/2026-12-13/gsc-query-page-28d.csv
  python scripts/same-query-same-page-cohort.py --selftest

退出码: 0 = 产出 / 2 = 参数或输入无效 / 3 = 双方法复算不一致 (INVALID)
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "scripts" / "cohort-experiments.json"
OUTDIR = ROOT / ".hermes" / "reports"

Q_KEYS = ("热门查询", "熱門查詢", "query")
P_KEYS = ("页面", "頁面", "page")
C_KEYS = ("点击次数", "點擊次數", "clicks")
I_KEYS = ("展示", "impression", "impressions")
POS_KEYS = ("排名", "position")


def pick(row: dict, keys: tuple[str, ...]) -> str:
    for k in keys:
        if k in row and row[k] not in (None, ""):
            return str(row[k]).strip()
    return ""


def load_pairs(path: Path) -> dict[tuple[str, str], dict]:
    """(query, page) -> {clicks, impressions, position}; duplicates are summed, not overwritten."""
    out: dict[tuple[str, str], dict] = {}
    with io.open(path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            q, p = pick(r, Q_KEYS), pick(r, P_KEYS)
            if not q or not p:
                continue
            try:
                c = float(pick(r, C_KEYS) or 0)
                i = float(pick(r, I_KEYS) or 0)
                pos = float(pick(r, POS_KEYS) or 0)
            except ValueError:
                continue
            cur = out.setdefault((q, p), {"clicks": 0.0, "impressions": 0.0, "pos_im": 0.0})
            cur["clicks"] += c
            cur["impressions"] += i
            cur["pos_im"] += pos * i
    for v in out.values():
        v["position"] = round(v["pos_im"] / v["impressions"], 4) if v["impressions"] else None
    return out


def weighted_position(pairs: dict) -> float | None:
    imp = sum(v["impressions"] for v in pairs.values())
    pos_im = sum(v["pos_im"] for v in pairs.values())
    return round(pos_im / imp, 4) if imp else None


def aggregate(pairs: dict) -> dict:
    imp = sum(v["impressions"] for v in pairs.values())
    clk = sum(v["clicks"] for v in pairs.values())
    return {
        "pairs": len(pairs),
        "clicks": round(clk, 4),
        "impressions": round(imp, 4),
        "ctr_pct": round(clk / imp * 100, 4) if imp else 0.0,
        "weighted_position": weighted_position(pairs),
    }


def recalc_by_query(pairs: dict) -> dict:
    """Method B: aggregate by query first, then sum — independent of the per-pair loop."""
    by_q: dict[str, dict] = {}
    for (q, _p), v in pairs.items():
        a = by_q.setdefault(q, {"clicks": 0.0, "impressions": 0.0, "pos_im": 0.0})
        a["clicks"] += v["clicks"]
        a["impressions"] += v["impressions"]
        a["pos_im"] += v["pos_im"]
    imp = sum(a["impressions"] for a in by_q.values())
    clk = sum(a["clicks"] for a in by_q.values())
    pos_im = sum(a["pos_im"] for a in by_q.values())
    return {
        "queries": len(by_q),
        "clicks": round(clk, 4),
        "impressions": round(imp, 4),
        "weighted_position": round(pos_im / imp, 4) if imp else None,
    }


def data_end_from_bundle(current: Path) -> str | None:
    """Read the sibling bundle manifest for the real data end (GSC publication lag)."""
    manifest = current.parent / "gsc-bundle-manifest.json"
    try:
        with io.open(manifest, encoding="utf-8") as fh:
            m = json.load(fh)
        return m.get("actual_data_end") or (m.get("effective_data_window") or {}).get("end_date")
    except (OSError, ValueError):
        return None


def run_experiment(exp: dict, base_pairs: dict, cur_pairs: dict, data_end: date, d7: date,
                   pre_days: int | None = None) -> dict:
    pats = exp["page_patterns"]
    def keep(kv):
        _q, page = kv[0]
        return page.startswith(f"https://zprintpro.com/{exp['locale']}/") and any(pat in page for pat in pats)

    base_sel = {k: v for k, v in base_pairs.items() if keep((k, v))}
    cur_sel = {k: v for k, v in cur_pairs.items() if keep((k, v))}
    cohort = sorted(set(base_sel) & set(cur_sel))
    lost = sorted(set(base_sel) - set(cur_sel))
    added = sorted(set(cur_sel) - set(base_sel))

    rows = []
    improved = degraded = flat = 0
    for key in cohort:
        b, c = base_sel[key], cur_sel[key]
        d_imp = round(c["impressions"] - b["impressions"], 4)
        d_pos = (round(c["position"] - b["position"], 4)
                 if b["position"] is not None and c["position"] is not None else None)
        tag = "FLAT"
        if d_pos is not None:
            if d_pos <= -0.5:
                tag = "IMPROVED"; improved += 1
            elif d_pos >= 0.5:
                tag = "DEGRADED"; degraded += 1
            else:
                flat += 1
        else:
            flat += 1
        rows.append({"query": key[0], "page": key[1],
                     "impressions_base": b["impressions"], "impressions_cur": c["impressions"],
                     "impressions_delta": d_imp,
                     "position_base": b["position"], "position_cur": c["position"],
                     "position_delta_negative_is_better": d_pos, "tag": tag})

    a_base, a_cur = aggregate({k: base_sel[k] for k in cohort}), aggregate({k: cur_sel[k] for k in cohort})
    b_base, b_cur = recalc_by_query({k: base_sel[k] for k in cohort}), recalc_by_query({k: cur_sel[k] for k in cohort})

    def same(x, y):
        return (abs(x["clicks"] - y["clicks"]) < 0.01 and abs(x["impressions"] - y["impressions"]) < 0.01
                and abs((x["weighted_position"] or 0) - (y["weighted_position"] or 0)) < 0.0001)

    methods_agree = same(a_base, b_base) and same(a_cur, b_cur)

    window_days = (data_end - date.fromisoformat(exp["deployed_date"])).days
    multi_variable = len(exp.get("variables_changed") or []) >= 2 or len(exp.get("confounders") or []) >= 2
    lost_ratio = len(lost) / max(1, len(base_sel))

    # 2026-12-17 修复（D7 实测发现）: pre 28d vs post 8d 的「消失对」= 窗长差产物, 不是路由退化。
    # 例: 12-17 D7 干净 pre/post -> lost 40/74 (54%) -> 假 FIX_SIGNAL, 把 23 改善/10 恶化 的方向读掉。
    # 规则: 只有当 pre 与 post 窗长匹配 (<=20% 差) 时, lost_pairs 才能触发 FIX_SIGNAL;
    #       不匹配时 lost 只作信息字段, 决策按方向逻辑走, 并在 reason 里明确标注不可靠。
    post_days = window_days + 1  # inclusive: deploy day .. data_end
    deploy_minus_one = date.fromordinal(date.fromisoformat(exp["deployed_date"]).toordinal() - 1).isoformat()
    window_mismatch = pre_days is not None and abs(pre_days - post_days) > max(1, 0.2 * post_days)
    # 2026-12-17 第二层修复: 即使窗长匹配, raw lost 计数仍被 1-impression 的噪声对主导
    # (实测 matched 8d/8d: 21/48 消失, 其中 16 对 pre 只有 1 次展示; 展示加权消失质量仅 ~7%).
    # 用两个抗噪指标判 FIX_SIGNAL: (a) 展示加权消失质量 >20%, (b) pre>=5 展示的显著对消失 >20%.
    base_imp_total = sum(v["impressions"] for v in base_sel.values())
    lost_imp_total = sum(base_sel[k]["impressions"] for k in lost)
    lost_mass_ratio = (lost_imp_total / base_imp_total) if base_imp_total else 0.0
    sig_base = [k for k, v in base_sel.items() if v["impressions"] >= 5]
    sig_lost = [k for k in lost if base_sel[k]["impressions"] >= 5]
    sig_lost_ratio = (len(sig_lost) / len(sig_base)) if sig_base else 0.0
    routing_loss_signal = (lost_mass_ratio > 0.2) or (sig_lost_ratio > 0.2)
    lost_unreliable = bool(window_mismatch and lost_ratio > 0.2)

    if not methods_agree:
        decision = "INVALID"
        reason = "two recount methods disagree; fix the parse before reading any direction"
    elif data_end < d7 or window_days < 7:
        decision = "MEASURE"
        reason = (f"pre-D7 window: data end {data_end} vs D7 {d7} ({window_days}d after deploy); "
                  f"no decision-grade direction before D7")
    elif routing_loss_signal and not window_mismatch:
        decision = "FIX_SIGNAL"
        reason = (f"routing-loss signal: impression-weighted lost mass {lost_mass_ratio:.0%} "
                  f"({lost_imp_total:.0f}/{base_imp_total:.0f} imps), significant lost pairs {len(sig_lost)}/{len(sig_base)} "
                  f"(baseline >=5 imps); check routing/indexation before any direction claim")
    elif improved > degraded * 1.5 and improved >= 3:
        decision = "HOLD"
        reason = (f"direction improving ({improved} improved / {degraded} degraded / {flat} flat over {len(cohort)} pairs, "
                  f"{window_days}d); multi-variable batch -> direction only, SCALE needs ZP-k3-review sign-off")
    elif degraded > improved * 1.5 and degraded >= 3:
        decision = "STOP_SIGNAL"
        reason = (f"direction degrading ({degraded} degraded / {improved} improved / {flat} flat); "
                  f"stop adding variables and re-read intent before the next batch")
    else:
        decision = "MEASURE"
        reason = f"mixed/flat ({improved} improved / {degraded} degraded / {flat} flat); no decision-grade direction yet"

    if lost_unreliable:
        reason += (f" | LOST_PAIRS_UNRELIABLE: {len(lost)}/{len(base_sel)} baseline pairs absent, but the baseline window "
                   f"({pre_days}d) and the post window ({post_days}d) differ in length; absence of low-volume rows is "
                   f"expected with a shorter post window -> NOT a FIX_SIGNAL. Re-fetch a matched-length pre window "
                   f"(--days {post_days} --end {deploy_minus_one}) to test routing loss properly.")
    elif lost_ratio > 0.2 and not routing_loss_signal:
        reason += (f" | raw lost count {len(lost)}/{len(base_sel)} is mostly low-volume noise: lost mass "
                   f"{lost_mass_ratio:.1%}, significant (>=5 imp) lost {len(sig_lost)}/{len(sig_base)} -> not a routing signal")

    return {
        "experiment": exp["id"],
        "title": exp["title"],
        "locale": exp["locale"],
        "deployed_date": exp["deployed_date"],
        "d7": exp["d7"],
        "d7_reached": (data_end >= d7),
        "window_days_at_data_end": window_days,
        "data_end": data_end.isoformat(),
        # 2026-12-13: 两个 28d 档是**滚动窗**, 26/28 天重叠 -> 展示量增量被窗口位移污染。
        # D7 要判方向, 位次才是可用信号; 要判量, 必须另跑 pre/post 两段不重叠的窗。
        "comparison_mode": ("PRE_POST_DISJOINT" if pre_days is not None else "ROLLING_28D_BUNDLES"),
        "window_note": ("two 28-day bundles overlap by ~26 days; impressions delta reflects the window shift, "
                        "not only the change. Position deltas are the usable descriptive signal until a "
                        "disjoint pre/post pair is pulled."),
        "pre_days": pre_days,
        "post_days": post_days,
        "window_mismatch": window_mismatch,
        "lost_pairs_ratio": round(lost_ratio, 4),
        "lost_mass_ratio": round(lost_mass_ratio, 4),
        "significant_lost_pairs": len(sig_lost),
        "significant_base_pairs": len(sig_base),
        "significant_lost_ratio": round(sig_lost_ratio, 4),
        "routing_loss_signal": bool(routing_loss_signal),
        "lost_pairs_unreliable_due_to_window_mismatch": lost_unreliable,
        # 2026-12-17: matched-length recipe (pre window = same number of days as the post window, ending deploy-1).
        "matched_window_recipe": [
            f"python scripts/fetch_gsc_data.py --days {post_days} --end {deploy_minus_one} "
            f"--dimensions query,page --out .hermes/tmp/pre{post_days}-{exp['id']}.csv",
            f"python scripts/fetch_gsc_data.py --days {post_days} --end {data_end.isoformat()} --dimensions query,page "
            f"--out .hermes/tmp/post{post_days}-{exp['id']}.csv",
            f"python scripts/same-query-same-page-cohort.py --experiment {exp['id']} "
            f"--baseline .hermes/tmp/pre{post_days}-{exp['id']}.csv --current .hermes/tmp/post{post_days}-{exp['id']}.csv "
            f"--data-end {data_end.isoformat()} --pre-days {post_days}",
        ],
        "pre_post_recipe": [
            f"python scripts/fetch_gsc_data.py --days 28 --end "
            f"{date.fromordinal(date.fromisoformat(exp['deployed_date']).toordinal() - 1).isoformat()} "
            f"--dimensions query,page --out .hermes/tmp/pre-{exp['id']}.csv",
            "python scripts/fetch_gsc_data.py --days <post_days> --end <data_end> --dimensions query,page "
            f"--out .hermes/tmp/post-{exp['id']}.csv",
            f"python scripts/same-query-same-page-cohort.py --experiment {exp['id']} "
            f"--baseline .hermes/tmp/pre-{exp['id']}.csv --current .hermes/tmp/post-{exp['id']}.csv --data-end <data_end>",
        ],
        "multi_variable_batch": multi_variable,
        "confounders": exp.get("confounders") or [],
        "cohort_pairs": len(cohort),
        "expected_cohort_pairs": exp.get("expected_cohort_pairs"),
        "cohort_matches_expected": (exp.get("expected_cohort_pairs") in (None, len(cohort))),
        "lost_pairs": len(lost), "added_pairs": len(added),
        "base_agg": a_base, "cur_agg": a_cur,
        "methods_method_a": a_cur, "methods_method_b": b_cur, "methods_agree": methods_agree,
        "direction_counts": {"improved": improved, "degraded": degraded, "flat": flat},
        "decision": decision,
        "requires_k3_signoff": True,
        "reason": reason,
        "pairs": rows,
        "scope": "SAME_QUERY_SAME_PAGE_ONLY_NOT_CAUSAL",
    }


def selftest() -> int:
    """Fixture-only checks: intersection logic, lost pairs, weighted position, decision gates."""
    base = {("a", "https://zprintpro.com/zh-hk/category/posters/"): {"clicks": 0, "impressions": 10, "pos_im": 100, "position": 10.0},
            ("b", "https://zprintpro.com/zh-hk/category/posters/"): {"clicks": 1, "impressions": 5, "pos_im": 25, "position": 5.0},
            ("gone", "https://zprintpro.com/zh-hk/category/posters/"): {"clicks": 0, "impressions": 4, "pos_im": 40, "position": 10.0}}
    cur = {("a", "https://zprintpro.com/zh-hk/category/posters/"): {"clicks": 2, "impressions": 30, "pos_im": 150, "position": 5.0},
           ("b", "https://zprintpro.com/zh-hk/category/posters/"): {"clicks": 1, "impressions": 5, "pos_im": 25, "position": 5.0},
           ("new", "https://zprintpro.com/zh-hk/category/posters/"): {"clicks": 0, "impressions": 9, "pos_im": 90, "position": 10.0}}
    exp = {"id": "SELFTEST", "title": "t", "locale": "zh-hk", "deployed_date": "2026-12-01",
           "d7": "2026-12-08", "page_patterns": ["/zh-hk/category/posters/"],
           "variables_changed": ["x"], "confounders": []}
    res = run_experiment(exp, base, cur, date(2026, 12, 3), date(2026, 12, 8))
    # --- 2026-12-17: window-length mismatch must not produce FIX_SIGNAL ---
    page = "https://zprintpro.com/zh-hk/category/posters/"
    b2, c2 = {}, {}
    for i in range(4):
        b2[(f"imp{i}", page)] = {"clicks": 0.0, "impressions": 4.0, "pos_im": 40.0, "position": 10.0}
        c2[(f"imp{i}", page)] = {"clicks": 0.0, "impressions": 4.0, "pos_im": 20.0, "position": 5.0}
    for i in range(8):
        b2[(f"lost{i}", page)] = {"clicks": 0.0, "impressions": 2.0, "pos_im": 20.0, "position": 10.0}
    res_mismatch = run_experiment(exp, b2, c2, date(2026, 12, 10), date(2026, 12, 8), pre_days=28)
    res_matched = run_experiment(exp, b2, c2, date(2026, 12, 10), date(2026, 12, 8), pre_days=10)
    checks = [
        ("cohort_is_intersection", res["cohort_pairs"] == 2),
        ("new_row_excluded", res["added_pairs"] == 1),
        ("lost_row_flagged", res["lost_pairs"] == 1),
        ("window_before_d7_is_measure", res["decision"] == "MEASURE"),
        ("methods_agree", res["methods_agree"] is True),
        ("position_formula", abs((res["cur_agg"]["weighted_position"] or 0) - ((150 + 25) / 35)) < 0.0001),
        ("mismatch_no_fix_signal", res_mismatch["decision"] == "HOLD" and res_mismatch["lost_pairs_unreliable_due_to_window_mismatch"] is True),
        ("matched_allows_fix_signal", res_matched["decision"] == "FIX_SIGNAL"),
    ]
    ok = all(v for _, v in checks)
    for n, v in checks:
        print(f"[selftest] {'PASS' if v else 'FAIL'} {n}")
    print(json.dumps({"status": "PASS" if ok else "FAIL", "checks": len(checks)}))
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--experiment", help="experiment id from scripts/cohort-experiments.json")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--baseline", required=False)
    ap.add_argument("--current", required=False)
    ap.add_argument("--out", help="output json path (default .hermes/reports/<date>-cohort-<id>.json)")
    ap.add_argument("--data-end", help="override the current bundle's data end (required for pre/post fixture files)")
    ap.add_argument("--pre-days", type=int, default=None,
                    help="number of days in the baseline (pre) window file; enables the window-length mismatch guard")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    with io.open(REGISTRY, encoding="utf-8") as fh:
        registry = json.load(fh)
    exps = registry["experiments"]
    if args.experiment:
        exps = [e for e in exps if e["id"] == args.experiment]
        if not exps:
            print(f"[cohort] unknown experiment {args.experiment}", file=sys.stderr)
            return 2
    elif not args.all:
        print("[cohort] pass --experiment <id> or --all", file=sys.stderr)
        return 2

    cur_path = (Path(args.current).resolve() if args.current
                else ROOT / "docs" / "assets" / date.today().isoformat() / "gsc-query-page-28d.csv")
    if not cur_path.exists():
        print(f"[cohort] current file missing: {cur_path}", file=sys.stderr)
        return 2
    data_end_s = args.data_end or data_end_from_bundle(cur_path)
    if not data_end_s:
        print(f"[cohort] no bundle manifest data_end next to {cur_path}; pass --data-end YYYY-MM-DD", file=sys.stderr)
        return 2
    data_end = date.fromisoformat(data_end_s)

    results = []
    for exp in exps:
        base_path = (Path(args.baseline).resolve() if args.baseline
                     else ROOT / "docs" / "assets" / exp["deployed_date"] / "gsc-query-page-28d.csv")
        if not base_path.exists():
            print(f"[cohort] baseline missing for {exp['id']}: {base_path}", file=sys.stderr)
            return 2
        res = run_experiment(exp, load_pairs(base_path), load_pairs(cur_path), data_end, date.fromisoformat(exp["d7"]),
                             pre_days=args.pre_days)
        res["baseline_file"] = str(base_path.relative_to(ROOT))
        res["current_file"] = str(cur_path.relative_to(ROOT))
        results.append(res)
        print(f"[cohort] {res['experiment']}: pairs={res['cohort_pairs']} "
              f"(expected {res['expected_cohort_pairs']}) decision={res['decision']} "
              f"improved={res['direction_counts']['improved']} degraded={res['direction_counts']['degraded']}")

    stamp = date.today().isoformat()
    out_arg = Path(args.out).resolve() if args.out else None
    outdir = out_arg.parent if out_arg else OUTDIR
    outdir.mkdir(parents=True, exist_ok=True)
    for res in results:
        path = out_arg if (out_arg and len(results) == 1) else outdir / f"{stamp}-cohort-{res['experiment']}.json"
        with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(res, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        print(f"[cohort] written {path.relative_to(ROOT)}")

    invalid = [r for r in results if r["decision"] == "INVALID"]
    if invalid:
        print("[cohort] INVALID: two methods disagree -> do not read any direction")
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
