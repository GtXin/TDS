"""Track both point labels from raw prefixes, independently of the WX022 diagnostic.
Count a label by mode, side, raw row and price. Keep the owner, source and clocks apart.
The two independent third/locate functions must agree before any answer is recorded.
"""

import json
from collections import Counter, defaultdict
from itertools import pairwise
from statistics import median

from verify import HERE, SETTINGS, D, N, Replay, ask, check_files, core, dump, write


def sampled_points(r, mode, n, x, counts, candidate):
    bm = mode.split("/")[0]
    knots = r.route(bm, r.latest(bm, n))
    events = {}
    for (s, e, side), (yes, p) in sorted(
        ask("third", candidate, [k[:4] for k in x]).items()
    ):
        if yes != "Y":
            continue
        q = e + 1
        row = x[q]
        order = [[r.fx[i][1], r.fx[i][0]] for i in knots[row[9] : row[10] + 1]]
        assert order[0] == [row[4], row[0]] and order[-1] == [row[5], row[1]]
        assert all(a[0] < b[0] for a, b in pairwise(order))
        pos, value = ask("locate", candidate, 3, side, row[:4], order)
        anchors = row[6 if side == "B" else 7]
        assert pos == anchors[-1] and value == p and [pos, p] in order
        ev = max(t[8] for t in x[s : q + 1])
        assert pos <= row[5] <= ev < n
        d, g = core(x, s)
        vis = (side, pos, p)
        assert vis not in events
        assert e - s >= 3 and (p > g if side == "B" else p < d)
        events[vis] = (s, e, q, d, g, x[s][4], x[e][4], row[4], row[5], ev)
        counts["locate_calls"] += 1
        counts["ties"] += len(anchors) > 1
    return events


def survey(r, mode, c, diagnostic):
    prev = {}
    seen = defaultdict(list)
    owners = defaultdict(list)
    transitions = []
    counts = Counter()
    old = []
    for n, x, changed in r.sequence(mode):
        counts["screens"] += 1
        if changed:
            now = sampled_points(r, mode, n, x, counts, c)
            if c == "A":
                assert len(now) == len(
                    [a for a in diagnostic[n] if a[3][1] - a[3][0] >= 3]
                )
            minus = prev.keys() - now.keys()
            shared = prev.keys() & now.keys()
            if minus:
                assert len(x) < len(old) or any(u[:8] != v[:8] for u, v in zip(old, x))
            for vis in sorted(minus):
                transitions.append([mode, c, n, "lost", *vis, *prev[vis]])
                counts["lost"] += 1
            for vis in sorted(now):
                owner = now[vis]
                if vis not in shared:
                    action = "back" if seen[vis] else "new"
                    counts[action] += 1
                    counts["appeared"] += 1
                    counts["interior_at_appearance"] += vis[1] != owner[-2]
                    seen[vis].append(n)
                    owners[vis + owner[:-1]].append(n)
                    transitions.append([mode, c, n, action, *vis, *owner])
                elif owner[:-1] != prev[vis][:-1]:
                    counts["owner_change"] += 1
                    if prev[vis][:-2] == owner[:-2]:
                        counts["q_end_alone"] += 1
                    owners[vis + owner[:-1]].append(n)
                    transitions.append([mode, c, n, "changed", *vis, *owner])
            old = x
            prev = now
        counts["screen_Y"] += len(prev)
    last = []
    for vis, owner in sorted(prev.items()):
        fst = seen[vis][0]
        fs = owners[vis + owner[:-1]][0]
        counts["final_" + vis[0]] += 1
        counts["final_interior"] += vis[1] != owner[-2]
        counts["earlier_than_last_evidence"] += fst - 1 < owner[-1]
        counts["later_than_last_evidence"] += fst - 1 > owner[-1]
        counts["shape_earlier_than_last_evidence"] += fs - 1 < owner[-1]
        last.append(
            [mode, c, *vis, *owner, fst, fs, fst - 1 - vis[1], fst - 1 - owner[-1]]
        )
    counts["final"] = len(last)
    assert counts["appeared"] - counts["lost"] == counts["final"]
    assert counts["new"] == len(seen)
    return counts, transitions, last


def trials():
    facts = {
        "trend": "down",
        "core": [13, 16],
        "ended": True,
        "phase": True,
        "osc": False,
        "div": "B",
        "change": "none",
    }
    x = [[8, 20, 8, 20], [20, 18, 17, 20]]
    order = [[1, 20], [1.25, 17], [1.5, 19], [2, 18]]
    for c in "AB":
        assert ask("conditional", c, 2, "B", 8, x, facts) == (
            "Y",
            17 if c == "A" else 18,
        )
        assert ask("locate", c, 2, "B", x[1], order) == (
            (1.25, 17) if c == "A" else (2, 18)
        )
        for side, k, pr in [("B", 3, 17), ("S", 3, -17)]:
            z = 1 if side == "B" else -1
            same = [[1, 20 * z], [1.25, 17 * z], [1.5, 19 * z], [2, 17 * z]]
            row = [20, 17, 17, 20] if z > 0 else [-20, -17, -20, -17]
            assert ask("locate", c, k, side, row, same) == (2, pr)
        path = json.loads((D / "inputs/real.json").read_bytes())["weak/strong"]
        key = (75, 78, "B")
        assert ask("third", c, path)[key] == ("P", None)
        assert core(path, 75) == (3055, 3097)
        for p, y in [(3100, ("Y", 3100)), (3097, N)]:
            assert ask("third", c, path + [[3230, p, p, 3230]]).get(key, N) == y
        chain = [18, 12, 16, 13, 20, 15, 22, 18]
        query = [[a, b, min(a, b), max(a, b)] for a, b in pairwise(chain)]
        assert ask("third", c, query).get((0, 5, "B"), N) == (
            ("Y", 18) if c == "A" else N
        )


def main():
    assert __debug__
    check_files()
    trials()
    rep = Replay()
    reference = json.loads((HERE / "visibility.json").read_bytes())["settings"]
    verified = json.loads((HERE / "verification.json").read_bytes())["rolling"][
        "by_mode"
    ]
    grouped = {}
    events = []
    last = []
    for mode in SETTINGS:
        diag = {}
        change = {t[0]: t[-1] for t in reference[mode]["history"]}
        active = []
        for n in range(1, rep.raw + 1):
            active = change.get(n, active)
            diag[n] = active
        for c in "AB":
            counts, h, f = survey(rep, mode, c, diag)
            assert counts["screen_Y"] == verified[mode + "/" + c]["Y"]
            grouped[mode + "/" + c] = counts
            events.extend(h)
            last.extend(f)
    write(
        HERE / "label-events.csv",
        "mode candidate n event side anchor price s e q D G s_begin e_begin q_begin q_end ev",
        events,
    )
    write(
        HERE / "labels-final.csv",
        "mode candidate side anchor price s e q D G s_begin e_begin q_begin q_end ev first_n full_n delay from_evidence",
        last,
    )
    totals = {}
    for c in "AB":
        tot = sum((v for k, v in grouped.items() if k.endswith(c)), Counter())
        delays = [r[-2] for r in last if r[1] == c]
        tot["delay"] = [min(delays), median(delays), max(delays)]
        totals[c] = tot
        print(c, dict(tot))
    dump(HERE / "labels.json", {"aggregate": totals, "settings": grouped})


if __name__ == "__main__":
    main()
