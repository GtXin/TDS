"""Figure for memo044: candidate 1 round 2 on example 1 (case 1), example 2 (case 9) and example 3 (minimalist input A).
Run: PYTHONPATH=src:. uv run --with matplotlib python artifacts/mas/memo044-zoushi/make_figure.py"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Rectangle
src = open("artifacts/mas/define-zoushi/trials/data_check.py").read().replace("\nmain()\n", "\n")
dc = {}; exec(compile(src, "data_check.py", "exec"), dc)
FP = FontProperties(fname="/System/Library/Fonts/STHeiti Medium.ttc")
NAME = {"up": "上涨", "down": "下跌", "panzheng": "盘整"}
COL = {"up": ["#c0392b"], "down": ["#1e8449"], "panzheng": ["#2e6db4", "#8e44ad"]}
CASES = [("例一：三个中枢依次上移，一段上涨", [12,10,13,11,20,16,19,17,28,24,27,25,35,31]),
         ("例二：下跌之后禁连，Z2单独成盘整", [26,28,26,33,24,27,18,22,13,16,9,18,9,14,9,11,7,9,2,5,3,6,3]),
         ("例三：开放中枢Z1的外围不含最后一段", [30,22,27,23,26,12,15,10,14,11,23])]
fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
for n, (ax, (title, p)) in enumerate(zip(axes, CASES)):
    X = dc["legs"]([float(v) for v in p]); Z, mv = dc["cand"](X, 3)
    ax.plot(range(len(p)), p, color="#555", lw=1.2, zorder=3)
    color = {}; seen = {}
    for m in mv:
        k = m[0]; color[m[1][0]] = COL[k][seen.get(k, 0) % len(COL[k])]; seen[k] = seen.get(k, 0) + 1
    owner = {c: color[m[1][0]] for m in mv for c in m[1]}
    for i, z in enumerate(Z):
        col = owner[i]; lo, hi = dc["outer"](X, z, True)
        e = z.terminal if z.terminal is not None else len(X) - 1
        ax.add_patch(Rectangle((z.start, lo), e - z.start, hi - lo, fill=False, ls="--", ec=col, lw=1.3))
        if z.high > z.low:
            ax.add_patch(Rectangle((z.start, z.low), 3, z.high - z.low, color=col, alpha=0.35))
        else:
            ax.plot([z.start, z.start + 3], [z.low, z.low], color=col, lw=2.5, alpha=0.7)
        ax.text(z.start + 0.1, hi + 0.4, f"Z{i}", color=col, fontsize=9)
        if n == 2 and z.terminal is None:
            lo2, hi2 = dc["outer"](X, z, False)
            ax.add_patch(Rectangle((z.start, lo2), len(X) - z.start, hi2 - lo2, fill=False, ls=":", ec="#888", lw=1.2))
            ax.text(z.start + 0.2, hi2 + 0.4, "含最后一段时的外围（候选二）", color="#777", fontproperties=FP, fontsize=8)
    for j, (k, g, first, end, ans) in enumerate(mv):
        stop = end if end is not None else len(X); col = color[g[0]]
        ax.axvspan(first, stop, color=col, alpha=0.07)
        state = "已结束" if end is not None else "尚未结束"
        ax.text((first + stop) / 2, min(p) - 1.6 - 1.4 * (j % 2), f"{NAME[k]}·{state}", ha="center", color=col, fontproperties=FP, fontsize=10)
    ax.set_title(title, fontproperties=FP, fontsize=11)
    ax.set_xlabel("端点序号，线段i连接端点i与i+1", fontproperties=FP)
    ax.set_ylim(min(p) - 4.2, max(p) + 2.5); ax.grid(alpha=0.2)
axes[0].set_ylabel("价格", fontproperties=FP)
fig.tight_layout()
fig.savefig("docs/memo/memoWX_044_Chan_zoushi/f1-three-cases.png", dpi=160)
print("ok")
