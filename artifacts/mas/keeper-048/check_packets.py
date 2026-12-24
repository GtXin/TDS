"""Round-trip and integrity audit. Does not read reviewers' work."""
from pathlib import Path
import csv,hashlib,json
from collections import Counter
priv=Path(__file__).resolve().parent
trial=priv.parent/'define-beichi-048'
out=trial/'trials/packets'
def read(p):
 with p.open('r',encoding='utf8',newline='') as f:return list(csv.DictReader(f))
key=read(priv/'packet_key.csv')
back={r['token']:r for r in key}
assert len(back)==len(key)
report={}
original={r['id']:r for r in read(trial/'sentences.csv')}
corrected={r['id']:r for r in read(trial/'corrected.csv')}
assert list(original)==list(corrected)
assert sum(r!=original[i] for i,r in corrected.items())==9
ids=[];author={'body','reply'}
for page in ('check1','part1','part2','check2','part3'):
 f=out/(page+'.csv')
 a=read(f)
 gold=Counter()
 for i,r in enumerate(a,1):
  assert list(r)==['token','voice','text']
  if page.startswith('check') and i<=2:
   assert r['voice']=='editor'
   continue
  b=back.pop(r['token'])
  assert b['page']==page and r['voice']==b['voice']
  if b['id']:
   ids.append(b['id'])
   z=corrected[b['id']]
   assert (z['voice'],z['text'])==(r['voice'],r['text'])
  else:
   assert r['voice'] in author
   gold[b['gold']]+=1
   if page.startswith('part'):
    assert b['parent'] in corrected and corrected[b['parent']]['text']!=r['text']
  if page=='part2' and i==547:
   assert sum(corrected[k]['voice'] in author for k in ids)==958
 assert sum(gold.values())==10
 if page.startswith('check'):assert gold['silent']==gold['swallowed']==1
 else:assert set(gold)=={'outside','conflicts','follows'} and len(a)<=1000
 report[page]={'length':len(a),'authors':sum(r['voice'] in author for r in a),'controls':sum(gold.values()),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
assert not back and ids==list(corrected)
readers=[{r['id']:r for r in read(trial/f'reader{i}.csv')} for i in (1,2)]
actual=read(trial/'cards.csv')
expected=[i for i,r in corrected.items() if r['voice'] in author and any(i in m for m in readers)]
assert expected==[r['id'] for r in actual]
for r in actual:
 for k,v in corrected[r['id']].items():assert v==r[k]
 for i,reader in enumerate(readers,1):
  for k in ('role','sense','says'):assert r[k+str(i)]==reader.get(r['id'],{}).get(k,'')
print(json.dumps(report,indent=2))
