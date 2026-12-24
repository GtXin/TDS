"""After both reviewer gates, export only genuine author rows of this rehearsal."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import score

here = Path(__file__).resolve().parent
folder = score.base / 'seal' / 'review'

def collect():
    marks = {}
    for side in ('left','right'):
        for phase in ('intro','midpoint','packet'):
            r = score.mark(side, phase, 'seal', 'A', folder)
            if not r.get('pass_page', r.get('all_complete_parts_passed', False)):
                raise ValueError(f'{side} {phase} did not pass')
            marks[side,phase] = r
    source = score.read(here / 'held.csv')
    packet = score.read(folder / 'packet.csv')
    key = score.index(here / 'seal-key.csv')
    if len(key) != 10 or [(x['id'],x['voice'],x['text']) for x in packet if x['id'] not in key] != [(x['id'],x['voice'],x['text']) for x in source]:
        raise ValueError('Genuine source transfer check failed')
    votes = [score.index(folder / (side+'.csv')) for side in ('left','right')]
    result = []
    for x in source:
        if x['voice'] not in ('body','reply'):
            continue
        k = x['id']
        assert x['lesson']=='47' and k not in key
        left, right = [d[k] for d in votes]
        result.append(dict(id=k,voice=x['voice'],text=x['text'],left=left['A'],right=right['A'],
                           inheritedL=left['groundA'],inheritedR=right['groundA'],
                           reasonL=left['reasonA'],reasonR=right['reasonA']))
    assert len(result)==81
    actions={'conflicts','silent','swallowed'}
    summary=dict(scope='WX049 rehearsal only, A',authors=len(result),
        pairs=dict(Counter(r['left']+' / '+r['right'] for r in result)),
        disagree=sum(r['left']!=r['right'] for r in result),
        actions=sum(bool({r['left'],r['right']} & actions) for r in result),
        inherited_any=sum('1' in (r['inheritedL'],r['inheritedR']) for r in result),
        calibration=[*marks.values()],
        inputs={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in
          [folder/(side+tail+'.csv') for side in ('left','right') for tail in ('-intro','-midpoint','')]})
    return result,summary

if __name__=='__main__':
    try:
        rows,summary=collect()
    except (OSError,ValueError,KeyError,AssertionError) as e:
        raise SystemExit('No export. '+str(e)) from None
    with (folder/'genuine.csv').open('w',encoding='utf-8',newline='') as f:
        out=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    assert score.read(folder/'genuine.csv')==rows
    (folder/'genuine-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print('Exported genuine.csv and genuine-summary.json in trials/seal/review.')
    print({k:summary[k] for k in ('authors','pairs','disagree','actions','inherited_any')})
