"""Rebuild fixed memo022 chart inputs. Run from repository root with PYTHONPATH=src."""

import csv
import hashlib
import json
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

from chanlab.algo._zhongshu_input import project_xianduans
from chanlab.algo.bi import BiSeries
from chanlab.algo.chan_table import ChanTable
from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.kline import KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries
from chanlab.algo.xianduan import XianduanSeries

OUT = Path(__file__).resolve().parent / "real.json"
M22 = Path("artifacts/mas/memo022-zs")
M31 = Path("artifacts/mas/xianduan-family/run031/full")
ORIGINAL = Path("references/proj009data/dce-kqm-m-15m.csv")
SAMPLE = Path("samples/chan_table")
MODES = {"strong/strong": 53, "strong/weak": 57, "weak/strong": 79, "weak/weak": 89}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_raw():
    provenance = json.loads(ORIGINAL.with_name("provenance.json").read_bytes())
    assert sha(ORIGINAL) == provenance["sha256"]
    baseline = json.loads((M22 / "baseline-hashes.json").read_bytes())
    sources = [Path(name) for name in baseline if Path(name).parent == SAMPLE]
    assert len(sources) == 2
    for path in sources:
        assert sha(path) == baseline[str(path)]
    raw = KlineTSeries.read_csv(*sorted(sources))
    assert len(raw) == provenance["row_count"] == 10060
    chart = json.loads((M22 / "chart-source.json").read_bytes())
    with ORIGINAL.open(newline="") as source:
        rows = zip(csv.DictReader(source), raw, chart["raw"], strict=True)
        for i, (record, bar, point) in enumerate(rows):
            assert record["symbol"] == bar.symbol and record["period"] == bar.period
            assert datetime.fromisoformat(record["datetime_utc"]) == bar.timestamp
            assert bar.timestamp.timestamp() == int(record["timestamp"])
            assert point["x"] == i and point["utc"] == bar.timestamp.isoformat()
            for name in ("open", "high", "low", "close", "volume"):
                assert float(record[name]) == getattr(bar, name)
                if name != "volume":
                    assert point[name] == getattr(bar, name)

    merged = MergedKlineSeries.derive_from(raw, {"initialization": "UP"}, "memo015")
    fx = FenxingSeries.derive_from(merged, {}, "memo019")
    assert (len(merged), len(fx)) == (6200, 3027)
    for f, point in zip(fx, chart["fx"], strict=True):
        x = f.anchor_raw_index
        assert (point["id"], point["x"], point["price"], point["kind"]) == (
            f.id,
            x,
            f.price,
            f.kind,
        )
        assert f.price == (raw[x].high if f.kind == "top" else raw[x].low)
    return fx, baseline


def extract(mode, pens, baseline, reference):
    bm, xm = mode.split("/")
    key = f"bi-{bm}_xd-{xm}"
    table, context = (M31 / key / name for name in ("table.csv", "context.csv"))
    for path in (table, context):
        assert sha(path) == baseline[str(path)]

    fixed = ChanTable.read_csv(table, context).feature_series[key]
    upstream = fixed.source_series
    merged = pens.source_series.source_series
    for fresh in (pens, pens.source_series, merged):
        assert tuple(upstream) == tuple(fresh)
        upstream = upstream.source_series
    assert tuple(upstream) == tuple(merged.source_series)
    rebuilt = XianduanSeries.derive_from(pens, {"xd_mode": xm})
    assert fixed.items == rebuilt.items and fixed.tail == rebuilt.tail
    projected = project_xianduans(fixed, sha(context))
    assert len(projected) == MODES[mode]
    fx = pens.source_series
    inputs = reference[key]
    for pen, coords in zip(pens, inputs["pens"], strict=True):
        start, end = fx[pen.start_fenxing_index], fx[pen.end_fenxing_index]
        assert coords == [
            start.anchor_raw_index,
            start.price,
            end.anchor_raw_index,
            end.price,
        ]
        assert (pen.start_price, pen.end_price) == (start.price, end.price)

    rows, beyond = [], []
    for i, (s, saved) in enumerate(zip(projected, inputs["segments"], strict=True)):
        assert (
            s.id == i and fixed[i].status == "confirmed" and s.confirmed_at is not None
        )
        assert {
            k: v.isoformat() if isinstance(v, datetime) else v
            for k, v in asdict(s).items()
        } == saved
        a, b = s.source_start, s.source_stop
        assert 0 <= a < b <= len(pens)
        if i:
            prev = projected[i - 1]
            assert prev.source_stop == a and prev.end_x == s.start_x
            assert prev.end_time == s.start_time and prev.end_price == s.start_price
            assert prev.direction == -s.direction
        prices = [pens[a].start_price]
        for j in range(a, b):
            pen = pens[j]
            assert pen.id == j and pen.start_price == prices[-1]
            prices.append(pen.end_price)
        row = [s.start_price, s.end_price, s.low, s.high]
        assert row == [prices[0], prices[-1], min(prices), max(prices)]
        if (s.low, s.high) != (min(row[:2]), max(row[:2])):
            beyond.append(i)
        rows.append(row)
    print(
        mode,
        len(pens),
        len(rows),
        projected[0].source_start,
        projected[-1].source_stop,
        beyond,
        fixed.tail,
        flush=True,
    )
    return rows


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    fx, baseline = check_raw()
    reference = json.loads((M22 / "results.json").read_bytes())
    paths = {}
    for bm, count in (("strong", 480), ("weak", 682)):
        pens = BiSeries.derive_from(fx, {"distance_mode": bm}, "memo029")
        assert len(pens) == count
        for xm in ("strong", "weak"):
            mode = f"{bm}/{xm}"
            paths[mode] = extract(mode, pens, baseline, reference)
    assert list(paths) == list(MODES)
    OUT.write_text(json.dumps(paths, indent=2, allow_nan=False) + "\n")
    print("real.json SHA-256", sha(OUT))


if __name__ == "__main__":
    main()
