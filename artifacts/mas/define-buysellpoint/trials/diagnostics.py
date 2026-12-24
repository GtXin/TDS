"""Checks on origin, first attempt, actual range and anchor. Not a candidate or a new center rule."""

import itertools
from collections import Counter
from datetime import UTC, datetime, timedelta
from json import dumps, loads
from pathlib import Path

from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
from chanlab.algo._zoushi_scan import scan_zoushi

D = Path(__file__).resolve().parents[1]
out = D / "trials"


def synthetic(path, extra=None):
    t = datetime(2000, 1, 1, tzinfo=UTC)
    moment = lambda k: t + timedelta(minutes=k)
    return [
        Segment(
            i,
            "constructed",
            i,
            i + 1,
            i,
            i + 1,
            moment(i),
            moment(i + 1),
            a,
            b,
            *(extra or {}).get(i, (min(a, b), max(a, b))),
            1 if b > a else -1,
            moment(i + 2),
        )
        for i, (a, b) in enumerate(itertools.pairwise(path))
    ]


def restore(d):
    return tuple(
        Segment(
            **{
                k: datetime.fromisoformat(v)
                if k in {"start_time", "end_time", "confirmed_at"}
                else v
                for k, v in row.items()
            }
        )
        for row in d["segments"]
    )


def measure(segments, offset=0, px=None):
    z = scan_zhongshus(segments).centers
    m = scan_zoushi(segments, z)
    rows = []
    for r in z:
        s, e, q = r.start, r.terminal, r.confirmation
        ts = []
        for j in range(s + 2, e + 1 if r.closed else len(segments) - 1):
            a, b = segments[j : j + 2]
            if a.high < r.low or a.low > r.high:
                continue
            up = a.direction == 1 and a.end_price > r.high
            dn = a.direction == -1 and a.end_price < r.low
            if not (up or dn):
                continue
            delta = b.low - r.high if up else r.low - b.high
            ts.append([offset + j, "B" if up else "S", delta])
        row = {
            "start": s + offset,
            "core": [r.low, r.high],
            "attempts": ts,
            "closed": r.closed,
            "terminal": None,
            "confirmation": None,
        }
        if r.closed:
            assert (
                ts
                and ts[-1][0] == e + offset
                and ts[-1][-1] > 0
                and all(c[-1] <= 0 for c in ts[:-1])
            )
            b = segments[q]
            side = ts[-1][1]
            level = b.low if side == "B" else b.high
            row.update(
                terminal=e + offset,
                confirmation=q + offset,
                point=q + offset + 1,
                side=side,
                price=level,
                end=b.end_price,
                raw_end=b.end_x,
                reused_third=e == s + 2,
                first_departure=len(ts) == 1,
                first_same_side=sum(c[1] == side for c in ts) == 1,
            )
            if px:
                rec = px[q]
                anchors = rec["lo" if side == "B" else "hi"]
                row.update(
                    anchors=anchors,
                    evidence=max(p["confirmed"] for p in px[s : q + 1]),
                    same_anchor=anchors[0] == int(b.end_x),
                )
        rows.append(row)
    return {
        "rows": rows,
        "groups": [[x.kind, x.centers, x.completed] for x in m.zoushi],
        "outers": [[x.low, x.high] for x in m.outers],
    }


def tally(rows):
    c = Counter()
    for r in rows:
        c["formed"] += 1
        c["touches"] += sum(t[-1] == 0 for t in r["attempts"])
        if not r["closed"]:
            continue
        c["closed"] += 1
        c[r["side"]] += 1
        c["third_as_exit"] += int(r["reused_third"])
        c["first_attempt"] += int(r["first_departure"])
        c["first_per_side"] += int(r["first_same_side"])
        c["anchor_differs_from_terminal_of_retest"] += int(not r["same_anchor"])
        c["point_matches_end_price"] += int(r["price"] == r["end"])
        c["multihit"] += int(len(r["anchors"]) > 1)
    return dict(c)


def main():
    assert __debug__
    # Digits are newly constructed. Point numbers match the author's labels.
    path = [16, 11, 17, 10, 22, 18, 24, 10, 15]
    chain = synthetic(path)
    ex = {}
    for start in [66, 69, 70]:
        ex[str(start)] = measure(chain[start - 66 :], start)
    a, b = ex["66"]["rows"]
    (c,) = ex["69"]["rows"]
    (d,) = ex["70"]["rows"]
    assert [a["start"], a["terminal"], a["confirmation"], a["point"], a["side"]] == [
        66,
        69,
        70,
        71,
        "B",
    ]
    assert b["core"] == c["core"] == d["core"] == [18, 22]
    assert b["start"] == d["start"] == 70 and c["start"] == 69
    assert b["reused_third"] and not c["reused_third"]
    assert all((r["point"], r["side"], r["price"]) == (74, "S", 15) for r in (b, c, d))
    old = [30, 22, 27, 24, 26, 18, 21, 12, 16, 13, 8, 20, 17]
    try:
        measure(synthetic(old))
    except ValueError as err:
        bad = str(err)
        assert bad == "segments must share one continuous alternating snapshot"
    else:
        raise AssertionError("E7 contains two consecutive downward legs")
    amended = old[:10] + [15] + old[10:]
    prior = measure(synthetic(amended))
    assert prior["groups"] == [["down", (0, 1), False]]
    assert prior["outers"] == [[22, 30], [8, 21]]
    assert prior["rows"][1]["terminal"] == 11 and prior["rows"][1]["confirmation"] == 12
    assert prior["rows"][1]["core"] == [13, 16] and prior["rows"][1]["side"] == "B"
    witnesses = {
        "L61_prices": path,
        "L61_bases": ex,
        "WX046_E7_failure": bad,
        "amended": prior,
        "amended_prices": amended,
        "WX046_E7_prices": old,
    }
    for name, a, x in [
        ("ordinary", [18, 12, 16, 13, 20, 17], {}),
        ("inward", [18, 12, 16, 13, 20, 17], {4: [16, 20]}),
        ("interior", [18, 12, 16, 13, 20, 18], {4: [17, 20]}),
        ("touch", [18, 12, 16, 13, 20, 16], {}),
        ("retry", [18, 12, 16, 13, 20, 15, 22, 18], {}),
        ("third_only", [10, 16, 12, 20, 17, 25, 22, 30, 27, 35], {}),
    ]:
        witnesses[name] = {"prices": a, "actual": x, **measure(synthetic(a, x))}
    assert witnesses["inward"]["rows"][0]["closed"] is False
    assert witnesses["interior"]["rows"][0]["price"] == 17
    assert witnesses["interior"]["rows"][0]["end"] == 18
    assert witnesses["touch"]["rows"][0]["closed"] is False
    assert witnesses["retry"]["rows"][0]["attempts"] == [[3, "B", -1], [5, "B", 2]]
    assert len(witnesses["third_only"]["rows"]) == 2
    real = loads(Path("artifacts/mas/memo022-zs/results.json").read_bytes())
    anchors = loads((D / "inputs" / "anchors.json").read_bytes())
    full = {}
    for mode, px in anchors.items():
        bm, xm = mode.split("/")
        sample = restore(real[f"bi-{bm}_xd-{xm}"])
        m = measure(sample, px=px)
        m["stats"] = tally(m["rows"])
        full[mode] = m
    combined = tally([r for v in full.values() for r in v["rows"]])
    print("synthetic 61", dumps(ex["66"], ensure_ascii=False))
    print("amended", dumps(prior, ensure_ascii=False))
    print("combined", combined)
    print("by mode", {k: v["stats"] for k, v in full.items()})
    (out / "diagnostics.json").write_text(
        dumps(
            {"constructed": witnesses, "snapshots": full, "combined": combined},
            ensure_ascii=False,
            indent=1,
        )
        + "\n"
    )


if __name__ == "__main__":
    main()
