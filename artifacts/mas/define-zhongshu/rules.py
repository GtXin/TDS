"""Coordinator's own program of the candidates for 中枢, written from their rules (step 7 on data).

A piece is (start, end, low, high). A result is a list of dicts: first, last member, leave, ret (0-based piece
numbers, None while open), zd, zg, state in {"ended", "going on", "undecided"}.
"""


def pieces(prices):
    return [(a, b, min(a, b), max(a, b)) for a, b in zip(prices, prices[1:])]


def core(p, i):
    return max(x[2] for x in p[i:i + 3]), min(x[3] for x in p[i:i + 3])


def follow(p, i, zd, zg, first_ret, need_outside_start):
    """First return at or after first_ret that misses the range."""
    for r in range(first_ret, len(p)):
        above, below = p[r][2] > zg, p[r][3] < zd
        if need_outside_start:  # candidate 2: a return starts outside and runs towards the range
            above = above and p[r][1] < p[r][0]
            below = below and p[r][1] > p[r][0]
        if above or below:
            return r
    return None


def close(p, i, zd, zg, r):
    if r is None:
        inside = zd <= p[-1][1] <= zg
        return dict(first=i, last=None, leave=None, ret=None, zd=zd, zg=zg, state="going on" if inside else "undecided")
    return dict(first=i, last=max(r - 2, i + 2) if r - 1 > i + 2 else i + 2, leave=r - 1, ret=r, zd=zd, zg=zg, state="ended")


def candidate_1(p):
    out, s, down = [], 0, None
    while True:
        i = next((k for k in range(s, len(p) - 2) if (down is None or (p[k][1] < p[k][0]) == down)
                  and core(p, k)[0] <= core(p, k)[1]), None)
        if i is None:
            return out
        zd, zg = core(p, i)
        r = follow(p, i, zd, zg, i + 4, False)
        out.append(close(p, i, zd, zg, r))
        if r is None:
            return out
        s, down = r, p[r][2] > zg


def candidate_2(p):
    out, s = [], 0
    while True:
        i = next((k for k in range(s, len(p) - 2, 2) if core(p, k)[0] <= core(p, k)[1]), None)
        if i is None:
            return out
        zd, zg = core(p, i)
        r = follow(p, i, zd, zg, i + 3, True)
        out.append(close(p, i, zd, zg, r))
        if r is None:
            return out
        s = r if r - 1 > i + 2 else r + 2


if __name__ == "__main__":
    import csv
    import pathlib

    for c in csv.DictReader(open(pathlib.Path(__file__).with_name("cases.csv"), encoding="utf-8")):
        try:
            p = pieces([float(x) for x in c["prices"].split()])
        except ValueError:
            p = [(18, 12, 11, 19), (12, 16, 12, 16), (16, 13, 13, 17)]
        show = lambda z: f"{z['first'] + 1}-{z['first'] + 3} [{z['zd']:g},{z['zg']:g}] {z['state']}" + (
            f" leave {z['leave'] + 1} ret {z['ret'] + 1}" if z["ret"] is not None else "")
        print(c["id"], "| C1", "; ".join(map(show, candidate_1(p))) or "none", "| C2", "; ".join(map(show, candidate_2(p))) or "none",
              "| wanted:", c["accepted answers"][:95])
