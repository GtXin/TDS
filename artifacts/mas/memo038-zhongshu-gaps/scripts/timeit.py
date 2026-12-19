import sys,time,random; sys.path.insert(0,'/tmp/review')
from common import *
random.seed(1)
for m in (30,60,100):
    P=[float(random.randint(0,60))]; d=1
    for _ in range(m):
        while True:
            x=float(random.randint(0,60))
            if (x-P[-1])*d>0: break
        P.append(x); d=-d
    t=time.time(); r=recognize(P,'strong'); print(m,time.time()-t,len(r['confirmed']))
