"""WX041 §005, single-rule rehearsal. Keeper only. One ten-item gate across both halves."""
from __future__ import annotations
import sys
import secrets
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
from shutil import copytree,copyfile
THIS=Path(__file__).resolve().parent
K=THIS.parent
sys.path.insert(0,str(K/"stage7"))
from compose import basis, variant, rule, tests
from papers import SRC, SIDES, RAW_ID, form, sha, put, dump, load, table, read_csv, write_csv, source, render, check, index, PROCEDURE
from score import stage_result, validate

PRIVATE=THIS/"release"
PUBLIC=SRC/"trials"/"seal"
FIRST="first-page1"
SECOND="second-page1"
PARTS=("first","second")
CAL=(FIRST,SECOND)
ALL=(FIRST,"first",SECOND,"second")
SHA="a3e6a45f8d8624d9d97045b5fabc88e831363d0ed8309f463d80d43fdc5a4ada"

def setup():
    check(sha(K/"sealed.csv")==SHA,"sealed input changed")
    check(not (THIS/"setup.json").exists(),"never reset aliases")
    dump(THIS/"setup.json",dict(salt=secrets.token_hex(24),seal_sha=SHA,rule_sha=sha(SRC/"candidates"/"A-rule.md")))

def salt():
    s=load(THIS/"setup.json")
    check(s["seal_sha"]==sha(K/"sealed.csv")==SHA,"sealed input changed")
    check(s["rule_sha"]==sha(SRC/"candidates"/"A-rule.md"),"rule changed")
    return s["salt"]

def common(d,single):
    put(d/"basis.md",basis())
    text=PROCEDURE.replace("按给定审查顺序逐条填写 verdicts.csv，保持表头及 token 不变。","先读 basis.md 的范围、上游约定、题面和判词顺序，再读 claims.md。只按本目录 rule.md 中的规则 V 作答。依 verdicts.csv 的表头和代号逐条填写，另存到本 paper 目录的上一级，文件名 answers.csv。卷内文件保持原样。")
    if not single:
        text=text.replace("只有带代号的正文和答复需要判断","只判断带代号的答复，答复含作者自述和日评")
        text+="\n图像如有附明，按 images.md 对照。图上若缺已确认次级部件、以何处为左端或独立上游事实，不能自行补出。先区分同名用法，分清操作、图上指认与结构条件。\n"
    put(d/"read.md",text)

def check_paper(d,single):
    files={"read.md","basis.md","rule.md","claims.md","text.csv","pages.md","verdicts.csv"}
    if not single:
        files|={"images.md","images"}
    check(files=={p.name for p in d.iterdir()},"unexpected file set")
    keys=read_csv(d.parent/"private.csv")[1]
    cells=read_csv(d/"text.csv")[1]
    h,v=read_csv(d/"verdicts.csv")
    check(h==form(("V",)),"single rule")
    check([r['token'] for r in keys]==[r['token'] for r in cells]==[r['token'] for r in v],"key mismatch")
    check(all(not r[k] for r in v for k in h[1:]),"nonempty response")
    for p in d.iterdir():
        if p.is_dir():
            continue
        text=p.read_text()
        check(not RAW_ID.search(text) and not any(tag in text for tag in ("甲案","乙案","keeper-","private.csv","校准","改句","Checking the Reviewers")),"de-anonymization")
    return {str(f.relative_to(d)):sha(f) for f in d.rglob("*") if f.is_file()}

def prompts(phase):
    # Fresh role, no sealed material. Use only source contexts in other lessons.
    item=tests(phase)
    if phase=="first":
        item[7]["text"]="譬如一个30分钟的第三类卖点，那次5分钟回抽的最高价，前后有两笔都到过，究竟是哪一笔，就应该取后一次到这个价的那一笔。"
        item[7]["reason"]="同段两个异时源笔端点都达到回抽最高价，单元内锚不能决定该取何者。"
        item[2]["source"]="L20:76-2"
        seq=(2,0,8,7,6,3,9,4,1,5)
    else:
        item[7]=dict(source="L17:69-2",V="fits",reason="P9 安全性未由定义决定。")
        item[2]["text"]="第二类卖点已经有了，可是回抽那次级别走势的最高点并不一定在结束的位置，这时候，该卖点就按回抽的结束点标。"
        item[2]["reason"]="已认定二卖时若实高与末价分离，规则未给所需点价。"
        seq=(5,8,0,1,3,7,6,9,2,4)
    return [item[j] for j in seq]

def cal(phase):
    tag=phase+"-page1"
    check(tag in CAL,"calibration phase")
    rows,book,claims=source()
    loc={r["id"]:i for i,r in enumerate(rows)}
    assignment=prompts(phase)
    check(all(not t["source"].startswith("L14:") for t in assignment),"other lessons only")
    check(len(assignment)==len(set(t["source"] for t in assignment))==10,"ten questions")
    check(Counter(t["V"] for t in assignment)["silent"]==Counter(t["V"] for t in assignment)["swallowed"]==1,"two checks")
    r=variant("A",phase)
    if phase=="first":
        check("最后一次达到" not in r and "必然产生赢利" in r,"first defects")
    else:
        check("第三类买向" in r and "对应关系" in r and "二类也取极值" not in r,"second defects")
    for it in assignment:
        if "text" in it:
            rows[loc[it["source"]]]["text"]=it["text"]
    for side in SIDES:
        parent=PRIVATE/side/tag
        d=parent/"paper"
        chosen=assignment if side=="left" else [assignment[i] for i in (4,7,0,8,2,9,1,5,3,6)]
        indices=[loc[it["source"]] for it in chosen]
        tok,_=render(rows,indices,side,"seal-"+tag,salt(),d,("V",),claims,fragmented=True)
        put(d/"rule.md",r)
        common(d,True)
        keys=[dict(token=tok[i],source=it["source"],V=it["V"]) for i,it in zip(indices,chosen)]
        table(parent/"private.csv",keys)
        check(stage_result(keys,keys,("V",))[0]["passed"],"invalid calibration")
        dump(parent/"manifest.json",check_paper(d,True))
    dump(THIS/(phase+"-calibration.json"),assignment)

def deliver(tag):
    check(tag in ALL,"unknown tag")
    for side in SIDES:
        folder=PRIVATE/side/tag
        check(check_paper(folder/"paper",tag in CAL)==load(folder/"manifest.json"),"staged files changed")
        check(not (PUBLIC/side/tag/"paper").exists(),"already issued")
    for side in SIDES:
        folder=PRIVATE/side/tag
        d=PUBLIC/side/tag/"paper"
        copytree(folder/"paper",d)
        check({str(f.relative_to(d)):sha(f) for f in d.rglob("*") if f.is_file()}==load(folder/"manifest.json"),"copy failure")
    print(tag,"issued and verified for both reviewers")

def original():
    salt()
    fields,rows=read_csv(K/"sealed.csv")
    check(len(rows)==307 and Counter(r["voice"] for r in rows)==dict(reply=199,editor=7,question=101),"initial seal")
    keys=index(rows,"id")
    check(keys["L14:123-1"]["text"]==keys["L14:185-1"]["text"],"quoted wording")
    keys["L14:185-1"]["voice"]="question"
    check(Counter(r["voice"] for r in rows)==dict(reply=198,editor=7,question=102),"final seal")
    for row in rows:
        row["claims"]=""
    return rows

def exercises():
    def item(after,from_id,text,verdict,reason):
        return dict(after="L14:"+after,source=from_id,text=text,V=verdict,reason=reason)
    out,yes,no="outside","follows","conflicts"
    return [
      item("135-1","L14:779-1","平时多看点不同的图,一到真要看的时候就不至于发傻了.",out,"仅学习准备。"),
      item("205-2","L17:67-4","例如从走势结构上讲,第一类买点上去后,至少要等第一次次级别回调走完,才有这个第二类买点的问题.",yes,"由一买起的二买须头两段完整且先上后下。"),
      item("333-1","L17:67-3","例如,按走势结构分析,下跌还没结束的地方,也可以是这下跌的第一类买点.",no,"一买相应走势结束是必要条件。"),
      item("385-1","L14:225-1","作业是留给各位做的,怎么都等着本ID来做?",out,"作业安排。"),
      item("487-2","L53:30-1","就下跌走势本身来说,没这个级别的底背驰,哪来这个级别的第一类买点?",yes,"本级底背驰是一买的必要条件。"),
      item("611-2","L14:193-1","自己不肯用功的,谁来教都是白搭.",out,"学习态度。"),
      item("679-1","L53:30-1","按走势结构讲,一个上涨,没有该级别的顶背驰也照样可以有该级别的第一类卖点.",no,"相应顶背驰是必要项。"),
      item("703-2","L14:123-1","真有时间,多把前面的帖子看两遍.",out,"课程阅读。"),
      item("751-2","L21:36-2","一般人容易搞糊涂的是级别,从走势结构看一个级别的第一类买点,先得有这级别的下跌.",yes,"本级下跌为一买必要条件。"),
      item("867-1","L17:67-6","第二类卖点就不同了,按走势结构,从同一个高点下来,第一次次级别回抽错过了,第二次回抽也算这个高点的第二类卖点.",no,"题定同一高点后的较晚回抽不是头两段。"),
    ]

def images(book,indices,tokens,d):
    project=SRC.parents[2]
    folder=d/"images"
    folder.mkdir()
    pos=[(int(book[i]["line"]),tokens[i]) for i in indices if book[i]["id"].startswith("L14:")]
    docs=["# 随文图像\n","下表按原文出现次序列图。所标代号只说明插图邻近处，图中结构是否足够判定须另核。\n"]
    checked=[]
    for line in (K/"sealed_charts.txt").read_text().splitlines():
        key,path=line.split("\t")
        ln=int(key.split(":")[1])
        if not pos[0][0]<=ln<=pos[-1][0]:
            continue
        token=[t for num,t in pos if num<ln][-1]
        src=project/path
        check(src.is_file(),"chart file missing")
        ident=f"fig{len(checked)+1:02}"
        dst=folder/(ident+src.suffix.lower())
        copyfile(src,dst)
        check(sha(src)==sha(dst),"chart changed")
        docs.append(f"- {token} 后　[{ident}](images/{dst.name})")
        checked.append(dict(source=key,figure=ident,token=token,sha256=sha(dst)))
    put(d/"images.md","\n".join(docs)+"\n")
    table(d.parent/"illustrations.csv",checked)
    return checked

def main_papers():
    rows=original()
    _,book,claims=source()
    originals=index(rows,"id")
    actual=[row["id"] for row in rows if row["voice"]=="reply"]
    yy=exercises()
    check(len(yy)==len({e["text"] for e in yy})==len({e["after"] for e in yy})==10,"ten independent probes")
    extra={e["after"]:e for e in yy}
    first=set(actual[:99])
    second=set(actual[99:])
    occupied={r["text"] for r in [*book.values(),*rows]}
    for e in yy:
        check(e["after"] in actual and e["source"]!=e["after"] and e["text"] not in occupied,"probe provenance")
        check(e["source"] in originals or e["source"] in book,"unknown original")
    for part in (first,second):
        check(len(part)==99 and len(part&set(extra))==5,"balanced halves")
        check({e["V"] for e in yy if e["after"] in part}=={"outside","follows","conflicts"},"probe labels")
    stream=[]
    positions={name:[] for name in PARTS}
    for row in rows:
        if row["voice"]!="reply":
            stream.append(row)
            continue
        k=row["id"]
        name="first" if k in first else "second"
        positions[name].append(len(stream))
        stream.append(row)
        if k in extra:
            entry=extra[k]
            positions[name].append(len(stream))
            stream.append({**row,"id":"new."+k,"text":entry["text"]})
    all_tokens=set()
    for side in SIDES:
        coverage=set()
        seen=[]
        figs=[]
        for tag in PARTS:
            parent=PRIVATE/side/tag
            d=parent/"paper"
            candidates=positions[tag]
            tok,access=render(stream,candidates,side,"seal-"+tag,salt(),d,("V",),claims)
            check(len(tok)==104 and not set(tok.values())&all_tokens,"alias overlap")
            all_tokens.update(tok.values())
            coverage|=access
            put(d/"rule.md",rule("A").replace("# 规则 A","# 规则 V"))
            common(d,False)
            figures=images(stream,candidates,tok,d)
            figs.extend(c["source"] for c in figures)
            keys=[]
            for p,t in tok.items():
                k=stream[p]["id"]
                if k in originals:
                    keys.append(dict(token=t,source=k,V=""))
                    seen.append(k)
                else:
                    keys.append(dict(token=t,source="",V=extra[k[4:]]["V"]))
            table(parent/"private.csv",keys)
            dump(parent/"manifest.json",check_paper(d,False))
        check(seen==actual and len(set(seen))==198,"reply coverage")
        check(coverage==set(range(len(stream))),"missing adjacent material")
        check(len(set(figs))==len(figs)==14,"chart placement missing")
    dump(THIS/"exercises.json",yy)
    table(THIS/"source.csv",rows)
    put(THIS/"voice.md","第14课初切199句答复。L14:185-1 是 L14:123-1 的同文回引。183 为提问者署名，189 问“此话当真”，193 才是本轮作者回答。按公开复核口径，185 随提问，仅作上下文。原卷 307 条中，198 答复、102 提问、7 编注。答复列含日评与原作者重述，不表示 198 次独立回复。L14:259-1 与正文已有交叠，不算独立的新证据。\n")
    print("Both single-rule papers staged; full context, distinct aliases and 14 chart links verified.")

def grade(side,tag):
    check(side in SIDES and tag in ALL,"wrong submission")
    d=PRIVATE/side/tag
    issued=PUBLIC/side/tag
    check({str(f.relative_to(issued/"paper")):sha(f) for f in (issued/"paper").rglob("*") if f.is_file()}==load(d/"manifest.json"),"issued copy changed")
    ans=issued/"answers.csv"
    f,rows=read_csv(ans)
    keys=read_csv(d/"private.csv")[1]
    answers=validate(f,rows,list(index(keys,"token")),("V",))
    out=THIS/"grades"/side/tag/sha(ans)
    out.mkdir(parents=True,exist_ok=True)
    table(out/"received.csv",answers)
    if tag in CAL:
        res,_=stage_result(keys,answers,("V",))
    else:
        true=[];miss=[]
        for key,reply in zip(keys,answers):
            if key["source"]:
                true.append(dict(id=key["source"],verdict=reply["V"],inherited=reply["V_inherited"],reason=reply["V_reason"]))
            elif key["V"]!=reply["V"]:
                miss.append(key["token"])
        check(len(true)==99 and len(answers)==104,"bad counts")
        table(out/"source.csv",true)
        old=[]
        if tag=="second":
            prev=THIS/"grades"/side/"first"/sha(PUBLIC/side/"first"/"answers.csv")/"result.json"
            old=load(prev)["missed"]
        res={"reviewed":len(true),"missed":miss,"total_missed":len(old)+len(miss),"passed":len(old)+len(miss)<=1,
             "final_gate":tag=="second"}
    res.update(side=side,task=tag,sha256=sha(ans))
    dump(out/"result.json",res)
    return res

def step(tag):
    values=[grade(s,tag) for s in SIDES]
    print(tag,[(v["side"],v["passed"]) for v in values])
    if all(v["passed"] for v in values) and tag!="second":
        deliver(ALL[ALL.index(tag)+1])
