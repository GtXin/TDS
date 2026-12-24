"""Show memo022 centers and outer ranges for a price path of segment endpoints."""
import sys
from datetime import UTC, datetime, timedelta
from itertools import pairwise
from chanlab.algo._zhongshu_scan import Segment

def legs(prices):
    """Completed segments from endpoint prices (same as tests/test_zoushi_scan.py)."""
    t0 = datetime(2024, 1, 1, tzinfo=UTC)
    return tuple(Segment(i, "fixture", i * 3, (i + 1) * 3, float(i), float(i + 1), t0 + timedelta(hours=i),
                         t0 + timedelta(hours=i + 1), a, b, min(a, b), max(a, b), 1 if b > a else -1,
                         t0 + timedelta(hours=i + 3)) for i, (a, b) in enumerate(pairwise(prices)))
from chanlab.algo._zhongshu_scan import scan_zhongshus

def show(prices):
    X = legs(prices); Z = scan_zhongshus(X).centers
    out = []
    for i, z in enumerate(Z):
        e = z.terminal
        mem = X[z.start:(e if e is not None else len(X))]
        if e is not None and e == z.start: mem = X[z.start:e+1]
        lo = min(x.low for x in mem) if mem else z.low; hi = max(x.high for x in mem) if mem else z.high
        out.append(f"Z{i} s={z.start} e={e} q={z.confirmation} core=[{z.low:g},{z.high:g}] outer(s:e)=[{lo:g},{hi:g}]")
    return out

if __name__ == "__main__":
    for arg in sys.argv[1:]:
        p = [float(v) for v in arg.split(",")]
        print(arg); [print("  ", l) for l in show(p)]
