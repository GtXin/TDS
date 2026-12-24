"""Check whether nine returns to a fixed price band imply three qualifying consecutive triples."""
from itertools import product
import json
from pathlib import Path
from paths import random_paths

def segments(p):
    return [[a,b,min(a,b),max(a,b)] for a,b in zip(p,p[1:])]


def core(triple):
    lo = max(x[2] for x in triple)
    hi = min(x[3] for x in triple)
    return [lo,hi] if lo<=hi else None


def probe(x):
    c = core(x[:3])
    if not c or any(h<c[0] or l>c[1] for a,b,l,h in x[3:]):
        return None
    return [core(x[i:i+3]) for i in range(0,9,3)]


def all_zigzags(grid, n, p=()):
    if len(p)==n:
        yield p
        return
    for v in grid:
        if p and (p[-1]==v or (len(p)>1 and (v-p[-1])*(p[-1]-p[-2])>=0)):
            continue
        yield from all_zigzags(grid,n,p+(v,))


def stats(paths):
    total = qualifying = failures = 0
    slots = [0,0,0]
    first = None
    for x in paths:
        total += 1
        cores = probe(x)
        if not cores:
            continue
        qualifying += 1
        if None in cores:
            failures += 1
            if not first:
                first = [x,cores]
            for i,c in enumerate(cores):
                slots[i] += c is None
    return dict(paths=total,all_six_touch=qualifying,failed_partition=failures,
                missing_core_by_group=slots,first_failure=first)


if __name__=='__main__':
    p = [10,20,8,21,18,22,16,19,11,14]
    blocks = probe(segments(p))
    assert blocks == [[10,20],[18,21],None]
    out = dict(example=p,cores=blocks,universe='9 pieces with all 6 post-formation intervals intersecting the seed core. This is a geometry test only.',
               exhaustive={n:stats(segments(p) for p in all_zigzags(range(n),10)) for n in (3,4,5)},
               random_first_nine=stats(path[:9] for path in random_paths() if len(path)>=9))
    print([(k,v['paths'],v['all_six_touch'],v['failed_partition']) for k,v in out['exhaustive'].items()])
    print(out['random_first_nine'])
    Path(__file__).with_name('trials').joinpath('nine.json').write_text(json.dumps(out,indent=2)+'\n')
