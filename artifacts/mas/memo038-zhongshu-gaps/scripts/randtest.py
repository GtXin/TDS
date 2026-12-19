import sys, random, collections, math
sys.path.insert(0,'/tmp/review')
from common import *

def segs_from_P(P, pairs):
    out=[]
    for k,(a,b) in enumerate(pairs):
        ps=P[a:b+1]
        out.append(Segment(k,'r',a,b,float(a),float(b),T0+timedelta(minutes=a),T0+timedelta(minutes=b),
            ps[0],ps[-1],min(ps),max(ps),1 if ps[-1]>ps[0] else -1,T0+timedelta(minutes=b)))
    return out

def oracle(S):
    """independent re-implementation of 002 for cross-check"""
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
            if X.direction==1 and X.end_price>G and Y.low>G: closed=e;break
            if X.direction==-1 and X.end_price<D and Y.high<D: closed=e;break
        res.append((s,closed,D,G))
        if closed is None: break
        k=closed+1
    return res

C=collections.Counter(); notes=collections.defaultdict(list)
def analyse(S, tag):
    r=scan_zhongshus(S)
    o=oracle(S)
    mine=[(c.start,c.terminal,c.low,c.high) for c in r.centers]
    if o!=mine: C[tag+':oracle_mismatch']+=1; notes[tag+':oracle_mismatch'].append((o,mine))
    n=len(S); H=[x.high for x in S]; L=[x.low for x in S]
    cs=r.centers
    C[tag+':sequences']+=1; C[tag+':centers']+=len(cs)
    for c in cs:
        s,e=c.start,c.terminal
        if c.low==c.high: C[tag+':zero_height']+=1
        if c.left is None: C[tag+':left_missing']+=1
        if c.closed and c.right is None: C[tag+':right_missing']+=1
        stop = e if e is not None else n-1
        # all members touch core?
        for j in range(s,stop+1):
            if L[j]>c.high or H[j]<c.low: C[tag+':member_no_contact']+=1; break
        if c.closed:
            C[tag+':closed']+=1
            m=e-s+1
            if m>=9: C[tag+':members>=9']+=1
            if m>=10: C[tag+':members>=10']+=1
            if e-s>=9: C[tag+':nonterminal_members>=9']+=1
        # gap1: entering first segment, and original 1-shift window
        X=S[s]
        entering = (X.direction==1 and X.start_price<c.low) or (X.direction==-1 and X.start_price>c.high)
        if entering:
            C[tag+':start_entering']+=1
            if s+3<n:
                D2=max(L[s+1:s+4]); G2=min(H[s+1:s+4])
                if D2<=G2 and (D2,G2)!=(c.low,c.high):
                    C[tag+':start_entering_core_differs']+=1
                    if not (c.low<=D2 and G2<=c.high): C[tag+':shift_core_not_subset']+=1
                if D2>G2: C[tag+':shift_window_empty']+=1
    # touch-edge returns (gap 4) : count ending decisions 'returned' where return extreme == boundary exactly
    for d in r.decisions:
        if d.stage=='ending' and d.outcome=='returned':
            X,Y=S[d.index],S[d.index+1]
            if (X.direction==1 and Y.low==d.high) or (X.direction==-1 and Y.high==d.low):
                C[tag+':touch_return']+=1
    # adjacent pairs
    for a,b in zip(cs,cs[1:]):
        C[tag+':adjacent_pairs']+=1
        up = S[a.terminal].direction==1
        disjoint = b.low>a.high if up else b.high<a.low
        nonstrict = b.low>=a.high if up else b.high<=a.low
        if not disjoint: C[tag+':ADJ_CORE_NOT_STRICTLY_DISJOINT']+=1; notes[tag+':adj'].append(([ (x.start_price,x.end_price) for x in S],a,b))
        if not nonstrict: C[tag+':ADJ_CORE_OVERLAP']+=1
        if b.start<=a.terminal: C[tag+':SHARE_MEMBERS']+=1
        off=b.start-a.confirmation
        C[tag+f':next_start=q+{off}']+=1
        # swing ranges
        sa,ea=a.start,a.terminal; sb=b.start; eb=b.terminal if b.terminal is not None else n-1
        def rng(lo,hi,par=None):
            idx=[j for j in range(lo,hi+1) if par is None or (j-par)%2==0]
            return min(L[j] for j in idx), max(H[j] for j in idx)
        # (a) all members incl terminal
        DDa,GGa=rng(sa,ea); DDb,GGb=rng(sb,eb)
        ov_a = (DDb<=GGa) if up else (GGb>=DDa)
        # (b) all members excluding terminal of each
        DDa2,GGa2=rng(sa,ea-1); DDb2,GGb2=rng(sb,(eb-1) if b.terminal is not None else eb)
        ov_b = (DDb2<=GGa2) if up else (GGb2>=DDa2)
        # (c) Zn = segments with opposite direction to the exit (pullback-direction for trend), excluding terminal  [original: Z = same dir as A,C]
        def zr(lo,hi,par): 
            idx=[j for j in range(lo,hi+1) if (j-par)%2==0]; return min(L[j] for j in idx), max(H[j] for j in idx)
        DDa3,GGa3=zr(sa,ea-1,sa); DDb3,GGb3=zr(sb,(eb-1) if b.terminal is not None else eb,sb)
        ov_c = (DDb3<=GGa3) if up else (GGb3>=DDa3)
        for k_,v in (('incl_terminal',ov_a),('excl_terminal',ov_b),('Zn_parity_of_s',ov_c)):
            if disjoint and v: C[tag+f':cores_disjoint_but_swing_overlap[{k_}]']+=1
    # skipped triples: overlapping triple windows not contained in any member range [s, stop]
    ranges=[(c.start, c.terminal if c.terminal is not None else n-1) for c in cs]
    for j in range(n-2):
        D=max(L[j:j+3]); G=min(H[j:j+3])
        if D<=G:
            C[tag+':overlap_triples']+=1
            if not any(s<=j and j+2<=t for s,t in ranges):
                C[tag+':triples_not_inside_any_center']+=1
                # classify: triples with a segment beyond a terminal (straddle) vs in tail after last center
                if any(s<=j<=t<j+2 for s,t in ranges): C[tag+':  straddle_terminal']+=1
                elif cs and j>ranges[-1][1]: C[tag+':  after_last_center']+=1
                else: C[tag+':  other']+=1
    return r

def step(prev,d,intmode,lo,hi):
    if intmode:
        return random.randint(prev+1,max(prev+1,hi)) if d>0 else random.randint(min(prev-1,lo),prev-1)
    return random.uniform(prev,max(prev,hi)+1e-9+ (1 if prev>=hi else 0)) if d>0 else random.uniform(min(prev,lo)-(1 if prev<=lo else 0),prev)
def randE(n,intmode):
    E=[random.randint(0,30) if intmode else random.uniform(0,30)]
    d=random.choice((1,-1))
    for _ in range(n):
        x=step(E[-1],d,intmode,0,30)
        if x==E[-1]: x=E[-1]+d*0.5
        E.append(x); d=-d
    return E

random.seed(20261219)
NA=int(sys.argv[1]) if len(sys.argv)>1 else 3000
for i in range(NA):
    intmode = i%2==0
    E=randE(random.randint(6,40),intmode)
    analyse(segs_from_E(E),'A_int' if intmode else 'A_float')
# Mode B: random strokes through recognize
NB=int(sys.argv[2]) if len(sys.argv)>2 else 1500; badB=collections.Counter()
for i in range(NB):
    m=random.randint(30,150)
    P=[float(random.randint(0,60))]; d=random.choice((1,-1))
    for _ in range(m):
        x=float(step(int(P[-1]),d,True,0,60)); P.append(x); d=-d
    for mode in ('strong','weak'):
        res=recognize(P,mode); pairs=list(res['confirmed'])
        if len(pairs)<3: badB[mode+':<3 confirmed']+=1; continue
        S=segs_from_P(P,pairs)
        if any(min(x.start_price,x.end_price)!=x.low or max(x.start_price,x.end_price)!=x.high for x in S):
            badB[mode+':interior_extreme_beyond_endpoint']+=1
        try:
            analyse(S,'B_'+mode)
        except ValueError as ex:
            badB[mode+':validate_error:'+str(ex)]+=1
for k in sorted(C): print(f'{k:60s} {C[k]}')
print(dict(badB))
for k,v in notes.items(): print(k, v[:2])
