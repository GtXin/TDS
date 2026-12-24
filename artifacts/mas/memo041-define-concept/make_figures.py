"""Draw the figures of memo 041 and recount its corpus numbers. Usage: python make_figures.py"""
import pathlib
import re
import sys
from datetime import datetime, timedelta, timezone

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "docs/memo/memoWX_041_howToDefineAConcept"
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "src"))
from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus  # noqa: E402

plt.rcParams["font.family"] = ["Arial", "DejaVu Sans"]
INK, BLUE, RED, GREY = "#1f2933", "#1f5a99", "#b23a2e", "#6b7680"

# corpus counts quoted in section 000, and lessons that have replies (found by text markers, approximate)
STRUCT = "走势|中枢|级别|线段|盘整|趋势|上涨|下跌"
sentences, replies = [], {}
files = sorted((ROOT / "references/chan_theory").glob("[0-9]*.md"))
for f in files:
    replies[int(f.stem)] = 0
    for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        plain = re.sub(r"</?[a-zA-Z][^>]*>|\*", "", line)
        if re.search(r"={2,}", plain) or re.match(r"\W*缠中说禅\W*\d{4}-", plain):
            replies[int(f.stem)] += 1
        if not line.strip() or line.lstrip().startswith("!["):
            continue
        for s in re.split(r"(?<=[。！？!?；])", plain):
            if len(re.sub(r"\W", "", s)) >= 4:
                sentences.append((f.stem, n, s.strip()))
done = {s for s in sentences if "完成" in s[2] and re.search(STRUCT, s[2])}
other = {s for s in sentences if re.search("结束|走完|完美|终结", s[2]) and re.search(STRUCT, s[2])} - done
print(len(files), "lessons,", len(sentences), "sentences,", sum(len(s[2]) for s in sentences), "characters")
print("完成 with a structure word:", len(done), "| other ending words, no 完成:", len(other))
print("lessons with three or more reply markers:", sum(c >= 3 for c in replies.values()))


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# f1: the eight steps and the ways back
fig, ax = plt.subplots(figsize=(11, 3.7))
ax.set(xlim=(0, 11), ylim=(0.2, 3.75))
ax.axis("off")
names = ("1 Frame", "2 Read", "3 Split", "4 List", "5 Propose", "6 Cut", "7 Try", "8 Seal")
mid = [0.65 + 1.38 * i for i in range(8)]
for i, name in enumerate(names):
    ax.add_patch(FancyBboxPatch((mid[i] - 0.55, 1.55), 1.1, 0.8, boxstyle="round,pad=0,rounding_size=0.1",
                                fc="#f3f4f5" if i < 4 else "#eef4fa", ec=GREY if i < 4 else BLUE, lw=1.5))
    ax.text(mid[i], 1.95, name, ha="center", va="center", fontsize=11.5, weight="bold", color=INK)
    if i:
        ax.annotate("", (mid[i] - 0.57, 1.95), (mid[i] - 0.81, 1.95), arrowprops=dict(arrowstyle="->", lw=1.8, color=INK))


def loop(xa, xb, y0, y1, text, where):
    ax.plot([xa, xa, xb], [y0, y1, y1], color=RED, lw=1.8)
    ax.annotate("", (xb, y0), (xb, y1), arrowprops=dict(arrowstyle="->", lw=1.8, color=RED))
    ax.text(where, y1 + (0.1 if y1 > y0 else -0.1), text, ha="center", va="bottom" if y1 > y0 else "top",
            fontsize=10.5, color=RED)


loop(mid[6], mid[5] + 0.25, 2.4, 2.75, "", 0)
ax.text(mid[6] - 0.55, 2.8, "repair", ha="center", va="bottom", fontsize=10.5, color=RED)
loop(mid[7], mid[5], 2.4, 3.2, "repair, and once the seal is open it is spent", (mid[7] + mid[5]) / 2)
loop(mid[5] - 0.25, mid[4], 2.4, 2.75, "both rejected", (mid[5] + mid[4]) / 2 - 0.3)
loop(mid[6], mid[4] + 0.25, 1.5, 1.05, "a new idea", mid[6] + 0.1)
loop(mid[5] - 0.2, mid[2], 1.5, 0.62, "two senses in one", (mid[5] + mid[2]) / 2 - 0.4)
ax.text(mid[1] + 0.69, 2.55, "before the definition", ha="center", fontsize=11, color=GREY)
save(fig, "f1-procedure.png")

# f2: two senses of completed on one path
prices = [18, 12, 16, 13, 19, 14, 24, 20]
t0 = datetime(2026, 1, 1, tzinfo=timezone.utc)
segs = [Segment(i, "fig", i, i + 1, float(i), float(i + 1), t0 + timedelta(hours=i), t0 + timedelta(hours=i + 1),
                float(a), float(b), float(min(a, b)), float(max(a, b)), 1 if b > a else -1, t0 + timedelta(hours=i + 1))
        for i, (a, b) in enumerate(zip(prices, prices[1:]))]
center = scan_zhongshus(segs).centers[0]
assert (center.low, center.high, center.terminal, center.confirmation) == (13, 16, 5, 6)
fig, ax = plt.subplots(figsize=(9.5, 4))
ax.add_patch(Rectangle((center.left.x, 13), center.right.x - center.left.x, 3, fc="#cfe0f1", ec=BLUE, lw=1.2))
ax.plot(range(8), prices, color=INK, lw=2.2, marker="o", ms=4)
for x, p in enumerate(prices):
    up = p > (prices[x - 1] if x else prices[1])
    ax.text(x + (0.2 if x in (3, 7) else 0), p + (0.6 if up else -1.5), str(p), ha="center", fontsize=11, color=INK,
            bbox=dict(boxstyle="round,pad=0.08", fc="white", ec="none", alpha=0.85), zorder=5)
for x, text, color in ((3, "completed: the center has formed", BLUE), (7, "completed: the movement\nis known to have ended", RED)):
    ax.plot([x, x], [10, 25.6], color=color, lw=1.6, ls=(0, (4, 3)), zorder=0)
    ax.text(x, 26, text, ha="center", va="bottom", fontsize=11.5, weight="bold", color=color)
ax.set(xticks=[], xlim=(-0.3, 8.4), ylim=(9.5, 29), yticks=[12, 16, 20, 24])
ax.set_ylabel("price", fontsize=11)
ax.spines[["top", "right", "bottom"]].set_visible(False)
save(fig, "f2-two-senses.png")
print("figures written, center checks passed")
