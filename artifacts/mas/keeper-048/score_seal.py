"""Reads exactly two submitted folders after release. No planted item IDs in the report."""
from pathlib import Path
from collections import Counter
import csv,hashlib,sys,json
priv=Path(__file__).resolve().parent
seal=priv.parent/'define-beichi-048/trials/seal'
out=seal/'scoring'
def read(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(name,fields,rows):
 out.mkdir(exist_ok=True)
 with (out/name).open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fields,lineterminator='\n');w.writeheader();w.writerows(rows)
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
manifest=json.loads((priv/'seal_freeze.json').read_text())
for name,h in manifest.items():assert sha(seal/'packets'/name)==h
assert len(sys.argv)==3
reviewers=sys.argv[1:]
key=read(priv/'seal_key.csv')
labels=['outside','fits','follows','conflicts','silent','swallowed']
actions=set(labels[-3:])
scores=[];data={};ok=True
for reader in reviewers:
 for name in ('check1','check2','part1'):
  path=seal/reader/f'{name}.csv'
  if not path.is_file():print(path,'not submitted');ok=False;continue
  q=read(path)
  k={r['token']:r for r in key if r['page']==name and r['voice'] in {'body','reply'}}
  rows={r['token']:r for r in q}
  assert len(rows)==len(q) and set(rows)==set(k),(path,len(q),len(k))
  assert all(r['verdict'] in labels and r.get('candidate','A')=='A' and r.get('inherited','0') in {'0','1'} and r['reason'].strip() for r in q)
  misses=[v['gold'] for t,v in k.items() if v['gold'] and rows[t]['verdict']!=v['gold']]
  calibration=name!='part1'
  faults=len(set(misses)&{'swallowed','silent'})
  passed=faults==0 if calibration else len(misses)<=1
  if not passed:ok=False
  scores.append(dict(reviewer=reader,page=name,score=10-len(misses),total=10,faults_detected=2-faults if calibration else '',status='pass' if passed else 'replace',sha256=sha(path)))
  print(reader,name,10-len(misses),passed)
  if not calibration:data[reader]={v['id']:rows[t] for t,v in k.items() if v['id']}
if scores:save('scores.csv',list(scores[0]),scores)
if not ok:quit()
retained=[];totals=[];diff=[];exchange=[]
for row in read(priv/'held.csv'):
 if row['voice']!='reply':continue
 item=dict(id=row['id'],candidate='A',voice=row['voice'],text=row['text'])
 for j,reader in enumerate(reviewers,1):
  a=data[reader][row['id']]
  item['reviewer'+str(j)]=reader
  for col in ('verdict','inherited','reason'):item[col+str(j)]=a[col]
 retained.append(item)
 if item['verdict1']!=item['verdict2']:
  diff.append(item)
  if {item['verdict1'],item['verdict2']}&actions:exchange.append(item)
assert len(retained)==48
for filename,rows in [('retained',retained),('disagreements',diff),('exchange',exchange)]:save(filename+'.csv',list(retained[0]),rows)
for j,reader in enumerate(reviewers,1):
 counts=Counter(r['verdict'+str(j)] for r in retained)
 totals.append(dict(reviewer=reader,n=len(retained),**{x:counts[x] for x in labels},inherited=sum(r['inherited'+str(j)]=='1' for r in retained),same=len(retained)-len(diff),different=len(diff),exchange=len(exchange)))
save('counts.csv',list(totals[0]),totals)
print(totals)
