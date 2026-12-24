"""Prepare all raw prefixes of the WX022 sample. Run from the TDS root with PYTHONPATH=src.
No buy/sell rule enters this preparation. Only identical price routes reuse an XD solve.
"""

import csv
import gzip
import itertools
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from pathlib import Path
from time import monotonic

from chanlab.algo.bi import BiSeries
from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.kline import KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries
from chanlab.algo.xianduan import recognize

OUT = Path(__file__).resolve().parent
BASE = Path("artifacts/mas/memo022-zs")
SAMPLE = Path("samples/chan_table")
ORIGINAL = Path("references/proj009data/dce-kqm-m-15m.csv")
MODES = ("strong", "weak")


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def raw_source():
    baseline = json.loads((BASE / "baseline-hashes.json").read_bytes())
    files = sorted(Path(s) for s in baseline if Path(s).parent == SAMPLE)
    assert len(files) == 2 and all(digest(f) == baseline[str(f)] for f in files)
    assert (
        digest(ORIGINAL)
        == json.loads(ORIGINAL.with_name("provenance.json").read_bytes())["sha256"]
    )
    raw = KlineTSeries.read_csv(*files)
    assert len(raw) == 10060
    chart = json.loads((BASE / "chart-source.json").read_bytes())
    with ORIGINAL.open(newline="") as stream:
        for i, (r, k, c) in enumerate(
            zip(csv.DictReader(stream), raw, chart["raw"], strict=True)
        ):
            assert int(r["timestamp"]) == k.timestamp.timestamp()
            assert r["symbol"] == k.symbol and r["period"] == k.period
            assert k.timestamp.isoformat() == c["utc"] and i == c["x"]
            for field in ("open", "high", "low", "close", "volume"):
                assert float(r[field]) == getattr(k, field)
                if field != "volume":
                    assert c[field] == getattr(k, field)
    return raw


def get_inputs():
    raw = raw_source()
    m = MergedKlineSeries.derive_from(raw, {"initialization": "UP"}, "memo015")
    f = FenxingSeries.derive_from(m, {}, "memo019")
    assert (len(m), len(f)) == (6200, 3027)
    # The first raw of the right neighbour already has the final direction.
    # Later in-place merges move both bounds weakly in that same direction.
    for i in range(1, len(m)):
        a, b = m[i - 1 : i + 1]
        r = raw[b.source_start]
        assert (
            a.high < r.high and a.low < r.low and b.high >= r.high and b.low >= r.low
        ) or (a.high > r.high and a.low > r.low and b.high <= r.high and b.low <= r.low)
    # [FX price, raw index, first prefix length with right neighbour, final right prefix length]
    rows = [
        [
            p.price,
            p.anchor_raw_index,
            m[p.source_stop - 1].source_start + 1,
            m[p.source_stop - 1].source_stop,
        ]
        for p in f
    ]
    assert all(x[1] < x[2] <= x[3] <= len(raw) for x in rows)
    assert all(x[3] < y[2] for x, y in itertools.pairwise(rows))
    state = {"raw": len(raw), "fx": rows}
    for bm in MODES:
        gap = 4 if bm == "strong" else 3
        route, best, prev = BiSeries._solve(f, gap)
        assert route[0] == 0 and len(route) - 1 == (480 if gap == 4 else 682)
        # Verify that no earlier bar can have any stroke before 0 first connects.
        first = next(j for j in range(len(best)) if best[j] > 0)
        assert not any(
            BiSeries._check_pair(f, i, j, gap)[0]
            for j in range(first)
            for i in range(j)
        )
        state[bm] = {"prev": prev, "ends": [j for j, x in enumerate(best) if x > 0]}
        print(bm, first, len(state[bm]["ends"]), len(route) - 1, flush=True)
    return state


def jobs(st):
    # XD030-E recognize uses only the ordered Bi prices, not their times.
    for bm in MODES:
        data = st[bm]
        for j in data["ends"]:
            route = BiSeries._recover(data["prev"], 0, j)
            assert len(route) > 1
            yield bm, j, tuple(st["fx"][i][0] for i in route)


def recognize_route(work):
    prices, xm = work
    result = recognize(prices, xm)
    return [
        [a, b, w["dep_endpoint"]]
        for (a, b), w in zip(result["confirmed"], result["witnesses"], strict=True)
    ]


def run(st, count):
    plan = {}
    for bm, j, prices in jobs(st):
        for xm in MODES:
            plan.setdefault((prices, xm), []).append((bm, j, xm))
    # Largest jobs first. Checkpoint complete solves so interruptions are restartable.
    log = OUT / "checkpoint.jsonl"
    done = {}
    if log.exists():
        for line in log.read_text().splitlines():
            obj = json.loads(line)
            for bm, j, xm in obj[0]:
                done[bm, j, xm] = obj[1]
    pending = [w for w in plan if plan[w][0] not in done]
    pending.sort(key=lambda w: (-len(w[0]), w[1]))
    print("jobs", len(plan), len(pending), "workers", count, flush=True)
    start = monotonic()
    with ProcessPoolExecutor(max_workers=count) as pool, log.open("a") as stream:
        for i, (w, ans) in enumerate(
            zip(pending, pool.map(recognize_route, pending), strict=True), 1
        ):
            print(
                json.dumps([plan[w], ans], separators=(",", ":")),
                file=stream,
                flush=True,
            )
            for bm, j, xm in plan[w]:
                done[bm, j, xm] = ans
            if i % 50 == 0 or i in (1, 5, 10, len(pending)):
                print(
                    "solved",
                    i,
                    "of",
                    len(pending),
                    "prices",
                    len(w[0]),
                    "elapsed",
                    round(monotonic() - start, 1),
                    flush=True,
                )
    st["segments"] = {
        f"{bm}/{xm}": {j: done[bm, j, xm] for j in st[bm]["ends"]}
        for bm in MODES
        for xm in MODES
    }
    packed = json.dumps(st, separators=(",", ":"), sort_keys=True).encode()
    target = OUT / "prefixes.json.gz"
    target.write_bytes(gzip.compress(packed, mtime=0))
    assert gzip.decompress(target.read_bytes()) == packed
    print("complete", len(done), digest(target), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    state = get_inputs()
    if len(sys.argv) > 1:
        run(state, int(sys.argv[1]))
