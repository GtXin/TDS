"""Verify canonical WX048 references, quoted text, companion assets and executable examples. No writes."""
import textwrap
import csv,hashlib,json,re,sys
from pathlib import Path
from common import base,make,real,root
from benchmark import detail
from compare import scan
from fractions import Fraction as Q

assert __debug__
repo=Path(__file__).resolve().parents[3]
memo=repo/'docs/memo'
stem='memoWX_048_Chan_beichi'
here=root/'writing' if '--draft' in sys.argv else memo
text=(here/(stem+'.md')).read_text()
refs=text.split('## References\n')[1]
body=text.split('## References\n')[0]
nums=[int(x) for x in re.findall(r'\[(\d+)\]',body)]
assert list(dict.fromkeys(nums))==list(range(1,31))
assert re.findall(r'^(\d+)\. ',refs,re.M)==list(map(str,range(1,31)))
assert re.findall(r'^## (\d{3})',text,re.M)==[f'{n:03d}' for n in range(6)]
for x in ['001.a','001.b','001.c','002.a','002.b','002.c','002.d','002.e','002.f']:
    assert x in body.split('## 001 —')[0] and '### '+x+' —' in body
for link in re.findall(r'\]\(([^)]+)\)',refs):assert (memo/link).is_file(),link
for fn in re.findall(r'(?:src="|\]\()('+stem+r'/[^\)"]+)',text):
    assert (here/fn).is_file()
    assert (here/fn).read_bytes()==(root/'writing'/fn).read_bytes()
assert (here/stem/'image001.jpg').read_bytes()==(repo/'references/chan_theory/064/image001.jpg').read_bytes()
def clean(x):return re.sub(r'\s+|<[^>]*>|\*','',x)
for name,lesson in [('1','024'),('2','037'),('3','064')]:
    section=text.split('### A.'+name)[1].split('\n##')[0]
    src=clean((repo/'references/chan_theory'/(lesson+'.md')).read_text())
    for q in re.findall('^> (.*)$',section,re.M):assert clean(q) in src,q
cc=repo/'references/cc_algo/local_snapshot/374268381a3e/src/cc/algo/engine.py'
assert text.split('```python\n')[1].split('```')[0].strip() == textwrap.dedent("\n".join(cc.read_text().splitlines()[473:477]))
for row in (root/'before-proposals.sha256').read_text().splitlines():
    sig,fn=row.split('  ')
    assert sig==hashlib.sha256((root/fn).read_bytes()).hexdigest(),fn
cards={r['id'] for r in csv.DictReader((root/'cards.csv').open())}
assert len(cards)==929
for f in (root/'candidates').glob('?-*.md'):
    ids=set(re.findall(r'L\d+:\d+-\d+',f.read_text()))
    assert ids and ids<=cards,ids-cards
print('references, tree, quotes, assets, clauses and frozen inputs verified')
d=make(base[:11],24)
p,z=d['centers']
assert [detail(d,p,z,m)[2]['m'] for m in 'AB']==[-220006,1410552]
assert [scan(d,m) for m in 'AB']==[['no'],['yes']]
h=d['h']
assert [sum(max(t,0) for t in h[l+1:r+1]) for l,r in [(72,76),(96,100),(168,178),(216,240)]]==[129025,632072,1127511,2802162]
fast=slow=Q(base[0])
signal=Q(0)
lines=[]
for k,val in enumerate(h):
    j,n=divmod(k,24)
    close=Q(base[j]) if n==0 else Q(base[j])+(Q(base[j+1])-Q(base[j]))*n/24
    fast+=(close-fast)*Q(2,13)
    slow+=(close-slow)*Q(2,27)
    diff=fast-slow
    signal+=(diff-signal)*Q(2,10)
    lines.append((diff,signal))
    assert round(2000000*(diff-signal))==val
assert lines[115][0]>0>lines[116][0] and lines[119][1]>0>lines[120][1]
sample=dict(real())['weak/weak']
h=sample['h']
assert [sum(max(-t,0) for t in h[510:k+1]) for k in [800,849,872]]==[366467098,477286238,479752083]
history=json.loads((root/'inputs/live.json').read_text())['weak/weak']
for j,x in [(7,837),(8,903)]:
    assert min(r['x'] for r in history if len(r['segments'])>j and r['segments'][j][:6]==sample['segments'][j][:6])==x
assert [sample['segments'][j][-1] for j in [7,8,45,46]]==[849,911,5498,5498]
assert len(history[[r['x'] for r in history].index(744)]['segments'])==6
assert scan(make(base[:11],4,{15:8,39:4},{3:[13,22]}),'A')==['no']
print('241 exact EMA columns, window differences, weak/weak evidence, record and continuation examples verified')
if here==memo:
    idx=(memo/'README.md').read_text()
    assert idx.count('| WX 048 |')==1
    for x in ['.pdf','.md']:
        assert ']('+stem+x+')' in idx
        assert (memo/(stem+x)).read_bytes()==(root/'writing'/(stem+x)).read_bytes()
    print('canonical files and index verified')
