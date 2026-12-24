from pathlib import Path
import re,hashlib,json,secrets
parent=Path(__file__).resolve().parent
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def gram(t,k=11):return {t[i:i+k] for i in range(len(t)-k+1)}
def norm(t):return re.sub('[^a-zA-Z0-9一-龥]','',re.sub(r'<[^>]+>|!\[.*?\]\(.*?\)|200[6-9]-\d\d-\d\d\s+\d\d:\d\d:\d\d','',t)).lower()
docs=sorted(Path('docs/memo').rglob('*.md'))
txts='\n'.join(x.read_text() for x in docs)
g=gram(norm(txts))
out={}
for n,start in [(34,28),(47,49),(48,35),(51,66)]:
 lines=Path(f'references/chan_theory/{n:03}.md').read_text().splitlines()
 quoted={x for x in gram(norm(''.join(lines[start-1:])))&g if len(re.findall("[一-龥]", x)) >= 7 and not re.search('中说禅2007|匿名|举报|评论|教你炒股|股票33|名缠文|名缠途|删除此人|缠中说禅20|走势的多义性',x)}
 cite=list(set(re.findall(fr'\bL0*{n}:\d+|chan_theory/0{n}\.md',txts)))
 print(n, sorted(quoted)[:20],cite)
 if not cite and not quoted:out[n]=start
seed=parent/'seed'
if not seed.exists():seed.write_text(secrets.token_hex(32))
draw=sorted(out,key=lambda n:hashlib.sha256(f'{seed.read_text()}-{n}'.encode()).hexdigest())
print('draw',draw)
(parent/'screen.json').write_text(json.dumps(dict(files={str(p):digest(p) for p in docs},pool=out,draw=draw),indent=2))
