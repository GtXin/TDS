import sys,time,random; sys.path.insert(0,'/tmp/review')
from common import *
random.seed(1)
for m in (150,250):
    P=[30.0]; d=1
    for _ in range(m):
        x=float(random.randint(31,60) if d>0 and P[-1]<60 else random.randint(0,int(P[-1])-1)) if d>0 or P[-1]>0 else 1.0
        if (x-P[-1])*d<=0: x=P[-1]+d
        P.append(x); d=-d
    t=time.time(); r=recognize(P,'strong'); print(m,time.time()-t,len(r['confirmed']))
