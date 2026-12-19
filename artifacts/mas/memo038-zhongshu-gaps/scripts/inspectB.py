import sys,random; sys.path.insert(0,'/tmp/review')
from common import *
def segs_from_P(P, pairs):
    out=[]
    for k,(a,b) in enumerate(pairs):
        ps=P[a:b+1]
        out.append(Segment(k,'r',a,b,float(a),float(b),T0+timedelta(minutes=a),T0+timedelta(minutes=b),
            ps[0],ps[-1],min(ps),max(ps),1 if ps[-1]>ps[0] else -1,T0+timedelta(minutes=b)))
    return out

def step(prev,d,intmode,lo,hi):
    if intmode:
        return random.randint(prev+1,max(prev+1,hi)) if d>0 else random.randint(min(prev-1,lo),prev-1)
    return random.uniform(prev,max(prev,hi)+1e-9+ (1 if prev>=hi else 0)) if d>0 else random.uniform(min(prev,lo)-(1 if prev<=lo else 0),prev)
random.seed(5)
shown=0
for i in range(200):
    m=random.randint(30,80); P=[float(random.randint(0,60))]; d=random.choice((1,-1))
    for _ in range(m): P.append(float(step(int(P[-1]),d,True,0,60))); d=-d
    r=recognize(P,'strong'); pairs=list(r['confirmed'])
    for k,(a,b) in enumerate(pairs):
        ps=P[a:b+1]
        if min(ps)<min(ps[0],ps[-1]) or max(ps)>max(ps[0],ps[-1]):
            print('P=',P); print('pairs',pairs, 'keys',list(r.keys())); print('seg',k,(a,b),ps); shown+=1; break
    if shown: break
