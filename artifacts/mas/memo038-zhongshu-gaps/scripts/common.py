import sys
sys.path[:0]=['/home/user/TDS/src','/home/user/TDS']
from datetime import datetime, timedelta, timezone
from chanlab.algo.xianduan import recognize
from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
T0=datetime(2026,1,1,tzinfo=timezone.utc)

def expand(E, r1=0.3, r2=0.2):
    P=[E[0]]; n=len(E)-1
    for k in range(n):
        a,b=E[k],E[k+1]; d=b-a; sg=1 if d>0 else -1
        m=min(abs(d), abs(E[k+2]-b)) if k+1<n else abs(d)
        if k>0: m=min(m,abs(a-E[k-1]))
        p1=b-sg*r1*m; p2=p1-sg*r2*m
        P+=[round(p1,6), round(p2,6), b]
    return P

def segs_from_E(E):
    """Segments directly from endpoint list (H/L = endpoints) – independent of recognize."""
    out=[]
    for k in range(len(E)-1):
        a,b=E[k],E[k+1]
        out.append(Segment(k,'x',3*k,3*k+3,float(3*k),float(3*k+3),T0+timedelta(minutes=3*k),
            T0+timedelta(minutes=3*k+3),a,b,min(a,b),max(a,b),1 if b>a else -1,T0+timedelta(minutes=3*k+3)))
    return out

def recog_check(E):
    P=expand(E); want=[(3*k,3*k+3) for k in range(len(E)-1)]; info={}
    for mode in ('strong','weak'):
        r=recognize(P,mode)
        segs=list(r['confirmed'])+list(r['tail'])
        info[mode]=dict(ok=segs==want, nconf=len(r['confirmed']), ntail=len(r['tail']),segs=segs)
    return P,info

def cores(E,s,e):
    H=[max(E[k],E[k+1]) for k in range(len(E)-1)]; L=[min(E[k],E[k+1]) for k in range(len(E)-1)]
    return H,L
