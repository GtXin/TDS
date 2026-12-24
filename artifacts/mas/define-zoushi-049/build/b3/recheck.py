"""Run at TDS root via PYTHONPATH=src .venv/bin/python -B artifacts/mas/define-zoushi-049/build/b3/recheck.py"""
import random, json, csv, sys, hashlib
from collections import Counter
from pathlib import Path
from itertools import pairwise, combinations, product
D=Path(__file__).resolve().parents[2]
sys.path[0:0]=[str(D),str(D/'trials')]
import from_rule, from_test, witness, witness_b
from paths import segments, observe
R=D.parent/'define-zhongshu-043/inputs/real.json'
assert hashlib.sha256(R.read_bytes()).hexdigest()=='4302d14bb7d84fceb30f86b6e847adfaa053617fc1efe6c661fa66794aae1832'
def make(p):return [[a,b,min(a,b),max(a,b)] for a,b in pairwise(p)]
def hull(xs):return [min(x[2] for x in xs),max(x[3] for x in xs)]
def common(xs):return (max(x[2] for x in xs),min(x[3] for x in xs))
def direct(xs):
    # independent from the project scanner
    n=len(xs)
    out=[]
    s=0
    while s+2<n:
        lo,hi=common(xs[s:s+3])
        if lo>hi:
            s+=1
            continue
        q=None
        for j in range(s+3,n):
            a,b,l,h=xs[j-1]
            if l>hi or h<lo: continue
            if (a<b and xs[j][2]>hi) or (a>b and xs[j][3]<lo):
                q=j
                break
        out.append(dict(s=s,e=None if q is None else q-1,q=q,core=[lo,hi],outer=hull(xs[s:n if q is None else q-1])))
        if q is None:break
        s=q
    return out
def edge(ab,cd):
    return 'U' if ab[1]<cd[0] else ('D' if ab[0]>cd[1] else 'X')
def closed(zs):
    return [z for z in zs if z['q'] is not None]
def eclosed(zs):
    return ''.join(edge(z['outer'],w['outer']) for z,w in pairwise(closed(zs)))
def parts(edges):
    # independent mask enumeration
    n=len(edges)+1
    dist=Counter()
    for mask in range(1<<len(edges)):
        cuts=[0]+[k+1 for k in range(n-1) if mask>>k&1]+[n]
        prev=''
        for i,j in pairwise(cuts):
            if j-i==1:prev='P'
            elif set(edges[i:j-1]) in ({'U'},{'D'}) and edges[i]!=prev:prev=edges[i]
            else:break
        else:dist[len(cuts)-1]+=1
    return n,sum(dist.values()),min(dist),dist[min(dist)]
def sig(zs,r):
    return tuple((z['s'],z['e'],*z['outer']) if z['q'] is not None and z['q']<=r else (z['s'],'X') for z in zs if z['s']<r)
def assign(zs,xs):
    for z in zs:z['rows']=xs[z['s']:z['q']]
    return zs
def verify(xs,c):
    allxs=segments(xs)
    zs=direct(xs)
    assert zs==observe(allxs)
    assign(zs,xs)
    for z,w in pairwise(zs):
        assert w['s']-z['q'] in [0,1]
        assert xs[z['e']][2] <= xs[w['s']][0] <= xs[z['e']][3]
        assert edge(z['core'],w['core'])==('U' if xs[z['e']][0]<xs[z['e']][1] else 'D')
        assert edge(hull(z['rows']),hull(w['rows']))=='X'
        b=edge(hull(z['rows'][::2]),hull(w['rows'][::2]))!='X'
        assert not(b and (z['e']-z['s'])%2==0)
        if w['q'] is not None:
            c['closed']+=1
            c['A']+=edge(z['outer'],w['outer'])!='X'
            c['B']+=b
    prev={}
    history=[None]
    for n in range(1,len(xs)+1):
        prefix=xs[:n]
        pre=direct(prefix)
        history.append(pre)
        assign(pre,prefix)
        for i,j in combinations(range(len(pre)+1),2):
            block=pre[i:j]
            c['blocks']+=1
            for arm,impl,other,future in [('a',from_rule.classify_A,from_test.classify_A,witness.extensions),('b',from_rule.classify_B,from_test.classify_B,witness_b.extend)]:
                answer=impl(block)
                assert answer==other(block)
                key=arm,block[0]['s'],block[-1]['s']
                assert prev.get(key,'?') in ('?',answer)
                prev[key]=answer
                if answer=='?':
                    c[arm+'?']+=1
                    for p,want,_ in future(prefix,block):
                        assert all(a[1]==b[0] and (a[1]-a[0])*(b[1]-b[0])<0 for a,b in pairwise(p[n-1:]))
                        got=assign(direct(p),p)[i:j]
                        assert got[-1]['q'] is not None and [v['s'] for v in got]==[v['s'] for v in block]
                        assert impl(got)==other(got)==want
                        c[arm+want]+=1
    for r in range(1,len(xs)-1):
        c['cuts']+=1
        before=sig(history[r+1],r)
        frozen=sig(history[r+2],r)
        if before!=frozen:
            assert frozen[:-1]==before and frozen[-1]==(r-1,'X')
            c['late']+=1
        for after in history[r+3:]:
            assert sig(after,r)==frozen
            c['compare']+=1
def tryspecial(p):
    xs=make(p)
    z=assign(direct(xs),xs)
    print(p,[(v['s'],v['e'],v['q'],v['core'],v['outer'],hull(v['rows'][::2])) for v in z])
    if closed(z):print('parts',parts(eclosed(z)))
for p in [[0,4,2,10,7,9,1,4,2,10,7],[0,4,2,10,7,9,1,8,2,3],[0,4,2,10,7,12,9],[0,4,2,10,7,12,11],[0,8,4,8,4,8,2,3],[4,0,3,1,10,7,14,12,13,5,6,5,6,3,4]]:
    tryspecial(p)
    tryspecial([-x for x in p])
with open(D/'cases.csv') as f:
    for row in csv.DictReader(f):
        xs=make(json.loads(row['prices']))
        zs=direct(xs)
        assert zs==json.loads(row['centers'])
        block=assign(zs,xs)[int(row['first']):int(row['last'])+1]
        assert from_rule.classify_A(block)==row['expected']
        if from_rule.classify_B(block)!=row['expected']:print('B',row['id'],from_rule.classify_B(block))
c=Counter()
for mode,xs in json.loads(R.read_text()).items():
    z=direct(xs)
    print(mode,eclosed(z),parts(eclosed(z)),[v['outer'] for v in z][5:9])
    verify(xs,c)
print('real',c)
c=Counter()
rng=random.Random(49041)
for _ in range(10000):
    d=rng.choice([-1,1])
    p=[0]
    for j in range(rng.randint(3,38)):
        p.append(p[-1]+d*rng.randint(1,7))
        d=-d
    verify(make(p),c)
print('random',c)
num=bad=0
for a,b,c,d,e in product(range(-2,4),repeat=5):
    if not a>b<c>d<e: continue
    for extr in product(range(2),repeat=8):
        rows=make([a,b,c,d,e])
        for k,x in enumerate(rows):
            x[2]-=extr[k*2]
            x[3]+=extr[k*2+1]
        num+=1
        l,h=common(rows[:3])
        if l<=h:continue
        bad+=1
        ll,hh=common(rows[1:])
        assert ll<=d<=hh and rows[2][2]>rows[0][3]
print('expanded down-up-down-up windows',num,bad)
