"""Where did an observed WX022 closure first appear? Recompute from every original prefix.
This diagnostic is upstream of candidate scoring. No identity crosses a parameter setting.
"""

import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

D = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(D / "inputs"))
from replay import SETTINGS, Replay, get_inputs

from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus

bars = json.loads(Path("artifacts/mas/memo022-zs/chart-source.json").read_bytes())[
    "raw"
]
times = [datetime.fromisoformat(b["utc"]) for b in bars]
index = {t: i for i, t in enumerate(times)}
assert len(times) == len(index) == 10060


def tag(i):
    return times[i].isoformat()


def signs(mode, n, xx):
    """At each closed center, label the q extreme. This only probes the existing closure contract."""
    x = [
        Segment(
            i,
            mode + "/" + str(n),
            a[9],
            a[10],
            a[4],
            a[5],
            times[a[4]],
            times[a[5]],
            a[0],
            a[1],
            a[2],
            a[3],
            1 if a[1] > a[0] else -1,
            times[a[8]],
        )
        for i, a in enumerate(xx)
    ]
    z = scan_zhongshus(x).centers
    events = {}
    for t in z:
        if not t.closed:
            continue
        s, e, q = t.start, t.terminal, t.confirmation
        side = "B" if x[e].direction > 0 else "S"
        p = xx[q][2 if side == "B" else 3]
        anchors = xx[q][6 if side == "B" else 7]
        a = anchors[0]
        assert bars[a]["low" if side == "B" else "high"] == p
        vis = (side, a, p)
        assert vis not in events
        ev = index[t.confirmed_at]
        assert a <= xx[q][5] <= ev < n and ev == max(h[8] for h in xx[s : q + 1])
        owner = (s, e, q, t.low, t.high, xx[s][4], xx[e][4], xx[q][4], xx[q][5])
        events[vis] = (owner, ev, len(anchors))
    return events


def survey(rep, mode, limit):
    prev = {}
    seen = defaultdict(list)
    fixed = defaultdict(list)
    counts = Counter()
    dropped = []
    reassigned = []
    first_true = []
    history = []
    times_changed = []
    old = []
    for n, x, changed in rep.sequence(mode, limit):
        if not changed:
            continue
        now = signs(mode, n, x)
        if prev != now:
            history.append([n, len(x), [[*k, *v] for k, v in now.items()]])
        shared = now.keys() & prev.keys()
        plus = now.keys() - prev.keys()
        minus = prev.keys() - now.keys()
        rewrites = any(a[:8] != b[:8] for a, b in zip(x, old)) or len(x) < len(old)
        if minus:
            assert rewrites
            counts["steps_with_loss"] += 1
            for k in sorted(minus):
                dropped.append(
                    {
                        "at_n": n,
                        "bar": tag(n - 1),
                        "visible": k,
                        "previous": prev[k],
                        "old_len": len(old),
                        "new_len": len(x),
                        "after": [[v, now[v]] for v in sorted(plus)],
                    }
                )
        for k in sorted(shared):
            a, b = prev[k], now[k]
            if a[0] != b[0]:
                assert rewrites
                reassigned.append(
                    {"at_n": n, "visible": k, "before": a[0], "after": b[0]}
                )
            if a[1] != b[1]:
                times_changed.append([n, k, a[1], b[1]])
        for k in sorted(now):
            own, ev, num = now[k]
            if k in plus:
                seen[k].append(n)
                first_true.append([n, k, own, ev])
                counts["appearances"] += 1
                counts["after_evidence"] += int(n > ev + 1)
                counts["multiple_anchors"] += int(num > 1)
                counts["interior"] += int(own[-1] != k[1])
            if k in plus or own != prev[k][0]:
                fixed[k + own].append(n)
        prev = now
        old = x
    final = []
    for k, v in prev.items():
        own, ev, num = v
        fst = seen[k][0]
        first_full = fixed[k + own][0]
        final.append(
            {
                "visible": k,
                "time": tag(k[1]),
                "owner": own,
                "hits": num,
                "evidence": ev,
                "evidence_time": tag(ev),
                "visible_n": seen[k],
                "ownership_n": fixed[k + own],
                "first_visible": tag(fst - 1),
                "first_owner": tag(first_full - 1),
                "gap_from_price": fst - 1 - k[1],
                "gap_from_final_evidence": fst - 1 - ev,
                "owner_gap_from_final_evidence": first_full - 1 - ev,
            }
        )
    counts.update(
        final=len(final),
        unique=len(seen),
        losses=len(dropped),
        owner_changes=len(reassigned),
        evidence_updates=len(times_changed),
        reappearances=sum(len(v) - 1 for v in seen.values()),
        ever_lost=len({e["visible"] for e in dropped}),
        latest_earlier=sum(f["gap_from_final_evidence"] < 0 for f in final),
        latest_later=sum(f["gap_from_final_evidence"] > 0 for f in final),
    )
    assert len(prev) == counts["appearances"] - len(dropped)
    assert len(prev) == counts["unique"] + counts["reappearances"] - len(dropped)
    return {
        "stats": dict(counts),
        "final": final,
        "losses": dropped,
        "owner_changes": reassigned,
        "evidence_updates": times_changed,
        "first": first_true,
        "history": history,
    }


def main(dev):
    assert __debug__
    if dev:
        st = get_inputs()
        st.update(smoke=True, segments={m: {} for m in SETTINGS})
        rep = Replay(st)
        limits = {"weak/weak": 600, "strong/strong": 2000}
    else:
        rep = Replay()
        limits = {m: rep.raw for m in SETTINGS}
    parts = {}
    for mode, n in limits.items():
        r = survey(rep, mode, n)
        print(mode, n, r["stats"], flush=True)
        for row in r["final"]:
            if row["visible"][1] in (358, 1607):
                print(row, flush=True)
        parts[mode] = r
    data = {
        "visible": "side, raw index, price",
        "owner": "s, e, q, D, G, s raw start, e raw start, q raw start, q raw stop",
        "n": "prefix length from 1; raw index from 0",
        "settings": parts,
    }
    if not dev:
        reference = json.loads((D / "trials" / "diagnostics.json").read_bytes())
        for k, v in parts.items():
            fs = v["final"]
            rr = [t for t in reference["snapshots"][k]["rows"] if t["closed"]]
            for a, b in zip(fs, rr, strict=True):
                assert a["visible"] == (b["side"], b["anchors"][0], b["price"])
                assert a["evidence"] == b["evidence"]
                assert a["owner"][:5] == (
                    b["start"],
                    b["terminal"],
                    b["confirmation"],
                    *b["core"],
                )
        data["all"] = dict(
            sum((Counter(p["stats"]) for p in parts.values()), Counter())
        )
        print("all", data["all"])
        (D / "trials" / "visibility.json").write_text(json.dumps(data, indent=1) + "\n")
    else:
        (D / "build" / "visibility-smoke.json").write_text(
            json.dumps(data, indent=1) + "\n"
        )


if __name__ == "__main__":
    main(len(sys.argv) > 1 and sys.argv[1] == "smoke")
