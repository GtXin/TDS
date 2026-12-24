"""Keeper-only audit. Does not list or access a submission, other studies or the seal."""
from __future__ import annotations
from copy import deepcopy
import re
from compose import config,cases,rule,basis
from deliver import root, public, tags
from papers import BASE,SIDES,PHASES,AUTHORS,load,sha,source,read_csv,label,check,form
from score import stage_result

def run():
    config_path=BASE/"inputs"/"schedule.json"
    check(load(root/"private-setup.json")["schedule_sha256"]==sha(config_path),"schedule changed")
    sched=load(config_path)
    check(sched==config(cases()),"inputs changed")
    rows,block,claims=source()
    expected=[r for r in rows if r["voice"] in AUTHORS]
    manifest=load(root/"paper-hashes.json")
    seen=set()
    for side in SIDES:
        next_source=0
        for task in tags:
            paper=root/side/task/"paper"
            actual={f.name:sha(f) for f in paper.iterdir()}
            check(actual==manifest[side][task],"private content changed")
            target=public/side/task/"paper"
            if target.is_dir():
                check({f.name:sha(f) for f in target.iterdir()}==actual,"changed copy")
            check((paper/"basis.md").read_text()==basis(),"shared ground")
            check((paper/"claims.md").read_text()==claims,"registered claims")
            keys=read_csv(paper.parent/"private.csv")[1]
            entries=read_csv(paper/"text.csv")[1]
            blankfields,blanks=read_csv(paper/"verdicts.csv")
            tokens=[k["token"] for k in keys]
            check(len(set(tokens))==len(tokens) and not seen.intersection(tokens),"duplicate alias")
            seen.update(tokens)
            check(tokens==[e["token"] for e in entries]==[b["token"] for b in blanks],"wrong order")
            pages=(paper/"pages.md").read_text()
            check(re.findall(r"^([A-F0-9]{12})　",pages,re.M)==tokens,"mixed order")
            check(all(e["text"] in pages for e in entries),"unseen target")
            main=task in PHASES
            columns=("A","B") if main else ("V",)
            check(blankfields==form(columns),"template")
            valid=deepcopy(keys)
            result,reals=stage_result(keys,valid,columns)
            check(result["passed"],"positive gate")
            if main:
                check(all((paper/(name+".md")).read_text()==rule(name) for name in columns),"wrong main rule")
                controls={c["text"]:c for c in sched["controls"][task]}
                check(len(reals)==635 and len(keys)==645,"source count")
                control_rows=[]
                for i,(k,e) in enumerate(zip(keys,entries)):
                    if k["source"]:
                        r=expected[next_source]
                        next_source+=1
                        check(r["id"]==k["source"] and all(r[t]==e[t] for t in ("voice","claims","text")),"source changed")
                    else:
                        c=controls.pop(e["text"])
                        check(keys[i-1]["source"]==c["after"] and all(c[t]==k[t] for t in columns),"control moved")
                        control_rows.append(i)
                check(len(control_rows)==10 and not controls,"missing control")
                for n,i in enumerate(control_rows[:2]):
                    valid[i]["A"]=valid[i]["B"]="silent"
                    check(stage_result(keys,valid,columns)[0]["passed"]==(n==0),"row gate")
            else:
                variant=sched["calibrations"][side][task.split("-")[0]][0]
                check((paper/"rule.md").read_text()==variant["anonymous_rule"],"wrong single rule")
                for i,(key,e,item) in enumerate(zip(keys,entries,variant["items"])):
                    check(key["source"]==item["source"] and key["V"]==item["V"],"missing probe")
                    check(e["text"]==item.get("text",block[item["source"]]["text"]),"calibration text")
                    if key["V"] in ("silent","swallowed"):
                        bad=deepcopy(valid)
                        bad[i]["V"]="fits"
                        check(not stage_result(keys,bad,columns)[0]["passed"],"missing negative gate")
        check(next_source==1270,"coverage")
        # Restore every row of both main parts, with non-target voices, without using the renderer.
        full=[]
        for phase in PHASES:
            inserted={c["after"]:c["text"] for c in sched["controls"][phase]}
            full.extend((c["after"],c["text"]) for c in sched["controls"][phase])
        inserts=dict(full)
        book=[]
        for row in rows:
            book.append(row)
            if row["id"] in inserts:
                book.append({**row,"text":inserts[row["id"]]})
        payload=sum((read_csv(root/side/phase/"paper"/"text.csv")[1] for phase in PHASES),[])
        coverage=set()
        indices=[i for i,row in enumerate(book) if row["voice"] in AUTHORS]
        for i,e in zip(indices,payload):
            row=book[i]
            check(e["text"]==row["text"],"sequence")
            for direction,name in ((1,"after"),(-1,"before")):
                order=range(i+1,len(book)) if direction==1 else range(i-1,-1,-1)
                take=[]
                count=0
                for p in order:
                    if book[p]["lesson"]!=row["lesson"]:
                        break
                    take.append(label(book[p]))
                    if book[p]["voice"] in AUTHORS:
                        count+=1
                    else:
                        coverage.add(book[p]["id"])
                    if count==2:
                        break
                check(" ".join(take[::direction])==e[name],"neighbour changed")
        check(len(coverage)==644,"non-target voice missing")
    check(len(seen)==2620,"unique aliases")
    print("Verified 8 restricted packets and all released copies. Exact source recovery, coverage, anonymity, form and grade gates passed.")
if __name__=="__main__":
    run()
