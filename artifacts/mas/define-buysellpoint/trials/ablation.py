"""Additional mechanism checks. Perturb ONE condition of the independently written proposals.
This comparison does not select a winner. Variants are not supplied to programmers or reviewers.
"""

import csv
import json
import runpy
import sys
from collections import Counter, defaultdict
from pathlib import Path

D = Path(__file__).resolve().parents[1]
T = D / "trials"
sys.path.insert(0, str(D / "inputs"))
from randomized import read as sample

N = ("N", None)
P = ("P", None)
NO, UK, YES = 0, 1, 2


def fact(x, y=True):
    return UK if x is None else (YES if x == y else NO)


def conditional(c, k, side, p, x, f, mut=""):
    buy = side == "B"
    z = f["core"]
    trend = fact(f["trend"], "down" if buy else "up")
    ended = fact(f["ended"])
    outside = UK if z is None else fact(p < z[0] if buy else p > z[1])
    div = fact(f["div"], side)
    phase = fact(f["phase"])
    small = fact(f["change"], side)
    if mut == "ignore_trend":
        trend = YES
    if mut == "ignore_ended":
        ended = YES
    if mut == "ignore_outside":
        outside = YES
    if mut == "ignore_div":
        div = YES
    if mut == "ignore_phase":
        phase = YES
    if mut == "no_small":
        small = NO
    if mut == "inclusive_core" and z is not None:
        outside = fact(p <= z[0] if buy else p >= z[1])
    ordinary = min(trend, ended, outside, div)
    if k == 1:
        value = min(phase, ordinary)
        level = p
    else:
        length = fact(len(x) == 2 or (mut == "later_retests" and len(x) % 2 == 0))
        direction = fact(((x[0][1] > p) == buy) or mut == "ignore_direction")
        extreme = x[-1][2 if buy else 3]
        limit = x[-1][1] if mut == "end_for_break" else extreme
        no_break = fact(limit >= p if buy else limit <= p)
        if mut == "strict_hold":
            no_break = fact(limit > p if buy else limit < p)
        osc = fact(f["osc"])
        if mut == "ignore_osc":
            osc = NO
        if mut == "ignore_hold":
            no_break = NO
        shape = max(no_break, osc)
        if mut == "no_limit":
            shape = YES
        gateway = small if c == "A" else max(min(trend, ended), small)
        if mut == "ordinary_only":
            gateway = NO
        if mut == "trend_end_also":
            gateway = max(min(trend, ended), small)
        if mut == "no_trend_end":
            gateway = small
        if mut == "all_need_shape":
            ordinary = min(ordinary, shape)
        if mut == "drop_ordinary":
            ordinary = NO
        value = min(length, direction, phase, max(ordinary, min(gateway, shape)))
        use_extreme = (c == "A") != (mut == "switch_price")
        level = extreme if use_extreme else x[-1][1]
    return (("N", None), ("M" if mut != "unknown_false" else "N", None), ("Y", level))[
        value
    ]


def zones(x):
    """Per-start features. On each seed record all departures even after the ordinary ending."""
    rows = []
    n = len(x)
    for s in range(n - 2):
        d = max(a[2] for a in x[s : s + 3])
        g = min(a[3] for a in x[s : s + 3])
        if d > g:
            continue
        tries = []
        end = n
        for e in range(s + 2, n):
            a, b, l, h = x[e]
            side = "B" if b > a else "S"
            edge = g if side == "B" else d
            step = 1 if side == "B" else -1
            touch = l <= g and h >= d
            over = (b - edge) * step > 0
            q = x[e + 1] if e + 1 < n else None
            level = None if q is None else q[2 if side == "B" else 3]
            gap = None if level is None else (level - edge) * step
            if touch and over and gap is not None and gap > 0:
                end = min(end, e)
            tries.append((e, side, touch, over, level, gap, step, edge))
        rows.append((s, d, g, end, tries))
    return rows


def third(c, x, zz, mut=""):
    """Keep the prescribed center list except when explicitly perturbing an inherited choice."""
    output = {}
    left = 0
    for s, d, g, end, tries in zz:
        if (s < left and mut != "all_origins") or (
            mut == "exclude_singleton" and d == g
        ):
            continue
        left = end + 1
        seen = set()
        for e, side, touch, over, level, gap, step, edge in tries:
            if e > end and mut != "reuse":
                break
            if e == s + 2 and mut not in ("allow_four", "count_seed"):
                continue
            if not touch and mut != "omit_contact":
                continue
            if not over and mut not in ("omit_exit_all", "omit_exit_if_complete"):
                continue
            if not over and level is None and mut == "omit_exit_if_complete":
                continue
            prior = bool(seen) if mut == "first_any" else side in seen
            seen.add(side)
            if e == s + 2 and mut == "count_seed":
                continue
            if prior and (
                (c == "B" and mut != "retry") or mut in ("first_side", "first_any")
            ):
                continue
            if level is None:
                if mut != "missing_no":
                    output[s, e, side] = P
                continue
            if mut == "use_end_instead":
                gap = (x[e + 1][1] - edge) * step
            passes = gap >= 0 if mut == "include_edge" else gap > 0
            if mut == "ignore_return":
                passes = True
            if mut == "skip_return" and not passes:
                for j in range(e + 3, len(x), 2):
                    p = x[j][2 if side == "B" else 3]
                    if (p - edge) * step > 0:
                        passes = True
                        level = p
                        break
            if passes:
                output[s, e, side] = (
                    "Y",
                    x[e + 1][1] if mut == "point_at_end" else level,
                )
    return output


def cond_variants(c, k):
    names = [
        "ignore_trend",
        "ignore_ended",
        "ignore_outside",
        "ignore_div",
        "ignore_phase",
        "inclusive_core",
        "unknown_false",
    ]
    if k == 2:
        names.extend(
            [
                "ordinary_only",
                "no_small",
                "later_retests",
                "ignore_direction",
                "end_for_break",
                "strict_hold",
                "ignore_osc",
                "ignore_hold",
                "no_limit",
                "all_need_shape",
                "switch_price",
                "drop_ordinary",
                "trend_end_also" if c == "A" else "no_trend_end",
            ]
        )
    return names


def third_variants(c):
    vs = [
        "all_origins",
        "exclude_singleton",
        "reuse",
        "allow_four",
        "omit_contact",
        "omit_exit_all",
        "omit_exit_if_complete",
        "include_edge",
        "use_end_instead",
        "ignore_return",
        "skip_return",
        "point_at_end",
        "missing_no",
    ]
    return vs + (
        ["retry", "count_seed", "first_any"]
        if c == "B"
        else ["first_side", "first_any"]
    )


def read(p):
    with p.open(newline="") as f:
        return list(csv.DictReader(f))


def fact_grid():
    # All good except one false or missing primitive. Tests independent supplied facts,
    # including combinations whose occurrence as market structures is not established.
    base = {
        "trend": "down",
        "core": [13, 16],
        "ended": True,
        "div": "B",
        "change": "none",
        "phase": True,
        "osc": False,
    }
    x = [[8, 20, 8, 20], [20, 17, 17, 20]]
    # For the second class make the non-break and oscillation alternatives false,
    # so only the placement of p in the regular branch is under test.
    yield (
        "J2_border_B",
        (2, "B", 8, [[8, 12, 8, 12], [12, 7, 7, 12]], {**base, "core": [8, 16]}),
    )
    yield (
        "J2_border_S",
        (
            2,
            "S",
            22,
            [[22, 18, 18, 22], [18, 23, 18, 23]],
            {**base, "core": [14, 22], "trend": "up", "div": "S"},
        ),
    )
    for k in (1, 2):
        for name, bad in {
            "trend": "range",
            "core": [7, 13],
            "ended": False,
            "div": "none",
            "phase": False,
        }.items():
            for negative in (bad, None):
                yield (
                    f"J{k}_{name}_{'absent' if negative is None else 'neg'}",
                    (k, "B", 8, [] if k == 1 else x, {**base, name: negative}),
                )


def altered_only(x, yes, no):
    return {k: [v, no.get(k, N)] for k, v in yes.items() if v != no.get(k, N)} | {
        k: [N, v] for k, v in no.items() if k not in yes
    }


class Check:
    def __init__(self, independent):
        self.results = defaultdict(Counter)
        self.first = {}
        self.official = independent

    def cond(self, kind, idx, params):
        k = params[0]
        for c in "AB":
            base = conditional(c, *params)
            if self.official:
                assert base == self.official["conditional"](c, *params), (
                    c,
                    idx,
                    params,
                    base,
                )
            for name in cond_variants(c, k):
                key = (kind, c, str(k), name)
                stat = self.results[key]
                stat["examined"] += 1
                other = conditional(c, *params, mut=name)
                if base != other:
                    stat["different"] += 1
                    stat["state" if base[0] != other[0] else "price"] += 1
                    self.first.setdefault("/".join(key), [idx, base, other])

    def path(self, kind, idx, x):
        z = zones(x)
        for c in "AB":
            base = third(c, x, z)
            if self.official:
                assert base == self.official["third"](c, x), (
                    c,
                    idx,
                    x,
                    base,
                    self.official["third"](c, x),
                )
            for name in third_variants(c):
                key = (kind, c, "3", name)
                stat = self.results[key]
                stat["examined"] += 1
                other = third(c, x, z, name)
                if base == other:
                    continue
                stat["different"] += 1
                diff = altered_only(x, base, other)
                stat["changes"] += len(diff)
                for a, b in diff.values():
                    stat["state" if a[0] != b[0] else "price"] += 1
                t = next(iter(diff))
                self.first.setdefault("/".join(key), [idx, t, *diff[t]])

    def save(self):
        with (T / "effects.csv").open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(
                [
                    "sample",
                    "candidate",
                    "kind",
                    "change",
                    "inputs",
                    "inputs_affected",
                    "states_changed",
                    "price_only",
                ]
            )
            for key, q in sorted(self.results.items()):
                w.writerow(
                    [*key, q["examined"], q["different"], q["state"], q["price"]]
                )
        (T / "witnesses.json").write_text(json.dumps(self.first, indent=1) + "\n")
        print("groups", len(self.results), "nonempty", len(self.first))
        print(
            "untouched on random",
            [
                "/".join(k[1:])
                for k, v in self.results.items()
                if k[0] == "random" and not v["different"]
            ],
        )


def run():
    assert __debug__
    independent = runpy.run_path(str(T / "data" / "from_rule.py"))
    ch = Check(independent)
    for a in read(D / "cases.csv"):
        x = json.loads(a["x"])
        if a["kind"] == "3":
            ch.path("fixed", a["id"], x)
        else:
            ch.cond(
                "fixed",
                a["id"],
                (int(a["kind"]), a["side"], float(a["p"]), x, json.loads(a["facts"])),
            )
    for ref, v in fact_grid():
        ch.cond("added", ref, v)
    for name, x in json.loads((D / "inputs" / "real.json").read_bytes()).items():
        ch.path("real", name, x)
    for i, (x, side, f) in enumerate(sample(), 1):
        ch.path("random", i, x)
        ch.cond("random", i, (1, side, x[0][0], [], f))
        ch.cond("random", i, (2, side, x[0][0], x[:2], f))
        if i % 2000 == 0:
            print("tested", i, flush=True)
    ch.save()


if __name__ == "__main__":
    run()
