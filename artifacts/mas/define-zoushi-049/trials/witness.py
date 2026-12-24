"""Exercise the finite witnesses of proposal A on every undecided fixed block."""

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from compare import records, run

from paths import ROOT, random_paths, real, rows


def extensions(path, zs):
    prev, z = zs[-2:]
    sign = 1 if z["core"][0] > prev["outer"][1] else -1
    b = max(sign * x for x in prev["outer"])
    d, g = sorted(sign * x for x in z["core"])
    a, p = (sign * x for x in path[-1][:2])
    lo, hi = sorted(sign * x for x in path[-1][2:])
    assert d > b
    eligible = lo <= g and hi >= d and ((a < p and p > g) or (a > p and p < d))
    h = max(p, g) + 2
    prefix = [(b + min(p, d)) / 2] if a < p else []
    common = prefix + [h]
    keep = (
        [(p + (g if a < p else d)) / 2]
        if eligible
        else common + [(b + d) / 2, h, h - 1]
    )
    lose = common + [b, h, h - 1]
    for suffix, answer in [(keep, "up" if sign == 1 else "down"), (lose, "out")]:
        yield path + rows([path[-1][1]] + [x * sign for x in suffix]), answer, eligible


def check(path, tally):
    for n in range(1, len(path) + 1):
        xs = path[:n]
        zs = records(xs)
        if not zs or zs[-1]["e"] is not None:
            continue
        for i in range(len(zs) - 1):
            if run(zs[i:])[:2] != ("?", "?"):
                continue
            tally["unknown"] += 1
            for future, expected, eligible in extensions(xs, zs[i:]):
                after = records(future)[i : len(zs)]
                assert [a["s"] for a in after] == [a["s"] for a in zs[i:]]
                assert after[-1]["q"] is not None
                assert run(after)[:2] == (expected, expected), (
                    xs,
                    future,
                    expected,
                    after,
                )
                tally[expected] += 1
                tally["eligible" if eligible else "forced_member"] += 1


if __name__ == "__main__":
    results = {}
    for k, p in real.items():
        results[k] = Counter()
        check(p, results[k])
    results["random"] = Counter()
    for p in random_paths():
        check(p, results["random"])
    print(results)
    (ROOT / "trials/witness.json").write_text(json.dumps(results, indent=2) + "\n")
