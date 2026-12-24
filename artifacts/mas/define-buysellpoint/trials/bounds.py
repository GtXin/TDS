"""A change of core only: compare the three intervals with first and third.
The two readers' L20:66–68 dispute led to this diagnostic. No case was re-scored.
"""

import json
from collections import Counter
from itertools import pairwise

from simpler import exit_side
from verify import HERE, D, ask, check_files, core, dump, random_inputs


def edges(x, s, outer_pair):
    a, _, c = x[s : s + 3]
    lo, hi = max(a[2], c[2]), min(a[3], c[3])
    d, g = core(x, s)
    assert (d <= g) == (lo <= hi)
    assert lo <= d and g <= hi
    if a[2:] == sorted(a[:2]) and c[2:] == sorted(c[:2]):
        assert (lo, hi) == (d, g)
    return (lo, hi) if outer_pair else (d, g)


def scan(x, pair):
    answers = {c: {} for c in "AB"}
    origins = []
    cursor = 0
    last = len(x) - 1
    while cursor + 2 <= last:
        s = cursor
        d, g = edges(x, s, pair)
        if d > g:
            cursor += 1
            continue
        origins.append([s, d, g])
        prior = set()
        for e in range(s + 2, last + 1):
            side = exit_side(x[e], d, g)
            if side is None:
                continue
            if e == last:
                answer = ("P", None)
            else:
                row = x[e + 1]
                gap = row[2] - g if side == "B" else d - row[3]
                if gap <= 0:
                    if e >= s + 3:
                        prior.add(side)
                    continue
                answer = ("Y", row[2] if side == "B" else row[3])
            if e >= s + 3:
                answers["A"][s, e, side] = answer
                if side not in prior:
                    answers["B"][s, e, side] = answer
            if e == last:
                return answers, origins
            cursor = e + 1
            break
        else:
            return answers, origins
    return answers, origins


def compare(x, totals):
    baseline, starts = scan(x, False)
    other, alt = scan(x, True)
    changed = []
    totals["chains"] += 1
    totals["start_list_changed"] += [t[0] for t in starts] != [t[0] for t in alt]
    for s, d, g in starts:
        totals["selected"] += 1
        lo, hi = edges(x, s, True)
        if (d, g) != (lo, hi):
            changed.append([s, d, g, lo, hi])
    totals["core_changed_at_original_start"] += len(changed)
    totalxt = sum(row[2:] != sorted(row[:2]) for row in x)
    if not totalxt:
        totals["endpoints_only"] += 1
        assert not changed and starts == alt and baseline == other
    for c in "AB":
        assert baseline[c] == ask("third", c, x)
        totals[c + "_full_diff"] += baseline[c] != other[c]

        def positives(v):
            return {(e + 1, side, p) for (_, e, side), (z, p) in v.items() if z == "Y"}

        totals[c + "_positions_diff"] += positives(baseline[c]) != positives(other[c])
    return changed, starts, baseline, other


def main():
    assert __debug__
    check_files()
    sample = [
        [a, b, min(a, b), max(a, b)] for a, b in pairwise((0, 8, 4, 10, 8, 12, 9))
    ]
    sample[0][3] = 10
    changed, _, u, v = compare(sample, Counter())
    assert changed == [[0, 4, 8, 4, 10]]
    for c in "AB":
        assert u[c] == {(0, 4, "B"): ("Y", 9)} and not v[c]
    case = {
        "path": sample,
        "changed": changed,
        "point_if_three": 9,
        "point_if_two": None,
    }
    data = json.loads((D / "inputs/real.json").read_bytes())
    official = json.loads((D / "inputs/structures.json").read_bytes())
    real = Counter()
    result = {}
    for mode, x in data.items():
        swapped, starts, _, _ = compare(x, real)
        assert starts == [r[:3] for r in official[mode]["centers"]]
        result[mode] = swapped
    assert (real["selected"], real["core_changed_at_original_start"]) == (43, 3)
    generated = Counter()
    for x, _, _ in random_inputs():
        compare(x, generated)
    assert generated["chains"] == 10000
    print("real", dict(real), "generated", dict(generated))
    dump(
        HERE / "bounds.json",
        {
            "columns": ["s", "d", "g", "pair_d", "pair_g"],
            "illustration": case,
            "real": real,
            "changes": result,
            "generated": generated,
        },
    )


if __name__ == "__main__":
    main()
