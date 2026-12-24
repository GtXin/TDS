import os, sys, random, itertools, collections
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rule2 import rule, up
from rule import rule as old_rule
from test2 import test
from api2 import centers
from api import centers as old_centers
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
 19: (mk([18,12,16,13,22,18,24,10,15,8,14,9,13]), [(1,3,4,5,13,16,'ended'),(5,7,7,8,18,22,'ended'),(8,12,None,None,10,14,'going on')]),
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
print('random lists', len(L), 'inside extremes', sum(any(p[2] < min(p[:2]) or p[3] > max(p[:2]) for p in P) for P in L), 'centers', sum(len(rule(P)) for P in L), 'by the old rule', sum(len(old_rule(P)) for P in L), 'ended', sum(c['ret'] is not None for P in L for c in rule(P)), 'third piece leaves', sum(c['ret'] == c['s']+3 for P in L for c in rule(P)))
print('lists whose centers differ from the old rule', sum(centers(P) != old_centers(P) for P in L))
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

def walk(rg, n, drift=0):
    pr = [0]; d = rg.choice((1, -1))
    for _ in range(n): pr.append(pr[-1]+d*rg.randint(1, 20)); d = -d
    return mk(pr)
rc = random.Random(7)
W = [walk(random.Random(7+i), 300) for i in range(2000)]
def show(P): return ' '.join(str(x) for x in [P[0][0]]+[q[1] for q in P]) + ''.join(f'; piece {i} covers {q[2]}-{q[3]}' for i, q in enumerate(P, 1) if (q[2], q[3]) != (min(q[:2]), max(q[:2])))

print('\n== added one at a time')
a = C()
for P in L:
    prev = []
    for m in range(1, len(P)+1):
        cur = centers(P[:m]); a['steps'] += 1
        for i, o in enumerate(prev):
            if i >= len(cur) or cur[i][0] != o[0]: a['formed taken back'] += 1; continue
            c = cur[i]
            a['range changed'] += c[4:6] != o[4:6]
            a['ended changed'] += o[6] == 'ended' and c != o
            if c[1] < o[1]:
                q = P[m-2]
                a['member taken back: state '+o[6]+', by', o[1]-c[1], 'was the last piece', o[1] == m-2, 'ran away', (q[1] > o[5] and up(q)) or (q[1] < o[4] and not up(q))] += 1
        prev = cur
print(dict(a))

print('\n== removal')
base = [rule(P) for P in L]
nomem = lambda cs: [(c['s'], c['leave'], c['ret'], c['ZD'], c['ZG']) for c in cs]
for d in ['1 share a price','1 one price is enough','2 first','2 later','2 runs towards','2 without reaching','3 later pieces before the leaving piece','3 third piece is both',
          '3 all later pieces while not ended','4 earliest','4 direction of piece 1','4 direction of the return','4 return or later','4 return or later, but no shared piece','inside prices']:
    R = [rule(P, frozenset([d])) for P in L]
    print(d, '|', sum(r != b for r, b in zip(R, base)), '| not only members', sum(nomem(r) != nomem(b) for r, b in zip(R, base)))

print('\n== properties')
def lemma(P, a):
    share = lambda i: max(q[2] for q in P[i:i+3]) <= min(q[3] for q in P[i:i+3])
    for i in range(len(P)-2):
        x, z = P[i], P[i+2]; a['triples'] += 1
        a['share: common differs from first-with-third'] += share(i) != (x[2] <= z[3] and z[2] <= x[3])
        if not share(i):
            a['failed'] += 1
            a['failed, third not beyond first against its direction'] += not (z[3] < x[2] if up(x) else z[2] > x[3])
            if i+3 < len(P): a['failed, triple one later exists'] += 1; a['failed twice in a row'] += not share(i+1)
def props(P, a):
    cs = centers(P)
    for x, y in zip(cs, cs[1:]):
        w = 'third leaves' if x[2] == x[0]+2 else 'later leaves'
        above = P[x[3]][2] > x[5]
        a[w, 'pairs'] += 1
        a[w, 'range shares a price'] += y[4] <= x[5] and y[5] >= x[4]
        a[w, 'not on the side left'] += not (y[4] > x[5] if above else y[5] < x[4])
        a[w, 'new range not beyond the high (low) of return when it starts later'] += y[0] > x[3] and not (y[4] > P[x[3]][3] if above else y[5] < P[x[3]][2])
        a[w, 'shares a piece'] += y[0] <= x[1]
        a[w, 'between', min(y[0]-x[1]-1, 6)] += 1
def triples(P, a):
    cs = centers(P); n = len(P)
    for i in range(n-2):
        if max(q[2] for q in P[i:i+3]) > min(q[3] for q in P[i:i+3]): continue
        a['sharing'] += 1
        before = [c for c in cs if c[0] <= i]
        if not before:
            a['before the first center, right way' if up(P[i]) == up(P[0]) else 'before the first center, wrong way'] += 1; continue
        c = before[-1]
        if c[0] == i: a['used'] += 1
        elif i+2 <= c[1]: a['inside the members'] += 1
        elif i <= c[1]: a['begins in the members, runs past the last'] += 1
        elif i == c[2]: a['begins with the leaving piece', 'right way' if up(P[i]) == up(P[c[3]]) else 'wrong way'] += 1
        else: a['from the return on, before the next center', 'right way' if up(P[i]) == up(P[c[3]]) else 'wrong way'] += 1
def allext(n, top):
    for pr in zig(n, 1, top):
        yield from itertools.product(*[[(x, y, l, h) for l in range(1, min(x, y)+1) for h in range(max(x, y), top+1)] for x, y in zip(pr, pr[1:])])
SETS = {'random': L, 'walks': W, 'all plain, up to 8 pieces, prices 1-5': [mk(z) for n in range(3, 9) for z in zig(n, 1, 5)],
        'all with inside extremes, 3-4 pieces, prices 1-5': [list(x) for n in (3, 4) for x in allext(n, 5)]}
for name, S in SETS.items():
    a = C(); b = C(); t = C()
    for P in S: lemma(P, a); props(P, b); triples(P, t)
    print('--', name, len(S)); print('  lemma', dict(a)); print('  pairs', dict(b)); print('  triples', dict(t))

print('\n== cutting')
def shift(cs, k): return [tuple(x+k if i < 4 and x is not None else x for i, x in enumerate(c)) for c in cs]
for name, S in (('random', L), ('walks', W)):
    for f, nm in ((old_centers, 'old rule'), (centers, 'new rule')):
        for cut in (1, 2, 3, 4):
            r1, r2, no1, no2, tot = [], [], 0, 0, 0
            for P in S:
                if len(P) < cut+3: continue
                tot += 1
                A = f(P); B = shift(f(P[cut:]), cut)
                sa = {c[0] for c in A}; m = [c[0] for c in B if c[0] in sa]
                if m:
                    r1.append(m[0]-cut)
                    assert [c for c in A if c[0] >= m[0]] == [c for c in B if c[0] >= m[0]]
                else: no1 += 1
                if f is centers:
                    ea = sa | {c[3] for c in A if c[3] is not None}
                    eb = {c[0] for c in B} | {c[3] for c in B if c[3] is not None}
                    x = min((x for x in ea & eb), default=None)
                    if x is None: no2 += 1
                    else:
                        r2.append(x-cut)
                        assert [c for c in A if c[0] >= x] == [c for c in B if c[0] >= x]
            q = lambda r: [sorted(r)[int(g*(len(r)-1))] for g in (.5, .9, 1)] if r else None
            print(name, nm, 'cut', cut, 'lists', tot, '| same first piece of a center: median/90%/max', q(r1), 'never', no1, '| same first piece or same return', q(r2), 'never', no2)
a = C()
for P in L:
    A = centers(P)
    for i, c in enumerate(A):
        a['cut before first piece', shift(centers(P[c[0]:]), c[0]) == A[i:]] += 1
        if c[3] is not None: a['cut before return', shift(centers(P[c[3]:]), c[3]) == A[i+1:]] += 1
print(dict(a))
P = mk([1,10,1,10]+[5,6]*20); print('never-ending', centers(P), centers(P[4:]))
for pr in ([30,20,25,15,19,9,28,21,26],[30,20,25,15,19,9,40,33,38],[30,20,25,15,19,9,17,12],[18,12,16,13,22,18,28,24,34,30,33,29,32]):
    print(show(mk(pr)), from1(centers(mk(pr))), 'old', from1(old_centers(mk(pr))))
print('\n== upside down, stretched')
bad = C()
for P in L:
    A = centers(P)
    bad['flip'] += centers([(31-a, 31-b, 31-h, 31-l) for a, b, l, h in P]) != [c[:4]+(31-c[5], 31-c[4], c[6]) for c in A]
    for nm, f in (('3p+2', lambda x: 3*x+2), ('p*p', lambda x: x*x)):
        bad[nm] += centers([tuple(map(f, q)) for q in P]) != [c[:4]+(f(c[4]), f(c[5]), c[6]) for c in A]
print(dict(bad))
