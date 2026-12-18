import sys; sys.path.insert(0, "../../code")
import numpy as np, pandas as pd
import engine as E, trade as T, mine
nm = lambda x: x
for name in ("m15", "jm5", "jm1"):
    d = E.load(name); tick = E.TICK[name.rstrip("0123456789")]; r = E.run(d, "stroke"); S = r["fired"]
    md, pr = mine.load(name); ms = mine.run(md, "strokes"); mt = mine.trade(md, ms, tick)
    assert np.allclose(md.close, d.close, rtol=1e-12)
    A = {(x["kind"], x["side"], x["anchor"], x["t"], round(x["level"], 6)) for x in ms}; B = {(s.kind, s.side, s.point, s.known, round(s.invalid, 6)) for s in S}
    pos, tr = T.positions(d, S); rate = T.cost_rate(d, tick, 1, 1); ret = T.bar_returns(d)
    print("\n==", name, "signals", len(A), len(B), "diff", len(A ^ B), "| trades", len(mt), len(tr), "diff", len({(x["entry"], x["exit"], x["side"]) for x in mt} ^ {(x["entry"], x["exit"], x["side"]) for x in tr}),
          "| simple net", round(sum(x["net"] for x in mt), 5), "bar net", round(T.pnl(d, pos, rate).sum(), 5), "gross", round((pos*ret).sum(), 5), "p", T.shift_test(d, pos)[0])
    for q in sorted({(x["entry"], x["exit"], x["side"], x["kind"]) for x in mt} ^ {(x["entry"], x["exit"], x["side"], x["kind"]) for x in tr}): print("   ", q)
    c = d.close.values; dead = [s for s in S if s.side*(c[s.known]-s.invalid) < 0]; print("dead at birth", [(s.kind, s.side, s.known) for s in dead])
    multi = {}
    for s in S: multi.setdefault(s.known, []).append(s.kind)
    print("bars with two kinds", [v for v in multi.values() if len(v) > 1])
    # cost of resetting notional to one at every bar
    held = pos[:-1] != 0; print("uncounted cost of resetting notional each bar", round(float((np.abs(ret[:-1]) * rate[1:])[held].sum()), 5))
    # locked bars / concentration
    flat = (d.high.values == d.low.values); f = [i for x in tr for i in (x["entry"], x["exit"]) if flat[i]]; print("fills on bars with high=low", [(str(d.cst.iloc[i]), d.open.iloc[i]) for i in f][:10])
    big = np.argsort(-np.abs(pos*ret))[:5]; print("largest bar contributions", [(str(d.cst.iloc[i+1])[:16], round(float(pos[i]*ret[i]), 4)) for i in big])
    # races
    for k in (1, 2, 3):
        rows = []
        for s in (x for x in S if x.kind == k):
            w, ch = T.race(d, s)
            if w not in ("target", "failed", "same bar"): rows.append((w, np.nan, np.nan, None, None)); continue
            u = s.side*(s.target-c[s.known]); dn = s.side*(c[s.known]-s.invalid); tk = tick*d.factor.iloc[s.known] if name != "x" else tick
            hi, lo = d.high.values[s.known+1:], d.low.values[s.known+1:]
            e = 1e-9
            win = hi >= s.target-e if s.side > 0 else lo <= s.target+e; los = lo < s.invalid-e if s.side > 0 else hi > s.invalid+e
            z = np.flatnonzero(win | los); alt = None if not len(z) else bool(win[z[0]] and not los[z[0]])
            h0, l0 = d.high.values[s.point+1:s.known+1], d.low.values[s.point+1:s.known+1]
            early = bool((h0 > s.target).any() if s.side > 0 else (l0 < s.target).any())
            rows.append((w, ch, dn/(u+tk+dn), alt, early))
        x = pd.DataFrame(rows, columns=["w", "ch", "ch_tick", "alt", "early"]); v = x.dropna(subset=["ch"])
        print(f" kind {k}: {dict(x.w.value_counts())} expected {v.ch.sum():.2f} tick-corrected {v.ch_tick.sum():.2f}; hits with reach/pass swapped {sum(v.alt == True)}; target already passed between point and known bar {sum(v.early == True)}")
    for s in S:
        if s.kind != 1: continue
    # rewrites: shortened histories
    fx = E.fractals(d); st = E.Strokes(fx, 4); old = (); p = []; n1 = n2 = 0
    for _ in fx.known:
        q = tuple(st.add())
        if q == old or len(q) < 3: continue
        old = q; b, p = p, E.pieces_from_route(fx, list(q), "stroke", "strong")
        if p == b: continue
        n1 += any(x != y for x, y in zip(b[:-1], p)); n2 += any(x != y for x, y in zip(b, p)) or len(p) < len(b)
    print("rewrites as counted", r["rewrites"], n1, "| any change or loss of a completed piece", n2)
    # first kinds: center sizes, whole MACD groups
    hist = E.macd(c); fx = E.fractals(d); st = E.Strokes(fx, 4); done = set()
    for t in fx.known:
        q = st.add()
        if len(q) < 11: continue
        p = E.pieces_from_route(fx, q, "stroke", "strong"); o = E.first_kind(p, hist)
        if o and (o[1], o[2]) not in done:
            done.add((o[1], o[2])); cc = E.scan_zhongshus(p).centers; a, b = cc[-2:]; way = p[b.terminal].direction
            def whole(x0, x1):
                i, e = int(x0)+1, int(x1)+1; g = way*hist
                while e < int(t)+1 and g[e] > 0: e += 1   # only what is visible at the known bar
                return np.maximum(g[i:e], 0).sum()
            dif = pd.Series(c).ewm(span=12, adjust=False).mean().values - pd.Series(c).ewm(span=26, adjust=False).mean().values
            xb, xc = int(p[b.start].start_x), int(p[b.terminal].start_x); pull = np.max(-way*dif[xb:xc+1]); ext = np.max(way*dif[int(p[a.terminal].start_x):xb+1])
            print("  first kind", o[1], "known", int(t), "pieces in A,B", a.terminal-a.start+1, b.terminal-b.start+1, "b,c pieces", b.start-a.terminal, len(p)-b.terminal, "area b/c cut", round(E.area(hist, p[a.terminal].start_x, p[b.start].start_x, way), 1), round(E.area(hist, p[b.terminal].start_x, p[-1].end_x, way), 1),
                  "whole", round(whole(p[a.terminal].start_x, p[b.start].start_x), 1), round(whole(p[b.terminal].start_x, p[-1].end_x), 1), "DIF extreme in b", round(ext, 2), "furthest back toward/over zero in B", round(-pull, 2))
