"""Save complete raw-through-Bi atlases while full XD selection runs."""

from __future__ import annotations

import csv
import json

from charts import DEST, contacts, load, render, windows
from compare import ROOT
from plotly.offline import get_plotlyjs


def main() -> None:
    """Render both upstream modes with exact full-snapshot coordinates."""
    DEST.mkdir(exist_ok=True)
    (DEST / "plotly.min.js").write_text(get_plotlyjs())
    with (ROOT / "roundtrip/raw.csv").open() as stream:
        raw = list(csv.DictReader(stream))
    for row in raw:
        for key in ("open", "high", "low", "close", "volume"):
            row[key] = float(row[key])
    upstream, kwx = load("upstream.json.gz"), load("kwx-normalized.json.gz")
    manifest = []
    for bm in ("strong", "weak"):
        key = f"upstream-bi-{bm}"
        folder = DEST / key
        folder.mkdir(exist_ok=True)
        own = {
            "mk": upstream["mk"],
            "fx": upstream["fx"],
            "bi": load(f"bi-{bm}.json.gz")["records"],
            "xd": [],
        }
        for i, bounds in enumerate([(0, len(raw))] + windows(len(raw))):
            name = "overview" if i == 0 else f"page-{i:03}"
            manifest.append(
                render(
                    raw,
                    own,
                    kwx,
                    key,
                    bounds,
                    folder / name,
                    levels=("raw", "mk", "fx", "bi"),
                )
            )
            if i % 10 == 0:
                print(key, i, flush=True)
            (DEST / "upstream-detail-manifest.json").write_text(json.dumps(manifest))
        links = "".join(
            f'<li><a href="{r["html"].split("/")[-1]}">raw [{r["start"]},{r["stop"]})</a> · <a href="{r["png"].split("/")[-1]}">PNG</a></li>'
            for r in manifest
            if r["key"] == key
        )
        (folder / "index.html").write_text(
            f"<h1>{key}</h1><p>Raw / merged Kline / Fenxing / Bi panels. Exact full-snapshot results; blue=ours, orange dashed=KWX, red=unmatched ours. Native confirmation policies differ.</p><ul>{links}</ul>"
        )
    sheets = contacts(manifest, prefix="upstream-contact")
    (DEST / "upstream-contacts.json").write_text(json.dumps(sheets))
    print("completed", len(manifest), flush=True)


if __name__ == "__main__":
    main()
