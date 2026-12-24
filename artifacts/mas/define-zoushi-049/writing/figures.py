"""Rebuild the WX049 teaching figures from the retained run, never from screenshots.

From TDS, use the tech-writing environment or Python 3.11 with Matplotlib, NumPy
and Pillow.  Set WX049_REGULAR and WX049_BOLD to other CJK font files as needed.

    ../obisidianCodex2MD/multi-agent-system/temp/tech-writing/venv/bin/python \
        -B artifacts/mas/define-zoushi-049/writing/figures.py

The five PNGs are the memo assets. The optional --proof switch adds an A4 vector
proof in writing/qa, one figure per page, at its intended 160 mm print width.
Plot coordinates increase linearly in endpoint number and price. The section
tree and the grouping brackets encode order only. No market clock is implied.
"""

from __future__ import annotations

import csv
import json
import os
import sys
import tempfile
import warnings
from itertools import pairwise
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
OUT = HERE / "images"
CACHE = tempfile.TemporaryDirectory(dir=HERE, prefix=".figure-cache-")
os.environ["MPLCONFIGDIR"] = CACHE.name

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Polygon, Rectangle
from PIL import Image

warnings.filterwarnings("error", message="Glyph .* missing from font.*")
mpl.rcParams.update({"pdf.fonttype": 42, "lines.solid_capstyle": "round"})
FONTS = Path.home() / "Library" / "Fonts"
REGULAR = os.getenv("WX049_REGULAR", str(FONTS / "msyh.ttc"))
BOLD = os.getenv("WX049_BOLD", str(FONTS / "msyhbd.ttc"))
W, DPI = 160, 381  # millimetres, 15 px/mm
INK, MUTED, GRID = "#15394B", "#476674", "#D6E2E5"
SEA, SOFT = "#056A69", "#C6E8E2"
WARM, TINT = "#A74319", "#FFE4CE"
NUM, NOTE, BODY = 8.5, 9, 9.6


def source(name):
    return json.loads((RUN / "trials" / (name + ".json")).read_text())


BASE, BOUNDS, PARTS = map(source, ("baseline", "bound", "partitions"))
with (RUN / "cases.csv").open() as data:
    CASES = {row["id"]: row for row in csv.DictReader(data)}
P, OPEN, RISE, EXT = [json.loads(CASES[key]["prices"]) for key in ("turn", "open", "rise", "extended")]
Z = BASE["example"]["centers"]
REAL = BASE["weak/strong"]
BARS = np.array([c["outer"] for c in REAL["centers"][5:9]])
SPLITS = PARTS["paths"]["example"]["before_terminal"]["shortest"]


def core(values):
    """Intersection of the endpoint intervals. Reversed bounds mean empty."""
    a, b = np.array(values[:-1]), np.array(values[1:])
    return [int(max(np.minimum(a, b))), int(min(np.maximum(a, b)))]


def checks():
    assert P == [0, 4, 2, 10, 7, 9, 1, 4, 2, 10, 7]
    assert OPEN == P[:7] and RISE == OPEN + [4] and EXT == OPEN + [8, 2, 3]
    assert Z == json.loads(CASES["turn"]["centers"])
    for i, z in enumerate(Z):
        s, e, q = z["s"], z["e"], z["q"]
        assert (s, e, q) == (3 * i, 3 * i + 2, 3 * i + 3)
        assert core(P[s : s + 4]) == z["core"]
        assert [min(P[s : e + 1]), max(P[s : e + 1])] == z["outer"]
        assert min(P[q : q + 2]) > z["core"][1] or max(P[q : q + 2]) < z["core"][0]
    assert Z[0]["outer"][1] < Z[1]["outer"][0] > Z[2]["outer"][1]
    assert SPLITS == [[[0, 0, "P"], [1, 2, "D"]], [[0, 1, "U"], [2, 2, "P"]]]
    assert BASE["example_history"][5] == json.loads(CASES["open"]["centers"])
    assert BASE["example_history"][6] == json.loads(CASES["rise"]["centers"])
    assert BASE["example_history"][5][1]["outer"] == [1, 10]
    assert Z[1]["outer"] == [7, 10] and max(RISE[-2:]) < Z[1]["core"][0]
    ext = json.loads(CASES["extended"]["centers"])[1]
    assert ext == {"s":3, "e":7, "q":8, "core":[7, 9], "outer":[1, 10]}
    assert 7 < EXT[7] < 9 and max(EXT[8:]) < 7
    assert [min(EXT[3:8]), max(EXT[3:8])] == ext["outer"]
    for end in (9, 11):
        p = BOUNDS[str(end)]["prices"]
        assert p == P[:5] + [12, end] and core(p[3:6]) == [7, 10]
        assert core(p[3:]) == [end, 10]
        assert ([3, "cross"] in BOUNDS[str(end)]["cut4"]) == (end == 9)
    assert BARS.tolist() == [[3027, 3190], [2852, 2976], [2988, 3107], [2712, 2827]]
    raw = json.loads((RUN.parent / "define-zhongshu-043/inputs/real.json").read_text())
    for z in REAL["centers"][5:9]:
        rows = np.array(raw["weak/strong"][z["s"] : z["e"]])
        assert [min(rows[:, 2]), max(rows[:, 3])] == z["outer"]
    assert REAL["relations"]["before_terminal"][5:8] == ["down", "up", "down"]
    assert REAL["groups"][4:6] == [["down", [5, 6], True], ["down", [7, 8], True]]
    assert BARS[2, 0] - BARS[1, 1] == 12


class Canvas:
    """One axis, in physical millimetres from the upper left of the figure."""

    def __init__(self, height, proof):
        self.h = height
        self.fig = plt.figure(figsize=(W / 25.4, height / 25.4), dpi=DPI)
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set(xlim=(0, W), ylim=(height, 0))
        self.ax.set_axis_off()
        self.labels = []
        self.samples = []
        self.proof = proof

    def text(self, x, y, s, size=NOTE, c=INK, bold=False, align="center"):
        fp = FontProperties(fname=BOLD if bold else REGULAR, size=size)
        t = self.ax.text(x, y, str(s), fontproperties=fp, va="center", ha=align, color=c, zorder=8)
        self.labels.append(t)

    def line(self, x1, y1, x2, y2, c=INK, lw=0.85, dash=False, z=2):
        self.ax.plot([x1, x2], [y1, y2], lw=lw, color=c, zorder=z,
                     ls=(0, (3.2, 2.6)) if dash else "-")

    def box(self, x1, y1, x2, y2, c, z=0):
        self.ax.add_patch(Rectangle((x1, y1), x2-x1, y2-y1, fc=c, ec="none", zorder=z))

    def dot(self, x, y, c=INK, size=4.4, shape="o"):
        self.samples.append((x, y, c))
        self.ax.plot(x, y, marker=shape, ms=size, mfc=c, mec="white", mew=.6, zorder=6, ls="")

    def arrow(self, x1, x2, y, c=SEA):
        self.line(x1, y, x2-1.5, y, c, .8)
        self.ax.add_patch(Polygon([(x2, y), (x2-2.2, y-.92), (x2-2.2, y+.92)], fc=c, ec="none"))

    def bracket(self, x1, x2, y, s, color=SEA):
        self.line(x1, y-1.3, x1, y, color, 1.05)
        self.line(x1, y, x2, y, color, 1.05)
        self.line(x2, y-1.3, x2, y, color, 1.05)
        self.text((x1+x2)/2, y+3.1, s, BODY, color, True)

    def finish(self, name):
        self.fig.canvas.draw()
        renderer = self.fig.canvas.get_renderer()
        boxes = [(t.get_text(), t.get_window_extent(renderer)) for t in self.labels]
        for i, (s, b) in enumerate(boxes):
            assert self.fig.bbox.contains(b.x0, b.y0) and self.fig.bbox.contains(b.x1, b.y1), (name, s)
            for other, ob in boxes[:i]:
                assert not b.overlaps(ob), (name, s, other)
        filename = OUT / f"{name}.png"
        self.fig.savefig(filename, facecolor="white", dpi=DPI, metadata={"Title": "WX049 / " + name})
        with Image.open(filename) as im:
            assert abs(im.width - 15 * W) <= 1 and abs(im.height - 15*self.h) <= 1
            assert abs(im.info["dpi"][0] - DPI) < .1
            # Check actual output, including endpoint positions to the nearest pixel.
            pixels = np.asarray(im)
            for xx, yy, color in self.samples:
                ix, iy = round(xx*15), round(yy*15)
                expected = [round(c*255) for c in mpl.colors.to_rgb(color)]
                assert pixels[iy, ix, :3].tolist() == expected, (name, xx, yy)
            print(f"{name:8} {im.width} x {im.height}, {len(boxes)} labels, {W} x {self.h} mm")
        if self.proof:
            self.fig.set_size_inches(210/25.4, 297/25.4)
            self.ax.set_position([25/210, (297-self.h)/594, W/210, self.h/297])
            self.proof.savefig(self.fig)
        plt.close(self.fig)


def xy(x0, x1, n, y0, y1, maxprice):
    return (lambda i: x0 + (x1-x0)*i/n, lambda v: y0 - v*(y0-y1)/maxprice)


def grid(a, x, y, count, ticks, highlights=(), x_label=True):
    for v in ticks:
        a.line(x(0), y(v), x(count), y(v), GRID if v else MUTED, .48 if v else .7, z=0)
        a.text(x(0)-2.6, y(v), v, NUM, MUTED, align="right")
    a.line(x(0), y(max(ticks)), x(0), y(0), MUTED, .68)
    for i in range(count+1):
        flag = i in highlights
        c = WARM if flag else MUTED
        a.line(x(i), y(0), x(i), y(0)+1.0, c, .7)
        a.text(x(i), y(0)+3.7, i, NOTE, c, flag)
    if x_label:
        a.text(x(0)-3.0, y(0)+3.7, "端点序号", NUM, MUTED, align="right")


def trace(a, x, y, path, start=0, c=INK, dash=False):
    for i, (lo, hi) in enumerate(pairwise(path), start):
        a.line(x(i), y(lo), x(i+1), y(hi), c, 1.8, dash, z=4)
    for i, v in enumerate(path, start):
        if i != start or start == 0:
            a.dot(x(i), y(v), c, 5 if dash else 4.9, "D" if dash else "o")


def band(a, x, y, left, right, lo, hi, color=SOFT, edge=SEA):
    a.box(x(left), y(hi), x(right), y(lo), color, z=1)
    for v in (lo, hi):
        a.line(x(left), y(v), x(right), y(v), edge, .72)


def route(proof):
    a = Canvas(39, proof)
    a.text(19, 19.5, "走势怎样分段", 12, INK, True)
    a.line(35, 19.5, 43, 19.5, SEA, 1.1)
    a.line(43, 4.5, 43, 34.5, SEA, .8)
    sections = [("给定一段", "数中枢"), ("类型", "比外围"), ("分界", "查跨界"),
                ("检验", "数分法"), ("待决", "定口径")]
    for i, (label, action) in enumerate(sections):
        y = 4.5 + i*7.5
        a.arrow(43, 54, y)
        a.text(62, y, f"{i+1:03d}", 10, MUTED)
        a.text(74, y, label, 10.8, INK, True, "left")
        a.arrow(96, 124, y)
        a.text(132, y, action, 10.8, WARM if i == 4 else SEA, True, "left")
    a.finish("route")


def chain(proof):
    a = Canvas(86, proof)
    x, y = xy(19, 153, 10, 55, 14, 10)
    a.box(x(9), y(10)-1.4, x(10)+.5, y(0), "#F1F5F6")
    grid(a, x, y, 10, (0, 1, 2, 4, 7, 9, 10), (3, 6))
    a.text(1.2, 5.4, "构造价", NOTE, MUTED, align="left")
    for i, z in enumerate(Z):
        s, q = z["s"], z["q"]
        lo, hi = z["core"]
        band(a, x, y, s, q, lo, hi)
        a.text(x((s+q)/2), 5, f"{'ABC'[i]} 核心 [{lo}, {hi}]", 10, SEA, True)
    for k, label in ((3, "外围上移"), (6, "外围下移")):
        a.arrow(x(k)-6.2, x(k)+6.2, 8)
        a.text(x(k), 4, label, NOTE, MUTED)
    a.text(x(9.25), 5, "右界 r = 9", NOTE, MUTED, True)
    a.line(x(9), 9.2, x(9), y(0), MUTED, .85, True)
    trace(a, x, y, P)
    for i in (3, 6, 9):
        a.text(x(i+.5), y(6.08), f"X{i} 确认", NUM, MUTED, True)
        a.text(x(i+.5), y(5.13), f"X{i-1} 离开", NUM, MUTED)
    for rank, grouping in enumerate(reversed(SPLITS)):
        h = 65.2 + 12.1*rank
        split = 3 * grouping[1][0]
        a.text(1.2, h+2, ("分法一", "分法二")[rank], NOTE, MUTED, align="left")
        a.text(x(9.55), h+2, f"分界 {split}", NOTE, WARM, True)
        for left, right, kind in grouping:
            label = "ABC"[left:right+1] + "   " + {"P":"盘整", "U":"上涨", "D":"下跌"}[kind]
            a.bracket(x(3*left)+.7, x(3*(right+1))-.7, h, label)
        a.line(x(split), h-2.1, x(split), h+5.0, WARM, 1.25)
        a.samples.append((x(split), h, WARM))
    a.finish("chain")


def branch_columns():
    """Read the observed WX023 ranges, checking the A-rule and boundary separately."""
    trial = source("data")["cases"]
    labels = {"?": "待定", "up": "与上涨相容", "out": "不合三类"}
    for name, path in (("open", OPEN), ("rise", RISE), ("extended", EXT)):
        a, b = json.loads(CASES[name]["centers"])
        assert a["outer"] == [0, 4] and b["s"] == 3
        e, q = b["e"], b["q"]
        # X5 can still be the departure at this prefix. X3 and X4 cannot.
        if e is None:
            assert path[5] == b["core"][1] and path[6] < b["core"][0]
            keep = path[b["s"]:6]
            mandatory = [min(keep), max(keep)]
            assert mandatory == [7, 10] and b["outer"] == [1, 10]
            top, status, boundary = "读至 X5", "暂列", "待 X6"
        else:
            assert q == e + 1 == len(path) - 2
            keep = path[b["s"]:e+1]
            mandatory = [min(keep), max(keep)]
            assert mandatory == b["outer"]
            top, status = f"X{q} 确认 X{e} 离开", "已定"
            boundary = "切开" if b["s"] < 6 <= e else "未切开"
        verdict = trial[name][0]
        assert trial[name][:3] == [verdict] * 3
        assert verdict == ("?" if e is None else "up" if a["outer"][1] < mandatory[0] else "out")
        yield (top, f"{status} {b['outer']}", str(mandatory), labels[verdict], boundary)


def branches(proof):
    a = Canvas(94, proof)
    x, y = xy(19, 153, 9, 53, 11.5, 10)
    grid(a, x, y, 9, (0, 1, 2, 3, 4, 7, 8, 9, 10), (6,))
    a.text(1.2, 4.2, "构造价", NOTE, MUTED, align="left")
    a.box(25, 2.8, 32.5, 5.6, SOFT)
    a.text(35, 4.2, "B 核心 [7, 9]", NOTE, SEA, True, "left")
    a.line(69, 4.2, 79, 4.2, SEA, 1.8)
    a.dot(74, 4.2, SEA)
    a.text(81.5, 4.2, "X6 回到 4", NOTE, SEA, True, "left")
    a.line(108, 4.2, 118, 4.2, WARM, 1.8, True)
    a.dot(113, 4.2, WARM, shape="D")
    a.text(120.5, 4.2, "X6 到 8，再到 2、3", NOTE, WARM, True, "left")
    band(a, x, y, 3, 6, 7, 9)
    for v in (7, 9):
        a.line(x(6), y(v), x(7.4), y(v), SEA, .72, True)
    a.line(x(6), y(10), x(6), y(0), MUTED, .95, True)
    a.text(x(6)+2, y(10.48), "右界 r = 6", NOTE, INK, True, "left")
    trace(a, x, y, OPEN)
    trace(a, x, y, RISE[6:], 6, SEA)
    trace(a, x, y, EXT[6:], 6, WARM, True)
    a.dot(x(6), y(1), INK, 5.4)
    a.text(x(5.09), y(4.9), "X5", NOTE, INK, True)
    a.text(x(7.21), y(8.44), "8", NOTE, WARM, True, "left")
    a.text(x(7.18), y(4.55), "4", NOTE, SEA, True, "left")
    a.text(x(8.54), y(4.67), "X8 确认", NOTE, WARM, True)
    # Separate the provisional display, guaranteed range, fixed centers and fixed cut.
    for h in (61, 67.6, 80.2):
        a.line(1.3, h, 158.7, h, GRID, .75)
    heights = (64.4, 70.9, 77.0, 83.5, 89.8)
    headings = ("已读线段", "023 的 B 外围", "甲案必含范围", "固定 AB 的类型", "点 6 是否切开 B")
    for h, s in zip(heights, headings, strict=True):
        a.text(1.2, h, s, NOTE, MUTED, align="left")
    for xx, c, column in zip((48, 91, 136), (INK, SEA, WARM), branch_columns(), strict=True):
        for i, (h, value) in enumerate(zip(heights, column, strict=True)):
            strong = i in (0, 3, 4)
            a.text(xx, h, value, NOTE, c if strong else INK, strong)
    a.finish("return")


def cut(proof):
    a = Canvas(74, proof)
    a.text(1.2, 3.8, "构造价", NOTE, MUTED, align="left")
    a.box(27, 2.4, 34.5, 5.2, SOFT)
    a.text(37, 3.8, "X3 与 X4 的共同价格 [7, 10]", NOTE, SEA, True, "left")
    a.line(104, 1.4, 104, 6.2, MUTED, 1, True)
    a.text(107.5, 3.8, "固定右界 r = 4", NOTE, MUTED, True, "left")
    a.line(80, 10.5, 80, 57.3, GRID, .7)
    a.line(80, 64.4, 80, 71, GRID, .7)
    for j, end in enumerate((9, 11)):
        path = BOUNDS[str(end)]["prices"]
        base = 11+81*j
        x, y = xy(base, base+60, 6, 57, 11.5, 12)
        grid(a, x, y, 6, (0, 2, 4, 7, 9, 10, 11, 12), (4,), False)
        band(a, x, y, 3, 5, 7, 10)
        a.line(x(4), y(12), x(4), y(0), MUTED, .95, True)
        c = WARM if j else SEA
        a.line(x(5), y(10), x(6)+3.5, y(10), SEA, .75, True)
        a.box(x(5), y(max(10, end)), x(6), y(min(10, end)), TINT if j else SOFT)
        a.line(x(5), y(end), x(6)+3.5, y(end), c, .7, True)
        a.line(x(6)+3, y(end), x(6)+3, y(10), c, 1.1)
        trace(a, x, y, path[:6])
        trace(a, x, y, path[5:], 5, c)
        a.text(x(1.2), y(10.51), f"X5 回到 {end}", BODY, c, True)
        a.text(x(1.2), y(8.15), "不跨界" if j else "跨界", 10.8, c, True)
        a.text(x(3.5), y(5.65), "X3", NUM, MUTED)
        a.text(x(4.5), y(5.65), "X4", NUM, MUTED)
        a.text(x(5.5), y(5.65), "X5", NUM, c, True)
        a.text(x(3), 68.8, "最低价 11 高于上界 10" if j else "三段共同覆盖 [9, 10]", BODY, c, True)
    a.text(80, 60.7, "端点序号", NUM, MUTED)
    a.finish("cut")


def falls(proof):
    a = Canvas(86, proof)
    x = lambda i: 40 + 33*(i-5)
    y = lambda v: 55 - 46*(v-2670)/560
    a.text(1.3, 3.7, "样本原价（纵轴截断）", NOTE, MUTED, align="left")
    a.text(158.7, 3.7, "弱笔、强线段　中枢外围", NOTE, MUTED, True, "right")
    for v in range(2700, 3201, 100):
        a.line(19, y(v), 156, y(v), GRID, .52)
        a.text(16.2, y(v), v, NUM, MUTED, align="right")
    a.line(19, y(3230), 19, y(2670), MUTED, .7)
    a.line(19, y(2670), 156, y(2670), MUTED, .7)
    for h in (53, 54.1):
        a.line(17.65, h+.52, 20.35, h-.52, MUTED, .8)
    a.text(1.25, 59, "中枢序号", NUM, MUTED, align="left")
    low, high = BARS[1, 1], BARS[2, 0]
    a.box(x(6), y(high), x(7), y(low), TINT, z=1)
    mid = x(6.5)
    a.line(x(6), y(low), mid+.9, y(low), WARM, .75)
    a.line(x(7), y(high), mid-.9, y(high), WARM, .75)
    a.line(mid, y(low), mid, y(high), WARM, 1.05)
    a.line(mid, y(low)+1.6, mid, y(low)+5.4, WARM, .7)
    a.text(mid, y(low)+8.5, "上移 12 点", BODY, WARM, True)
    for i, (lo, hi) in enumerate(BARS, 5):
        a.line(x(i), y(lo), x(i), y(hi), SEA, 3.2)
        a.samples.extend([(x(i), y(v), SEA) for v in (lo, hi)])
        for v in (lo, hi):
            a.line(x(i)-2.3, y(v), x(i)+2.3, y(v), SEA, 1.45)
            left = i in (6, 8)
            c = WARM if v in (low, high) else INK
            a.box(x(i)-13 if left else x(i)+3, y(v)-1.7,
                  x(i)-3 if left else x(i)+13, y(v)+1.7, "white", z=3)
            a.text(x(i)+(-4 if left else 4), y(v), int(v), NOTE, c, True,
                   "right" if left else "left")
        a.text(x(i), 59, i, BODY, INK, True)
    for k, groups in enumerate([[(5, 6), (7, 8)], [(5, 6), (7, 7), (8, 8)]]):
        h = 64.8 + 11.5*k
        a.text(1.25, h+2, ("WX023", "WX044")[k], NOTE, MUTED, True, "left")
        for u, v in groups:
            a.bracket(x(u)-15, x(v)+15, h, "下跌" if u != v else "盘整", SEA if u != v else WARM)
    a.finish("falls")


def render(proof=None):
    checks()
    OUT.mkdir(exist_ok=True)
    for draw in route, chain, branches, cut, falls:
        draw(proof)


if __name__ == "__main__":
    if "--proof" in sys.argv:
        (HERE / "qa").mkdir(exist_ok=True)
        with PdfPages(HERE / "qa" / "figures.pdf", metadata={"CreationDate": None}) as pdf:
            render(pdf)
    else:
        render()
