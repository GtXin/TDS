"""As-of daily evidence for the three strategy mockups. Run with PYTHONPATH=src."""

import csv
import hashlib
import json
from datetime import UTC, datetime
from itertools import pairwise
from pathlib import Path

from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.kline import Kline, KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "market-workshop" / "finance-charts-apple.csv"
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == (
    "24c7604edfd5afe862ddb9f9535e2fd7351f43711bfc442bca52055e15e37bcd"
)

with SOURCE.open() as f:
    prices = [[r[0], *map(float, r[1:5]), int(r[5])] for r in list(csv.reader(f))[1:]]
assert len(prices) == 506
assert all(a[0] < b[0] for a, b in pairwise(prices))
bars = tuple(
    Kline(
        "AAPL",
        "1d",
        "Plotly",
        datetime.fromisoformat(r[0]).replace(tzinfo=UTC),
        *r[1:],
    )
    for r in prices
)


def snapshot(n: int) -> list:
    """Latest visible geometric fractal. It can be revised in later snapshots."""
    m = MergedKlineSeries.derive_from(
        KlineTSeries(bars[:n]), {"initialization": "UP"}, "015"
    )
    f = FenxingSeries.derive_from(m, {}, "019")
    if not f.items:
        return [0, -1]
    latest = f.items[-1]
    assert latest.status == "unconfirmed" and latest.confirmed_at is None
    assert latest.anchor_raw_index < n - 1
    return [1 if latest.kind == "bottom" else -1, latest.anchor_raw_index]


def build() -> None:
    # The first possible decision uses the first 25 bars. No stored final-chart lookup.
    data = [r + (snapshot(i + 1) if i >= 24 else [0, -1]) for i, r in enumerate(prices)]
    compact = json.dumps(data, separators=(",", ":"))
    (HERE / "apple.json").write_text(compact + "\n")
    print(len(data), "rows,", len(data) - 24, "prefixes,", len(compact), "bytes")
    print("First and last decision input", data[24], data[-2])
    for k in (0, 1, -1):
        print("Last visible fractal", k, sum(r[6] == k for r in data[24:]))


if __name__ == "__main__":
    build()
