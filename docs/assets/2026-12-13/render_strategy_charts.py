from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
import pandas as pd

def _find_repo_root(start: Path) -> Path:
    p = start.resolve().parent
    for cand in (p, *p.parents):
        if (cand / "AGENTS.md").exists() and (cand / "src").is_dir():
            return cand
    raise RuntimeError(f"repo root not found from {start}")

ROOT = _find_repo_root(Path(__file__))
OUT = ROOT / "docs/assets/2026-12-13"
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "Noto Sans CJK SC", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

NAVY = "#17324D"
BLUE = "#2873F5"
TEAL = "#0F9D8A"
AMBER = "#E8A317"
RED = "#D85852"
PURPLE = "#7957B8"
LIGHT = "#EEF3F8"
GREY = "#62748A"
COLORS = {"CATEGORY": BLUE, "PDP": TEAL, "BLOG": AMBER, "GUIDE": PURPLE, "HOME": RED, "SERVICE": RED, "OTHER": GREY}


def save(fig: plt.Figure, name: str) -> None:
    fig.savefig(OUT / name, dpi=190, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def chart_overview() -> None:
    locales = ["zh-hk", "en", "ja"]
    imps = [13128, 5130, 2848]
    clicks = [55, 10, 3]
    ctr = [0.4190, 0.1949, 0.1053]
    pos = [31.0452, 36.0598, 31.4117]
    fig, axes = plt.subplots(1, 2, figsize=(12.8, 5.8), gridspec_kw={"width_ratios": [1.35, 1]})
    fig.suptitle("三语站点 GSC query×page 子集概况", fontsize=20, fontweight="bold", color=NAVY, y=0.98)
    fig.text(0.5, 0.91, "窗口：2026-11-14—12-11｜联合维度子集，不是 property 总量", ha="center", color=GREY, fontsize=11)
    bars = axes[0].bar(locales, imps, color=[BLUE, TEAL, AMBER], width=0.58)
    axes[0].set_title("展示次数", color=NAVY, fontsize=15, pad=14)
    axes[0].set_ylabel("展示（次）")
    axes[0].grid(axis="y", alpha=0.18)
    axes[0].set_axisbelow(True)
    for b, v in zip(bars, imps):
        axes[0].text(b.get_x() + b.get_width()/2, v + 280, f"{v:,}", ha="center", fontweight="bold", color=NAVY)
    bars2 = axes[1].bar(locales, clicks, color=[BLUE, TEAL, AMBER], width=0.58)
    axes[1].set_title("点击次数与子集 CTR", color=NAVY, fontsize=15, pad=14)
    axes[1].set_ylabel("点击（次）")
    axes[1].grid(axis="y", alpha=0.18)
    axes[1].set_axisbelow(True)
    for b, v, c, p in zip(bars2, clicks, ctr, pos):
        axes[1].text(b.get_x() + b.get_width()/2, v + 1.4, f"{v} 点击\nCTR {c:.3f}%", ha="center", fontweight="bold", color=NAVY)
        axes[1].text(b.get_x() + b.get_width()/2, v/2, f"位次\n{p:.2f}", ha="center", va="center", color="white", fontsize=10, fontweight="bold")
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.5, 0.025, "注：平均位次 = Σ（位次×展示）/Σ展示；三个 locale 合计不等于全站覆盖。", ha="center", color=GREY, fontsize=10)
    fig.subplots_adjust(left=0.07, right=0.98, top=0.80, bottom=0.15, wspace=0.24)
    save(fig, "01-three-locale-query-page-overview.png")


def chart_zh() -> None:
    df = pd.read_csv(OUT / "zh-hk-money-keyword-page-map.csv")
    queries = ["海報印刷", "月曆印刷", "印海報", "貼紙印刷", "食品包裝印刷", "紙袋印刷", "poster 印刷", "書刊印刷", "宣傳單張印刷", "包裝盒訂製", "包裝盒印刷", "可移貼紙", "即日印刷", "證書印刷", "a1 印刷 即日"]
    plot = df.set_index("query").loc[queries].reset_index()
    plot = plot.iloc[::-1]
    fig, ax = plt.subplots(figsize=(14.2, 9.3))
    y = np.arange(len(plot))
    sizes = 65 + plot["impressions"] * 1.15
    for i, row in enumerate(plot.itertuples()):
        color = COLORS.get(row.main_page_type, GREY)
        ax.scatter(row.query_weighted_position, i, s=sizes.iloc[i], color=color, alpha=0.82, edgecolor="white", linewidth=1.4, zorder=3)
        marker = " ↗" if row.observed_main_page != row.recommended_primary_page else ""
        ax.text(66.2, i, f"{int(row.impressions)} 展示｜主頁份額 {row.main_impression_share:.0%}｜{row.main_page_type}{marker}", va="center", fontsize=10.2, color=NAVY)
    ax.set_yticks(y, plot["query"], fontsize=11)
    ax.set_xlim(0, 99)
    ax.set_xticks([1, 10, 20, 30, 40, 50, 60])
    ax.set_xlabel("整词跨页展示加权位次（越左越好）", fontsize=12)
    ax.set_title("zh-hk 重点行业大词／带钱词：位次、展示与主承接页", fontsize=19, fontweight="bold", color=NAVY, loc="left", pad=24)
    ax.text(0, 1.015, "气泡大小 = 展示；↗ = 观测主承接与建议主承接不同；右侧保留主页份额与页型", transform=ax.transAxes, color=GREY, fontsize=10.5)
    for x, label in [(10, "首页边界"), (20, "第2页"), (30, "第3页")]:
        ax.axvline(x, color=GREY, alpha=0.23, linestyle="--", linewidth=1)
        ax.text(x, len(plot)-0.25, label, rotation=90, va="top", ha="right", color=GREY, fontsize=9)
    ax.grid(axis="x", alpha=0.12)
    ax.spines[["top", "right", "left"]].set_visible(False)
    handles = [Line2D([0], [0], marker="o", color="w", label=k, markerfacecolor=v, markersize=10) for k, v in COLORS.items() if k in set(plot["main_page_type"])]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.01, 0.99), frameon=False, ncol=len(handles), title="观测主承接页型")
    fig.text(0.01, -0.01, "来源：2026-12-12 GSC query×page；排名为 28 天展示加权均值，不是单日固定 SERP 名次。", color=GREY, fontsize=10)
    fig.tight_layout()
    save(fig, "02-zh-hk-money-keyword-page-routing.png")


def chart_en_categories() -> None:
    df = pd.read_csv(OUT / "en-category-opportunity-summary.csv")
    plot = df[df["data_status"] == "OBSERVED_QUERY_PAGE_ROWS"].copy().sort_values("weighted_position", ascending=False)
    fig, ax = plt.subplots(figsize=(14.8, 9.5))
    y = np.arange(len(plot))
    for i, row in enumerate(plot.itertuples()):
        page = row.observed_or_recommended_primary_page
        ptype = "PDP" if "/product/" in page else "BLOG" if "/blog/" in page else "CATEGORY" if "/category/" in page else "OTHER"
        ax.scatter(row.weighted_position, i, s=70 + row.impressions * 0.55, color=COLORS[ptype], alpha=0.82, edgecolor="white", linewidth=1.3, zorder=3)
        q = row.top_money_query if row.top_money_query != "NO_VISIBLE_MONEY_QUERY_ROW_NOT_ZERO" else row.top_informational_query
        if str(q).startswith("NO_VISIBLE_"):
            q = "无可见代表词（不等于零需求）"
        ax.text(58, i, f"{q}｜{int(row.impressions)} 展示", va="center", fontsize=9.5, color=NAVY)
    ax.set_yticks(y, plot["category"], fontsize=11)
    ax.set_xlim(0, 112)
    ax.set_xticks([1, 10, 20, 30, 40, 50])
    ax.set_xlabel("规则归类词簇的展示加权位次（越左越好）", fontsize=12)
    ax.set_title("en 各现有品类：可见查询覆盖与建议承接", fontsize=19, fontweight="bold", color=NAVY, loc="left", pad=24)
    ax.text(0, 1.015, "气泡大小 = 该规则词簇展示；右侧为代表查询。不是 Google 官方类目，也不是美国国家过滤。", transform=ax.transAxes, color=GREY, fontsize=10.5)
    for x in [10, 20, 30]:
        ax.axvline(x, color=GREY, alpha=0.23, linestyle="--", linewidth=1)
    ax.grid(axis="x", alpha=0.12)
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.text(0.01, -0.01, "place-cards = NO_VISIBLE_QUERY_ROW_NOT_ZERO（缺行不是零需求）；完整逐词关系见 en-money-keyword-page-map.csv。", color=GREY, fontsize=10)
    fig.tight_layout()
    save(fig, "03-en-category-opportunity-map.png")


def chart_funnel() -> None:
    fig, ax = plt.subplots(figsize=(14.5, 7.2))
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.2)
    ax.axis("off")
    ax.set_title("真实主链路与本报告可验证边界", fontsize=20, fontweight="bold", color=NAVY, loc="left", pad=18)
    labels = [
        ("搜索／AI 推荐", "GSC 展示、点击、位次", BLUE),
        ("落地页", "类目／PDP／指南分工", BLUE),
        ("规格与预期管理", "数量、材质、档案、交期", TEAL),
        ("WhatsApp／邮件\n／报价表单", "联系方式与采购字段", TEAL),
        ("合格询盘", "人工审核，当前无数据", GREY),
        ("人工报价", "人工处理，当前无数据", GREY),
        ("人工确认订单", "线下确认，当前无数据", GREY),
        ("线下收款", "不接入、不估算", GREY),
    ]
    top_x = [0.45, 3.95, 7.45, 10.95]
    bottom_x = [10.95, 7.45, 3.95, 0.45]
    coords = [(x, 4.25) for x in top_x] + [(x, 2.05) for x in bottom_x]
    for i, ((title, sub, color), (x, y)) in enumerate(zip(labels, coords)):
        box = FancyBboxPatch((x, y), 2.95, 1.35, boxstyle="round,pad=0.08,rounding_size=0.08", facecolor=LIGHT if i < 4 else "#F4F5F6", edgecolor=color, linewidth=1.8)
        ax.add_patch(box)
        ax.text(x+1.475, y+0.91, title, ha="center", va="center", fontsize=11.5, fontweight="bold", color=NAVY)
        ax.text(x+1.475, y+0.34, sub, ha="center", va="center", fontsize=9.3, color=GREY)
        if i < 3:
            nx, ny = coords[i+1]
            ax.add_patch(FancyArrowPatch((x+2.98, y+0.68), (nx-0.04, ny+0.68), arrowstyle="-|>", mutation_scale=13, color=GREY, linewidth=1.2))
        elif i == 3:
            ax.add_patch(FancyArrowPatch((x+1.475, y-0.03), (x+1.475, coords[i+1][1]+1.39), arrowstyle="-|>", mutation_scale=13, color=GREY, linewidth=1.2))
        elif 4 <= i < 7:
            nx, ny = coords[i+1]
            ax.add_patch(FancyArrowPatch((x-0.03, y+0.68), (nx+2.99, ny+0.68), arrowstyle="-|>", mutation_scale=13, color=GREY, linewidth=1.2))
    ax.text(0.5, 1.35, "本报告可量化：搜索展示、点击、CTR、展示加权位次、词页承接与带钱词首页词数", color=BLUE, fontsize=11.5, fontweight="bold")
    ax.text(0.5, 0.88, "业务事实链保留：后续合格询盘、人工报价、确认订单与线下收款均不接入、不请求、不估算", color=GREY, fontsize=11.5, fontweight="bold")
    ax.text(0.5, 0.30, "优化目标：让正确页面获得更精准的点击，并在报价前减少规格不清、预期冲突与人工返工；不是把 WA 点击当成交。", fontsize=11, color=NAVY)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.88, bottom=0.04)
    save(fig, "04-search-to-human-quote-chain.png")


if __name__ == "__main__":
    chart_overview()
    chart_zh()
    chart_en_categories()
    chart_funnel()
    for path in sorted(OUT.glob("0*.png")):
        print(path.name, path.stat().st_size)
