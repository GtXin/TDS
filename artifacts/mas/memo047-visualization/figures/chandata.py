"""Load real run031 bars, strokes and segments; derive centers with the memo022 scanner.

Input: artifacts/mas/xianduan-family/run031/full/bi-strong_xd-strong/table.csv
(DCE soybean meal KQ.m@m, 15m, provenance in context.csv). Centers are computed by
chanlab.algo._zhongshu_scan.scan_zhongshus applied to strokes (stroke level) and to
segments (segment level). MACD is the standard 12/26/9 on close.
"""
from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

import numpy as np

from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus

ROOT = Path(__file__).resolve().parents[4]
TABLE = ROOT / "artifacts/mas/xianduan-family/run031/full/bi-strong_xd-strong/table.csv"


def ids(s: str) -> list[int]:
    return [] if s in ("NA", "", "[]") else json.loads(s)


@dataclass
class Data:
    t: list[datetime]
    o: np.ndarray
    h: np.ndarray
    l: np.ndarray
    c: np.ndarray
    mk: list[int]
    bi: list[tuple[int, float, int, float, int]]  # (x0, p0, x1, p1, dir)
    xd: list[tuple[int, float, int, float, int]]


def legs(rows, prefix):
    start, end = {}, {}
    for i, r in enumerate(rows):
        for k in ids(r[f"{prefix}_start_ids"]):
            start[k] = i
        for k in ids(r[f"{prefix}_end_ids"]):
            end[k] = i
    out = []
    for k in sorted(start):
        if k not in end:
            continue
        a, b = start[k], end[k]
        d = 1 if rows[a][f"{prefix}_direction"] == "up" else -1
        p0 = float(rows[a]["low"] if d == 1 else rows[a]["high"])
        p1 = float(rows[b]["high"] if d == 1 else rows[b]["low"])
        out.append((a, p0, b, p1, d))
    return out


def load() -> Data:
    rows = list(csv.DictReader(TABLE.open()))
    f = lambda k: np.array([float(r[k]) for r in rows])
    t = [datetime.fromisoformat(r["timestamp"]) for r in rows]
    mk = [ids(r["mk_ids"])[0] for r in rows]
    return Data(t, f("open"), f("high"), f("low"), f("close"), mk, legs(rows, "bi"), legs(rows, "xd"))


def as_segments(data: Data, lg) -> list[Segment]:
    seg = []
    for i, (a, p0, b, p1, d) in enumerate(lg):
        seg.append(Segment(i, "memo047", i, i + 1, float(a), float(b), data.t[a], data.t[b],
                           p0, p1, min(p0, p1), max(p0, p1), d, data.t[b]))
    return seg


def centers(data: Data, lg):
    """Return (x0, x1, low, high, closed) for every center the memo022 scanner finds on legs lg."""
    seg = as_segments(data, lg)
    out = []
    for c in scan_zhongshus(seg).centers:
        x0 = seg[c.start].start_x
        x1 = seg[c.terminal].end_x if c.terminal is not None else seg[-1].end_x
        out.append((x0, x1, c.low, c.high, c.closed))
    return out


def macd(c: np.ndarray, fast=12, slow=26, sig=9):
    def ema(x, n):
        a, y = 2 / (n + 1), np.empty_like(x)
        y[0] = x[0]
        for i in range(1, len(x)):
            y[i] = a * x[i] + (1 - a) * y[i - 1]
        return y
    dif = ema(c, fast) - ema(c, slow)
    dea = ema(dif, sig)
    return dif, dea, 2 * (dif - dea)


if __name__ == "__main__":
    d = load()
    print(len(d.t), "bars", len(d.bi), "strokes", len(d.xd), "segments")
    bc = centers(d, d.bi)
    print(len(bc), "stroke-level centers;", len(centers(d, d.xd)), "segment-level centers")
    # find windows of ~260 bars with 2-3 stroke centers
    for x0 in range(0, len(d.t) - 260, 130):
        inside = [c for c in bc if c[0] >= x0 and c[1] <= x0 + 260]
        nb = sum(1 for b in d.bi if b[0] >= x0 and b[2] <= x0 + 260)
        if len(inside) >= 2:
            print(x0, len(inside), nb, [(int(c[0]), int(c[1]), c[2], c[3]) for c in inside])


def merged_records():
    """Exact merged K-line records (id, low, high, source_start, source_stop) from run031 context.csv."""
    import sys as _s
    csv.field_size_limit(_s.maxsize)
    ctx = TABLE.with_name("context.csv")
    rows = {r["key"]: r["value"] for r in csv.DictReader(ctx.open())}
    m = json.loads(rows["chanlab.merged_features.v1"])
    return next(iter(m.values()))["records"]
