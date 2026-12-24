"""The four clauses of final_round2.md as conditions on a finished list. Pieces (start, end, low, high), counted from 1.
drop = names of words left out. 'last' is the last member by clause 3, provisional or not."""
def up(p): return p[1] > p[0]

def rule(P, drop=frozenset()):
    n = len(P); p = dict(enumerate(P, 1))
    end_only = 'inside prices' in drop
    lo = {i: min(p[i][:2]) if end_only else p[i][2] for i in p}
    hi = {i: max(p[i][:2]) if end_only else p[i][3] for i in p}
    # 1 Forming: the prices that lie in all three pieces
    rng = {s: (max(lo[i] for i in (s, s+1, s+2)), min(hi[i] for i in (s, s+1, s+2))) for s in range(1, n-1)}
    share = {s for s, (a, b) in rng.items() if a <= b}
    if '1 share a price' in drop: share = set(rng)
    if '1 one price is enough' in drop: share = {s for s, (a, b) in rng.items() if a < b}
    # 2 End
    def reaches(k, R): return lo[k] <= R[1] and hi[k] >= R[0]
    def towards(k, R): return p[k][0] < R[0] if up(p[k]) else p[k][0] > R[1]
    def ret(s):
        K = {k for k in p if (k > s+2 or '2 later' in drop)
             and (towards(k, rng[s]) or '2 runs towards' in drop)
             and (not reaches(k, rng[s]) or '2 without reaching' in drop)}
        return None if not K else max(K) if '2 first' in drop else min(K)
    # 3 Members
    def members(s, r):
        M = {s, s+1, s+2}
        if r is not None:
            if '3 later pieces before the leaving piece' not in drop: M |= {i for i in p if s+2 < i < r-1}
            if '3 third piece is both' in drop: M -= {r-1}
        elif '3 all later pieces while not ended' not in drop: M |= {i for i in p if i > s+2}
        return M
    # 4 Which three
    out = []
    T = {t for t in share if up(p[t]) == up(p[1]) or '4 direction of piece 1' in drop}
    while T:
        s = max(T) if '4 earliest' in drop else min(T)
        r = ret(s); M = members(s, r)
        out.append(dict(s=s, last=max(M), leave=None if r is None else r-1, ret=r, ZD=rng[s][0], ZG=rng[s][1]))
        if r is None: break
        T = {t for t in share if t > s
             and (t >= r or '4 return or later' in drop or '4 return or later, but no shared piece' in drop)
             and (t > max(M) or '4 return or later, but no shared piece' not in drop)
             and (up(p[t]) == up(p[r]) or '4 direction of the return' in drop)}
    return out
