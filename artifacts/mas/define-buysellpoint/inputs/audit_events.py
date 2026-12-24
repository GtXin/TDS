"""Directly check both sides of every visible change and every change to a surviving label's
segment or center coordinates in rerun.py. Only original bars are supplied to the public factories.
"""

import gzip
import json
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from time import monotonic

from check_direct import from_raw
from prefixes import MODES, OUT, digest, raw_source
from replay import SETTINGS, Replay, unpack

TRIAL = OUT.parent / "trials"


def init():
    global raw
    raw = raw_source()


def calc(n):
    return n, from_raw(raw, n)


def audit(workers):
    stats = json.loads((TRIAL / "visibility.json").read_bytes())
    meta = defaultdict(set)
    for mode, entry in stats["settings"].items():
        for n, k, o, v in entry["first"]:
            meta[n].add((mode, "appears"))
        for row in entry["losses"]:
            meta[row["at_n"]].add((mode, "loss"))
        for row in entry["owner_changes"]:
            meta[row["at_n"]].add((mode, "anchor_or_owner"))
    dates = sorted(set(meta) | {t - 1 for t in meta})
    known = {}
    for file in ("direct.json.gz", "supplement.json.gz"):
        known.update({int(n): d for n, d in unpack(OUT / file).items()})
    target = OUT / "events-direct.json.gz"
    if target.is_file():
        known.update({int(n): d for n, d in unpack(target).items()})
    missed = sorted(set(dates) - known.keys(), reverse=True)
    print(
        "events",
        len(meta),
        "adjacent lengths",
        len(dates),
        "missing",
        len(missed),
        flush=True,
    )
    start = monotonic()
    rep = Replay()
    if missed:
        with ProcessPoolExecutor(max_workers=workers, initializer=init) as pool:
            for i, (n, d) in enumerate(pool.map(calc, missed), 1):
                known[n] = d
                for m in SETTINGS:
                    assert d[m] == rep.at(m, n), (m, n)
                if i % 5 == 0:
                    print(
                        "calculated",
                        i,
                        len(missed),
                        n,
                        round(monotonic() - start, 1),
                        flush=True,
                    )
    p_rows = 0
    for n in dates:
        for bm in MODES:
            assert list(rep.route(bm, rep.latest(bm, n))) == known[n][bm]
        for m in SETTINGS:
            assert known[n][m] == rep.at(m, n), (m, n)
            p_rows += len(known[n][m])
    baseline = {
        int(n)
        for nm in ("direct.json.gz", "supplement.json.gz")
        for n in unpack(OUT / nm)
    }
    extra = sorted(set(dates) - baseline)
    target.write_bytes(
        gzip.compress(
            json.dumps({n: known[n] for n in extra}, separators=(",", ":")).encode(),
            mtime=0,
        )
    )
    summary = {
        "events": {str(n): sorted(meta[n]) for n in sorted(meta)},
        "adjacent_lengths": dates,
        "covered": len(dates),
        "including_preselected": len(set(dates) | baseline),
        "new": len(extra),
        "checked_segment_rows": p_rows,
        "compressed_extra_sha256": digest(target),
    }
    (OUT / "event-checks.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(
        "passed",
        p_rows,
        "rows",
        len(extra),
        "extra cutoffs",
        len(set(dates) | baseline),
        "total",
        digest(target),
    )


if __name__ == "__main__":
    assert __debug__
    audit(int(sys.argv[1]) if len(sys.argv) > 1 else 2)
