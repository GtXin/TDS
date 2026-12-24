"""Publish aggregate evidence and authentic sentence-level decisions. No answer keys or tokens."""
from __future__ import annotations
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
from shutil import copytree
from exchange import verify, SIDES, BASE, CROSS, FIELDS, public, root, tags, cleaned, assemble
from papers import LABELS, ACTIONS, AUTHORS, check, source, read_csv, write_csv, table, index, put, dump, sha, load
from score import stage_result, validate, form
from verify import run as check_previous

ORDER=("outside","fits","follows","conflicts","silent","swallowed")
FLAGS={"same","text","rule","ground","mixed","other"}
DEST=public/"checks"
ARCHIVE=BASE/"outcome"

# Source-based index of the post-reading questions. These descriptions indicate the
# claim(s) tested by the reviewers. They are not extra votes or referee rulings.
TOPICS={}
def topic(keys,title,note=""):
    for k in keys.split():
        check(k not in TOPICS,"duplicate topic")
        TOPICS[k]=(title,note)
topic("L17:59-1 L17:65-1 L17:775-1 L17:779-1 L18:32-1 L18:36-1","P1 的适用范围","双方复判均区分本级分组试案与任一级别走势的普遍前提。")
topic("L17:67-3","下跌结束与本级底背驰","下跌完成且转折能否直接命名一买。")
topic("L17:67-4","有利程度和二买命名","本句谈有利程度，后一处才直接命名。")
topic("L17:67-5 L21:38-1","首回低点、阶段、点价","A 以回试时已离开中阴为反例。B 另比较回试实低与末价是否分离。")
topic("L17:535-2","P7 的登记范围","对于持续触及原核心的特例，上游 4 能否决定，及 P7 是否涵盖这个充分条件，分两问。左判吞入，右判支持。")
topic("L20:66-3 L20:66-5","P7 的简式适用条件","左右均留验。左给中段收窄的例子，右指出例子未满足前文等式。")
topic("L20:66-7 L20:66-8","P7 的简式或直接定界","左把同向两段简式作为待验适用条件，右作为对成枢方法的直接断言。")
topic("L20:68-1 L20:126-2","两同向段直接定界","这两处复判都认为直接给 ZD、ZG，与上游三段实区间交集可能不同。")
topic("L20:74-1 L20:74-2 L53:56-1 L53:56-2","回试触边","两席均按“不跌破”或“不升破”可含等号读，逐案对照严格核外条件。")
topic("L20:76-4","第一次从何时算","首回已入核、再离才满足时，是否仍可称第一次。")
topic("L20:148-1","具体图上的续路断言","缺实图与能否为下周构造一条没有一买的续路分开。")
topic("L20:398-2","日历长度与次级回试","只检验合成接口是否排除同日完成，不外推至实盘。")
topic("L21:26-1","中枢开放时的核上买点","在开放核上另给转折及阶段事实时，二买是否可能。")
topic("L21:34-1","上涨中的枢下买点","复判连读邻句，分别核一、二买的排除范围。")
topic("L42:112-11","延伸六段与两盘整","上游顺扫与将延伸另切成两个盘整的分解是否一致。")
topic("L42:190-2","盘整完成或原枢关闭","原判反例所指不同。互审后双方均另证上游 5 暂案下整段盘整的完成。")
topic("L53:30-1","背驰的必要性和充分性","“就是”指必要条件还是足以命名，左判支持，右以阶段不合判冲突。")
topic("L53:30-4","一般高低点的范围","A 以已证上涨结束但无背驰及小转大为例。B 以盘整的一般局部高点为例。")
topic("L53:34-2","三类与中枢结束，二三之间另有本层点","双方同判冲突，原来针对的分句不同。须分开记结束未获三类标签，以及另一起点在二三之间产生本层点。")
topic("L61:56-2","同列 74 的三卖资格","在保留 71 三买前提下，再加五段门槛，查 74 是否还能有同列三卖。")
topic("L61:56-5 L61:58-1","同列已指定 69 起枢","保留 71 三买后，上游起段约束能否单独排除 69 起枢。二卖本身另论。")
topic("L61:96-3","把三类当结束所必需","原图事实与反驳“直到”的合法续路分开。")
topic("L101:22-1","三类与中枢破坏是否等价","成枢第三段兼作离开，四段即可确认结束，但另有五段命名门槛。")
topic("L101:24-1 L101:24-3","二买取实低还是结束点","在二买成立、末价与实低不同的前提下核定位。")
topic("L101:40-2","一般性走势的严格次序","两席复判均查一、二买同价能否否定“一个比一个高”。")
topic("L101:76-2","由缺三卖反推枢未破坏","四段结束而无三卖能否使该推理失效。")

def inputs():
    check_previous()
    verify(copy=True)
    accepted=load(BASE/"inputs"/"accepted.json")
    prelim={s:assemble(s,accepted[s]) for s in SIDES}
    marks=[]
    readings={}
    reread_hashes={}
    for s in SIDES:
        for i,t in enumerate(tags):
            saved=accepted[s][t]
            ans=public/s/t/"answers.csv"
            check(sha(ans)==saved,"original submission changed")
            archived=BASE/"submissions"/s/t/saved
            result=load(archived/"private-result.json")
            keys=read_csv(root/s/t/"private.csv")[1]
            cols=("V",) if "-page" in t else ("A","B")
            f,a=read_csv(ans)
            original=validate(f,a,list(index(keys,"token")),cols)
            current,auth=stage_result(keys,original,cols)
            check(current["passed"] and all(result[k]==v for k,v in current.items()),"gate changed")
            check(read_csv(archived/"received.csv")[1]==original,"submission differs")
            if auth:
                check(read_csv(archived/"source.csv")[1]==auth,"recovered rows differ")
            marks.append(dict(side=s,step=t,kind=("首校准","首主段","半程校准","第二主段")[i],
                              status="通过",author_rows=len(auth)))
        ans=public/s/"reread"/"answers.csv"
        f,rr=read_csv(ans)
        key=read_csv(CROSS/s/"private.csv")[1]
        check(f==FIELDS and len(rr)==len(key)==76,"reread shape")
        check(len(index(rr,"token"))==76,"duplicate answer")
        slot={}
        for n,(item,ref) in enumerate(zip(rr,key),1):
            check(all(item[t]==ref[t] for t in ("token","candidate")),"wrong token or candidate")
            check(item["verdict"] in LABELS and item["inherited"] in ("0","1"),"bad label")
            check(item["issue"] in FLAGS and item["reason"].strip(),"unusable reason")
            k,c=ref["id"],ref["candidate"]
            check(k in prelim[s] and (k,c) not in slot,"unknown or repeated source")
            slot[k,c]=dict(number=f"R{n:03}",mode=ref["mode"],**{f:item[f] for f in FIELDS[2:]})
        readings[s]=slot
        reread_hashes[s]=sha(ans)
    check(list(readings["left"])==list(readings["right"]),"cross pairing")
    check(set(k for k,c in readings["left"])==set(TOPICS),"missing topic")
    return prelim,readings,marks,reread_hashes

def records(prelim,readings):
    rows,book,_=source()
    ids=[r["id"] for r in rows if r["voice"] in AUTHORS]
    check(all(list(prelim[s])==ids for s in SIDES),"author order or coverage")
    out=[]
    for n,k in enumerate(ids,1):
        src=book[k]
        for c in ("A","B"):
            l,r=[prelim[s][k] for s in SIDES]
            acted=bool({l[c],r[c]} & ACTIONS)
            initial_vd=l[c]!=r[c]
            initial_id=l[c+"_inherited"]!=r[c+"_inherited"]
            extra=initial_vd or initial_id
            mode=("复判" if extra else "核同") if acted else ("仅计数" if extra else "一致")
            pair=(k,c)
            x=readings["left"].get(pair)
            check(acted==bool(x),"bad reread selection")
            item=dict(check_id=f"T{n:04}{c}",reread_id=x["number"] if x else "",id=k,candidate=c,
                     voice=src["voice"],claims=src["claims"],text=src["text"],initial_mode=mode,
                     initial_verdict_diff=int(initial_vd),initial_inherited_diff=int(initial_id))
            for s in SIDES:
                before=prelim[s][k]
                review=readings[s].get(pair)
                check(bool(review)==acted,"exchange mismatch")
                if review:
                    check(review["mode"]==mode and review["number"]==x["number"],"order changed")
                item[s+"_original"]=before[c]
                item[s+"_original_inherited"]=before[c+"_inherited"]
                item[s+"_original_reason"]=cleaned(k,s,c,before[c+"_reason"])
                for f in ("verdict","inherited","issue","reason"):
                    item[s+"_review_"+f]=review[f] if review else ""
                item[s+"_current"]=review["verdict"] if review else before[c]
                item[s+"_current_inherited"]=review["inherited"] if review else before[c+"_inherited"]
            a,b=item["left_current"],item["right_current"]
            ai,bi=item["left_current_inherited"],item["right_current_inherited"]
            status="仅计数" if mode=="仅计数" else "无行动"
            if {a,b}&ACTIONS:
                status=("共同"+a if a==b else ("左侧"+a if a in ACTIONS else "右侧"+b))
            item.update(current_verdict_diff=int(a!=b),current_inherited_diff=int(ai!=bi),status=status)
            item["topic"],item["scope_note"]=TOPICS[k] if acted else ("","")
            if acted and a!=b:
                item["reason_check"]="双方对调后仍异" if a==r[c] and b==l[c] else "仍异"
            elif acted and k=="L53:34-2":
                item["reason_check"]="同判，涉及两个分句"
            elif acted and k=="L42:190-2":
                item["reason_check"]="原判异因，复判同查盘整完成"
            elif acted and k=="L61:58-1":
                item["reason_check"]="原继承有异，复判同据指定枢"
            elif acted and k in ("L20:66-3","L20:66-5"):
                item["reason_check"]="同判，所审附加等式不同"
            else:
                item["reason_check"]="复判一致" if acted else ""
            out.append(item)
    check(len(out)==2540 and len(index(out,"check_id"))==2540,"pair count")
    return out

def statistics(allrows):
    tallies=[]
    overview=[]
    for name in ("A","B"):
        data=[r for r in allrows if r["candidate"]==name]
        for s in SIDES:
            for stage in ("original","current"):
                total=Counter(r[s+"_"+stage] for r in data)
                inherited=Counter(r[s+"_"+stage] for r in data if r[s+"_"+stage+"_inherited"]=="1")
                check(sum(total.values())==1270,"wrong total")
                row=dict(candidate=name,side=s,stage=stage,denominator=len(data))
                row.update({label:total[label] for label in ORDER})
                row.update({"inherited_"+label:inherited[label] for label in ORDER})
                tallies.append(row)
        result=dict(candidate=name,denominator=len(data))
        for f in ("initial_verdict_diff","initial_inherited_diff","current_verdict_diff","current_inherited_diff"):
            result[f]=sum(r[f] for r in data)
        for tag,m in (("mandatory","复判"),("same_check","核同"),("count_only","仅计数")):
            result[tag]=sum(r["initial_mode"]==m for r in data)
        result["count_only_inherited_diff"]=sum(r["initial_mode"]=="仅计数" and r["current_inherited_diff"] for r in data)
        for v in ("conflicts","swallowed","silent"):
            for label,tag in (("both","共同"),("left_only","左侧"),("right_only","右侧")):
                relevant=[r for r in data if r["status"]==tag+v]
                result[v+"_"+label]=len(relevant)
                result[v+"_"+label+"_inherited"]=sum("1" in (r['left_current_inherited'],r['right_current_inherited']) for r in relevant)
        result["action_union"]=sum(bool({r["left_current"],r["right_current"]}&ACTIONS) for r in data)
        result["still_split"]=sum(r["current_verdict_diff"] or r["current_inherited_diff"] for r in data if r["reread_id"])
        overview.append(result)
    return tallies,overview

def heading():
    return """# 买卖点第七步文字互审对照

本表记录审查意见，尚未经裁判处理。共同冲突表示两席都判 conflicts。单侧意见只计持该判词的一席。下表每项都按同一作者句、同一候选计一次，不能把两席相加作分母。左右各读 1,270 句，每句各审 A、B，故每案分母 1,270，两案合计 2,540 个句案。

|案|共同冲突|只左冲突|只右冲突|共同吞句|只左吞句|只右吞句|任一侧沉默|待处理并集|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|A|27|0|3|0|1|0|0|31|
|B|24|0|3|0|1|0|0|28|

每案共同冲突中有 6 条双方均标继承，右侧 3 条独有冲突中有 2 条标继承，左侧 1 条独有吞句也标继承。继承已计入上表。两案共有的上游意见单独送查，避免重复计为新增的候选条款问题。

## 两侧交卷与核查

|步骤|左|右|核对|
|---|---|---|---|
|首校准|通过|通过|各一份单案页|
|首主段|通过|通过|各还原 635 条作者句|
|半程校准|通过|通过|各一份单案页|
|第二主段|通过|通过|各还原 635 条作者句|
|互审交卷|齐全|齐全|每席 76 项，检查号、候选、继承、争点及理由均齐全|

分别复核原卷、归档答卷、已收判据及恢复顺序。每席两批合并与 public.csv 的 500 条正文、770 条答复逐句同序，无重复或遗漏。480 条提问、164 条编注只作上下文。互审只用原始公开邻文。原答及原始理由另存不动，下表原判及继承位全部保留。少量超出互审所附原文的旁引在可见理由中去除，读法和反例保留，判断以两席本次复判为准。

## 分歧去向

|案|原判词不同|原继承不同|需复判|同判再核|只计数|只计数中继承不同|互审后仍异|互审后全部判词不同|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|A|70|27|22|17|49|12|4|53|
|B|69|27|22|15|48|12|4|52|

原判词差异 139 项，继承位差异 54 项，二者有重叠。42 项判词不同且至少一席有行动意见，另 2 项同判但继承不同，合计 44 项复判。另核 32 项同判同继承是否在说同一问题。共涉及 40 条原句。余下 97 项的两种判词都无需动作，依程序只计数。76 个句案复判后有 17 项双方都不再要求动作，51 项共同冲突，8 项有单侧意见，见上表。互审后继承位仍不同的每案 14 项，其中 12 项在只计数表内，2 项在下列单侧冲突中。

## 同一组四条仍有不同意见

|检查号|原句|左席复判|右席复判|分歧位置|
|---|---|---|---|---|
|R010、R011|L17:535-2「如果一万年在一个区间里，那还是一个中枢。」|swallowed，继承|follows，继承|两席都接受上游对始终触核特例的推论。P7 是否把这个充分条件单独列为待验命题，仍有分歧。|
|R024、R025|L20:66-7「由与中枢形成方向一致的次级别走势类型的区间重叠确定」|fits|conflicts，继承|一方把同向两段简式留给 P7，另一方把成枢方法当作当句直接断言。|
|R026、R027|L20:66-8「例如，回升形成的中枢，由向上的次级别走势类型的区间重叠确定，反之依然。」|fits|conflicts，继承|同向两段的交可能被中段收窄。例句究竟直接给出核界还是说明简式，双方读法不同。|
|R051、R052|L53:30-1「第一类买卖点，就是该级别的背驰点」|follows|conflicts|本级背驰在这里仅是必要条件，还是已经足够命名一类。|

这 8 个句案里双方各自采纳了对方的旧判词，因此两边填的 issue 即使都是 same，复判结果仍然不同。issue 记的是对对方原理由的回应，未代表获知对方新判。

## 同判时仍要分开的理由

- R055、R056，L53:34-2。前半是中枢结束是否都由三类点标出，后半是二三之间会不会有另一起点的同级买卖点。两席都判冲突，理由分别涉及两个分句。每案仍只数一条，处理时需分看。
- R049、R050，L42:190-2。最初一边举原枢关闭，一边举整段盘整完成。复判已共用上游第 5 条暂案核整段完成，两种结束所需证据不同。
- R065、R066，L61:58-1。原判同为冲突，继承位不同。互审后两席均按指定的 69 起枢来读，改为同认继承。另问有无别的枢还涉及最少五段，不应混入这个指定位置。
- R020 至 R023，L20:66-3、L20:66-5。双方均留验 P7，左举中段收窄，右指出前文等式的附加限制。保留各自理由。

## 共同冲突的原句索引

下列只列双方复判均为 conflicts 的条目。编号旁的 A、B 表示所审候选。对同一原句的判断各自独立，涉及的条款可以不同。
"""

def report(rows):
    both={}
    for r in rows:
        if r["status"]=="共同conflicts":
            both.setdefault(r["id"],[]).append(r)
    parts=[heading(),"|检查号及案|原句号|原句或节录|共同指向|继承|","|---|---|---|---|---|"]
    for k,items in both.items():
        q=items[0]
        excerpt=q["text"]
        if len(excerpt)>74:
            excerpt=excerpt[:38]+"…"+excerpt[-29:]
        excerpt=excerpt.replace("|","｜").replace("\n"," ")
        labels="、".join(r["reread_id"]+" "+r["candidate"] for r in items)
        flag="是" if q["left_current_inherited"]=="1" else "否"
        check(all(r["left_current_inherited"]==r["right_current_inherited"]==q["left_current_inherited"] for r in items),"mixed ground")
        parts.append(f"|{labels}|{k}|{excerpt}|{q['topic']}|{flag}|")
    parts.append("""
## 底表

- [逐句对照](comparison.csv) 按原表次序排列。T 号对应第几条作者句及候选。R 号是本次互审核对号。original 保留原判，review 保留复判，未互读处为空，current 为本轮可用判词。inherited 为 1 表示该席认为仅由上游决定。claims 仅标登记表直接指向的句子，其他同义项详见理由。
- [互审全部记录](reread.csv) 有 76 个句案。scope_note 和 reason_check 是保管人对双方审查对象的索引，不构成裁决。[仍有行动意见](pending.csv) 逐条保留共同及单侧意见。[双方仍异](split.csv) 只列双方互审后仍有分歧的 8 项。
- [继承记录](inherited.csv) 保留原判或复判任一席曾标继承的项目，须按 current 列区分最终是否仍标继承。[现有继承行动意见](inherited-pending.csv) 只列本轮尚涉冲突或吞句的上游意见。
- [只计数差异](count-only.csv) 只含没有行动意见的 97 项。[同判异因核对](reason-checks.csv) 留存同判但有不同分句、前提或上游归属的核对记录。
- [原判及复判后逐席分布](tallies.csv)、[每案并集与分歧](summary.csv)、[分段核查](gates.csv) 可复算上表。此轮只归集文字审查，未动封存材料。
""")
    return "\n".join(parts)

def write(out,rows,marks):
    tallies,summary=statistics(rows)
    table(out/"gates.csv",marks)
    table(out/"tallies.csv",tallies)
    table(out/"summary.csv",summary)
    table(out/"comparison.csv",rows)
    rr=sorted([r for r in rows if r["reread_id"]],key=lambda r:r["reread_id"])
    pending=[r for r in rr if {r["left_current"],r["right_current"]}&ACTIONS]
    subs={"reread":rr,
          "pending":pending,
          "split":[r for r in rr if r["current_verdict_diff"] or r["current_inherited_diff"]],
          "count-only":[r for r in rows if r["initial_mode"]=="仅计数"],
          "inherited":[r for r in rows if any(r[s+"_"+state+"_inherited"]=="1" for s in SIDES for state in ("original","current"))],
          "inherited-pending":[r for r in pending if any(r[s+"_current_inherited"]=="1" and r[s+"_current"] in ACTIONS for s in SIDES)],
          "reason-checks":[r for r in rr if r["reason_check"] not in ("复判一致","双方对调后仍异","仍异")]}
    for n,group in subs.items():
        table(out/(n+".csv"),group)
    put(out/"report.md",report(rows))
    print({n:len(vs) for n,vs in subs.items()})
    return {f.name:sha(f) for f in out.iterdir()}

def audit(out):
    prohibited={k["token"] for s in SIDES for t in tags for k in read_csv(root/s/t/"private.csv")[1]}
    prohibited.update(k["token"] for s in SIDES for k in read_csv(CROSS/s/"private.csv")[1])
    conf=load(BASE/"inputs"/"schedule.json")
    probes=[item["text"] for stage in conf["controls"].values() for item in stage]
    probes.extend(it["text"] for v in conf["calibrations"]["left"].values() for tests in v for it in tests["items"] if "text" in it)
    import re
    for f in out.iterdir():
        txt=f.read_text()
        check(not set(re.findall("[A-F0-9]{12}",txt))&prohibited,"masked test id leaked")
        check(not any(p in txt for p in probes),"test material leaked")
        check(not any(p in txt for p in ("private.csv","schedule.json","keeper-","下文等号例","下文明确允许","下文卖向等号例","下文准许")),"unusable citation")
    for f in re.findall(r"\]\(([^)]*)\)",(out/"report.md").read_text()):
        check((out/f).is_file(),"broken source")
    full=read_csv(out/"comparison.csv")[1]
    check(len(full)==2540 and len(index(full,"check_id"))==2540,"incomplete output")
    check(len(read_csv(out/"split.csv")[1])==8 and len(read_csv(out/"reason-checks.csv")[1])==10,"disputes")
    check(len(read_csv(out/"pending.csv")[1])==59 and len(read_csv(out/"inherited-pending.csv")[1])==18,"pending")
    check(len(read_csv(out/"count-only.csv")[1])==97 and len(read_csv(out/"reread.csv")[1])==76,"count and reread")
    for n,row in zip(("A","B"),read_csv(out/"summary.csv")[1]):
        d={k:int(v) for k,v in row.items() if k!="candidate"}
        check(row["candidate"]==n and d["denominator"]==1270,"denominator")
        check(d["conflicts_both"]==(27 if n=="A" else 24) and d["conflicts_both_inherited"]==6,"joint conflicts")
        check(d["conflicts_right_only"]==3 and d["conflicts_right_only_inherited"]==2 and not d["conflicts_left_only"],"single conflicts")
        check(d["swallowed_left_only"]==d["swallowed_left_only_inherited"]==1 and not (d["swallowed_right_only"] or d["swallowed_both"]),"swallowed")
        check(not any(v for k,v in d.items() if k.startswith("silent")),"silent")
        check(d["still_split"]==4 and d["mandatory"]==22 and d["current_inherited_diff"]==14,"summary")
        check(d["initial_verdict_diff"]==(70 if n=="A" else 69) and d["initial_inherited_diff"]==27,"initial")
        check(d["count_only"]==(49 if n=="A" else 48) and d["count_only_inherited_diff"]==12,"low stakes")
    for n in ("reread","pending","split","count-only","inherited","inherited-pending","reason-checks"):
        mapping=index(full,"check_id")
        subset=read_csv(out/(n+".csv"))[1]
        check(all(mapping[r["check_id"]]==r for r in subset),"row mismatch")
    print("Verified source alignment, cross checks, gates, counts, row-level subsets and redaction.")

if __name__=="__main__":
    check(not DEST.exists() and not ARCHIVE.exists(),"preserve first outcome")
    orig,rs,marks,hashes=inputs()
    rows=records(orig,rs)
    with TemporaryDirectory(dir=BASE) as temp:
        stage=Path(temp)/"outcome"
        report_dir=stage/"checks"
        report_dir.mkdir(parents=True)
        files=write(report_dir,rows,marks)
        audit(report_dir)
        dump(stage/"hashes.json",files)
        dump(stage/"reread-hashes.json",hashes)
        for s in SIDES:
            p=public/s/"reread"/"answers.csv"
            check(sha(p)==hashes[s],"changed reread")
            (stage/(s+".csv")).write_bytes(p.read_bytes())
        stage.rename(ARCHIVE)
    copytree(ARCHIVE/"checks",DEST)
    check({p.name:sha(p) for p in DEST.iterdir()}==files,"copy failed")
    audit(DEST)
