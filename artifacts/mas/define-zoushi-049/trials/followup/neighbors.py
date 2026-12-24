"""WX049 post-trial audit of the geometry forced by the WX022 restart rule."""

import itertools
import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from compare import records, rows, run
from paths import random_paths, real


def joint(path):
    lo = max(r[2] for r in path)
    hi = min(r[3] for r in path)
    return (lo, hi) if lo <= hi else None


def span(path):
    return min(r[2] for r in path), max(r[3] for r in path)


def contains(interval, value):
    return interval[0] <= value <= interval[1]


def one(path, stat, endpoint_only):
    zs = records(path)
    stat["chains"] += 1
    for a, b in itertools.pairwise(zs):
        s, e, q = a["s"], a["e"], a["q"]
        t = b["s"]
        abv = path[e][1] > path[e][0]
        assert q == e + 1
        assert t in (q, q + 1)
        assert a["core"][1] < b["core"][0] if abv else b["core"][1] < a["core"][0]
        assert joint(path[t : t + 3]) == tuple(b["core"])
        assert (joint(path[q : q + 3]) is not None) == (t == q)
        # A point of the departure also lies on the first member of the next center.
        price = path[t][0]
        assert contains(path[e][2:], price)
        assert contains(path[t][2:], price)
        assert contains(span(a["rows"]), price) and contains(span(b["rows"]), price)
        stat["formed"] += 1
        stat["formed_direct" if t == q else "formed_skip"] += 1
        if t == q + 1:
            x = path[q + 2][1]
            assert all(contains(r[2:], x) for r in path[t : t + 3])
            assert path[q + 2][2] > path[q][3] if abv else path[q + 2][3] < path[q][2]
        if b["e"] is None:
            continue
        stat["closed"] += 1
        stat["closed_direct" if t == q else "closed_skip"] += 1
        av, at, bv, bt = run([a, b])
        assert av == at and bv == bt
        for name, ans in [("A", av), ("B", bv)]:
            if ans == "out":
                continue
            assert ans == ("up" if abv else "down")
            stat[name] += 1
            # An empty three-way intersection must occur in at least one of these windows.
            i = q if t > q else e - 1
            assert joint(path[i : i + 3]) is None
            if name == "B":
                # A same-direction terminal always shares a price with the next first member.
                assert (e - s) % 2 == 1
        if bv != "out" and av == "out":
            stat["B_only"] += 1
        if endpoint_only:
            for z in (a, b):
                m = span(z["rows"][::2])
                assert all(contains(m, price) for price in z["outer"])
            assert bv == "out" or bv == av


def inspect(paths, endpoint_only=False):
    c = Counter(
        {
            k: 0
            for k in [
                "formed",
                "formed_skip",
                "formed_direct",
                "closed",
                "closed_skip",
                "closed_direct",
                "A",
                "B",
                "B_only",
            ]
        }
    )
    for p in paths:
        one(p, c, endpoint_only)
    return dict(c)


def adjusted():
    rng = random.Random(49042)
    for p in random_paths():
        for row in p:
            if rng.randrange(4) == 0:
                row[2] -= rng.randint(1, 4)
            if rng.randrange(4) == 0:
                row[3] += rng.randint(1, 4)
        yield p


def small():
    for n in range(6, 10):
        for sign in (-1, 1):
            for steps in itertools.product((1, 2, 3), repeat=n):
                yield rows(
                    list(
                        itertools.accumulate(
                            (x * sign * (-1) ** i for i, x in enumerate(steps)),
                            initial=0,
                        )
                    )
                )


def local():
    # Enumerate four successive alternating segments, allowing real extrema beyond endpoints.
    # t0 ... t4 inclusive in 0 ... 4, extrema extend each side independently by zero or one.
    c = Counter()
    for p in itertools.product(range(5), repeat=5):
        if not all((a - b) * (b - d) < 0 for a, b, d in zip(p, p[1:], p[2:])):
            continue
        for offsets in itertools.product((0, 1), repeat=8):
            path = [
                [a, b, l - offsets[2 * i], h + offsets[2 * i + 1]]
                for i, (a, b, l, h) in enumerate(rows(p))
            ]
            c["windows"] += 1
            if joint(path[:3]) is None:
                c["empty_first"] += 1
                assert joint(path[1:])
                assert all(contains(r[2:], p[3]) for r in path[1:])
    return c


if __name__ == "__main__":
    out = {name: inspect([path]) for name, path in real.items()}
    out["real_total"] = inspect(real.values())
    out["random"] = inspect(random_paths(), True)
    out["extended_extrema"] = inspect(adjusted())
    out["small"] = inspect(small(), True)
    out["local"] = local()
    old = json.loads((HERE.parent / "outer.json").read_text())
    for label in (*real.keys(), "random"):
        counts = old[label] if label == "random" else old[label]["count"]
        c = out[label]
        assert c["closed"] == counts["pairs"] == counts["core_directions"]
        assert counts["all_members_directions"] == 0
        assert c["A"] == counts["default_directions"]
        assert c["B"] == counts["same_direction_inclusive_directions"]
    print(out)
    (HERE / "neighbors.json").write_text(json.dumps(out, indent=2) + "\n")
