"""Check saved HTML coordinates, full detail coverage and rendered PNG files."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path
from typing import Any

from charts import DEST, geometry, load, tail_records
from compare import ROOT, signature
from PIL import Image


def html_data(path: Path) -> list[dict[str, Any]]:
    """Decode the actual Plotly payload embedded in the saved document."""
    text = path.read_text()
    match = re.search(r'Plotly\.newPlot\(\s*"[^"\n]+",\s*', text)
    assert match, path
    data, _ = json.JSONDecoder().raw_decode(text[match.end() :])
    assert isinstance(data, list)
    return data


def main() -> None:
    """Audit all available complete manifests independently of the renderer."""
    with (ROOT / "roundtrip/raw.csv").open() as stream:
        raw = list(csv.DictReader(stream))
    foreign, upstream = load("kwx-normalized.json.gz"), load("upstream.json.gz")
    inputs = [
        p
        for p in (DEST / "upstream-detail-manifest.json", DEST / "manifest.json")
        if p.exists()
    ]
    reports = []
    for manifest_path in inputs:
        manifest = json.loads(manifest_path.read_text())
        coverage: dict[str, set[int]] = {}
        pages = []
        for row in manifest:
            a, b, key = row["start"], row["stop"], row["key"]
            bm = "strong" if "bi-strong" in key else "weak"
            own = {
                "mk": upstream["mk"],
                "fx": upstream["fx"],
                "bi": load(f"bi-{bm}.json.gz")["records"],
                "xd": [],
            }
            xd_path = ROOT / f"{key}.json.gz"
            if xd_path.exists():
                result = load(xd_path.name)
                own["xd"] = result["records"]
                own["tail"] = tail_records(own["bi"], result)
            traces = html_data(DEST / row["html"])
            for trace in traces:
                name = trace.get("name", "")
                if name.startswith("raw"):
                    assert trace["x"] == list(range(a, b))
                    for field in (
                        ("open", "high", "low", "close")
                        if trace["type"] == "candlestick"
                        else ("close",)
                    ):
                        actual = (
                            trace[field]
                            if trace["type"] == "candlestick"
                            else trace["y"]
                        )
                        assert actual == [float(r[field]) for r in raw[a:b]]
                elif name.startswith(("ours ", "kwx ")):
                    source, kind = name.split()
                    expected = own[kind] if source == "ours" else foreign[kind]
                    x, y, ids = geometry(expected, kind, a, b)
                    assert trace["x"] == x and trace["y"] == y
                    assert row["proof"][kind][source]["ids"] == ids
                elif name.startswith("candidate tail"):
                    x, y, _ = geometry(own["tail"], "xd", a, b)
                    assert trace["x"] == x and trace["y"] == y
            with Image.open(DEST / row["png"]) as image:
                assert image.width == 1800 and image.height >= 270
                image.verify()
            assert (DEST / row["png"]).stat().st_size > 4096
            assert (DEST / "plotly.min.js").exists()
            if len(row["levels"]) > 1 and b - a <= 400:
                coverage.setdefault(key, set()).update(range(a, b))
            pages.append(
                {"html": row["html"], "png": row["png"], "coordinates": "PASS"}
            )
        assert coverage and all(
            points == set(range(len(raw))) for points in coverage.values()
        )
        reports.append(
            {
                "manifest": manifest_path.name,
                "pages": len(pages),
                "all_raw_detail_positions_covered": True,
                "keys": list(coverage),
                "checks": pages,
            }
        )
    overview = DEST / "comparison-four-modes.html"
    if overview.exists():
        traces = html_data(overview)
        for trace in traces:
            key, label = trace["name"].split(" ", 1)
            result = load(f"{key}.json.gz")
            bm = "strong" if "bi-strong" in key else "weak"
            pens = load(f"bi-{bm}.json.gz")["records"]
            if label == "KWX":
                records = foreign["xd"]
            elif label == "ours candidate tail":
                records = tail_records(pens, result)
            elif label == "unmatched ours":
                common = {signature(r, "xd") for r in foreign["xd"]}
                records = [
                    r for r in result["records"] if signature(r, "xd") not in common
                ]
            else:
                assert label == "ours confirmed"
                records = result["records"]
            x, y, _ = geometry(records, "xd", 0, len(raw))
            assert trace["x"] == x and trace["y"] == y
        with Image.open(DEST / "comparison-four-modes.png") as image:
            assert image.size == (1800, 1080)
            image.verify()
        reports.append(
            {
                "manifest": overview.name,
                "pages": 1,
                "scope": "all four overview coordinate arrays",
                "traces": len(traces),
            }
        )
    (ROOT / "chart-audit.json").write_text(json.dumps(reports, indent=2))
    print([(r["manifest"], r["pages"], "PASS") for r in reports])


if __name__ == "__main__":
    main()
