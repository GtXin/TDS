"""Draw the eleven figures of memo 040 and check their numbers with the memo 022 scanner.

Usage: python make_figures.py   (needs matplotlib; run from anywhere)
"""
import pathlib
import sys
from datetime import datetime, timedelta, timezone

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "docs/memo/memoWX_040_definitionAboutDefinition"
sys.path.insert(0, str(ROOT / "src"))
from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus  # noqa: E402

plt.rcParams["font.family"] = ["Arial", "DejaVu Sans"]
INK, BLUE, RED, GREY, GREEN = "#1f2933", "#1f5a99", "#b23a2e", "#6b7680", "#2f7d4f"
T0 = datetime(2026, 1, 1, tzinfo=timezone.utc)


def scan(prices):
    """Run the memo 022 scanner on segments between consecutive prices."""
    segs = [Segment(i, "fig", i, i + 1, float(i), float(i + 1), T0 + timedelta(hours=i),
                    T0 + timedelta(hours=i + 1), float(a), float(b), float(min(a, b)),
                    float(max(a, b)), 1 if b > a else -1, T0 + timedelta(hours=i + 1))
            for i, (a, b) in enumerate(zip(prices, prices[1:]))]
    return scan_zhongshus(segs).centers


def box(ax, x, y, w, h, title, body="", edge=BLUE, fill="#eef4fa", size=13):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=fill, ec=edge, lw=1.5))
    ax.text(x + w / 2, y + h - 0.32 if body else y + h / 2, title, ha="center", va="center",
            fontsize=size, weight="bold", color=INK)
    if body:
        ax.text(x + w / 2, y + (h - 0.5) / 2, body, ha="center", va="center", fontsize=10.5,
                color=INK, linespacing=1.4)


def arrow(ax, a, b, color=INK, style="->", curve=0.0):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle=style, lw=1.8, color=color,
                                          connectionstyle=f"arc3,rad={curve}"))


def canvas(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set(xlim=(0, w), ylim=(0, h))
    ax.axis("off")
    return fig, ax


def path(ax, prices, last_red=False):
    n = len(prices) - 1
    k = n - 1 if last_red else n
    ax.plot(range(k + 1), prices[:k + 1], color=INK, lw=2.2, marker="o", ms=4)
    if last_red:
        ax.plot([k, n], prices[k:], color=RED, lw=2.6, marker="o", ms=4)
    for x, p in enumerate(prices):
        near = prices[x - 1] if x else prices[1]
        ax.text(x, p + (0.75 if p > near else -1.75), str(p), ha="center", fontsize=11,
                color=RED if last_red and x == n else INK, zorder=5,
                bbox=dict(boxstyle="round,pad=0.08", fc="white", ec="none", alpha=0.85))
    ax.set(xticks=[], xlim=(-0.35, n + 0.35))
    ax.spines[["top", "right", "bottom"]].set_visible(False)


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


OUT.mkdir(parents=True, exist_ok=True)

# f1: one chart, two readings
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.7), sharey=True)
for ax, title in zip(axes, ("First reader: a center at 10", "Second reader: no center")):
    path(ax, [10, 18, 4, 10])
    ax.set_title(title, fontsize=12.5, weight="bold", color=INK)
    ax.set_ylim(1.5, 20.5)
axes[0].plot([0, 3], [10, 10], color=BLUE, lw=3, zorder=0)
axes[1].plot([0, 3], [10, 10], color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=0)
axes[0].set_ylabel("price", fontsize=11)
fig.tight_layout()
save(fig, "f01-two-readings.png")

# f2: one set of turning points, two chains of strokes (schematic)
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.5), sharey=True)
xs, ps = [0, 5, 10, 16, 22], [10, 18, 14, 23, 12]
for ax, keep, title in zip(axes, ([0, 1, 2, 3, 4], [0, 3, 4]), ("Four strokes", "Two strokes")):
    ax.plot(xs, ps, color="#c4ccd4", lw=1.4, ls=(0, (4, 3)))
    ax.scatter(xs, ps, color=GREY, s=26, zorder=3)
    ax.plot([xs[i] for i in keep], [ps[i] for i in keep], color=BLUE, lw=2.6)
    ax.set_title(title, fontsize=12.5, weight="bold", color=INK)
    ax.set(xticks=[], ylim=(7, 25))
    ax.spines[["top", "right", "bottom"]].set_visible(False)
axes[0].set_ylabel("price", fontsize=11)
fig.tight_layout()
save(fig, "f03-two-chains.png")

# f3: the terms, bottom to top, with their state
fig, ax = canvas(10.5, 5.6)
rows = [("merged bar, fractal, stroke, segment", "defined and implemented", GREEN, "#edf6f0"),
        ("center, one level", "defined and implemented", GREEN, "#edf6f0"),
        ("movement type, one level", "defined, several choices still open", "#b7791f", "#fdf6e7"),
        ("divergence", "proposed, strength provisional", "#b7791f", "#fdf6e7"),
        ("buy and sell points", "defined in KWX 013 only", "#b7791f", "#fdf6e7"),
        ("center, higher levels", "defined in KWX 010, draft in KWX 022", "#b7791f", "#fdf6e7"),
        ("upgrade", "not defined in TDS", RED, "#fbeeec")]
for i, (name, state, edge, fill) in enumerate(rows):
    y = 0.1 + 0.8 * i
    box(ax, 0.2, y, 5.6, 0.6, name, edge=edge, fill=fill, size=12.5)
    ax.text(6.15, y + 0.3, state, va="center", fontsize=12, color=edge)
save(fig, "f05-terms.png")

# f4: idea, rule, test on one ground
fig, ax = canvas(11, 4.1)
for x, title, body in ((0.1, "Idea", "what the term is for,\nclear cases in and out"),
                       (4.2, "Rule", "the condition that decides\nwhat falls under the term"),
                       (8.3, "Test", "a finite procedure\non the bars that exist")):
    box(ax, x, 2.1, 2.6, 1.6, title, body)
for x, name, how in ((3.45, "faithful", "tested by cases,\nnever proved"),
                     (7.55, "correct", "can be proved")):
    arrow(ax, (x - 0.7, 2.9), (x + 0.7, 2.9), style="<->")
    ax.text(x, 3.12, name, ha="center", fontsize=12, weight="bold", color=RED)
    ax.text(x, 2.7, how, ha="center", va="top", fontsize=9.5, color=GREY)
arrow(ax, (5.5, 1.15), (5.5, 2.05), GREY)
box(ax, 0.1, 0.2, 10.8, 0.9, "Ground: terms that are primitive or already defined", edge=GREY, fill="#f3f4f5")
save(fig, "f06-framework.png")

# f5: three cases that differ in the last price
fig, axes = plt.subplots(1, 3, figsize=(11, 3.9), sharey=True)
for ax, last, note, want in zip(axes, (14, 10, 8), ("a center, 10 to 14", "a center at the price 10", "no center"),
                                ((10, 14), (10, 10), None)):
    got = scan([10, 18, 4, last])
    assert (None if not got else (got[0].low, got[0].high)) == want, (last, got)
    if want and want[0] < want[1]:
        ax.add_patch(Rectangle((0, want[0]), 3, want[1] - want[0], fc="#cfe0f1", ec=BLUE, lw=1.2))
    elif want:
        ax.plot([0, 3], [10, 10], color=BLUE, lw=3, zorder=0)
    path(ax, [10, 18, 4, last], last_red=True)
    ax.set_title(note, fontsize=12.5, weight="bold", color=INK)
    ax.set_ylim(1.5, 20.5)
axes[0].set_ylabel("price", fontsize=11)
fig.tight_layout()
save(fig, "f08-cases.png")

# f6: not yet, then yes (numbers of the worked example in memo 022, 002.d)
walk = [18, 12, 16, 13, 19, 14, 22, 18]
before, after = scan(walk[:-1]), scan(walk)
assert (before[0].low, before[0].high, before[0].terminal) == (13, 16, None)
assert (after[0].low, after[0].high, after[0].terminal, after[0].confirmation) == (13, 16, 5, 6)
assert scan(walk[:-1] + [16])[0].terminal is None  # a return that touches the edge keeps it open
fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.9), sharey=True)
for ax, prices, title, red in ((axes[0], walk[:-1], "Has it ended: not yet", False),
                               (axes[1], walk, "Has it ended: yes", True)):
    left, right = after[0].left.x, after[0].right.x if red else len(prices) - 1
    ax.add_patch(Rectangle((left, 13), right - left, 3, fc="#cfe0f1", ec="none"))
    ax.plot([left, left], [13, 16], color=BLUE, lw=1.6)
    if red:
        ax.plot([right, right], [13, 16], color=BLUE, lw=1.6)
    path(ax, prices, last_red=red)
    ax.set_title(title, fontsize=12.5, weight="bold", color=INK)
    ax.set_ylim(9.5, 24.5)
axes[0].set_ylabel("price", fontsize=11)
fig.tight_layout()
save(fig, "f07-not-yet.png")

# f7: pieces below against a circle
fig, ax = canvas(11, 5.4)
ax.text(2.5, 5.1, "Upgrade left out: reaches a base", ha="center", fontsize=13, weight="bold", color=BLUE)
ax.text(8.4, 5.1, "Upgrade written in: a circle", ha="center", fontsize=13, weight="bold", color=RED)
for i, name in enumerate(("completed segments", "center, level 1", "completed movement, level 1", "center, level 2")):
    box(ax, 0.6, 0.2 + 1.2 * i, 3.8, 0.7, name, edge=GREY if i == 0 else BLUE,
        fill="#f3f4f5" if i == 0 else "#eef4fa")
    if i:
        arrow(ax, (2.5, 0.18 + 1.2 * i), (2.5, 1.2 * i - 0.27), BLUE)
box(ax, 6.7, 3.5, 3.4, 0.8, "center, level 2", edge=RED, fill="#fbeeec")
box(ax, 6.7, 1.1, 3.4, 0.8, "center, level 1", edge=RED, fill="#fbeeec")
arrow(ax, (7.5, 1.95), (7.5, 3.45), RED)
arrow(ax, (9.3, 3.45), (9.3, 1.95), RED)
ax.text(7.35, 2.7, "defined by what\nit becomes", ha="right", va="center", fontsize=10, color=GREY)
ax.text(9.45, 2.7, "built from\nits pieces", ha="left", va="center", fontsize=10, color=GREY)
save(fig, "f10-circle.png")

# f8: 27 segments nested three deep
fig, ax = canvas(11, 3.5)
for level, (count, edge, fill) in enumerate(((27, GREY, "#f3f4f5"), (9, BLUE, "#eef4fa"),
                                             (3, BLUE, "#dce9f5"), (1, BLUE, "#c5daee"))):
    w = 9.0 / count
    for k in range(count):
        ax.add_patch(Rectangle((1.9 + k * w + 0.03, 0.2 + 0.8 * level), w - 0.06, 0.6, fc=fill, ec=edge, lw=1.2))
    ax.text(1.75, 0.5 + 0.8 * level, "segments: 27" if level == 0 else f"level {level}: {count}",
            ha="right", va="center", fontsize=11.5, color=INK)
save(fig, "f11-nesting.png")
assert 3 ** 3 <= 53 < 3 ** 4

# f02: a top and a bottom fractal
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.7), sharey=True)
for ax, bars, title in ((axes[0], ((10, 14), (12, 18), (9, 13)), "Top fractal"),
                        (axes[1], ((13, 18), (8, 14), (10, 16)), "Bottom fractal")):
    steps = [(b[0] - a[0], b[1] - a[1]) for a, b in zip(bars, bars[1:])]
    assert steps[0][0] * steps[0][1] > 0 and steps[1][0] * steps[1][1] > 0 and steps[0][0] * steps[1][0] < 0
    for x, (low, high) in enumerate(bars):
        ax.add_patch(Rectangle((x - 0.17, low), 0.34, high - low, fc="#cfe0f1" if x == 1 else "#e8ecf0",
                               ec=BLUE if x == 1 else GREY, lw=1.6))
    ax.set_title(title, fontsize=12, weight="bold", color=INK)
    ax.set(xlim=(-0.7, 2.7), ylim=(7, 19), xticks=[], yticks=[])
    ax.spines[["top", "right", "bottom"]].set_visible(False)
axes[0].set_ylabel("price", fontsize=11)
fig.tight_layout()
save(fig, "f02-fractal.png")

# f04: one center, two rising centers
one, two = [18, 12, 16, 13, 19, 14], [18, 12, 16, 13, 19, 14, 24, 20, 26, 21]
got1, got2 = scan(one), scan(two)
assert [(z.low, z.high) for z in got1] == [(13, 16)] and [(z.low, z.high) for z in got2] == [(13, 16), (21, 24)]
assert got2[0].terminal == 5 and max(two[:6]) < min(two[6:])  # outer ranges [12,19] and [20,26] are separate
fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.8), sharey=True, gridspec_kw={"width_ratios": (5, 9)})
for ax, prices, boxes, title in ((axes[0], one, ((got1[0].left.x, 5, 13, 16),), "One center"),
                                 (axes[1], two, ((got2[0].left.x, got2[0].right.x, 13, 16),
                                                 (got2[1].left.x, 9, 21, 24)), "Two centers, rising")):
    for x0, x1, low, high in boxes:
        ax.add_patch(Rectangle((x0, low), x1 - x0, high - low, fc="#cfe0f1", ec=BLUE, lw=1.2))
    path(ax, prices)
    ax.set_title(title, fontsize=12.5, weight="bold", color=INK)
    ax.set_ylim(9, 28.5)
axes[0].set_ylabel("price", fontsize=11)
fig.tight_layout()
save(fig, "f04-movements.png")

# f09: nine segments, one center or three groups (first nine segments of the G1 path in memo 038)
nine = [25, 14, 20, 15, 19, 14.5, 19.5, 15.5, 18.5, 14]
got = scan(nine)
groups = [(min(nine[k:k + 4]), max(nine[k:k + 4])) for k in (0, 3, 6)]
share = (max(g[0] for g in groups), min(g[1] for g in groups))
assert len(got) == 1 and (got[0].low, got[0].high, got[0].terminal) == (15, 20, None) and share == (14.5, 19.5)
fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
axes[0].add_patch(Rectangle((got[0].left.x, 15), 9 - got[0].left.x, 5, fc="#cfe0f1", ec=BLUE, lw=1.2))
for k, (low, high) in enumerate(groups):
    axes[1].add_patch(Rectangle((3 * k + 0.05, low), 2.9, high - low, fc="none", ec=GREY, lw=1.5, ls=(0, (4, 3))))
axes[1].add_patch(Rectangle((0, share[0]), 9, share[1] - share[0], fc="#dcefe3", ec=GREEN, lw=1.2, zorder=0))
for ax, title in zip(axes, ("One center, 15 to 20, still going", "Three groups that share 14.5 to 19.5")):
    path(ax, nine)
    ax.set_title(title, fontsize=12.5, weight="bold", color=INK)
    ax.set_ylim(11.5, 27)
axes[0].set_ylabel("price", fontsize=11)
fig.tight_layout()
save(fig, "f09-nine-pieces.png")
print("figures written, all checks passed")
