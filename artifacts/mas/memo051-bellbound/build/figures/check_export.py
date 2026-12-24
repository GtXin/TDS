"""Measure the exported vector paths without invoking the drawing code."""
import csv
import re
from pathlib import Path
from xml.etree import ElementTree

import pymupdf

work = Path(__file__).resolve().parent
run = work.parents[1]
src = run / "src"
stage = run / "stage" / "memoWX_051_Bellbound"
svg = ElementTree.parse(src / "readings.svg")


def points(name):
    node = svg.find(f".//*[@id='{name}']/{{*}}path")
    return [float(n) for n in re.findall(r"\d+(?:\.\d+)?", node.attrib["d"])]


with (run.parent / "market-workshop" / "finance-charts-apple.csv").open() as raw:
    rows = list(csv.DictReader(raw))[:17]
base = points("line2d_2")[1]
pts_per_million = (base - points("line2d_5")[1]) / 90
bars = [points(f"patch_{i}") for i in range(2, 19)]
volumes = [round((base - bar[5]) / pts_per_million * 1e6) for bar in bars]
assert volumes == [int(r["AAPL.Volume"]) for r in rows]
assert all(bar[1] == base for bar in bars)
assert all(abs(b[0] - a[0] - 12.25) < 1e-10 for a, b in zip(bars, bars[1:]))
a, b, c = [points(f"line2d_{i}")[1] for i in range(6, 9)]
assert a < b < c and abs((c - b) / (b - a) - 63 / 16) < 1e-9
assert points("patch_19")[:2] == points("patch_20")[:2] == [399, b]
print("17 SVG bar heights recover the exact CSV volumes. Both arrows meet at 129.09.")
print("SVG y coordinates in points from top, Monday open, Monday close, Friday close", a, b, c)
heads = re.findall(r"^##+ (\d{3}.*)$", stage.with_suffix(".md").read_text(), re.MULTILINE)
assert len(heads) == 6 and all(h in (src / "route.svg").read_text() for h in heads)
print("Six matching headings in staged Markdown and route.svg.")
with pymupdf.open(run / "build/r01/memoWX_051_Bellbound.pdf") as doc:
    for i, name in enumerate(["route", "readings"]):
        print("Same PNG in current stage", (stage / (name + ".png")).read_bytes() == (src / (name + ".png")).read_bytes())
        info, = [i for i in doc[i].get_image_info() if i["width"] == 2435]
        width = info["bbox"][2] - info["bbox"][0]
        assert 486 < width < 489
        print(name, "PDF page", i + 1, "width in pt", width, "effective DPI", 72 * 2435 / width)
