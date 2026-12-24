"""Spot checks from raw bars only. No route compression. Save every segment field used in replay."""

import gzip
import json
import sys
from hashlib import sha256

from prefixes import MODES, OUT, digest, raw_source

from chanlab.algo._zhongshu_input import project_xianduans
from chanlab.algo.bi import BiSeries
from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.kline import KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries
from chanlab.algo.xianduan import XianduanSeries

GRID = (
    1,
    2,
    4,
    19,
    84,
    121,
    255,
    359,
    360,
    391,
    392,
    393,
    450,
    500,
    501,
    621,
    810,
    857,
    858,
    999,
    1000,
    1608,
    1815,
    2417,
    3000,
    4567,
    5000,
    6019,
    7100,
    8512,
    9317,
    10059,
    10060,
)


def from_raw(raw, n):
    bars = KlineTSeries(raw[:n])
    ix = {k.timestamp: i for i, k in enumerate(bars)}
    merged = MergedKlineSeries.derive_from(bars, {"initialization": "UP"}, "memo015")
    fx = FenxingSeries.derive_from(merged, {}, "memo019")
    result = {"nf": len(fx)}
    for bm in MODES:
        pens = BiSeries.derive_from(fx, {"distance_mode": bm}, "memo029")
        route = (
            [pens[0].start_fenxing_index] + [p.end_fenxing_index for p in pens]
            if pens
            else []
        )
        result[bm] = route
        for xm in MODES:
            xd = XianduanSeries.derive_from(pens, {"xd_mode": xm})
            snapshot_id = sha256(f"direct/{n}/{bm}/{xm}".encode()).hexdigest()
            xs = project_xianduans(xd, snapshot_id)
            rows = []
            for s in xs:
                p, q = s.source_start, s.source_stop
                assert (
                    s.id == len(rows)
                    and ix[s.start_time] == s.start_x
                    and ix[s.end_time] == s.end_x
                )
                hits = [(fx[t].price, fx[t].anchor_raw_index) for t in route[p : q + 1]]
                rows.append(
                    [
                        s.start_price,
                        s.end_price,
                        s.low,
                        s.high,
                        int(s.start_x),
                        int(s.end_x),
                        [t for v, t in hits if v == s.low],
                        [t for v, t in hits if v == s.high],
                        ix[s.confirmed_at],
                        p,
                        q,
                    ]
                )
            result[bm + "/" + xm] = rows
    return result


def main(values):
    assert __debug__
    target = OUT / ("supplement.json.gz" if values else "direct.json.gz")
    raw = raw_source()
    result = {}
    for n in sorted({int(v) for v in values} if values else GRID):
        assert 0 < n <= len(raw)
        d = from_raw(raw, n)
        result[n] = d
        print(
            n,
            d["nf"],
            [len(d[bm + "/" + xm]) for bm in MODES for xm in MODES],
            flush=True,
        )
    target.write_bytes(
        gzip.compress(json.dumps(result, separators=(",", ":")).encode(), mtime=0)
    )
    print("completed", len(result), target.name, digest(target), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
