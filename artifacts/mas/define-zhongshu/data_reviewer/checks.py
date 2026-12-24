import os, sys, random, itertools, collections
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rule import rule, up
from test import test
from api import centers
C = collections.Counter

def mk(pr, ext={}):
    return [(a, b, min(a, b, *ext.get(i, (a,))), max(a, b, *ext.get(i, (a,)))) for i, (a, b) in enumerate(zip(pr, pr[1:]), 1)]
def key(c): return (c['s'], c['ZD'], c['ZG'], c['leave'], c['ret'])
def facts(cs):
    return {('formed', c['s'], c['ZD'], c['ZG']) for c in cs} | {('ended', c['s'], c['leave'], c['ret']) for c in cs if c['ret']}

def compare(P, acc):
    """rule = test on every beginning of P; facts of the test on it hold by the rule on every longer beginning"""
    R = [rule(P[:m]) for m in range(len(P)+1)]
    T = [test(P[:m]) for m in range(len(P)+1)]
    F = [facts(r) for r in R]
    for m in range(len(P)+1):
        acc['beginnings'] += 1
        if [key(c) for c in R[m]] != [key(c) for c in T[m]]: acc['differ'] += 1; print('DIFF', P[:m])
        ft = facts(T[m])
        for q in range(m, len(P)+1):
            acc['pairs'] += 1
            if not ft <= F[q]: acc['taken back'] += 1
    acc['lists'] += 1

# ---- case list
CASES = {  # id: pieces, expected (first,last,leave,ret,ZD,ZG,state) from 1; None = left open by the case
 1: (mk([30,20,25,15,20,10,17]), [(1,4,5,6,20,25,'ended')]),
 2: (mk([30,20,25,15,19,9]), [(1,3,3,4,20,25,'ended')]),
 3: (mk([10,18,4,10]), [(1,3,None,None,10,10,'going on')]),
 4: (mk([10,9,20,15]), []),
 5: (mk([18,12,16,13,19,14,24,20,30,26,34,28,32]), [(1,5,6,7,13,16,'ended'),(9,None,None,None,28,30,None)]),
 6: (mk([18,12,16,13,19,14,24,20,26,21]), [(1,5,6,7,13,16,'ended'),(7,9,None,None,21,24,'going on')]),
 7: (mk([18,12,16,13,19,14,22,16]), [(1,7,None,None,13,16,'going on')]),
 8: (mk([18,12,16,13,19,14,22,18]), [(1,5,6,7,13,16,'ended')]),
 9: (mk([18,12,16,13,19,14,22]), [(1,None,None,None,13,16,'undecided')]),
 10: (mk([18,12,16,13,22,18]), [(1,3,4,5,13,16,'ended')]),
 11: (mk([18,12,16,13,15,14,17,12,16,13]), [(1,9,None,None,13,16,'going on')]),
 12: (mk([10,20,15,25,22,32,29]), [(1,3,3,4,15,20,'ended')]),
 13: (mk([10,14]), []), 14: (mk([10,14,12]), []),
 15: (mk([18,12,16,13], {1:(11,19),3:(17,)}), [(1,3,None,None,13,16,'going on')]),
 16: (mk([18,22,10,14,12,20,16]), [(3,5,5,6,12,14,'ended')]),
 17: (mk([18,12,16,13,19,17,21,14], {5:(15,)}), [(1,7,None,None,13,16,'going on')]),
 18: (mk([18,12,16,13,19,17,21,18], {5:(15,)}), [(1,5,6,7,13,16,'ended')]),
 19: (mk([18,12,16,13,22,18,24,10,15,8,14,9,13]), [(1,3,4,5,13,16,'ended'),(5,7,7,8,18,22,'ended'),(10,12,None,None,9,13,'going on')]),
}
def from1(cs): return [tuple(x+1 if i < 4 and x is not None else x for i, x in enumerate(c)) for c in cs]

# ---- random lists
def rnd(rg, n, walk, ext, top=30):
    d = rg.choice((1, -1)); pr = [rg.randint(2, top-1)]
    while len(pr) < n+1:
        a = pr[-1]; room = top-a if d > 0 else a-1
        room = min(room, 9 if walk else room)
        if room < 1: return rnd(rg, n, walk, ext, top)
        b = a + d*rg.randint(1, room)
        pr.append(b); d = -d
    e = {}
    if ext:
        for i in range(1, n+1):
            if rg.random() < .4: e[i] = (max(1, min(pr[i-1], pr[i])-rg.randint(0, 6)), min(top, max(pr[i-1], pr[i])+rg.randint(0, 6)))
    return mk(pr, e)
rg = random.Random(7)
L = [rnd(rg, rg.randint(3, 40), i % 4 >= 2, i % 2 == 1) for i in range(10000)]
print('random lists', len(L), 'with inside extremes', sum(any(p[2] < min(p[:2]) or p[3] > max(p[:2]) for p in P) for P in L),
      'centers per list', C(len(rule(P)) for P in L).most_common(8))
print('centers', sum(len(rule(P)) for P in L), 'ended', sum(c['ret'] is not None for P in L for c in rule(P)),
      'ended with third piece leaving', sum(c['ret'] == c['s']+3 for P in L for c in rule(P)))

print('\n== 1')
a = C(); [compare(P, a) for P, _ in CASES.values()]; print('cases', dict(a))
def zig(n, lo, hi):
    def go(pr, d):
        if len(pr) == n+1: yield pr; return
        for b in (range(pr[-1]+1, hi+1) if d > 0 else range(lo, pr[-1])): yield from go(pr+[b], -d)
    for x in range(lo, hi+1):
        for d in (1, -1): yield from go([x], d)
a = C(); shorter = C()
for n in range(1, 8):
    for pr in zig(n, 1, 5): compare(mk(pr), a); shorter[n] += 1
print('all plain lists, prices 1-5', dict(a), dict(shorter))
a = C()
for n in range(1, 5):
    for pr in zig(n, 1, 4):
        opts = [[(x, y, l, h) for l in range(1, min(x, y)+1) for h in range(max(x, y), 5)] for x, y in zip(pr, pr[1:])]
        for P in itertools.product(*opts): compare(list(P), a)
print('all lists up to 4 pieces, prices 1-4, any inside extremes', dict(a))
a = C(); [compare(P, a) for P in L]; print('random', dict(a))

print('\n== 2')
for i, (P, want) in CASES.items():
    got = from1(centers(P))
    ok = len(got) == len(want) and all(all(w is None and j in (1, 6) or w == g or (w is None and j in (2, 3) and g is None) for j, (w, g) in enumerate(zip(W, G))) for W, G in zip(want, got))
    print(i, 'OK' if ok else 'WRONG', got)

print('\n== 3')
def kind(P):
    t = test(P)
    if not t or t[-1]['state'] == 'ended': return None
    c = t[-1]; q = P[-1]; e = q[1]; n = len(P)
    if c['state'] == 'going on':
        w = 'inside' if c['ZD'] < e < c['ZG'] else ('one-price range' if c['ZD'] == c['ZG'] else 'lower edge' if e == c['ZD'] else 'upper edge')
        return ('not ended', w, 'last piece ' + ('up' if up(q) else 'down'))
    side = 'above' if e > c['ZG'] else 'below'
    return ('not yet decided', side, 'last piece runs ' + ('away' if up(q) == (side == 'above') else 'towards, reached inside'),
            'third piece' if c['s']+2 == n else 'later piece')
def conts(P, m, top=30):
    if m == 0: yield []; return
    a = P[-1][1]
    for b in (range(1, a) if up(P[-1]) else range(a+1, top+1)):
        q = (a, b, min(a, b), max(a, b))
        for r in conts(P+[q], m-1, top): yield [q]+r
seen = {}; cnt = C(); slow = C()
for P in L:
    for m in range(3, len(P)+1):
        k = kind(P[:m])
        if k:
            cnt[k] += 1
            if len(P[:m]) <= 12 and (k not in seen or m < len(seen[k])): seen[k] = P[:m]
def after(P, want):
    s = test(P)[-1]['s']
    for m in (1, 2, 3):
        for r in conts(P, m):
            c = [c for c in test(P+r) if c['s'] == s][0]
            if want == 'ended' and c['state'] == 'ended' or want == 'going on' and c['state'] == 'going on': return [q[1] for q in r]
    return None
def show(P): return ' '.join(str(x) for x in [P[0][0]]+[q[1] for q in P]) + ''.join(f'; piece {i} covers {q[2]}-{q[3]}' for i, q in enumerate(P, 1) if (q[2], q[3]) != (min(q[:2]), max(q[:2])))
for k in sorted(seen):
    P = seen[k]; c = test(P)[-1]
    print(k, cnt[k], '|', show(P), '| range', c['ZD'], c['ZG'], '| ends:', after(P, 'ended'), '| goes on:', after(P, 'going on'))

print('\n== 4')
a = C(); ex = None
for P in L:
    prev = []
    for m in range(1, len(P)+1):
        cur = centers(P[:m]); a['steps'] += 1
        for i, o in enumerate(prev):
            if i >= len(cur) or cur[i][0] != o[0]: a['formed taken back'] += 1; continue
            c = cur[i]
            if c[4:6] != o[4:6]: a['range changed'] += 1
            if o[6] == 'ended' and c != o: a['ended changed'] += 1
            if c[1] < o[1]:
                a['last member taken back, was '+o[6]] += 1
                if ex is None or m < len(ex): ex = P[:m]
        prev = cur
print(dict(a), '| example', show(ex), from1(centers(ex[:-1])), '->', from1(centers(ex)))

print('\n== 5')
ALL = ['1 share a price','1 one price is enough','2 first','2 later','2 runs towards','2 without reaching','3 forming pieces belong','3 later pieces belong',
       '4 earliest','4 way of piece 1','4 way of the return','4 from the return on','4 piece between','inside prices']
base = [rule(P) for P in L]
for d in ALL:
    ch = m = 0
    for P, b in zip(L, base):
        try: r = rule(P, frozenset([d]))
        except (ValueError, KeyError): r = 'no answer'
        ch += r != b
        m += r == 'no answer' or [key(c) for c in r] != [key(c) for c in b]
    print(d, '| changed', ch, '| more than the members changed', m)
print('4 from the return on + piece between, both out:', sum(rule(P, frozenset(['4 from the return on','4 piece between'])) != b for P, b in zip(L, base)))
print("dropping 'from the return on' on all plain lists to 7 pieces, prices 1-5:", sum(rule(mk(z), frozenset(['4 from the return on'])) != rule(mk(z)) for n in range(1, 8) for z in zig(n, 1, 5)))

print('\n== 6')
def flip(P): return [(31-a, 31-b, 31-h, 31-l) for a, b, l, h in P]
bad = C()
for P in L:
    A = centers(P)
    if centers(flip(P)) != [c[:4]+(31-c[5], 31-c[4], c[6]) for c in A]: bad['flip'] += 1
    for name, f in (('3p+2', lambda x: 3*x+2), ('p*p', lambda x: x*x), ('0.01p', lambda x: x/100)):
        if centers([tuple(map(f, q)) for q in P]) != [c[:4]+(f(c[4]), f(c[5]), c[6]) for c in A]: bad[name] += 1
print('failures', dict(bad), 'of', len(L))

print('\n== 8')
a = C(); e = {}
def props(P, a, e):
    cs = centers(P)
    for x, y in zip(cs, cs[1:]):
        short = 'third piece leaves' if x[2] == x[0]+2 else 'later piece leaves'
        above = P[x[3]][2] > x[5]
        share = y[4] <= x[5] and y[5] >= x[4]
        side = 'shares a price' if share else 'same side' if (y[4] > x[5]) == above else 'other side'
        a[short, side] += 1
        a[short, 'pieces between', y[0]-x[1]-1 if y[0]-x[1]-1 < 6 else '6+'] += 1
        if y[0] <= x[1]: a['share a piece'] += 1
        a[short, 'starts with the return' if y[0] == x[3] else 'starts later'] += 1
        a['next center has leaving piece of old one'] += y[0] <= x[2]
        k = (short, side)
        if y[6] != 'x' and (k not in e or len(P) < len(e[k])): e[k] = P[:y[0]+3]
for P in L: props(P, a, e)
for k in sorted(a, key=str): print(k, a[k])
for k in e: print(k, show(e[k]), from1(centers(e[k])))
a = C(); [props(mk(z), a, {}) for n in range(6, 8) for z in zig(n, 1, 6)]; print('exhaustive 6-7 pieces, prices 1-6', {k: v for k, v in a.items() if k[1:] and k[1] in ('same side','other side','shares a price')})

print('-- cutting')
def walk(rg, n, drift=0):
    pr = [0]; d = rg.choice((1, -1))
    for _ in range(n): pr.append(pr[-1]+d*rg.randint(1, 20)); d = -d
    return mk(pr)
rc = random.Random(7)
sets = {'the 10,000 lists': L, '2,000 random walks of 300 pieces, steps 1-20': [walk(rc, 300) for _ in range(2000)]}
for name, S in sets.items():
    for cut in (1, 2, 3, 4):
        same = nev = tot = 0; reach = []; wr = []
        for P in S:
            if len(P) < cut+3: continue
            A = [c for c in centers(P) if c[0] >= 0]
            B = [tuple(x+cut if i < 4 and x is not None else x for i, x in enumerate(c)) for c in centers(P[cut:])]
            A1 = [c for c in A if c[0] >= cut]
            # nothing to compare when no center of the full list starts after the cut and none of the cut list is new
            tot += 1
            sa = {c[0] for c in A}; m = [c for c in B if c[0] in sa]
            if A == B: same += 1; continue
            if m:
                reach.append(m[0][0]-cut)
                i = [c[0] for c in A].index(m[0][0]); assert A[i:] == B[B.index(m[0]):]
                wr.append(max(i, B.index(m[0])))
            elif A or B: nev += 1
            else: same += 1
        reach.sort(); q = lambda f: reach[int(f*(len(reach)-1))] if reach else None
        print(name, '| cut', cut, '| lists', tot, '| unchanged', same, '| change, then meet again', len(reach), '| never meet before the list ends', nev,
              '| pieces after the cut until they meet: median', q(.5), '90%', q(.9), 'max', q(1), '| centers before meeting, max', max(wr, default=None))
P = mk([1,10,1,10]+[5,6]*20); print('never-ending difference', centers(P), centers(P[4:]))
a = C()
for P in L:
    A = centers(P)
    for i, c in enumerate(A):
        B = [tuple(x+c[0] if j < 4 and x is not None else x for j, x in enumerate(b)) for b in centers(P[c[0]:])]
        a['same' if B == A[i:] else 'different'] += 1
print('cut exactly before the first piece of a center:', dict(a))
a = C()
for P in L:
    for m in range(3, len(P)+1):
        t = test(P[:m])
        if t and t[-1]['state'] == 'undecided': a['undecided'] += 1; a['of these the next piece cannot be a return'] += kind(P[:m])[2] != 'last piece runs away'
print(dict(a))
P = mk([30,20,25,15,19,9,28,21,26]); print('plain example, shared price', show(P), from1(centers(P)))
P = mk([30,20,25,15,19,9,40,33,38]); print('plain example, other side', show(P), from1(centers(P)))
