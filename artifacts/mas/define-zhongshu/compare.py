"""Compare the coordinator's program with the data reviewer's, on random lists and on the real chart."""
import json
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "data_reviewer"), "."]
from api2 import centers  # noqa: E402
from variant import variant, walk  # noqa: E402
from real import MODES, load  # noqa: E402
from chanlab.algo._zhongshu_scan import scan_zhongshus  # noqa: E402


def theirs(p):
    keys = ("first", "last", "leave", "ret", "zd", "zg", "state")
    return [tuple(z.values()) if isinstance(z, dict) else tuple(z) for z in centers(p)], keys


def mine(p):
    out = []
    for z in variant(p):
        last = z["last"] if z["last"] is not None else len(p) - 1
        out.append((z["first"], last, z["leave"], z["ret"], z["zd"], z["zg"], z["state"]))
    return out


rng, bad = random.Random(2026), 0
for t in range(10000):
    p = walk(rng, rng.randint(3, 40), t % 2)
    a, b = mine(p), theirs(p)[0]
    if a != b:
        bad += 1
        if bad < 3:
            print(p, "\n mine", a, "\n theirs", b)
print("random lists on which the two programs differ:", bad, "of 10000")
report = {}
for mode in MODES:
    segs = load(mode)
    p = [(s.start_price, s.end_price, s.low, s.high) for s in segs]
    a = mine(p)
    old = scan_zhongshus(segs).centers
    prefix = all(mine(p[:n]) == theirs(p[:n])[0] for n in range(1, len(p) + 1))
    third = sum(z[2] == z[0] + 2 for z in a)
    print(mode, len(p), "segments | same program output on every beginning:", prefix, "| centers", len(a), "ended",
          sum(z[6] == "ended" for z in a), "| third segment leaves", third, "| memo022", len(old))
    report[mode] = {"segments": len(p), "new": a, "memo022": [(z.start, z.terminal, z.confirmation, z.low, z.high) for z in old]}
(HERE / "trials/real_final.json").write_text(json.dumps(report, indent=1))
