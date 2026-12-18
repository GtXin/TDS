import random
from datetime import datetime, timedelta, timezone
import numpy as np, pandas as pd
import mine
from chanlab.algo.bi import BiSeries
from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
rng = random.Random(1)
def same(a, b): return [(s["t"], s["kind"], s["side"], s["anchor"], s["level"]) for s in a] == [(s["t"], s["kind"], s["side"], s["anchor"], s["level"]) for s in b]
for name in ("m15", "jm5"):
    d, _ = mine.load(name); full = {}; mine_sig = mine.run(d, "strokes", cb=lambda t, n, r: full.__setitem__(t, r))
    ts = sorted(full); bad = 0; cuts = sorted(rng.sample(range(300, len(d)), 30))
    for cut in cuts:      # whole production chain on bars [0..cut] only
        _, fx, _ = mine.fractals(d.iloc[:cut+1]); ref = BiSeries._solve(fx, 4)[0]
        k = [t for t in ts if t <= cut]; bad += ref != (full[k[-1]] if k else ())
    print(name, "stroke routes differing from production on truncated data:", bad, "of", len(cuts))
    bad = 0; nr = np.random.default_rng(3)
    for cut in cuts[::3]:
        tr = mine.run(d.iloc[:cut+1].reset_index(drop=True), "strokes"); e = d.copy(); m = len(e) - cut - 1
        c = e.close.iloc[cut] * np.exp(np.cumsum(nr.normal(0, .004, m))); o = np.r_[e.close.iloc[cut], c[:-1]]
        e.loc[cut+1:, "close"] = c; e.loc[cut+1:, "open"] = o; e.loc[cut+1:, "high"] = np.maximum(o, c)*1.001; e.loc[cut+1:, "low"] = np.minimum(o, c)*.999
        want = [s for s in mine_sig if s["t"] <= cut]
        bad += not same(want, tr); bad += not same(want, [s for s in mine.run(e, "strokes") if s["t"] <= cut])
    print(name, "signal sets changed by truncation or noise:", bad, "of", 2*len(cuts[::3]))
    raw, _ = mine.load(name)
T0 = datetime(2020, 1, 1, tzinfo=timezone.utc); bad = tot = 0
for _ in range(3000):
    n = rng.randint(3, 40); p = [100]; s = rng.choice((1, -1))
    for i in range(n): p.append(p[-1] + s * rng.randint(1, 9)); s = -s
    P = [(min(a, b), max(a, b), 1 if b > a else -1, b, i, i+1) for i, (a, b) in enumerate(zip(p, p[1:]))]
    S = [Segment(i, "s", i, i+1, float(i), float(i+1), T0+timedelta(i), T0+timedelta(i+1), p[i], p[i+1], x[0], x[1], x[2], T0+timedelta(i+1)) for i, x in enumerate(P)]
    ref = [(c.start, c.terminal, c.low, c.high) for c in scan_zhongshus(S).centers]; tot += 1
    bad += ref != [tuple(x[:4]) for x in mine.centers(P)]
print("center scans differing from scan_zhongshus:", bad, "of", tot)
px = [100, 80, 90, 82, 92, 66, 74, 68, 76, 58, 64, 52, 70, 57, 80, 76, 88]; ln = [12, 8, 8, 8, 10, 6, 5, 6, 12, 6, 14, 10, 8, 12, 5, 10]
cl = [100.]; an = [0]
for a, b, n in zip(px, px[1:], ln): cl += [a + (b-a)*(k+1)/n for k in range(n)]; an.append(len(cl)-1)
ar = mine.areas(np.array(cl)); P = [(min(a, b), max(a, b), 1 if b > a else -1, b, an[i], an[i+1]) for i, (a, b) in enumerate(zip(px, px[1:]))]
print("worked example", [(P[k-1][3], s) for k in range(1, len(P)+1) for s in mine.structure_signals(P[:k], ar)], ar(an[4], an[5], True), ar(an[8], an[11], True))
