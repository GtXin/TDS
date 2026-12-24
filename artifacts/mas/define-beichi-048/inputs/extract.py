"""Rebuild the WX048 chart inputs. Run from the repository root with PYTHONPATH=src:."""

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import asdict
from pathlib import Path

from chanlab.algo._zhongshu_input import project_xianduans
from chanlab.algo._zhongshu_scan import scan_zhongshus
from chanlab.algo._zoushi_scan import Members, scan_zoushi
from chanlab.algo.chan_table import ChanTable
from chanlab.algo.kline import KlineTSeries
from chanlab.algo.xianduan import XianduanSeries
from experiments.zhongshu022.run import INPUT, MODES, OUT, audit, digest, json_default

OUTPUT = Path(__file__).with_name("real.json")
WX023 = Path("artifacts/mas/memo023-zs/results.json")
SOURCE = Path("references/proj009data/dce-kqm-m-15m.csv")
SAMPLE = "samples/chan_table/dce-KQ.m-at-m_15m_20241028_20260819_{}_v20261108.csv"
# Segments, closed, open, located crossings.
EXPECTED = {
    "strong/strong": (53, 8, 0, 16),
    "strong/weak": (57, 8, 0, 16),
    "weak/strong": (79, 11, 1, 23),
    "weak/weak": (89, 14, 1, 28),
}


def exact_int(x: float) -> int:
    if int(x) != x:
        raise ValueError(f"fractional price or raw index in frozen sample: {x}")
    return int(x)


def serialized(value: object) -> object:
    """Match the WX022 representation of timestamps and tuple fields."""
    return json.loads(json.dumps(value, default=json_default, allow_nan=False))


def extract() -> bytes:
    if not __debug__:
        raise RuntimeError("Checks require a Python interpreter without -O")
    baseline = json.loads((OUT / "baseline-hashes.json").read_text())
    chart = json.loads((OUT / "chart-source.json").read_text())
    wx22 = json.loads((OUT / "results.json").read_text())
    wx23 = json.loads(WX023.read_text())
    assert set(wx22) == set(wx23) == set(MODES)
    sample = Path(SAMPLE.format("chan_table"))
    context = Path(SAMPLE.format("context"))
    for path in (sample, context):
        assert digest(path) == baseline[str(path)], path
    provenance = json.loads(SOURCE.with_name("provenance.json").read_text())
    assert digest(SOURCE) == provenance["sha256"]
    raw = KlineTSeries.read_csv(sample, context)
    times = {bar.timestamp: x for x, bar in enumerate(raw)}
    assert len(times) == len(raw) == provenance["row_count"] == 10_060
    bars = []
    with SOURCE.open(newline="") as stream:
        for x, (bar, src, ref) in enumerate(
            zip(raw, csv.DictReader(stream), chart["raw"], strict=True)
        ):
            assert (bar.symbol, bar.period) == (src["symbol"], src["period"])
            assert bar.timestamp.isoformat() == src["datetime_utc"].replace(
                "Z", "+00:00"
            )
            assert bar.volume == float(src["volume"])
            prices = {k: float(src[k]) for k in ("open", "high", "low", "close")}
            assert all(getattr(bar, k) == v for k, v in prices.items())
            assert ref == {"x": x, "utc": bar.timestamp.isoformat(), **prices}, x
            bars.append([exact_int(p) for p in (bar.high, bar.low, bar.close)])

    output = {}
    for mode in MODES:
        key = mode.removeprefix("bi-").replace("_xd-", "/")
        table_path, ctx = (
            INPUT / mode / f"{name}.csv" for name in ("table", "context")
        )
        for path in (table_path, ctx):
            assert digest(path) == baseline[str(path)], path
        table = ChanTable.read_csv(table_path, ctx)
        assert tuple(table.source_series) == tuple(raw), mode
        series = table.feature_series[mode]
        assert isinstance(series, XianduanSeries)
        pens = series.source_series
        fx = pens.source_series
        assert [
            {"id": f.id, "x": f.anchor_raw_index, "price": f.price, "kind": f.kind}
            for f in fx
        ] == chart["fx"], mode
        xs = project_xianduans(series, digest(ctx))
        assert serialized([asdict(x) for x in xs]) == wx22[mode]["segments"], mode
        assert serialized(series.tail) == wx22[mode]["upstream_tail"], mode
        segments = []
        for i, x in enumerate(xs):
            a = fx[pens[x.source_start].start_fenxing_index]
            b = fx[pens[x.source_stop - 1].end_fenxing_index]
            merged = fx.source_series[a.source_start + 1 : b.source_start + 2]
            assert (x.low, x.high) == (
                min(m.low for m in merged),
                max(m.high for m in merged),
            )
            assert i == x.id and (x.start_x, x.end_x) == (
                times[x.start_time],
                times[x.end_time],
            )
            prices = (x.start_price, x.end_price, x.low, x.high)
            segments.append(
                [
                    *map(exact_int, prices),
                    exact_int(x.start_x),
                    exact_int(x.end_x),
                    times[x.confirmed_at],
                ]
            )

        result = scan_zhongshus(xs)
        assert serialized(asdict(result)) == wx22[mode]["result"], mode
        independent = audit(xs)
        closed = sum(z.closed for z in result.centers)
        counts = (
            len(xs),
            closed,
            len(result.centers) - closed,
            independent["crossings"],
        )
        assert counts == EXPECTED[key], (key, counts)
        policy = Members.BEFORE_TERMINAL
        zs = scan_zoushi(xs, result.centers, policy)
        assert serialized(asdict(zs)) == wx23[mode]["policies"][policy.value], mode
        centers = []
        for z, outer, ref in zip(
            result.centers, zs.outers, wx23[mode]["centers"], strict=True
        ):
            s, e, q = z.start, z.terminal, z.confirmation
            assert ref == {"start": s, "terminal": e, "D": z.low, "G": z.high}
            assert z.formation_at == max(x.confirmed_at for x in xs[s : s + 3])
            if e is None:
                assert q is z.right is z.confirmed_at is None and outer.provisional
            else:
                assert q == e + 1 and not outer.provisional
                assert z.confirmed_at == max(x.confirmed_at for x in xs[s : q + 1])
            assert outer.low == min(x.low for x in xs[s:e])
            assert outer.high == max(x.high for x in xs[s:e])
            centers.append(
                {
                    "s": s,
                    "d": exact_int(z.low),
                    "g": exact_int(z.high),
                    "e": e,
                    "q": q,
                    "left": z.left.x if z.left else None,
                    "right": z.right.x if z.right else None,
                    "dd": exact_int(outer.low),
                    "gg": exact_int(outer.high),
                }
            )
        output[key] = {"bars": bars, "segments": segments, "centers": centers}
        print(key, counts, independent, "decisions", len(result.decisions), flush=True)
    assert output.keys() == EXPECTED.keys()
    assert sum(len(data["segments"]) for data in output.values()) == 278
    return (json.dumps(output, separators=(",", ":"), allow_nan=False) + "\n").encode()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare without writing")
    args = parser.parse_args()
    payload = extract()
    if args.check:
        if payload != OUTPUT.read_bytes():
            raise SystemExit("real.json differs from the verified extraction")
    else:
        OUTPUT.write_bytes(payload)
    print("verified", OUTPUT.name, len(payload), "bytes", digest(OUTPUT))
