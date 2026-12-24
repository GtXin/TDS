"""Change only the outer-range policy for fixed B rows. No movement grouping."""
import json
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parent
def read(filename):return json.loads((root/filename).read_text())
def limit(r,x):
    pieces=x[r['s']:r['e']]
    return [min(v[2] for v in pieces),max(v[3] for v in pieces)]
def relation(a,b):
    if a[0]>b[1]:return 'down'
    if a[1]<b[0]:return 'up'
    return 'overlap'

def run():
    inputs=read('inputs/real.json')
    counts=Counter()
    out={}
    for key,allrows in read('trials/data/real.json').items():
        p=inputs[key]
        rows=allrows['outputs']['B']
        out[key]=[]
        for a,b in zip(rows,rows[1:]):
            if b['q'] is None: continue
            assert a['q'] is not None
            z=[[r['dd'],r['gg']] for r in (a,b)]
            pre=[limit(r,p) for r in (a,b)]
            u,v=relation(*z),relation(*pre)
            counts['closed_pairs']+=1
            counts['different']+=u!=v
            counts[u+' -> '+v]+=1
            out[key].append(dict(starts=[a['s'],b['s']],z=z,before_e=pre,z_relation=u,before_e_relation=v))
    print(counts)
    (root/'trials/data/outer.json').write_text(json.dumps(dict(counts=counts,pairs=out),indent=2)+'\n')

if __name__=='__main__':run()
