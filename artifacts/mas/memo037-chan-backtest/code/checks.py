"""Checks of engine.py and trade.py. Prints PASS lines; any failure stops the script."""
from __future__ import annotations

import numpy as np
import pandas as pd

import engine as E
import trade as T
from chanlab.algo.bi import BiSeries
from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.kline import Kline, KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries
from chanlab.algo.xianduan import XianduanSeries
from chanlab.algo.zhongshu import ZhongshuSeries

rng = np.random.default_rng(37)


def tds(d: pd.DataFrame, gap: str) -> BiSeries:
    """The untouched TDS chain on a cut-off piece of data."""
    bars = [Kline("x", "x", "x", t.to_pydatetime(), o, h, l, c, v) for t, o, h, l, c, v in
            zip(d.time, d.open.astype(float), d.high.astype(float), d.low.astype(float), d.close.astype(float), d.volume.astype(float))]
    m = MergedKlineSeries.derive_from(KlineTSeries(bars), {"initialization": "UP"}, "check")
    return BiSeries.derive_from(FenxingSeries.derive_from(m, {}, "check"), {"distance_mode": gap}, "check")


def strokes_match() -> None:
    """1. Strokes, segments and centers at random cut-off points equal the TDS classes run on the cut data."""
    for name, cuts in (("m15", 40), ("jm5", 25)):
        d = E.load(name)
        fx = E.fractals(d)
        for mode, gap in (("strong", 4), ("weak", 3)):
            s, routes = E.Strokes(fx, gap), []
            for _ in fx.known:
                routes.append(s.add())
            ends = sorted(set([60, 100, 150, 200, 300, 500, len(d)] + list(rng.integers(60, len(d), cuts))))
            for n in ends:
                f = int(np.searchsorted(fx.known, n - 1, side="right")) - 1
                mine = routes[f] if f >= 0 else []
                b = tds(d.iloc[:n], mode)
                theirs = [x.start_fenxing_index for x in b] + ([b[-1].end_fenxing_index] if len(b) else [])
                assert len(b.source_series) == f + 1, (name, mode, n, "fractal count")
                assert mine == theirs, (name, mode, n, "route")
                if len(mine) > 2 and n in ends[::6]:
                    z = ZhongshuSeries.derive_from(XianduanSeries.derive_from(b, {"xd_mode": "strong"}))
                    p = E.pieces_from_route(fx, mine, "segment", "strong")
                    got = [(c.start, c.terminal, c.low, c.high) for c in E.scan_zhongshus(p).centers]
                    assert got == [(q.geometry.start, q.geometry.terminal, q.lower, q.upper) for q in z], (name, mode, n, "centers")
            print(f"PASS 1 {name} {mode}: {len(ends)} cut-off points agree with the TDS classes")


def no_future() -> None:
    """2. Replace everything after a cut by noise: signals known before the cut must not change."""
    for name, level in (("m15", "stroke"), ("m15", "segment"), ("jm5", "stroke"), ("jm1", "stroke")):
        d = E.load(name)
        full = E.run(d, level)["fired"]
        for cut in rng.integers(len(d) // 4, len(d) - 50, 4):
            x = d.copy()
            walk = x.close.iloc[cut] * np.exp(np.cumsum(rng.normal(0, 0.004, len(d) - cut - 1)))
            o = np.append(x.close.iloc[cut], walk[:-1])
            x.loc[cut + 1:, "open"], x.loc[cut + 1:, "close"] = o, walk
            x.loc[cut + 1:, "high"], x.loc[cut + 1:, "low"] = np.maximum(o, walk) * 1.001, np.minimum(o, walk) * 0.999
            a = [s for s in full if s.known <= cut]
            b = [s for s in E.run(x, level)["fired"] if s.known <= cut]
            assert a == b, (name, level, cut)
        print(f"PASS 2 {name} {level}: {len(full)} signals, none depends on later bars")


def worked_example() -> None:
    """3. Prices and bar numbers of memo036, Figure 2."""
    price = [100, 80, 90, 82, 92, 66, 74, 68, 76, 58, 64, 52, 70, 57, 80, 76, 88]
    at = np.append(0, np.cumsum([12, 8, 8, 8, 10, 6, 5, 6, 12, 6, 14, 10, 8, 12, 5, 10]))
    p = [E.piece(k, at[k], at[k + 1], price[k], price[k + 1], min(price[k:k + 2]), max(price[k:k + 2])) for k in range(16)]
    hist = E.macd(np.interp(np.arange(at[-1] + 1), at, price))
    found = [(s[0], s[1], s[3]) for m in range(4, 17) for s in E.signals_now(p[:m], hist)]
    assert found == [(3, -1, 74), (3, -1, 64), (1, 1, 52), (2, 1, 57), (3, 1, 76)], found
    b, c = E.area(hist, 36, 46, -1), E.area(hist, 63, 95, -1)
    assert round(b, 2) == 8.07 and round(c, 2) == 7.88, (b, c)
    print("PASS 3 worked example: sells at 74 and 64, buys at 52, 57, 76; areas 8.07 and 7.88 as in memo036")
    q = [E.piece(x.id, x.start_x, x.end_x, -x.start_price, -x.end_price, -x.high, -x.low) for x in p]
    flip = [(s[0], -s[1], -s[3]) for m in range(4, 17) for s in E.signals_now(q[:m], -hist)]
    assert flip == found, flip
    print("PASS 3 mirrored prices give the mirrored signals")


def money() -> None:
    """4. Profit by bars equals profit by trades; a small case done by hand."""
    for name, level in (("m15", "stroke"), ("jm5", "stroke"), ("jm1", "stroke")):
        d = E.load(name)
        pos, trades = T.positions(d, E.run(d, level)["fired"])
        rate = T.cost_rate(d, E.TICK[name.rstrip("0123456789")], 1, 1)
        a, b = T.pnl(d, pos, rate).sum(), T.trade_returns(d, trades, rate).sum()
        assert abs(a - b) < 1e-9, (a, b)
        print(f"PASS 4 {name}: {len(trades)} trades, both ways give {a:+.4%}")
    o = [100, 100, 102, 101, 103, 99, 98, 97.0]
    d = pd.DataFrame({"open": o, "high": np.array(o) + 1, "low": np.array(o) - 1, "close": o, "raw_open": o, "roll": [False] * 8})
    d.loc[3, "roll"] = True
    s = [E.Signal(3, 1, 0, 100, 99, 105, 0), E.Signal(3, -1, 3, 103, 104, 90, 4)]
    pos, trades = T.positions(d, s)
    assert list(pos) == [0, 1, 1, 1, 1, -1, -1, 0], pos
    rate = np.full(8, 0.001)
    by_hand = (102 / 100 - 1) + (101 / 102 - 1) + (103 / 101 - 1) + (99 / 103 - 1) - (98 / 99 - 1) - (97 / 98 - 1) - 0.001 * (1 + 2 + 2 + 1)
    assert abs(T.pnl(d, pos, rate).sum() - by_hand) < 1e-12
    print("PASS 4 hand case: entry at next open, reversal, contract change and costs")
    shifts = T.shift_test(d, pos)[1]
    r = T.bar_returns(d)
    assert np.allclose(shifts, [np.dot(np.roll(pos, k), r) for k in range(8)])
    print("PASS 4 shift test equals direct summation")


def rules() -> None:
    """6. Cases found by the independent review: withdrawn level, price limit, exact race chance."""
    def frame(c, lock=None):
        c = np.array(c, float)
        return pd.DataFrame({"open": c, "high": c, "low": c, "close": c, "raw_open": c, "roll": False, "factor": 1.0, "locked": lock or [0] * len(c)})
    buy = E.Signal(3, 1, 0, 100, 95, 110, 0)
    late = E.Signal(3, -1, 2, 99, 101, 90, 3)
    pos, tr = T.positions(frame([100, 100, 101, 102, 103, 104]), [buy, late])
    assert list(pos) == [0, 1, 1, 1, 0, 0] and tr[0]["why"] == "opposite", pos  # leaves, does not turn short
    short = E.Signal(3, -1, 0, 100, 105, 90, 0)
    pos, tr = T.positions(frame([100, 100, 106, 110, 110, 108, 107], [0, 0, 0, 1, 1, 0, 0]), [short])
    assert list(pos) == [0, -1, -1, -1, -1, 0, 0] and tr[0]["exit"] == 5, (pos, tr)
    pos, _ = T.positions(frame([100, 100, 94, 90, 90, 92, 91], [0, 0, 0, 1, 1, 0, 0]), [buy])
    assert list(pos) == [0, 1, 1, 0, 0, 0, 0], pos  # selling at the upper limit is possible
    pos, _ = T.positions(frame([100, 100, 94, 94, 94, 94], [0, 1, 1, 0, 0, 0]), [buy])
    assert not pos.any(), pos  # a blocked entry that passes its level while waiting is dropped
    r = np.random.default_rng(6)
    for kind, exact in ((3, 2 / 8), (1, 3 / 8)):  # target 5 away, level 2 away; one tick more where passing is needed
        hits = []
        for _ in range(4000):
            c = np.append(100, 100 + np.cumsum(r.choice([-1, 1], 400)))
            won, chance = T.race(frame(c), E.Signal(kind, 1, 0, 100, 98, 105, 0), 1.0)
            assert abs(chance - exact) < 1e-12
            hits.append(won == "target")
        assert abs(np.mean(hits) - exact) < 0.03, (kind, np.mean(hits))
    print("PASS 6 withdrawn level, price limit both ways, race chance equals simulation")


def random_walk() -> None:
    """5. No-drift prices: gross result of the rules should scatter around zero."""
    total, by_kind = [], {1: [], 2: [], 3: []}
    for k in range(40):
        r = np.random.default_rng(1000 + k)
        fine = 3000 * np.exp(np.cumsum(r.normal(0, 0.0005, 6000 * 8))).reshape(6000, 8)
        d = pd.DataFrame({"time": pd.date_range("2024-01-01", periods=6000, freq="15min", tz="UTC"), "open": fine[:, 0], "high": fine.max(1),
                          "low": fine.min(1), "close": fine[:, -1], "volume": 1.0, "roll": False, "locked": 0, "raw_open": fine[:, 0]})
        s = E.run(d, "stroke")["fired"]
        pos, trades = T.positions(d, s)
        total.append((T.pnl(d, pos, np.zeros(6000)).sum(), len(trades)))
        for q in s:
            won, chance = T.race(d, q, 0.01)
            if won in ("target", "failed", "same bar"):
                by_kind[q.kind].append((won == "target") - chance)
    x = np.array(total)
    z = x[:, 0].mean() / (x[:, 0].std(ddof=1) / np.sqrt(len(x)))
    assert abs(z) < 3, z
    print(f"PASS 5 random walk: mean gross {x[:, 0].mean():+.3%} over 40 series, t = {z:+.2f}, {x[:, 1].mean():.0f} trades each")
    for k, v in by_kind.items():
        v = np.array(v)
        print(f"       kind {k}: {len(v)} races, hit rate minus random-walk chance {v.mean():+.3f} (standard error {v.std() / np.sqrt(max(len(v), 1)):.3f})")


if __name__ == "__main__":
    worked_example()
    rules()
    strokes_match()
    no_future()
    money()
    random_walk()
