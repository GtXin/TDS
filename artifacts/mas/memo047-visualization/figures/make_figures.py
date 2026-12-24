"""Figures for memo047: game-style skins for Chan charts, drawn on real run031 data.

Run from the TDS root:
  MPLCONFIGDIR=/tmp/mpl47 PYTHONPATH=src:. <python with matplotlib> \
      artifacts/mas/memo047-visualization/figures/make_figures.py
Writes PNGs to docs/memo/memoWX_047_ChanVisualStyle/ and computed values to figures/checks.json.
All colours are our own approximations; no game asset is copied. Figure labels are Chinese.
Window: bars 430-1040 (2024-11-22 to 2024-12-30, Beijing time), chosen because it has no open-to-close gap
over 50 points; the earlier window 7700-8070 contained a 126-point gap at bar 7983.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chandata import ROOT, centers, load, macd, merged_records  # noqa: E402

OUT = ROOT / "docs/memo/memoWX_047_ChanVisualStyle"
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams["font.sans-serif"] = ["PingFang SC", "Hiragino Sans GB", "Heiti SC", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False
CJK = "PingFang SC"
RNG = np.random.default_rng(47)

D = load()
X0, X1 = 430, 1040
BI = [b for b in D.bi if b[0] >= X0 and b[2] <= X1]
ZS_ALL = centers(D, D.bi)
ZS = [c for c in ZS_ALL if c[0] >= X0 and c[1] <= X1]
ZS_XD = centers(D, D.xd)
DIF, DEA, HIST = macd(D.c)
UP, DN = "#d64541", "#2e9e5b"  # China convention: red up, green down (a user setting)

# Concept hues (Teyvat): never red or green, one per concept
H_TOP, H_BOT, H_BI, H_XD, H_BC, H_BSP = "#3fb6a8", "#e2a93b", "#24577a", "#3d5fd6", "#8a5ad8", "#7a4a1e"
CREAM, GOLD, BROWN = "#f3e6c4", "#c8a079", "#4a3b2a"

# Illustrative comparison windows (not a project rule): A leaves the first falling center, C is the last fall
A_WIN, C_WIN = (603, 634), (831, 872)


def neg_area(w):
    h = HIST[w[0]:w[1] + 1]
    return float(-h[h < 0].sum())


A_AREA, C_AREA = neg_area(A_WIN), neg_area(C_WIN)
BUY = {1: (872, float(D.l[872])), 2: (921, float(D.l[921])), 3: (1025, float(D.l[1025]))}
ROMAN = {1: "Ⅰ", 2: "Ⅱ", 3: "Ⅲ"}
MERGED = [(r["source_start"], r["source_stop"] - 1, r["low"], r["high"]) for r in merged_records()
          if r["source_start"] >= X0 and r["source_stop"] - 1 <= X1 and r["source_stop"] - r["source_start"] >= 2]
SEGS = [s for s in D.xd if s[2] >= X0 and s[0] <= X1]
from zoneinfo import ZoneInfo
days = sorted({t.astimezone(ZoneInfo("Asia/Shanghai")).date() for t in D.t[X0:X1 + 1]})
gaps = [int(i) for i in np.where(np.abs(D.o[X0 + 1:X1 + 1] - D.c[X0:X1]) > 50)[0] + X0 + 1]
CHECK = {
    "window": [X0, X1], "bars": X1 - X0 + 1, "dates_utc": [str(D.t[X0]), str(D.t[X1])], "distinct_dates": len(days),
    "gaps_over_50_in_window": gaps, "strokes": len(BI),
    "stroke_centers": [[int(c[0]), int(c[1]), c[2], c[3]] for c in ZS],
    "segments_in_window": [[s[0], s[1], s[2], s[3]] for s in SEGS],
    "segment_centers_all": [[int(c[0]), int(c[1]), c[2], c[3]] for c in ZS_XD],
    "macd_area_A": round(A_AREA, 2), "macd_area_C": round(C_AREA, 2), "ratio_C_over_A": round(C_AREA / A_AREA, 3),
    "fall_A": float(D.h[A_WIN[0]] - D.l[A_WIN[1]]), "fall_C": float(D.h[C_WIN[0]] - D.l[C_WIN[1]]),
    "buy_candidates": {k: [v[0], v[1]] for k, v in BUY.items()}, "merged_groups_in_window": len(MERGED),
    "total_bars": len(D.t), "total_strokes": len(D.bi), "total_segments": len(D.xd),
}


def seg_xy(x0=X0, x1=X1):
    """Segment polyline clipped to [x0, x1] by linear interpolation on the segment chord."""
    xs, ps = [], []
    for a, pa, b, pb, _ in D.xd:
        if b < x0 or a > x1:
            continue
        ca, cb = max(a, x0), min(b, x1)
        ya, yb = np.interp([ca, cb], [a, b], [pa, pb])
        if not xs:
            xs, ps = [ca], [ya]
        xs.append(cb)
        ps.append(yb)
    return xs, ps


def candles(ax, x0=X0, x1=X1, up=UP, dn=DN, w=0.6, lw=0.6, alpha=1.0, edge=None, z=3):
    for i in range(x0, x1 + 1):
        col = up if D.c[i] >= D.o[i] else dn
        ax.vlines(i, D.l[i], D.h[i], color=edge or col, lw=lw, alpha=alpha, zorder=z)
        lo, hi = sorted((D.o[i], D.c[i]))
        ax.add_patch(Rectangle((i - w / 2, lo), w, max(hi - lo, 0.4), fc=col, ec=edge or col,
                               lw=lw * 0.6, alpha=alpha, zorder=z))


def strokes_xy(lg):
    return [lg[0][0]] + [b[2] for b in lg], [lg[0][1]] + [b[3] for b in lg]


def frame(ax, x0=X0, x1=X1, pad=6, below=22, above=22):
    ax.set_xlim(x0 - pad, x1 + pad)
    ax.set_ylim(D.l[x0:x1 + 1].min() - below, D.h[x0:x1 + 1].max() + above)


def save(fig, name):
    fig.savefig(OUT / name, dpi=170, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)


def label(ax, x, y, s, color="#333", fc="white", ec="none", size=8.5, z=9, **kw):
    ax.text(x, y, s, fontsize=size, color=color, zorder=z, bbox=dict(boxstyle="round,pad=0.25", fc=fc, ec=ec, lw=.8),
            **kw)


# ---------------------------------------------------------------- 00 game pattern sketches

def fig_patterns():
    fig, axs = plt.subplots(2, 3, figsize=(12, 7), facecolor="white")
    for ax in axs.flat:
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 7)
        ax.set_aspect("equal")
        ax.axis("off")
    ax = axs[0, 0]
    for k, (c, n) in enumerate((("#7d9fc4", "3★"), ("#9a6fd0", "4★"), ("#d8a646", "5★"))):
        x = 1.5 + k * 3.2
        ax.plot([x - 1.2, x], [6, 3.2], color=c, lw=3, alpha=.6)
        ax.scatter([x], [3.2], s=420, marker="*", c=c, edgecolors="white", zorder=3)
        ax.text(x, 1.9, n, ha="center", fontsize=10, color=c)
    ax.text(5, 0.6, "先见颜色，后见物品：冷 → 暖 → 金", ha="center", fontsize=9)
    ax.set_title("原神：祈愿流星（示意）", fontsize=10, loc="left")
    ax = axs[0, 1]
    for k, (n, c) in enumerate((("风", "#5fc9b3"), ("岩", "#e2a93b"), ("冰", "#8fd0e8"), ("水", "#3d7fd6"),
                                ("雷", "#a05ad8"), ("草", "#7cb342"), ("火", "#ec4923"))):
        x, y = 1.2 + (k % 4) * 2.5, 4.6 - (k // 4) * 2.4
        ax.add_patch(Circle((x, y), .85, fc=c, ec=GOLD, lw=2))
        ax.text(x, y, n, ha="center", va="center", fontsize=11, color="white", weight="bold")
    ax.text(5, 0.4, "一种元素一种颜色，伤害数字、图标、文字通用", ha="center", fontsize=9)
    ax.set_title("原神：元素色（示意）", fontsize=10, loc="left")
    ax = axs[0, 2]
    ax.add_patch(Rectangle((0.3, 0.8), 2.4, 5.6, fc="#131a33", ec="#d8b86a"))
    for k in range(5):
        ax.add_patch(Circle((1.5, 5.6 - k * 1.1), .42, fc="#2b3769" if k else "#d8b86a", ec="white", lw=1))
    ax.text(3.2, 5.6, "← 下一个行动", va="center", fontsize=9)
    ax.text(3.2, 3.4, "行动顺序条：\n未来事件排队", va="center", fontsize=9)
    ax.set_title("星穹铁道：行动顺序条（示意）", fontsize=10, loc="left")
    ax = axs[1, 0]
    for i in range(4):
        for j in range(3):
            ax.add_patch(FancyBboxPatch((0.6 + i * 2.2, 0.8 + j * 1.9), 1.9, 1.6, boxstyle="round,pad=0.05",
                                        fc="#1d2a24", ec="#555", lw=2))
            if (i, j) in ((1, 1), (2, 1), (2, 2)):
                ax.add_patch(Rectangle((0.8 + i * 2.2, 1.0 + j * 1.9), 1.5, 1.2, fc="#9ef0b0", alpha=.35))
    ax.set_title("绝区零：空洞电视格（示意）", fontsize=10, loc="left")
    ax = axs[1, 1]
    for (x, y, t) in ((0.5, 4.2, "传感器"), (0.5, 1.2, "计数器"), (5.6, 2.7, "与门")):
        ax.add_patch(FancyBboxPatch((x, y), 3.2, 1.6, boxstyle="round,pad=0.05", fc="#3b3f46", ec="#9aa3ad"))
        ax.text(x + 1.6, y + .8, t, ha="center", va="center", color="#ffd479", fontsize=9)
    for y in (5.0, 2.0):
        ax.plot([3.7, 5.6], [y, 3.5], color="#ffcf3a", lw=2.2)
    ax.set_title("小小大星球2：芯片与导线（示意）", fontsize=10, loc="left")
    ax = axs[1, 2]
    for k, c in enumerate(("#cbb38c", "#d9c29b", "#e8d8b6")):
        y = 4.4 - k * 1.7
        ax.add_patch(Polygon([[0.5, y], [7.5, y], [9.3, y + 1.5], [2.3, y + 1.5]], fc=c, ec="#6b4b2a", alpha=.95))
    ax.scatter([4.5], [2.0], s=200, c="#e8b04a", edgecolors="#6b4b2a", zorder=5)
    ax.text(5, 0.1, "三层平面：后、中、前", ha="center", fontsize=9)
    ax.set_title("小小大星球：三层景深（示意）", fontsize=10, loc="left")
    fig.suptitle("游戏界面模式的自绘示意草图（非截图；实物见附录A链接）", fontsize=12, x=0.02, ha="left")
    save(fig, "fig00_patterns.png")


# ---------------------------------------------------------------- 01 baseline

def fig_baseline():
    fig, (ax, am) = plt.subplots(2, 1, figsize=(11, 6.4), height_ratios=[3, 1], sharex=True)
    candles(ax)
    xs, ps = strokes_xy(BI)
    ax.plot(xs, ps, color="#222", lw=1.0, zorder=5, label="笔")
    sx, sy = seg_xy()
    ax.plot(sx, sy, color="#1f7a3a", lw=3, alpha=.8, zorder=4, label="线段（窗口两端按弦截取）")
    for k, (a, b, lo, hi, _) in enumerate(ZS):
        ax.add_patch(Rectangle((a, lo), b - a, hi - lo, fc="none", ec="#e08a1e", lw=2, zorder=6))
        label(ax, a + 2, hi + 6, f"Z{k+1}", color="#c46f0a", fc="white")
    for k, (x, y) in BUY.items():
        ax.annotate(f"{k}类买点候选", (x, y), (x + 8, y - 30), color="#b03030", fontsize=8.5,
                    arrowprops=dict(arrowstyle="-|>", color="#b03030"), zorder=10)
    ax.legend(loc="upper right", fontsize=8, frameon=False)
    frame(ax, below=40)
    ax.set_ylabel("价格")
    ax.set_title("基线：DCE豆粕 15分钟，2024-11-22 至 2024-12-30（chan.py 式配色；红涨绿跌为中国习惯）",
                 fontsize=10, loc="left")
    xs_ = np.arange(X0, X1 + 1)
    am.bar(xs_, HIST[X0:X1 + 1], color=np.where(HIST[X0:X1 + 1] >= 0, UP, DN), width=0.8)
    am.plot(xs_, DIF[X0:X1 + 1], color="#333", lw=.8)
    am.plot(xs_, DEA[X0:X1 + 1], color="#e08a1e", lw=.8)
    for w, lab in ((A_WIN, "A"), (C_WIN, "C")):
        am.axvspan(*w, color="#999", alpha=.2)
        am.text((w[0] + w[1]) / 2, HIST[X0:X1].min() * 0.95, lab, fontsize=9, ha="center")
    am.set_ylabel("MACD")
    for a_ in (ax, am):
        a_.spines[["top", "right"]].set_visible(False)
    save(fig, "fig01_baseline.png")


# ---------------------------------------------------------------- 02 Teyvat style board

def fig_teyvat_board():
    fig = plt.figure(figsize=(11, 5.4), facecolor="#f6efe0")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 110)
    ax.set_ylim(0, 54)
    ax.axis("off")
    ax.text(3, 50, "Teyvat 皮肤 · 风格板（自绘近似色，非官方取色）", fontsize=14, color=BROWN, weight="bold")
    ax.text(3, 45.5, "颜色 = 概念（每个概念一个固定色，红绿留给K线）", fontsize=11, color=BROWN, weight="bold")
    elems = [("顶分型", H_TOP), ("底分型", H_BOT), ("笔", H_BI), ("线段", H_XD), ("背驰", H_BC), ("买卖点", H_BSP),
             ("中枢", CREAM)]
    for k, (n, c) in enumerate(elems):
        x = 4 + k * 15
        ax.add_patch(Circle((x + 5, 36), 4.2, fc=c, ec=GOLD, lw=2.5))
        ax.add_patch(Polygon([[x + 5, 39], [x + 6.2, 36], [x + 5, 33], [x + 3.8, 36]], fc="white", alpha=.6))
        ax.text(x + 5, 29.5, n, ha="center", fontsize=9.5, color=BROWN)
    ax.text(3, 24.5, "星数与框线粗细 = 级别（借自稀有度阶梯，不再占用颜色）", fontsize=11, color=BROWN, weight="bold")
    for k, (n, s) in enumerate((("1分钟", 1), ("5分钟", 2), ("15分钟·笔", 3), ("15分钟·线段", 4), ("日线", 5))):
        x = 4 + k * 21
        ax.add_patch(FancyBboxPatch((x, 8.5), 17, 12.5, boxstyle="round,pad=0.4,rounding_size=1.5",
                                    fc="#fbf5e6", ec=GOLD, lw=0.8 + s * 0.8))
        ax.text(x + 8.5, 15.5, "★" * s, ha="center", fontsize=11, color="#b8862e")
        ax.text(x + 8.5, 10.2, n, ha="center", fontsize=9, color=BROWN)
    ax.text(3, 3, "买卖点类别用罗马数字 Ⅰ Ⅱ Ⅲ，不用星；奶油底深色字承载密集数字。", fontsize=9, color="#6b5a45")
    save(fig, "fig02_teyvat_board.png")


# ---------------------------------------------------------------- 03 Teyvat chart

def gold_box(ax, a, b, lo, hi, text=None, stars=1):
    lw = 0.8 + stars * 0.8
    ax.add_patch(Rectangle((a, lo), b - a, hi - lo, fc="#efdcae", ec="none", alpha=.85, zorder=2))
    ax.add_patch(Rectangle((a, lo), b - a, hi - lo, fc="none", ec="#a8803f", lw=lw, zorder=6))
    if text:
        label(ax, a + 2, hi + 7, text + "  " + "★" * stars, color="#6b5a45", fc="#fbf5e6", ec=GOLD, size=8)


def badge(ax, k, x, y, dy=-26, fc=H_BSP):
    ax.scatter([x], [y + dy], s=430, c=fc, edgecolors="#fff4d0", linewidths=2, zorder=9)
    ax.text(x, y + dy, ROMAN[k], ha="center", va="center", fontsize=10, color="white", weight="bold", zorder=10)
    ax.plot([x, x], [y + dy + 7, y - 1], color="#8a6b3a", lw=.8, zorder=9)


def teyvat_layers(ax, x0, x1, merged=True, labels=True):
    if merged:
        for a, b, lo, hi in MERGED:
            if a >= x0 and b <= x1:
                ax.add_patch(Rectangle((a - .45, lo), b - a + .9, hi - lo, fc="#d5dbe0", ec="#8a8a8a", lw=.6,
                                       alpha=.45, zorder=2.5))
    candles(ax, x0, x1, alpha=.6, lw=.5)
    for k, (a, b, lo, hi, _) in enumerate(ZS):
        if a >= x0 and b <= x1:
            gold_box(ax, a, b, lo, hi, f"Z{k+1}" if labels else None, stars=3)
    lg = [s for s in BI if s[0] >= x0 and s[2] <= x1]
    xs, ps = strokes_xy(lg)
    ax.plot(xs, ps, color="#bfe6f5", lw=4, alpha=.8, zorder=4, solid_capstyle="round")
    ax.plot(xs, ps, color=H_BI, lw=1.1, zorder=5)
    for b in lg:
        top = b[4] == -1
        ax.scatter([b[0]], [b[1]], s=28, marker="D", c=H_TOP if top else H_BOT,
                   edgecolors="white", linewidths=.6, zorder=7)
    sx, sy = seg_xy(x0, x1)
    ax.plot(sx, sy, color=H_XD, lw=3.4, alpha=.85, zorder=4.5, path_effects=[pe.withStroke(linewidth=6, foreground="white")])


def fig_teyvat_chart():
    fig, ax = plt.subplots(figsize=(11, 5.8), facecolor="#fbf7ee")
    ax.set_facecolor("#f7f0e2")
    teyvat_layers(ax, X0, X1)
    for k, (x, y) in BUY.items():
        badge(ax, k, x, y)
    card = "笔中枢 ★★★\n" + "\n".join(f"Z{k+1}  ZD {c[2]:.0f} · ZG {c[3]:.0f}" for k, c in enumerate(ZS))
    ax.text(X0 + 2, D.l[X0:X1].min() - 38, card, fontsize=8.5, color=BROWN, va="bottom", zorder=12,
            bbox=dict(boxstyle="round,pad=0.5", fc="#fbf5e6", ec=GOLD, lw=1.2))
    ax.text(X1 - 4, D.h[X0:X1].max() + 10, "趋势·下跌（三个依次下移的笔中枢）→ 反转", fontsize=10, color="#fbf7ee", ha="right",
            bbox=dict(boxstyle="round,pad=0.35", fc="#6b5a45", ec=GOLD, lw=1.5))
    frame(ax, below=45, above=30)
    for s in ax.spines.values():
        s.set_color(GOLD)
    ax.tick_params(colors="#6b5a45", labelsize=8)
    ax.set_title("Teyvat 皮肤：同一窗口、同一坐标，换材质不换位置", fontsize=11, color=BROWN, loc="left")
    save(fig, "fig03_teyvat_chart.png")


def fig_teyvat_levels():
    """Two levels on one chart: stroke centers (3 stars, thin frame) and segment centers (4 stars, thick frame)."""
    x0, x1 = 150, 1180
    fig, ax = plt.subplots(figsize=(11, 5.6), facecolor="#fbf7ee")
    ax.set_facecolor("#f7f0e2")
    for a, b, lo, hi, _ in ZS_XD:
        if b >= x0 and a <= x1:
            a_, b_ = max(a, x0), min(b, x1)
            ax.add_patch(Rectangle((a_, lo), b_ - a_, hi - lo, fc="#e9d3a0", ec="#8a6b3a", lw=4, alpha=.6, zorder=1.5))
            label(ax, a_ + 4, hi + 8, f"线段级中枢 ZD {lo:.0f} · ZG {hi:.0f}  ★★★★", color="#5a4520", fc="#fbf5e6",
                  ec="#8a6b3a", size=8)
    candles(ax, x0, x1, alpha=.35, lw=.4, w=.5)
    for a, b, lo, hi, _ in ZS_ALL:
        if a >= x0 and b <= x1:
            ax.add_patch(Rectangle((a, lo), b - a, hi - lo, fc="none", ec="#a8803f", lw=1.2, zorder=6))
    lg = [s for s in D.bi if s[0] >= x0 and s[2] <= x1]
    xs, ps = strokes_xy(lg)
    ax.plot(xs, ps, color=H_BI, lw=.9, zorder=5)
    sx, sy = seg_xy(x0, x1)
    ax.plot(sx, sy, color=H_XD, lw=3.6, zorder=4.5, path_effects=[pe.withStroke(linewidth=6, foreground="white")])
    ax.text(x0 + 5, D.l[x0:x1].min() - 30, "细框 ★★★ = 笔级中枢；粗框 ★★★★ = 线段级中枢；颜色不随级别变", fontsize=9,
            color=BROWN, bbox=dict(boxstyle="round,pad=0.3", fc="#fbf5e6", ec=GOLD))
    frame(ax, x0, x1, below=45, above=35)
    ax.tick_params(colors="#6b5a45", labelsize=8)
    ax.set_title("Teyvat 皮肤的两级视图：级别由星数与框线粗细表达（K 150–1180）", fontsize=11, color=BROWN, loc="left")
    save(fig, "fig03b_teyvat_levels.png")


# ---------------------------------------------------------------- 04 divergence card

def fig_divergence_card():
    fig = plt.figure(figsize=(9, 4.6), facecolor="#2b2f45")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 46)
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((3, 3), 40, 40, boxstyle="round,pad=0,rounding_size=2", fc=H_BC, ec="#d8a646", lw=2))
    ax.add_patch(FancyBboxPatch((3, 3), 40, 24, boxstyle="round,pad=0,rounding_size=2", fc=CREAM, ec="none"))
    ax.text(5, 39, "背驰比较 · 15分钟", fontsize=12, color="white", weight="bold")
    ax.text(5, 34.5, "主属性：MACD负柱面积比 C / A", fontsize=9, color=CREAM)
    ax.text(5, 29.5, f"{C_AREA / A_AREA:.2f}", fontsize=22, color="white", weight="bold")
    rows = [("A 段面积", f"{A_AREA:.1f}"), ("C 段面积", f"{C_AREA:.1f}"),
            ("A 段跌幅", f"{CHECK['fall_A']:.0f}"), ("C 段跌幅", f"{CHECK['fall_C']:.0f}")]
    for k, (n, v) in enumerate(rows):
        y = 22 - k * 4.7
        ax.text(6, y, "◆ " + n, fontsize=9.5, color=BROWN)
        ax.text(40, y, v, fontsize=9.5, color=BROWN, ha="right", family=CJK)
    ax.text(6, 4.5, "A、C 为作图选的示意窗口，背驰规则尚未定稿", fontsize=7.5, color="#8a6b3a")
    bx = fig.add_axes([0.56, 0.18, 0.4, 0.66], facecolor="#2b2f45")
    bx.barh([1, 0], [A_AREA, C_AREA], color=[GOLD, H_BC], height=.5)
    for y, v in ((1, A_AREA), (0, C_AREA)):
        bx.text(v + 2, y, f"{v:.1f}", va="center", color="white", fontsize=10)
    bx.set_yticks([1, 0], ["A", "C"], color="white")
    bx.tick_params(colors="#c8c8d8")
    for s in bx.spines.values():
        s.set_visible(False)
    bx.set_title("对齐条形：同一基线比长度，不比纹理面积", color=CREAM, fontsize=9)
    save(fig, "fig04_divergence_card.png")


# ---------------------------------------------------------------- 05 star map

def fig_starmap():
    fig, ax = plt.subplots(figsize=(11, 6), facecolor="#0d1430")
    ax.set_facecolor("#0d1430")
    ax.scatter(RNG.uniform(0, 100, 260), RNG.uniform(0, 62, 260), s=RNG.uniform(.2, 3, 260), c="white", alpha=.45)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 62)
    ax.axis("off")
    n = len(D.xd)
    nodes = [D.xd[0][0]] + [s[2] for s in D.xd]
    vals = [D.xd[0][1]] + [s[3] for s in D.xd]
    px = 6 + np.array(nodes) / len(D.t) * 88
    pv = np.array(vals)
    py = 45 + (pv - pv.min()) / (pv.max() - pv.min()) * 12
    sel = [i for i, s in enumerate(D.xd) if s[2] >= X0 and s[0] <= X1]
    ax.plot(px, py, color="#8a7a50", lw=1.2)
    for i in sel:
        ax.plot(px[i:i + 2], py[i:i + 2], color="#ffcf5a", lw=3.2)
    ax.scatter(px, py, s=16, c="#f3e1a6", edgecolors="white", linewidths=.3, zorder=4)
    ax.text(3, 60, f"层 1 · 线段航线（全部 {n} 段；金色 = 选中窗口内的线段）", color="#f3e1a6", fontsize=10)
    xa, xb = px[sel[0]], px[sel[-1] + 1]
    ax.add_patch(Polygon([[xa, 44], [xb, 44], [96, 37], [4, 37]], fc="#ffcf5a", alpha=.07, ec="#ffcf5a", lw=.6, ls="--"))
    xs, ps = strokes_xy(BI)
    sx = 6 + (np.array(xs) - X0) / (X1 - X0) * 88
    lo, hi = min(ps), max(ps)
    sy = 9 + (np.array(ps) - lo) / (hi - lo) * 25
    for k, c in enumerate(ZS):
        x0_, x1_ = 6 + (c[0] - X0) / (X1 - X0) * 88, 6 + (c[1] - X0) / (X1 - X0) * 88
        y0_, y1_ = 9 + (c[2] - lo) / (hi - lo) * 25, 9 + (c[3] - lo) / (hi - lo) * 25
        ax.add_patch(FancyBboxPatch((x0_, y0_), x1_ - x0_, max(y1_ - y0_, .5), boxstyle="round,pad=0.3",
                                    fc="#1e3a7a", ec="#8fb3ff", lw=1, alpha=.85, zorder=2))
        ax.text(x0_, y1_ + 1, f"Z{k+1}", color="#cfe0ff", fontsize=8)
    ax.plot(sx, sy, color="white", lw=1, zorder=3)
    ax.scatter(sx, sy, s=16, c="#8fb3ff", edgecolors="white", linewidths=.5, zorder=4)
    ax.text(3, 35.5, f"层 2 · 窗口内的 {len(BI)} 笔与笔中枢（蓝色站台）", color="#cfe0ff", fontsize=10)
    for k, t in enumerate(["下一分型?", "末笔未确认", "是否离开中枢?"]):
        ax.add_patch(FancyBboxPatch((3 + k * 12, 1.2), 11, 3.5, boxstyle="round,pad=0.2", fc="#26305a", ec="#d8b86a",
                                    lw=.9, ls="--"))
        ax.text(8.5 + k * 12, 2.95, t, ha="center", va="center", color="#f3e1a6", fontsize=8)
    ax.text(41, 2.95, "← 行动序列：待确认事件排队（虚线框 = 可变）", color="#9fb0d8", fontsize=8, va="center")
    ax.set_title("Astral 皮肤：区间套 = 星图下钻（航线 → 站台）", color="#f3e1a6", fontsize=11, loc="left")
    save(fig, "fig05_starmap.png")


# ---------------------------------------------------------------- 06 Astral chart + focus

def fig_astral_chart():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8), facecolor="#0d1430")
    for j, ax in enumerate(axs):
        focus = j == 1
        ax.set_facecolor("#111a3d" if not focus else "#0b0b0d")
        candles(ax, up="#9a9a9a" if focus else "#ff7a7a", dn="#4a4a4a" if focus else "#5fd3a0", alpha=.35 if focus else .8,
                lw=.5)
        for a, b, lo, hi, _ in ZS:
            ax.add_patch(Rectangle((a, lo), b - a, hi - lo, fc="#2a4a9a" if not focus else "none",
                                   ec="#8fb3ff" if not focus else "#b48cff", lw=1.2, alpha=.7, zorder=2))
        xs, ps = strokes_xy(BI)
        ax.plot(xs, ps, color="white", lw=1.8 if focus else 1, zorder=5)
        sx, sy = seg_xy()
        if not focus:
            ax.plot(sx, sy, color="#d8b86a", lw=4.5, zorder=4)
            ax.plot(sx, sy, color="#111a3d", lw=1.6, zorder=4.2)
        else:
            ax.plot(sx, sy, color="#444", lw=2, zorder=4)
        ax.scatter([b[0] for b in BI], [b[1] for b in BI], s=10, c="#8fb3ff" if not focus else "white", zorder=6)
        frame(ax)
        ax.tick_params(colors="#9fb0d8", labelsize=7)
        for s in ax.spines.values():
            s.set_color("#2c3a70")
        ax.set_title("常规：金色双轨 = 线段，白线 = 笔" if not focus else "聚焦模式：黑底、白笔、一个强调色（紫框 = 笔中枢）",
                     color="#f3e1a6", fontsize=10, loc="left")
    save(fig, "fig06_astral_chart.png")


# ---------------------------------------------------------------- 07 comic

def fig_comic():
    fig = plt.figure(figsize=(12.5, 5.4), facecolor="#1b1b1e")
    cuts = [X0, 600, 830, 915, X1]
    caps = ["① 第一中枢 Z1", "② 跌出 Z1，形成 Z2", "③ 新低，形成 Z3：力度衰减?", "④ 反转：Ⅰ、Ⅱ、Ⅲ类买点候选"]
    w = 0.215
    for k in range(4):
        a, b = cuts[k], cuts[k + 1]
        ax = fig.add_axes([0.04 + k * (w + 0.03), 0.08, w, 0.78])
        ax.set_facecolor("#f4f1e8")
        candles(ax, a, b, edge="#1b1b1e", lw=.7)
        lg = [s for s in BI if s[2] > a and s[0] < b]
        xs, ps = strokes_xy(lg)
        ax.plot(xs, ps, color="#1b1b1e", lw=3, zorder=5)
        ax.plot(xs, ps, color="#f5c518", lw=1.2, zorder=5.1)
        for (za, zb, lo, hi, _) in ZS:
            if zb > a and za < b:
                ax.add_patch(Rectangle((za, lo), zb - za, hi - lo, fc="#3a3f4a", ec="#1b1b1e", lw=2, alpha=.85, zorder=2))
                for yy in np.arange(lo, hi, 2):
                    ax.plot([za, zb], [yy, yy], color="#8a93a6", lw=.3, alpha=.5, zorder=2.1)
        ax.set_xlim(a, b)
        lo_, hi_ = D.l[a:b + 1].min(), D.h[a:b + 1].max()
        ax.set_ylim(lo_ - 25, hi_ + 30)
        ax.set_xticks([a, b])
        ax.tick_params(labelsize=7, colors="#bbb")
        for s in ax.spines.values():
            s.set_linewidth(3)
            s.set_color("#1b1b1e")
        ax.text(0.03, 0.97, caps[k], transform=ax.transAxes, va="top", fontsize=9, color="#1b1b1e", weight="bold",
                bbox=dict(boxstyle="square,pad=0.3", fc="#f5c518", ec="#1b1b1e", lw=1.5), zorder=12)
        if k == 2:
            ax.annotate(f"背驰?\nC/A={C_AREA / A_AREA:.2f}", (868, D.l[868] + 4), (0.62, 0.55), textcoords="axes fraction",
                        fontsize=12, color="#1b1b1e", weight="bold", ha="center",
                        bbox=dict(boxstyle="round4,pad=0.4", fc="white", ec="#1b1b1e", lw=2),
                        arrowprops=dict(arrowstyle="-", color="#1b1b1e", lw=2), zorder=12)
        for n, (x, y) in BUY.items():
            if a <= x <= b:
                ax.text(x, y - 8, ROMAN[n], ha="center", va="top", fontsize=11, color="#1b1b1e", weight="bold", rotation=8,
                        bbox=dict(boxstyle="round,pad=0.25", fc="#f5c518", ec="#1b1b1e", lw=1.5), zorder=12)
    fig.suptitle("Hollow 皮肤：走势回放 = 四格漫画（格与格首尾相接，边界在真实K线上）", color="#f5c518", fontsize=12, x=0.04,
                 ha="left")
    save(fig, "fig07_comic.png")
    CHECK["comic_cuts"] = cuts


# ---------------------------------------------------------------- 08 TV wall

def fig_tvwall():
    fig = plt.figure(figsize=(11, 6.2), facecolor="#141416")
    tiles = [("线段级 · 全历史（黄框 = 当前窗口）", 0, len(D.t) - 1, "xd", (X0, X1)),
             ("笔级 · 当前窗口（黄框 = Z3 附近）", X0, X1, "bi", (800, 930)),
             ("K线 · Z3 附近", 800, 930, "k", None),
             ("MACD · 当前窗口（A、C）", X0, X1, "macd", None)]
    for k, (name, a, b, kind, link) in enumerate(tiles):
        r, c = divmod(k, 2)
        ax = fig.add_axes([0.03 + c * 0.48, 0.5 - r * 0.46, 0.45, 0.38])
        ax.set_facecolor("#1f1c18")
        g = "#ffc46b"
        if kind == "xd":
            xs, ps = strokes_xy(D.xd)
            ax.plot(xs, ps, color=g, lw=1)
            for za, zb, lo, hi, _ in ZS_XD:
                ax.add_patch(Rectangle((za, lo), zb - za, hi - lo, fc=g, alpha=.18, ec=g, lw=.8))
        elif kind == "bi":
            xs, ps = strokes_xy(BI)
            ax.plot(xs, ps, color=g, lw=1.1)
            for za, zb, lo, hi, _ in ZS:
                ax.add_patch(Rectangle((za, lo), zb - za, hi - lo, fc=g, alpha=.18, ec=g, lw=.8))
        elif kind == "k":
            candles(ax, a, b, up="#bdbdbd", dn="#6e6e6e", w=.7)
            z = ZS[2]
            ax.add_patch(Rectangle((z[0], z[2]), z[1] - z[0], z[3] - z[2], fc=g, alpha=.15, ec=g, lw=1))
        else:
            xs_ = np.arange(a, b + 1)
            ax.bar(xs_, HIST[a:b + 1], color=np.where(HIST[a:b + 1] >= 0, "#bdbdbd", "#6e6e6e"), width=.8)
            for w_ in (A_WIN, C_WIN):
                ax.axvspan(*w_, color="#ffc46b", alpha=.25)
        if link:
            yl = ax.get_ylim()
            ax.add_patch(Rectangle((link[0], yl[0]), link[1] - link[0], yl[1] - yl[0], fc="none", ec="#f5c518", lw=1.6,
                                   zorder=8))
        ax.set_xlim(a, b)
        for y in np.linspace(*ax.get_ylim(), 60):
            ax.axhline(y, color="black", lw=.4, alpha=.25)
        ax.set_xticks([])
        ax.set_yticks([])
        for s in ax.spines.values():
            s.set_linewidth(6)
            s.set_color("#3a3a40")
        ax.text(0.02, 0.9, name, transform=ax.transAxes, color=g, fontsize=9, zorder=10,
                bbox=dict(boxstyle="square,pad=0.25", fc="#141416", ec="none", alpha=.85))
    fig.suptitle("Hollow 皮肤：电视墙 = 同一时刻的多级别并排；黄框指向下一格放大的范围", color="#f5c518", fontsize=12,
                 x=0.03, ha="left")
    save(fig, "fig08_tvwall.png")


# ---------------------------------------------------------------- 09 Craftworld

FELT = "#5b7fb8"


def felt(ax, a, b, lo, hi, color=FELT, z=1.5):
    ax.add_patch(FancyBboxPatch((a, lo), b - a, hi - lo, boxstyle="round,pad=0,rounding_size=1", fc=color, ec="none",
                                zorder=z))
    nn = int((b - a) * (hi - lo) / 4) + 20
    ax.scatter(RNG.uniform(a, b, nn), RNG.uniform(lo, hi, nn), s=1.2, c="white", alpha=.25, zorder=z + .1)
    t = np.linspace(0, 1, 40)
    for (xa, ya, xb, yb) in ((a, lo, b, lo), (b, lo, b, hi), (b, hi, a, hi), (a, hi, a, lo)):
        ax.plot(xa + (xb - xa) * t, ya + (yb - ya) * t, color="#fff3d6", lw=1.2, ls=(0, (3, 2.5)), zorder=z + .2)


def craft_layers(ax, x0, x1, labels=True):
    ax.set_facecolor("#d8b48c")
    ax.scatter(RNG.uniform(x0 - 6, x1 + 6, 3000), RNG.uniform(D.l[x0:x1].min() - 60, D.h[x0:x1].max() + 60, 3000),
               s=.8, c="#8a6440", alpha=.25, zorder=0)
    for k, (a, b, lo, hi, _) in enumerate(ZS):
        if a >= x0 and b <= x1:
            felt(ax, a, b, lo, hi)
            if labels:
                ax.text(a, hi + 16, f"中枢 {k+1}", fontsize=8.5, color="#4a3420", zorder=12,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#e9d3a8", ec="#8a6440", lw=1.2))
                ax.plot([a + 4, a + 4], [hi + 1, hi + 15], color="#4a3420", lw=.8, zorder=11)
    for i in range(x0, x1 + 1):
        col = "#f2e6d0" if D.c[i] >= D.o[i] else "#9c7a56"
        lo, hi = sorted((D.o[i], D.c[i]))
        ax.vlines(i, D.l[i], D.h[i], color="#5a4026", lw=.5, zorder=3)
        ax.add_patch(Rectangle((i - .35, lo), .7, max(hi - lo, .5), fc=col, ec="#5a4026", lw=.3, zorder=3))
    lg = [s for s in BI if s[0] >= x0 and s[2] <= x1]
    xs, ps = strokes_xy(lg)
    ax.plot(xs, ps, color="#fdfaf2", lw=1.3, zorder=5, path_effects=[pe.withStroke(linewidth=2.4, foreground="#6b4b2a")])
    ax.scatter(xs, ps, s=40, c="#f2c14e", edgecolors="#7a5a1f", linewidths=.8, zorder=6)
    sx, sy = seg_xy(x0, x1)
    ax.plot(sx, sy, color="#a56a2f", lw=6, zorder=4.5, solid_capstyle="round",
            path_effects=[pe.withStroke(linewidth=8, foreground="#5a3a1a")])
    ax.plot(sx, sy, color="#d9a066", lw=1.2, zorder=4.6)


def fig_craftworld():
    fig, ax = plt.subplots(figsize=(11, 6), facecolor="#c9a27a")
    craft_layers(ax, X0, X1)
    for k, (x, y) in BUY.items():
        ax.scatter([x], [y - 30], s=520, c="#a8e0ff", edgecolors="white", linewidths=2, alpha=.95, zorder=8)
        ax.text(x, y - 30, ROMAN[k], ha="center", va="center", fontsize=11, color="#1f4a6b", weight="bold", zorder=9)
        ax.plot([x, x], [y - 22, y - 2.5], color="#6b4b2a", lw=1, ls=":", zorder=8)
    ax.text(X1 - 4, D.h[X0:X1].max() + 14, "木牌：趋势 · 下跌 → 反转", fontsize=10, color="#3a2614", ha="right",
            bbox=dict(boxstyle="sawtooth,pad=0.4", fc="#c08a50", ec="#5a3a1a", lw=1.5), zorder=12)
    frame(ax, below=50, above=35)
    ax.tick_params(colors="#4a3420", labelsize=8)
    ax.set_title("Craftworld 皮肤：毛毡中枢、图钉分型、线绳笔、木杆线段、泡泡买点", fontsize=11, color="#3a2614", loc="left")
    save(fig, "fig09_craftworld.png")


# ---------------------------------------------------------------- 10 microchip

def chip(ax, x, y, w, h, title, lines, fc="#3b3f46"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc=fc, ec="#9aa3ad", lw=1.5))
    for k in range(int(w // 2)):
        ax.add_patch(Rectangle((x + 1 + k * 2, y - 1), .8, 1, fc="#c7ccd2"))
        ax.add_patch(Rectangle((x + 1 + k * 2, y + h), .8, 1, fc="#c7ccd2"))
    ax.text(x + 1.2, y + h - 2.4, title, color="#ffd479", fontsize=9.5, weight="bold")
    for k, s in enumerate(lines):
        ax.text(x + 1.2, y + h - 5.4 - k * 2.6, s, color="#e6e9ee", fontsize=8.5, family=CJK)


def wire(ax, p, q, lit=True):
    t = np.linspace(0, 1, 50)
    xs = p[0] + (q[0] - p[0]) * t
    ys = p[1] + (q[1] - p[1]) * t + np.sin(t * np.pi) * 2.5
    ax.plot(xs, ys, color="#ffcf3a" if lit else "#777", lw=2.4, solid_capstyle="round")
    ax.plot(xs, ys, color="#fff6c8" if lit else "#999", lw=.7)


def fig_microchip():
    fig = plt.figure(figsize=(11, 5.8), facecolor="#2a2d33")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 110)
    ax.set_ylim(0, 58)
    ax.axis("off")
    ax.add_patch(Rectangle((2, 2), 106, 54, fc="#1f5a3e", ec="#0f2d1f", lw=3))
    for gx in np.arange(4, 108, 4):
        ax.plot([gx, gx], [3, 55], color="#2c7a55", lw=.3)
    for gy in np.arange(4, 56, 4):
        ax.plot([3, 107], [gy, gy], color="#2c7a55", lw=.3)
    ax.text(4, 52.5, f"“下跌走势”芯片（K {X0}→{BUY[1][0]}）打开后的电路板", color="#ffd479", fontsize=11, weight="bold")
    z2, z3 = ZS[1], ZS[2]
    chip(ax, 5, 31, 24, 15, "中枢 Z2", [f"ZD {z2[2]:.0f}", f"ZG {z2[3]:.0f}", f"K {int(z2[0])}–{int(z2[1])}"])
    chip(ax, 5, 9, 24, 15, "中枢 Z3", [f"ZD {z3[2]:.0f}", f"ZG {z3[3]:.0f}", f"K {int(z3[0])}–{int(z3[1])}"])
    chip(ax, 40, 20, 26, 17, "比较器 A vs C", [f"A 面积 {A_AREA:6.1f}", f"C 面积 {C_AREA:6.1f}",
                                               f"C/A   {C_AREA / A_AREA:6.2f}", "C<A → 灯亮"])
    chip(ax, 79, 38, 25, 11, "Ⅰ类买点候选", [f"K {BUY[1][0]} · 价 {BUY[1][1]:.0f}"], fc="#2d4a6b")
    chip(ax, 79, 22, 25, 11, "Ⅱ类买点候选", [f"K {BUY[2][0]} · 价 {BUY[2][1]:.0f}"], fc="#2d4a6b")
    chip(ax, 79, 6, 25, 11, "Ⅲ类买点候选", [f"K {BUY[3][0]} · 价 {BUY[3][1]:.0f}"], fc="#2d4a6b")
    wire(ax, (29, 38), (40, 31))
    wire(ax, (29, 16), (40, 25))
    wire(ax, (66, 29), (79, 43))
    z4 = ZS[3]
    chip(ax, 40, 42, 26, 8.5, "中枢 Z4（上升侧）", [f"ZG {z4[3]:.0f} < Ⅲ {BUY[3][1]:.0f}"])
    wire(ax, (66, 45), (79, 14))
    wire(ax, (91.5, 38), (91.5, 33))
    ax.add_patch(Circle((63, 34), 1.3, fc="#ffcf3a", ec="white"))
    ax.add_patch(FancyBboxPatch((38, 4), 32, 11, boxstyle="round,pad=0.3", fc="#fff3a6", ec="#b89a2a", lw=1))
    ax.text(39, 12.4, "便签：A、C 为作图示意窗口；", fontsize=8, color="#5a4a10")
    ax.text(39, 9.2, "背驰与买卖点规则尚未定稿。", fontsize=8, color="#5a4a10")
    ax.text(39, 6.0, "导线 = 依据：Ⅰ←比较器，Ⅲ←Z4，Ⅱ←Ⅰ", fontsize=8, color="#5a4a10")
    save(fig, "fig10_microchip.png")


# ---------------------------------------------------------------- 11 planes

def fig_planes():
    fig = plt.figure(figsize=(11, 6), facecolor="#efe3cc")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 120)
    ax.set_ylim(0, 78)
    ax.axis("off")
    sx, sy = seg_xy()
    lo = min(min(sy), D.l[X0:X1].min()) - 10
    hi = max(max(sy), D.h[X0:X1].max()) + 10

    def plane(dy, title, col, alpha):
        ax.add_patch(Polygon([[10, 8 + dy], [90, 8 + dy], [100, 30 + dy], [20, 30 + dy]], fc=col, ec="#6b4b2a", lw=1.5,
                             alpha=alpha, zorder=0.5 if not dy else 0.4))
        ax.text(101, 30 + dy, title, fontsize=10, color="#3a2614", va="center")

    def proj(x, p, dy):
        u, v = (x - X0) / (X1 - X0), (p - lo) / (hi - lo)
        return 10 + u * 80 + v * 10, 8 + dy + v * 22

    plane(34, "后层：上一级（线段与线段级中枢）", "#cbb38c", .92)
    for a, b, zlo, zhi, _ in ZS_XD:
        if b >= X0 and a <= X1:
            a_, b_ = max(a, X0), min(b, X1)
            q = [proj(a_, zlo, 34), proj(b_, zlo, 34), proj(b_, zhi, 34), proj(a_, zhi, 34)]
            ax.add_patch(Polygon(q, fc="#8a6b3a", alpha=.55, ec="#fff3d6", lw=1, ls="--"))
    ax.plot(*zip(*[proj(x, p, 34) for x, p in zip(sx, sy)]), color="#a56a2f", lw=5)
    plane(17, "中层：本级（笔与笔中枢）", "#d9c29b", .92)
    for a, b, zlo, zhi, _ in ZS:
        q = [proj(a, zlo, 17), proj(b, zlo, 17), proj(b, zhi, 17), proj(a, zhi, 17)]
        ax.add_patch(Polygon(q, fc=FELT, alpha=.85, ec="#fff3d6", lw=1, ls="--"))
    xs, ps = strokes_xy(BI)
    ax.plot(*zip(*[proj(x, p, 17) for x, p in zip(xs, ps)]), color="white", lw=1.2)
    plane(0, "前层：注释（贴纸、便签、导线）", "#e8d8b6", .5)
    for k, (x, y) in BUY.items():
        mx, my = proj(x, y, 17)
        fx, fy = proj(x, y, 0)
        ax.plot([mx, fx], [my, fy + 2.5], color="#6b4b2a", lw=.8, ls=":")
        ax.scatter([fx], [fy + 2.5], s=300, c="#a8e0ff", edgecolors="white", linewidths=1.5, zorder=5)
        ax.text(fx, fy + 2.5, ROMAN[k], ha="center", va="center", fontsize=9, weight="bold", color="#1f4a6b", zorder=6)
    fx, fy = proj(860, 2560, 0)
    ax.text(fx - 30, fy + 9, f"便签：C/A={C_AREA / A_AREA:.2f}", fontsize=8.5, color="#5a4a10",
            bbox=dict(boxstyle="round,pad=0.3", fc="#fff3a6", ec="#b89a2a"))
    ax.text(2, 75, "三层景深：每层一个级别，前层只放注释（借自 LittleBigPlanet 的三层平面）", fontsize=12, color="#3a2614",
            weight="bold")
    ax.text(2, 71.5, "示意投影，仅用于导航；读价位回到正视的二维图。点线把前层贴纸连回中层的价位。", fontsize=9, color="#6b4b2a")
    save(fig, "fig11_planes.png")


# ---------------------------------------------------------------- 12 tiny planet (polar wrap)

def fig_planet():
    fig, axs = plt.subplots(1, 2, figsize=(12, 6), facecolor="#bfe3f5")
    ax = axs[0]
    ax.set_facecolor("#bfe3f5")
    ax.set_aspect("equal")
    ax.axis("off")
    n = len(D.t)
    idx = np.arange(0, n, 4)
    theta = np.pi / 2 - 2 * np.pi * idx / n
    cmin, cmax = D.l.min(), D.h.max()
    base = 1.0

    def rad(p):
        return base + 0.55 * (p - cmin) / (cmax - cmin)

    r = rad(D.c[idx])
    ax.add_patch(Circle((0, 0), base, fc="#7cc36b", ec="#4f8f45", lw=2, zorder=1))
    ax.add_patch(Circle((0, 0), base * .93, fc="#94d17e", ec="none", zorder=1.1))
    ax.fill(np.r_[r * np.cos(theta), base * np.cos(theta[::-1])], np.r_[r * np.sin(theta), base * np.sin(theta[::-1])],
            fc="#d8b48c", ec="#8a6440", lw=.6, zorder=2)
    for a, b, lo, hi, _ in ZS_XD:
        th = np.linspace(np.pi / 2 - 2 * np.pi * a / n, np.pi / 2 - 2 * np.pi * b / n, 30)
        ax.fill(np.r_[rad(hi) * np.cos(th), rad(lo) * np.cos(th[::-1])],
                np.r_[rad(hi) * np.sin(th), rad(lo) * np.sin(th[::-1])], fc=FELT, alpha=.8, ec="white", lw=.8, zorder=3)
    for s in D.xd:
        if s[4] != -1:
            continue
        th = np.pi / 2 - 2 * np.pi * s[2] / n
        u = np.array([np.cos(th), np.sin(th)])
        v = np.array([-u[1], u[0]])
        rr = rad(s[3])
        p0, p1 = rr * u, (rr + .12) * u
        ax.plot(*zip(p0, p1), color="#3a2614", lw=1.2, zorder=4)
        ax.add_patch(Polygon([p1, p1 - .05 * u, p1 - .025 * u + .06 * v], fc="#f2c14e", ec="#3a2614", lw=.5, zorder=4))
    th = np.pi / 2 - 2 * np.pi * np.array([X0, X1]) / n
    for t_ in th:
        ax.plot([0, 1.7 * np.cos(t_)], [0, 1.7 * np.sin(t_)], color="#333", lw=.7, ls="--")
    ax.text(1.75 * np.cos(th.mean()), 1.75 * np.sin(th.mean()), "当前窗口", fontsize=9, ha="left")
    ax.text(0, 0.08, "2024-10 起点在正上方", ha="center", fontsize=9.5, color="#2d5a27")
    ax.text(0, -0.12, "顺时针至 2026-08", ha="center", fontsize=9.5, color="#2d5a27")
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.8, 1.8)
    ax.set_title("小星球总览（极坐标包裹）：时间 = 角度，价格 = 半径\n蓝块 = 线段级中枢，黄旗 = 下跌线段的低点；虚线 = 当前窗口",
                 fontsize=10, color="#1f3a4a")
    bx = axs[1]
    bx.set_facecolor("white")
    for rr in (1.0, 1.5):
        arc = np.linspace(0, 0.6, 30)
        bx.plot(rr * np.cos(arc), rr * np.sin(arc), color="#999", lw=.8)
        bx.plot([rr * np.cos(.3), (rr + .3) * np.cos(.3)], [rr * np.sin(.3), (rr + .3) * np.sin(.3)], lw=5, color="#e08a1e")
        a2 = np.linspace(0.08, 0.2, 20)
        bx.fill(np.r_[(rr + .3) * np.cos(a2), rr * np.cos(a2[::-1])], np.r_[(rr + .3) * np.sin(a2), rr * np.sin(a2[::-1])],
                fc=FELT, alpha=.6)
    bx.text(1.0, -0.25, "橙条：同一价差，径向长度相同\n蓝块：同一价差、同一时长的中枢\n靠外的中枢面积更大", fontsize=10, color="#333")
    bx.set_aspect("equal")
    bx.axis("off")
    bx.set_title("失真：径向长度保真，弧长与面积随半径变大\n→ 只作导航，不作比较", fontsize=10, color="#1f3a4a")
    save(fig, "fig12_tinyplanet.png")


# ---------------------------------------------------------------- 13 integrity (illustration)

def fig_integrity():
    fig, axs = plt.subplots(1, 3, figsize=(12, 4.2), facecolor="white", sharey=True)
    a, b = 800, 940
    z = ZS[2]
    for ax, name in zip(axs, ("基线", "Teyvat", "Craftworld")):
        if name == "基线":
            candles(ax, a, b, alpha=.6)
            lg = [s for s in BI if s[2] >= a and s[0] <= b]
            xs, ps = strokes_xy(lg)
            ax.plot(xs, ps, color="#222", lw=1.2, zorder=5)
            ax.add_patch(Rectangle((z[0], z[2]), z[1] - z[0], z[3] - z[2], fc="none", ec="#e08a1e", lw=2, zorder=6))
        elif name == "Teyvat":
            ax.set_facecolor("#f7f0e2")
            teyvat_layers(ax, a, b, labels=False)
        else:
            craft_layers(ax, a, b, labels=False)
        lg = [s for s in BI if s[2] >= a and s[0] <= b]
        xs, ps = strokes_xy(lg)
        ax.scatter(xs, ps, s=12, facecolors="none", edgecolors="#d63384", linewidths=1.2, zorder=20)
        for y in (z[2], z[3]):
            ax.axhline(y, color="#d63384", lw=.7, ls=":", zorder=20)
        ax.set_xlim(a, b)
        ax.set_ylim(D.l[a:b].min() - 20, D.h[a:b].max() + 20)
        ax.set_title(name, fontsize=10, loc="left")
    axs[0].text(a + 3, z[3] + 5, f"ZG {z[3]:.0f}", color="#d63384", fontsize=8, bbox=dict(fc="white", ec="none", pad=1))
    axs[0].text(a + 3, z[2] - 13, f"ZD {z[2]:.0f}", color="#d63384", fontsize=8, bbox=dict(fc="white", ec="none", pad=1))
    fig.suptitle("示意：用各皮肤真实图层绘制 Z3 附近；品红圈 = 笔端点，点线 = ZG/ZD，三图同位（像素级检验待做）", fontsize=11,
                 x=0.01, ha="left")
    save(fig, "fig13_integrity.png")


# ---------------------------------------------------------------- 14 provisional strokes

def fig_provisional():
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.9))
    a, b = 990, X1
    lg = [s for s in BI if s[2] >= a and s[0] <= b]
    xs, ps = strokes_xy(lg)
    styles = [("Teyvat：墨线 / 铅笔", "#f7f0e2"), ("Hollow：墨线黄芯 / 细虚线", "#f4f1e8"), ("Craftworld：绷紧线绳 / 松线", "#d8b48c")]
    for k, (ax, (n, bg)) in enumerate(zip(axs, styles)):
        ax.set_facecolor(bg)
        candles(ax, a, b, alpha=.45)
        if k == 0:
            ax.plot(xs[:-1], ps[:-1], color="#bfe6f5", lw=5, alpha=.8, zorder=4.9, solid_capstyle="round")
            ax.plot(xs[:-1], ps[:-1], color=H_BI, lw=1.8, zorder=5)
            ax.plot(xs[-2:], ps[-2:], color="#8a8a8a", lw=1.6, ls=(0, (2, 2)), zorder=5)
        elif k == 1:
            ax.plot(xs[:-1], ps[:-1], color="#1b1b1e", lw=3, zorder=5)
            ax.plot(xs[:-1], ps[:-1], color="#f5c518", lw=1.2, zorder=5.1)
            ax.plot(xs[-2:], ps[-2:], color="#1b1b1e", lw=1.4, ls=(0, (4, 3)), zorder=5)
        else:
            ax.plot(xs[:-1], ps[:-1], color="#fdfaf2", lw=1.4, zorder=5,
                    path_effects=[pe.withStroke(linewidth=2.6, foreground="#6b4b2a")])
            ax.plot(xs[-2:], ps[-2:], color="#fdfaf2", lw=1.2, ls=(0, (1, 2)), zorder=5,
                    path_effects=[pe.withStroke(linewidth=2.2, foreground="#6b4b2a")])
            ax.scatter(xs[:-1], ps[:-1], s=30, c="#f2c14e", edgecolors="#7a5a1f", zorder=6)
        ax.text(xs[-1] - 1, ps[-1] + 6, "末笔：可变", fontsize=8.5, ha="right", color="#333",
                bbox=dict(fc="white", ec="none", alpha=.8, pad=1), zorder=9)
        ax.set_title(n, fontsize=10, loc="left")
        ax.set_xticks([])
    fig.suptitle("笔级的确认与未确认（示意：把窗口最后一笔当作未确认）", fontsize=11, x=0.01, ha="left")
    save(fig, "fig14_provisional.png")


if __name__ == "__main__":
    for f in (fig_patterns, fig_baseline, fig_teyvat_board, fig_teyvat_chart, fig_teyvat_levels, fig_divergence_card,
              fig_starmap, fig_astral_chart, fig_comic, fig_tvwall, fig_craftworld, fig_microchip, fig_planes, fig_planet,
              fig_integrity, fig_provisional):
        f()
        print("ok", f.__name__)
    (Path(__file__).parent / "checks.json").write_text(json.dumps(CHECK, ensure_ascii=False, indent=2))
    print(json.dumps(CHECK, ensure_ascii=False))
