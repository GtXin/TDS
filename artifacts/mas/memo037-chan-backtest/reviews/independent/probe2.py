import sys; sys.path.insert(0, "../../code")
import numpy as np, pandas as pd
import engine as E, trade as T, mine
for name in ("m15", "jm5", "jm1"):
    d = E.load(name); tick = E.TICK[name.rstrip("0123456789")]; S = E.run(d, "stroke")["fired"]; c = d.close.values; h, l = d.high.values, d.low.values
    pos, tr = T.positions(d, S); rate = T.cost_rate(d, tick, 1, 1); base = T.pnl(d, pos, rate).sum()
    k3 = [s for s in S if s.kind == 3]; won = lost = 0
    for s in k3:
        if T.race(d, s)[0] == "already decided":
            if s.side*(c[s.known]-s.target) >= 0: won += 1
            else: lost += 1
    # race counted from the bar after the point itself, with the known result included
    hit = fail = 0
    for s in k3:
        hi, lo = h[s.point+1:], l[s.point+1:]
        w = hi > s.target if s.side > 0 else lo < s.target; f = lo <= s.invalid if s.side > 0 else hi >= s.invalid
        z = np.flatnonzero(w | f)
        if len(z): hit += bool(w[z[0]] and not f[z[0]]); fail += not (w[z[0]] and not f[z[0]])
    print(name, "net", round(base, 5), "kind 3 already decided: target passed", won, "invalid passed", lost, "| race started at the point: hit/fail", hit, fail)
    if name != "m15":
        day = d.cst.dt.strftime("%Y-%m-%d") == "2026-05-25"; dd = d[day & (d.cst.dt.hour < 16)]; print("  25 May day session: bars", len(dd), "min/max", dd.low.min(), dd.high.max(), "night open", d[day & (d.cst.dt.hour > 16)].open.iloc[0], "Friday close", d.close[dd.index[0]-1])
        n0 = int(d[day & (d.cst.dt.hour > 16)].index[0])
        for x in tr:
            if x["exit"] in dd.index or x["entry"] in dd.index: print("  trade", x["side"], x["kind"], "entry", d.cst[x["entry"]], round(d.open[x["entry"]], 1), "exit", d.cst[x["exit"]], x["why"])
        p2 = pos.copy(); a = [x["exit"] for x in tr if x["exit"] in dd.index and x["side"] == -1]
        if a: p2[a[0]:n0] = -1; print("  net if the short can only leave at the night open", round(T.pnl(d, p2, rate).sum(), 5))
    if name == "jm1":
        md, _ = mine.load(name); t2 = mine.trade(md, mine.run(md, "strokes"), tick); print("  opposite signal always closes and reverses, bar-sum net", round(sum(x["gross_bars"]-x["cost"] for x in t2), 5), "trades", len(t2))
        # plan: leave on an opposite signal; do not enter one already past its level
# tick bias of race: driftless +-1 tick walk
r = np.random.default_rng(0); d0 = None; res = []
from types import SimpleNamespace as N
for _ in range(20000):
    w = 100 + np.r_[0, np.cumsum(r.choice((-1, 1), 600))].astype(float); d0 = {"close": w, "high": w, "low": w}
    d0 = {k: pd.Series(v) for k, v in d0.items()}; res.append(T.race(d0, N(known=0, side=1, target=105., invalid=98.)))
v = [a == "target" for a, b in res if a in ("target", "failed")]; print("race on fair +-1 tick walk: hit rate", np.mean(v), "+-", np.std(v)/np.sqrt(len(v)), "stated chance", res[0][1], "exact", 2/8)
