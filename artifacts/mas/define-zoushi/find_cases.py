"""Find short integer paths whose memo022 centers show a wanted pattern of outer-range relations (outer over X[s:e])."""
import random, sys
sys.path.insert(0, "artifacts/mas/define-zoushi")
from paths import legs
from chanlab.algo._zhongshu_scan import scan_zhongshus

def rel(X, Z):
    out = []
    for z in Z:
        e = z.terminal if z.terminal is not None else len(X)
        m = X[z.start:e] or X[z.start:z.start + 1]
        out.append((min(x.low for x in m), max(x.high for x in m), z.terminal is not None))
    r = []
    for a, b in zip(out, out[1:]):
        r.append("up" if a[1] < b[0] else "down" if b[1] < a[0] else "ov")
    return out, r

WANT = [tuple(w.split("-")) for w in sys.argv[1:]]
found = {}
rng = random.Random(7)
for _ in range(200000):
    p = [rng.randint(20, 40)]
    for i in range(rng.randint(8, 22)):
        p.append(p[-1] + rng.choice([2, 3, 4, 5, 7, 9]) * (1 if i % 2 == 0 else -1))
    X = legs(p); Z = scan_zhongshus(X).centers
    o, r = rel(X, Z)
    for w in WANT:
        if tuple(r) == w and w not in found and all(z.terminal is not None for z in Z[:-1]):
            found[w] = p
            print("-".join(w), ",".join(map(str, p)))
            for z, oo in zip(Z, o): print("   s=%d e=%s core=[%g,%g] outer=[%g,%g]" % (z.start, z.terminal, z.low, z.high, oo[0], oo[1]))
    if len(found) == len(WANT): break
