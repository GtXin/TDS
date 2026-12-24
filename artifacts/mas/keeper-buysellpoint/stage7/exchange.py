"""Assemble independent reread packets using only the clean public text, gated submissions and their reasons."""
from __future__ import annotations
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import secrets
import re
from shutil import copyfile, copytree
from papers import ACTIONS, BASE, SIDES, RAW_ID, check, read_csv, index, source, label, neighbors, load, dump, put, table, write_csv, sha, alias
from deliver import root, public, tags
from score import assemble

CROSS=BASE/"exchange"
FIELDS=["token","candidate","verdict","inherited","issue","reason"]
READ = """# 逐条复判

只读本目录的 basis.md、claims.md、A.md、B.md 和 review.md。review.csv 是同一内容，供检索。每条只判所列的一案。多次出现的句子仍分别读。原判及匿名对方理由只作参考，不要求相互说服或达成一致。请在本次所附原句、邻文、题面、规则内重新核实每个依据，不能以其他材料或记忆补证。邻文只供参照，不给它们另作判词。

- 「复判」表示要重新对照判词或上游继承。判词或继承位不同，先分清是对哪一层、哪一部分、什么前提下的主张作答，再逐项复判。
- 「核同」表示旧判词和继承位都相同。仍要检查双方是否真的在谈同一个问题。不同分句、不同适用范围、不同条件不因判词相同而合并。不同数字举例若指向同一问题，不必人为分歧。

依 verdicts.csv 的表头，另存到上一层 answers.csv。保持顺序和代号。token、candidate 照录。verdict 按 basis.md 的顺序，填 swallowed、outside、conflicts、silent、follows、fits 之一。inherited 填 0 或 1，仅当单靠上游就已决定该判断才填 1。

issue 填 same、text、rule、ground、mixed 或 other。比较你本次的判断与对方先前理由，实质相同填 same。尚有不同或不确定之处，原句理解不同填 text，条款含义不同填 rule，上游定义或适用层次不同填 ground，兼有几处填 mixed，其他填 other。这只提示争点，最后由裁判处理。不要推测对方会不会改变判断。

reason 逐条说明本次判断的独立依据，兼答对方意见。同判而理由不同也要说明。涉及登记命题请列 P 号，分清命名与后果。如发现未登记的经验命题被条款写死，在理由中点明。只交 answers.csv，不动原卷或原答，不查其他卷或外部资料。
"""

# A contextual reference to a marginal exercise cannot be evidence about an author's wording.
# Preserve numerical examples and the proposed reading. Never modify a submitted or graded file.
REDACTIONS=[
    ("L20:74-1","left","A","结合下文等号例，",""),
    ("L20:74-1","right","AB","“不跌破”包括下文明确允许的等号。","“不跌破”按包括等号读。"),
    ("L53:56-1","left","A","依下文卖向等号例对称读“不跌破”。","对称地把“不跌破”读作包含等号。"),
    ("L53:56-2","right","AB","原句与下文准许","按原句准许读"),
    ("L53:56-2","left","B","原文明确允许等号","按原句允许等号读"),
]
def cleaned(k,s,c,reason):
    for key,side,cases,a,b in REDACTIONS:
        if (k,s)==(key,side) and c in cases:
            check(reason.count(a)==1, "context phrase has changed")
            reason=reason.replace(a,b)
    return reason

def process(out):
    src,book,claims=source()
    locations={r["id"]:i for i,r in enumerate(src)}
    bounds=neighbors(src)
    ledger=load(BASE/"inputs"/"accepted.json")
    both={s:assemble(s,ledger[s]) for s in SIDES}
    recorded={s:index(read_csv(BASE/"compared"/(s+".csv"))[1],"id") for s in SIDES}
    check(both==recorded,"initial readings changed")
    for s in SIDES:
        for stage in tags:
            check(sha(public/s/stage/"answers.csv")==ledger[s][stage],"original answer changed")
    names=load(BASE/"inputs"/"schedule.json")
    prohibited=[c["text"] for batch in names["controls"].values() for c in batch]
    prohibited.extend(item["text"] for group in names["calibrations"]["left"].values() for a in group for item in a["items"] if "text" in item)
    tokens={r["token"] for side in SIDES for stage in tags for r in read_csv(root/side/stage/"private.csv")[1]}
    left,right=both.values()
    inspect=[]
    only_count=[]
    status=Counter()
    for k in left:
        for c in ("A","B"):
            x,y=left[k],right[k]
            vd=x[c]!=y[c]
            iv=x[c+"_inherited"]!=y[c+"_inherited"]
            has=bool({x[c],y[c]}&ACTIONS)
            if has:
                mode="复判" if vd or iv else "核同"
                inspect.append((k,c,mode))
                status[mode]+=1
            elif vd or iv:
                only_count.append({"id":k,"candidate":c,"left":x[c],"right":y[c],
                    "left_inherited":x[c+"_inherited"],"right_inherited":y[c+"_inherited"]})
                status["两边无需动作的差异"]+=1
                status["其中继承位不一"]+=int(iv)
            status["判词差异"]+=int(vd)
            status["继承差异"]+=int(iv)
    status["涉互读原句数"]=len({k for k,c,m in inspect})
    check(status["复判"]==44 and status["核同"]==32 and len(only_count)==97,"selection changed")
    check(len({(k,c) for k,c,m in inspect})==len(inspect),"duplicate reread")
    check({(r["id"],r["candidate"]) for r in read_csv(BASE/"compared"/"differences.csv")[1] if r["reread"]=="1"}=={(k,c) for k,c,m in inspect if m=="复判"},"missed mandatory reread")
    salt=secrets.token_hex(24)
    table(out/"count-only.csv",only_count)
    dump(out/"stats.json",dict(status))
    manifest={}
    for who,peer in (("left","right"),("right","left")):
        d=out/who/"paper"
        d.mkdir(parents=True)
        put(d/"read.md",READ)
        for f in ("basis.md","claims.md","A.md","B.md"):
            copyfile(root/who/"second"/"paper"/f,d/f)
        pages=[]
        payload=[]
        private=[]
        for n,(k,c,mode) in enumerate(inspect,1):
            token=alias(salt,who,"reread",n)
            check(token not in tokens,"alias reused")
            tokens.add(token)
            p=locations[k]
            a,b=bounds[p]
            # Extend within the same lesson where a previously cited antecedent is farther away.
            if k in ("L61:56-2","L61:56-5","L61:58-1"):
                a=min(a,locations["L61:40-5"])
            if k=="L21:34-1":
                b=max(b,locations["L21:36-3"])
            if k=="L101:40-2":
                a=min(a,locations["L101:28-1"])
            check(all(src[q]["lesson"]==book[k]["lesson"] for q in range(a,b+1)),"context mixes lessons")
            before=" ".join(label(s) for s in src[a:p])
            after=" ".join(label(s) for s in src[p+1:b+1])
            focus=label(book[k])
            row=dict(token=token,candidate=c,mode=mode,claims=book[k]["claims"],before=before,target=focus,after=after)
            private.append(dict(token=token,id=k,candidate=c,mode=mode))
            pages.append(f"## {n}　{token}　{c}　{mode}\n")
            pages.extend([before,"",f"**本句**　{book[k]['claims']}　{focus}","",after,""])
            for side,tag,caption in ((who,"own","本人原判"),(peer,"other","对方原判")):
                ans=both[side][k]
                v=ans[c]
                inherit=ans[c+"_inherited"]
                rationale=cleaned(k,side,c,ans[c+"_reason"])
                check(rationale.strip(),"missing rationale")
                row.update({tag:v,tag+"_inherited":inherit,tag+"_reason":rationale})
                pages.extend([f"**{caption}**　{v}　继承 {inherit}　{rationale}",""])
            payload.append(row)
        table(out/who/"private.csv",private)
        table(d/"review.csv",payload)
        put(d/"review.md","\n".join(pages))
        write_csv(d/"verdicts.csv",FIELDS,[dict(token=r["token"],candidate=r["candidate"]) for r in payload])
        for f in d.iterdir():
            data=f.read_text()
            check(not RAW_ID.search(data),"source ID")
            check(not any(z in data for z in prohibited),"non-source exercise")
            check(not any(s in data for s in ("下文等号例","下文准许","下文明确允许","下文卖向等号例","keeper-","private.csv","校准","控制题")),"invalid context")
        manifest[who]={p.name:sha(p) for p in d.iterdir()}
    dump(out/"hashes.json",manifest)
    dump(out/"salt.json",{"salt":salt})
    print(dict(status))

def verify(out=CROSS,copy=False):
    manifest=load(out/"hashes.json")
    papers=[]
    for side in SIDES:
        d=(public/side/"reread" if copy else out/side)/"paper"
        check({f.name:sha(f) for f in d.iterdir()}==manifest[side],"packet changed")
        items=read_csv(d/"review.csv")[1]
        keys=read_csv(out/side/"private.csv")[1]
        header,template=read_csv(d/"verdicts.csv")
        check(header==FIELDS,"wrong template")
        check(len(items)==len(template)==len(keys)==76 and len(index(items,"token"))==76,"incomplete")
        check(all(not r[f] for r in template for f in FIELDS[2:]),"pre-filled")
        for q,t,k in zip(items,template,keys):
            check(q["token"]==t["token"]==k["token"] and q["candidate"]==t["candidate"]==k["candidate"],"bad token")
        papers.append(items)
    for a,b in zip(*papers):
        for field in ("target","before","after","candidate","mode","claims"):
            check(a[field]==b[field],"cross mismatch")
        for suffix in ("","_reason","_inherited"):
            check(a["own"+suffix]==b["other"+suffix] and b["own"+suffix]==a["other"+suffix],"mismatched reason")
    print("Matched both sides, no missing issues, preserved submitted originals.")

if __name__=="__main__":
    check(not CROSS.exists(),"private exchange already staged")
    check(not any((public/s/"reread"/"paper").exists() for s in SIDES),"already published")
    with TemporaryDirectory(dir=BASE) as t:
        out=Path(t)/"exchange"
        out.mkdir()
        process(out)
        verify(out)
        out.rename(CROSS)
    for s in SIDES:
        copytree(CROSS/s/"paper",public/s/"reread"/"paper")
    verify(copy=True)
