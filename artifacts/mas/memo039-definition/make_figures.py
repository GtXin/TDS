"""Draw the three figures of memo 039. Usage: uv run --with matplotlib python make_figures.py"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "docs/memo/memoWX_039_definitionAboutDefinition"
plt.rcParams["font.family"] = ["Liberation Sans", "WenQuanYi Zen Hei"]
INK, BLUE, RED, GREY = "#1f2933", "#1f5a99", "#b23a2e", "#6b7680"


def box(ax, x, y, w, h, title, body="", edge=BLUE, fill="#eef4fa"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=fill, ec=edge, lw=1.5))
    ax.text(x + w / 2, y + h - 0.32 if body else y + h / 2, title, ha="center", va="center",
            fontsize=13, weight="bold", color=INK)
    if body:
        ax.text(x + w / 2, y + (h - 0.55) / 2, body, ha="center", va="center", fontsize=10.5,
                color=INK, linespacing=1.4)


def arrow(ax, a, b, color=INK, both=False):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="<->" if both else "->", lw=1.8, color=color))


def canvas(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set(xlim=(0, w), ylim=(0, h))
    ax.axis("off")
    return fig, ax


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


OUT.mkdir(exist_ok=True)

fig, ax = canvas(11, 4.5)
for x, title, body in ((0.1, "Idea", "what the term is for,\nclear cases in and out"),
                       (4.2, "Rule", "the condition that decides\nwhat falls under the term"),
                       (8.3, "Test", "a finite procedure\non the bars that exist")):
    box(ax, x, 2.3, 2.6, 1.6, title, body)
    arrow(ax, (x + 1.3, 1.25), (x + 1.3, 2.25), GREY)
for x, name, how in ((3.45, "faithful", "tested by cases,\nnever proved"),
                     (7.55, "correct", "can be proved")):
    arrow(ax, (x - 0.7, 3.1), (x + 0.7, 3.1), both=True)
    ax.text(x, 3.35, name, ha="center", fontsize=12, weight="bold", color=RED)
    ax.text(x, 2.9, how, ha="center", va="top", fontsize=9.5, color=GREY)
box(ax, 0.1, 0.3, 10.8, 0.9, "Ground: terms that are primitive or already defined", edge=GREY, fill="#f3f4f5")
save(fig, "f1-framework.png")

fig, axes = plt.subplots(1, 3, figsize=(11, 3.9), sharey=True)
for ax, last, note in zip(axes, (14, 10, 8), ("a center, 10 to 14", "one shared price, 10", "no center")):
    low, high = max(10, 4, 4), min(18, 18, last)
    if high > low:
        ax.add_patch(Rectangle((0, low), 3, high - low, fc="#cfe0f1", ec=BLUE, lw=1.2))
    elif high == low:
        ax.plot([0, 3], [low, low], color=BLUE, lw=2.5)
    ax.plot([0, 1, 2], [10, 18, 4], color=INK, lw=2.2, marker="o", ms=4)
    ax.plot([2, 3], [4, last], color=RED, lw=2.6, marker="o", ms=4)
    for x, p, dy in ((0, 10, -1.3), (1, 18, 0.7), (2, 4, -1.4), (3, last, 0.7)):
        ax.text(x, p + dy, str(p), ha="center", fontsize=11, color=RED if x == 3 else INK)
    ax.set_title(note, fontsize=12.5, weight="bold", color=INK)
    ax.set(xlim=(-0.3, 3.35), ylim=(1.5, 20.5), xticks=[])
    ax.spines[["top", "right", "bottom"]].set_visible(False)
axes[0].set_ylabel("price", fontsize=11)
fig.tight_layout()
save(fig, "f2-cases.png")

fig, ax = canvas(11, 5.6)
ax.text(2.5, 5.3, "Looks down: reaches a base", ha="center", fontsize=13, weight="bold", color=BLUE)
ax.text(8.4, 5.3, "Looks up: never reaches one", ha="center", fontsize=13, weight="bold", color=RED)
left = ("completed segments", "center, level 1", "completed movement, level 1", "center, level 2")
for i, name in enumerate(left):
    box(ax, 0.6, 0.2 + 1.2 * i, 3.8, 0.7, name, edge=GREY if i == 0 else BLUE,
        fill="#f3f4f5" if i == 0 else "#eef4fa")
    if i:
        arrow(ax, (2.5, 0.18 + 1.2 * i), (2.5, 1.2 * i - 0.27), BLUE)
for i in range(3):
    box(ax, 6.5, 0.2 + 1.2 * i, 3.8, 0.7, f"center, level {i + 1}", edge=RED, fill="#fbeeec")
    arrow(ax, (8.4, 0.93 + 1.2 * i), (8.4, 1.37 + 1.2 * i), RED)
ax.text(8.4, 4.05, "...", ha="center", va="center", fontsize=22, weight="bold", color=RED)
ax.text(8.62, 1.15, "defined by what it becomes", va="center", fontsize=9.5, color=GREY)
ax.text(2.72, 1.15, "defined by its pieces", va="center", fontsize=9.5, color=GREY)
save(fig, "f3-levels.png")
