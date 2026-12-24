"""Extra worked checks after the freeze. These examples do not enter the case score."""
import json,csv
from pathlib import Path
from compare import declarative,operational
from probe import baseline
root=Path(__file__).resolve().parent
examples={r['id']:json.loads(r['path']) for r in csv.DictReader((root/'cases.csv').open())}
p=examples['D06']
samples={id:examples[id] for id in ['C01','C02','C03','C04','C05','C14','C17','C18','C19','D06','D11']}
samples['D06_more']=p+[[18,16,16,18]]
samples['Z_returns_later']=p[:3]+[[15,14,14,15],[14,18,12,18]]
samples['outer_all']=[[8,13,8,13],[13,10,6,18],[10,15,10,15]]
out={}
for name,p in samples.items():
    items={r:declarative(p,r) for r in 'AB'}
    assert all(items[r]==operational(p,r) for r in 'AB')
    items.update(path=p,WX022=baseline(p))
    out[name]=items
for name,ans in [('D06',(None,None,4)),('D06_more',(None,5,4)),('Z_returns_later',(3,3,3))]:
    r=out[name]
    assert (r['WX022'][0][-1],r['A'][0]['q'],r['B'][0]['q'])==ans
assert out['C04']['B']==[dict(s=0,d=16,g=21,m=4,e=4,q=5,dd=9,gg=25)]
assert out['C14']['B'][1]['s']==4 and out['C14']['B'][1]['g']==11
assert out['outer_all']['B'][0]['dd']==8 and out['outer_all']['B'][0]['gg']==15
assert all(out['D11']['B'][0][k]==v for k,v in dict(m=8,q=None,d=10,g=20).items())
(root/'trials/data/worked.json').write_text(json.dumps(out,indent=2)+'\n')
print('worked paths',len(out))
