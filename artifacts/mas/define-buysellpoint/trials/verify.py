"""Independent agreement, fixed-claim extension, boundary witnesses, snapshots and reruns.
It compares the two reviewers' answers; it never defines a buy or sell position.
Run from TDS root with PYTHONPATH=src. All output in this directory.
"""

import csv
import json
import runpy
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from time import monotonic

HERE = Path(__file__).resolve().parent
D = HERE.parent
sys.path.insert(0, str(D / "inputs"))
from randomized import read as random_inputs
from replay import SETTINGS, Replay

N = ("N", None)
RULE, TEST = (
    runpy.run_path(str(HERE / "data" / ("from_" + v + ".py"))) for v in ("rule", "test")
)


def short(val):
    k, p = val
    return k if k != "Y" else f"Y@{p:g}"


def read(p):
    with p.open(newline="") as f:
        return list(csv.DictReader(f))


def dump(p, x):
    p.write_text(json.dumps(x, ensure_ascii=False, indent=1) + "\n")


def write(p, fields, rows):
    with p.open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(fields.split())
        w.writerows(rows)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check_files():
    for name in ("before-proposals.sha256", "before-trials.sha256"):
        for line in (D / name).read_text().splitlines():
            sha, rel = line.split("  ", 1)
            assert sha == digest(D / rel), (name, rel)
    for f in (RULE, TEST):
        assert all(callable(f[name]) for name in ("third", "conditional", "locate"))


def ask(fn, *args):
    u = RULE[fn](*args)
    v = TEST[fn](*args)
    if u != v:
        ex = {"name": fn, "args": args, "rule": repr(u), "test": repr(v)}
        dump(D / "build" / "latest-program-difference.json", ex)
        raise AssertionError((fn, args[:3], u, v))
    if fn == "third":
        x = args[1]
        assert isinstance(u, dict)
        for (s, e, side), a in u.items():
            assert 0 <= s <= e - 2 and 2 <= e < len(x) and side in ("B", "S")
            assert len(a) == 2 and isinstance(a, tuple)
            if a[0] == "P":
                assert e == len(x) - 1 and a[1] is None
            else:
                assert (
                    a[0] == "Y"
                    and e + 1 < len(x)
                    and x[e + 1][2] <= a[1] <= x[e + 1][3]
                )
    if fn == "conditional":
        assert isinstance(u, tuple) and len(u) == 2
        assert (u[0] == "Y" and u[1] is not None) or u in [N, ("M", None)]
    return u


def core(x, s):
    return max(t[2] for t in x[s : s + 3]), min(t[3] for t in x[s : s + 3])


def continuations(cand, x, key):
    s, e, side = key
    d, g = core(x, s)
    b = x[e][1]
    assert e + 1 == len(x) and d <= g
    zero = (g + b) / 2 if side == "B" else (d + b) / 2
    other = d - 1 if side == "B" else g + 1
    cases = []
    for p, expected in ((zero, "Y"), (other, "N")):
        assert (b - p) * (b - x[e][0]) > 0
        extra = [b, p, min(b, p), max(b, p)]
        y = ask("third", cand, x + [extra]).get(key, N)
        assert y[0] == expected, (cand, key, x, extra, y, expected)
        cases.append([extra, short(y)])
    return cases


def reverse(x):
    return [[-a, -b, -h, -l] for a, b, l, h in x]


def assert_mirror(cand, x, verdicts):
    signs = {"B": "S", "S": "B"}
    mirror = ask("third", cand, reverse(x))
    expected = {
        (s, e, signs[u]): (v[0], None if v[1] is None else -v[1])
        for (s, e, u), v in verdicts.items()
    }
    assert expected == mirror, (cand, x, expected, mirror)


def compare_issued(prev, after, length):
    # All old N are implicit. Every nontrivial change must have a key in one of the two maps.
    for key in sorted(set(prev) | set(after)):
        if key[1] >= length:
            continue
        a, b = prev.get(key, N), after.get(key, N)
        if a != b and a[0] != "P":
            yield key, a, b


def issued(n):
    # Two sides for every e and s <= e-2.
    return (n - 1) * (n - 2) if n >= 3 else 0


def collect(q, v, mult=1):
    y = sum(a[0] == "Y" for a in v.values())
    q["snapshots"] += mult
    q["Y"] += y * mult
    q["P"] += (len(v) - y) * mult


def complete(q):
    q["N"] = q["queries"] - q["Y"] - q["P"]
    assert q["N"] >= 0
    return dict(q)


def check_cases():
    details = []
    anchors = []
    data = json.loads((D / "inputs" / "synthetic-anchors.json").read_bytes())
    summary = {
        c: {r: Counter() for r in ("check", "owner", "anchors", "probe", "open")}
        for c in "AB"
    }
    for z in read(D / "cases.csv"):
        x = json.loads(z["x"])
        k = int(z["kind"])
        p = float(z["p"])
        answers = []
        for c in "AB":
            if k == 3:
                key = (int(z["s"]), int(z["e"]), z["side"])
                results = ask("third", c, x)
                assert_mirror(c, x, results)
                val = results.get(key, N)
                if val[0] == "P":
                    continuations(c, x, key)
            else:
                val = ask("conditional", c, k, z["side"], p, x, json.loads(z["facts"]))
            answers.append(short(val))
            if z["id"] in data and val[0] == "Y":
                a = data[z["id"]]
                m, v = ask("locate", c, k, z["side"], x[a["q"]], a["order"])
                assert v == val[1] and [m, v] in a["order"]
                anchors.append(
                    [c, z["id"], m, v, a["order"][-1][0], max(a["evidence"])]
                )
            score = summary[c][z["rank"]]
            score["observations"] += 1
            score["listed" if short(val) in z["answer"].split("|") else "other"] += 1
        details.append([z["id"], k, z["rank"], z["answer"], *answers, z["source"]])
    write(HERE / "outcomes.csv", "case kind rank comparison A B source", details)
    write(
        HERE / "coordinates.csv", "candidate case location price end evidence", anchors
    )
    for c, i in zip("AB", (4, 5)):
        summary[c]["mismatches"] = [
            r[0]
            for r in details
            if r[2] in ("check", "owner", "anchors") and r[i] != r[3]
        ]
        summary[c]["out_of_readings"] = [
            r[0] for r in details if r[2] == "open" and r[i] not in r[3].split("|")
        ]
    return summary


class Fixed:
    def __init__(self):
        self.v = {c: Counter() for c in "AB"}
        self.diff = Counter()
        self.witness = {}

    def run(self, x, side=None, f=None):
        old = {c: {} for c in "AB"}
        for n in range(len(x) + 1):
            t = x[:n]
            now = {}
            other = {}
            for c in "AB":
                q = self.v[c]
                v = now[c] = ask("third", c, t)
                collect(q, v)
                q["queries"] += issued(n)
                q["old_compared"] += issued(n - 1)
                if n:
                    assert not list(compare_issued(old[c], v, n - 1)), (c, t, old[c], v)
                for key, a in v.items():
                    if a[0] == "P":
                        options = continuations(c, t, key)
                        size = key[1] - key[0]
                        label = (c, key[2], "third" if size == 2 else "later")
                        q["pairs_of_witnesses"] += 1
                        self.witness.setdefault(
                            "/".join(label),
                            {"x": t, "key": key, "continuations": options},
                        )
                if n == len(x):
                    assert_mirror(c, t, v)
                if side is not None and (n == 0 or n >= 2):
                    k = 1 if n == 0 else 2
                    a = other[c] = ask("conditional", c, k, side, x[0][0], t, f)
                    q[f"type_{k}_{a[0]}"] += 1
            self.diff["answers"] += sum(
                now["A"].get(z, N) != now["B"].get(z, N)
                for z in set(now["A"]) | set(now["B"])
            )
            self.diff["chains_finished_differently"] += (
                n == len(x) and now["A"] != now["B"]
            )
            if other:
                self.diff[f"conditional_{k}"] += other["A"] != other["B"]
            old = now

    def done(self):
        for q in self.v.values():
            assert q["P"] == q["pairs_of_witnesses"]
            complete(q)
        return {
            "programs": self.v,
            "between_candidates": self.diff,
            "witnesses": self.witness,
        }


def raw_replay():
    r = Replay()
    stats = {}
    diffs = []
    snapshots = {}
    for mode in SETTINGS:
        old = {c: {} for c in "AB"}
        before = []
        for c in "AB":
            stats[mode + "/" + c] = Counter()
        for n, xx, changed in r.sequence(mode):
            same = not changed or [a[:4] for a in before] == [a[:4] for a in xx]
            x = [a[:4] for a in xx] if not same else None
            for c in "AB":
                q = stats[mode + "/" + c]
                prior = old[c]
                if same:
                    answer = prior
                    q["same_prices"] += 1
                else:
                    q["distinct_steps"] += 1
                    answer = ask("third", c, x)
                    for key, a in answer.items():
                        if a[0] == "P":
                            continuations(c, x, key)
                    lost = 0
                    for key, a, b in compare_issued(prior, answer, len(before)):
                        assert before[: min(len(before), len(xx))] != xx[
                            : len(before)
                        ] or len(xx) < len(before)
                        assert len(xx) < len(before) or any(
                            u[:4] != v[:4] for u, v in zip(before, xx)
                        )
                        how = a[0] + "->" + (b[0] if key[1] < len(xx) else "absent")
                        q["changed_" + how] += 1
                        diffs.append(
                            [
                                mode,
                                c,
                                n,
                                *key,
                                short(a),
                                short(b) if key[1] < len(xx) else "absent",
                                len(before),
                                len(xx),
                            ]
                        )
                        lost += 1
                    q["steps_changed"] += bool(lost)
                collect(q, answer)
                q["queries"] += issued(len(xx))
                q["old_comparable"] += issued(min(len(before), len(xx)))
                q["old_no_longer_asked"] += max(
                    issued(len(before)) - issued(len(xx)), 0
                )
                old[c] = answer
            before = xx
        snapshots[mode] = {
            c: [[s, e, side, short(val)] for (s, e, side), val in sorted(v.items())]
            for c, v in old.items()
        }
        for c in "AB":
            assert old[c] == ask("third", c, [a[:4] for a in before])
            complete(stats[mode + "/" + c])
    write(
        HERE / "raw-changes.csv",
        "mode candidate n s e side previous new old_nseg new_nseg",
        diffs,
    )
    summary = {
        c: sum((v for k, v in stats.items() if k.endswith(c)), Counter()) for c in "AB"
    }
    assert all(v["snapshots"] == 40240 for v in summary.values())
    return {"by_mode": stats, "sum": summary, "final": snapshots}


def main(smoke):
    assert __debug__
    check_files()
    start = monotonic()
    report = {"case": check_cases()}
    print("cases", report["case"], flush=True)
    f = Fixed()
    for path in json.loads((D / "inputs" / "real.json").read_bytes()).values():
        f.run(path)
    report["fixed"] = f.done()
    print("real", f.v, flush=True)
    f = Fixed()
    for i, (x, side, facts) in enumerate(random_inputs(), 1):
        f.run(x, side, facts)
        if smoke and i == 50:
            break
        if i % 2000 == 0:
            print(i, round(monotonic() - start, 1), flush=True)
    report["synthetic"] = f.done()
    print("generated", f.v, f.diff)
    if not smoke:
        assert i == 10000
        report["rolling"] = raw_replay()
        print("rolling", report["rolling"]["sum"])
        dump(HERE / "verification.json", report)
    print("done", round(monotonic() - start, 1))


if __name__ == "__main__":
    main("--smoke" in sys.argv)
