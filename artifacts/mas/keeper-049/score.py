"""Aggregate-only checker. Run from TDS. Keys and detailed failures stay here."""
import argparse,csv,hashlib,json
from pathlib import Path
from collections import Counter
here=Path(__file__).resolve().parent
base=here.parent/'define-zoushi-049/trials'
votes={'follows','conflicts','outside','silent','swallowed','fits'}
def read(path):
 with path.open(encoding='utf-8-sig',newline='') as f:
  return list(csv.DictReader(f))
def index(path):
 rows=read(path)
 d={r['id']:r for r in rows}
 if len(rows)!=len(d):raise ValueError('repeated IDs')
 return d
def mark(side,phase,scope='open',candidates='AB',directory=None):
 src=base/('review' if scope=='open' else 'seal') if directory is None else directory
 res={'role':side,'phase':phase,'scope':scope}
 if phase in ('intro','midpoint'):
  key=index(here/f'{scope}-{phase}-key.csv')
  given=index(src/f'{side}-{phase}.csv')
  if key.keys()!=given.keys():raise ValueError('incomplete page')
  for r in given.values():
   if r['verdict'] not in votes or not r['reason'].strip():raise ValueError('page vote or reason missing')
  faults={k for k,r in key.items() if r['verdict'] in {'silent','swallowed'}}
  assert len(faults)==2
  missed=[i for i,r in key.items() if r['verdict']!=given[i]['verdict']]
  res.update(pass_page=not bool(faults.intersection(missed)),matches=10-len(missed),required_found=2-len(faults.intersection(missed)))
 else:
  key=index(here/f'{scope}-key.csv')
  record=json.loads((here/'packets.json').read_text())[scope]
  packet=src/'packet.csv'
  if hashlib.sha256(packet.read_bytes()).hexdigest()!=record['sha256']:raise ValueError('packet digest mismatch')
  rows=read(packet)
  if phase=='half':rows=rows[:record['half']]
  real={r['id'] for r in rows if r['voice'] in {'body','reply'}}
  full=index(src/f'{side}.csv')
  if not real.issubset(full) or (phase!='half' and real!=full.keys()):
   raise ValueError(f'author IDs incomplete or unexpected, expected {len(real)}, supplied {len(full)}')
  for k in real:
   for c in candidates:
    row=full[k]
    if row[c] not in votes or row['ground'+c] not in {'0','1'}:raise ValueError('invalid candidate verdict or ground marker')
    if row[c] in {'silent','swallowed','conflicts'} and not row['reason'+c].strip():raise ValueError('reason missing on actionable verdict')
  missed=[k for k,row in key.items() if k in real and any(row[c]!=full[k][c] for c in candidates)]
  sizes=Counter(r['part'] for k,r in key.items() if k in real)
  misses=Counter(key[k]['part']for k in missed)
  res.update(authors=len(real),controls=sum(sizes.values()),real_authors=len(real)-sum(sizes.values()),parts={p:{'matches':n-misses[p],'total':n,'passed':misses[p]<=1 if n==10 else None}for p,n in sorted(sizes.items())},all_complete_parts_passed=all(misses[p]<=1 for p,n in sizes.items()if n==10))
 if directory is None:
  details={'summary':res,'missed_ids':missed}
  (here/f'{scope}-{side}-{phase}-private.json').write_text(json.dumps(details,indent=2)+'\n')
 return res
def run():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('side',choices=('left','right'))
 ap.add_argument('phase',choices=('intro','midpoint','half','packet','all'))
 ap.add_argument('--scope',choices=('open','seal'),default='open')
 ap.add_argument('--candidates',choices=('AB','A','B'),default='AB')
 args=ap.parse_args()
 for phase in (('intro','midpoint','packet') if args.phase=='all' else (args.phase,)):
  try:print(json.dumps(mark(args.side,phase,args.scope,args.candidates),ensure_ascii=False))
  except (OSError,ValueError,KeyError) as e:raise SystemExit('Review file check: '+str(e)) from None
if __name__=='__main__':run()
