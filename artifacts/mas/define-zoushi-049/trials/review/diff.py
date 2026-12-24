"""Match independent text judgments by ID, excluding any calibration rows."""

import collections
import csv
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parent


def read(p):
    rows = list(csv.DictReader(p.open(encoding="utf-8-sig")))
    assert len(rows) == len({q["id"] for q in rows})
    return {q["id"]: q for q in rows}


def write(name, records):
    with (R / name).open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            [
                "id",
                "candidate",
                "text",
                "left",
                "right",
                "inheritedL",
                "inheritedR",
                "reasonL",
                "reasonR",
            ]
        )
        w.writerows(records)


after = "after" in sys.argv
s = read(R.parent.parent / "open.csv")
a, b = [read(R / (k + ".csv")) for k in ("left", "right")]
if after:
    for person, d in [("left", a), ("right", b)]:
        for q in csv.DictReader((R / (person + "-again.csv")).open()):
            r = d[q["id"]]
            for source, target in [
                ("verdict", ""),
                ("ground", "ground"),
                ("reason", "reason"),
            ]:
                r[target + q["candidate"]] = q[source]
results = {}
action = {"swallowed", "silent", "conflicts"}
rows = []
for k in "AB":
    pairs = collections.Counter()
    for i, t in s.items():
        if t["voice"] not in ("body", "reply"):
            continue
        x, y = a[i], b[i]
        u, v = x[k], y[k]
        for vote in (x, y):
            assert vote[k] in action | {"outside", "follows", "fits"}, vote
            assert vote["ground" + k] in ("0", "1")
        pairs[u + " / " + v] += 1
        rows.append(
            [
                i,
                k,
                t["text"],
                u,
                v,
                x["ground" + k],
                y["ground" + k],
                x["reason" + k],
                y["reason" + k],
            ]
        )
    results[k] = {
        "pairs": pairs,
        "disagree": sum(v for p, v in pairs.items() if len(set(p.split(" / "))) == 2),
    }
prefix = "after-" if after else ""
write(prefix + "joined.csv", rows)
act = [r for r in rows if action.intersection(r[3:5])]
write(prefix + "actions.csv", act)
write(prefix + "reread.csv", [r for r in act if r[3] != r[4] or r[5] != r[6]])
for k in "AB":
    relevant = [r for r in act if r[1] == k]
    results[k].update(
        actions=len(relevant),
        unresolved_difference=sum(r[3] != r[4] for r in relevant),
        inherited_any=sum("1" in r[5:7] for r in relevant),
    )
(R / (prefix + "summary.json")).write_text(json.dumps(results, indent=2) + "\n")
print(results)
