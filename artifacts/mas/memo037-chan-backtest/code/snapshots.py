"""For every trade of the primary cases, save what was visible at the signal bar.

The structure is rebuilt with the engine up to the signal bar and no further, so the
left half of each window picture holds nothing that was unknown at that moment.
"""
from __future__ import annotations

import json
from concurrent.futures import ProcessPoolExecutor

import engine as E
import trade as T
from backtest import OUT, PRIMARY


def snap(case: tuple[str, str]) -> int:
    name, level = case
    d = E.load(name)
    fx, hist = E.fractals(d), E.macd(d["close"].to_numpy(float))
    signals = E.run(d, level)["fired"]
    _, trades = T.positions(d, signals)
    each = T.trade_returns(d, trades, T.cost_rate(d, E.TICK[name.rstrip("0123456789")], 1, 1))
    wanted: dict[int, list[int]] = {}
    for n, x in enumerate(trades):
        wanted.setdefault(x["signal"], []).append(n)
    strokes, out = E.Strokes(fx, 4), [None] * len(trades)
    last_at = {int(t): f for f, t in enumerate(fx.known)}  # last fractal known at that bar
    for f, t in enumerate(fx.known):
        route = strokes.add()
        if int(t) not in wanted or last_at[int(t)] != f:
            continue
        p = E.pieces_from_route(fx, route, level, "strong")
        assert max(fx.anchor[route]) <= t and max(q.end_x for q in p) <= t
        zs = E.scan_zhongshus(p).centers
        for n in wanted[int(t)]:
            x = trades[n]
            s = next(q for q in signals if q.known == t and q.kind == x["kind"] and q.side == x["side"])
            out[n] = dict(x, n=n + 1, net=float(each[n]), price=s.price, invalid=s.invalid,
                          entry_time=str(d.cst.iloc[x["entry"]])[:16], exit_time=str(d.cst.iloc[x["exit"]])[:16],
                          entry_price=float(d.open.iloc[x["entry"]]), exit_price=float(d.open.iloc[x["exit"]]),
                          strokes=[[int(fx.anchor[i]), float(fx.price[i])] for i in route],
                          pieces=[[q.start_x, q.start_price, q.end_x, q.end_price] for q in p],
                          centers=[[p[z.start].start_x, p[(z.terminal if z.closed else z.observed_stop) - 1].end_x, z.low, z.high, bool(z.closed)] for z in zs])
    assert all(out), (case, [i for i, v in enumerate(out) if not v])
    (OUT / f"windows_{name}_{level}.json").write_text(json.dumps(out))
    return len(out)


if __name__ == "__main__":
    with ProcessPoolExecutor(5) as pool:
        print(dict(zip(PRIMARY, pool.map(snap, PRIMARY))))
