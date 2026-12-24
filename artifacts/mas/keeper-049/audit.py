from pathlib import Path
import hashlib,csv,json,re,collections
from PIL import Image, ImageOps
keeper=Path(__file__).resolve().parent
root=keeper.parent/'define-zoushi-049'
def read(p,d=','):
 with p.open() as f:return list(csv.DictReader(f,delimiter=d))
def hashfile(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def norm(s):return re.sub(r'[^a-z0-9一-龥]', '',s.lower())
opened=read(root/'sentences.csv')
sealed=read(keeper/'held.csv')
copies=read(keeper/'copies.csv')
sources=read(root/'sources.tsv','\t')
charts=read(root/'charts.txt','\t')
assert (root/'sentences.csv').read_bytes()==(keeper/'check.csv').read_bytes()
assert len(sources)==10 and len(charts)==40
for r in sources+charts:assert hashfile(r.get('file',r.get('source')))==r['sha256']
source_lines={r['lesson']:Path(r['source']).read_text().splitlines() for r in sources}
for item in charts:
 l,i=item['line'][1:].split(':')
 assert Path(item['file']).name in source_lines[l][int(i)-1]
allrows=opened+sealed+copies
assert len(set(r['id']for r in allrows))==len(allrows)
assert {r['voice']for r in allrows}=={'body','reply','question','editor'}
assert not {norm(r['text'])for r in opened}&{norm(r['text'])for r in sealed if r['voice']!='editor'}
assert not {r['sha256'] for r in charts}&{r['sha256']for r in read(keeper/'charts.txt','\t')}
anomalies=[]
for r in allrows:
 assert len(r['text'])>=4
 assert r['id']==f"L{r['lesson']}:{r['line']}-{r['sentence']}"
 raw=source_lines[r['lesson']][int(r['line'])-1]
 raw=re.sub(r'</?(?:span|strong|em|br)\b[^>]*>','',raw)
 raw=re.sub(r'20[01][0-9]-\d\d-\d\d\s+\d\d[:：]\d\d[:：]\d\d','',raw)
 if norm(r['text']) not in norm(raw):anomalies.append(r['id'])
print('source normalization notes',len(anomalies),anomalies)
assert not anomalies
preview=Image.new('RGB',(4*410,2*425),'white')
for i,p in enumerate(sorted((root/'views').glob('*.png'))):
 with Image.open(p) as page:
  page.load()
  preview.paste(ImageOps.contain(page,(405,420)),((i%4)*410,(i//4)*425))
preview.save(keeper/'preview.jpg',quality=85)
out=dict(sources=len(sources),charts=len(charts),open=len(opened),held=len(sealed),duplicates=len(copies),unmatched_normalizations=anomalies,
 open_hashes={str(p.relative_to(root)):hashfile(p) for p in [root/'sentences.csv',root/'sources.tsv',root/'charts.txt',root/'coverage.md',*sorted((root/'views').glob('*.png'))]})
(keeper/'audit.json').write_text(json.dumps(out,indent=2)+'\n')
print('IDs, voices, source hashes, chart links, duplicate exclusions, open transfer checked.')
