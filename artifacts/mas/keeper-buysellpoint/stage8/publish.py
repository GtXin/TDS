"""Create the post-opening clean evidence. Never include trial substitutions, paper aliases or keys."""
from __future__ import annotations
import re
from seal import *
from verify_seal import audit
from papers import ACTIONS, LABELS
from collections import defaultdict

OUT=PUBLIC/"checks"
STORED=THIS/"outcome"

def ready():
    audit()
    approved={}
    gates=[]
    both={}
    for s in SIDES:
        approved[s]={};answers=[];mistakes=0
        for t in ALL:
            path=PUBLIC/s/t/"answers.csv"
            h=sha(path)
            approved[s][t]=h
            d=THIS/"grades"/s/t/h
            score=load(d/"result.json")
            check(score["sha256"]==h and score["passed"],"unverified submission")
            keys=read_csv(PRIVATE/s/t/"private.csv")[1]
            heading,submission=read_csv(path)
            ordered=validate(heading,submission,list(index(keys,"token")),("V",))
            check(ordered==read_csv(d/"received.csv")[1],"submission changed")
            if t in CAL:
                check(stage_result(keys,ordered,("V",))[0]["passed"],"calibration")
                gates.append(dict(side=s,step="首校准" if t==FIRST else "半程校准",status="通过",reply_sentences=0))
                continue
            actual=[]
            for ref,res in zip(keys,ordered):
                if not ref["source"]:
                    mistakes+=int(ref["V"]!=res["V"])
                    continue
                actual.append(dict(id=ref["source"],verdict=res["V"],inherited=res["V_inherited"],reason=res["V_reason"]))
            check(mistakes==score["total_missed"] and score["final_gate"]==(t=="second"),"threshold changed")
            check(len(actual)==99 and read_csv(d/"source.csv")[1]==actual,"recovery changed")
            answers+=actual
        check(mistakes<=1,"whole-paper gate")
        gates.append(dict(side=s,step="主卷两段合计",status="通过",reply_sentences=len(answers)))
        both[s]=index(answers,"id")
    return approved,gates,both

def clean(s,k,msg):
    if s=="right" and k=="L14:205-1":
        msg=msg.replace("后文另从走势结构举例。","")
    if s=="right" and k=="L14:205-2":
        msg=msg.replace("，具体的结构条件见下一句。","。")
    return msg

def figures(rows):
    project=SRC.parents[2]
    info=[]
    mapping={}
    for t in PARTS:
        left,right=[read_csv(PRIVATE/s/t/"illustrations.csv")[1] for s in SIDES]
        check(len(left)==len(right),"chart count for sides")
        for x,y in zip(left,right):
            check(all(x[f]==y[f] for f in ("source","figure","sha256")),"chart order")
            mapping[x["source"]]=(t,x)
    for src in (K/"sealed_charts.txt").read_text().splitlines():
        k,path=src.split("\t")
        tag,fig=mapping[k]
        check(sha(project/path)==fig["sha256"],"figure provenance")
        srcrow=int(k.split(":")[1])
        near=[r["id"] for r in rows if int(r["line"])<srcrow and r["voice"]=="reply"][-1]
        info.append(dict(position=k,before=near,part="上" if tag=="first" else "下",figure=fig["figure"],
                         file=path,sha256=fig["sha256"]))
    check(len(info)==len(set(r["sha256"] for r in info))==14,"distinct illustrations")
    return info

def review_text(figs):
    s="""# 留卷复核记录

## 取材与声部

原课见[本地第 14 课](../../../../../../references/chan_theory/014.md)。公开正文止于第 77 行，留卷包括随后日评和回复栏，按原次序切句。初切 307 条中原标答复 199、提问 101、编注 7。复核后**作者句 198、提问 102、编注 7**。初切表未改。新表仅将 L14:185-1 改归提问。其文字与 L14:123-1 相同，183 是本轮提问者署名，189 紧接着追问“此话当真”，193 才有新答。按[公开卷的同一口径](../../../voices.md)，问中旧引随提问保留。作者自己在日评中引用前言的句子仍按本次发言保留。L14:771-2 是编注，不能用它代替作者确定级别。

|栏位|作者句|提问|编注|
|---|---:|---:|---:|
|日评及其标题|30|0|2|
|回复栏及其标题|168|102|5|
|合计|198|102|7|

[全表](source.csv)保留原始编号、行号、声部和文字。[作者句](replies.csv)按同一顺序筛出答复。97 个不同行号含作者句，按完全相同的句面计 170 种，28 个后出位置与更早句面相同。重文按出现位置核阅，不能算作 198 次独立答疑。按含“买点”或“卖点”粗数，共 23 句、19 个不同行号。这个数没有作入卷条件，也不能替代独立判读。第 005 节的演练不追加抽课。

- L14:259-1 重述本课正文 L14:59-1、L14:73-1 的短差程序，保留本次发言位置，不作独立新证据。L14:781-1、793-2 是同一句告别语，初次封存时另移出的跨课重文 L18:84-1、96-1 只列作重文，未再计入第 14 课分母。
- 每段的题文均附邻近作者原句，其间的提问和编注完整保留，跨段也保留两侧邻文。对照表只给本次原句及两席判词。原答不改，公开理由去掉两处没有原课依据的卷面旁引。原句的读法、判断、继承记号未改。
- 两位新人各自读匿名单案和图，开头及半程分别核验，主卷两段合计执行一次整卷门槛。两次校准及整卷均通过。交件按题号与次序对齐，剔除核验用句后各 99 加 99 句，与 198 条作者句逐项相等。两席均无冲突、吞句、沉默及继承项，只有两处无须动作的异判，只计数。没有第二次互审答卷。

## 随文图

[图位与文件校验](figures.csv)按课内次序列出 14 个图位及文件的 SHA-256，14 份图均不同。上段 6 图，下段 8 图，段内从 1 重新编号。下表“前一句”只指图前最近的作者句。图号不等于结构归属。图中未给的已确认段、同层转折事实和证据不能补造。

|段内图号|原位置|前一句|原图|
|---|---|---|---|"""
    for fig in figs:
        s+=f'\n|{fig["part"]} {int(fig["figure"][-2:])}|{fig["position"]}|{fig["before"]}|[查看](../../../../../../{fig["file"]})|'
    return s+"\n"

def publish():
    check(not OUT.exists() and not STORED.exists(),"report exists")
    approved,gates,both=ready()
    src=original()
    auth=[r for r in src if r["voice"]=="reply"]
    check(all(list(both[s])==[r["id"] for r in auth] for s in SIDES),"source coverage")
    figureset=figures(src)
    assert len(set(r["line"] for r in auth))==97 and len(set(r["text"] for r in auth))==170
    mentions=[r for r in auth if "买点" in r["text"] or "卖点" in r["text"]]
    assert len(mentions)==23 and len(set(r["line"] for r in mentions))==19
    countonly=[]
    cross=[]
    timeline={}
    for i,r in enumerate(auth,1):
        k=r["id"]
        row=dict(check_id=f"S{i:03}",id=k,voice=r["voice"],part="上" if i<=99 else "下",text=r["text"],
                 exact_repeat_of=timeline.get(r["text"],""))
        timeline.setdefault(r["text"],k)
        for s in SIDES:
            a=both[s][k]
            check(a["verdict"] not in ACTIONS and a["inherited"]=="0","reread first")
            row[s]=a["verdict"]
            row[s+"_inherited"]=a["inherited"]
            row[s+"_reason"]=clean(s,k,a["reason"])
        row["status"]="一致" if row["left"]==row["right"] else "仅计数"
        if row["status"]=="仅计数":
            countonly.append(row)
        cross.append(row)
    check([r["id"] for r in countonly]==["L14:205-1","L14:623-1"],"different outcomes")
    check([r["id"] for r in cross if r["left"]=="follows"]==["L14:747-1"],"different support")
    totals=[]
    for s in SIDES:
        dist=Counter(r[s] for r in cross)
        expected=dict(outside=179,fits=18,follows=1) if s=="left" else dict(outside=181,fits=16,follows=1)
        check(dist==expected,"distribution mismatch")
        totals.append(dict(side=s,denominator=len(auth),**{k:dist[k] for k in ("outside","fits","follows","conflicts","swallowed","silent")},inherited=0))
    with TemporaryDirectory(dir=THIS) as tmp:
        stage=Path(tmp)/"outcome"
        d=stage/"checks";d.mkdir(parents=True)
        dump(stage/"accepted.json",approved)
        fields=["id","lesson","line","voice","text"]
        write_csv(d/"source.csv",fields,[{f:r[f] for f in fields} for r in src])
        write_csv(d/"replies.csv",fields,[{f:r[f] for f in fields} for r in auth])
        for name,values in (("figures",figureset),("gates",gates),("comparison",cross),("differences",countonly),("tallies",totals)):
            table(d/(name+".csv"),values)
        put(d/"review.md",review_text(figureset))
        put(d/"report.md",REPORT)
        audit_files(d)
        dump(stage/"hashes.json",{p.name:sha(p) for p in d.iterdir()})
        stage.rename(STORED)
    copytree(STORED/"checks",OUT)
    audit_files(OUT)
    check({p.name:sha(p) for p in OUT.iterdir()}==load(STORED/"hashes.json"),"copy differs")

def audit_files(out):
    blocked={r["token"] for s in SIDES for t in ALL for r in read_csv(PRIVATE/s/t/"private.csv")[1]}
    blocked_phrases=[x["text"] for x in exercises()]+[r["text"] for p in PARTS for r in prompts(p) if "text" in r]
    for f in out.iterdir():
        txt=f.read_text()
        check(not any(p in txt for p in blocked_phrases),"exercise leaked")
        check(not blocked.intersection(set(re.findall("[A-F0-9]{12}",txt))),"private id in output")
        if f.suffix==".md":
            for link in re.findall(r"\]\(([^)]*)\)",txt):
                dst=f.parent/link if "/" not in link else OUT/link
                check(dst.resolve().is_file(),f"missing link {link}")
    clean=read_csv(out/"source.csv")[1]
    check([r for r in clean if r["voice"]=="reply"]==read_csv(out/"replies.csv")[1],"reply subset")
    check([r["id"] for r in clean if r["voice"]=="reply"]==[r["id"] for r in read_csv(out/"comparison.csv")[1]],"reading order")
    print("Verified clean report, 198 reply pairs, 109 contextual rows and 14 illustrations.")

REPORT="""# 第八步留卷核验

[五题手判](../../review/report.md)之后，仅用未改的[甲案](../../../candidates/A-rule.md)练习试封。甲乙均未通过第七步，甲仅因编号条文较少用于演练。此处不选胜、不修订、不签署。**第 14 课留卷已用，不能再作为未见材料。**

[声部、重文及配图记录](review.md)核得 198 条可审作者句，含日评 30 句、回复栏 168 句。另有 102 条提问及 7 条编注只作参照。14 处配图均依原位置提供。首校准、半程校准、两段合算的整卷核查两席均通过，详见[核查记录](gates.csv)。

|审查席|分母|outside|fits|follows|conflicts|swallowed|silent|继承|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|左|198|179|18|1|0|0|0|0|
|右|198|181|16|1|0|0|0|0|

两席 196 句同判。[两处异判](differences.csv)均为左 fits、右 outside。L14:205-1 的前低比较出自均线缠绕提问，L14:623-1 泛称中线买点已过。两席对它们是否还应保留具体结构指认有不同理解。两种判词都无需处理，依程序只计数，不交换理由重判。

- 唯一同判 follows 的是 L14:747-1。在答复明说没有标准背驰的前提下，甲第 10 条排除同级标准一买。不能从两个低点同价推成已能独立判全程背驰。
- L14:771-1 的“月 2 买”为随后的编注。L14:771-3 文字称 12.69，[下段图 8](../../../../../../references/chan_theory/014/image028.gif)该周图面低点标 12.68。两席均留验。没有同一原始锚和价格口径，不能据此把具体指认改判冲突。
- 多数句未讨论所问结构。对图上具体指认缺少完整已确认段、独立转折及阶段事实的，fits 仅表示尚能相容。此次未出现新增行动意见，不能抵消第七步的文字分歧与归属题失配。

核查可按[全部语境](source.csv)、[作者原句](replies.csv)、[逐句对照](comparison.csv)、[各席汇总](tallies.csv)和[图位](figures.csv)逐项回查。S 号按本课可审句的原始次序编号。表中的 V 为甲案。
"""
if __name__=="__main__":
    publish()
