"""Pack an offline game. Only data conversion happens here, no Chan computation."""

import csv
import hashlib
import json
from datetime import date
from itertools import pairwise
from pathlib import Path

root = Path(__file__).resolve().parent
source = root.parent / "market-workshop" / "finance-charts-apple.csv"
digest = hashlib.sha256(source.read_bytes()).hexdigest()
assert digest == "24c7604edfd5afe862ddb9f9535e2fd7351f43711bfc442bca52055e15e37bcd"
with source.open() as f:
    reader = csv.DictReader(f)
    rows = [
        [
            r["Date"],
            *[float(r["AAPL." + key]) for key in ("Open", "High", "Low", "Close")],
            int(r["AAPL.Volume"]),
        ]
        for r in reader
    ]
assert len(rows) == 506
for r in rows:
    _, o, h, l, c, v = r
    assert 0 < l <= min(o, c) <= max(o, c) <= h and v > 0
assert all(
    date.fromisoformat(x[0]) < date.fromisoformat(y[0]) for x, y in pairwise(rows)
)
scripts = [
    "core",
    "import",
    "paper",
    "sky",
    "terrain",
    "actors",
    "audio",
    "play",
    "interface",
    "pocket",
    "boot",
]
body = "\n".join((root / (name + ".js")).read_text() for name in scripts)
page = (
    (root / "shell.html")
    .read_text()
    .replace("/*DATA*/", json.dumps(rows, separators=(",", ":")))
    .replace("/*CODE*/", body)
)
(root / "index.html").write_text(page)
print("Bellbound ·", len(rows), "sessions ·", len(page), "characters")
