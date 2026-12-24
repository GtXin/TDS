"""Post-trial exercises. Never read these results into the frozen case list."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from compare import records, rows, run
from partition import splits


def ascending(n):
    # Each center has a descending first member and an ascending departure.
    return [6 * i + x for i in range(n) for x in (4, 0, 3, 1)] + [6 * n + 4, 6 * n]


def block(zs):
    a, a2, b, b2 = run(zs)
    assert a == a2 and b == b2
    return [a, b]


def example(prices, origin, indices=None, modified_low=None):
    p = rows(prices)
    assert all((a - b) * (b - c) < 0 for a, b, c in zip(prices, prices[1:], prices[2:]))
    if modified_low is not None:
        p[modified_low][2] = 4
    zs = records(p)
    first, last = indices if indices is not None else (0, len(zs) - 1)
    assert first == 0 or first <= last
    assert last < len(zs)
    answer = block(zs[first : last + 1])
    edges = [block(zs[i : i + 2]) for i in range(len(zs) - 1)]
    centers = []
    for z in zs:
        subset = z["rows"][::2]
        lo = min(x[2] for x in subset)
        hi = max(x[3] for x in subset)
        core = z["core"]
        assert core == [
            max(x[2] for x in z["rows"][:3]),
            min(x[3] for x in z["rows"][:3]),
        ]
        centers.append(
            {
                "s": z["s"],
                "e": z["e"],
                "q": z["q"],
                "core": core,
                "project_outer": z["outer"],
                "same_direction": [lo, hi],
            }
        )
    out = {
        "origin": origin,
        "prices": prices,
        "centers": centers,
        "first": first,
        "last": last,
        "AB": answer,
        "pairs": edges,
    }
    if modified_low is not None:
        out["low_override"] = [modified_low, 4]
    return out


def fixtures():
    table = {}
    old = json.loads((D / "trials/data.json").read_text())["cases"]
    with (D / "cases.csv").open() as f:
        for r in csv.DictReader(f):
            name = r["id"]
            z = example(
                json.loads(r["prices"]), "cases.csv", (int(r["first"]), int(r["last"]))
            )
            assert z["AB"] == old[name][1::2]
            table[name] = z
    assert len(table) == 12
    for n in (2, 3, 5, 20):
        p = ascending(n)
        z = example(p, "补作")
        assert len(z["centers"]) == n and z["AB"] == ["up"] * 2
        assert all(row["e"] is not None for row in z["centers"])
        assert all(
            row["project_outer"] == row["same_direction"] == [i * 6, i * 6 + 4]
            for i, row in enumerate(z["centers"])
        )
        table[f"u{n}"] = z
    table["d2"] = example([20 - v for v in ascending(2)], "补作")
    assert table["d2"]["AB"] == ["down"] * 2
    t = [4, 0, 3, 1, 10, 7, 14, 12, 13, 5, 6, 5, 6, 3, 4]
    table["T"] = example(t, "candidates/cut.md §5")
    z = table["T"]
    assert z["AB"] == ["out"] * 2 and z["pairs"] == [["up"] * 2, ["down"] * 2]
    assert all(c["project_outer"] == c["same_direction"] for c in z["centers"])
    assert [c["project_outer"] for c in z["centers"]] == [[0, 4], [7, 14], [5, 6]]
    permitted = splits("UD")
    z["minima"] = [p for p in permitted if len(p) == min(map(len, permitted))]
    assert len(z["minima"]) == 2 and all(len(p) == 2 for p in z["minima"])
    # Explicitly test the four blocks in the two cuts, including singletons.
    zs = records(rows(t))
    for group in z["minima"]:
        for first, last, k in group:
            assert (
                block(zs[first : last + 1])
                == [{"U": "up", "D": "down", "P": "panzheng"}[k]] * 2
            )
    five = [4, 0, 3, 1, 10, 6, 13, 11, 12, 4, 5, 4, 5, 2, 3, 2, 3, 0, 1, 0, 1, -2, -1]
    table["five"] = example(five, "补作")
    for name, expected in [
        ("u5", ["up", "panzheng", "up"]),
        ("five", ["up", "panzheng", "down"]),
    ]:
        zs = records(rows(table[name]["prices"]))
        assert len(zs) == 5
        groups = [block(zs[i:j]) for i, j in ((0, 2), (2, 3), (3, 5))]
        assert groups == [[k, k] for k in expected]
        table[name]["groups_2_1_2"] = groups
    table["abc"] = example([8, 18, 12, 24], "L17:373-2 原价")
    table["low"] = example([24, 14, 20, 8], "补作，abc 翻转")
    table["equal"] = example([8, 18, 12, 24, 18], "补作，回到上沿")
    table["above"] = example([8, 18, 12, 24, 19], "补作，未触上沿")
    table["equalD"] = example([24, 14, 20, 8, 14], "补作，回到下沿")
    table["below"] = example([24, 14, 20, 8, 13], "补作，未触下沿")
    for ids, core in [
        (("abc", "equal", "above"), [12, 18]),
        (("low", "equalD", "below"), [14, 20]),
    ]:
        for i, name in enumerate(ids):
            c = table[name]["centers"][0]
            assert c["core"] == core
            assert c["q"] == (3 if i == 2 else None)
    table["six"] = example(
        [0, 8, 4, 8, 4, 8, 2, 3], "trials/six.json，最后一段用于确认"
    )
    table["nine"] = example(
        [0, 8, 4, 8, 4, 8, 4, 8, 4, 10, 9], "补作，最后一段用于确认"
    )
    for name, n in [("six", 6), ("nine", 9)]:
        p = table[name]["prices"]
        local = [records(rows(p[i : i + 4]))[0]["core"] for i in range(0, n, 3)]
        assert local == [[4, 8]] * (n // 3)
        assert len(table[name]["centers"]) == 1 and table[name]["centers"][0]["q"] == n
        table[name]["independent_triples"] = local
    table["narrow"] = example([0, 10, 2, 9, 3, 8, 4, 7, 5, 6], "补作")
    assert (
        len(table["narrow"]["centers"]) == 1
        and table["narrow"]["centers"][0]["q"] is None
    )
    for k in [4, 5]:
        table[f"low{k}"] = example(
            [4, 0, 3, 1, 10, 7, 9, 8, 16, 13], "trials/interior.json", modified_low=k
        )
    assert table["low4"]["AB"] == ["out", "out"] and table["low5"]["AB"] == [
        "out",
        "up",
    ]
    # Independent interval arithmetic only. Never feed a K-line, gap or flat line to a segment classifier.
    for name, intervals, expected in [
        ("k3", [[1, 5], [2, 4], [3, 6]], [[3, 4]]),
        ("flat", [[4, 4]] * 3, [[4, 4]]),
        ("gap", [[1, 3], [2, 4], [5, 6]], [None]),
        ("day", [[10, 12], [8, 10], [6, 8], [5, 7], [6, 7]], [None, None, [6, 7]]),
        ("limit", [[i, i] for i in range(1, 31)], [None] * 28),
    ]:
        triples = []
        for i in range(len(intervals) - 2):
            t = intervals[i : i + 3]
            lo, hi = max(x[0] for x in t), min(x[1] for x in t)
            triples.append([lo, hi] if lo <= hi else None)
        assert triples == expected
        table[name] = {
            "origin": "补作，只算连续三个区间的交集",
            "intervals": intervals,
            "triples": triples,
        }
    return table


def trace(tests):
    src = D / "case-trace.csv"
    assert (
        hashlib.sha256(src.read_bytes()).hexdigest()
        == "cfa20fc8fc1d0ea243a51d015529c3836c722381f7b652782901631c9ace440f"
    )
    with src.open() as f:
        cards = list(csv.DictReader(f))
    assert len(cards) == 413 and len({x["id"] for x in cards}) == 413
    updates = {}
    linked = set()
    for line in (HERE / "annotations.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        ranges, kind, keys, why = line.split("|")
        assert kind in {"复算", "缺图", "待裁", "语境"}
        paths = [] if keys == "-" else keys.split()
        assert paths or kind != "复算"
        for key in paths:
            assert key in tests, key
            linked.add(key)
        for part in ranges.split(","):
            a, _, b = part.partition("-")
            for i in range(int(a), int(b or a) + 1):
                assert i not in updates, i
                updates[i] = [kind, " ".join(paths), why]
    assert set(updates) == set(range(1, 414)), sorted(set(range(1, 414)) - set(updates))
    assert set(tests) == linked, set(tests) - linked
    counts = Counter()
    formerly = Counter()
    with (HERE / "cards.csv").open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            [
                "n",
                "id",
                "role",
                "sense",
                "former_line_link",
                "followup",
                "illustrations",
                "reading",
                "source_context",
            ]
        )
        for i, c in enumerate(cards, 1):
            u = updates[i]
            counts[u[0]] += 1
            if not c["related_path"]:
                formerly[u[0]] += 1
            w.writerow(
                [
                    i,
                    c["id"],
                    c["role"],
                    c["sense"],
                    c["related_path"],
                    *u,
                    c["source_context"],
                ]
            )
    print("grouped rows", counts, "formerly context only", formerly)
    print(
        "all illustrations",
        len(tests),
        "segment paths",
        sum("prices" in v for v in tests.values()),
    )


if __name__ == "__main__":
    examples = fixtures()
    trace(examples)
    (HERE / "examples.json").write_text(
        json.dumps(examples, ensure_ascii=False, indent=2) + "\n"
    )
