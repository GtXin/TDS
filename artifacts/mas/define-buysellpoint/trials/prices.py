"""Additional boundary test. The frozen contract permits any finite decimals.
Compare with the hypothetical restriction that the next segment has integer prices.
This cannot change any original verdict. The integer restriction is not a market claim.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "inputs"))
from collections import Counter
from fractions import Fraction

from check_direct import from_raw
from prefixes import raw_source
from replay import unpack
from verify import (
    HERE,
    SETTINGS,
    D,
    N,
    Replay,
    ask,
    check_files,
    core,
    dump,
    random_inputs,
)


def return_to(x, name, key, z):
    b = x[-1][1]
    assert (b - z) * (b - x[-1][0]) > 0
    extra = [b, z, min(b, z), max(b, z)]
    return ask("third", name, x + [extra]).get(key, N)


class Ledger:
    def __init__(self):
        self.counts = Counter()
        self.example = {}
        self.adjacent = []

    def probe(self, ref, x):
        self.counts["snapshots"] += 1
        answers = {k: ask("third", k, x) for k in "AB"}
        assert answers["B"].items() <= answers["A"].items()
        for name, table in answers.items():
            open_keys = [key for key, value in table.items() if value[0] == "P"]
            assert len(open_keys) <= 1
            if not open_keys:
                continue
            (key,) = open_keys
            s, e, side = key
            assert e == len(x) - 1
            d, g = core(x, s)
            b = x[e][1]
            h = g if side == "B" else d
            coef = 1 if side == "B" else -1
            assert int(b) == b and int(h) == h
            gap = coef * (int(b) - int(h))
            assert gap >= 1
            mid = Fraction(int(h) + int(b), 2)
            step = int(b) - coef
            assert return_to(x, name, key, mid) == ("Y", mid)
            assert return_to(x, name, key, h) == N
            assert return_to(x, name, key, step) == (N if gap == 1 else ("Y", step))
            group = name + ("_adjacent" if gap == 1 else "_room")
            self.counts[name + "_P"] += 1
            self.counts[group] += 1
            if gap == 1:
                self.adjacent.append((name, *ref, s, e, side, tuple(x[-1]), (d, g)))
            self.counts[group + "_" + side] += 1
            self.counts[name + "_midpoint_fractional"] += int(mid.denominator != 1)
            self.example.setdefault(
                group + "_" + side,
                {
                    "ref": ref,
                    "question": key,
                    "terminal": x[-1],
                    "core": [d, g],
                    "midpoint": str(mid),
                    "integer": step,
                },
            )

    def finish(self, ref):
        assert self.counts["snapshots"] == ref["A"]["snapshots"]
        for k in "AB":
            assert (
                self.counts[k + "_P"]
                == ref[k]["P"]
                == self.counts[k + "_room"] + self.counts[k + "_adjacent"]
            )
        print(self.counts, flush=True)
        return {"counts": self.counts, "examples": self.example}


def check_adjacent(adjacent, inputs):
    """Recompute this whole run of one-unit gaps and the two adjacent prefixes from bars."""
    by_mode = {"weak/strong": (48, 51), "weak/weak": (53, 56)}
    assert set(adjacent) == {
        (c, mode, n, s, e, "S", (2803, 2735, 2735, 2803), (2736, 2789))
        for c in "AB"
        for mode, (s, e) in by_mode.items()
        for n in range(6650, 6667)
    }
    raw = raw_source()
    before = {
        int(n)
        for nm in ("direct", "supplement", "events-direct", "answer-events")
        for n in unpack(D / "inputs" / (nm + ".json.gz"))
    }
    sizes = set(range(6649, 6668))
    assert len(before) == 122
    rows = []
    for n in sorted(sizes):
        actual = from_raw(raw, n)
        for mode in SETTINGS:
            assert actual[mode] == inputs.at(mode, n)
        item = [n]
        for mode, (s, e) in by_mode.items():
            x = actual[mode]
            if n in range(6650, 6667):
                assert x[e][4:6] == [6544, 6604]
            for c in "AB":
                verdict = ask("third", c, [a[:4] for a in x]).get((s, e, "S"), N)
                assert (verdict[0] == "P") == (n in range(6650, 6667))
                item.append([mode, c, len(x), verdict])
        rows.append(item)
    print(
        "New direct check, combined",
        len(sizes - before),
        len(sizes | before),
        flush=True,
    )
    return {
        "cutoffs": rows,
        "previous": len(before),
        "new": len(sizes - before),
        "total": len(before | sizes),
    }


def main():
    assert __debug__
    check_files()
    ref = json.loads((HERE / "verification.json").read_bytes())
    out = {}
    r = Ledger()
    for i, (x, _, _) in enumerate(random_inputs(), 1):
        for n in range(len(x) + 1):
            r.probe([i, n], x[:n])
    out["synthetic"] = r.finish(ref["synthetic"]["programs"])
    r = Ledger()
    for mode, x in json.loads((D / "inputs" / "real.json").read_bytes()).items():
        for n in range(len(x) + 1):
            r.probe([mode, n], x[:n])
    out["fixed"] = r.finish(ref["fixed"]["programs"])
    r = Ledger()
    inputs = Replay()
    for mode in SETTINGS:
        for n, xx, _ in inputs.sequence(mode):
            r.probe([mode, n], [row[:4] for row in xx])
    out["rolling"] = r.finish(ref["rolling"]["sum"])
    out["rolling"]["observed"] = r.adjacent
    out["rolling"]["direct"] = check_adjacent(r.adjacent, inputs)
    dump(HERE / "prices.json", out)


if __name__ == "__main__":
    main()
