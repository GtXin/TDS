"""限读公开题、命题和合表。只查记录、价格和举证，不生成类别。"""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import csv
import json
import re
import math

D = Path(__file__).resolve().parents[2]

def rows(name):
    with (D/name).open(encoding='utf-8', newline='') as f:
        values = list(csv.DictReader(f))
    table = {r['id']:r for r in values}
    assert len(table)==len(values),name
    return table

def digest(name):
    return sha256((D/name).read_bytes()).hexdigest()[:12]

for name in ('cases.csv','claims.md','ground.md','query.md','decisions.md','inputs/synthetic-anchors.json','public.csv','reading/joined.csv','reading/one/sorted.csv','reading/one/reconcile.md'):
    print(name, digest(name))
pub = rows('public.csv')
joined = rows('reading/joined.csv')
combined = rows('reading/one/sorted.csv')
cards = {k:r for k,r in joined.items() if r['scope']=='card'}
assert list(cards)==list(combined)
assert list(joined)==[k for k in pub if k in joined]
for reader in ('one','two'):
    raw=rows('reading/'+reader+'/cards.csv')
    extra=rows('reading/'+reader+'/extra.csv')
    assert raw.keys().isdisjoint(extra)
    raw.update(extra)
    titles=set(re.findall(r'^#{2,3}\s+([A-Z][0-9]+)\s',(D/'reading'/reader/'cases.md').read_text(),re.M))
    assert {r['case'] for r in raw.values()}==titles
    assert set(raw)=={k for k,r in joined.items() if r[reader+'_role']}
    for k,v in raw.items():
        assert joined[k]['text']==v['text']
        assert all(joined[k][reader+'_'+t]==v[t] for t in ('role','sense','says','case'))
    print(reader, 'original/extra, case headings',len(raw),len(titles))
for k,r in joined.items():
    assert all(r[t]==pub[k][t] for t in ('id','text','voice','lesson','line'))
    assert (r['scope']=='card')==(r['voice'] in {'body','reply'})
    if k not in cards: continue
    a=combined[k]
    assert a['sense'] and a['role'] in {'definition','claim','example','advice'} and a['reason']
    for field,label in [('one','一'),('two','二')]:
        tag={'definition':'定','claim':'命','example':'例','advice':'议'}.get(r[field+'_role'])
        if tag:assert (label+'·'+r[field+'_case']+'（'+tag+'）') in a['reason'], (k,a)
roles = Counter(r['role'] for r in combined.values())
types = Counter(r['sense'] for r in combined.values())
print('joined, authored, context, senses, roles', len(joined),len(cards),len(joined)-len(cards),len(types),roles)
print('author voices',Counter(r['voice'] for r in cards.values()))
print('single, double different, double matching',Counter('single' if not (r['one_role'] and r['two_role']) else 'same' if r['one_role']==r['two_role'] else 'diff' for r in cards.values()))
print('roles outside either', [k for k,r in cards.items() if combined[k]['role'] not in (r['one_role'],r['two_role'])])
print('original def/eg, now other', [k for k,r in cards.items() if ({r['one_role'],r['two_role']} & {'definition','example'}) and combined[k]['role'] not in {'definition','example'}])
cases = rows('cases.csv')
xs={}
sources=[]
for k,r in cases.items():
    x=xs[k]=json.loads(r['x'])
    kind=int(r['kind'])
    p=float(r['p'])
    assert kind in {1,2,3} and r['side'] in {'B','S'} and math.isfinite(p)
    assert not x or p==x[0][0]
    for i,(a,b,l,h) in enumerate(x):
        assert all(math.isfinite(z) for z in (a,b,l,h))
        assert a!=b and l<=min(a,b)<max(a,b)<=h,k
        if i:assert x[i-1][1]==a and (a-x[i-1][0])*(b-a)<0,k
    if kind==3:
        assert 0<=int(r['s'])<=int(r['e'])-2 and int(r['e'])<len(x)
        assert not r['facts']
    else:
        assert (kind==1 and not x) or (kind==2 and len(x)>=2)
        assert not r['s'] and not r['e']
        f=json.loads(r['facts'])
        assert set(f)=={'trend','ended','phase','div','change','core','osc'}
        assert f['trend'] in {'down','up','range',None}
        for key in ('div','change'):assert f[key] in {'B','S','none',None}
        for key in ('phase','osc','ended'):assert f[key] is None or isinstance(f[key],bool)
        assert f['core'] is None or len(f['core'])==2 and f['core'][0]<=f['core'][1]
    for v in r['answer'].split('|'):
        assert v in ({'P','N'} if kind==3 else {'M','N'}) or v.startswith('Y@')
        if v.startswith('Y@'):
            price = float(v[2:])
            if kind==1:assert p==price
            else:
                q = int(r['e'])+1 if kind==3 else len(x)-1
                assert price in x[q][1:],k
    sources+=re.findall(r'L\d+:\d+-\d+',r['source'])
claims=re.findall(r'L\d+:\d+-\d+',(D/'claims.md').read_text())
assert not (set(sources+claims)-cards.keys())
print('questions, kinds, ranks and kind/side',len(cases),Counter(r['kind'] for r in cases.values()),Counter(r['rank'] for r in cases.values()),Counter((r['kind'],r['side']) for r in cases.values()))
print('unique references in cases, in claims',len(set(sources)),len(set(claims)))
for name,a,b in [('T08','T01','T04'),('T09','T02','T05'),('H74e','H74c','H74f')]:
    assert xs[name]==xs[a][:-1]==xs[b][:-1] and cases[a]['answer'].startswith('Y@') and cases[b]['answer']=='N'
    assert all(cases[name][f]==cases[a][f]==cases[b][f] for f in ('s','e','side'))
    print('P witnesses',name,a,b)
assert xs['T27']==xs['T17'][:-1]
assert xs['T24']==xs['T17'] and xs['C25']==xs['T01']
assert xs['H71']==xs['H74a']==xs['H74b']
assert xs['H71'][3:]==xs['H74c'] and xs['H71'][4:]==xs['H74d']
for a,b in [('C24','S01'),('H74c','S02')]:
    assert xs[a][-2:]==xs[b]
    z=xs[a][:3]
    bounds=[max(m[2] for m in z),min(m[3] for m in z)]
    assert bounds==json.loads(cases[b]['facts'])['core']
    print('pair',a,b,'core',bounds, 'p into return',xs[a][-3:])
for k,y in json.loads((D/'inputs/synthetic-anchors.json').read_text()).items():
    q=y['q'];assert q==y['e']+1==int(cases[k]['e'])+1
    assert y['s']==int(cases[k]['s'])
    order=y['order'];moments,prices=zip(*order)
    assert all(a<b for a,b in zip(moments,moments[1:]))
    assert xs[k][q]==[prices[0],prices[-1],min(prices),max(prices)]
    target=float(cases[k]['answer'].split('@')[1])
    assert y['extreme_occurrences']==[t for t,z in order if z==target]
    assert len(y['evidence'])==len(xs[k]) and max(moments)<=y['evidence'][q]
    print('anchors',k,target,y['extreme_occurrences'],'evidence',max(y['evidence'][:q+1]))

# 补题只查对照是否保留其余字段，不从字段推标签。
def facts(k):
    return json.loads(cases[k]['facts'])

assert xs['S19']==xs['S21'] and facts('S19')['change'] is None
assert dict(facts('S19'),change='none')==facts('S21')
for name in ('S06','S22'):
    assert xs[name][0][0]==xs[name][1][1] and xs[name][0][1]!=xs[name][0][0]
for triplet in [('S23','S24','S25'),('S26','S27','S28')]:
    for name,value in zip(triplet,[True,False,None]):
        assert xs[name]==xs[triplet[0]] and facts(name)==dict(facts(triplet[0]),osc=value)
        assert cases[name]['answer']==cases[triplet[0]]['answer']
    print(triplet,xs[triplet[0]],'osc true, false, null')
for name,ref in [('F11','F01'),('F12','F01'),('F13','F02')]:
    assert facts(name)==facts(ref) and cases[name]['rank']=='probe'
    d,g=facts(name)['core']
    assert d<=float(cases[name]['p'])<=g
print('supplementary comparisons checked')
