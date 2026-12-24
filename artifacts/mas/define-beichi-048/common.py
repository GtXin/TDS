"""Frozen segment inputs, synchronized price and weight coordinates. Never manufacture Bi evidence."""
import random
import json
from pathlib import Path
from datetime import datetime,timedelta,timezone
from chanlab.algo._zhongshu_scan import Segment,scan_zhongshus
from chanlab.algo._zoushi_scan import outer_range,DEFAULT_MEMBERS

root=Path(__file__).resolve().parent
base=[15,11,14,13,19,16,18.5,17,20.5,19,21,19.5,21.5]
start=datetime(2000,1,1,tzinfo=timezone.utc)
ticks=[start+timedelta(minutes=i) for i in range(10100)]

def dump(path,rows):
    (root/path).write_text(json.dumps(rows,ensure_ascii=False,indent=2,allow_nan=False)+'\n')

def macd(close):
    fast=slow=close[0]
    signal=0
    for x in close:
        fast+=(x-fast)*(2/13)
        slow+=(x-slow)*(2/27)
        diff=fast-slow
        signal+=(diff-signal)*(2/10)
        yield round((diff-signal)*2*1_000_000)

def detect(segments):
    chain=[Segment(i,'shape',i,i+1,u,v,ticks[u],ticks[v],a,b,l,h,1 if b>a else -1,ticks[w])
           for i,(a,b,l,h,u,v,w) in enumerate(segments)]
    result=scan_zhongshus(chain)
    rows=[]
    for j,z in enumerate(result.centers):
        outer=outer_range(chain,z,j,DEFAULT_MEMBERS)
        rows.append(dict(s=z.start,d=z.low,g=z.high,e=z.terminal,q=z.confirmation,
                         left=None if z.left is None else z.left.x,
                         right=None if z.right is None else z.right.x,dd=outer.low,gg=outer.high))
    return rows

def make(p,width=4,weights=None,extras=None):
    close=[p[0]]
    rows=[]
    for i,(a,b) in enumerate(zip(p,p[1:])):
        step=width if type(width)==int else width[i]
        u=len(close)-1
        close.extend(a+(b-a)*j/step for j in range(1,step+1))
        v=u+step
        lo,hi=(extras or {}).get(i,sorted((a,b)))
        rows.append([a,b,lo,hi,u,v,v+1])
    if weights is None: h=list(macd(close))
    else:
        assert all(0<=i<len(close) for i in weights)
        h=[weights.get(i,0) for i in range(len(close))]
    return dict(segments=rows,centers=detect(rows),h=h)

def prefix(doc,n):
    x=doc['segments'][:n]
    return dict(segments=x,centers=detect(x),h=doc['h'][:x[-1][5]+1 if x else 1])

def real():
    for k,d in json.loads((root/'inputs/real.json').read_text()).items():
        assert detect(d['segments'])==d['centers']
        yield k,dict(segments=d['segments'],centers=d['centers'],h=list(macd([b[2] for b in d['bars']])))

def random_paths():
    rng=random.Random(480041)
    for k in range(10000):
        n=rng.randrange(7,41)
        p=[1000]
        sign=rng.choice((-1,1))
        extras={}
        for i in range(n):
            p.append(p[-1]+sign*rng.randint(1,8))
            sign=-sign
            if k%2:
                l,h=sorted(p[-2:])
                extras[i]=l-rng.randrange(3),h+rng.randrange(3)
        weights={j:rng.randint(-3,3) for j in range(4*n+1)}
        yield make(p,4,weights,extras)

if __name__=='__main__':
    import hashlib
    s=hashlib.sha256()
    stats=dict(seed=480041,paths=0,prefixes=0)
    for d in random_paths():
        stats['paths']+=1
        stats['prefixes']+=len(d['segments'])+1
        s.update(json.dumps(d,separators=(',',':'),sort_keys=True).encode()+b'\n')
    stats['sha256']=s.hexdigest()
    dump('inputs/random.json',stats)
    print(stats)
    print([len(v['centers']) for k,v in real()])
    print(make(base,24)['centers'])
    try:make([8,14,11,13]+base[4:])
    except ValueError as error:
        print('WX045 invalid path:',error)
    else:raise AssertionError('non-alternating path accepted')
