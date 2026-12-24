"""Cross-check each change of a label or of an issued Y/N, and prefix just before,
against fresh direct factory results. Also count disappearing N and P keys explicitly.
"""

import gzip
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "inputs"))

from check_direct import from_raw
from prefixes import raw_source
from replay import unpack
from verify import (
    HERE,
    SETTINGS,
    D,
    N,
    Replay,
    ask,
    check_files,
    dump,
    issued,
    read,
    short,
    write,
)


def main():
    assert __debug__
    check_files()
    changes = read(HERE / "raw-changes.csv")
    locations = read(HERE / "label-events.csv")
    clock = {int(r["n"]) for r in changes + locations}
    needed = clock | {n - 1 for n in clock}
    extra = D / "inputs" / "answer-events.json.gz"
    sources = [
        D / "inputs" / s
        for s in ("direct.json.gz", "supplement.json.gz", "events-direct.json.gz")
    ]
    known = {int(k): v for file in sources for k, v in unpack(file).items()}
    old = len(known)
    delta = sorted(needed - known.keys())
    if extra.exists():
        known.update({int(k): v for k, v in unpack(extra).items()})
    if needed - known.keys():
        raw = raw_source()
        for n in sorted(needed - known.keys()):
            known[n] = from_raw(raw, n)
        extra.write_bytes(
            gzip.compress(
                json.dumps(
                    {k: known[k] for k in delta}, separators=(",", ":")
                ).encode(),
                mtime=0,
            )
        )
    rr = Replay()
    for n in needed:
        for mode in SETTINGS:
            assert rr.at(mode, n) == known[n][mode]
            bm = mode.split("/")[0]
            assert list(rr.route(bm, rr.latest(bm, n))) == known[n][bm]
    audit = []
    for r in changes:
        n, mode, c = int(r["n"]), r["mode"], r["candidate"]
        a, b = [[k[:4] for k in known[t][mode]] for t in [n - 1, n]]
        s, e, side = int(r["s"]), int(r["e"]), r["side"]
        key = (s, e, side)
        assert short(ask("third", c, a).get(key, N)) == r["previous"]
        assert (short(ask("third", c, b).get(key, N)) if e < len(b) else "absent") == r[
            "new"
        ]
        end = min(e + 1, len(a) - 1)
        changes_to_input = [j for j in range(end + 1) if j >= len(b) or a[j] != b[j]]
        assert changes_to_input, (r, a, b)
        audit.append(
            [
                mode,
                c,
                n,
                s,
                e,
                side,
                r["previous"],
                r["new"],
                changes_to_input,
                [[a[j], b[j] if j < len(b) else None] for j in changes_to_input],
            ]
        )
    write(
        HERE / "rewrites.csv",
        "mode candidate n s e side was now changed_segments old_and_new",
        audit,
    )
    reduced = {c: Counter({"lost_Y": 0, "lost_P": 0, "lost_N": 0}) for c in "AB"}
    for mode in SETTINGS:
        prev = []
        for n, x, changed in rr.sequence(mode):
            if not changed:
                continue
            if len(prev) > len(x):
                for c, v in reduced.items():
                    answer = ask("third", c, [a[:4] for a in prev])
                    lost = [t[0] for k, t in answer.items() if k[1] >= len(x)]
                    v["lost_Y"] += lost.count("Y")
                    v["lost_P"] += lost.count("P")
                    v["lost_N"] += issued(len(prev)) - issued(len(x)) - len(lost)
                    v["shortenings"] += 1
            prev = x
    actual = json.loads((HERE / "verification.json").read_bytes())["rolling"]["sum"]
    for c, d in reduced.items():
        assert sum(d["lost_" + k] for k in "YPN") == actual[c]["old_no_longer_asked"]
        assert d["lost_Y"] == actual[c]["changed_Y->absent"]
    summary = {
        "events": len(clock),
        "cutoffs": len(needed),
        "additional": delta,
        "total": len(known),
        "prior": old,
        "emitted_changes": len(audit),
        "withdrawn_queries": reduced,
    }
    dump(HERE / "rewrites.json", summary)
    print(summary)


if __name__ == "__main__":
    main()
