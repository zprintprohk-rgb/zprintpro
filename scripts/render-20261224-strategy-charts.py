#!/usr/bin/env python3
"""Render static, data-backed charts for the 2026-12-24 strategy report."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "assets" / "2026-12-24"


def setup_font() -> None:
    candidates = [
        "Microsoft YaHei", "Noto Sans CJK SC", "Noto Sans CJK JP",
        "Source Han Sans SC", "SimHei", "Arial Unicode MS",
    ]
    installed = {f.name for f in font_manager.fontManager.ttflist}
    for name in candidates:
        if name in installed:
            plt.rcParams["font.family"] = name
            break
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["figure.facecolor"] = "#F7F8FC"
    plt.rcParams["axes.facecolor"] = "#FFFFFF"


def save(fig: plt.Figure, name: str) -> None:
    fig.savefig(OUT / name, dpi=160, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)


def fixed_trend() -> None:
    history = json.loads((ROOT / "docs/assets/2026-12-23/fixed-three-window-comparison.json").read_text(encoding="utf-8"))["windows"]
    current = json.loads((OUT / "independent-gsc-recount.json").read_text(encoding="utf-8"))["fixed_set_summary"]
    points = [
        ("12-13", history["2026-12-13_frozen_delivery"]),
        ("12-20", history["2026-12-20_bundle"]),
        ("12-23", history["2026-12-23_bundle_data_end_2026-12-21"]),
        ("12-24\n数据止12-23", current),
    ]
    labels = [x[0] for x in points]
    colors = {"zh-hk": "#C73E55", "en": "#2563A8", "ja": "#18866B"}
    names = {"zh-hk": "zh-hk（126词）", "en": "en（213词）", "ja": "ja（12词）"}

    fig, axes = plt.subplots(1, 2, figsize=(15, 7.6), gridspec_kw={"width_ratios": [1.15, 1]})
    fig.suptitle("固定词集首页词数：看同一批词，不追动态分母", fontsize=22, fontweight="bold", x=0.06, ha="left", y=0.98)
    fig.text(0.06, 0.925, "T1 = query×page 跨页曝光加权位次 ≤ 10；相邻 28 天窗高度重叠，只作描述，不作改版因果。", fontsize=11, color="#526079")

    ax = axes[0]
    for loc in ("zh-hk", "en", "ja"):
        vals = [p[1][loc]["T1_le10"] for p in points]
        ax.plot(labels, vals, marker="o", markersize=9, linewidth=3, color=colors[loc], label=names[loc])
        for i, value in enumerate(vals):
            ax.annotate(str(value), (i, value), xytext=(0, 10), textcoords="offset points", ha="center", fontsize=11, fontweight="bold", color=colors[loc])
    ax.set_ylim(0, 29)
    ax.set_ylabel("固定词集 T1 词数")
    ax.grid(axis="y", alpha=0.18)
    ax.legend(frameon=False, loc="upper right")
    ax.set_title("首页词数：zh 21→20，en／ja 持平", loc="left", fontsize=15, fontweight="bold", pad=16)
    ax.text(0.01, -0.16, "zh 唯一 T1 变动为「海報印刷即日」跨页 9.63→11.51；\n但目标 PDP 自身 9.25→9.21，裁决仍为 HOLD。", transform=ax.transAxes, fontsize=10.5, color="#7A3E49")

    ax = axes[1]
    en_observed = [p[1]["en"]["observed"] for p in points]
    en_no_row = [p[1]["en"]["no_row"] for p in points]
    x = range(len(labels))
    ax.bar(x, en_observed, color="#77A6D4", width=0.58, label="有可见行")
    ax.bar(x, en_no_row, bottom=en_observed, color="#E2B15B", width=0.58, label="NO_ROW（不等于零需求）")
    for i, (obs, missing) in enumerate(zip(en_observed, en_no_row)):
        ax.text(i, obs / 2, str(obs), ha="center", va="center", color="#173653", fontweight="bold")
        if missing:
            ax.text(i, obs + missing / 2, str(missing), ha="center", va="center", color="#644614", fontweight="bold")
    ax.set_xticks(list(x), labels)
    ax.set_ylim(0, 238)
    ax.set_ylabel("en 固定 213 词的可见性")
    ax.legend(frameon=False, loc="upper left")
    ax.set_title("位次“变好”伴随 NO_ROW 激增", loc="left", fontsize=15, fontweight="bold", pad=16)
    ax.text(0.01, -0.16, "en 43 个机械尺寸组合词均 NO_ROW；深位高曝光成员退出分母，\n因此 26.03 不能被解读为整组排名大涨。", transform=ax.transAxes, fontsize=10.5, color="#735522")

    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
    fig.subplots_adjust(top=0.82, bottom=0.22, wspace=0.23)
    save(fig, "01-fixed-cohort-t1-and-visibility.png")


def opportunity_matrix() -> None:
    queue = json.loads((OUT / "priority-action-queue.json").read_text(encoding="utf-8"))["items"]
    wanted = [
        ("zh-hk", "月曆印刷"), ("zh-hk", "海報印刷"), ("zh-hk", "書刊印刷"),
        ("zh-hk", "食品包裝印刷"), ("zh-hk", "戶外貼紙"), ("zh-hk", "可移貼紙"),
        ("en", "china catalog printing"), ("en", "doujinshi printing"),
        ("en", "adhesive posters"), ("en", "calendar sizes"),
        ("ja", "教材 テキスト印刷"), ("ja", "教材 印刷製本"),
    ]
    lookup = {(x["locale"], x["query"]): x for x in queue}
    rows = [lookup[k] for k in wanted]
    colors = {"HOLD": "#18866B", "BRIDGE": "#2563A8", "CTR": "#B77818", "DEPTH": "#C73E55", "OBSERVE": "#7B8497"}

    fig, ax = plt.subplots(figsize=(15, 9))
    fig.suptitle("G2 机会矩阵：曝光 × 目标页自身位次", fontsize=22, fontweight="bold", x=0.07, ha="left", y=0.97)
    fig.text(0.07, 0.92, "越靠左越接近首页；圆点大小与曝光无关，纵轴已用对数刻度。动作仍受 D7／K3／冻结门控。", fontsize=11, color="#526079")
    for x, label in [(10, "首页线 10"), (20, "二页上沿 20")]:
        ax.axvline(x, color="#8A93A5", linestyle="--", linewidth=1.2)
        ax.text(x, 1.02, label, transform=ax.get_xaxis_transform(), ha="center", fontsize=10, color="#667085")
    offsets = {
        "月曆印刷": (8, 8), "海報印刷": (8, -16), "書刊印刷": (8, 8),
        "食品包裝印刷": (8, 8), "戶外貼紙": (8, -16), "可移貼紙": (-165, -24),
        "china catalog printing": (8, 32), "doujinshi printing": (12, -8),
        "adhesive posters": (12, 38), "calendar sizes": (-205, 0),
        "教材 テキスト印刷": (8, 8), "教材 印刷製本": (8, -16),
    }
    for row in rows:
        x = row["main_page_position"]
        y = row["impressions"]
        action = row["action"]
        ax.scatter(x, y, s=145, color=colors[action], edgecolor="white", linewidth=1.6, zorder=3)
        ax.annotate(row["query"], (x, y), xytext=offsets[row["query"]], textcoords="offset points", fontsize=10.5, color="#25324A")
    ax.set_xlim(58, 5)
    ax.set_yscale("log")
    ax.set_ylim(45, 1000)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{int(value)}"))
    ax.set_xlabel("目标／观测主承接页自身位次（向左更好）", fontsize=12)
    ax.set_ylabel("该查询跨页总曝光（28 天联合子集，log）", fontsize=12)
    ax.grid(alpha=0.16, which="both")
    ax.spines[["top", "right"]].set_visible(False)
    handles = [plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=colors[a], markersize=10, label=a) for a in ("BRIDGE", "CTR", "DEPTH")]
    ax.legend(handles=handles, frameon=False, loc="lower left", ncol=3)
    ax.text(0.99, 0.02, "结论：食品包装／可移贴纸／户外贴纸、doujinshi、adhesive posters 属近首页工程；\n月曆／海报／书刊／ja 教材属 DEPTH，不承诺靠一行标题短期进首页。", transform=ax.transAxes, ha="right", fontsize=10.5, color="#526079")
    fig.subplots_adjust(top=0.86, bottom=0.12, left=0.09, right=0.97)
    save(fig, "02-g2-impression-position-matrix.png")


def flywheel() -> None:
    fig, ax = plt.subplots(figsize=(16, 9))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    ax.axis("off")
    fig.suptitle("ZprintPro 真实主链路 × 递归学习飞轮", fontsize=23, fontweight="bold", x=0.055, ha="left", y=0.965)
    fig.text(0.055, 0.915, "每一环只验收自己能证明的事实；CTA 点击、支付页访问与 GSC 曝光都不是询盘或订单。", fontsize=11.5, color="#526079")
    steps = [
        ("01", "搜索／AI 推荐", "GSC 点击・曝光・CTR・位次"),
        ("02", "落地页", "索引・意图・词页承接"),
        ("03", "规格与预期", "材质・数量・文件・交期边界"),
        ("04", "询盘入口", "WhatsApp・邮件・报价表单"),
        ("05", "合格询盘", "站外人工判定；无台账=UNKNOWN"),
        ("06", "人工报价", "规格完整度・报价确认"),
        ("07", "人工确认订单", "站外确认；不由 CTA 推断"),
        ("08", "线下收款", "真实终态；不由支付页访问推断"),
    ]
    coords = [(0.7, 6.5), (4.55, 6.5), (8.4, 6.5), (12.25, 6.5), (12.25, 3.3), (8.4, 3.3), (4.55, 3.3), (0.7, 3.3)]
    for (num, title, sub), (x, y) in zip(steps, coords):
        fill = "#EAF2FC" if int(num) <= 4 else "#F2F0EA"
        edge = "#4F7FAF" if int(num) <= 4 else "#9A8865"
        box = FancyBboxPatch((x, y), 3.05, 1.45, boxstyle="round,pad=0.035,rounding_size=0.12", linewidth=1.5, edgecolor=edge, facecolor=fill)
        ax.add_patch(box)
        ax.text(x + 0.18, y + 1.08, num, fontsize=11, fontweight="bold", color=edge)
        ax.text(x + 0.18, y + 0.72, title, fontsize=14, fontweight="bold", color="#24324A")
        ax.text(x + 0.18, y + 0.27, sub, fontsize=9.5, color="#5D687B")
    for i in range(3):
        x1, y1 = coords[i]
        x2, y2 = coords[i + 1]
        ax.add_patch(FancyArrowPatch((x1 + 3.08, y1 + 0.72), (x2 - 0.08, y2 + 0.72), arrowstyle="-|>", mutation_scale=17, linewidth=1.5, color="#78859A"))
    ax.add_patch(FancyArrowPatch((13.78, 6.42), (13.78, 4.86), arrowstyle="-|>", mutation_scale=17, linewidth=1.5, color="#78859A"))
    for i in range(4, 7):
        x1, y1 = coords[i]
        x2, y2 = coords[i + 1]
        ax.add_patch(FancyArrowPatch((x1 - 0.08, y1 + 0.72), (x2 + 3.12, y2 + 0.72), arrowstyle="-|>", mutation_scale=17, linewidth=1.5, color="#78859A"))
    feedback_style = dict(arrowstyle="-|>", mutation_scale=18, linewidth=1.8, color="#18866B")
    ax.add_patch(FancyArrowPatch((0.65, 3.9), (0.25, 1.75), **feedback_style))
    ax.add_patch(FancyArrowPatch((0.25, 1.75), (15.5, 1.75), **feedback_style))
    ax.add_patch(FancyArrowPatch((15.5, 1.75), (15.38, 7.2), **feedback_style))
    ax.text(7.95, 1.25, "数据反馈：固定词集复测 → 单变量实验 → 线上技术验收 → D7／D14／D28 → SCALE／HOLD／FIX／STOP", ha="center", fontsize=12, fontweight="bold", color="#13745C")
    ax.text(7.95, 0.67, "GEO 另用 GSC Generative AI 的 clicks／impressions／CTR（Pages・Countries・Dates・Devices）；不与逐词排名相加。", ha="center", fontsize=10.5, color="#526079")
    ax.text(7.95, 8.35, "站内可优化", ha="center", fontsize=11, color="#4F7FAF", fontweight="bold")
    fig.subplots_adjust(top=0.88, bottom=0.04)
    save(fig, "03-main-chain-recursive-flywheel.png")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    setup_font()
    fixed_trend()
    opportunity_matrix()
    flywheel()
    for path in sorted(OUT.glob("0*-*.png")):
        print(f"{path.name}\t{path.stat().st_size} bytes")


if __name__ == "__main__":
    main()
