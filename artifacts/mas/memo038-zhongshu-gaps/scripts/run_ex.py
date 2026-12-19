import sys
from datetime import datetime, timedelta
sys.path.insert(0, "/home/user/TDS/src")
from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
def segs(p):
    from datetime import timezone; t0=datetime(2024,1,1,tzinfo=timezone.utc); out=[]
    for i in range(len(p)-1):
        a,b=p[i],p[i+1]
        out.append(Segment(i,"x",i,i+1,float(i),float(i+1),t0+timedelta(hours=i),t0+timedelta(hours=i+1),a,b,min(a,b),max(a,b),1 if b>a else -1,t0+timedelta(hours=i+1)))
    return out
ex={"1":[0,30,5,20,15,22,8,13,-5,2,-3],"2":[18,12,16,13,30,15,35,20,26,21,40,30,34],
"3":[25,14,20,15,19,14.5,19.5,15.5,18.5,14,20,15,19.2,15.2,30,24,28],"4":[10,20,15,18,15,22,18,25,21,24,19],"5":[10,18,6,10,4,8,3],
"d1":[18,12,16,13,19,14,22,18,24,20],"d2":[18,12,16,13,19,14,22,16,24,20],"d3":[18,22,10,14,12,20,16]}
for k,p in ex.items():
    r=scan_zhongshus(segs(p))
    print(k,[(c.start,c.terminal,c.confirmation,c.low,c.high,c.observed_stop) for c in r.centers])
