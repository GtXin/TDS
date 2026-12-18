"""Draw all figures of memoWX_036 (Chan theory overview).

Run:  python figures.py            writes f01 ... f19 as SVG beside this file
      python figures.py f05 f07    writes only those

Prices, bar numbers and MACD values come from
artifacts/mas/memo036-chan-overview/scripts/example_check.py. Small extra paths
(segment cases, futures of a center, cases of the second kind) are written out
here as they stand in the memo, and their key facts are asserted before drawing.

Every figure is 6.5 in (165 mm) wide, so font sizes are real sizes on the page.
Text is exported as paths. A layout check runs on every figure: no text outside
the page, no two texts on top of each other, no data line or box edge through a
text. It stops the run if it finds one.
"""
import contextlib
import io
import logging
import os
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
os.environ.setdefault("MPLCONFIGDIR", os.path.join(tempfile.gettempdir(), "mpl-memo036"))

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "artifacts/mas/memo036-chan-overview/scripts"))
with contextlib.redirect_stdout(io.StringIO()):
    import example_check as ex

import matplotlib

matplotlib.use("Agg")
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)   # no bold cut of Heiti: expected
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

plt.rcParams.update({
    "font.family": ["Arial", "Heiti TC", "Hiragino Sans GB", "Songti SC"],
    "font.size": 8.5,
    "axes.unicode_minus": True,
    "mathtext.fontset": "custom",
    "mathtext.rm": "Arial",
    "mathtext.it": "Arial:italic",
    "svg.fonttype": "path",
    "svg.hashsalt": "memo036",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.7,
    "axes.edgecolor": "#555555",
    "xtick.color": "#444444",
    "ytick.color": "#444444",
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "hatch.linewidth": 0.6,
})

W = 6.5                  # inches, 165 mm
INK = "#1f1f1f"          # price line, text
GREY = "#8c8c8c"         # parts of the path that are not the subject
SOFT = "#555555"         # secondary text, guide lines
FILL = "#cfe2f3"         # center box
EDGE = "#2b6299"         # center box edge and center labels
SWING = "#a14b00"        # DD and GG, always dashed
MARK = "#5b2a86"         # buy points: digit in a circle
MOVE = "#0f6b63"         # moves whose strength is compared
MOVE_PALE = "#d5e9e5"
FOCUS = "#f6e2b0"        # the bars or the gap under discussion
PALE = "#ececec"
BAR = "#b9b9b9"

PTS = list(zip(ex.t_end, ex.P))     # (bar, price) of P0 ... P16
A, B, C = ex.A, ex.B, ex.C


# ---------- drawing helpers ----------
def path(ax, pts, color=INK, lw=1.6, **kw):
    x, y = zip(*pts)
    return ax.plot(x, y, color=color, lw=lw, solid_joinstyle="round", solid_capstyle="round", zorder=4, **kw)


def box(ax, x0, x1, lo, hi, **kw):
    """Center box with the edges [lo, hi]."""
    st = dict(facecolor=FILL, edgecolor=EDGE, lw=1.0, zorder=1)
    st.update(kw)
    r = Rectangle((x0, lo), x1 - x0, hi - lo, **st)
    r.set_gid("solid")
    ax.add_patch(r)
    return r


def swing(ax, x0, x1, y):
    ax.plot([x0, x1], [y, y], color=SWING, lw=1.0, ls=(0, (4, 2.5)), zorder=2)


def txt(ax, x, y, s, dx=0, dy=0, ha="center", va="center", size=8.5, color=INK, **kw):
    """Text at data position (x, y), moved by (dx, dy) points."""
    return ax.annotate(s, (x, y), (dx, dy), textcoords="offset points", ha=ha, va=va,
                       fontsize=size, color=color, zorder=6, annotation_clip=False, **kw)


def corners(ax, pts, skip=(), right=(), low=(), size=8, gap=3):
    """Price at every corner, above peaks and below troughs. right: beside the corner; low: below a marked dot."""
    for i, (x, y) in enumerate(pts):
        if i in skip:
            continue
        nb = pts[i - 1][1] if i else pts[i + 1][1]
        top = y > nb
        if i in right:
            txt(ax, x, y, f"{y:g}", dx=6, dy=4.2 if top else 0, ha="left", size=size)
            continue
        if i in low:
            txt(ax, x, y, f"{y:g}", dy=-5, va="top", size=size)
            continue
        txt(ax, x, y, f"{y:g}", dy=gap if top else -gap, va="bottom" if top else "top", size=size)


def mark(ax, x, y, s, dy=-24, dx=0):
    """Buy point: its kind in a circle, under the price label."""
    txt(ax, x, y, s, dx=dx, dy=dy, size=8.5, color="white", weight="bold",
        bbox=dict(boxstyle="circle,pad=0.28" if len(s) == 1 else "round,pad=0.35,rounding_size=0.9",
                  fc=MARK, ec=MARK))
    ax.plot([x], [y], "o", ms=4.5, color=MARK, zorder=5)


def sell(ax, x, y, s, dy=21):
    """Sell point: its kind in an open square, above the price label."""
    txt(ax, x, y, s, dy=dy, size=8.5, color=MARK, weight="bold", bbox=dict(boxstyle="square,pad=0.22", fc="white", ec=MARK, lw=1.2))
    ax.plot([x], [y], "s", ms=4.5, mfc="white", mec=MARK, mew=1.2, zorder=5)


def bracket(ax, x0, x1, y, s, up=True, tick=4, color=INK, size=8.5, open_right=False, dx=0, gap=3):
    """Horizontal bracket with its text on the outer side. tick is in points."""
    sgn = 1 if up else -1
    k = ax.transData.inverted()
    d = abs(k.transform((0, tick * ax.figure.dpi / 72))[1] - k.transform((0, 0))[1]) * sgn
    xs, ys = [x0, x0, x1], [y - d, y, y]
    if not open_right:
        xs, ys = xs + [x1], ys + [y - d]
    ax.plot(xs, ys, color=color, lw=1.0, zorder=3, clip_on=False)
    if open_right:
        ax.annotate("", (x1, y), (x1 - (x1 - x0) * 0.05, y), zorder=3, annotation_clip=False,
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=1.0, shrinkA=0, shrinkB=0))
    txt(ax, (x0 + x1) / 2, y, s, dx=dx, dy=gap * sgn, va="bottom" if up else "top", size=size, color=color)


def arrow(ax, p, q, color=SOFT, lw=1.1, rad=0.0, ls="-", scale=9, z=3):
    a = FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=scale, color=color, lw=lw, ls=ls,
                        shrinkA=0, shrinkB=0, connectionstyle=f"arc3,rad={rad}", zorder=z)
    ax.add_patch(a)
    return a


def rounded(ax, x, y, w, h, fc="white", ec=SOFT, lw=1.0, r=0.06, ls="-", z=2, aspect=1):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", mutation_aspect=aspect,
                       fc=fc, ec=ec, lw=lw, ls=ls, zorder=z)
    ax.add_patch(p)
    return p


def sheet(h):
    """Figure with one axes measured in inches, for schematic drawings."""
    fig = plt.figure(figsize=(W, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, W), ylim=(0, h))
    ax.axis("off")
    return fig, ax


def price_axes(ax, xlabel="bar number", ylabel="price (no unit)"):
    ax.set_xlabel(xlabel, fontsize=8.5, color=INK)
    ax.set_ylabel(ylabel, fontsize=8.5, color=INK)


def schematic_x(ax, first=True):
    """Price axis kept, horizontal axis without numbers."""
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    if first:
        ax.set_ylabel("price (no unit)", fontsize=8.5)
    else:
        ax.spines["left"].set_visible(False)
        ax.tick_params(left=False, labelleft=False)


# ---------- layout check ----------
def cuts(p, q, bb):
    """True if the line p-q passes through the box bb (Liang-Barsky)."""
    (x0, y0), (x1, y1) = p, q
    t0, t1 = 0.0, 1.0
    for d, lo, hi, s in ((x1 - x0, bb.x0, bb.x1, x0), (y1 - y0, bb.y0, bb.y1, y0)):
        if abs(d) < 1e-9:
            if not lo < s < hi:
                return False
            continue
        a, b = sorted(((lo - s) / d, (hi - s) / d))
        t0, t1 = max(t0, a), min(t1, b)
    return t0 < t1


def check_layout(fig, name):
    fig.canvas.draw()
    rnd = fig.canvas.get_renderer()
    page = fig.bbox
    texts, found = [], []
    for ax in fig.axes:
        ticks = [t for t in ax.get_xticklabels() + ax.get_yticklabels()]
        for t in list(ax.texts) + ticks + [ax.xaxis.label, ax.yaxis.label, ax.title]:
            if not t.get_text().strip() or not t.get_visible() or (not ax.axison and t in ticks):
                continue
            if t in ticks and not (ax.get_window_extent().padded(2).contains(*t.get_transform().transform(t.get_position()))):
                continue
            bb = matplotlib.text.Text.get_window_extent(t, rnd)
            if t.get_bbox_patch() is not None:
                bb = t.get_bbox_patch().get_window_extent(rnd)
            if t.get_fontsize() < 8:
                found.append(f"font below 8 pt: {t.get_text()!r}")
            texts.append((t.get_text().replace("\n", " / "), bb))
    for lg in fig.legends + [ax.get_legend() for ax in fig.axes if ax.get_legend()]:
        texts += [(t.get_text(), t.get_window_extent(rnd)) for t in lg.get_texts()]
    for s, bb in texts:
        if bb.x0 < 1 or bb.y0 < 1 or bb.x1 > page.x1 - 1 or bb.y1 > page.y1 - 1:
            found.append(f"outside the page: {s!r}")
    for i, (s, a) in enumerate(texts):
        for u, b in texts[i + 1:]:
            if a.x0 < b.x1 and b.x0 < a.x1 and a.y0 < b.y1 and b.y0 < a.y1:
                found.append(f"texts overlap: {s!r} and {u!r}")
    edges = []
    for ax in fig.axes:
        for ln in ax.lines:
            if ln.get_gid() == "free" or ln.get_linestyle() == "None":
                continue
            p = ln.get_transform().transform(ln.get_xydata())
            edges += [(ln, u, v) for u, v in zip(p[:-1], p[1:])]
        for r in ax.patches:
            if r.get_gid() == "solid" or (isinstance(r, Rectangle) and r.get_gid() != "bg"):
                p = r.get_transform().transform(r.get_path().vertices)
                edges += [(r, u, v) for u, v in zip(p[:-1], p[1:])]
    for s, bb in texts:
        tight = bb.padded(-0.12 * bb.height)
        if any(cuts(u, v, tight) for _, u, v in edges):
            found.append(f"line through text: {s!r}")
    for f in found:
        print(f"  {name}: {f}")
    return found


# ---------- figures ----------
def f01_memo_tree():
    sections = [
        ("000", "Background", "words for evidence"),
        ("001", "The Theory on One Chart", "names of the parts"),
        ("002", "From Bars to Segments", "segments"),
        ("003", "The Center", "centers with edges"),
        ("004", "Movement Types and Levels", "trends"),
        ("005", "Divergence", "the last weak move"),
        ("006", "The Three Kinds of Buy and Sell Point", "points"),
        ("007", "After a Turn", "undecided stages"),
        ("008", "One Chart, Several Readings", "a choice of level"),
        ("009", "How the Author Uses It", "rules to judge"),
        ("010", "What Is Claimed and What Is Shown", "statements to trace"),
        ("011", "How the Book Changed Its Own Rules", "versions in force"),
        ("012", "What TDS Has Built", "what code still lacks"),
        ("013", "Open Questions for the Specification", None),
    ]
    texts = [p for p in (ROOT / "docs/memo/memoWX_036_ChanTheoryOverview.md",
                         ROOT / "artifacts/mas/memo036-chan-overview/draft/draft.md") if p.exists()]
    assert texts
    for p in texts:
        heads = [l[3:].strip() for l in p.read_text(encoding="utf-8").splitlines() if l.startswith("## ")]
        assert heads == [f"{n} — {t}" for n, t, _ in sections] + ["Terms", "References"], (p.name, heads)

    h, pitch, bh = 5.35, 0.36, 0.25
    fig, ax = sheet(h)
    ys, y = [], h - 0.2
    for i in range(14):
        if i in (2, 7, 10):
            y -= 0.1
        ys.append(y)
        y -= pitch
    sx, sw = 2.6, 2.5
    for (num, title, hand), yy in zip(sections, ys):
        rounded(ax, sx, yy - bh / 2, sw, bh, fc="white", ec=SOFT, lw=0.8)
        txt(ax, sx + 0.07, yy, num, ha="left", size=8, color=EDGE, weight="bold")
        txt(ax, sx + 0.35, yy, title, ha="left", size=8)
    for i in range(13):
        arrow(ax, (sx + sw, ys[i] - 0.04), (sx + sw, ys[i + 1] + 0.04), rad=-0.75, lw=0.9, scale=7)
        txt(ax, sx + sw + 0.22, (ys[i] + ys[i + 1]) / 2, sections[i][2], ha="left", size=8, color=SOFT, style="italic")
    branches = [("Start", 0, 1), ("Build\nthe parts", 2, 6), ("Use them", 7, 9), ("Judge them", 10, 13)]
    bx, bw = 1.42, 0.82
    mid = (ys[0] + ys[-1]) / 2
    rounded(ax, 0.06, mid - 0.55, 1.04, 1.1, fc=FILL, ec=EDGE)
    txt(ax, 0.58, mid, "How does\nChan theory\ndivide a chart,\nand how far can\nthe result\nbe trusted?", size=8, linespacing=1.3)
    for s, i, j in branches:
        yb = (ys[i] + ys[j]) / 2
        rounded(ax, bx, yb - 0.2, bw, 0.4, fc=PALE, ec=SOFT)
        txt(ax, bx + bw / 2, yb, s, size=8.5, weight="bold")
        ax.plot([1.10, 1.26, 1.26, bx], [mid, mid, yb, yb], color=SOFT, lw=0.9)
        ax.plot([bx + bw, 2.42], [yb, yb], color=SOFT, lw=0.9)
        for k in range(i, j + 1):
            ax.plot([2.42, 2.42, sx], [yb, ys[k], ys[k]], color=SOFT, lw=0.9)
    rounded(ax, 0.06, ys[-1] - bh / 2, 1.04, bh, ls="--", lw=0.8)
    txt(ax, 0.58, ys[-1], "References", size=8)
    rounded(ax, 0.06, ys[-1] - bh / 2 + pitch, 1.04, bh, ls="--", lw=0.8)
    txt(ax, 0.58, ys[-1] + pitch, "Terms", size=8)
    return fig


def worked_axes(h, ylim, xlim=(-4, 144), yticks=range(50, 101, 10)):
    fig, ax = plt.subplots(figsize=(W, h))
    fig.subplots_adjust(left=0.075, right=0.99, top=0.985, bottom=0.43 / h)
    ax.set(xlim=xlim, ylim=ylim, xticks=range(int(max(0, xlim[0])) // 20 * 20, 141, 20), yticks=list(yticks))
    ax.set_xlim(*xlim)
    price_axes(ax)
    return fig, ax


def f02_one_chart():
    assert (A["ZD"], A["ZG"], B["ZD"], B["ZG"]) == (82, 90, 68, 74)
    assert B["GG"] < A["DD"] and 52 < 57 and 76 > B["ZG"]
    fig, ax = worked_axes(3.75, (38, 116))
    box(ax, 12, 36, A["ZD"], A["ZG"])
    box(ax, 46, 63, B["ZD"], B["ZG"])
    path(ax, PTS)
    corners(ax, PTS, low=(11, 13, 15))
    txt(ax, 41, 87, "center A (中枢)", ha="left", color=EDGE)
    txt(ax, 69, 72.5, "center B (中枢)", ha="left", color=EDGE)
    for x, y, s in ((95, 52, "1"), (113, 57, "2"), (130, 76, "3")):
        assert (x, y) in PTS
        mark(ax, x, y, s)
    bracket(ax, 0, 95, 108, "falling trend (下跌趋势)")
    bracket(ax, 63, 95, 81.5, "last drop, weaker")
    txt(ax, 141, 43.5, "circled number: kind of buy point", ha="right", size=8, color=MARK)
    return fig


def price_bar(ax, x, lo, hi, w=0.42, fc=BAR, ec=INK, hatch=None, lw=0.9, labels=True):
    ax.add_patch(Rectangle((x - w / 2, lo), w, hi - lo, fc=fc, ec=ec, lw=lw, hatch=hatch, zorder=3))
    if labels:
        txt(ax, x, hi, f"{hi}", dy=2.5, va="bottom", size=8)
        txt(ax, x, lo, f"{lo}", dy=-2.5, va="top", size=8)


def f03_inclusion_fractal():
    raw = [(10, 14), (12, 18), (13, 16), (11, 15)]
    m = (max(12, 13), max(18, 16))
    assert raw[1][0] <= raw[2][0] and raw[2][1] <= raw[1][1]             # third inside second
    assert raw[1][0] > raw[0][0] and raw[1][1] > raw[0][1]               # direction up
    merged = [raw[0], m, raw[3]]
    assert m == (13, 18) and ex.fractal(merged, "top")
    fig, (l, r) = plt.subplots(1, 2, figsize=(W, 3.1), sharey=True, gridspec_kw=dict(width_ratios=[4.6, 4.2]))
    fig.subplots_adjust(left=0.075, right=0.99, top=0.9, bottom=0.14, wspace=0.12)
    for ax, s, n in ((l, "Four raw bars", 4), (r, "After merging bars 2 and 3", 3)):
        ax.set(xlim=(0.45, n + 0.65), ylim=(8, 20.6), xticks=range(1, n + 1), yticks=range(8, 21, 2))
        ax.set_title(s, fontsize=9, loc="left", color=INK)
    for i, b in enumerate(raw, 1):
        price_bar(l, i, *b, fc=FOCUS if i in (2, 3) else BAR)
    for i, b in enumerate(merged, 1):
        price_bar(r, i, *b, fc=FOCUS if i == 2 else BAR, labels=i != 2)
    arrow(l, (1.3, 14.7), (1.72, 17.2))
    txt(l, 0.98, 16.3, "direction up", size=8.5, ha="center")
    txt(l, 3.62, 18.6, "bar 3 is inside\nits neighbour", size=8.5)
    arrow(l, (3.5, 17.7), (3.25, 15.6))
    txt(r, 2.32, 18, "higher high 18", ha="left", va="top", size=8.5, dy=1)
    txt(r, 2, 13, "higher low 13", dy=-3, va="top", size=8.5)
    bracket(r, 0.75, 3.25, 19.0, "top fractal (顶分型), top 18")
    l.set_xlabel("bar")
    l.set_ylabel("price (no unit)")
    r.set_xlabel("merged bar")
    return fig


def f04_stroke():
    old = [(13, 17), (10, 14), (12, 16), (15, 20), (17, 23), (19, 26), (16, 22)]
    new = [(13, 17), (10, 14), (12, 18), (13, 17), (16, 22), (18, 26), (15, 23)]
    inc = lambda a, b: (a[0] <= b[0] and a[1] >= b[1]) or (b[0] <= a[0] and b[1] >= a[1])
    assert not any(inc(a, b) for a, b in zip(old, old[1:]))
    assert ex.fractal(old[:3], "bottom") and ex.fractal(old[4:], "top")
    assert [i for i in range(6) if inc(new[i], new[i + 1])] == [2]
    merged = new[:2] + [(13, 18)] + new[4:]
    assert ex.fractal(merged[:3], "bottom") and ex.fractal(merged[3:], "top") and len(merged) == 6
    fig, axs = plt.subplots(1, 2, figsize=(W, 3.5), sharey=True)
    fig.subplots_adjust(left=0.075, right=0.99, top=0.92, bottom=0.12, wspace=0.07)
    for ax, bars, s in zip(axs, (old, new), ("Old rule: one free bar", "New rule only: no free bar")):
        ax.set(xlim=(0.4, 7.6), ylim=(3.2, 30), xticks=range(1, 8), yticks=range(10, 31, 5))
        ax.set_title(s, fontsize=9, loc="left", color=INK)
        ax.set_xlabel("bar")
        for i, b in enumerate(bars, 1):
            price_bar(ax, i, *b, labels=False, fc=BAR, w=0.4)
        ax.plot([2, 6], [10, 26], color=INK, lw=1.8, zorder=5)
        ax.plot([2, 6], [10, 26], "o", ms=3.5, color=INK, zorder=5)
        txt(ax, 2, 10, "10", dy=-5, va="top", size=8)
        txt(ax, 6, 26, "26", dy=4, va="bottom", size=8)
    l, r = axs
    l.set_ylabel("price (no unit)")
    price_bar(l, 4, *old[3], labels=False, fc=FOCUS, w=0.4)
    txt(l, 4, 15, "free\nbar", dy=-4, va="top")
    bracket(l, 0.75, 3.25, 7.2, "bottom fractal\n(底分型)", up=False)
    bracket(l, 4.75, 7.25, 7.2, "top fractal\n(顶分型)", up=False)
    o = Rectangle((2.68, 13), 1.64, 5, fc=FOCUS, ec=SOFT, lw=0.9, zorder=2)
    r.add_patch(o)
    txt(r, 2.6, 18, "bars 3 and 4\nmerge to [13, 18]", dx=4, dy=4, va="bottom", ha="right", size=8)
    r.texts[-1].set_position((13, 4))
    bracket(r, 0.75, 4.35, 7.2, "bottom fractal\n(底分型)", up=False)
    bracket(r, 4.65, 7.25, 7.2, "top fractal\n(顶分型)", up=False)
    bracket(r, 2.8, 5.2, 11.2, "3 original bars\nbetween", up=False, color=SOFT, size=8)
    return fig


def f05_segment_end():
    p1 = [10, 18, 14, 22, 16, 20, 12]
    p2 = [10, 16, 13, 24, 18, 22, 15, 20, 16, 23]
    iv = lambda p, i: tuple(sorted(p[i:i + 2]))
    e1, e2 = [iv(p1, i) for i in (1, 3, 5)], [iv(p2, i) for i in (1, 3, 5)]
    s2 = [iv(p2, i) for i in (4, 6, 8)]
    assert e1 == ex.c1 and e2 == ex.c2 and s2 == ex.second
    assert not ex.gap(*e1[:2]) and ex.gap(*e2[:2])
    assert ex.fractal(e1, "top") and ex.fractal(e2, "top") and ex.fractal(s2, "bottom")
    assert ex.overlap(*e1[:2]) == (16, 18) and (e2[0][1], e2[1][0]) == (16, 18)
    fig, (l, r) = plt.subplots(1, 2, figsize=(W, 3.75), sharey=True, gridspec_kw=dict(width_ratios=[6.8, 10]))
    fig.subplots_adjust(left=0.07, right=0.99, top=0.925, bottom=0.135, wspace=0.05)
    feat = dict(facecolor=BAR, edgecolor=SOFT, lw=0.8, zorder=2)
    sec = dict(facecolor="white", edgecolor=SOFT, lw=0.8, hatch="////", zorder=2)
    for ax, p, els in ((l, p1, e1), (r, p2, e2)):
        pts = list(enumerate(p))
        for x, (lo, hi) in zip((1.5, 3.5, 5.5), els):
            ax.add_patch(Rectangle((x - 0.24, lo), 0.48, hi - lo, **feat))
        path(ax, pts)
        corners(ax, pts)
        ax.set(xlim=(-0.4, len(p) - 0.6), ylim=(8.2, 28))
        schematic_x(ax, ax is l)
    for x, (lo, hi) in zip((4.5, 6.5, 8.5), s2):
        r.add_patch(Rectangle((x - 0.24, lo), 0.48, hi - lo, **sec))
    l.set_yticks(range(10, 26, 5))
    l.set_title("Case 1: the first two elements overlap", fontsize=9, loc="left")
    r.set_title("Case 2: a gap between the first two elements", fontsize=9, loc="left")
    for ax in (l, r):
        ax.add_patch(Rectangle((1.26, 16), 2.0 if ax is r else 2.48, 2, facecolor=FOCUS, edgecolor="none", zorder=2.5 if ax is l else 1))
    r.patches[-1].set_width(2.48)
    l.plot([3.1, 3.1], [14.1, 16], color=SOFT, lw=0.8, zorder=3)
    txt(l, 3.75, 13.3, "overlap 16–18", size=8)
    txt(r, 1.5, 18, "gap 16–18", dy=3, va="bottom", size=8)
    for ax, x, y in ((l, 3, 22), (r, 3, 24)):
        ax.plot([x], [y], "s", ms=5, color=INK, zorder=6)
        txt(ax, x, y, "segment ends here", dy=15, va="bottom", size=8.5, weight="bold")
    bracket(r, 4.2, 8.8, 12.6, "second sequence: bottom fractal", up=False, size=8)
    fig.legend(handles=[Rectangle((0, 0), 1, 1, **feat), Rectangle((0, 0), 1, 1, **sec)],
               labels=["downward stroke, first sequence (特征序列)", "upward stroke after 24, second sequence"],
               loc="lower center", ncols=2, frameon=False, fontsize=8, handlelength=1.1, columnspacing=2.5,
               bbox_to_anchor=(0.53, 0.0))
    return fig


def f06_center_anatomy():
    z = [ex.seg(5), ex.seg(7)]
    assert z == [(66, 74), (68, 76)] and B == dict(ZD=68, ZG=74, DD=66, GG=76)
    fig, ax = plt.subplots(figsize=(W, 3.7))
    fig.subplots_adjust(left=0.075, right=0.99, top=0.985, bottom=0.115)
    ax.set(xlim=(31.5, 106), ylim=(54.5, 94.5), xticks=range(40, 91, 10), yticks=range(60, 91, 10))
    price_axes(ax)
    box(ax, 46, 63, B["ZD"], B["ZG"])
    path(ax, PTS[4:6], color=GREY)
    assert PTS[9:11] == [(75, 58), (81, 64)] and 64 < B["ZD"]
    path(ax, PTS[8:11], color=GREY)
    path(ax, PTS[5:9], lw=2.0)
    for y, s, c in ((76, "GG = 76, highest high", SWING), (74, "ZG = 74, upper edge", EDGE),
                    (68, "ZD = 68, lower edge", EDGE), (66, "DD = 66, lowest low", SWING)):
        if c == SWING:
            swing(ax, 46, 77.5, y)
        else:
            ax.plot([63, 77.5], [y, y], color=EDGE, lw=0.7, zorder=2)
        txt(ax, 78, y, s, ha="left", color=c)
    txt(ax, 47.5, 72.3, "first")
    txt(ax, 56.6, 72.2, "second")
    txt(ax, 61.2, 69.4, "third")
    txt(ax, 43, 84, "entering segment 92→66,\nnot counted", ha="left", color=SOFT)
    txt(ax, 71.5, 61, "next move", ha="right", color=SOFT)
    txt(ax, 54.5, 79.5, "center B (中枢)", color=EDGE)
    txt(ax, 36, 92, "92", dx=-9, size=8, color=SOFT)
    txt(ax, 75, 58, "58", dy=-3, va="top", size=8, color=SOFT)
    txt(ax, 82.5, 61.2, "return stops at 64, below 68:\nB is finished", ha="left", color=SOFT)
    return fig


def f07_center_futures():
    head = [92, 66, 74, 68, 76]
    ext, new, exp = head + [67, 75], head + [58, 64, 54, 62], head + [58, 64, 52, 70]

    def ctr(p, i):
        s = [tuple(sorted(p[k:k + 2])) for k in (i, i + 1, i + 2)]
        lo, hi = ex.overlap(*s)
        return lo, hi, min(s[0][0], s[2][0]), max(s[0][1], s[2][1])

    assert all(ctr(p, 1) == (68, 74, 66, 76) for p in (ext, new, exp))
    assert all(min(hi, 74) >= max(lo, 68) for lo, hi in ((66, 74), (68, 76), (67, 75)))
    assert ctr(new, 5) == (58, 62, 54, 64) and 64 < 66
    assert ctr(exp, 5) == (58, 64, 52, 70) and 70 >= 66
    fig, axs = plt.subplots(1, 3, figsize=(W, 3.55), sharey=True, gridspec_kw=dict(width_ratios=[6.6, 8.6, 8.6]))
    fig.subplots_adjust(left=0.08, right=0.995, top=0.83, bottom=0.03, wspace=0.04)
    for ax, p, s, sub in zip(axs, (ext, new, exp), ("Extension (延伸)", "New center (新生)", "Expansion (扩展)"),
                             ("later swings still\ntouch the box", "the swing ranges\nstay apart", "the swing ranges\ntouch")):
        pts = list(enumerate(p))
        ax.set(xlim=(-0.45, len(p) - 0.2), ylim=(45, 95), yticks=range(50, 91, 10))
        box(ax, 1, 6 if p is ext else 4, 68, 74)
        swing(ax, 1, len(p) - 1, 66)
        path(ax, pts)
        # 68 is left out: its label would sit on the line at 66 (Figure 6 gives it)
        corners(ax, pts, skip={id(ext): (3, 5), id(new): (3, 6, 8), id(exp): (3, 8)}[id(p)], right=(6,) if p is exp else ())
        schematic_x(ax, ax is axs[0])
        ax.text(0.03, 1.19, s, transform=ax.transAxes, fontsize=9.5, weight="bold", va="top")
        ax.text(0.03, 1.115, sub, transform=ax.transAxes, fontsize=8.5, va="top", color=SOFT)
    e, n, x = axs
    for ax in axs:
        txt(ax, 2.75, 66, "DD = 66", dy=-3, va="top", size=8, color=SWING)
    txt(e, 5, 66, "67", dy=-3, va="top", size=8)
    n.set_xlim(-0.45, 9.2)
    txt(n, 8, 62, "62", dx=4, dy=-1, ha="left", size=8)
    box(n, 5, 8, 58, 62)
    swing(n, 5, 9.05, 64)
    n.plot([9.0, 9.0], [51, 64], color=SWING, lw=0.8, zorder=2)
    txt(n, 9.1, 50.5, "later GG = 64", size=8, color=SWING, ha="right", va="top")
    box(x, 5, 8, 58, 64)
    swing(x, 5, 8, 70)
    txt(x, 6.5, 70, "later GG = 70", dy=3, va="bottom", size=8, color=SWING)
    rounded(x, 0.5, 46.8, 7.9, 34.7, fc="none", ec=EDGE, lw=1.1, ls=":", r=0.5, z=3, aspect=6).set_gid("solid")
    txt(x, 8.4, 84, "one larger center", size=8.5, color=EDGE, ha="right")
    return fig


def f08_nine_pieces():
    p = [66, 74, 68, 76, 69, 75, 65, 73, 67, 75]
    iv = [tuple(sorted(p[i:i + 2])) for i in range(9)]
    groups = [(min(a for a, _ in iv[k:k + 3]), max(b for _, b in iv[k:k + 3])) for k in (0, 3, 6)]
    assert groups == [(66, 76), (65, 76), (65, 75)] and ex.overlap(*groups) == (66, 75)
    assert ex.overlap(*iv[:3]) == (68, 74) and all(lo <= 74 and hi >= 68 for lo, hi in iv)
    big = p[::3]
    assert big == [66, 76, 65, 75] and [tuple(sorted(big[i:i + 2])) for i in range(3)] == groups
    fig, (l, r) = plt.subplots(1, 2, figsize=(W, 3.45), sharey=True, gridspec_kw=dict(width_ratios=[10, 5.6]))
    fig.subplots_adjust(left=0.075, right=0.995, top=0.915, bottom=0.03, wspace=0.05)
    l.set(xlim=(-0.4, 9.3), ylim=(62.2, 82.5), yticks=range(65, 76, 5))
    r.set(xlim=(-0.35, 4.35))
    l.set_title("Nine segments, in three groups", fontsize=9, loc="left")
    r.set_title("Three lines, one level up", fontsize=9, loc="left")
    box(l, 0, 3, 68, 74)
    path(l, list(enumerate(p)))
    corners(l, list(enumerate(p)))
    for k, (lo, hi) in enumerate(groups):
        bracket(l, 3 * k + 0.06, 3 * k + 2.94, 78.6, f"group {k + 1}\n[{lo}, {hi}]")
    for x in (3, 6):
        l.plot([x, x], [64, 74] if x == 3 else [65, 78], color=SOFT, lw=0.8, ls=":", zorder=1)
    txt(l, 0.2, 63.3, "first three segments\nalone: box [68, 74]", ha="left", size=8.5, color=EDGE)
    box(r, 0, 3, 66, 75)
    path(r, list(enumerate(big)), lw=2.6)
    corners(r, list(enumerate(big)))
    txt(r, 3.12, 70.5, "box\n[66, 75]", ha="left", color=EDGE)
    for k in range(3):
        txt(r, k + (0.28, 0.66, 0.74)[k], (72.6, 72.6, 68.4)[k], f"{k + 1}", weight="bold")
    schematic_x(l, True)
    schematic_x(r, False)
    return fig


def f09_movement_types():
    p1 = [100, 80, 90, 82, 92, 70]
    p2 = ex.P[:12]
    p3 = [100, 80, 90, 82, 92, 66, 74, 68, 81, 60]
    assert p1[:5] == p3[:5] == ex.P[:5]
    assert (max(66, 68), min(74, 81), max(74, 81)) == (68, 74, 81) and 81 >= A["DD"]
    assert B["GG"] == 76 < A["DD"] == 80
    fig, axs = plt.subplots(1, 3, figsize=(W, 3.5), sharey=True, gridspec_kw=dict(width_ratios=[6, 12, 10.4]))
    fig.subplots_adjust(left=0.08, right=0.995, top=0.83, bottom=0.03, wspace=0.04)
    for ax, p, s, sub in zip(axs, (p1, p2, p3), ("Consolidation\n(盘整)", "Trend (趋势), here a fall", "One larger center"),
                             ("", "two centers, swing ranges apart", "two centers, swing\nranges touch")):
        pts = list(enumerate(p))
        ax.set(xlim=(-0.5, len(p) - 0.3), ylim=(48, 105), yticks=range(50, 101, 10))
        box(ax, 1, 4, 82, 90)
        if p is not p1:
            box(ax, 5, 8, 68, 74)
        path(ax, pts)
        schematic_x(ax, ax is axs[0])
        ax.text(0.03, 1.19, s, transform=ax.transAxes, fontsize=9.5, weight="bold", va="top")
        ax.text(0.03, 1.115, sub, transform=ax.transAxes, fontsize=8.5, va="top", color=SOFT)
    a, b, c = axs
    txt(a, 2.5, 95.5, "one center", color=EDGE)
    b.set_xlim(-0.5, 12.4)
    b.add_patch(Rectangle((1, 76), 11, 4, fc="#f6e3d3", ec="none", zorder=0))
    swing(b, 1, 12, 80)
    swing(b, 1, 12, 76)
    txt(b, 12.2, 80, "DD of A = 80", dy=3, va="bottom", ha="right", size=8.5, color=SWING)
    txt(b, 12.2, 76, "GG of B = 76", dy=-3, va="top", ha="right", size=8.5, color=SWING)
    txt(b, 2.9, 78, "gap", size=8.5, color=SWING)
    for ax in (b, c):
        txt(ax, 4.65, 92, "A", color=EDGE, weight="bold")
        txt(ax, 4.1, 71, "B", color=EDGE, weight="bold")
    swing(c, 1, 8, 80)
    swing(c, 5, 8, 81)
    txt(c, 8.45, 81, "GG of B = 81", dy=3, va="bottom", ha="right", size=8.5, color=SWING)
    txt(c, 2.4, 80, "DD of A = 80", dy=-4, va="top", size=8.5, color=SWING)
    rounded(c, 0.35, 63, 8.3, 33.5, fc="none", ec=EDGE, lw=1.1, ls=":", r=0.5, z=3, aspect=6).set_gid("solid")
    return fig


def zig(ax, x, y, w, h, lw):
    """Three overlapping pieces and the box they share, inside (x, y, w, h)."""
    t = [0, 1 / 3, 2 / 3, 1]
    v = [0.0, 0.78, 0.22, 1.0]
    assert max(min(v[0:2]), min(v[1:3]), min(v[2:4])) == 0.22
    ax.add_patch(Rectangle((x, y + 0.22 * h), w, 0.56 * h, fc=FILL, ec=EDGE, lw=1.0, zorder=4))
    ax.plot([x + w * a for a in t], [y + h * b for b in v], color=INK, lw=lw, zorder=5,
            solid_joinstyle="round", solid_capstyle="round")


def f10_levels():
    h = 3.9
    fig, ax = sheet(h)
    steps = [(0.1, 2.62, 1.95), (2.72, 1.72, 2.5), (4.44, 1.72, 3.05)]
    for x, w, top in steps:
        ax.add_patch(Rectangle((x, 0.42), w, top - 0.42, fc="#f4f4f4", ec=SOFT, lw=1.0, zorder=1))
    # first stair
    txt(ax, 0.2, 1.78, "built once by $f_1$", ha="left", size=11.5, weight="bold")
    names = ["bars (K线)", "fractals (分型)", "strokes (笔)", "segments (线段)"]
    ys = [1.52, 1.24, 0.96, 0.68]
    for s, y in zip(names, ys):
        rounded(ax, 0.2, y - 0.1, 1.12, 0.2, lw=0.8, r=0.04)
        txt(ax, 0.76, y, s, size=8)
    for a, b in zip(ys, ys[1:]):
        arrow(ax, (0.76, a - 0.1), (0.76, b + 0.1), scale=6, lw=0.9)
    ax.plot([1.32, 1.5, 1.5], [0.68, 0.68, 0.9], color=SOFT, lw=0.9)
    arrow(ax, (1.5, 0.9), (1.62, 0.9), scale=6, lw=0.9)
    zig(ax, 1.68, 0.78, 0.92, 0.62, 1.0)
    txt(ax, 2.14, 1.54, "lowest center", size=8, color=EDGE)
    txt(ax, 2.14, 0.6, "“1-minute”", size=8.5, weight="bold")
    # repeated stairs
    for (x, w, top), s, lw in zip(steps[1:], ("“5-minute”", "“30-minute”"), (1.9, 2.9)):
        c = x + w / 2
        txt(ax, c, top - 0.17, "repeated by $f_2$", size=11.5, weight="bold")
        zig(ax, c - 0.55, 0.95, 1.1, top - 1.42, lw)
        txt(ax, c, 0.6, s, size=8.5, weight="bold")
    for (xa, wa, ta), (xb, wb, tb) in zip(steps, steps[1:]):
        arrow(ax, (xb - 0.75, ta + 0.04), (xb + 0.3, tb + 0.05), rad=-0.45, lw=1.5, color=INK, scale=11)
    txt(ax, 2.28, 2.62, "$f_2$", size=12)
    txt(ax, 4.0, 3.18, "$f_2$", size=12)
    arrow(ax, (5.45, 3.09), (6.25, 3.5), rad=-0.35, lw=1.5, color=INK, scale=11)
    txt(ax, 5.64, 3.55, "$f_2$", size=12)
    txt(ax, 6.33, 3.6, "…", size=12)
    txt(ax, 0.1, 3.55, "Each later stair takes three overlapping\nfinished pieces from the stair below.\nThe range they share is the new center (中枢).",
        ha="left", size=8.5)
    txt(ax, 3.25, 0.2, "The level (级别) names are names of steps, not lengths of time. Pieces schematic.", size=8.5, color=SOFT)
    return fig


def f11_divergence_macd():
    mb, mc = ex.measures(*ex.b), ex.measures(*ex.c)
    assert ex.b == (36, 46) and ex.c == (63, 95) and 52 < 66
    assert (mb["area"], mc["area"], mb["height"], mc["height"]) == (8.07, 7.88, 2.03, 1.02)
    assert (mb["low_dif"], mc["low_dif"]) == (-4.69, -4.14)
    n = 105
    fig, (u, d) = plt.subplots(2, 1, figsize=(W, 5.0), sharex=True, gridspec_kw=dict(height_ratios=[1.12, 1]))
    fig.subplots_adjust(left=0.085, right=0.99, top=0.99, bottom=0.085, hspace=0.07)
    u.set(ylim=(36, 106), yticks=range(50, 101, 10))
    box(u, 12, 36, 82, 90)
    box(u, 46, 63, 68, 74)
    path(u, PTS[:13])
    corners(u, PTS[:13], skip=[i for i in range(13) if i not in (4, 5, 8, 11)])
    for s, x0, x1 in (("a", 0, 12), ("A", 12, 36), ("b", 36, 46), ("B", 46, 63), ("c", 63, 95)):
        hot = s in "bc"
        u.add_patch(Rectangle((x0, 38), x1 - x0, 6, fc=MOVE_PALE if hot else "white", ec=SOFT, lw=0.8, zorder=2))
        txt(u, (x0 + x1) / 2, 41, s, size=9, weight="bold")
    u.set_ylabel("price (no unit)")
    for x0, x1 in (ex.b, ex.c):
        for ax in (u, d):
            ax.axvspan(x0, x1, color=MOVE_PALE, alpha=0.45, lw=0, zorder=0).set_gid("bg")
    xs = range(n + 1)
    groups = ((40, 52), (70, 79), (90, 96))  # whole groups below zero that start in b or c
    assert all(ex.hist[a - 1] >= 0 and ex.hist[e + 1] >= 0 and max(ex.hist[a:e + 1]) < 0 for a, e in groups)
    size = [-sum(ex.hist[a:e + 1]) for a, e in groups]
    assert round(size[0], 2) == 14.42 and round(size[1] + size[2], 2) == 8.13
    assert round(min(ex.dif[40:53]), 2) == -5.25
    in_moves = lambda k: any(a <= k <= e for a, e in groups)
    d.bar(xs, ex.hist[:n + 1], width=0.72, color=[MOVE if in_moves(k) else BAR for k in xs], lw=0, zorder=3)
    d.plot(xs, ex.dif[:n + 1], color=INK, lw=1.3, zorder=4)
    d.plot(xs, ex.dea[:n + 1], color=INK, lw=1.1, ls=(0, (4, 2)), zorder=4)
    d.axhline(0, color=SOFT, lw=0.7, zorder=2)
    d.set(xlim=(-2, 107), ylim=(-6.6, 2.4), yticks=range(-6, 3, 2), xticks=range(0, 101, 20))
    price_axes(d, ylabel="MACD (price units)")
    txt(d, 41, -5.75, "area 14.42\ngreatest height 2.03", size=8.5, color=MOVE)
    txt(d, 79, -5.75, "area 8.13 (6.36 + 1.77)\ngreatest height 1.02", size=8.5, color=MOVE)
    d.legend(handles=[Line2D([], [], color=INK, lw=1.3), Line2D([], [], color=INK, lw=1.1, ls=(0, (4, 2))),
                      Rectangle((0, 0), 1, 1, fc=BAR), Rectangle((0, 0), 1, 1, fc=MOVE)],
             labels=["DIF", "DEA", "histogram", "groups of b and c"], ncols=4, frameon=False, fontsize=8,
             loc="upper left", bbox_to_anchor=(0.0, 1.02), handlelength=1.8, columnspacing=1.4)
    return fig


def f12_consolidation_divergence():
    pts = [(0, 92), (10, 66), (16, 74), (21, 68), (27, 76), (41, 62), (46, 71)]
    s = [tuple(sorted((pts[i][1], pts[i + 1][1]))) for i in (1, 2, 3)]
    assert ex.overlap(*s) == (68, 74) and 62 < 66 and 68 < 71 < 74
    assert (92 - 66) / 10 > (76 - 62) / (41 - 27)
    fig, ax = plt.subplots(figsize=(W, 3.5))
    fig.subplots_adjust(left=0.075, right=0.99, top=0.985, bottom=0.12)
    ax.set(xlim=(-2, 56), ylim=(56, 97), xticks=range(0, 51, 10), yticks=range(60, 91, 10))
    price_axes(ax)
    for x0, x1 in ((0, 10), (27, 41)):
        ax.add_patch(Rectangle((x0, 56), x1 - x0, 41, fc=MOVE_PALE, alpha=0.45, ec="none", zorder=0)).set_gid("bg")
    box(ax, 10, 27, 68, 74)
    path(ax, pts)
    for k in (0, 4):
        path(ax, pts[k:k + 2], color=MOVE, lw=2.4)
    corners(ax, pts)
    txt(ax, 12, 88, "strong: 26 down in 10 bars", ha="left", color=MOVE)
    txt(ax, 29, 84, "weaker, though the low is new:\n14 down in 14 bars", ha="left", color=MOVE)
    txt(ax, 18.5, 79.5, "one center (中枢)", color=EDGE)
    txt(ax, 47.2, 70.2, "back inside\nthe box", ha="left")
    ax.plot([27, 46], [74, 74], color=EDGE, lw=0.7, zorder=2)
    ax.plot([27, 46], [68, 68], color=EDGE, lw=0.7, zorder=2)
    return fig


def f13_nesting():
    rows = [("1", "The rise from 65 is weaker than the rise from 55 to 60.", (55, 60), (65, 72)),
            ("2", "Inside it, the rise from 69 is weaker than the one from 65 to 66.", (65, 66), (69, 72)),
            ("3", "Inside that, the rise from 71 is weaker than the one from 69 to 70.", (69, 70), (71, 72)),
            ("4", "Inside the rise from 71, its own last push is weaker again.", None, (71.5, 72))]
    for a, b in zip(rows, rows[1:]):
        assert a[3][0] < b[3][0] and a[3][1] == b[3][1] == 72
    fig, ax = plt.subplots(figsize=(W, 3.45))
    fig.subplots_adjust(left=0.02, right=0.98, top=0.99, bottom=0.215)
    ax.set(xlim=(53.4, 74.6), ylim=(0.25, 8.2), xticks=range(54, 75, 2), yticks=[])
    ax.set_xticks(range(54, 75), minor=True)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("number of the turning point in lesson 61 (order only, not time)", fontsize=8.5)
    ax.plot([72, 72], [0.25, 8.0], color=INK, lw=1.0, ls=":", zorder=1)
    for k, (n, s, old, cur) in enumerate(rows):
        y = 6.75 - 2 * k
        txt(ax, 54, y + 0.72, f"{n}.  {s}", ha="left", size=8.5)
        if old:
            ax.add_patch(Rectangle((old[0], y - 0.2), old[1] - old[0], 0.4, fc=BAR, ec=SOFT, lw=0.7, zorder=3))
            txt(ax, old[0], y, f"{old[0]}–{old[1]}", dx=-4, ha="right", size=8, color=SOFT)
        ax.add_patch(Rectangle((cur[0], y - 0.2), 72 - cur[0], 0.4, fc=MOVE, ec=MOVE, lw=0.7, zorder=3))
        if k < 3:
            txt(ax, 72, y, f"{cur[0]}–72", dx=5, ha="left", size=8, color=MOVE)
        else:
            txt(ax, cur[0], y, "start schematic", dx=-4, ha="right", size=8, color=MOVE)
    txt(ax, 72, 7.62, "all end\nat 72", dx=5, ha="left", size=8, weight="bold")
    fig.legend(handles=[Rectangle((0, 0), 1, 1, fc=MOVE), Rectangle((0, 0), 1, 1, fc=BAR, ec=SOFT, lw=0.7)],
               labels=["weaker last move", "earlier move it is compared with"], ncols=2, frameon=False, fontsize=8,
               loc="lower center", handlelength=1.4, bbox_to_anchor=(0.5, 0.0), columnspacing=2.5)
    return fig


def f14_three_points():
    gen, strong, weak = ex.P[8:], [76, 58, 64, 52, 80, 76, 88], [76, 58, 64, 52, 70, 49, 66]
    assert gen == [76, 58, 64, 52, 70, 57, 80, 76, 88]
    assert 52 < 57 < 76 and 76 > B["ZG"] and 49 < 52 and max(weak[4:]) < B["ZG"]
    fig, axs = plt.subplots(1, 3, figsize=(W, 3.8), sharey=True, gridspec_kw=dict(width_ratios=[13.4, 9.2, 9.2]))
    fig.subplots_adjust(left=0.075, right=0.995, top=0.84, bottom=0.09, wspace=0.04)
    data = [(gen, "General", "1, 2 and 3 rise\none after the other", ((3, "1"), (5, "2"), (7, "3"))),
            (strong, "Strongest", "2 and 3 are the\nsame point", ((3, "1"), (5, "2 = 3"))),
            (weak, "Weakest", "2 lies below 1,\nno 3 so far", ((3, "1"), (5, "2")))]
    for ax, (p, s, sub, marks) in zip(axs, data):
        pts = list(enumerate(p))
        ax.set(xlim=(-2.1, len(p) - 0.4), ylim=(40, 93), yticks=range(50, 91, 10))
        box(ax, -1.8, 0, 68, 74)
        txt(ax, -0.9, 71, "B", color=EDGE, weight="bold")
        ax.plot([0, len(p) - 1], [74, 74], color=EDGE, lw=0.7, zorder=2)
        path(ax, pts)
        corners(ax, pts, low=[i for i, m in marks if "3" not in m], right=[i for i, m in marks if "3" in m])
        for i, m in marks:
            mark(ax, i, p[i], m)
        schematic_x(ax, ax is axs[0])
        ax.text(0.03, 1.19, s, transform=ax.transAxes, fontsize=9.5, weight="bold", va="top")
        ax.text(0.03, 1.115, sub, transform=ax.transAxes, fontsize=8.5, va="top", color=SOFT)
    g = axs[0]
    assert ex.center(9) == C and (C["ZD"], C["ZG"]) == (58, 64) and 64 < B["ZD"] and 76 > max(C["ZG"], B["ZG"])
    g.set_xlim(-2.1, 9.1)
    box(g, 1, 4, 58, 64)
    g.plot([4, 8], [64, 64], color=EDGE, lw=0.7, zorder=2)
    txt(g, 9.0, 64, "upper edge 64", dy=-3, va="top", ha="right", size=8, color=EDGE)
    sell(g, 2, 64, "3")
    fig.legend(handles=[Line2D([], [], ls="", marker="o", ms=8, color=MARK),
                        Line2D([], [], ls="", marker="s", ms=8, mfc="white", mec=MARK, mew=1.2)],
               labels=["buy point, with its kind", "sell point, with its kind"], ncols=2, frameon=False, fontsize=8,
               loc="lower center", bbox_to_anchor=(0.53, 0.0), columnspacing=2.5, handletextpad=0.3)
    txt(axs[2], 6.5, 74, "upper edge 74", dy=3, va="bottom", ha="right", size=8, color=EDGE)
    return fig


def f15_minimum_return():
    head = ex.P[4:10]
    assert head == [92, 66, 74, 68, 76, 58]
    paths = [head + [64, 52, 70], head + [64, 52, 63], head + [67, 52, 63]]
    later = [ex.overlap(*[tuple(sorted(p[i:i + 2])) for i in (5, 6, 7)]) for p in paths]
    assert later == [(58, 64), (58, 63), (58, 63)]
    assert 70 >= B["DD"] == 66 and max(64, 63) < 66          # left: reached; middle: ranges apart
    assert 67 < B["ZD"] == 68 and 67 >= 66 and 63 < 66       # right: B is left, ranges touch, rebound short
    fig, axs = plt.subplots(1, 3, figsize=(W, 4.0), sharey=True)
    fig.subplots_adjust(left=0.07, right=0.995, top=0.79, bottom=0.02, wspace=0.04)
    notes = (("Rebound to 70", "it passes 66 and reaches\nthe range of B"),
             ("Rebound to 63", "highest point 64 lies below 66,\na third center:\nB was not the last"),
             ("Rebound to 63 again", "67 lies above 66, ranges touch:\nno separate third center, and\nthe rebound does not reach 66"))
    for ax, p, (t, sub) in zip(axs, paths, notes):
        pts = list(enumerate(p))
        ax.set(xlim=(-0.45, 8.75), ylim=(47, 95), yticks=range(50, 91, 10))
        box(ax, 1, 4, 68, 74)
        swing(ax, 1, 8.5, 66)
        if p is not paths[0]:
            box(ax, 5, 8, 58, 63)
            txt(ax, 4.5, 57, "[58, 63]", ha="right", size=8, color=EDGE)
        path(ax, pts)
        corners(ax, pts, skip=(3,), right=(6,) if p[6] == 64 else ())       # 68: see f07
        txt(ax, 2.75, 66, "DD = 66", dy=-3, va="top", size=8, color=SWING)
        txt(ax, 4.75, 72, "B", color=EDGE, weight="bold")
        schematic_x(ax, ax is axs[0])
        ax.text(0.03, 1.25, t, transform=ax.transAxes, fontsize=9.5, weight="bold", va="top")
        ax.text(0.03, 1.185, sub, transform=ax.transAxes, fontsize=8.5, va="top", color=SOFT)
    return fig


def f16_in_between():
    assert PTS[7] == (57, 68) and PTS[11] == (95, 52) and PTS[15] == (130, 76)
    assert (C["ZD"], C["ZG"], C["GG"]) == (58, 64, 70) and B["DD"] <= C["GG"] and C["ZG"] < B["ZD"]
    fig, ax = plt.subplots(figsize=(W, 3.75))
    fig.subplots_adjust(left=0.075, right=0.99, top=0.985, bottom=0.115)
    ax.set(xlim=(41, 143), ylim=(40, 97), xticks=range(60, 141, 20), yticks=range(50, 91, 10))
    price_axes(ax)
    ax.add_patch(Rectangle((95, 40), 35, 57, fc=PALE, ec="none", zorder=0)).set_gid("bg")
    txt(ax, 112.5, 92.5, "stage in between (中阴)", size=9, weight="bold")
    txt(ax, 112.5, 88, "from 52 to 76", size=8.5)
    box(ax, 46, 63, 68, 74)
    box(ax, 75, 105, 58, 64)
    swing(ax, 46, 118, 66)
    txt(ax, 50, 66, "DD of B = 66", dy=-4, va="top", size=8.5, color=SWING)
    path(ax, PTS[5:])
    corners(ax, PTS[7:], skip=(0,), right=(3, 8), low=(4, 6))       # 68: see f07
    txt(ax, 61.3, 70, "B", color=EDGE, weight="bold")
    txt(ax, 92, 62, "later center", color=EDGE, size=8)
    for x, y, s in ((95, 52, "1"), (113, 57, "2"), (130, 76, "3")):
        mark(ax, x, y, s)
    bracket(ax, 46, 106, 82, "growing into one larger center", color=EDGE, open_right=True)
    return fig


def f17_two_readings():
    assert PTS[11] == (95, 52) and PTS[5] == (46, 66)
    fig, ax = worked_axes(3.9, (31, 119))
    box(ax, 12, 36, 82, 90)
    box(ax, 46, 63, 68, 74)
    path(ax, PTS)
    corners(ax, PTS, skip=[i for i in range(17) if i not in (0, 5, 11, 16)], low=(5, 11))
    txt(ax, 41, 87, "A", color=EDGE, weight="bold", ha="left")
    txt(ax, 68.5, 72, "B", color=EDGE, weight="bold", ha="left")
    ax.plot([95, 95], [55, 110], color=SOFT, lw=0.8, ls=":", zorder=1)
    ax.plot([46, 46], [42, 60], color=SOFT, lw=0.8, ls=":", zorder=1)
    for x, y in ((95, 52), (46, 66)):
        ax.plot([x], [y], "o", ms=5, color=INK, zorder=5)
    bracket(ax, 0.3, 94.4, 110, "finished falling trend (趋势)")
    bracket(ax, 95.6, 140, 110, "new movement")
    bracket(ax, 0.3, 45.4, 41, "finished piece", up=False)
    bracket(ax, 46.6, 143, 41, "part of a larger center (中枢), one level up", up=False, open_right=True)
    txt(ax, 142, 102.5, "first reading: cut at 52", ha="right", size=8.5, color=SOFT)
    txt(ax, 0, 49, "second reading: cut at 66", ha="left", size=8.5, color=SOFT)
    return fig


def f18_states():
    h = 3.7
    fig, ax = sheet(h)
    bw, bh = 2.05, 1.3
    xl, xr, yt, yb = 0.15, W - 0.15 - bw, h - 0.12 - bh, 0.12
    up = [(0, .34), (.16, .52), (.34, .72), (.55, 1)]
    top = [(0, .4), (.28, .7), (.58, 1), (.36, .74)]
    flip = lambda bars: [(1 - b, 1 - a) for a, b in bars]
    assert ex.fractal(top[1:], "top") and ex.fractal(flip(top)[1:], "bottom")
    states = {
        (1, 1): (xl, yt, up, "upward stroke\nextending"),
        (1, 0): (xr, yt, top, "top fractal\nforming"),
        (-1, 1): (xr, yb, flip(up), "downward stroke\nextending"),
        (-1, 0): (xl, yb, flip(top), "bottom fractal\nforming"),
    }
    for (a, b), (x, y, bars, s) in states.items():
        rounded(ax, x, y, bw, bh, fc="white" if b else PALE, ec=INK, lw=1.1)
        for k, (lo, hi) in enumerate(bars):
            hot = b == 0 and k > 0
            ax.add_patch(Rectangle((x + 0.14 + 0.16 * k, y + 0.2 + 0.9 * lo), 0.09, 0.9 * (hi - lo),
                                   fc=INK if hot else BAR, ec=INK, lw=0.7, zorder=4))
        txt(ax, x + 1.4, y + bh - 0.33, f"({a}, {b})".replace("-", "−"), size=11, weight="bold")
        txt(ax, x + 1.4, y + 0.48, s, size=8.5)
    links = [((1, 1), (1, 0)), ((1, 0), (1, 1)), ((1, 0), (-1, 1)), ((-1, 1), (-1, 0)), ((-1, 0), (-1, 1)), ((-1, 0), (1, 1))]
    nxt = {s: {q for p, q in links if p == s} for s in states}
    assert nxt == {(1, 1): {(1, 0)}, (1, 0): {(1, 1), (-1, 1)}, (-1, 1): {(-1, 0)}, (-1, 0): {(-1, 1), (1, 1)}}
    st = dict(color=INK, lw=1.4, scale=12)
    g, cx = 0.05, W / 2
    l, r = xl + bw + g, xr - g
    arrow(ax, (l, yt + 0.9), (r, yt + 0.9), **st)
    txt(ax, cx, yt + 1.03, "a top begins to form", size=8.5)
    arrow(ax, (r, yt + 0.4), (l, yt + 0.4), **st)
    txt(ax, cx, yt + 0.26, "the rise goes on", size=8.5)
    arrow(ax, (r, yb + 0.9), (l, yb + 0.9), **st)
    txt(ax, cx, yb + 1.03, "a bottom begins to form", size=8.5)
    arrow(ax, (l, yb + 0.4), (r, yb + 0.4), **st)
    txt(ax, cx, yb + 0.26, "the fall goes on", size=8.5)
    arrow(ax, (xr + bw / 2, yt - g), (xr + bw / 2, yb + bh + g), **st)
    txt(ax, xr + bw / 2 - 0.1, (yt + yb + bh) / 2, "the stroke turns down", ha="right", size=8.5)
    arrow(ax, (xl + bw / 2, yb + bh + g), (xl + bw / 2, yt - g), **st)
    txt(ax, xl + bw / 2 + 0.1, (yt + yb + bh) / 2, "the stroke turns up", ha="left", size=8.5)
    txt(ax, cx, (yt + yb + bh) / 2, "bars are\nschematic", size=8, color=SOFT)
    return fig


def f19_timeline():
    # first lesson, last lesson, text, distance from the axis, side of the text, x of the text (None: at the mark)
    main = [(17, 17, "17: center (中枢), trend,\nconsolidation", 1.0, "center", None),
            (62, 67, "62–67: exact fractal (分型),\nstroke (笔), segment (线段)", 1.0, "right", 68),
            (72, 72, "72: geometry and\ndynamics", 2.1, "center", None),
            (84, 84, "84: two functions\nf1 and f2", 1.0, "center", None),
            (99, 102, "99–102: larger\ncenter, unique\ndivision", 1.85, "center", None)]
    minor = [(11, 16, "11–16: moving averages,\nhighs and lows\n(later replaced)", 1.95, "center", 12.5),
             (20, 20, "20: edges,\nthird kind", 0.9, "center", None),
             (24, 27, "24–27: divergence,\nnesting", 2.65, "left", 25),
             (29, 29, "29: outcomes after\na divergence", 1.8, "left", 28.5),
             (37, 37, "37: conditions\nfor divergence", 0.9, "left", 36.5),
             (71, 71, "71, 78: additions\nto the segment rule", 0.9, "right", 79.3),
             (78, 78, None, 0.9, "right", None),
             (81, 81, "81: new stroke", 1.8, "center", None),
             (92, 92, "92: midpoint\nmonitor", 0.9, "center", None)]
    missing = [86, 87, 90, 91, 93, 98] + list(range(103, 109))
    fig, ax = plt.subplots(figsize=(W, 3.85))
    fig.subplots_adjust(left=0.01, right=0.99, top=0.995, bottom=0.07)
    ax.set(xlim=(-1.5, 110.5), ylim=(-3.6, 3.0))
    ax.axis("off")
    hh = 0.2
    ax.add_patch(Rectangle((0.5, -hh), 108, 2 * hh, fc="white", ec=INK, lw=0.9, zorder=2))
    for n in missing:
        ax.add_patch(Rectangle((n - 0.5, -hh), 1, 2 * hh, fc="white", ec=SOFT, lw=0.5, hatch="//////", zorder=3))
    for marks, sgn, fc, ec, lw, style in ((main, 1, EDGE, EDGE, 1.3, dict(va="bottom", size=9, weight="bold")),
                                          (minor, -1, BAR, SOFT, 0.8, dict(va="top", size=8))):
        for a, b, s, y, ha, tx in marks:
            ax.add_patch(Rectangle((a - 0.5, -hh), b - a + 1, 2 * hh, fc=fc, ec=ec, lw=0.5, zorder=4))
            m = (a + b) / 2
            ax.plot([m, m], [sgn * hh, sgn * (y - 0.06)], color=ec if sgn > 0 else GREY, lw=lw, zorder=3 if sgn > 0 else 1)
            if s:
                txt(ax, m if tx is None else tx, sgn * y, s, ha=ha, **style)
    txt(ax, 0.5, hh, "lesson 1", dy=3, va="bottom", ha="left", size=8)
    txt(ax, 108.5, hh, "108", dy=3, va="bottom", ha="right", size=8)
    fig.legend(handles=[Rectangle((0, 0), 1, 1, fc=EDGE), Rectangle((0, 0), 1, 1, fc=BAR, ec=SOFT, lw=0.5),
                        Rectangle((0, 0), 1, 1, fc="white", ec=SOFT, lw=0.5, hatch="//////")],
               labels=["main change", "other step", "lesson text missing in the local copy"], ncols=3, frameon=False,
               fontsize=8, loc="lower center", bbox_to_anchor=(0.5, 0.0), handlelength=1.4, columnspacing=2.5)
    return fig


ALL = [f01_memo_tree, f02_one_chart, f03_inclusion_fractal, f04_stroke, f05_segment_end, f06_center_anatomy,
       f07_center_futures, f08_nine_pieces, f09_movement_types, f10_levels, f11_divergence_macd,
       f12_consolidation_divergence, f13_nesting, f14_three_points,
       f15_minimum_return, f16_in_between, f17_two_readings, f18_states, f19_timeline]


def main(names):
    bad = []
    for make in ALL:
        if names and make.__name__.split("_")[0] not in names:
            continue
        fig = make()
        bad += check_layout(fig, make.__name__)
        fig.savefig(HERE / f"{make.__name__}.svg", metadata={"Date": None})
        plt.close(fig)
        print("wrote", make.__name__ + ".svg")
    if bad:
        sys.exit(f"{len(bad)} layout problems")


if __name__ == "__main__":
    main(sys.argv[1:])
