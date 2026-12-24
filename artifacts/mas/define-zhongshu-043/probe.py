"""Direct WX022 replay and three- versus two-interval sensitivity, independent of proposed rules."""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from collections import Counter
from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
from paths import random_paths

HERE = Path(__file__).resolve().parent
def baseline(path):
    # This adapter uses synthetic timestamps. Only geometry, indices and prices are tested.
    t = datetime(2026, 1, 1, tzinfo=timezone.utc)
    times = [t + timedelta(minutes=i) for i in range(len(path)+1)]
    pieces = tuple(Segment(i, 'input', i, i+1, i, i+1, times[i], times[i+1],
                           a,b,l,h,1 if b>a else -1,times[i+1])
                   for i,(a,b,l,h) in enumerate(path))
    return [(z.start,z.low,z.high,z.terminal,z.confirmation) for z in scan_zhongshus(pieces).centers]


def windows(path):
    for i,(a,b,c) in enumerate(zip(path,path[1:],path[2:])):
        d, g = max(a[2],c[2]), min(a[3],c[3])
        lo, hi = max(d,b[2]), min(g,b[3])
        assert (lo<=hi)==(d<=g)
        if lo>hi: continue
        yield i, (lo,hi), (d,g)


def analyze(paths):
    counts = Counter()
    examples = []
    for key,path in paths:
        counts['paths'] += 1
        counts['segments'] += len(path)
        counts['interior'] += sum(sorted(x[:2])!=x[2:] for x in path)
        counts['triples'] += max(0, len(path)-2)
        changed = []
        for i,core,pair in windows(path):
            counts['overlapping'] += 1
            if core != pair:
                counts['different_bounds'] += 1
                changed.append(i)
                if len(examples)<4: examples.append([key,i,path[i:i+3],core,pair])
        counts['paths_different'] += bool(changed)
    return {'counts':counts,'examples':examples}

if __name__=='__main__':
    real = json.loads((HERE/'inputs/real.json').read_text())
    result = {'real':{key:{**analyze([(key,path)]),'WX022':baseline(path)} for key,path in real.items()}}
    for j in (0,1):
        result[f'random_{j}']=analyze((i,p) for i,p in enumerate(random_paths()) if i%2==j)
    (HERE/'trials/probe.json').write_text(json.dumps(result,indent=2)+'\n')
    for k,v in result['real'].items():print(k,v['counts'],v['examples'][:1],v['WX022'][:2])
    print(result['random_0']['counts'],result['random_1']['counts'])
