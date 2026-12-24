"""Merge without losing original labels. Associate test cases by scope, never infer a verdict."""

import collections
import csv
from pathlib import Path

R = Path(__file__).resolve().parent


def read(name):
    with (R / name).open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len({r["id"] for r in rows}), name
    return {r["id"]: r for r in rows}


s = read("open.csv")
a, b = map(read, ["one.csv", "two.csv"])
assert set(a) | set(b) <= set(s)
assert all(s[i]["voice"] in ("body", "reply") for i in set(a) | set(b))
print(
    "readers",
    len(a),
    len(b),
    "shared",
    len(set(a) & set(b)),
    "union",
    len(set(a) | set(b)),
)
print(
    "roles", collections.Counter((a[i]["role"], b[i]["role"]) for i in set(a) & set(b))
)
with (R / "cards.csv").open("w") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(
        [
            "id",
            "voice",
            "role",
            "sense",
            "text",
            "says",
            "role1",
            "sense1",
            "says1",
            "role2",
            "sense2",
            "says2",
        ]
    )
    for i, r in s.items():
        if i not in a and i not in b:
            continue
        choices = [d[i] for d in (a, b) if i in d]
        card = min(
            choices,
            key=lambda c: ["definition", "example", "claim", "advice"].index(c["role"]),
        )
        w.writerow(
            [i, r["voice"], card["role"], card["sense"], r["text"], card["says"]]
            + [
                d.get(i, {}).get(k, "")
                for d in (a, b)
                for k in ["role", "sense", "says"]
            ]
        )
