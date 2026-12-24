from pathlib import Path
import re,secrets,json,hashlib
folder=Path(__file__).resolve().parent
def source(n):return Path(f'references/chan_theory/{n:03}.md')
def norm(s):return re.sub('[^a-zA-Z0-9\u4e00-\u9fff]','',re.sub('<[^>]+>','',s)).lower()
def gram(t,k=10):return set(t[i:i+k] for i in range(len(t)-k+1))
memos=sorted(Path('docs/memo').glob('*.md'))
s='\n'.join(x.read_text() for x in memos)
cited=set(map(int,re.findall(r'\bL0*(\d+):\d+',s)))
cited.update(map(int,re.findall(r'chan_theory/(\d+)\.md|(?!)',s)))

mg=gram(norm(s))
pool={}
for n in range(1,109):
 if n in cited:continue
 lines=source(n).read_text().splitlines()
 ix=next((i for i,l in enumerate(lines) if re.search('匿名|缠中说禅.*200[6-8][-年]|回复|问答',l)),None)
 if ix and re.search('背[弛驰]', ''.join(lines[ix:])) and not ({g for g in gram(norm(''.join(lines[ix:]))) & mg if re.fullmatch(r'[一-龥]{8,}',re.sub('[a-z0-9]', '', g)) and not re.search('评论|匿名|举报|此人|教你炒股票',g)}):pool[n]=ix+1
print(pool)
if not (folder/'seed').exists():(folder/'seed').write_text(secrets.token_hex(32))
seed=(folder/'seed').read_text()
draw=sorted(pool,key=lambda n:hashlib.sha256(f'{seed}-{n}'.encode()).digest())
print(draw)
(folder/'screen.json').write_text(json.dumps(dict(memos={str(x):hashlib.sha256(x.read_bytes()).hexdigest() for x in memos},cited=sorted(cited),pool=pool,draw=draw),indent=2))
for n in draw:
 print(n)
 for i,l in enumerate(source(n).read_text().splitlines(),1):
  if i>=pool[n] and re.search('背[弛驰]',l):print(i,re.sub('<[^>]+>','',l)[:30])
