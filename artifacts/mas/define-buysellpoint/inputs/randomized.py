"""A coarse grid and explicit external facts for the conditional questions, fixed before proposals."""
from hashlib import sha256
from random import Random
from pathlib import Path
from collections import Counter
import gzip
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from fixtures import D,SEED,make,pack

TARGET=D/"inputs"/"randomized.jsonl.gz"

def path(r,n,i):
    trend=r.choice((-1,1))
    yy=[r.randint(65,78)]
    ext={}
    for j in range(n):
        if i%3==0:
            lo,hi=yy[-1]-4,yy[-1]+4
        elif i%3==1:
            lo,hi=yy[-1]-10,yy[-1]+10
        else:
            lo,hi=60,84
        a=yy[-1]
        b=r.randint(a+1,hi) if trend>0 else r.randint(lo,a-1)
        left,right=sorted((a,b))
        if i%4!=0:
            left-=r.choice((0,0,0,0,1,2,3))
            right+=r.choice((0,0,0,0,1,2,3))
        ext[j]=(left,right)
        yy.append(b)
        trend*=-1
    return make(yy,ext)

def given(r,x):
    p=x[0][0]
    side=r.choice(("B","S"))
    is_buy=side=="B"
    trend="down" if is_buy else "up"
    core=[p+2,p+5] if is_buy else [p-5,p-2]
    test=r.randrange(8)
    f=dict(trend=trend,core=core,ended=True,div=side,change="none",phase=True,osc=bool(r.randrange(2)))
    if test in (2,3):f.update(div="none",change=side)
    if test==4:f.update(div="none",ended=False)
    if test==5:f.update(div="none",trend="range")
    if test==6:f.update(phase=False)
    if test==7:f={k:None for k in f}
    if r.random()<0.3:
        f[r.choice(list(f))]=None
    return [side,f]

def create():
    rp=Random(SEED)
    rf=Random(SEED+1)
    for i in range(10000):
        n=rp.randint(4,28)
        x=path(rp,n,i)
        yield [x,*given(rf,x)]

def read():
    with gzip.open(TARGET,mode="rt") as inp:
        for line in inp:yield json.loads(line)

if __name__=="__main__":
    assert __debug__
    c=Counter()
    rows=list(create())
    payload="".join(pack(x)+"\n" for x in rows).encode()
    TARGET.write_bytes(gzip.compress(payload,mtime=0))
    assert rows==list(read())
    for x,side,f in rows:
        c["paths"]+=1
        c["stages_including_zero"]+=len(x)+1
        assert all(t[0]!=t[1] and t[2]<=min(t[:2])<=max(t[:2])<=t[3] for t in x)
        assert all(t[1]==u[0] and (u[0]-u[1])*(t[0]-t[1])<0 for t,u in zip(x,x[1:]))
        c["segments"]+=len(x)
        c["extreme_beyond_endpoint"]+=sum(v[2]<min(v[:2]) or v[3]>max(v[:2]) for v in x)
        c["paths_with_repeated_knot"]+=(len({x[0][0],*(v[1] for v in x)}) < len(x)+1)
        c["direction_"+side]+=1
        c["some_missing_fact"]+=any(t is None for t in f.values())
        c["second_questions"]+=len(x)-1
    c["unique_price_chains"]=len(set(pack(r[0]) for r in rows))
    meta={"seed_prices":SEED,"seed_facts":SEED+1,"length":[4,28],"payload_sha256":sha256(payload).hexdigest(),
          "gzip_sha256":sha256(TARGET.read_bytes()).hexdigest(),**c}
    TARGET.with_name("randomized.json").write_text(json.dumps(meta,indent=1)+"\n")
    print(meta)
