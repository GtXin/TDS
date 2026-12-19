"""Second randomized pass: variant rules, interior-extreme synthetic segments (mode C), long recognize runs (mode B2)."""
import sys, random, collections
sys.path.insert(0,'/tmp/review')
from common import *
src=open('/tmp/review/randtest.py').read()
exec(src[src.index('def segs_from_P'):src.index('C=collections.Counter()')])   # segs_from_P, oracle
exec(src[src.index('def step'):src.index('random.seed(20261219)')])           # step, randE

def scan_variant(S, touch_closes=False):
    n=len(S); k=0; res=[]
    while k<n:
        s=k
        while s+2<n:
            D=max(x.low for x in S[s:s+3]); G=min(x.high for x in S[s:s+3])
            if D<=G: break
            s+=1
        else: break
        closed=None
        for e in range(s+2,n-1):
            X,Y=S[e],S[e+1]
            if X.low>G or X.high<D: continue
            okU = Y.low>=G if touch_closes else Y.low>G
            okD = Y.high<=D if touch_closes else Y.high<D
            if X.direction==1 and X.end_price>G and okU: closed=e;break
            if X.direction==-1 and X.end_price<D and okD: closed=e;break
        res.append((s,closed,D,G))
        if closed is None: break
        k=closed+1
    return res

def segs_interior(E, pext=0.35):
    out=[]
    for k in range(len(E)-1):
        a,b=E[k],E[k+1]; lo,hi=min(a,b),max(a,b)
        if random.random()<pext: lo-=random.uniform(0,0.6)*(hi-lo)
        if random.random()<pext: hi+=random.uniform(0,0.6)*(hi-lo)
        out.append(Segment(k,'c',3*k,3*k+3,float(3*k),float(3*k+3),T0+timedelta(minutes=3*k),
            T0+timedelta(minutes=3*k+3),a,b,lo,hi,1 if b>a else -1,T0+timedelta(minutes=3*k+3)))
    return out

C=collections.Counter(); EX={}
def check(S,tag):
    r=scan_zhongshus(S); cs=r.centers; n=len(S)
    C[tag+':seq']+=1; C[tag+':centers']+=len(cs)
    if [(c.start,c.terminal,c.low,c.high) for c in cs]!=oracle(S): C[tag+':oracle_mismatch']+=1
    C[tag+':left_missing']+=sum(c.left is None for c in cs)
    C[tag+':right_missing']+=sum(c.closed and c.right is None for c in cs)
    for c in cs:
        stop=c.terminal if c.terminal is not None else n-1
        if any(S[j].low>c.high or S[j].high<c.low for j in range(c.start,stop+1)):
            C[tag+':center_with_noncontact_member']+=1; EX.setdefault(tag+':noncontact',(S,c))
    for a,b in zip(cs,cs[1:]):
        C[tag+':adj']+=1
        up=S[a.terminal].direction==1
        if not (b.low>a.high if up else b.high<a.low): C[tag+':ADJ_NOT_STRICT_DISJOINT']+=1; EX.setdefault(tag+':adj',(S,a,b))
        if b.start<=a.terminal: C[tag+':SHARE']+=1
        off=b.start-a.confirmation; C[tag+f':start=q+{off}']+=1
        if off>1: EX.setdefault(tag+':off',(S,a,b))
        if off==1:
            q=a.confirmation
            # original-direction start would be q+2; compare cores
            if q+4<n:
                D2=max(S[j].low for j in range(q+2,q+5)); G2=min(S[j].high for j in range(q+2,q+5))
                if D2<=G2 and (D2,G2)!=(b.low,b.high): C[tag+':q+1_start_core_differs_from_q+2_window']+=1
    v=scan_variant(S,True); base=[(c.start,c.terminal,c.low,c.high) for c in cs]
    if v!=base: C[tag+':strict_touch_variant_changes_output']+=1

random.seed(7)
for i in range(3000):
    intmode=i%2==0
    E=randE(random.randint(6,40),intmode)
    check(segs_from_E(E),'A_int' if intmode else 'A_float')
    check(segs_interior(E),'C_int' if intmode else 'C_float')
NB=int(sys.argv[1]) if len(sys.argv)>1 else 150
for i in range(NB):
    m=random.randint(150,220); P=[float(random.randint(0,60))]; d=random.choice((1,-1))
    for _ in range(m): P.append(float(step(int(P[-1]),d,True,0,60))); d=-d
    for mode in ('strong','weak'):
        pairs=list(recognize(P,mode)['confirmed'])
        if len(pairs)<3: continue
        S=segs_from_P(P,pairs)
        C[f'B2_{mode}:segments']+=len(S)
        C[f'B2_{mode}:segs_with_interior_extreme']+=sum(min(x.start_price,x.end_price)!=x.low or max(x.start_price,x.end_price)!=x.high for x in S)
        check(S,'B2_'+mode)
for k in sorted(C): print(f'{k:55s} {C[k]}')
for k,v in EX.items():
    S=v[0]; print('EXAMPLE',k,'segments(start,end,L,H)=',[(x.start_price,x.end_price,x.low,x.high) for x in S][:40]); print('   ',v[1:])
