"""Post-trial, read-only finite check of WX050 §002.c/f, not part of the frozen score.

Represent intervals by sets, track centers using the first disjoint segment
after a qualifying departure, then filter eligible queries. Only the existing path is on
the chosen 0..3 or 0..4 grid. Continuations can still take finite decimal values.
"""

from collections import Counter
from functools import cache
from runpy import run_path

from checks import T

PRICES = range(5)
LEVELS = {
    (a, b, low, high): frozenset(range(low, high + 1))
    for a in PRICES
    for b in PRICES
    if a != b
    for low in range(min(a, b) + 1)
    for high in range(max(a, b), len(PRICES))
}


@cache
def extensions(old, size):
    if not old:
        return tuple(t for t in LEVELS if t[3] < size)
    a, b, *_ = old
    return tuple(
        t for t in LEVELS if t[3] < size and t[0] == b and (t[1] - b) * (b - a) < 0
    )


def leave(t, core):
    if LEVELS[t].isdisjoint(core):
        return None
    a, b, *_ = t
    if a < b and b > max(core):
        return "B"
    if a > b and b < min(core):
        return "S"
    return None


def expected(x, count):
    """The first disjoint segment need not itself turn back. Verify the previous exit."""
    resolved = {}
    first_only = {}
    s = 0
    n = len(x)
    while s + 2 < n:
        core = LEVELS[x[s]] & LEVELS[x[s + 1]] & LEVELS[x[s + 2]]
        if not core:
            s += 1
            continue
        if len(core) == 1:
            count["point_core"] += 1
        q = s + 3
        while q < n:
            departure = leave(x[q - 1], core)
            if departure and LEVELS[x[q]].isdisjoint(core):
                break
            if departure and (
                x[q][2] == max(core) if departure == "B" else x[q][3] == min(core)
            ):
                count["touch"] += 1
            q += 1
        e = q - 1
        side = leave(x[e], core)
        if q == s + 3 and q < n:
            count["closed_at_four"] += 1
        if e >= s + 3 and side is not None:
            key = (s, e, side)
            if q < n:
                price = min(LEVELS[x[q]]) if side == "B" else max(LEVELS[x[q]])
                assert price > max(core) if side == "B" else price < min(core)
                val = ("Y", price)
                if price != x[q][1]:
                    count["interior_price"] += 1
            else:
                val = ("P", None)
            resolved[key] = val
            if all(leave(r, core) != side for r in x[s + 3 : e]):
                first_only[key] = val
            else:
                count["excluded_by_first_" + val[0]] += 1
        s = q
    return resolved, first_only


def main(size, depth):
    print(f"Input 0..{size - 1}, up to {depth} segments")
    programs = [
        run_path(str(T / "data" / ("from_" + p + ".py")))["third"]
        for p in ("rule", "test")
    ]
    paths = Counter()
    count = Counter()

    def traverse(x, prev):
        n = len(x)
        paths[n] += 1
        results = expected(x, count)
        for c, answer, before in zip("AB", results, prev, strict=True):
            for f in programs:
                assert answer == f(c, x), (c, x, answer)
            for key, value in before.items():
                if value[0] == "Y":
                    assert answer[key] == value
            for key in answer:
                if key[1] < n - 1:
                    assert key in before
            for value in answer.values():
                count[c + value[0]] += 1
        if n < depth:
            for row in extensions(x[-1] if n else (), size):
                traverse([*x, row], results)

    traverse([], ({}, {}))
    print("paths by length", dict(sorted(paths.items())))
    print("paths", sum(paths.values()), "including empty input")
    print(
        "valid questions per proposal",
        sum((n - 1) * (n - 2) * k for n, k in paths.items() if n >= 3),
    )
    print(dict(sorted(count.items())))
    assert count["touch"] > 0 and count["point_core"] > 0
    assert count["excluded_by_first_Y"] == count["AY"] - count["BY"]
    assert count["excluded_by_first_P"] == count["AP"] - count["BP"]
    return count


if __name__ == "__main__":
    assert __debug__
    four = main(4, 7)
    assert four["excluded_by_first_Y"] > 0 and not four["interior_price"]
    five = main(5, 5)
    assert five["interior_price"] > 0
