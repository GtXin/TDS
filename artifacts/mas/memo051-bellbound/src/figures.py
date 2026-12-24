"""Rebuild the two WX051 illustrations in the scoped tech-writing Python.

From TDS, run
  ../obisidianCodex2MD/multi-agent-system/temp/tech-writing/venv/bin/python \
      -B artifacts/mas/memo051-bellbound/src/figures.py
The original Plotly input is shared with the game. The figure brief and the
concept map live in the run directory and build/figures, respectively.
"""

import csv
import hashlib
import json
import os
import re
from datetime import date
from decimal import Decimal
from io import BytesIO
from itertools import combinations
from pathlib import Path
from xml.etree import ElementTree

SRC = Path(__file__).resolve().parent
RUN = SRC.parent
WORK = RUN / "build" / "figures"
WORK.mkdir(parents=True, exist_ok=True)
os.environ["MPLCONFIGDIR"] = str(WORK / "mpl")

import matplotlib as mpl
import numpy as np
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.colors import to_rgb
from matplotlib.figure import Figure
from matplotlib.patches import Polygon, Rectangle
from PIL import Image

PAPER, INK, TEAL, MUTED = "#fcfbf7", "#183441", "#155864", "#456873"
GRID, GUIDE = "#c6d4d4", "#567d82"
GOLD, OCHRE = "#eab74d", "#804e0b"
CORAL, BRICK = "#c9634c", "#90453e"
WIDTH, DPI = 487, 360
mpl.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
        "text.parse_math": False,
        "svg.fonttype": "path",
        "svg.hashsalt": "TDS WX051",
        "lines.solid_capstyle": "round",
        "text.hinting": "none",
    }
)


def contrast(colour):
    def luminance(rgb):
        c = np.array(to_rgb(rgb))
        return float(
            np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
            @ np.array([0.2126, 0.7152, 0.0722])
        )

    return (luminance(PAPER) + 0.05) / (luminance(colour) + 0.05)


class Page:
    """Position artwork in print points, origin at lower left."""

    def __init__(self, height):
        self.h = height
        self.fig = Figure(figsize=(WIDTH / 72, height / 72), facecolor=PAPER, dpi=DPI)
        self.canvas = FigureCanvasAgg(self.fig)
        self.ax = self.fig.add_axes([0, 0, 1, 1], xlim=(0, WIDTH), ylim=(0, height))
        self.ax.set_axis_off()

    def text(self, x, y, s, size=10, colour=INK, bold=False, align="left"):
        return self.ax.text(
            x,
            y,
            s,
            ha=align,
            va="center",
            color=colour,
            fontsize=size,
            fontweight="bold" if bold else "normal",
        )

    def line(self, x1, y1, x2, y2, colour=GUIDE, width=1):
        self.ax.plot([x1, x2], [y1, y2], color=colour, lw=width, zorder=1)

    def arrow(self, x, y, end_x, end_y, colour=GUIDE, width=1, length=4.4):
        # The arrow tip ends at the nominated price even on the short drop.
        v = np.array([end_x - x, end_y - y])
        v = v / np.linalg.norm(v)
        tip = np.array([end_x, end_y])
        base = tip - v * length
        cross = np.array([-v[1], v[0]]) * length * 0.55
        self.line(x, y, *base, colour, width)
        self.ax.add_patch(
            Polygon([tip, base + cross, base - cross], fc=colour, ec="none", zorder=2)
        )

    def export(self, name, alt):
        self.canvas.draw()
        renderer = self.canvas.get_renderer()
        labels = self.ax.texts
        extents = [(t.get_text(), t.get_window_extent(renderer)) for t in labels]
        for s, box in extents:
            assert self.fig.bbox.fully_contains(
                *box.min
            ) and self.fig.bbox.fully_contains(*box.max), s
        for (s, u), (t, v) in combinations(extents, 2):
            assert not u.overlaps(v), (s, t)
        sizes = [t.get_fontsize() for t in labels]
        ratios = [contrast(t.get_color()) for t in labels]
        assert min(sizes) >= 9 and min(ratios) >= 4.5
        dst = SRC / name
        # Build and check the in-memory exports before updating the originals.
        contents = {}
        for suffix in ["png", "svg"]:
            output = BytesIO()
            metadata = {"Description": alt, "Title": "Bellbound"}
            if suffix == "svg":
                metadata["Date"] = None
            self.fig.savefig(output, format=suffix, dpi=DPI, metadata=metadata)
            contents[suffix] = output.getvalue()
        # Spaces before newlines in Matplotlib's path data are redundant.
        contents["svg"] = re.sub(rb" +\n", b"\n", contents["svg"])
        png = Image.open(BytesIO(contents["png"]))
        assert png.size == (WIDTH * 5, self.h * 5), png.size
        svg = ElementTree.fromstring(contents["svg"])
        assert svg.get("viewBox") == f"0 0 {WIDTH} {self.h}"
        assert not any(el.tag.endswith("}image") for el in svg.iter())
        for suffix, data in contents.items():
            path = dst.with_suffix("." + suffix)
            if path.exists():
                # Keep each superseded version within this assignment.
                old = path.read_bytes()
                if old == data:
                    continue
                (
                    WORK / f"{name}-{hashlib.sha256(old).hexdigest()[:12]}.{suffix}"
                ).write_bytes(old)
            path.write_bytes(data)
        return {
            "page_pt": [WIDTH, self.h],
            "pixels": png.size,
            "label_count": len(labels),
            "overlapping_text_bounds": 0,
            "clipped_text_bounds": 0,
            "minimum_text_pt": min(sizes),
            "minimum_text_contrast": round(min(ratios), 2),
            "font": labels[0].get_fontproperties().get_name(),
            "sha256": {
                ext: hashlib.sha256(b).hexdigest() for ext, b in contents.items()
            },
        }


def route():
    headings = re.findall(
        r"^##+ (\d{3}(?:-[ab])? — .*)$", (RUN / "draft.md").read_text(), re.MULTILINE
    )
    assert [s.split()[0] for s in headings] == [
        "000",
        "000-a",
        "001",
        "001-a",
        "001-b",
        "002",
    ]
    p = Page(108)
    t = p.text
    t(8, 61, "How prices set", 11.7, TEAL, True)
    t(8, 47, "the jumps", 11.7, TEAL, True)
    p.line(96, 54, 104, 54)
    p.line(104, 11, 104, 91)
    for i, y in [(0, 91), (2, 54), (5, 11)]:
        p.arrow(104, y, 117, y)
        t(122, y, headings[i], 10.6, TEAL, True)
    for start, end, handoff in [
        (83, 62, "The Apple course"),
        (46, 19, "A route to test"),
    ]:
        p.arrow(131, start, 131, end, TEAL, 1.1)
        t(139, (start + end) / 2, handoff, 9.8, MUTED)
    p.arrow(230, 91, 264, 91)
    p.line(237, 54, 247, 54)
    p.line(247, 35, 247, 65)
    for y in [65, 35]:
        p.arrow(247, y, 264, y)
    p.arrow(230, 11, 264, 11)
    for i, y, point in [
        (1, 97, "Purl’s jump from Friday to Monday"),
        (3, 70, "Missing dates set the gap. Closes set the rise."),
        (4, 41, "The star and the higher coral landing"),
    ]:
        t(271, y, headings[i], 10.5, INK, True)
        t(271, y - 12, point, 10, MUTED)
    t(271, 11, "A way to the bell on every sample course", 10.4, TEAL, True)
    assert not any(re.search(r"[:;=$+]", t.get_text()) for t in p.ax.texts)
    assert all(h in [t.get_text() for t in p.ax.texts] for h in headings)
    alt = "The Apple course leads to two weekend jumps, with a way to the bell on every sample course."
    return p.export("route", alt) | {"headings": headings}


def readings():
    csv_path = RUN.parent / "market-workshop" / "finance-charts-apple.csv"
    file_hash = hashlib.sha256(csv_path.read_bytes()).hexdigest()
    assert (
        file_hash == "24c7604edfd5afe862ddb9f9535e2fd7351f43711bfc442bca52055e15e37bcd"
    )
    with csv_path.open(newline="") as f:
        rows = list(csv.DictReader(f))[:17]
    dates = [date.fromisoformat(r["Date"]) for r in rows]
    assert len(set(dates)) == 17 and dates == sorted(dates)
    shares = np.asarray([int(r["AAPL.Volume"]) for r in rows], dtype=np.int64)
    winner = int(np.argmax(shares))
    runner = int(np.argsort(-shares, kind="stable")[1])
    assert (winner, dates[winner].isoformat(), shares[winner]) == (
        7,
        "2015-02-26",
        91_287_500,
    )
    assert (runner, shares[runner]) == (14, 88_528_500)
    assert [dates[i].isoformat() for i in [3, 4, 8, 9]] == [
        "2015-02-20",
        "2015-02-23",
        "2015-02-27",
        "2015-03-02",
    ]
    for i in [3, 8]:
        assert dates[i].weekday() == 4 and dates[i + 1].weekday() == 0
        assert (dates[i + 1] - dates[i]).days - 1 == 2

    def cents(index, field):
        price = Decimal(rows[index]["AAPL." + field])
        return int((price * 100).to_integral_value())

    friday, opened, monday = cents(8, "Close"), cents(9, "Open"), cents(9, "Close")
    rise, fall = monday - friday, opened - monday
    assert (friday, opened, monday, rise, fall) == (12846, 12925, 12909, 63, 16)
    assert cents(4, "Close") - cents(3, "Close") == 350

    p = Page(184)
    t = p.text
    p.line(243, 8, 243, 176, GRID, 0.75)
    t(7, 172, "Volume in millions of shares", 11.4, TEAL, True)
    t(257, 172, "Price per share in US dollars", 11.4, TEAL, True)

    # A linear bar scale in shares and a constant pitch per trading day.
    centre = 28 + np.arange(17) * 12.25
    baseline = 32
    height = shares / 1_000_000 * 1.14
    for tick in [0, 30, 60, 90]:
        y = baseline + 1.14 * tick
        t(17, y, str(tick), 9.5, MUTED, align="right")
        p.line(21, y, 231, y, GRID if tick else GUIDE, 0.68 if tick else 0.85)
    for i, (x, h) in enumerate(zip(centre, height)):
        selected = i == winner
        bar = Rectangle(
            (x - 4.2, baseline),
            8.4,
            h,
            facecolor=GOLD if selected else TEAL,
            edgecolor=OCHRE if selected else "none",
            lw=0.6,
            zorder=2,
        )
        p.ax.add_patch(bar)
        assert np.isclose(bar.get_height() * 1e6 / 1.14, shares[i], rtol=1e-12)
        day = i + 1
        if day in [1, 4, 8, 12, 15, 17]:
            t(x, 21, str(day), 9.8, OCHRE if selected else MUTED, selected, "center")
    t(126, 8.5, "Trading day", 9.8, INK, align="center")
    tip = baseline + height[winner] + 12
    p.ax.plot(
        centre[winner],
        tip,
        marker="*",
        ms=16,
        mec=OCHRE,
        mfc=GOLD,
        mew=0.85,
        linestyle="none",
        zorder=3,
    )
    t(
        centre[winner] + 10,
        tip,
        f"26 Feb · {shares[winner] / 1e6:.1f} million",
        9.8,
        OCHRE,
        True,
    )

    # One chart point per cent times a fixed magnification. Both arrows meet
    # the same close. The ruler is magnified relative to the game frame.
    def price_y(cents):
        return baseline + 1.49 * (cents - friday)

    start, opening, finish = map(price_y, [friday, opened, monday])
    assert np.isclose((finish - start) / (opening - finish), rise / fall)
    for label, value in [
        ("Mon 2 Mar open", opened),
        ("Mon 2 Mar close", monday),
        ("Fri 27 Feb close", friday),
    ]:
        y = price_y(value)
        landing = value == monday
        ink = BRICK if landing else INK
        t(257, y, label, 10, ink, landing)
        t(378, y, f"${value / 100:.2f}", 10.5, ink, True, "right")
        p.line(384, y, 414, y, CORAL if landing else GUIDE, 3.2 if landing else 1.1)
    p.arrow(399, start, 399, finish, TEAL, 1.8, 7)
    p.arrow(399, opening, 399, finish, BRICK, 1.8, 7)
    for y, kind, change, ink in [
        ((start + finish) / 2, "Height", f"Up ${rise / 100:.2f}", TEAL),
        ((opening + finish) / 2, "Colour", f"Down ${fall / 100:.2f}", BRICK),
    ]:
        t(423, y + 5.9, kind, 9.8, MUTED)
        t(423, y - 5.9, change, 10.2, ink, True)
    alt = (
        "The 26 February star marks 91.3 million shares. The March 2 close of $129.09 "
        "is $0.63 above the Friday close and $0.16 below its own open."
    )
    return p.export("readings", alt) | {
        "source_sha256": file_hash,
        "trading_dates": [d.isoformat() for d in dates],
        "shares": shares.tolist(),
        "volume_pt_per_million": 1.14,
        "trading_day_step_pt": 12.25,
        "maximum_day": winner + 1,
        "second_day": runner + 1,
        "cent_price": [friday, monday, opened],
        "price_y_pt": [start, finish, opening],
        "price_pt_per_cent": 1.49,
        "rise_cents": rise,
        "fall_cents": fall,
    }


if __name__ == "__main__":
    checks = {"route": route(), "readings": readings()}
    (WORK / "checks.json").write_text(
        json.dumps(checks, indent=2, ensure_ascii=False) + "\n"
    )
    print(json.dumps(checks, indent=2, ensure_ascii=False))
