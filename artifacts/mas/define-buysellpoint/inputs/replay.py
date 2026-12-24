"""Read every prefix of the 022 sample in four settings. Bytes in prefixes.json.gz carry
the FX rows, stroke predecessor, every reachable end and the actual XD030-E certificates.
No buy/sell result is used to choose a path. Coordinates below are zero-based raw rows.
"""

import gzip
import json
import sys
from bisect import bisect_left, bisect_right
from collections import Counter
from functools import lru_cache
from itertools import pairwise, product

from prefixes import MODES, OUT, digest, get_inputs, recognize_route

from chanlab.algo.bi import BiSeries

SETTINGS = tuple(a + "/" + b for a, b in product(MODES, repeat=2))
PREV = OUT.parents[1] / "define-zhongshu-043" / "inputs"


def unpack(path):
    return json.loads(gzip.decompress(path.read_bytes()))


class Replay:
    def __init__(self, state=None):
        self.state = unpack(OUT / "prefixes.json.gz") if state is None else state
        self.route = lru_cache(maxsize=16)(self._route)
        self.rows = lru_cache(maxsize=32)(self._rows)
        self.fx = self.state["fx"]
        self.seen = [f[2] for f in self.fx]
        self.raw = self.state["raw"]
        assert self.seen == sorted(set(self.seen))
        assert all(d[3] < e[2] for d, e in pairwise(self.fx))

    def latest(self, bm, n):
        assert 1 <= n <= self.raw
        # Count fractals present, then use the last *reachable* end in this prefix.
        k = bisect_right(self.seen, n)
        ends = self.state[bm]["ends"]
        rank = bisect_left(ends, k)
        return ends[rank - 1] if rank else None

    def _route(self, bm, j):
        if j is None:
            return ()
        return BiSeries._recover(self.state[bm]["prev"], 0, j)

    def _rows(self, mode, j, clock):
        if j is None:
            return []
        bm, xm = mode.split("/")
        route = self.route(bm, j)
        assert self.fx[j][2] <= clock <= self.fx[j][3]
        cert = self.state["segments"][mode].get(str(j))
        if cert is None:
            # Optional short development pass only. Never used in the certified run.
            assert self.state.get("smoke")
            cert = recognize_route(([self.fx[p][0] for p in route], xm))
        out = []
        for p, q, d in cert:
            assert 0 <= p < q <= d < len(route)
            hits = [self.fx[t] for t in route[p : q + 1]]
            a, b = hits[0], hits[-1]
            lo = min(f[0] for f in hits)
            hi = max(f[0] for f in hits)
            ev = min(clock, self.fx[route[d]][3]) - 1
            assert a[1] < b[1] <= ev < clock
            out.append(
                [
                    a[0],
                    b[0],
                    lo,
                    hi,
                    a[1],
                    b[1],
                    [f[1] for f in hits if f[0] == lo],
                    [f[1] for f in hits if f[0] == hi],
                    ev,
                    p,
                    q,
                ]
            )
        return out

    def at(self, mode, n):
        j = self.latest(mode.split("/")[0], n)
        # Previous right neighbours are fixed. Only the last one can grow.
        return self.rows(mode, j, 0 if j is None else min(n, self.fx[j][3]))

    def sequence(self, mode, limit=None):
        old = []
        for n in range(1, (limit or self.raw) + 1):
            now = self.at(mode, n)
            yield n, now, now != old
            old = now


def validate(r, limit, include_direct):
    reference = json.loads((PREV / "raw_prefixes.json").read_bytes())
    checks = {}
    for src in ("direct.json.gz", "supplement.json.gz"):
        if include_direct and (OUT / src).exists():
            checks.update(
                {int(k): v for k, v in unpack(OUT / src).items() if int(k) <= limit}
            )
    print("Direct raw snapshots", sorted(checks))
    if limit == r.raw:
        assert len(checks) >= 33
        fixed = json.loads((OUT / "real.json").read_bytes())
        anchors = json.loads((OUT / "anchors.json").read_bytes())
    for n, d in checks.items():
        assert bisect_right(r.seen, n) == d["nf"], n
        for bm in MODES:
            assert list(r.route(bm, r.latest(bm, n))) == d[bm], (n, bm)
    total = {}
    for mode in SETTINGS:
        count = Counter()
        prior = []
        revisions = []
        for n, x, changed in r.sequence(mode, limit):
            count["bars"] += 1
            if n <= 500:
                assert [row[:4] for row in x] == reference[mode][n - 1], (mode, n)
                count["previous_prices"] += 1
            if n in checks:
                assert x == checks[n][mode], (mode, n)
                count["direct_snapshots"] += 1
                count["direct_segments"] += len(x)
            if not changed:
                continue
            count["different"] += 1
            old_geometry = [a[:8] for a in prior]
            now_geometry = [a[:8] for a in x]
            if now_geometry[: len(prior)] != old_geometry:
                count["redrawn"] += 1
                revisions.append(n)
            elif old_geometry == now_geometry:
                count["evidence_or_source_alone"] += 1
            else:
                count["added"] += 1
            prior = x
        if limit == r.raw:
            assert [a[:4] for a in x] == fixed[mode]
            assert [a[4:9] for a in x] == [
                [d["a"], d["b"], d["lo"], d["hi"], d["confirmed"]]
                for d in anchors[mode]
            ]
            assert (
                count["different"]
                == count["added"] + count["redrawn"] + count["evidence_or_source_alone"]
            )
            count["final_segments"] = len(x)
        total[mode] = {**count, "redrawn_n": revisions}
        print(mode, count, "first changes", revisions[:5], flush=True)
    if limit == r.raw:
        assert sum(x["final_segments"] for x in total.values()) == 278
        (OUT / "replay-check.json").write_text(
            json.dumps(
                {
                    "prefixes_sha256": digest(OUT / "prefixes.json.gz"),
                    "independent_lengths": sorted(checks),
                    "results": total,
                },
                indent=1,
            )
            + "\n"
        )
    return total


if __name__ == "__main__":
    assert __debug__
    if len(sys.argv) > 1 and sys.argv[1] == "smoke":
        st = get_inputs()
        st.update(smoke=True, segments={m: {} for m in SETTINGS})
        validate(Replay(st), 500, True)
    else:
        r = Replay()
        validate(r, r.raw, True)
