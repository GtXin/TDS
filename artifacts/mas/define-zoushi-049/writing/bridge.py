"""Draw WX049's 14-segment example T, using the existing memo's print settings.

Run from TDS with the tech-writing Python environment and -B. Only bridge.png
is rendered. Pass --preview to also save the 96 dpi reading-size preview.
"""

from __future__ import annotations

import sys
from itertools import pairwise

import figures as f
from PIL import Image

T = f.source("followup/examples")["T"]
P, Z = T["prices"], T["centers"]
N = len(P) - 1
CONFIRM = (4, 9)
ENDPOINTS = (4, 5, 9, 10)


def interval(prices):
    return [min(prices), max(prices)]


def check_t():
    """Recompute earliest viable triples, departures and both envelope choices."""
    assert P == [4, 0, 3, 1, 10, 7, 14, 12, 13, 5, 6, 5, 6, 3, 4]
    assert all((b - a) * (c - b) < 0 for a, b, c in zip(P, P[1:], P[2:]))
    assert [(z["s"], z["e"], z["q"], z["core"]) for z in Z] == [
        (0, 3, 4, [1, 3]),
        (5, 8, 9, [12, 13]),
        (9, 12, 13, [5, 6]),
    ]
    start = 0
    full = []
    for z in Z:
        s, e, q = z["s"], z["e"], z["q"]
        for i in range(start, s + 1):
            lo, hi = f.core(P[i : i + 4])
            assert (lo <= hi) == (i == s)
        assert [lo, hi] == z["core"]
        for i in range(s + 2, e + 1):
            low, high = interval(P[i : i + 2])
            contact = low <= hi and high >= lo
            outside = min(P[i + 1 : i + 3]) > hi or max(P[i + 1 : i + 3]) < lo
            assert (contact and outside) == (i == e)
        assert q == e + 1
        assert interval(P[s:q]) == z["project_outer"]
        full.append(interval(P[s : q + 1]))
        start = q
    assert f.core(P[4:8]) == [12, 10]  # empty, since 12 > 10
    assert f.core(P[9:13]) == [5, 6]
    assert full == [[0, 10], [5, 14], [3, 6]]
    assert [[max(a[0], b[0]), min(a[1], b[1])] for a, b in pairwise(full)] == [
        [5, 10],
        [5, 6],
    ]
    print(
        "T: three first triples, three departures and inclusive envelopes verified",
        full,
    )


def check_clearance(canvas):
    """Leave clearance around the path, markers, leaders and core strips."""
    canvas.fig.canvas.draw()
    renderer = canvas.fig.canvas.get_renderer()
    for text in canvas.labels:
        label = text.get_window_extent(renderer).padded(3)
        for line in canvas.ax.lines:
            if line.get_zorder() < 3:
                continue
            if line.get_marker() != "None":
                hit = label.overlaps(line.get_window_extent(renderer))
            else:
                border = line.get_linewidth() * f.DPI / 144
                path = line.get_path().transformed(line.get_transform())
                hit = path.intersects_bbox(label.padded(border), filled=False)
            assert not hit, (text.get_text(), line.get_xydata())
        for rect in canvas.ax.patches:
            if rect.get_zorder() == 1:
                assert not label.overlaps(rect.get_window_extent())


def draw():
    a = f.Canvas(74, None)
    x, y = f.xy(19, 154, N, 66, 11.4, 14)
    f.grid(a, x, y, N, (0, 1, 3, 4, 5, 6, 7, 10, 12, 13, 14), ENDPOINTS)
    a.text(1.2, 4.1, "构造价", f.NOTE, f.MUTED, align="left")
    for name, z in zip("ABC", Z, strict=True):
        s, q = z["s"], z["q"]
        lo, hi = z["core"]
        f.band(a, x, y, s, q, lo, hi)
        a.text(x((s + q) / 2), 4.1, f"{name} 核心 [{lo}, {hi}]", 10, f.SEA, True)
        # Probe an unoccluded vertical slice of each strip.
        for v, c in [(lo, f.SEA), ((lo + hi) / 2, f.SOFT), (hi, f.SEA)]:
            a.samples.append((x(s + 1.25), y(v), c))
    for i, (v, w) in enumerate(pairwise(P)):
        emph = i in CONFIRM
        color = f.WARM if emph else f.INK
        a.line(x(i), y(v), x(i + 1), y(w), color, 2.45 if emph else 1.8, z=5)
        a.samples.append((x(i + 0.5), y((v + w) / 2), color))
    for i, v in enumerate(P):
        flag = i in ENDPOINTS
        a.dot(
            x(i),
            y(v),
            f.WARM if flag else f.INK,
            5.4 if flag else 4.9,
            "D" if flag else "o",
        )

    for i, dx, dy in [(4, -0.48, -0.22), (5, 0, -0.94), (9, 0, -0.95), (10, 0, 0.94)]:
        a.text(x(i + dx), y(P[i] + dy), P[i], 9.5, f.WARM, True)
        a.labels[-1].set_bbox(
            {"boxstyle": "square,pad=0.03", "fc": "white", "ec": "none"}
        )

    for center, edge, i, name, cause, result in [
        (2, 3.9, 4, "A", "X4 至 X6 没有共同价", "跳过 X4，B 从 X5 起"),
        (11.7, 9.8, 9, "B", "X9 至 X11 有共同价", "C 就从 X9 起"),
    ]:
        mid = i + 0.5
        a.box(x(center - 1.87), y(13.95), x(center + 1.87), y(10.10), "white", z=2)
        a.text(x(center), y(13.42), f"X{i} 确认 {name} 离开", 10, f.WARM, True)
        a.text(x(center), y(12.15), cause, f.NOTE)
        a.text(x(center), y(10.89), result, f.NOTE, f.INK, True)
        a.line(x(edge), y(12.15), x(mid), y(12.15), f.WARM, 0.8, z=3)
        a.line(x(mid), y(12.15), x(mid), y((P[i] + P[i + 1]) / 2), f.WARM, 0.8, z=3)

    check_clearance(a)
    a.finish("bridge")
    if "--preview" in sys.argv:
        with Image.open(f.OUT / "bridge.png") as src:
            size = tuple(round(k * 96 / f.DPI) for k in src.size)
            preview = src.resize(size, Image.Resampling.LANCZOS)
            preview.save(f.HERE / "qa" / "bridge-preview.png", dpi=(96, 96))


if __name__ == "__main__":
    check_t()
    draw()
