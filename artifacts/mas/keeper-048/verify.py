"""Audit fixed trial files without writing the public packet."""
from pathlib import Path
import csv,hashlib,json,collections,re
private=Path(__file__).resolve().parent
public=private.parent/'define-beichi-048'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p,delim=','):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter=delim))
def normalize(s):return re.sub('[^a-zA-Z0-9一-龥]','',s).lower()
def grams(s,k=9):return {s[i:i+k] for i in range(len(s)-k+1)}
lot=json.loads((private/'screen.json').read_text())
seed=(private/'seed').read_text()
draw=sorted(map(int,lot['pool']),key=lambda n:hashlib.sha256(f'{seed}-{n}'.encode()).digest())
assert lot['draw']==draw and draw[0]==12
a=read(public/'sentences.csv')
b=read(private/'held.csv')
assert len(set(r['id'] for r in a+b))==len(a+b)
assert not any(r['lesson']=='12' and int(r['line'])>44 for r in a)
assert all(r['lesson']=='12' and int(r['line'])>44 for r in b)
assert not {normalize(r['text']) for r in a}&{normalize(r['text']) for r in b if r['voice']!='editor'}
ga=set().union(*(grams(normalize(r['text'])) for r in a))
gb=set().union(*(grams(normalize(r['text'])) for r in b))
gm=set().union(*(grams(normalize(Path(x).read_text())) for x in lot['memos']))
assert not ga&gb and not gb&gm
for r in read(public/'sources.tsv','\t'):
 assert sha(Path(r['source']))==r['sha256']
images=read(public/'charts.txt','\t')
missing=[]
for r in images+read(private/'charts.txt','\t'):
 if r['sha256']=='MISSING':
  assert not Path(r['file']).exists()
  missing.append(r['line'])
 else:assert sha(Path(r['file']))==r['sha256']
print(json.dumps(dict(
 observed_lot=draw[0],screened_memos=len(lot['memos']),unchanged_memos=sum(sha(Path(f))==v for f,v in lot['memos'].items()),
 author_overlap_open=0,nine_character_overlap_open=len(ga&gb),nine_character_overlap_memos=len(gb&gm),
 open_counts=collections.Counter(r['voice'] for r in a),held_counts=collections.Counter(r['voice'] for r in b),
 open_image_occurrences=len(images),missing=missing,
 sha256={str(p):sha(p) for p in [public/'sentences.csv',public/'coverage.md',public/'sources.tsv',public/'charts.txt',private/'held.csv',private/'charts.txt',private/'screen.json']}),
 indent=2))
