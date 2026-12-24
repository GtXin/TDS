"""Index the actual post-reread results for the referee. No changes to verdicts."""

import csv
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
review = here.parent / "review"
families = {
    "起算层与次级部件": "17:47 19:189 20:48 20:392",
    "起向与重叠": "19:613 19:1063",
    "核心取值": "20:66 20:68 20:118 20:126",
    "外围取值": "20:36 20:38 20:72 20:130 42:160",
    "延伸与升级": "19:121 20:44 20:70 20:128 33:16 53:44",
    "分解与连接": "33:174 33:264 38:24 42:112",
    "结束条件": "18:44 19:805 20:54 20:56 33:58 33:220 38:66 38:152 38:170 45:18 45:22 45:24 45:26 45:36 47:35",
    "经验和操作": "19:491 19:1169 19:1323 33:188 38:38",
    "异文": "17:465",
}
groups = {"L" + line: name for name, refs in families.items() for line in refs.split()}
exceptions = {"L20:66-9": "外围取值", "L20:126-1": "外围取值"}


def load(fname):
    with (review / fname).open() as f:
        return list(csv.DictReader(f))


actions = load("after-actions.csv")
diffs = {(r["id"], r["candidate"]) for r in load("after-reread.csv")}
table = {}
for row in actions:
    key = row["id"]
    cat = exceptions.get(key, groups[key.split("-")[0]])
    rec = table.setdefault(
        key,
        {
            "group": cat,
            "id": key,
            "A": "",
            "B": "",
            "disagree": "",
            "inherited": "",
            "text": row["text"],
        },
    )
    assert rec["text"] == row["text"] and not rec[row["candidate"]]
    rec[row["candidate"]] = row["left"] + "/" + row["right"]
    if (key, row["candidate"]) in diffs:
        assert row["left"] != row["right"]
        rec["disagree"] += row["candidate"]
    else:
        assert row["left"] == row["right"]
    if "1" in (row["inheritedL"], row["inheritedR"]):
        rec["inherited"] += row["candidate"]
assert len(actions) == 142 and len(table) == 74 and len(diffs) == 32
assert all(x["disagree"] in {"", "AB"} for x in table.values())
out = []
for g in families:
    chunk = [x for x in table.values() if x["group"] == g]
    print(
        g,
        len(chunk),
        sum(bool(x["B"]) for x in chunk),
        sum(bool(x["disagree"]) for x in chunk),
    )
    out.extend(chunk)
assert Counter(x["group"] for x in out) == Counter(
    dict(zip(families, [7, 4, 9, 9, 9, 7, 20, 8, 1], strict=True))
)
assert {x["group"] for x in out if not x["B"]} == {"外围取值"}
# Source-card counts and trials are different populations. Preserve that distinction.
with (here / "referee.csv").open("w") as f:
    w = csv.DictWriter(f, fieldnames=out[0], lineterminator="\n")
    w.writeheader()
    w.writerows(out)
