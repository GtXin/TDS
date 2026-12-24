"""Measure the effect of a single alternative at a time on the eight output fields.
Both unmodified modes are cross-checked with the independent programs. Use final paths here.
"""
import csv
import json
from pathlib import Path
from compare import declarative, operational
from paths import random_paths

root = Path(__file__).resolve().parent
def variant(p, rule, change=''):
    r, n, rows = 0, len(p), []
    while r+2 < n:
        s = r
        while s+2 < n:
            u,v,w = p[s:s+3]
            d,g = max(u[2],v[2],w[2]),min(u[3],v[3],w[3])
            if change=='pair_bounds':
                d,g = max(u[2],w[2]),min(u[3],w[3])
            if change=='pair_screen':
                good = max(u[2],w[2])<=min(u[3],w[3])
            else:
                good = d<g if change=='positive_width' else d<=g
            if good and change=='delay_one' and s==r and s+3<n:
                x = p[s+3]
                if max(v[2],w[2],x[2])<=min(v[3],w[3],x[3]):
                    good=False
            if good: break
            if change=='stop_on_first_miss': return rows
            s+=1
        else: break
        t=s+2
        e=q=None
        def trial(i):
            a,b,_,_=p[i]
            return (a<b and b>g) or (a>b and b<d)
        for j in range(t+(2 if change=='no_dual_third' else 1),n):
            a,b,lo,hi = p[j]
            if change=='return_chord':
                lo,hi=sorted([a,b])
            above,below=lo>g,hi<d
            if change=='border_exits':
                above,below=lo>=g,hi<=d
            if (change=='no_upper' and above) or (change=='no_lower' and below):continue
            if not (above or below):continue
            if rule=='A' and change!='ignore_direction':
                x,y=p[j-1][0:2]
                if not ((above and y>x) or (below and y<x)):continue
                if change not in ('implied_price','border_exits') and not trial(j-1): continue
            if rule=='B' and change=='require_direction' and not trial(j-1):continue
            e,q=j-1,j
            break
        last=(n if q is None else q)-1
        if rule=='A':
            m=max(t, last-int(q is not None or trial(last)))
            if change=='admit_attempt':m=last
        else:
            m=last
            if change=='parity':m-=((last-s)%2)
            elif change!='no_pair':
                if (p[s][0]<p[s][1])!=(p[m][0]<p[m][1]):m-=1
        members=p[s:m+1:(1 if change=='all_outer' else 2)]
        dd,gg=min(z[2] for z in members),max(z[3] for z in members)
        if change=='initial_outer': dd,gg=min(u[2],w[2]),max(u[3],w[3])
        if change=='shrink_after_formation':
            d,g=max(z[2] for z in p[s:m+1]),min(z[3] for z in p[s:m+1])
        rows.append(dict(s=s,d=d,g=g,m=m,q=q,e=e,dd=dd,gg=gg))
        if q is None:break
        r={'from_q':q,'after_q':q+1,'no_connector':m+1}.get(change,m+2)
    return rows

def run():
    cases={r['id']:json.loads(r['path']) for r in csv.DictReader((root/'cases.csv').open())}
    groups={'cases':cases.items(), 'real':json.loads((root/'inputs/real.json').read_text()).items(),
            'random':enumerate(random_paths())}
    common='pair_screen pair_bounds positive_width delay_one stop_on_first_miss no_dual_third return_chord border_exits no_upper no_lower all_outer initial_outer shrink_after_formation from_q after_q no_connector'.split()
    options={'A':common+['implied_price','ignore_direction','admit_attempt'],
             'B':common+['parity','require_direction','no_pair']}
    report={}
    for group,samples in groups.items():
        table={rule:{k:dict(changed=0,first=None) for k in keys} for rule,keys in options.items()}
        for key,p in samples:
            for rule in 'AB':
                initial=variant(p,rule)
                assert initial==declarative(p,rule)==operational(p,rule),(key,rule,initial)
                for name,stats in table[rule].items():
                    if variant(p,rule,name)!=initial:
                        stats['changed']+=1
                        if stats['first'] is None:stats['first']=key
        for rule,k in [('A','implied_price'),('B','parity'),('A','pair_screen'),('B','pair_screen')]:
            assert not table[rule][k]['changed']
        report[group]=table
        print(group,{k:v['changed'] for k,v in table['B'].items()},flush=True)
    (root/'trials/data/clauses.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':run()
