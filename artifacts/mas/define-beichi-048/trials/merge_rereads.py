"""Retain both sides of every second judgment, leave the text decisions unsigned."""
from pathlib import Path
import csv
from collections import Counter
p=Path(__file__).parent
def read(path):
    return list(csv.DictReader((p/path).open()))
rechecks={}
for r in ('text1','text2','text3'):
    expected={(row['id'],row['candidate']) for row in read(r+'/../scoring/exchange_'+r+'.csv')}
    rows=read(r+'/reread.csv')
    assert len(rows)==len(expected)
    for item in rows:
        assert item['reason'] and item['verdict'] in ('conflicts','silent','swallowed','follows','fits','outside')
        k=item['id'],item['candidate']
        expected.remove(k)
        rechecks[r,*k]=item
    assert not expected
out=[]
total=Counter()
for row in read('scoring/retained.csv'):
    first=row['verdict1']!=row['verdict2']
    k=row['id'],row['candidate']
    action=False
    for j in '12':
        replacement=rechecks.pop((row['reviewer'+j],*k),None)
        if replacement:action=True
        for field in ('verdict','inherited','reason'):
            row['after_'+field+j]=replacement[field] if replacement else row[field+j]
    v=[row['after_verdict'+j] for j in '12']
    assert action==bool(first and {'conflicts','silent','swallowed'}&{row['verdict1'],row['verdict2']})
    total['reread']+=action
    total['settled_difference']+=action and v[0]==v[1]
    total['remaining_difference']+=action and v[0]!=v[1]
    total['both_agree']+=v[0]==v[1]
    total['still_needs_decision']+=bool({'conflicts','silent','swallowed'}&set(v))
    if action or {'conflicts','silent','swallowed'}&set(v):
        out.append(row)
assert not rechecks
print(total)
with (p/'scoring/after.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n')
    w.writeheader()
    w.writerows(out)
for c in 'AB':
    print(c,Counter((r['after_verdict1'],r['after_verdict2']) for r in out if r['candidate']==c))
