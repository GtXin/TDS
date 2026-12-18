"""Independent implementation of plan.md. Written without seeing ../../code or ../../results."""
import sys, json, time
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path("/Users/coder/Public/EngineGit/TDS"); sys.path.insert(0, str(ROOT / "src"))
from chanlab.algo.kline import Kline, KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries
from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.xianduan import recognize
HERE = Path(__file__).resolve().parent
ROLLS = {"m": ["2024-11-14 21:00", "2025-04-07 09:00", "2025-08-08 21:00", "2025-12-03 21:00", "2026-04-08 21:00", "2026-08-10 21:00"],
         "jm": ["2026-08-18 21:00"]}
TICK = {"m": 1.0, "jm": 0.5}


def load(name):
    if name == "m15":
        d = pd.read_csv(ROOT / "references/proj009data/dce-kqm-m-15m.csv"); t = pd.to_datetime(d.datetime_utc, utc=True); pr = "m"
    else:
        d = pd.read_csv(ROOT / "artifacts/mas/xianduan-newdata/run034/roundtrip/raw.csv"); t = pd.to_datetime(d.timestamp, utc=True); pr = "jm"
    d = d[["open", "high", "low", "close", "volume"]].copy(); d["t"] = t
    d["roll"] = t.dt.tz_convert("Asia/Shanghai").dt.strftime("%Y-%m-%d %H:%M").isin(ROLLS[pr])
    assert d.roll.sum() == len(ROLLS[pr])
    f = np.ones(len(d)); cur = 1.0
    o, c, r = d.open.values, d.close.values, d.roll.values
    for i in range(len(d)):
        if r[i]: cur = c[i-1] * f[i-1] / o[i]      # only the past close and this open
        f[i] = cur
    d["f"] = f
    if name == "jm5":
        # sessions start and stop on multiples of 5 min, so a floor never joins two sessions
        g = d.groupby(d.t.dt.floor("5min"), sort=True)
        d = g.agg(open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last"), volume=("volume", "sum"), roll=("roll", "max"), f=("f", "first")).reset_index()
    d["raw_open"] = d.open
    for k in ("open", "high", "low", "close"): d[k] = d[k] * d.f
    return d.reset_index(drop=True), pr


def fractals(d):
    bars = [Kline("x", "x", "x", t.to_pydatetime(), o, h, l, c, v) for t, o, h, l, c, v in zip(d.t, d.open.tolist(), d.high.tolist(), d.low.tolist(), d.close.tolist(), d.volume.tolist())]
    m = MergedKlineSeries.derive_from(KlineTSeries(bars), {"initialization": "UP"}, "x")
    fx = FenxingSeries.derive_from(m, {}, "x")
    # known at the raw bar that OPENS the right-hand merged bar: later merging into that bar keeps its direction
    ev = [(m[p.source_start + 2].source_start, p.source_start + 1, p.kind == "top", p.price, p.anchor_raw_index) for p in fx]
    return m, fx, ev


class Strokes:
    """Same optimum as BiSeries._solve, extended one fractal at a time."""
    def __init__(s, lo, hi, gap): s.lo, s.hi, s.gap, s.c, s.top, s.a, s.best, s.prev = lo, hi, gap, [], [], None, [], []
    def partners(s, f):
        j, top = s.c[f], s.top[f]; out = []; mn, mx = np.inf, -np.inf; k = j
        ext = s.hi[j] if top else s.lo[j]
        for p in range(f - 1, -1, -1):
            i = s.c[p]
            while k >= i: mn = min(mn, s.lo[k]); mx = max(mx, s.hi[k]); k -= 1
            if (mx > ext) if top else (mn < ext): break
            if s.top[p] == top or j - i < s.gap: continue
            T, B = (j, i) if top else (i, j)
            if s.hi[T] <= s.hi[B] or s.lo[B] >= s.lo[T]: continue
            if mx <= s.hi[T] and mn >= s.lo[B]: out.append(p)
        return out[::-1]
    def add(s, c, top):
        s.c.append(c); s.top.append(top); f = len(s.c) - 1; ps = s.partners(f); s.best.append(-1); s.prev.append(None)
        if not ps: return
        if s.a is None or ps[0] < s.a:
            s.a = ps[0]; s.best = [-1]*(f+1); s.prev = [None]*(f+1); s.best[s.a] = 0
            for g in range(s.a+1, f+1): s._dp(g, s.partners(g))
        else: s._dp(f, ps)
    def _dp(s, f, ps):
        for p in ps:
            if p >= s.a and s.best[p] >= 0 and s.best[p] + 1 > s.best[f]: s.best[f], s.prev[f] = s.best[p]+1, p
    def route(s):
        if s.a is None: return ()
        f = next((f for f in range(len(s.c)-1, s.a, -1) if s.best[f] >= 1), None); r = [f]
        while r[-1] != s.a: r.append(s.prev[r[-1]])
        return tuple(r[::-1])


def centers(P):
    """P: (low, high, dir, end_price, a0, a1). Memo022: list of [start, terminal|None, ZD, ZG, dir]."""
    out, cur, n = [], 0, len(P)
    while cur + 2 < n:
        s = cur; found = False
        while s + 2 < n:
            zd, zg = max(p[0] for p in P[s:s+3]), min(p[1] for p in P[s:s+3])
            if zd <= zg: found = True; break
            s += 1
        if not found: break
        for e in range(s+2, n-1):
            p, q = P[e], P[e+1]
            if p[0] > zg or p[1] < zd: continue
            if p[2] == 1 and p[3] > zg and q[0] > zg: out.append([s, e, zd, zg, 1]); break
            if p[2] == -1 and p[3] < zd and q[1] < zd: out.append([s, e, zd, zg, -1]); break
        else: out.append([s, None, zd, zg, 0]); break
        cur = e + 1
    return out


def first_kind(P, C, area):
    """Level (price of the point) and side (+1 buy) if the newest piece ends a first kind."""
    if len(C) < 2: return None
    A, B = C[-2], C[-1]
    if A[1] is None or B[1] is None or A[4] != B[4]: return None
    down = B[4] == -1; side = 1 if down else -1
    ma, mb = P[A[0]:A[1]], P[B[0]:B[1]]
    if down:
        if not max(p[1] for p in mb) < min(p[0] for p in ma): return None
    elif not min(p[0] for p in mb) > max(p[1] for p in ma): return None
    c, b = P[B[1]:], P[A[1]:B[0]]
    last = P[-1]
    if len(c) < 3 or not b or len(b) > len(c) or last[2] != B[4]: return None
    before = P[A[0]:-1]
    if down and not last[3] < min(p[0] for p in before): return None
    if not down and not last[3] > max(p[1] for p in before): return None
    if not area(c[0][4], c[-1][5], down) < area(b[0][4], b[-1][5], down): return None
    return side, last[3]


def structure_signals(P, area):
    out = []
    if not P: return out
    C = centers(P); n = len(P)
    r = first_kind(P, C, area)
    if r: out.append((1, r[0], r[1]))
    if n > 2:
        Q = P[:-2]; r = first_kind(Q, centers(Q), area)
        if r:
            side, lvl = r
            if side == 1 and P[-1][3] > lvl or side == -1 and P[-1][3] < lvl: out.append((2, side, lvl))
    if C and C[-1][1] is not None and C[-1][1] == n - 2:
        out.append((3, C[-1][4], C[-1][3] if C[-1][4] == 1 else C[-1][2]))
    return out


def areas(close):
    e = lambda x, s: pd.Series(x).ewm(span=s, adjust=False).mean().values
    dif = e(close, 12) - e(close, 26); h = dif - e(dif, 9)
    neg = np.r_[0, np.cumsum(np.maximum(-h, 0))]; pos = np.r_[0, np.cumsum(np.maximum(h, 0))]
    return lambda a, b, down: (neg if down else pos)[b+1] - (neg if down else pos)[a+1]


def seg_pieces(px, an, mode):
    out = []
    for a, b in recognize(px, mode)["confirmed"]:
        x = px[a:b+1]; out.append((min(x), max(x), 1 if px[a+1] > px[a] else -1, px[b], an[a], an[b]))
    return out


def run(d, level, mode="strong", cb=None, log=False):
    m, fx, ev = fractals(d); area = areas(d.close.values)
    S = Strokes([b.low for b in m], [b.high for b in m], 4 if mode == "strong" else 3)
    seen, sig, old, t0 = set(), [], None, time.time()
    for n, (t, c, top, price, anchor) in enumerate(ev):
        S.add(c, top); r = S.route()
        if cb: cb(t, n, r)
        if r == old or len(r) < 3: continue
        old = r
        px, an = [ev[k][3] for k in r], [ev[k][4] for k in r]
        if level == "strokes":   # last stroke is not complete
            P = [(min(x, y), max(x, y), 1 if y > x else -1, y, a, b) for x, y, a, b in zip(px[:-2], px[1:-1], an[:-2], an[1:-1])]
        else: P = seg_pieces(px, an, mode)
        for kind, side, lvl in structure_signals(P, area):
            key = (kind, side, P[-1][5])
            if key in seen: continue
            seen.add(key); sig.append(dict(t=t, kind=kind, side=side, anchor=P[-1][5], price=P[-1][3], level=lvl))
        if log and n % 100 == 0: print(n, len(ev), len(r), len(P), round(time.time()-t0), flush=True)
    return sig


def trade(d, sig, tick, ticks=1.0, bp=1e-4, order=(1, 2, 3), skip_dead=False, reenter=False):
    o, c, raw, roll = d.open.values, d.close.values, d.raw_open.values, np.flatnonzero(d.roll.values); n = len(d)
    by = {}
    for s in sorted(sig, key=lambda s: order.index(s["kind"]) if s["kind"] in order else 9):
        if s["kind"] in order: by.setdefault(s["t"], []).append(s)
    pos, T = None, []
    cost = lambda i: ticks * tick / raw[i] + bp
    def close(i, why):
        s, e = pos["side"], pos["entry"]; nr = int(((roll > e) & (roll < i)).sum())
        rc = sum(2 * cost(k) for k in roll if e < k < i)
        g = s * (o[i] / o[e] - 1)
        T.append(dict(side=s, kind=pos["kind"], entry=e, exit=i, level=pos["level"], why=why, gross=g, cost=cost(e) + cost(i) + rc, rolls=nr, gross_log=s*np.log(o[i]/o[e]),
                      gross_bars=sum(s * (o[k+1]/o[k] - 1) for k in range(e, i))))
    for t in range(n - 1):
        S = by.get(t, []); f = t + 1; left = False
        bad = pos and t >= pos["entry"] and pos["side"] * (c[t] - pos["level"]) < 0
        opp = [s for s in S if pos and s["side"] == -pos["side"]]
        if opp or bad: close(f, "opposite" if opp else "level"); ps = pos["side"]; pos = None; left = True
        if pos is None and f < n - 1:
            for s in S:
                if left and s["side"] == ps and not reenter: continue
                if skip_dead and s["side"] * (c[t] - s["level"]) < 0: continue
                pos = dict(side=s["side"], kind=s["kind"], level=s["level"], entry=f); break
    if pos: close(n - 1, "end")
    for x in T: x["net"] = x["gross"] - x["cost"]
    return T


def summary(T):
    g, n = [x["gross"] for x in T], [x["net"] for x in T]
    return dict(trades=len(T), gross=sum(g), net=sum(n), win=float(np.mean([x > 0 for x in n])) if n else None, gross_log=sum(x["gross_log"] for x in T), gross_bars=sum(x["gross_bars"] for x in T))


if __name__ == "__main__":
    name, level = sys.argv[1:3]
    d, pr = load(name); sig = run(d, level, log=level == "segments"); T = trade(d, sig, TICK[pr])
    out = dict(bars=len(d), signals=sig, trades=T, summary=summary(T), kinds={str(k): sum(s["kind"] == k for s in sig) for k in (1, 2, 3)},
               variants={"order321": summary(trade(d, sig, TICK[pr], order=(3, 2, 1))), "skip_dead": summary(trade(d, sig, TICK[pr], skip_dead=True)), "reenter": summary(trade(d, sig, TICK[pr], reenter=True)),
                         **{f"only{k}": summary(trade(d, sig, TICK[pr], order=(k,))) for k in (1, 2, 3)}})
    (HERE / f"mine_{name}_{level}.json").write_text(json.dumps(out, indent=1, default=lambda x: x.item()))
    print(name, level, len(d), out["kinds"], out["summary"]); print(out["variants"])
