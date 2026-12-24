"""Read completed independent reviews. Keep raw mappings and sealed verdicts private."""
import csv, json, sys
from pathlib import Path
from collections import Counter

K=Path(__file__).resolve().parent
R=K.with_name('define-zhongshu-043')
seal='--seal' in sys.argv
T=R/'trials'
reviewers=[(T/'seal' if seal else T)/f'text{i}' for i in (1,2)]
prefix='seal.' if seal else ''
P=K/'rehearsal' if seal else T/'packets'
O=K/'rehearsal-scores' if seal else T/'review'
O.mkdir(exist_ok=True)
verdicts='swallowed outside conflicts silent follows fits'.split()
action={'swallowed','conflicts','silent'}
candidates=['B'] if seal else ['A','B']

def read(f,field='token'):
    with f.open(encoding='utf-8-sig',newline='') as stream:
        rows=list(csv.DictReader(stream))
    assert not any(None in x or None in x.values() for x in rows), f
    table={r[field]:r for r in rows}
    assert len(rows)==len(table), f
    return table

def write(f,rows,fields=None):
    with f.open('w',encoding='utf-8',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=fields or list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def hist(data):
    tally=Counter(data)
    return {v:tally[v] for v in verdicts}

source=read(K/'sealed.csv' if seal else R/'sentences.csv','id')
src_ids=list(source)
src_pos={r:i for i,r in enumerate(src_ids)}
record={}
seen=[]
summary={'stage':'B sealed rehearsal only' if seal else 'open first independent readings',
         'scope':'Counts exclude all checks and insertions. Disagreements compare verdicts. Inheritance is counted separately.',
         'reviewers':{},'comparison':{}}
for folder in reviewers:
    summary['reviewers'][folder.name]={'checks':{},'controls':{},'results':{}}

for part in [1,2]:
    ckey=read(K/f'{prefix}check{part}.key.csv')
    key=read(K/f'{prefix}part{part}.key.csv')
    packet=read(P/f'part{part}.csv')
    assert list(packet)==list(key)
    expected={t for t,k in key.items() if k['voice'] in ('body','reply')}
    controls={t:k['verdict'] for t,k in key.items() if k['verdict']}
    assert len(ckey)==10 and len(controls)==(5 if seal else 10)
    for t,k in key.items():
        if k['id']:
            seen.append(k['id'])
            r=source[k['id']]
            assert all(packet[t][x]==r[x] for x in ('voice','text'))
            if t in expected:record[t]=dict(r)
    for index,folder in enumerate(reviewers,1):
        status=summary['reviewers'][folder.name]
        page=read(folder/f'check{part}.csv')
        assert set(page)==set(ckey)
        assert all(r['verdict'] in verdicts and r['reason'].strip() for r in page.values())
        misses=[k for t,k in ckey.items() if k['verdict']!=page[t]['verdict']]
        status['checks'][f'check{part}']={'correct':len(page)-len(misses),'total':len(page),'both_faults_found':not any(k['verdict'] in action-{'conflicts'} for k in misses)}
        data=read(folder/f'part{part}.csv')
        assert set(data)==expected, (folder,len(data),len(expected))
        wrong=set()
        for c in candidates:
            misses={t for t,v in controls.items() if data[t][c]!=v}
            wrong.update(misses)
            status['controls'][f'part{part}_{c}']={'correct':len(controls)-len(misses),'total':len(controls)}
            for t,x in data.items():
                assert x[c] in verdicts and x[f'inherited_{c}'] in ('0','1') and x[f'reason_{c}'].strip(), (folder,t)
                if t in controls:continue
                row=record[t]
                for field in ('v','inherited','reason'):
                    row[f'{c}_{field}{index}']=x[c if field=='v' else field+'_'+c]
        status['controls'][f'part{part}_any_error_rows']=len(wrong)
assert seen==src_ids
assert len(record)==(46 if seal else 1225)
assert [r['id'] for r in record.values()]==[s for s in src_ids if source[s]['voice'] in ('body','reply')]
for index,folder in enumerate(reviewers,1):
    status=summary['reviewers'][folder.name]
    errors=[status['controls'][f'part{i}_any_error_rows'] for i in (1,2)]
    status['eligible']=all(x['both_faults_found'] for x in status['checks'].values()) and (sum(errors) if seal else max(errors))<=1
    for c in candidates:
        d=[(r[f'{c}_v{index}'],int(r[f'{c}_inherited{index}'])) for r in record.values()]
        status['results'][c]={'verdicts':hist(v for v,h in d),'inherited':hist(v for v,h in d if h),'inherited_total':sum(h for v,h in d),'actionable':sum(v in action for v,h in d)}
    print(folder.name,status['checks'],status['controls'],status['eligible'])

diff=[];reread=[];inherited=[];actions=[]
for t,row in record.items():
    for c in candidates:
        fields={f'{x}{i}':row[f'{c}_{x}{i}'] for i in (1,2) for x in ('v','reason','inherited')}
        votes=[fields[f'v{i}'] for i in (1,2)]
        flag=any(v in action for v in votes)
        item=dict(id=row['id'],candidate=c,voice=row['voice'],text=row['text'],**fields)
        if flag:actions.append(item)
        if any(fields[f'inherited{i}']=='1' for i in (1,2)):inherited.append(item)
        if votes[0]!=votes[1]:
            diff.append(dict(item,actionable=int(flag)))
            if flag:
                pos=src_pos[row['id']]
                def window(a,b):
                    return ' '.join(f"〔{source[k]['voice']}〕{source[k]['text']}" for k in src_ids[max(a,0):b] if source[k]['lesson']==row['lesson'])
                reread.append(dict(token=t,candidate=c,before=window(pos-3,pos),text=row['text'],after=window(pos+1,pos+4),**fields))
for c in candidates:
    votes=[(r[f'{c}_v1'],r[f'{c}_v2']) for r in record.values()]
    summary['comparison'][c]=dict(
        author_rows=len(votes),same=sum(a==b for a,b in votes),different=sum(a!=b for a,b in votes),
        actionable_both=sum(a in action and b in action for a,b in votes),
        actionable_only_one=sum((a in action)!=(b in action) for a,b in votes),
        actionable_union=sum(a in action or b in action for a,b in votes),
        actionable_differences=sum(a!=b and (a in action or b in action) for a,b in votes),
        inherited_disagreements=sum(r[f'{c}_inherited1']!=r[f'{c}_inherited2'] for r in record.values()),
        paired={a:hist(y for x,y in votes if x==a) for a in verdicts})
print('reread',len(reread),'unique tokens',len({r['token'] for r in reread}))
summary['different_verdict_pairs']=len(diff)
summary['reread_pairs']=len(reread)
summary['reread_unique_rows']=len({r['token'] for r in reread})
summary['control_pass_both']=all(r['eligible'] for r in summary['reviewers'].values())
write(O/'joined.csv',list(record.values()))
hdr='id candidate voice text v1 reason1 inherited1 v2 reason2 inherited2'.split()
write(O/'differences.csv',diff,hdr+['actionable'])
write(O/'actionable.csv',actions,hdr)
write(O/'inherited.csv',inherited,hdr)
write(O/'reread.csv',reread,'token candidate before text after v1 reason1 inherited1 v2 reason2 inherited2'.split())
(O/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
if '--reread' in sys.argv and reread:
    expected={(x['token'],x['candidate']) for x in reread}
    assert len(expected)==len(reread)
    def load_revised(folder):
        with (folder/'reread.csv').open(encoding='utf-8-sig',newline='') as f:
            rows=list(csv.DictReader(f))
        paired={(x['token'],x['candidate']):x for x in rows}
        assert len(rows)==len(paired) and set(paired)==expected
        assert all(x['verdict'] in verdicts and x['inherited'] in ('0','1') and x['reason'].strip() for x in rows)
        return paired
    replies=list(map(load_revised,reviewers))
    revised={t:r.copy() for t,r in record.items()}
    changes=[]
    for q in reread:
        t,c=q['token'],q['candidate']
        row=revised[t]
        change=dict(id=row['id'],candidate=c,text=row['text'])
        for i,recheck in enumerate(replies,1):
            answer=recheck[t,c]
            for name,alt in (('v','verdict'),('inherited','inherited'),('reason','reason')):
                fid=f'{c}_{name}{i}'
                change[f'prior_{name}{i}']=row[fid]
                change[f'new_{name}{i}']=row[fid]=answer[alt]
        change['agreed']=int(change['new_v1']==change['new_v2'])
        changes.append(change)
    assert len(changes)==len(expected)
    write(O/'rechecked.csv',changes)
    write(O/'joined_after.csv',list(revised.values()))
    def items():
        for r in revised.values():
            for c in candidates:
                fields={f'{x}{i}':r[f'{c}_{x}{i}'] for i in (1,2) for x in ('v','reason','inherited')}
                yield dict(id=r['id'],candidate=c,voice=r['voice'],text=r['text'],**fields)
    remaining=[x for x in items() if x['v1'] in action or x['v2'] in action]
    inh=[x for x in items() if '1' in (x['inherited1'],x['inherited2'])]
    write(O/'actionable_after.csv',remaining,hdr)
    write(O/'inherited_after.csv',inh,hdr)
    report={}
    for c in candidates:
        by_c=[x for x in items() if x['candidate']==c]
        changes_c=[x for x in changes if x['candidate']==c]
        double=[x for x in by_c if x['v1'] in action and x['v2'] in action]
        either=[x for x in remaining if x['candidate']==c]
        d=dict(rows=len(by_c),reread=len(changes_c),now_agree=sum(x['agreed'] for x in changes_c),
               same=sum(x['v1']==x['v2'] for x in by_c),different=sum(x['v1']!=x['v2'] for x in by_c),
               actionable_union=len(either),actionable_both=len(double),actionable_only_one=len(either)-len(double),
               actionable_differences=sum(x['v1']!=x['v2'] for x in either),
               inherited_disagreements=sum(x['inherited1']!=x['inherited2'] for x in by_c))
        for i in (1,2):
            d[f'text{i}']=dict(verdicts=hist(x[f'v{i}'] for x in by_c),
                              inherited=hist(x[f'v{i}'] for x in by_c if x[f'inherited{i}']=='1'))
        report[c]=d
    (O/'after.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('after reread',report)

# The run gets aggregate counts and ordinal judgments only. No sealed snippets,
# reviewer tokens, keys or context leave the private folder. Mark disputed IDs only.
if seal:
    out=T/'seal'/'review'
    out.mkdir(exist_ok=True)
    def publish(name,values):
        cleaned=[dict(ordinal=i,B_v1=r['B_v1'],B_inherited1=r['B_inherited1'],
                      B_v2=r['B_v2'],B_inherited2=r['B_inherited2'])
                 for i,r in enumerate(values,1)]
        write(out/name,cleaned)
    (out/'summary.json').write_bytes((O/'summary.json').read_bytes())
    publish('joined.csv',record.values())
    if '--reread' in sys.argv and reread:
        (out/'after.json').write_bytes((O/'after.json').read_bytes())
        publish('joined_after.csv',revised.values())
    disputed_ids={row['id'] for row in diff if row['actionable']}
    def publish_disputes(name, values):
        rows=[dict(id=r['id'],candidate='B',v1=r['B_v1'],v2=r['B_v2'],
                   inherited1=r['B_inherited1'],inherited2=r['B_inherited2'])
              for r in values if r['id'] in disputed_ids]
        write(out/name,rows,'id candidate v1 v2 inherited1 inherited2'.split())
    publish_disputes('disputes.csv',record.values())
    if '--reread' in sys.argv and reread:
        publish_disputes('disputes_after.csv',revised.values())
