"""Rebuild raw prefixes 1..500. Run with PYTHONPATH=src and python -B from repo root."""

import hashlib
import itertools
import json
from pathlib import Path

from extract import M22, MODES, SAMPLE, sha

from chanlab.algo._zhongshu_input import project_xianduans
from chanlab.algo.bi import BiSeries
from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.kline import KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries
from chanlab.algo.xianduan import XianduanSeries

OUT = Path(__file__).with_suffix(".json")
LIMIT = 500


def snapshot(raw, n, source_hash):
    # Supply only the first n bars. Do not inherit full-series context or features.
    bars = KlineTSeries(raw[:n])
    merged = MergedKlineSeries.derive_from(bars, {"initialization": "UP"}, "memo015")
    fx = FenxingSeries.derive_from(merged, {}, "memo019")
    for bm in ("strong", "weak"):
        pens = BiSeries.derive_from(fx, {"distance_mode": bm}, "memo029")
        for xm in ("strong", "weak"):
            mode = f"{bm}/{xm}"
            xd = XianduanSeries.derive_from(pens, {"xd_mode": xm})
            key = f"{source_hash}/{n}/UP/{mode}"
            segments = project_xianduans(xd, hashlib.sha256(key.encode()).hexdigest())
            rows = []
            assert len(segments) == len(xd)
            for i, s in enumerate(segments):
                assert s.id == i and xd[i].status == "confirmed"
                assert 0 <= s.start_x < s.end_x < n
                assert s.end_time <= s.confirmed_at <= bars[-1].timestamp
                if i:
                    previous = segments[i - 1]
                    assert previous.end_price == s.start_price
                    assert previous.source_stop == s.source_start
                    assert previous.end_x == s.start_x
                members = pens[s.source_start : s.source_stop]
                prices = [members[0].start_price, *(p.end_price for p in members)]
                row = [s.start_price, s.end_price, s.low, s.high]
                assert row == [prices[0], prices[-1], min(prices), max(prices)]
                rows.append(row)
            yield mode, rows


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    baseline = json.loads((M22 / "baseline-hashes.json").read_bytes())
    paths = sorted(Path(name) for name in baseline if Path(name).parent == SAMPLE)
    assert len(paths) == 2 and all(sha(p) == baseline[str(p)] for p in paths)
    raw = KlineTSeries.read_csv(*paths)
    assert len(raw) == 10060
    fingerprint = "/".join(sha(p) for p in paths)
    data = {mode: [] for mode in MODES}
    for n in range(1, LIMIT + 1):
        try:
            for mode, rows in snapshot(raw, n, fingerprint):
                data[mode].append(rows)
        except Exception as exc:
            exc.add_note(f"Raw prefix length {n}")
            raise
    for mode, paths in data.items():
        assert len(paths) == LIMIT
        print(mode, "nonempty", sum(bool(p) for p in paths), "final", len(paths[-1]))
        for n, (before, after) in enumerate(itertools.pairwise(paths), start=2):
            if before != after[: len(before)]:
                print("  revision", n - 1, "->", n, before, "=>", after)
    OUT.write_text(json.dumps(data, allow_nan=False, separators=(",", ":")) + "\n")
    print(OUT.name, sha(OUT))


if __name__ == "__main__":
    main()
