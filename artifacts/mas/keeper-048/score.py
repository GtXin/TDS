"""Run on reviewer directories only. No control text, gold, parent, or token enters public files."""
from pathlib import Path
from collections import Counter
import argparse,csv,json,hashlib,itertools
priv=Path(__file__).resolve().parent
p=priv.parent/'define-beichi-048'
trials=p/'trials'
out=trials/'scoring'
out.mkdir(exist_ok=True)
def read(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(path,fields,rows):
 with path.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n')
  w.writeheader();w.writerows(rows)
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def about(a):
 return dict(n=len(a),**{v:sum(r['verdict']==v for r in a) for v in labels},inherited=sum(r['inherited']=='1' for r in a),inherited_conflicts=sum(r['inherited']=='1' and r['verdict']=='conflicts' for r in a))
labels=['outside','fits','follows','conflicts','silent','swallowed']
actions=set(labels[-3:])
docs={r['id']:r for r in read(p/'corrected.csv')}
auth={'body','reply'}
key=read(priv/'packet_key.csv')
partnames=['part1','part2','part3']
pages=['check1','part1','check2','part2','part3']
verified=json.loads((priv/'packet_verification.json').read_text())
parser=argparse.ArgumentParser()
parser.add_argument('reviewers',nargs='*',default=['text1','text2'])
parser.add_argument('--retain',help='three comma-separated directory pairs e.g. text1+text3,text1+text2,text1+text2')
parser.add_argument("--resolve-priority",action="store_true",help="record a referee override for text3 only when the same B missing-first items triggered text2")
args=parser.parse_args()
scores=[];counts=[];details=[];byfile={};passed={}
for reviewer in args.reviewers:
 for page in pages:
  path=trials/reviewer/(page+'.csv')
  if not path.is_file():continue
  assert digest(trials/'packets'/(page+'.csv'))==verified[page]['sha256']
  rows=read(path)
  a={r['token']:r for r in key if r['page']==page and r['voice'] in auth}
  practice=page.startswith('check')
  choices=[''] if practice else ['A','B']
  expected=set(itertools.product(a,choices))
  vals={(r['token'],r.get('candidate','')):r for r in rows}
  assert len(vals)==len(rows) and set(vals)==expected,(path,len(rows),len(expected),len(expected-set(vals)),len(set(vals)-expected))
  assert all(r['verdict'] in labels and r.get('inherited','0') in ('0','1') and r['reason'].strip() for r in rows)
  wrong={c:{t for t,k in a.items() if k['gold'] and vals[t,c]['verdict']!=k['gold']} for c in choices}
  misses=set.union(*wrong.values())
  fatal={k['gold'] for t,k in a.items() if k['gold'] in {'silent','swallowed'} and t in misses}
  ok=not fatal if practice else len(misses)<=1
  override=False
  if args.resolve_priority and not ok and not practice and reviewer=='text3':
   repeated={r['token'] for r in details if r['reviewer']=='text2' and r['page']==page and r['candidate']=='B'}
   overlap=repeated & wrong['B']
   override=bool(overlap and len(wrong['A'] | (wrong['B']-overlap))<=1 and all(vals[t,'B']['verdict']=='silent' for t in overlap))
  passed[reviewer,page]=ok or override
  scores.append(dict(reviewer=reviewer,page=page,verdicts=len(vals),score=10-len(misses),total=10,
   score_A='' if practice else 10-len(wrong['A']),score_B='' if practice else 10-len(wrong['B']),
   faults_detected=2-len(fatal) if practice else '',status='pass' if ok else 'replace',referee_override=int(override),sha256=digest(path)))
  for c in choices:
   for t in wrong[c]:
    details.append(dict(reviewer=reviewer,page=page,candidate=c,token=t,gold=a[t]['gold'],**{k:v for k,v in vals[t,c].items() if k not in ['candidate','token']}))
   if not practice:
    clean={k['id']:vals[t,c] for t,k in a.items() if not k['gold']}
    byfile[reviewer,page,c]=clean
    counts.append(dict(reviewer=reviewer,page=page,candidate=c,eligible=int(ok or override),**about(list(clean.values()))))
  print(reviewer,page,'passed' if ok else 'referee override' if override else 'REPLACE',10-len(misses))
for name,rows in [('scores',scores),('counts_by_submission',counts)]:
 if rows:write(out/(name+'.csv'),list(rows[0]),rows)
(priv/'misses.json').write_text(json.dumps(details,indent=2,ensure_ascii=False))
if not args.retain:quit()
pairs=[q.split('+') for q in args.retain.split(',')]
assert len(pairs)==3 and all(len(set(pair))==len(pair)==2 for pair in pairs)
retained=[];totals=[];exchange=[];diff=[];author_ids={i for i,r in docs.items() if r['voice'] in auth}
for page,pair in zip(partnames,pairs):
 for reviewer in pair:
  assert passed[reviewer,page]
  for test in ['check1','check2']:
   if test=='check1' or page!='part1':
    assert passed.get((reviewer,test)),(reviewer,test)
 for i in byfile[pair[0],page,'A']:
  for c in ['A','B']:
   data=dict(id=i,candidate=c,part=page,voice=docs[i]['voice'],text=docs[i]['text'])
   for j,reviewer in enumerate(pair,1):
    r=byfile[reviewer,page,c][i]
    data[f'reviewer{j}']=reviewer
    for col in ['verdict','inherited','reason']:data[col+str(j)]=r[col]
   retained.append(data)
   if data['verdict1']!=data['verdict2']:
    diff.append(data)
    if {data['verdict1'],data['verdict2']}&actions:exchange.append(data)
assert len(retained)==2*len(author_ids) and {(r['id'],r['candidate']) for r in retained}==set(itertools.product(author_ids,['A','B']))
for page in partnames+['all']:
 for cand in ('A','B','both'):
  block=[r for r in retained if (page=='all' or r['part']==page) and (cand=='both' or r['candidate']==cand)]
  differences=[r for r in block if r['verdict1']!=r['verdict2']]
  action_diff=[r for r in differences if {r['verdict1'],r['verdict2']}&actions]
  metrics=dict(page=page,candidate=cand,judged=len(block),same=len(block)-len(differences),different=len(differences),exchange=len(action_diff),unique_exchange_ids=len({r['id'] for r in action_diff}),inherited_disagreement=sum(r['inherited1']!=r['inherited2'] for r in block))
  for j in ('1','2'):
   jj=about([dict(verdict=r['verdict'+j],inherited=r['inherited'+j]) for r in block])
   metrics.update({k+j:v for k,v in jj.items()})
  totals.append(metrics)
  if page=='all':print(metrics)
for name,content in [('retained',retained),('disagreements',diff),('exchange',exchange)]:
 write(out/(name+'.csv'),list(retained[0]),content)
write(out/'counts.csv',list(totals[0]),totals)

for reviewer in sorted(set(itertools.chain(*pairs))):
 write(out/f'exchange_{reviewer}.csv',list(retained[0]),[r for r in exchange if reviewer in (r['reviewer1'],r['reviewer2'])])
