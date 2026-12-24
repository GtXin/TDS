"""The section "Test" of final_round2.md, step by step."""
def test(P):
    n = len(P); p = [None]+list(P); out = []; s = 1
    while s+2 <= n:                                                          # (a)
        ZD = max(p[s][2], p[s+1][2], p[s+2][2]); ZG = min(p[s][3], p[s+1][3], p[s+2][3])
        if ZD > ZG: s += 2; continue                                         # (b)
        k = next((k for k in range(s+3, n+1)                                 # (c)
                  if (p[k][1] < p[k][0] and p[k][2] > ZG) or (p[k][1] > p[k][0] and p[k][3] < ZD)), None)
        if k is None:                                                        # (e)
            out.append(dict(s=s, ZD=ZD, ZG=ZG, leave=None, ret=None, state='going on' if ZD <= p[n][1] <= ZG else 'undecided'))
            return out
        out.append(dict(s=s, ZD=ZD, ZG=ZG, leave=k-1, ret=k, state='ended')); s = k   # (d)
    return out
