"""Step 6 cross-checks. Re-use the actual project center, never as a point oracle.
A second reading of K1–6, exhaustive conditional classes and prefix-preserving cuts.
"""

import json
from collections import Counter
from datetime import UTC, datetime, timedelta
from itertools import pairwise, product

from ablation import conditional as varied
from verify import (
    HERE,
    SETTINGS,
    D,
    N,
    Replay,
    ask,
    check_files,
    dump,
    issued,
    random_inputs,
    read,
    short,
    write,
)

from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus

CLOCK = [datetime(2000, 1, 1, tzinfo=UTC) + timedelta(minutes=i) for i in range(160)]


def parts(x):
    return [
        Segment(
            i,
            "geometry",
            i,
            i + 1,
            i,
            i + 1,
            CLOCK[i],
            CLOCK[i + 1],
            a,
            b,
            l,
            h,
            1 if b > a else -1,
            CLOCK[i + 2],
        )
        for i, (a, b, l, h) in enumerate(x)
    ]


def exit_side(row, d, g):
    a, b, lo, hi = row
    if b > a and b > g and lo <= g:
        return "B"
    if b < a and b < d and hi >= d:
        return "S"
    return None


def shorter(c, x, cs):
    output = {}
    for z in cs:
        s, d, g = z.start, z.low, z.high
        bound = s + 3
        e = z.terminal if z.closed else len(x) - 1
        if e < bound:
            continue
        if z.closed:
            side = "B" if x[e][1] > x[e][0] else "S"
            value = ("Y", x[e + 1][2 if side == "B" else 3])
        else:
            side = exit_side(x[e], d, g)
            if side is None:
                continue
            value = ("P", None)
        if c == "B" and any(exit_side(r, d, g) == side for r in x[bound:e]):
            continue
        output[s, e, side] = value
    return output


def check_path(x, stats, each=True):
    ss = parts(x)
    for n in range(len(x) + 1) if each else [len(x)]:
        t = x[:n]
        cs = scan_zhongshus(ss[:n]).centers
        stats["snapshots"] += 1
        stats["questions_per_candidate"] += issued(n)
        for c in "AB":
            ref = ask("third", c, t)
            test = shorter(c, t, cs)
            assert test == ref, (t, c, test, ref)
            stats[c + "_P"] += sum(z[0] == "P" for z in ref.values())
            stats[c + "_Y"] += sum(z[0] == "Y" for z in ref.values())


def compare(c, k, side, p, x, f):
    # min and max of false < unknown < true implement the given 3-valued tables
    def yes(name, v=True):
        if f[name] is None:
            return 1
        return int(f[name] == v) * 2

    b = side == "B"
    pair = min(yes("trend", "down" if b else "up"), yes("ended"))
    z = f["core"]
    outside = 1 if z is None else (p < z[0] if b else p > z[1]) * 2
    regular = min(pair, outside, yes("div", side))
    if k == 1:
        val = regular
        price = p
    elif len(x) != 2 or (x[0][1] > p) != b:
        return N
    else:
        extreme = x[1][2 if b else 3]
        test = max(yes("osc"), (extreme >= p if b else extreme <= p) * 2)
        other = max(yes("change", side), pair if c == "B" else 0)
        val = max(regular, min(other, test))
        price = extreme if c == "A" else x[1][1]
    return [N, ("M", None), ("Y", price)][min(yes("phase"), val)]


def validate(c, k, side, p, x, f):
    expected = ask("conditional", c, k, side, p, x, f)
    assert compare(c, k, side, p, x, f) == expected, (c, k, side, p, x, f, expected)
    return expected


def supplemental(cases):
    trials = []
    for title, source, changes, row, mutation in [
        ("K1a", "F01", {"trend": None}, None, "ignore_trend"),
        ("K1b", "S04", {"trend": None}, None, "ignore_trend"),
        ("K1c", "S04", {"ended": None}, None, "ignore_ended"),
        ("K1d", "S04", {"core": None}, None, "ignore_outside"),
        ("K2a", "S12", {"trend": None}, None, "no_small"),
        ("K2b", "S12", {}, [15, 8, 8, 15], "strict_hold"),
        ("K2c", "S11", {}, [12, 22, 12, 22], "strict_hold"),
        ("K3", "S12", {"phase": False}, None, "ignore_phase"),
        ("K4", "F06", {"ended": False}, None, "stop_at_unknown"),
    ]:
        z = cases[source]
        f = {**json.loads(z["facts"]), **changes}
        x = json.loads(z["x"])
        if row:
            x[1] = row
        args = int(z["kind"]), z["side"], float(z["p"]), x, f
        for c in "AB":
            old = validate(c, *args)
            alt = (
                ("M", None)
                if mutation == "stop_at_unknown"
                else varied(c, *args, mut=mutation)
            )
            assert old != alt, (title, c, args, old, alt)
            trials.append([title, c, source, short(old), mutation, short(alt)])
    for name, knots, key, alt, change in [
        ("K5a", [10, 16, 12, 20, 17], (0, 3, "B"), "P", "ignore_direction"),
        ("K5b", [10, 16, 12, 20, 17, 24], (0, 4, "B"), "P", "omit_contact"),
        ("K6", [10, 16, 12, 20, 15, 22, 18], (0, 4, "B"), "N", "count_seed"),
    ]:
        x = [[a, b, min(a, b), max(a, b)] for a, b in pairwise(knots)]
        if name.startswith("K5"):
            x[3][2] = 15
        check_path(x, Counter())
        for c in "AB" if name != "K6" else "B":
            val = ask("third", c, x).get(key, N)
            if name == "K5a":
                assert x[3][2] <= 16 < x[3][1] < x[3][0]
            if name == "K5b":
                assert 16 < x[4][2] <= x[4][0] < x[4][1]
            if name == "K6":
                assert x[2][2] <= 16 < x[2][1] and x[3][2] < 16 and x[5][2] > 16
            assert short(val) == ("N" if name.startswith("K5") else "Y@18")
            trials.append([name, c, str(knots), short(val), change, alt])
    write(HERE / "supplement.csv", "test candidate base result variant changed", trials)
    return len(trials)


def finite():
    # All listed fact categories. Up to orientation a conventional core can be
    # inside, on one edge, wholly on either side or absent. The two directions
    # share the same numerical grid. No claim of market attainability is made.
    names = ["trend", "ended", "core", "div", "change", "phase", "osc"]
    ternary = [None, True, False]
    signed = [None, "B", "S", "none"]
    domains = [
        [None, "down", "up", "range"],
        ternary,
        [None, (8, 9), (9, 10), (10, 10), (10, 11), (11, 12), (9, 11)],
        signed,
        signed,
        ternary,
        ternary,
    ]
    results = Counter()
    for side in "BS":
        sign = 1 if side == "B" else -1
        for shape, seq in [
            ("first", []),
            ("break", [10, 16, 9]),
            ("equal", [10, 16, 10]),
            ("holds", [10, 16, 12]),
            ("reversed", [10, 8, 12]),
            ("late", [10, 16, 12, 18, 13]),
            ("internal", [10, 16, 13]),
        ]:
            x = [
                [a, b, min(a, b), max(a, b)]
                for a, b in pairwise(10 + (u - 10) * sign for u in seq)
            ]
            if shape == "internal":
                x[1][2 if side == "B" else 3] = 10 - sign
            k = 1 if shape == "first" else 2
            looked = {}
            for vals in product(*domains):
                f = dict(zip(names, vals))
                a, b = [validate(c, k, side, 10, x, f) for c in "AB"]
                results["calls_per_candidate"] += 1
                results["unequal_state"] += a[0] != b[0]
                results["price_only"] += a[0] == b[0] and a != b
                for i, fact in enumerate(vals):
                    if fact is None:
                        continue
                    before = looked[vals[:i] + (None,) + vals[i + 1 :]]
                    results["fills_checked_per_candidate"] += 1
                    for j, now in enumerate((a, b)):
                        assert before[j][0] == "M" or before[j] == now
                looked[vals] = (a, b)
    return results


def main():
    assert __debug__
    check_files()
    cases = {r["id"]: r for r in read(D / "cases.csv")}
    ans = {"added": supplemental(cases)}
    print("added", ans)
    for group in ["frozen", "fixed_real", "random", "raw_changed"]:
        ans[group] = Counter()
    for z in cases.values():
        x = json.loads(z["x"])
        if z["kind"] == "3":
            check_path(x, ans["frozen"])
        else:
            for c in "AB":
                validate(
                    c,
                    int(z["kind"]),
                    z["side"],
                    float(z["p"]),
                    x,
                    json.loads(z["facts"]),
                )
            ans["frozen"]["conditions"] += 1
    for x in json.loads((D / "inputs/real.json").read_bytes()).values():
        check_path(x, ans["fixed_real"])
    for i, (x, side, f) in enumerate(random_inputs(), 1):
        check_path(x, ans["random"])
        for n in range(len(x) + 1):
            if n == 1:
                continue
            for c in "AB":
                validate(c, 1 if not n else 2, side, x[0][0], x[:n], f)
            ans["random"]["conditions"] += 1
        if i % 2000 == 0:
            print("chains", i)
    rep = Replay()
    for mode in SETTINGS:
        for _, xx, changed in rep.sequence(mode):
            if changed:
                check_path([u[:4] for u in xx], ans["raw_changed"], False)
    ans["fact_grid"] = finite()
    print("cuts", ans)
    dump(HERE / "shorter.json", ans)


if __name__ == "__main__":
    main()
