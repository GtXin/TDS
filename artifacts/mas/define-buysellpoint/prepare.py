"""Combine both submitted readings before the first proposal. Never edits the original cards."""
import csv
import re
import sys
from collections import Counter,defaultdict
from pathlib import Path
from hashlib import sha256

D=Path(__file__).resolve().parent
R=D/"reading"

def read(p):
    with p.open(newline="") as fp:
        return list(csv.DictReader(fp))

def write(p,cols,rows):
    with p.open("w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(cols.split())
        w.writerows(rows)

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

def booklet(name):
    p=R/name/"cases.md"
    found={}
    for i,line in enumerate(p.read_text().splitlines(),1):
        m=re.match(r'^(?:##|###) ([A-Z][0-9]+)\s+(.+)',line)
        if m:
            case=m.group(1)
            assert case not in found
            found[case]=(f"{p.relative_to(D)}#L{i}",m.group(2).strip())
    return found

def synthesize():
    pool={q['id']:q for q in read(D/"public.csv")}
    a=[q for q in read(R/"joined.csv") if q['scope']=='card']
    b=read(R/"one"/"sorted.csv")
    c=read(D/"cases.csv")
    co={r['id']:r for r in read(R/"adjustments.csv")}
    questions=defaultdict(list)
    for ex in c:
        for id in re.findall(r'L\d+:\d+-\d+',ex["source"]):
            assert pool[id]['voice'] in ('reply','body')
            questions[id].append(ex["id"])
    pages={k:booklet(k) for k in ["one","two"]}
    assert [len(i) for i in pages.values()]==[41,33]
    rows=[]
    refs=[]
    for x,m in zip(a,b,strict=True):
        k=x['id']
        assert k==m['id'] and x['text']==pool[k]['text'] and x['voice']==pool[k]['voice']
        r=co.get(k,m)
        role,sense,says=r['role'],r['sense'],r['reason']
        assert sense and says and role in {"definition","example","claim","advice"}
        i,j=x['one_case'],x['two_case']
        assert i or j
        rows.append([k,x['voice'],role,sense,x['text'],says,i,j])
        if {"definition","example"} & {x['one_role'],x['two_role'],role}:
            trace=[k,role,sense]
            for z in ('one','two'):
                group=x[z+'_case']
                trace.extend([x[z+'_role'],group,*pages[z].get(group,('',''))])
                assert not group or group in pages[z]
            trace.append(" ".join(questions[k]))
            refs.append(trace)
    assert len(rows)==731 and len(refs)>=328 and len(c)==80
    assert set(co).issubset({r[0] for r in rows})
    write(D/"cards.csv","id voice role sense text says case_one case_two",rows)
    write(D/"case-trace.csv","id role sense role_one one ref_one title_one role_two two ref_two title_two direct_citation_in",refs)
    count=Counter(r[3] for r in rows)
    print("cards",len(rows),"senses",len(count),"primary",Counter(r[2] for r in rows))
    print("groups",len(pages['one']),len(pages['two']),"trace",len(refs),"executable",len(c),Counter(x['rank'] for x in c))
    print("questions mentioning an explicit author sentence",len({k for ids in questions.values() for k in ids}))
    # Only the question page goes to the new reader, after a separate no-look recall.
    reading=(R/"two"/"five.md").read_text().split("\n---\n")
    assert len(reading)==2
    (R/"five-questions.md").write_text(reading[0])
    (R/"five-key.md").write_text(reading[1].lstrip())

def freeze():
    todo=['frame.md','ground.md','protocol.md','public.csv','coverage.md','voices.md','attribution.md',
          'sentences.csv','charts.txt','sources.tsv','senses.md','cards.csv','case-trace.csv',
          'cases.csv','fixtures.py','decisions.md','claims.md','query.md','prepare.py',
          'inputs/real.json','inputs/anchors.json','inputs/synthetic-anchors.json',
          'inputs/randomized.py','inputs/randomized.json','inputs/randomized.jsonl.gz','trials/plan.md','candidates/proposal.md']
    todo += [str(p.relative_to(D)) for p in sorted(R.rglob('*')) if p.is_file() and p.suffix in (".md",".csv",".txt",".py")]
    fn=D/'before-proposals.sha256'
    data=''.join(f"{digest(D/n)}  {n}\n" for n in todo)
    if fn.exists():
        assert fn.read_text()==data,"pre-proposal materials changed"
    else:
        fn.write_text(data)
    print(fn.name,len(todo),digest(fn))

if __name__=='__main__':
    assert __debug__
    if not (D/'before-proposals.sha256').exists():
        synthesize()
    if '--freeze' in sys.argv:freeze()
