"""Deliver only the specified module after approval by the coordinator."""
import argparse
from shutil import copytree
from compose import basis, rule
from papers import BASE,SRC,SIDES,PHASES,RAW_ID,read_csv,check,sha,put,form,dump,load,PROCEDURE

root=BASE/"release"
public=SRC/"trials"/"text"
tags=("first-page1","first","second-page1","second")

def package(side,stage):
    two=stage in PHASES
    d=root/side/stage/"paper"
    put(d/"basis.md",basis())
    if two:
        for name in ("A","B"):
            put(d/(name+".md"),rule(name))
    which="逐案使用 A.md、B.md，分别作答。" if two else "只按 rule.md 中的规则 V 作答。"
    put(d/"read.md",PROCEDURE.replace("按给定审查顺序逐条填写 verdicts.csv，保持表头及 token 不变。","先读 basis.md 的范围、上游约定、题面和判词顺序，再读 claims.md。"+which+"依 verdicts.csv 的表头和代号逐条填写，另存到本 paper 目录的上一级，文件名 answers.csv。卷内文件保持原样。"))
    fields,vs=read_csv(d/"verdicts.csv")
    refs=read_csv(d/"text.csv")[1]
    check(len(vs)==(645 if two else 10) and fields==form(("A","B") if two else ("V",)),"format")
    check([r['token'] for r in vs]==[r['token'] for r in refs],"token order")
    check(all(not v for row in vs for k,v in row.items() if k!='token'),"nonempty template")
    names={"basis.md","read.md","text.csv","pages.md","claims.md","verdicts.csv"}|({"A.md","B.md"} if two else {"rule.md"})
    check({f.name for f in d.iterdir()}==names,"unexpected material")
    for p in d.iterdir():
        data=p.read_text()
        check(not RAW_ID.search(data) and not any(k in data for k in ("甲案","乙案","private.csv","keeper-","schedule.json","校准","Checking the Reviewers")),"nonanonymous content")
    return {f.name:sha(f) for f in d.iterdir()}

def stageall():
    path=root/"paper-hashes.json"
    check(not path.exists(),"already staged")
    values={side:{tag:package(side,tag) for tag in tags} for side in SIDES}
    dump(path,values)

def deploy(stage):
    manifest=load(root/"paper-hashes.json")
    for side in SIDES:
        d=root/side/stage/"paper"
        out=public/side/stage/"paper"
        check({p.name:sha(p) for p in d.iterdir()}==manifest[side][stage],"packet modified")
        check(not out.exists(),"already delivered")
    for side in SIDES:
        d=root/side/stage/"paper"
        out=public/side/stage/"paper"
        copytree(d,out)
        check({p.name:sha(p) for p in out.iterdir()}==manifest[side][stage],"copy error")
    print(stage, "delivered to both sides")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("mode",choices=(*tags,"stage"))
    task=parser.parse_args().mode
    stageall() if task=="stage" else deploy(task)
