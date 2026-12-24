"""Audit two examples through raw, FX, Bi, XD and center inputs. No result of a candidate is used."""

import json
import sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(D / "inputs"))
from prefixes import raw_source
from replay import unpack
from rerun import signs, tag

from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.kline import KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries
from chanlab.algo.xianduan import recognize


def main():
    assert __debug__
    merged = {}
    for fname in ("direct", "supplement"):
        merged.update(
            {int(k): v for k, v in unpack(D / "inputs" / (fname + ".json.gz")).items()}
        )
    raw = raw_source()
    result = {}
    mode = "strong/strong"
    for n in [
        729,
        730,
        731,
        744,
        745,
        837,
        838,
        858,
        1608,
        1811,
        1812,
        1813,
        1814,
        1815,
        10060,
    ]:
        data = merged[n]
        bars = KlineTSeries(raw[:n])
        m = MergedKlineSeries.derive_from(bars, {"initialization": "UP"}, "memo015")
        f = FenxingSeries.derive_from(m, {}, "memo019")
        route = data["strong"]
        assert len(f) == data["nf"]
        p = [[j, f[j].anchor_raw_index, f[j].price] for j in route]
        sol = recognize([a[2] for a in p], "strong")
        ids = data[mode]
        c = signs(mode, n, ids)
        ev = [[*k, *v] for k, v in c.items()]
        assert len(ids) == len(sol["confirmed"])
        deps = []
        for row, (a, b), proof in zip(
            ids, sol["confirmed"], sol["witnesses"], strict=True
        ):
            d = proof["dep_endpoint"]
            assert row[9:] == [a, b]
            last = f[route[d]]
            right = m[last.source_stop - 1]
            assert row[8] == right.source_stop - 1
            deps.append(
                {
                    "segment": [a, b],
                    "type": proof["kind"],
                    "depends_on_pen_endpoint": d,
                    "fx": p[d],
                    "right_window": [right.source_start, right.source_stop - 1],
                }
            )
        result[n] = {
            "last_bar": tag(n - 1),
            "pens": len(p) - 1,
            "knots": p,
            "segments": ids,
            "certificates": deps,
            "tail": sol["tail"],
            "closures": ev,
        }
    A = result[744]
    B = result[745]
    assert A["knots"][:-1] == B["knots"][:-1]
    assert [a["knots"][-1][0] for a in (A, B)] == [219, 223]
    for n in (729, 745, 837):
        assert result[n]["closures"] == []
    assert [len(result[t]["segments"]) for t in (729, 730, 744, 745)] == [3, 5, 5, 3]
    for n in (730, 731, 744):
        assert result[n]["closures"][0][:3] == ["S", 702, 2699.0]
    for n in (838, 858):
        assert result[n]["closures"][0][:3] == ["S", 810, 2655.0]
    assert len(result[1811]["segments"]) == 9
    for n, ev in [
        (1812, 1811),
        (1813, 1812),
        (1814, 1812),
        (1815, 1814),
        (10060, 1814),
    ]:
        row = result[n]["closures"][1]
        assert row[:3] == ["B", 1607, 2820.0] and row[-2] == ev
        assert row[3] == (4, 8, 9, 2616.0, 2655.0, 772, 1187, 1539, 1607)
    assert all(
        result[n]["segments"][9][:8] == result[1812]["segments"][9][:8]
        for n in [1813, 1814, 1815, 10060]
    )
    print("n=744..745", [(a["knots"][-2:], a["tail"]) for a in (A, B)])
    print("row 702", tag(702), "row 1607", tag(1607))
    for n in [730, 744, 745, 838, 1812, 1813, 1814, 1815, 10060]:
        a = result[n]
        j = 4 if n < 1600 else 9
        print(
            n,
            a["last_bar"],
            len(a["segments"]),
            a["certificates"][j] if j < len(a["segments"]) else "-",
        )
    (D / "trials" / "trace.json").write_text(
        json.dumps(result, separators=(",", ":")) + "\n"
    )


if __name__ == "__main__":
    main()
