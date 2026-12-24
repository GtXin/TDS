"""Reconcile all public counts with the two retained open readings and the blind small packet."""
import csv
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parent.parent
def rows(f):
    return list(csv.DictReader((root/(f+'.csv')).open()))
assert len(rows('sentences'))==2944
byid={r['id']:r for r in rows('corrected') if r['voice'] in ('body','reply')}
assert len(byid)==1916
cards=rows('cards')
assert len(cards)==929
assert sum(bool(r['role1'])!=bool(r['role2']) for r in cards)==68
assert all(r['text']==byid[r['id']]['text'] for r in cards)
idx=rows('case-index')
assert sum(bool(r['case']) for r in idx)==508
assert sum(r['case'].startswith('原句') for r in idx)==458
tab=rows('trials/scoring/retained')
assert len(tab)==3832
assert {(r['id'],r['candidate']) for r in tab}=={(k,c) for k in byid for c in 'AB'}
assert sum(r['verdict1']!=r['verdict2'] for r in tab)==104
assert len(rows('trials/scoring/exchange'))==46
ret={(r['id'],r['candidate']):r for r in rows('trials/scoring/after')}
for c in 'AB':
    freq=Counter()
    for r in tab:
        if r['candidate']!=c:continue
        x=ret.get((r['id'],c))
        a,b=[x['after_verdict'+j] if x else r['verdict'+j] for j in '12']
        assert 'swallowed' not in (a,b)
        if a==b:freq[a]+=1
        elif 'silent' in (a,b):freq['split']+=1
        else:assert 'conflicts' not in (a,b)
    assert (freq['conflicts'],freq['silent'],freq['split'])==(15,36,11)
    print(c,freq)
for r in rows('trials/seal/scoring/counts'):
    assert [int(r[k]) for k in ['n','same','outside','fits','follows']]==[48,48,47,1,0]
print('Counts of original roles, cards, judgments and blind results checked.')
