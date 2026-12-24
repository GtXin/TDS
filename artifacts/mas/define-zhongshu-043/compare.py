"""Run from this script's path, using the same inputs for both independently written modules."""
import csv
import json
import sys
from collections import Counter
from pathlib import Path
from paths import random_paths

base = Path(__file__).resolve().parent
out = base/'trials/data'
sys.path.insert(0, str(out))
from from_rule import scan as declarative
from from_test import scan as operational

def save(name, data):
    (out/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')


def matches(zs, options):
    if options is None: return None
    return any(len(alt)==len(zs) and all(all(actual[k]==v for k,v in exp.items())
               for actual,exp in zip(zs,alt)) for alt in options)


def answer(path, label, stats, previous=None):
    result = {}
    stats['observations'] += 1
    for choice in 'AB':
        rule = declarative(path,choice)
        test = operational(path,choice)
        if rule!=test:
            save('mismatch.json',dict(label=label,choice=choice,path=path,rule=rule,test=test))
            raise ValueError((label,choice,rule,test))
        for k,z in enumerate(rule):
            assert set(z)=={'s','d','g','m','e','q','dd','gg'}
            s=z['s']
            assert 0<=s<=s+2<=z['m']<len(path)
            assert z['d']==max(v[2] for v in path[s:s+3])
            assert z['g']==min(v[3] for v in path[s:s+3])
            assert z['dd']<=z['d']<=z['g']<=z['gg']
            if z['q'] is None:
                assert z['e'] is None and k==len(rule)-1
            else:
                assert s+2<=z['e']<z['q']<len(path)
        if previous is not None:
            before=previous[choice]
            assert len(before)<=len(rule),(label,choice,before,rule)
            for old,new in zip(before,rule):
                assert all(old[k]==new[k] for k in ('s','d','g')),(label,choice,old,new)
                assert old['m']<=new['m'],(label,choice,old,new)
                assert old['q'] is None or old==new,(label,choice,old,new)
                stats[choice+'_fixed_core_compared']+=1
                stats[choice+'_closed_compared']+=old['q'] is not None
        result[choice]=rule
    return result


def by_prefix(path,label,stats):
    prev=None
    for n in range(len(path)+1):
        prev=answer(path[:n],(label,n),stats,prev)
    return prev


def summarize(zs):
    return dict(formed=len(zs),closed=sum(z['q'] is not None for z in zs),
                single=sum(z['d']==z['g'] for z in zs),early=sum(z['e']==z['s']+2 for z in zs),
                nine=sum(z['m']-z['s']+1>=9 for z in zs))


def run():
    report={}
    examples={}
    for group in ('cases','real','random','raw'):
        stats=Counter()
        report[group]=stats
        if group=='cases':
            cs=list(csv.DictReader((base/'cases.csv').open()))
            for row in cs:
                path=json.loads(row['path'])
                result=by_prefix(path,row['id'],stats)
                for k,zs in list(result.items()):
                    ok=matches(zs,json.loads(row['expected']))
                    result[k+'_pass']=ok
                    stats[k+('_pass' if ok else '_diagnostic' if ok is None else '_fail')]+=1
                examples[row['id']]=result
            save('cases.json',examples)
        if group=='real':
            data={}
            for mode,path in json.loads((base/'inputs/real.json').read_text()).items():
                result=by_prefix(path,mode,stats)
                data[mode]=dict(outputs=result,counts={k:summarize(zs) for k,zs in result.items()})
            save('real.json',data)
        if group=='random':
            samples={}
            for i,path in enumerate(random_paths()):
                result=by_prefix(path,i,stats)
                a,b=result['A'],result['B']
                for name,keys in [('any',list('sdgmeq')+['dd','gg']),('start_core','sdg'),('end','seq'),('outer',['s','dd','gg'])]:
                    va=[tuple(z[k] for k in keys) for z in a]
                    vb=[tuple(z[k] for k in keys) for z in b]
                    if va!=vb:
                        stats[name+'_different_'+('actual' if i%2 else 'simple')]+=1
                        if name not in samples or len(samples[name]['path'])>len(path):
                            samples[name]=dict(index=i,path=path,outputs=result)
                for k,zs in result.items():
                    stats.update({k+'_'+key:v for key,v in summarize(zs).items()})
            save('differences.json',samples)
        if group=='raw':
            changes=[]
            for mode,paths in json.loads((base/'inputs/raw_prefixes.json').read_text()).items():
                prev=None
                old=[]
                for n,path in enumerate(paths,1):
                    if path[:len(old)]!=old:
                        changes.append(dict(mode=mode,bars=n,before=old,after=path,previous_centers=prev))
                        prev=None
                    prev=answer(path,(mode,n),stats,prev)
                    old=path
            save('inherited.json',changes)
        print(group,dict(stats),flush=True)
    save('summary.json',report)

if __name__=='__main__':run()
