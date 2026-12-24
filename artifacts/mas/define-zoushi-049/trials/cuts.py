"""Enumerate cut positions instead of growing blocks; cross-check partition counts."""

import itertools
import json
from pathlib import Path

R = Path(__file__).resolve().parent
base = json.loads((R / "baseline.json").read_text())
tested = json.loads((R / "partitions.json").read_text())["paths"]


def check(ranges, ban):
    def label(i, j):
        if j - i == 1:
            return "P"
        if all(ranges[k][1] < ranges[k + 1][0] for k in range(i, j - 1)):
            return "U"
        if all(ranges[k][0] > ranges[k + 1][1] for k in range(i, j - 1)):
            return "D"
        return ""

    n = len(ranges)
    for mask in range(2 ** (n - 1)):
        marks = [0] + [i for i in range(1, n) if mask & (1 << (i - 1))] + [n]
        labels = [label(i, j) for i, j in itertools.pairwise(marks)]
        if "" in labels:
            continue
        if ban and any(x == y != "P" for x, y in itertools.pairwise(labels)):
            continue
        yield [[i, j - 1, x] for (i, j), x in zip(itertools.pairwise(marks), labels)]


for name, expected in tested.items():
    ranges = [z["outer"] for z in base[name]["centers"] if z["e"] is not None]
    a = expected["before_terminal"]
    paths = list(check(ranges, True))
    assert len(paths) == a["total"]
    assert len(list(check(ranges, False))) == a["without_ban"]
    best = min(map(len, paths))
    assert best == a["minimum"]
    assert sorted(p for p in paths if len(p) == best) == sorted(a["shortest"])
    print(name, len(ranges), len(paths), best, len(a["shortest"]))
