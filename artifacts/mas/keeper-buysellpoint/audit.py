"""Verify the released file against the ten sources. Keep overlaps private."""
from extract import *
from draw import seed,ticket
import subprocess

def rows(f):
    return list(csv.DictReader(f.open()))
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def norm(t):
    return re.sub('[^a-z0-9一-龥]','',t.lower())
opened=rows(out/'sentences.csv')
closed=rows(here/'sealed.csv')
copies=rows(here/'copies.csv')
ot=[(r['id'],norm(r['text'])) for r in opened]
ct=[(r['id'],norm(r['text'])) for r in closed if r['voice'] in ('reply','question')]
assert not set(q for _,q in ot).intersection(q for _,q in ct)
assert all(int(r['line'])<=ends[chosen] for r in opened if int(r['lesson'])==chosen)
assert all(int(r['line'])>ends[chosen] for r in closed)
assert all(r['voice'] in ('body','reply','question','editor') for r in opened+closed+copies)
assert len(set(r['id'] for r in opened+closed+copies))==len(opened+closed+copies)
seen=set()
def shared(a,b,m):
    return {a[j:j+m] for j in range(len(a)-m+1) if a[j:j+m] in b}
for ci,c in ct:
    if len(c)<4:continue
    for oi,o in ot:
        if len(o)<4:continue
        if c in o or o in c or (len(c)>=12 and len(o)>=12 and shared(c,o,12)):
            seen.add((ci,oi))
(here/'overlap.tsv').write_text(''.join(f'{c}\t{o}\n' for c,o in sorted(seen)))
print('overlap',sorted(seen))
memos={}
for line in (here/'active_memos.tsv').read_text().splitlines():
    name,h=line.split('\t')
    assert sha(name)==h,(name,'memo changed, use original version')
    memos[name]=norm(Path(name).read_text())
matches={(ci,name) for ci,c in ct if len(c)>=4 for name,m in memos.items() if c in m}
(here/'short_matches.tsv').write_text(''.join(f'{c}\t{o}\n' for c,o in sorted(matches)))
print('memo full matches', sorted(matches)[:20])
def links(path):
    return [(l,p) for l,p in (s.split('\t') for s in path.read_text().splitlines())]
op=links(out/'charts.txt')
cl=links(here/'sealed_charts.txt')
assert not set(sha(p) for _,p in op).intersection(sha(p) for _,p in cl)
for n,start in starts.items():
    src=source/f'{n:03}.md'
    lines=src.read_text().splitlines()
    placements=[(f'L{n}:{i}',str(source/m[1])) for i,x in enumerate(lines,1) for m in image_pattern.finditer(x)]
    assert placements==[(l,p) for l,p in op+cl if l.startswith(f'L{n}:')]
    assert set(re.findall(r' - (image\S+)',src.read_text()))=={Path(p).name for _,p in placements}
    for r in opened+closed+copies:
        if int(r['lesson'])!=n:continue
        i=int(r['line'])
        x=peel(lines[i-1])
        assert r['text'] in x
        assert r['id'].startswith(f'L{n}:{i}-')
        assert r['voice']=='editor' or not re.search('娇注|娇加注|[(（]注[：:]',r['text']),r['id']
    s=[r for r in opened if int(r['lesson'])==n]
    print(n,len(s),*(sum(r['voice']==v for r in s) for v in ('body','reply','question','editor')),len([l for l,p in op if l.startswith(f'L{n}:')]))
files=sorted(set(p for _,p in op+cl))
info=subprocess.run(['sips','-g','pixelWidth','-g','pixelHeight',*files],check=True,capture_output=True,text=True).stdout
(here/'dimensions.txt').write_text(info.replace(str(Path.cwd())+'/',''))
assert len(re.findall(r'pixelWidth: [1-9]\d*',info))==len(files)
assert len(re.findall(r'pixelHeight: [1-9]\d*',info))==len(files)
print('links verified:',len(op),len(set(p for _,p in op)),len(cl),len(files))
print('responses',len(set(r['line'] for r in closed if r['voice']=='reply')),'point mentions',len(set(r['line'] for r in closed if r['voice']=='reply' and re.search('买点|卖点|[一二三123][买卖]',r['text']))))
print('ticket',ticket(chosen))
