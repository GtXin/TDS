"""Draw the figures of memo 042. Usage: python make_figures.py (matplotlib)"""
import json
import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parents[2] / "docs/memo/memoWX_042_Chan_zhongshu"
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(HERE))
from rules import pieces  # noqa: E402
from variant import variant  # noqa: E402

plt.rcParams["font.family"] = ["Arial", "Hiragino Sans GB", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False
INK, BLUE, RED, GREY, GREEN = "#1f2933", "#1f5a99", "#b23a2e", "#6b7680", "#2f7d4f"


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def path(ax, prices, red=(), dash=()):
    for k in range(len(prices) - 1):
        ax.plot([k, k + 1], prices[k:k + 2], color=RED if k in red else GREEN if k in dash else INK, lw=2.3, marker="o", ms=4)
    span = max(prices) - min(prices)
    for x, p in enumerate(prices):
        near = prices[x - 1] if x else prices[1]
        ax.text(x, p + (0.025 if p > near else -0.025) * span, f"{p:g}", ha="center", va="bottom" if p > near else "top", fontsize=10.5, color=INK,
                bbox=dict(boxstyle="round,pad=0.06", fc="white", ec="none", alpha=0.85), zorder=5)
    ax.set(xticks=[], yticks=[], xlim=(-0.4, len(prices) - 0.6))
    ax.spines[["top", "right", "bottom"]].set_visible(False)


def zone(ax, x0, x1, lo, hi, color="#cfe0f1", edge=BLUE):
    ax.add_patch(Rectangle((x0, lo), x1 - x0, hi - lo, fc=color, ec=edge, lw=1.2, zorder=0))


# f1 anatomy
prices = [18, 12, 16, 13, 19, 14, 24, 20, 26, 21]
c = variant(pieces(prices))
assert [(z["first"], z["zd"], z["zg"], z["leave"], z["ret"]) for z in c] == [(0, 13, 16, 5, 6), (6, 21, 24, None, None)]
fig, ax = plt.subplots(figsize=(10.5, 4.6))
zone(ax, 0, 5, 13, 16)
zone(ax, 6, 9, 21, 24)
path(ax, prices, red=(6,), dash=(5,))
ax.text(1.5, 9.3, "形成中枢的三段", ha="center", fontsize=11.5, color=BLUE)
ax.plot([0, 3], [10.4, 10.4], color=BLUE, lw=1.5)
ax.text(4, 9.3, "其后的成员", ha="center", fontsize=11.5, color=BLUE)
ax.plot([3.1, 5], [10.4, 10.4], color=BLUE, lw=1.5)
ax.text(5.35, 20.3, "离开段", ha="right", fontsize=11.5, color=GREEN, weight="bold")
ax.annotate("回抽段：从上方向下，\n够不着 [13,16]，中枢已经结束", (6.8, 20.5), (6.3, 15.6), fontsize=11.5, color=RED,
            arrowprops=dict(arrowstyle="->", color=RED))
ax.text(3.05, 16.35, "ZG = 16", fontsize=10.5, color=BLUE)
ax.text(1.55, 13.25, "ZD = 13", fontsize=10.5, color=BLUE)
ax.text(7.6, 28.0, "下一个中枢 [21,24]，从回抽段开始", ha="center", fontsize=11.5, color=BLUE)
ax.set_ylim(8.4, 29.6)
save(fig, "f1-anatomy.png")

# f2 why the direction matters: a plain rise
prices = [10, 18, 14, 26, 21, 34, 28, 42]
p = pieces(prices)
wrong = [(k, max(x[2] for x in p[k:k + 3]), min(x[3] for x in p[k:k + 3])) for k in range(len(p) - 2)]
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
ups = [(k, lo, hi) for k, lo, hi in wrong if k % 2 == 0 and lo <= hi]
downs = [(k, lo, hi) for k, lo, hi in wrong if k % 2 and lo <= hi]
assert len(ups) == 3 and not downs
for k, lo, hi in ups:
    zone(axes[0], k, k + 3, lo, hi, "#f6dcd8", RED)
for ax, title in zip(axes, ("首段向上的三段：每一组都重叠", "首段向下的三段：没有一组重叠")):
    path(ax, prices)
    ax.set_title(title, fontsize=12.5, weight="bold", color=INK)
    ax.set_ylim(6, 46)
for k in (1, 3, 5):
    if k + 2 < len(p):
        lo, hi = p[k][3], p[k + 2][2]
        assert hi > lo
        axes[1].add_patch(Rectangle((k, lo), 3, hi - lo, fc="#cde8d3", ec="none", zorder=0))
        axes[1].plot([k, k + 3], [lo, lo], color=GREEN, lw=1, ls=(0, (4, 3)), zorder=1)
        axes[1].plot([k, k + 3], [hi, hi], color=GREEN, lw=1, ls=(0, (4, 3)), zorder=1)
fig.tight_layout()
save(fig, "f2-direction.png")

# f3 real chart, four settings
seg = json.loads((HERE / "trials/real_segments.json").read_text())
res = json.loads((HERE / "trials/real_final.json").read_text())
names = {"bi-strong_xd-strong": "笔强／线段强", "bi-strong_xd-weak": "笔强／线段弱", "bi-weak_xd-strong": "笔弱／线段强", "bi-weak_xd-weak": "笔弱／线段弱"}
fig, axes = plt.subplots(4, 1, figsize=(12, 13.2), sharex=True)
for ax, (m, s) in zip(axes, seg.items()):
    ax.plot([s[0][0]] + [x[1] for x in s], [s[0][2]] + [x[3] for x in s], color="#475569", lw=1.1)
    new, old = res[m]["new"], res[m]["memo022"]
    same = {(z[0], z[4], z[5]) for z in new} & {(z[0], z[3], z[4]) for z in old}
    for z in new:
        zone(ax, s[z[0]][0], s[z[1]][1], z[4], z[5], "#cfe0f1" if (z[0], z[4], z[5]) in same else "#d6ecd9", BLUE if (z[0], z[4], z[5]) in same else GREEN)
    for z in old:
        if (z[0], z[3], z[4]) not in same:
            last = z[1] if z[1] is not None else len(s) - 1
            ax.add_patch(Rectangle((s[z[0]][0], z[3]), s[last][1] - s[z[0]][0], z[4] - z[3], fc="none", ec=RED, lw=1.6, ls=(0, (4, 3)), zorder=6))
    ax.set_title(f"{names[m]}　线段 {len(s)}　本memo {len(new)} 个　memo022 {len(old)} 个　相同 {len(same)} 个", fontsize=11.5, loc="left", color=INK)
    ax.spines[["top", "right"]].set_visible(False)
    print(m, len(new), len(old), len(same))
axes[-1].set_xlabel("K线序号（15分钟）", fontsize=10.5)
fig.tight_layout()
save(fig, "f3-real.png")

# f4 the beginning of the strong/strong chart: why memo 022 finds one more center
s = seg["bi-strong_xd-strong"][:10]
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3), sharey=True)
for ax, title in zip(axes, ("memo022：最早重叠的三段", "本memo：首段方向固定")):
    ax.plot([s[0][0]] + [x[1] for x in s], [s[0][2]] + [x[3] for x in s], color=INK, lw=1.8, marker="o", ms=3.5)
    for k, x in enumerate(s):
        ax.text((x[0] + x[1]) / 2, (x[2] + x[3]) / 2, str(k), fontsize=10, ha="center", va="center", color=GREY,
                bbox=dict(boxstyle="circle,pad=0.12", fc="white", ec=GREY, lw=0.6))
    ax.set_title(title, fontsize=12.5, weight="bold", color=INK)
    ax.spines[["top", "right"]].set_visible(False)
for z in res["bi-strong_xd-strong"]["memo022"][:2]:
    zone(axes[0], s[z[0]][0], s[z[1]][1], z[3], z[4], "#f6dcd8" if z[0] == 1 else "#cfe0f1", RED if z[0] == 1 else BLUE)
z = res["bi-strong_xd-strong"]["new"][0]
zone(axes[1], s[z[0]][0], s[z[1]][1], z[4], z[5])
fig.tight_layout()
save(fig, "f4-start.png")
print("figures written")
