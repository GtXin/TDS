"""After scoring. Vary only the next search origin of the upstream center.
Do not re-score proposals, change code or decide for the referee.
"""

import json
from collections import Counter
from itertools import pairwise

from simpler import exit_side, parts, scan_zhongshus
from verify import HERE, D, ask, check_files, dump, random_inputs


def record(t, offset, x):
    s, e = offset + t.start, offset + t.terminal
    b = x[e][1] > x[e][0]
    return (e + 1, "B" if b else "S", x[e + 1][2 if b else 3], s, t.low, t.high)


def scan(x, start_from_e):
    left = 0
    ss = parts(x)
    rows = []
    while left < len(x) - 2:
        choices = scan_zhongshus(ss[left:]).centers
        if not choices or not choices[0].closed:
            break
        a = choices[0]
        rows.append(record(a, left, x))
        new = rows[-1][0] - int(start_from_e)
        assert new >= left + 2
        left = new
    if not start_from_e:
        assert rows == [record(r, 0, x) for r in scan_zhongshus(ss).centers if r.closed]
    return rows


def named(rows, x, c):
    out = set()
    for q, side, p, s, d, g in rows:
        if q - s < 4:
            continue
        if c == "B" and any(exit_side(v, d, g) == side for v in x[s + 3 : q - 1]):
            continue
        out.add((q, side, p, s, d, g))
    return out


def test(x, stats):
    q = scan(x, False)
    e = scan(x, True)
    stats["paths"] += 1
    stats["center_list_differs"] += q != e
    ret = {}
    for c in "AB":
        first, alternative = named(q, x, c), named(e, x, c)
        ref = ask("third", c, x)
        assert {(s, q - 1, t): ("Y", p) for q, t, p, s, d, g in first} == {
            k: v for k, v in ref.items() if v[0] == "Y"
        }
        a, b = [{t[:3] for t in v} for v in (first, alternative)]
        assert len(a) == len(first) and len(b) == len(alternative)
        ret[c] = {"from_q": sorted(first), "from_e": sorted(alternative)}
        stats.update(
            {
                c + "_changed": int(first != alternative),
                c + "_positions_changed": int(a != b),
                c + "_original": len(first),
                c + "_new": len(alternative),
                c + "_common": len(a & b),
                c + "_same_start": len(first & alternative),
                c + "_lost": len(a - b),
                c + "_gained": len(b - a),
            }
        )
    return ret


def chain(vals):
    return [[a, b, min(a, b), max(a, b)] for a, b in pairwise(vals)]


def main():
    assert __debug__
    check_files()
    study = {"units": "q, direction, price, s, low, high; only resolved third-kind Y"}
    x = chain([16, 11, 17, 10, 22, 18, 24, 10, 15])
    z = test(x, Counter())
    study["illustration"] = z
    for c in "AB":
        assert z[c]["from_e"] == [(4, "B", 18, 0, 11, 16), (7, "S", 15, 3, 18, 22)]
        assert z[c]["from_q"] == [(4, "B", 18, 0, 11, 16)]
    print(z, flush=True)
    real = Counter()
    study["real_rows"] = {
        m: test(x, real)
        for m, x in json.loads((D / "inputs/real.json").read_bytes()).items()
    }
    study["real"] = real
    r = Counter()
    for i, (x, side, f) in enumerate(random_inputs(), 1):
        test(x, r)
    assert i == 10000
    study["grid"] = r
    for scope in (real, r):
        for c in "AB":
            assert scope[c + "_common"] + scope[c + "_lost"] == scope[c + "_original"]
            assert scope[c + "_common"] + scope[c + "_gained"] == scope[c + "_new"]
    dump(HERE / "restart.json", study)
    print(real, r)


if __name__ == "__main__":
    main()
