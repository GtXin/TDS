"""B: resolve queries for *seen* positions only. Check monotonicity and two-sided witnesses."""
from collections import Counter
import json,csv
from pathlib import Path
from compare import declarative,operational
from paths import random_paths
root=Path(__file__).resolve().parent

def seen(p,rows):
    n=len(p)
    # Sparse representation: every omitted seen key is a definite no.
    a={}
    for z in rows:
        a['s',z['s']]=True
        if z['q'] is not None:
            for f in 'emq':
                a[f,z[f]]=True
    if rows and rows[-1]['q'] is None:
        z=rows[-1]
        if not z['d']<=p[-1][1]<=z['g']:
            a['e',n-1]=None
        if n-1==z['m'] or ('e',n-1) in a:
            a['m',z['m']]=None
    else:
        r=0 if not rows else rows[-1]['m']+2
        u=max(n-2,r)
        if u==n-2 and p[u][2]<=p[-1][1]<=p[u][3]:
            a['s',u]=True
        else:
            for j in range(u,n):
                a['s',j]=None
    return a

def run():
    result={}
    def check(label,paths):
        c=Counter()
        for p in paths:
            old={}
            for n in range(len(p)+1):
                v=p[:n]
                rows=operational(v,'B')
                a=seen(v,rows)
                c['prefixes']+=1
                for f,j in set(old)|set(a):
                    prev,now=old.get((f,j),False),a.get((f,j),False)
                    if j<n-1 and prev is not None:
                        assert now is prev,(v,rows,(f,j),old,a)
                    if now is None:
                        c[f+'_waiting']+=1
                        assert n<=j+{'s':2,'q':0,'m':2,'e':1}[f]
                    else:
                        c[f+'_yes']+=now
                    if f=='s' and j+2>=n and now is True:c['s_forced_before_formation']+=1
                c['questions']+=4*n
                c['no']+=4*n-len(a)
                old=a
        print(label,c,flush=True)
        result[label]=c
    check('cases',[json.loads(r['path']) for r in csv.DictReader((root/'cases.csv').open())])
    check('real',json.loads((root/'inputs/real.json').read_text()).values())
    check('random',random_paths())

    def path(v):return [[x,y,min(x,y),max(x,y)] for x,y in zip(v,v[1:])]
    examples=[
        ('s',0,[9,16],[10,14],[6,8]),
        ('s',0,[9,16,6],[10],[8]),
        ('s',1,[9,16,6],[8,7],[10,8]),
        ('e',2,[25,16,21,11],[15],[16]),
        ('m',2,[25,16,21,11],[15],[16,9]),
        ('m',2,[12,19,14,17],[10,13],[10,15]),
        ('m',2,[12,19,14,17,10],[13],[15]),
        ('e',3,[12,19,14,17,10],[13],[15]),
    ]
    for f,j,v,positive,negative in examples:
        for func in [declarative,operational]:
            for extra,value in [([],None),(positive,True),(negative,False)]:
                p=path(v+extra)
                assert seen(p,func(p,'B')).get((f,j),False) is value,(v,extra,f,j)
    # When the last unpaired leg ends inside, the next Z must touch, so m cannot finalize here.
    p=path([25,16,21,11,16])
    assert seen(p,declarative(p,'B')).get(('m',2),False) is False
    result['B_witnesses']=[dict(field=f,i=j,prefix=v,yes=y,no=no) for f,j,v,y,no in examples]
    (root/'trials/data/positions.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':run()
