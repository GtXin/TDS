"""Bar-by-bar Chan signals from the existing TDS code. Reads src/, writes nothing there."""
from __future__ import annotations

import sys
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.dont_write_bytecode = True
sys.setrecursionlimit(20000)
TDS = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(TDS / "src"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus  # noqa: E402
from chanlab.algo.fenxing import FenxingSeries  # noqa: E402
from chanlab.algo.kline import Kline, KlineTSeries  # noqa: E402
from chanlab.algo.merged_kline import MergedKlineSeries  # noqa: E402
from chanlab.algo.xianduan import recognize  # noqa: E402

ROLLS = {
    "m": ["2024-11-14 21:00", "2025-04-07 09:00", "2025-08-08 21:00", "2025-12-03 21:00", "2026-04-08 21:00", "2026-08-10 21:00"],
    "jm": ["2026-08-18 21:00"],
}
MINUTES = {"m15": 15, "jm5": 5, "jm1": 1}
TICK = {"m": 1.0, "jm": 0.5}
FILES = {"m": "references/proj009data/dce-kqm-m-15m.csv", "jm": "artifacts/mas/xianduan-newdata/run034/roundtrip/raw.csv"}


# ---------- data ----------
def load(name: str, adjust: bool = True) -> pd.DataFrame:
    """m15, jm1 or jm5, with contract-change gaps removed by scaling later prices."""
    product = name.rstrip("0123456789")
    d = pd.read_csv(TDS / FILES[product])
    d["time"] = pd.to_datetime(d["datetime_utc"] if "datetime_utc" in d else d["timestamp"], utc=True)
    d["cst"] = d["time"].dt.tz_convert("Asia/Shanghai")
    d = d[["time", "cst", "open", "high", "low", "close", "volume"]]
    d["roll"] = d["cst"].dt.strftime("%Y-%m-%d %H:%M").isin(ROLLS[product])
    assert d["roll"].sum() == len(ROLLS[product]), "contract-change bars not found"
    if name == "jm5":
        d = resample(d, 5)
    d["raw_open"] = d["open"]
    d["locked"] = locked(d, MINUTES[name])
    if adjust:
        factor = np.ones(len(d))
        for i in np.flatnonzero(d["roll"]):
            factor[i:] *= d["close"].iloc[i - 1] / d["open"].iloc[i]
        # ratios inside factor use raw neighbours, so each gap becomes exactly zero
        for c in ("open", "high", "low", "close"):
            d[c] = d[c] * factor
        d["factor"] = factor
    else:
        d["factor"] = 1.0
    return d.reset_index(drop=True)


def locked(d: pd.DataFrame, minutes: int) -> np.ndarray:
    """+1 / -1 where trading stood at the upper / lower price limit, else 0.

    Sign of a limit: one unchanged price for at least 30 minutes, compared with a day before.
    """
    c, flat = d["close"].to_numpy(float), (d["high"] == d["low"]).to_numpy()
    out, i = np.zeros(len(d), int), 0
    while i < len(d):
        j = i
        while flat[i] and j + 1 < len(d) and flat[j + 1] and c[j + 1] == c[i]:
            j += 1
        if flat[i] and (j - i + 1) * minutes >= 30:
            out[i:j + 1] = np.sign(c[i] - c[max(i - 345 // minutes, 0)])
        i = j + 1
    return out


def resample(d: pd.DataFrame, minutes: int) -> pd.DataFrame:
    """Join 1-minute bars by clock; a bar never spans a break, since breaks are longer than one step."""
    block = d["time"].dt.floor(f"{minutes}min")
    g = d.groupby(block, sort=True)
    out = g.agg(cst=("cst", "first"), open=("open", "first"), high=("high", "max"), low=("low", "min"),
                close=("close", "last"), volume=("volume", "sum"), roll=("roll", "any"))
    return out.rename_axis("time").reset_index()


def macd(close: np.ndarray) -> np.ndarray:
    """Histogram DIF - DEA, averages 12/26/9, started at the first close."""
    def ema(x: np.ndarray, n: int) -> np.ndarray:
        return pd.Series(x).ewm(span=n, adjust=False).mean().to_numpy()
    dif = ema(close, 12) - ema(close, 26)
    return dif - ema(dif, 9)


# ---------- fractals and strokes, as known at each bar ----------
@dataclass
class Fractals:
    """All fractals in order, each with the first raw bar at which it can be seen."""

    known: np.ndarray
    top: np.ndarray
    price: np.ndarray
    anchor: np.ndarray
    center: np.ndarray
    lo: np.ndarray
    hi: np.ndarray
    sparse: tuple


def fractals(d: pd.DataFrame) -> Fractals:
    """Merged bars and fractals from the TDS classes.

    Merging runs left to right and a closed merged bar never changes. The right bar of a
    fractal shows its direction at its first raw bar, so that bar is the time of knowledge.
    """
    bars = [Kline("x", "x", "x", t.to_pydatetime().astimezone(timezone.utc), o, h, l, c, v)
            for t, o, h, l, c, v in zip(d.time, d.open.astype(float), d.high.astype(float), d.low.astype(float),
                                        d.close.astype(float), d.volume.astype(float))]
    merged = MergedKlineSeries.derive_from(KlineTSeries(bars), {"initialization": "UP"}, "memo037")
    fx = FenxingSeries.derive_from(merged, {}, "memo037")
    center = np.array([f.source_start + 1 for f in fx])
    lo, hi = np.array([m.low for m in merged]), np.array([m.high for m in merged])
    return Fractals(np.array([merged[c + 1].source_start for c in center]), np.array([f.kind == "top" for f in fx]),
                    np.array([f.price for f in fx]), np.array([f.anchor_raw_index for f in fx]), center,
                    lo[center], hi[center], (table(lo, np.minimum), table(hi, np.maximum)))


def table(x: np.ndarray, op) -> list:
    out, w = [x], 1
    while 2 * w <= len(x):
        out.append(op(out[-1][:-w], out[-1][w:]))
        w *= 2
    return out


class Strokes:
    """Same choice as memo029 (`BiSeries._solve`), kept up to date one fractal at a time."""

    def __init__(self, fx: Fractals, gap: int) -> None:
        self.fx, self.gap, self.n, self.start = fx, gap, 0, None
        size = len(fx.known)
        self.best, self.prev = np.full(size, -1), np.full(size, -1)

    def good(self, f: int) -> np.ndarray:
        """For fractal f: which earlier fractals can start a stroke that ends there."""
        x = self.fx
        j, i = x.center[f], x.center[:f]
        ok = (x.top[:f] != x.top[f]) & (j - i >= self.gap)
        cand = np.flatnonzero(ok)
        if not len(cand):
            return cand
        i = i[cand]
        level = np.floor(np.log2(j - i + 1) + 1e-12).astype(int)
        lows, highs = np.empty(len(cand)), np.empty(len(cand))
        for v in np.unique(level):
            s = level == v
            right = j - (1 << v) + 1
            lows[s] = np.minimum(x.sparse[0][v][i[s]], x.sparse[0][v][right])
            highs[s] = np.maximum(x.sparse[1][v][i[s]], x.sparse[1][v][right])
        if x.top[f]:
            top_hi, top_lo, bot_hi, bot_lo = x.hi[f], x.lo[f], x.hi[cand], x.lo[cand]
        else:
            top_hi, top_lo, bot_hi, bot_lo = x.hi[cand], x.lo[cand], x.hi[f], x.lo[f]
        return cand[(top_hi > bot_hi) & (bot_lo < top_lo) & (highs <= top_hi) & (lows >= bot_lo)]

    def _extend(self, f: int, cand: np.ndarray) -> None:
        cand = cand[(cand >= self.start) & (self.best[cand] >= 0)]
        if len(cand):
            k = int(np.argmax(self.best[cand]))  # first of the largest, as in the original loop
            self.best[f], self.prev[f] = self.best[cand[k]] + 1, cand[k]

    def add(self) -> list[int]:
        """Take the next fractal and return the route chosen on what is known now."""
        f, self.n = self.n, self.n + 1
        cand = self.good(f)
        if len(cand) and (self.start is None or cand[0] < self.start):
            self.start = int(cand[0])  # an earlier start became possible: choose again from there
            self.best[:], self.prev[:] = -1, -1
            self.best[self.start] = 0
            for g in range(self.start + 1, f + 1):
                self._extend(g, self.good(g))
        elif self.start is not None:
            self._extend(f, cand)
        if self.start is None:
            return []
        reach = np.flatnonzero(self.best[self.start + 1:self.n] >= 1)
        route = [self.start + 1 + int(reach[-1])]
        while route[-1] != self.start:
            route.append(int(self.prev[route[-1]]))
        return route[::-1]


# ---------- pieces, centers, signals ----------
BASE = datetime(2000, 1, 1, tzinfo=timezone.utc)
_cache: dict = {}


def piece(k: int, x0: int, x1: int, p0: float, p1: float, lo: float, hi: float) -> Segment:
    """Input record of the TDS center scan. Times only need to be in order, so bar numbers serve."""
    key = (k, x0, x1, p0, p1, lo, hi)
    if key not in _cache:
        end = BASE + timedelta(minutes=int(x1))
        _cache[key] = Segment(k, "memo037", k, k + 1, float(x0), float(x1), BASE + timedelta(minutes=int(x0)), end,
                              float(p0), float(p1), float(lo), float(hi), 1 if p1 > p0 else -1, end)
    return _cache[key]


def pieces_from_route(fx: Fractals, route: list[int], level: str, seg_mode: str, early: bool = False) -> list[Segment]:
    price, anchor = fx.price[route], fx.anchor[route]
    if level == "stroke":
        n = len(route) - 1 if early else len(route) - 2  # the last stroke is still open
        return [piece(k, anchor[k], anchor[k + 1], price[k], price[k + 1], min(price[k:k + 2]), max(price[k:k + 2]))
                for k in range(n)]
    found = recognize([float(p) for p in price], seg_mode)["confirmed"]
    return [piece(k, anchor[a], anchor[b], price[a], price[b], price[a:b + 1].min(), price[a:b + 1].max())
            for k, (a, b) in enumerate(found)]


@dataclass(frozen=True)
class Signal:
    """One buy (+1) or sell (-1) point. `known` is the bar at whose close it is first seen."""

    kind: int
    side: int
    point: int
    price: float
    invalid: float
    target: float
    known: int


def area(hist: np.ndarray, x0: float, x1: float, side: int) -> float:
    return float(np.maximum(side * hist[int(x0) + 1:int(x1) + 1], 0).sum())


def first_kind(p: list[Segment], hist: np.ndarray) -> tuple[int, int, float, float, float] | None:
    """(kind, side, point, invalid level, DD or GG) if the newest piece ends a trend by divergence."""
    if len(p) < 9:
        return None
    c = scan_zhongshus(p).centers
    if len(c) < 2 or not (c[-1].closed and c[-2].closed):
        return None
    a, b = c[-2], c[-1]
    way = p[b.terminal].direction
    if p[a.terminal].direction != way or p[-1].direction != way or len(p) - b.terminal < 3:
        return None
    ma, mb = p[a.start:a.terminal], p[b.start:b.terminal]
    if way < 0:
        apart, edge = max(s.high for s in mb) < min(s.low for s in ma), min(s.low for s in mb)
        new = p[-1].end_price < min(s.low for s in p[a.terminal:-1])
    else:
        apart, edge = min(s.low for s in mb) > max(s.high for s in ma), max(s.high for s in mb)
        new = p[-1].end_price > max(s.high for s in p[a.terminal:-1])
    if not (apart and new) or b.start - a.terminal > len(p) - b.terminal:
        return None
    strong = area(hist, p[a.terminal].start_x, p[b.start].start_x, way)
    weak = area(hist, p[b.terminal].start_x, p[-1].end_x, way)
    if not weak < strong:
        return None
    return 1, -way, int(p[-1].end_x), p[-1].end_price, edge


def signals_now(p: list[Segment], hist: np.ndarray) -> list[tuple]:
    """Signals whose last piece is the newest completed piece: (kind, side, point, price, invalid, target)."""
    out = []
    if len(p) < 4:
        return out
    last = p[-1]
    closed = [c for c in scan_zhongshus(p).centers if c.closed]
    if closed and closed[-1].confirmation == len(p) - 1:
        c = closed[-1]
        side = p[c.terminal].direction
        out.append((3, side, int(last.end_x), last.end_price, c.high if side > 0 else c.low, p[c.terminal].end_price))
    one = first_kind(p, hist)
    if one:
        out.append((1, one[1], one[2], last.end_price, one[3], one[4]))
    two = first_kind(p[:-2], hist)
    if two and two[1] * (last.end_price - two[3]) > 0:
        out.append((2, two[1], int(last.end_x), last.end_price, two[3], two[4]))
    return out


def run(d: pd.DataFrame, level: str, stroke_mode: str = "strong", seg_mode: str = "strong", early: bool = False) -> dict:
    """Walk through the bars. The structure can only change when a new fractal is known."""
    fx, hist = fractals(d), macd(d["close"].to_numpy(float))
    strokes = Strokes(fx, 4 if stroke_mode == "strong" else 3)
    seen: set = set()
    fired: list[Signal] = []
    old: tuple = ()
    p: list[Segment] = []
    changed = 0
    for f, t in enumerate(fx.known):
        route = strokes.add()
        key = tuple(route)
        if key == old or len(route) < 3:
            continue
        old = key
        before, p = p, pieces_from_route(fx, route, level, seg_mode, early)
        if p == before:
            continue
        changed += p[:len(before)] != before  # a completed piece was altered or withdrawn
        for s in signals_now(p, hist):
            if s[:3] not in seen:
                seen.add(s[:3])
                fired.append(Signal(*s, known=int(t)))
    final = [Signal(*s, known=s[2]) for m in range(4, len(p) + 1) for s in signals_now(p[:m], hist)]
    return {"fired": fired, "final": final, "pieces": p, "centers": scan_zhongshus(p).centers if p else (),
            "rewrites": changed, "strokes": len(route) - 1}
