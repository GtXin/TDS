"""Orders, profit and tests against chance. Nothing here knows about Chan theory."""
from __future__ import annotations

import numpy as np
import pandas as pd


def positions(d: pd.DataFrame, signals: list, kinds=(1, 2, 3)) -> tuple[np.ndarray, list[dict]]:
    """Position held from the open of bar i to the open of bar i+1, and the list of trades."""
    close, n = d["close"].to_numpy(float), len(d)
    by_bar: dict[int, list] = {}
    for s in signals:
        if s.kind in kinds:
            by_bar.setdefault(s.known, []).append(s)
    lock = d["locked"].to_numpy(int) if "locked" in d else np.zeros(n, int)
    pos, held, trades, order = np.zeros(n), None, [], None
    for t in range(n - 1):  # decide at the close of t, act at the open of t+1
        here = by_bar.get(t, [])
        sides = {s.side for s in here}
        new = here[0] if len(sides) == 1 else None  # contradicting signals on one bar: none is taken
        want, why = order if order else (held, None)  # an order blocked by a price limit is tried again
        if order and want and want.side * (close[t] - want.invalid) < 0:
            want = None  # passed its level while waiting: do not enter any more
        if held and want is held and held.side * (close[t] - held.invalid) < 0:
            want, why = None, "invalid"
        if new and (held is None or new.side != held.side):  # past its own level: leave, but do not enter
            want, why = new if new.side * (close[t] - new.invalid) >= 0 else None, "opposite" if held else None
        way = (want.side if want else 0) - (held.side if held else 0)
        order = None
        if way * lock[t + 1] > 0 and t + 1 < n - 1:
            order = (want, why)  # nobody sells at the upper limit, nobody buys at the lower
        elif want is not held:
            if held:
                trades[-1].update(exit=t + 1, why=why)
            if want:
                trades.append({"side": want.side, "kind": want.kind, "signal": want.known, "point": want.point, "entry": t + 1})
            held = want
        pos[t + 1] = held.side if held else 0
    pos[n - 1] = 0  # closed at the last open
    if held:
        trades[-1].update(exit=n - 1, why="end of data")
    return pos, [x for x in trades if x["exit"] > x["entry"]]


def cost_rate(d: pd.DataFrame, tick: float, ticks: float, fee_bp: float) -> np.ndarray:
    """Cost of one side as a share of price at each open; the tick refers to the real, unscaled price."""
    if ticks == 0 and fee_bp == 0:
        return np.zeros(len(d))
    return ticks * tick / d["raw_open"].to_numpy(float) + fee_bp / 1e4


def bar_returns(d: pd.DataFrame) -> np.ndarray:
    o = d["open"].to_numpy(float)
    return np.append(o[1:] / o[:-1] - 1, 0.0)


def pnl(d: pd.DataFrame, pos: np.ndarray, rate: np.ndarray) -> np.ndarray:
    """Net return of each bar. The notional is reset to one at every bar, so returns add up."""
    before = np.append(0.0, pos[:-1])
    cost = np.abs(pos - before) * rate
    roll = d["roll"].to_numpy(bool) & (pos == before) & (pos != 0)
    return pos * bar_returns(d) - cost - 2 * roll * rate


def trade_returns(d: pd.DataFrame, trades: list[dict], rate: np.ndarray) -> np.ndarray:
    """The same result by adding the bars of each trade: second route to the total."""
    o, roll = d["open"].to_numpy(float), d["roll"].to_numpy(bool)
    out = []
    for x in trades:
        a, b = x["entry"], x["exit"]
        r = sum(x["side"] * (o[i + 1] / o[i] - 1) for i in range(a, b))
        out.append(r - rate[a] - rate[b] - 2 * rate[a + 1:b][roll[a + 1:b]].sum())
    return np.array(out)


def drawdown(net: np.ndarray) -> float:
    curve = np.append(0.0, np.cumsum(net))
    return float((np.maximum.accumulate(curve) - curve).max())


def shift_test(d: pd.DataFrame, pos: np.ndarray) -> tuple[float, np.ndarray]:
    """Gross result of the position path at every circular shift; share that does at least as well."""
    r = bar_returns(d)
    all_shifts = np.fft.irfft(np.conj(np.fft.rfft(pos)) * np.fft.rfft(r), len(r))
    return float(np.mean(all_shifts >= all_shifts[0] - 1e-12)), all_shifts


def forward(d: pd.DataFrame, signals: list, h: int) -> tuple[np.ndarray, float]:
    """Return over h bars from the next open, signed by side; p from circular shifts of all signals."""
    o, n = d["open"].to_numpy(float), len(d)
    s = [x for x in signals if x.known + 1 + h < n]
    if not s:
        return np.array([]), float("nan")
    f = o[h:] / o[:-h] - 1
    at, side = np.array([x.known + 1 for x in s]), np.array([x.side for x in s])
    m = len(f)
    null = np.array([np.dot(f[(at + k) % m], side) for k in range(m)])
    return f[at] * side, float(np.mean(null >= null[0] - 1e-12))


def race(d: pd.DataFrame, s, tick: float) -> tuple[str, float]:
    """Third kind: pass the target before touching the center. First and second: touch DD or GG before
    passing the point. Passing needs one tick more than touching. Also the random-walk chance."""
    c = d["close"].to_numpy(float)[s.known]
    up, down = s.side * (s.target - c), s.side * (c - s.invalid)
    step = tick * float(d["factor"].iloc[s.known]) if "factor" in d else tick
    if s.kind == 3:
        won, lost = up < 0, down <= 0
        up += step
    else:
        won, lost = up <= 0, down < 0
        down += step
    if won or lost:
        return "already won" if won and not lost else "already lost", float("nan")
    hi, lo = d["high"].to_numpy(float)[s.known + 1:], d["low"].to_numpy(float)[s.known + 1:]
    e = step / 1000  # scaled prices are not exact
    if s.side > 0:
        win, lose = (hi > s.target + e, lo <= s.invalid + e) if s.kind == 3 else (hi >= s.target - e, lo < s.invalid - e)
    else:
        win, lose = (lo < s.target - e, hi >= s.invalid - e) if s.kind == 3 else (lo <= s.target + e, hi > s.invalid + e)
    first = np.flatnonzero(win | lose)
    chance = down / (up + down)
    if not len(first):
        return "open", chance
    k = first[0]
    return ("same bar" if win[k] and lose[k] else "target" if win[k] else "failed"), chance
