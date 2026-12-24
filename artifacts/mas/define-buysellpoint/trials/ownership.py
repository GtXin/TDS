"""Diagnostic outside the scored candidates. Distinguish a hit at one price from its owner.
Reuses WX022 and both independent WX043-B programs; never changes their selection rules.
"""

from collections import Counter
from hashlib import sha256
from itertools import product
from json import dumps, loads
from pathlib import Path
from runpy import run_path

from diagnostics import D, out, restore, scan_zhongshus, synthetic

prev = D.parent / "define-zhongshu-043" / "trials" / "data"
old = [prev / ("from_" + s + ".py") for s in ("rule", "test")]
code = [run_path(str(p))["scan"] for p in old]


def label(s, e, side, d, g, x):
    q = e + 1
    price = x[q][2] if side == "B" else x[q][3]
    return (q, side, price, s, d, g, e - s + 2)


def official(segments, x):
    result = []
    for z in scan_zhongshus(segments).centers:
        if z.closed:
            result.append(
                label(
                    z.start,
                    z.terminal,
                    "B" if segments[z.terminal].direction == 1 else "S",
                    z.low,
                    z.high,
                    x,
                )
            )
    return result


def candidate43(x):
    old1, old2 = (f(x, "B") for f in code)
    assert old1 == old2
    return [
        label(t["s"], t["e"], "B" if x[t["q"]][2] > t["g"] else "S", t["d"], t["g"], x)
        for t in old1
        if t["q"] is not None
    ]


def all_left(segments, x):
    # Run an independent WX022 query from each eligible left edge, retaining its own seed only.
    rows = []
    for left in range(len(x) - 3):
        first = official(segments[left:], x[left:])[:1]
        if not first:
            continue
        ((q, side, price, s, d, g, size),) = first
        if s == 0:
            rows.append((q + left, side, price, s + left, d, g, size))
    return rows


def visible(rows):
    return {t[:3] for t in rows}


def group_counts(rows):
    same = Counter(t[:3] for t in rows)
    same_core = Counter(t[:3] + t[4:6] for t in rows)
    return {
        "owners": len(rows),
        "points": len(same),
        "ambiguous": sum(n > 1 for n in same.values()),
        "largest": max(same.values(), default=0),
        "multiple_even_core_equal": sum(n > 1 for n in same_core.values()),
    }


def compare(xs):
    x = [[s.start_price, s.end_price, s.low, s.high] for s in xs]
    a = official(xs, x)
    b = candidate43(x)
    many = all_left(xs, x)
    assert set(a) <= set(many)
    five = [t for t in many if t[-1] >= 5]
    a5 = [t for t in a if t[-1] >= 5]
    stats = {
        k: group_counts(r)
        for k, r in {
            "022": a,
            "043B": b,
            "all": many,
            "all5": five,
            "022filter5": a5,
        }.items()
    }
    stats["compare"] = {
        "common_visible": len(visible(a) & visible(b)),
        "common_owned": len(set(a) & set(b)),
        "only022": len(visible(a) - visible(b)),
        "only043B": len(visible(b) - visible(a)),
        "count_extra_points_all5": len(visible(five) - visible(a5)),
        "count_recoveries_for_four": len(visible(five) & (visible(a) - visible(a5))),
    }
    return {"stats": stats, "022": a, "043B": b, "all": many}


def lemma():
    # Parametric endpoint-only conditions, retaining the position of the preceding low.
    cnt = Counter()
    for u, v, w, y, z, k in product(range(6), repeat=6):  # 69..74
        if not (u < w < v < y and z < k < w):
            continue
        cnt["eligible"] += 1
        if z == u:
            cnt["equal_lows"] += 1
        c = synthetic([u, v, w, y, z, k])
        x = [[s.start_price, s.end_price, s.low, s.high] for s in c]
        for j in (0, 1):
            r = official(c[j:], x[j:])
            assert r == [(4 - j, "S", k, 0, w, v, 5 - j)], (x, j, r)
    return cnt


if __name__ == "__main__":
    assert __debug__
    source = loads((out / "diagnostics.json").read_bytes())
    path = source["constructed"]["L61_prices"]
    ex = compare(synthetic(path))
    expected = [(4, "B", 18, 0, 11, 16, 5), (7, "S", 15, 4, 18, 22, 4)]
    assert ex["022"] == ex["043B"] == expected
    assert (7, "S", 15, 3, 18, 22, 5) in ex["all"]
    print("origin 66", ex["all"])
    cases = lemma()
    print("grid", dict(cases))
    samples = loads(Path("artifacts/mas/memo022-zs/results.json").read_bytes())
    sets = {k: compare(restore(v)) for k, v in samples.items()}
    for k, item in sets.items():
        print(k, item["stats"]["compare"], item["stats"]["all5"])
    total = {
        k: dict(sum((Counter(v["stats"][k]) for v in sets.values()), Counter()))
        for k in ex["stats"]
    }
    for k in set(total) - {"compare"}:
        total[k]["largest"] = max(v["stats"][k]["largest"] for v in sets.values())
    print("sum", total)
    (out / "ownership.json").write_text(
        dumps(
            {
                "programs": {
                    str(p.relative_to(Path.cwd())): sha256(p.read_bytes()).hexdigest()
                    for p in old
                },
                "columns": [
                    "q",
                    "side",
                    "point_price",
                    "s",
                    "D",
                    "G",
                    "n_from_seed_including_q",
                ],
                "grid_0_5": cases,
                "origin66": ex,
                "sum": total,
                "details": sets,
            },
            indent=1,
        )
        + "\n"
    )
