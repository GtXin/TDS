"""Compare candidate 2 with the variant that drops "at least one piece between the two centers"."""
import random
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from rules import candidate_2, close, core, follow, pieces  # noqa: E402


def variant(p):
    """Next center is sought from the return on, in steps of two, also when the third piece was the leaving one."""
    out, s = [], 0
    while True:
        i = next((k for k in range(s, len(p) - 2, 2) if core(p, k)[0] <= core(p, k)[1]), None)
        if i is None:
            return out
        zd, zg = core(p, i)
        r = follow(p, i, zd, zg, i + 3, True)
        out.append(close(p, i, zd, zg, r))
        if r is None:
            return out
        s = r


def walk(rng, n, spikes):
    price, up, prices = rng.randint(1, 30), rng.random() < .5, []
    prices.append(price)
    for _ in range(n):
        lo, hi = (price + 1, 30) if up else (1, price - 1)
        if lo > hi:
            break
        price = rng.randint(lo, hi); prices.append(price); up = not up
    p = pieces(prices)
    return [(a, b, max(1, l - rng.choice((0, 0, 3))), min(30, h + rng.choice((0, 0, 3)))) for a, b, l, h in p] if spikes else p


if __name__ == "__main__":
    for name, f in (("with a free piece (D11)", candidate_2), ("without", variant)):
        rng = random.Random(7)
        n = overlap = wrong = 0
        for t in range(40000):
            p = walk(rng, rng.randint(6, 40), t % 2)
            c = f(p)
            for a, b in zip(c, c[1:]):
                n += 1
                up = p[a["ret"]][2] > a["zg"]
                overlap += b["zd"] <= a["zg"] and a["zd"] <= b["zg"]
                wrong += (b["zd"] < a["zd"]) if up else (b["zg"] > a["zg"])
        print(f"{name}: {n} pairs of successive centers, ranges overlap {overlap}, next center on the other side {wrong}")
    sys.path.insert(0, ".")
    from real import MODES, load  # noqa: E402
    from chanlab.algo._zhongshu_scan import scan_zhongshus  # noqa: E402
    for mode in MODES:
        segs = load(mode); p = [(s.start_price, s.end_price, s.low, s.high) for s in segs]
        old = [(z.start, z.terminal, z.confirmation, z.low, z.high) for z in scan_zhongshus(segs).centers]
        new = [(z["first"], z["leave"], z["ret"], z["zd"], z["zg"]) for z in variant(p)]
        fmt = lambda r: " ".join(f"{a}-{b}/{c}[{d:g},{e:g}]" for a, b, c, d, e in r)
        print(f"\n{mode}: memo022 {len(old)}, variant {len(new)}, identical {len(set(old) & set(new))}")
        print("  only 022    :", fmt([x for x in old if x not in new])); print("  only variant:", fmt([x for x in new if x not in old]))
