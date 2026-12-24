"""Section "Test" of candidate_2_cut.md, step by step. Pieces numbered from 1."""

def test(P):
    n = len(P); p = [None] + list(P); out = []
    s = 1                                                                   # 1
    while True:
        if s+2 > n: return out                                              # 2
        ZD = max(p[i][2] for i in (s, s+1, s+2)); ZG = min(p[i][3] for i in (s, s+1, s+2))
        if ZD > ZG: s += 2; continue                                        # 3
        k = s+3                                                             # 4
        while k <= n:
            a, b, l, h = p[k]
            if (b < a and l > ZG) or (b > a and h < ZD): break
            k += 1
        if k <= n:                                                          # 5
            out.append(dict(s=s, ZD=ZD, ZG=ZG, leave=k-1, ret=k, state='ended'))
            s = k if k-1 > s+2 else k+2
        else:                                                               # 6
            out.append(dict(s=s, ZD=ZD, ZG=ZG, leave=None, ret=None,
                            state='going on' if ZD <= p[n][1] <= ZG else 'undecided'))
            return out
