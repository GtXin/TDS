"""Compare two independent implementations, the case oracle, revisions and constructed continuations."""
import hashlib
from collections import Counter
from common import *
from make_cases import build
from benchmark import detail,pairs
from trials import from_rule,from_test

def scan(d,m):
    a=from_rule.scan(d,m)
    b=from_test.scan(d,m)
    c=[detail(d,p,z,m)[0] for p,z in pairs(d)]
    assert a==b==c,(m,d,a,b,c)
    assert all(y in ('yes','no','missing','wait') for y in a)
    return a

def witness(d,m):
    p,z=pairs(d)[-1]
    y,_,t=detail(d,p,z,m)
    assert y=='wait' and t['m']>0
    s=d['segments']
    dr=t['delta']
    a=s[-1][1]
    v=s[-1][5]
    b=max(r[3] for r in s)+1 if dr>0 else min(r[2] for r in s)-1
    ext=s+[[a,b,min(a,b),max(a,b),v,v+1,v+2]]
    for h,want in [(0,'yes'),(dr*t['m'],'no')]:
        more=dict(segments=ext,h=d['h'][:v+1]+[h],centers=detect(ext))
        assert scan(more,m)[-1]==want

def check(d,c,expected=None):
    prev={m:[] for m in 'AB'}
    for n in range(0,len(d['segments'])+1):
        pre=prefix(d,n)
        c['prefix']+=1
        for m in 'AB':
            a=scan(pre,m)
            c['answers.'+m]+=len(a)
            assert len(a)>=len(prev[m])
            assert all(v=='wait' or v==a[j] for j,v in enumerate(prev[m]))
            if 'wait' in a:
                assert a.index('wait')==len(a)-1
                witness(pre,m)
                c['witness.'+m]+=1
            prev[m]=a
    for m in 'AB':
        assert prev[m]==scan(d,m)
        if expected!=None:assert prev[m]==expected,(d['id'],prev[m],expected)
    c['paths']+=1

def live():
    raw=json.loads((root/'inputs/live.json').read_text())
    summary={}
    for k,d in real():
        last=[]
        changes=[]
        revisions=0
        lost=0
        prior=None
        for r in raw[k]:
            x=r['x']
            s=[list(map(int,z)) for z in r['segments']]
            assert s==r['segments']
            obs=dict(segments=s,centers=detect(s),h=d['h'][:x+1])
            val=[scan(obs,m) for m in 'AB']
            assert all(0<=row[6]<=x for row in s)
            if x<1000:
                if last!=s[:len(last)]: revisions+=1
                if prior and len(val[0])<len(prior[0]):lost+=1
                last=s
            if val!=prior or x>=5497:
                changes.append(dict(x=x,verdicts=val,segments=len(s)))
            prior=val
        summary[k]=dict(revisions_including_w=revisions,shrinking_output=lost,changes=changes)
    return summary

def main():
    assert __debug__
    summary={}
    with (root/'cases.csv').open() as f:
        import csv
        cs=list(csv.DictReader(f))
    for label,it in [('cases',build()),('real',(d for k,d in real())),('random',random_paths())]:
        c=Counter()
        dig=hashlib.sha256()
        for j,d in enumerate(it):
            if label=='random':dig.update(json.dumps(d,separators=(',',':'),sort_keys=True).encode()+b'\n')
            if label=='cases':
                for field in ('segments','centers','h','expected'):assert d[field]==json.loads(cs[j][field])
            check(d,c,d.get('expected'))
        if label=='random':
            spec=json.loads((root/'inputs/random.json').read_bytes())
            assert spec['sha256']==dig.hexdigest() and c['prefix']==spec['prefixes']
        summary[label]=dict(c)
        print(label,c,flush=True)
    summary['raw']=live()
    dump('trials/comparison.json',summary)
if __name__=='__main__':main()
