"""The four clauses of candidate_2_cut.md, written as conditions on a finished list.
Every triple and every later piece is held against the wording; nothing is searched step by step.
piece = (start, end, low, high). Numbers inside this file count from 1, as in the text.
drop = names of half-clauses left out (check 5)."""

def up(p): return p[1] > p[0]

def rule(P, drop=frozenset()):
    n = len(P)
    p = dict(enumerate(P, 1))
    lo = {i: (min(p[i][:2]) if 'inside prices' in drop else p[i][2]) for i in p}
    hi = {i: (max(p[i][:2]) if 'inside prices' in drop else p[i][3]) for i in p}

    # clause 1
    rng = {s: (max(lo[s], lo[s+1], lo[s+2]), min(hi[s], hi[s+1], hi[s+2])) for s in range(1, n-1)}
    if '1 share a price' in drop: forms = set(rng)
    elif '1 one price is enough' in drop: forms = {s for s in rng if rng[s][0] < rng[s][1]}
    else: forms = {s for s in rng if rng[s][0] <= rng[s][1]}

    # clause 2
    def reaches(k, R): return lo[k] <= R[1] and hi[k] >= R[0]
    def towards(k, R): return (p[k][0] > R[1]) if not up(p[k]) else (p[k][0] < R[0])
    def ret(s):
        R = rng[s]
        K = {k for k in p if (k > s+2 or '2 later' in drop)
             and ('2 runs towards' in drop or towards(k, R))
             and ('2 without reaching' in drop or not reaches(k, R))}
        return (max(K) if '2 first' in drop else min(K)) if K else None

    # clause 3
    def members(s, r):
        form = set() if '3 forming pieces belong' in drop else {s, s+1, s+2}
        later = {i for i in p if i >= (s if '3 forming pieces belong' in drop else s+3)
                 and (r is None or i < r-1)}
        if '3 later pieces belong' in drop: later = set()
        return form | later

    # clause 4
    out = []
    S = {s for s in forms if '4 way of piece 1' in drop or up(p[s]) == up(p[1])}
    while S:
        s = max(S) if '4 earliest' in drop else min(S)
        r = ret(s); M = members(s, r)
        out.append(dict(s=s, last=max(M), leave=None if r is None else r-1, ret=r, ZD=rng[s][0], ZG=rng[s][1]))
        if r is None: break
        S = {t for t in forms
             if ('4 way of the return' in drop or up(p[t]) == up(p[r]))
             and (t >= r or '4 from the return on' in drop)
             and t > s                                           # "next"
             and ('4 piece between' in drop or t - max(M) - 1 >= 1)}
    return out
