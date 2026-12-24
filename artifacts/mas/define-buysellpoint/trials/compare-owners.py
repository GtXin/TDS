"""One-to-one comparison within each setting, including the price anchor of the retest."""

import csv
import json
from collections import Counter
from pathlib import Path

D = Path(__file__).resolve().parents[1]
source = json.loads((D / "trials" / "ownership.json").read_bytes())["details"]
anchors = json.loads((D / "inputs" / "anchors.json").read_bytes())
bags = {}
table = []


def idx(rows):
    return {tuple(r[:3]): r[3:] for r in rows}


for name, data in source.items():
    mode = name.replace("bi-", "").replace("_xd-", "/")

    a, b = idx(data["022"]), idx(data["043B"])
    assert len(a) == len(data["022"]) and len(b) == len(data["043B"])
    c = Counter(full022=len(a), full043=len(b), visible=0, same_core=0, same_start=0)
    for q, side, value in sorted(a.keys() | b.keys()):
        key = (q, side, value)
        ix = anchors[mode][q]["lo" if side == "B" else "hi"]
        assert len(ix) == 1
        x = a.get(key, [""] * 4)
        y = b.get(key, [""] * 4)
        if key in a and key in b:
            c["visible"] += 1
            c["same_core"] += int(x[1:3] == y[1:3])
            c["same_start"] += int(x[0] == y[0])
            if x[0] == y[0]:
                assert x == y
        table.append([mode, q, side, value, ix[0], *x, *y])
    bags[mode] = c
with (D / "trials" / "matched.csv").open("w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(
        [
            "mode",
            "q",
            "side",
            "price",
            "raw",
            "s022",
            "D022",
            "G022",
            "length022",
            "s043B",
            "D043B",
            "G043B",
            "length043B",
        ]
    )
    w.writerows(table)
bags["sum"] = sum(bags.values(), Counter())
assert list(bags["sum"].values()) == [41, 36, 35, 27, 20]
print(bags["sum"])
(D / "trials" / "matched.json").write_text(json.dumps(bags, indent=2) + "\n")
