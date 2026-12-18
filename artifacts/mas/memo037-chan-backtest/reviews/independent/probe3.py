import sys; sys.path.insert(0, "../../code")
import numpy as np, engine as E, trade as T, mine, json
for name in ("m15", "jm5"):
    d = E.load(name); r = E.run(d, "stroke"); S = r["fired"]; pos, tr = T.positions(d, S); ret = T.bar_returns(d)
    p0, sh = T.shift_test(d, pos); br = np.array([np.dot(np.roll(pos, k), ret) for k in range(0, len(ret), 7)]); print(name, "shift fft vs roll max error", abs(br - sh[::7]).max(), "p", p0)
    o = d.open.values
    for h in (23, 115):
        f, p = T.forward(d, S, h); w = [(x.known+1, x.side) for x in S if x.known+1+h < len(d)]; m = len(o)-h
        hand = [x*(o[a+h]/o[a]-1) for a, x in w]; null = [sum(x*(o[(a+k) % m+h]/o[(a+k) % m]-1) for a, x in w) for k in range(0, m, 11)]
        print("  forward", h, "error", abs(np.array(hand)-f).max(), "p", p, "brute p", np.mean(np.array(null) >= sum(hand)-1e-12))
    # hindsight signals with my own code
    md, _ = mine.load(name); last = []; mine.run(md, "strokes", cb=lambda t, n, q: last.append(q)); _, _, ev = mine.fractals(md); q = last[-1]
    px, an = [ev[k][3] for k in q], [ev[k][4] for k in q]; P = [(min(x, y), max(x, y), 1 if y > x else -1, y, a, b) for x, y, a, b in zip(px[:-2], px[1:-1], an[:-2], an[1:-1])]
    ar = mine.areas(md.close.values); F = {(k, s, P[m-1][5]) for m in range(1, len(P)+1) for k, s, _ in mine.structure_signals(P[:m], ar)}
    G = {(x.kind, x.side, x.point) for x in r["final"]}; hp, _ = T.positions(d, r["final"]); rate = T.cost_rate(d, E.TICK[name[:-1] if name == "jm5" else "m"], 1, 1)
    print("  final signals mine/theirs/diff", len(F), len(G), len(F ^ G), "hindsight net", round(T.pnl(d, hp, rate).sum(), 4))
d, _ = mine.load("m15"); full = json.load(open("mine_m15_segments.json"))["signals"]
for cut in (3100, 5500):
    x = mine.run(d.iloc[:cut+1].reset_index(drop=True), "segments"); print("segments truncated at", cut, "same signals:", mine.json.dumps([s for s in full if s["t"] <= cut], default=lambda v: v.item()) == mine.json.dumps(x, default=lambda v: v.item()), len(x))
