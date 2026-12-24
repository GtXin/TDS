"""Cross-check totals, qualifying remarks and witness counts against the files."""

import json
from pathlib import Path

T = Path(__file__).parent


def read(stem):
    return json.loads((T / (stem + ".json")).read_text())


d = read("data")
assert not d["issues"]
assert len(d["cases"]) == 12
for i in [1, 3]:
    assert all(a[i] == a[i + 1] for a in d["cases"].values())
    print("case differences", i, [k for k, a in d["cases"].items() if a[0] != a[i]])
a, b, s = map(read, ["witness", "witness_b", "simple"])
for name in a:
    assert s[name]["comparisons"] == d[name]["blocks"]
    for c, w in [("A", a), ("B", b)]:
        k = d[name].get(c + "_?", 0)
        assert (
            k
            == w[name].get("unknown", 0)
            == w[name].get("out", 0)
            == w[name].get("up", 0) + w[name].get("down", 0)
        )
        assert (
            sum(
                d[name].get(c + "_" + v, 0)
                for v in ["?", "out", "up", "down", "panzheng"]
            )
            == d[name]["blocks"]
        )
        assert not any(
            v for key, v in d[name].items() if ("retract" in key or "mismatch" in key)
        )
print(
    "real totals",
    {
        k: sum(d[n].get(k, 0) for n in a if n != "random")
        for k in ("A_?", "B_?", "blocks", "A_B_diff")
    },
)
bounds = read("bound")
print(
    "real bounds",
    {
        k: sum(bounds[n].get(k, 0) for n in a if n != "random")
        for k in ("cuts", "later_comparisons", "changed_after_one")
    },
)
print(
    "synthetic", d["random"]["blocks"], a["random"]["unknown"], b["random"]["unknown"]
)
