"""Run from the root after writing the proposal. Optional first argument is a staged file."""
import csv, hashlib, json, re, sys
from pathlib import Path
base=Path(__file__).resolve().parent
target=Path("docs/memo/memoWX_043_Chan_zhongshu.md")
src=Path(sys.argv[1]) if len(sys.argv)>1 else target
body=src.read_text()
def table(p):return list(csv.DictReader((base/p).open()))
def data(p):return json.loads((base/p).read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for line in (base/'before-proposals.sha256').read_text().splitlines():
    value,file=line.split()
    assert digest(base/file)==value
for r in csv.DictReader((base/'sources.tsv').open(),delimiter='\t'):
    assert digest(Path(r['source']))==r['sha256']
assert target.name in (target.parent/'README.md').read_text()
assert re.findall('^## (\\d{3}) —',body,re.M)==['000','001','002','003','004','005']
assert re.findall('^### 002\\.([a-f]) —',body,re.M)==list('abcdef')
assert body.count('## Appendix ')==2 and body.count('## References')==1
assert body.count('```')%2==0
text,refs=body.split('## References')
numbers=[int(n) for n in re.findall(r'^([0-9]+)\. ',refs,re.M)]
citations=[int(n) for n in re.findall(r'\[(\d+)(?:, L[^\]]+)?\]',text)]
assert list(dict.fromkeys(citations))==numbers==list(range(1,31)),(list(dict.fromkeys(citations)),numbers)
links=0
for doc,path in [(body,target),(base.joinpath('README.md').read_text(),base/'README.md'),(base.joinpath('sheet.md').read_text(),base/'sheet.md')]:
    for link in re.findall(r'\]\(([^ )]+)\)',doc):
        filename,_,anchor=link.partition('#')
        destination=path.parent/filename
        assert destination.exists(),destination
        if anchor.startswith('L'):
            assert max(map(int,re.findall(r'\d+',anchor)))<=len(destination.read_text().splitlines())
        links+=1
assert body.count('![')==5
assets=target.with_suffix('')
for k,name in [('020','image005.jpg'),('054','image003.jpg'),('054','image002.gif')]:
    assert digest(assets/('lesson'+k+'-'+name))==digest(Path('references/chan_theory')/k/name)
for name in ['real-core.png','nine.png']:
    assert digest(assets/name)==digest(base/'trials'/name)
quotes=[]
for lesson,linenos in {17:[45,373,*range(1047,1058,2)],18:[24,64],20:range(62,75,2),33:[16],54:[*range(27,52,2),169],60:[20,22,24,26],63:[23],83:[19,21]}.items():
    lines=Path(f'references/chan_theory/{lesson:03}.md').read_text().splitlines()
    for i in linenos:
        value=lines[i-1]
        if value.startswith('!['):continue
        if (lesson,i)==(54,169):value=value.split('问题2：')[0].rstrip()
        quotes.append(value)
assert [t[2:] for t in body.splitlines() if t.startswith('> ') and not t.startswith('> ![')]==quotes
snippet=body.split('```python\n')[1].split('\n```')[0]
assert snippet.replace('\n','\n        ') in Path('references/cc_algo/local_snapshot/374268381a3e/src/cc/algo/zhongshu_phase.py').read_text()
assert not any(line.rstrip()!=line for line in body.splitlines())
assert len(table('cards.csv'))==582
trace=table('case-trace.csv')
assert len(trace)==295 and sum(r['related_paths']=='—' for r in trace)==82
assert len(table('cases.csv'))==75
assert len({r['path'] for r in table('cases.csv') if r['expected']!='null'})==47
assert len(table('trials/review/joined_after.csv'))==1225
assert len(table('trials/seal/review/joined_after.csv'))==46
for i,k in enumerate('AB'):
    a=data('trials/review/after.json')[k]
    assert a['actionable_union']==27+i and a['actionable_both']==24+i
    assert a['actionable_differences']==3
    assert data('trials/data/summary.json')['cases'][k+'_pass']==50
assert data('trials/seal/review/after.json')['B']['same']==46
for tag in ('real','random'):
    x=data('trials/data/summary.json')[tag]
    if tag=='random':
        assert x['observations']==224392
        for field,v in [('any',7193),('start_core',4236)]:
            assert sum(x[field+'_different_'+j] for j in ['simple','actual'])==v
probe=data('trials/probe.json')['real']
assert [sum(r['counts'].get(k,0) for r in probe.values()) for k in ('triples','overlapping','different_bounds')]==[270,236,10]
expected=[[8,8,8,8,8,8],[8,8,8,8,8,8],[12,11,12,11,10,9],[15,14,14,13,12,11]]
actual=[]
for k,r in data('trials/data/real.json').items():
    z=probe[k]['WX022']
    actual.append([len(z),sum(t[-1]!=None for t in z)]+[r['counts'][label][field] for label in 'AB' for field in ['formed','closed']])
assert expected==actual
w=data('trials/data/real.json')['weak/weak']['outputs']
for label,m,s,g in [('A',60,62,2847),('B',61,63,3000)]:
    pre,nxt=w[label][9:11]
    assert (pre['s'],pre['d'],pre['g'],pre['m'],pre['e'],pre['q'])==(53,2736,2789,m,61,62)
    assert (nxt['s'],nxt['d'],nxt['g'])==(s,2823,g)
out=data('trials/data/outer.json')['counts']
assert (out['closed_pairs'],out['different'],out['overlap -> down'],out['up -> overlap'])==(32,9,8,1)
for name,n in [('positive_width',1439),('border_exits',6929),('from_q',4664),('pair_screen',0),('parity',0)]:
    assert data('trials/data/clauses.json')['random']['B'][name]['changed']==n
for size,n,ok,bad in [('4',8008,6916,80),('5',97240,74344,1416)]:
    r=data('trials/nine.json')['exhaustive'][size]
    assert (r['paths'],r['all_six_touch'],r['failed_partition'])==(n,ok,bad)
print('verified',src,len(body),'chars',len(quotes),'source lines',len(numbers),'ordered references',links,'local links','5 figures',digest(src))
