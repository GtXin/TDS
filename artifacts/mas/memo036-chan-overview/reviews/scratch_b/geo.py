import sys,itertools,random
from datetime import datetime,timedelta,timezone
sys.path.insert(0,'/Users/coder/Public/EngineGit/TDS/src')
P=[100,80,90,82,92,66,74,68,76,58,64,52,70,57,80,76,88]
S=lambda p:[(min(a,b),max(a,b),1 if b>a else -1) for a,b in zip(p,p[1:])]
def zs(p,i):
    """center seeded at segment i; Z = same direction as seed; extension by [L20:70]"""
    s=S(p);z=[s[i],s[i+2]];zd=max(z[0][0],z[1][0]);zg=min(z[0][1],z[1][1])
    if zd>zg:return None
    k=i+4
    while k<len(s) and s[k][0]<=zg and s[k][1]>=zd: z.append(s[k]);k+=2
    return dict(box=(zd,zg),DD=min(a[0] for a in z),GG=max(a[1] for a in z),nZ=len(z),
                DD3=min(a[0] for a in z[:2]),GG3=max(a[1] for a in z[:2]))
for nm,i in (('A up-first',1),('B up-first',5),('C up-first',9),('A earliest-three',0),('B with 92-66',4),('57-70 down-first',12)):
    print(nm,zs(P,i))
print('\nfirst-in-sequence triples without common range in the worked path:')
s=S(P)
for i in range(len(s)-2):
    lo=max(x[0] for x in s[i:i+3]);hi=min(x[1] for x in s[i:i+3])
    if lo>hi: print(P[i:i+4],'ranges',s[i:i+3])
print('\nminimum return: r1=first pullback high after leaving B, H=rebound high')
for r1 in (64,65.9,66,67,67.9):
    for H in (63,):
        q=P[:10]+[r1,52,H]
        c=zs(q,9);B=zs(q,5);A=zs(q,1)
        print(r1,H,'trend A-B',B['GG']<A['DD'],'3rd sell ok',r1<B['box'][0],'C',c['box'],'GG_C',c['GG'],'separate from B:',c['GG']<B['DD'],'rebound reached DD_B:',H>=B['DD'])
# TDS scan
from chanlab.algo._zhongshu_scan import Segment,scan_zhongshus
t0=datetime(2026,1,1,tzinfo=timezone.utc)
seg=[]
for i,(a,b) in enumerate(zip(P,P[1:])):
    seg.append(Segment(i,'x',i,i+1,float(i),float(i+1),t0+timedelta(hours=i),t0+timedelta(hours=i+1),float(a),float(b),float(min(a,b)),float(max(a,b)),1 if b>a else -1,t0+timedelta(hours=i+1)))
r=scan_zhongshus(seg)
for c in r.centers:
    m=seg[c.start:(c.terminal+1 if c.terminal is not None else None)]
    d=m[0].direction; z=[x for x in m if x.direction==d]
    print('TDS center start',P[c.start],'->',P[c.start+1],'terminal',c.terminal,'box',c.low,c.high,'Z DD/GG',min(x.low for x in z),max(x.high for x in z),'Z without terminal',min(x.low for x in z if x.id!=c.terminal),max(x.high for x in z if x.id!=c.terminal),'all',min(x.low for x in m),max(x.high for x in m))
