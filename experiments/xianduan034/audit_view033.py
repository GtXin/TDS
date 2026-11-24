"""Audit the two saved033-style atlases against frozen memo034 geometry."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path
from typing import Any

import plotly.graph_objects as go
from audit import html_data
from charts import tail_records
from compare import ROOT, read
from PIL import Image, ImageDraw
from view033 import MODES, OUT, check, digest, unmatched


def same(actual: dict[str, Any], expected: dict[str, Any]) -> None:
    """Check persisted coordinates, IDs, source values and line state styles."""
    for key in (
        "x",
        "y",
        "open",
        "high",
        "low",
        "close",
        "customdata",
        "meta",
        "line",
        "marker",
        "fillcolor",
    ):
        assert actual.get(key) == expected.get(key), key


def layout(path: Path) -> dict[str, Any]:
    """Read the actual saved Plotly axis configuration."""
    text = path.read_text()
    match = re.search(r'Plotly\.newPlot\(\s*"[^"\n]+",\s*', text)
    assert match
    decoder = json.JSONDecoder()
    _, end = decoder.raw_decode(text[match.end() :])
    rest = text[match.end() + end :].lstrip()
    assert rest.startswith(",")
    result, _ = decoder.raw_decode(rest[1:].lstrip())
    assert isinstance(result, dict)
    return result


def main() -> None:
    """Verify actual HTML payloads, source caches, files and complete coverage."""
    manifest = json.loads((OUT / "manifest.json").read_text())
    with (ROOT / "roundtrip/raw.csv").open() as stream:
        raw = list(csv.DictReader(stream))
    for r in raw:
        for field in ("open", "high", "low", "close", "volume"):
            r[field] = float(r[field])
    upstream, kwx = read("upstream.json.gz"), read("kwx-normalized.json.gz")
    own = {}
    for bm, xm in MODES:
        key = f"bi-{bm}_xd-{xm}"
        pens, result = read(f"bi-{bm}.json.gz")["records"], read(f"{key}.json.gz")
        own[key] = {
            "mk": upstream["mk"],
            "fx": upstream["fx"],
            "bi": pens,
            "xd": result["records"],
            "tail": tail_records(pens, result),
        }
    foreign_cache: dict[str, Any] = {}
    covered: dict[str, set[int]] = {key: set() for key in own}
    largest = (0, "")
    for i, row in enumerate(manifest):
        a, b, key = row["start"], row["stop"], row["mode"]
        native = json.loads((OUT / "figures" / row["figure"]).read_text())
        check(go.Figure(native), own[key], raw, a, b)
        if row["kwx_figure"] not in foreign_cache:
            foreign_cache[row["kwx_figure"]] = json.loads(
                (OUT / "figures" / row["kwx_figure"]).read_text()
            )
            check(go.Figure(foreign_cache[row["kwx_figure"]]), kwx, raw, a, b)
        foreign = foreign_cache[row["kwx_figure"]]
        traces = html_data(OUT / (row["native"] + ".html"))
        assert len(traces) == len(native["data"])
        for actual, expected in zip(traces, native["data"], strict=True):
            same(actual, expected)
        paired = html_data(OUT / (row["comparison"] + ".html"))
        axes = layout(OUT / (row["comparison"] + ".html"))
        assert axes["xaxis"]["range"] == axes["xaxis2"]["range"] == [-0.5, b - a - 0.5]
        assert (
            axes["yaxis"]["range"]
            == axes["yaxis2"]["range"]
            == native["layout"]["yaxis"]["range"]
        )
        expected = native["data"] + [None] + foreign["data"] + [None]
        assert len(paired) == len(expected)
        for actual, original in zip(paired, expected, strict=True):
            if original is not None:
                same(actual, original)
        first_marker, second_marker = paired[len(native["data"])], paired[-1]
        for marker, records in (
            (first_marker, unmatched(own[key]["xd"], kwx["xd"], a, b)),
            (second_marker, unmatched(kwx["xd"], own[key]["xd"], a, b)),
        ):
            points = [
                (r["id"], r[f"{side}_raw"], r[f"{side}_price"])
                for r in records
                for side in ("start", "end")
                if a <= r[f"{side}_raw"] < b
            ]
            assert marker["x"] == [p[1] - a for p in points] and marker["y"] == [
                p[2] for p in points
            ]
        for kind, height in (("native", 760), ("comparison", 1200)):
            path = OUT / (row[kind] + ".png")
            with Image.open(path) as image:
                assert image.size == (1700, height)
                image.verify()
        if row["window"] != "overview":
            covered[key].update(range(a, b))
        if i % 100 == 0:
            print("audit", i, flush=True)
    assert all(points == set(range(len(raw))) for points in covered.values())
    for path in OUT.rglob("*"):
        if path.is_file():
            largest = max(largest, (path.stat().st_size, str(path.relative_to(OUT))))
    assert largest[0] < 100 * 1024 * 1024
    checks = json.loads((OUT / "audit.json").read_text())
    assert all(
        digest(Path(path)) == value
        for path, value in checks["frozen_inputs_unchanged"].items()
    )
    # Contact sheets sample start/middle/end views of every mode, in both sets.
    selected = [
        row for row in manifest if row["window"] in ("page-001", "page-124", "page-247")
    ]
    contacts = OUT / "contacts"
    contacts.mkdir(exist_ok=True)
    for kind in ("native", "comparison"):
        for start in range(0, len(selected), 6):
            canvas = Image.new("RGB", (1800, 1500), "white")
            draw = ImageDraw.Draw(canvas)
            for j, row in enumerate(selected[start : start + 6]):
                with Image.open(OUT / (row[kind] + ".png")) as source:
                    source.thumbnail((890, 450))
                    x, y = (j % 2) * 900, (j // 2) * 500
                    canvas.paste(source, (x, y + 25))
                    draw.text(
                        (x + 5, y + 4), row["mode"] + " " + row["window"], fill="black"
                    )
            canvas.save(contacts / f"{kind}-{start//6+1}.jpg", quality=90)
    (OUT / "saved-audit.json").write_text(
        json.dumps(
            {
                "native_html_png_pairs": len(manifest),
                "paired_html_png_pairs": len(manifest),
                "all_layers_saved_coordinates": "PASS",
                "difference_endpoint_markers": "PASS",
                "png_dimensions_and_files": "PASS",
                "detail_coverage": {
                    key: len(points) for key, points in covered.items()
                },
                "frozen_hashes_unchanged": True,
                "largest_file": {"bytes": largest[0], "path": largest[1]},
                "contact_sample_pages_per_set": len(selected),
            },
            indent=2,
        )
    )
    print("PASS", len(manifest), "native +", len(manifest), "paired")


if __name__ == "__main__":
    main()
