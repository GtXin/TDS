import sys; sys.path.insert(0, "../../code")
import numpy as np, engine as E, trade as T, mine
for name in ("m15", "jm5", "jm1"):
    tk = E.TICK[name.rstrip("0123456789")]
    for label, adj, mode in (("weak strokes", True, "weak"), ("unadjusted", False, "strong")):
        d = E.load(name, adj); S = E.run(d, "stroke", mode)["fired"]; pos, tr = T.positions(d, S); rate = T.cost_rate(d, tk, 1, 1)
        m, _ = mine.load(name)
        if not adj:
            for k in ("open", "high", "low", "close"): m[k] = m[k] / m.f
            m[["open","high","low","close"]] = m[["open","high","low","close"]].round(6)
        ms = mine.run(m, "strokes", mode); t = mine.trade(m, ms, tk)
        A = {(x["kind"], x["side"], x["anchor"], x["t"]) for x in ms}; B = {(s.kind, s.side, s.point, s.known) for s in S}
        print(name, label, "signals", len(A), len(B), "diff", len(A ^ B), "trades", len(t), len(tr), "net bar-sum mine", round(sum(x["gross_bars"]-x["cost"] for x in t), 5), "theirs", round(T.pnl(d, pos, rate).sum(), 5), "gross", round(T.pnl(d, pos, 0*rate).sum(), 5))
