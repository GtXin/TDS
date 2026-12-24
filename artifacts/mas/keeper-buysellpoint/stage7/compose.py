"""Build an immutable private schedule and anonymous reading materials for the keeper."""
from __future__ import annotations
from pathlib import Path
import re
from papers import BASE, SRC, SIDES, PHASES, RAW_ID, put, sha, check, dump, source

RULE_SHA = {
  "A": "ddecc917013cafaa8064b26fea618963c0ec335a45fcc4604de34e6df853f4b1",
  "B": "37608c09fc50000d31412af189091dfbb17f11fbdefc4b650302a30e5cb60a24",
}

def text(filename):
    return (SRC / (filename + ".md")).read_text(encoding="utf-8")

def basis():
    context = text("frame").split("依 WX041")[0].split("\n",1)[1].strip()
    ground = text("ground").split("\n",1)[1].strip()
    question = text("query").split("各程序只写")[0].replace("ground.md","上游约定").replace("ground 第","上游第").strip()
    instructions = text("protocol").split("### Step 7. Try on Text")[1].split("A difference between two verdicts")[0].strip()
    instructions = instructions.split("\n",1)[1].strip()
    return "\n\n".join(("# 范围",context,"# 上游约定（ground）",ground,question,"# 判词与顺序",instructions)) + "\n"

def rule(tag):
    f=SRC/"candidates"/(tag+"-rule.md")
    check(sha(f)==RULE_SHA[tag],"frozen source changed")
    lines=f.read_text(encoding="utf-8").splitlines()
    lines[0]="# 规则 "+tag
    r="\n".join(lines)+"\n"
    # Preserve clause numbers, methodological choices and caveats, strip primary source pointers.
    if tag=="A":
        r=r.replace("这里取 L17:67-4、L21:38-1 的「低点」及 L20:74-1、L20:74-2 的高低点，按 L53:20-1、L53:20-2 保留段内极值。二类与 L101:24-1、L101:24-3 的「结束点」可能异位，此时取低点或高点是自选。反向据 L17:67-6、L101:20-1。","这里保留段内极值。二类与「结束点」可能异位，此时取低点或高点是自选。")
        r=r.replace("严格不触参考 L21:40-2，","严格不触，").replace("（L21:38-2）","").replace("L61:40-5、L61:56-5 的两次归属","给定图中两次归属")
        r=re.sub(r"。L[0-9]+:[0-9]+-[0-9]+(?:、L[0-9]+:[0-9]+-[0-9]+)*。","。",r)
    else:
        r=r.replace("〔上游、题面，L53:20-2、L61:90-4〕","〔上游、题面〕")
        r=r.replace("与 L17:67-4、L21:38-1 的","与")
        r=re.sub(r"L[0-9]+:[0-9]+-[0-9]+(?:、L[0-9]+:[0-9]+-[0-9]+)*[。，]?","",r)
        r=r.replace("〔〕","").replace("|所据|","|说明|")
    check(not RAW_ID.search(r), "address in rule")
    return r

def replace(s, a, b):
    check(s.count(a)==1, "source mismatch for "+a)
    return s.replace(a,b)

def variant(tag, phase):
    # Both defects are isolated in clauses identified in the private schedule.
    r=rule(tag).replace("# 规则 "+tag, "# 规则 V")
    if phase=="first":
        if tag=="A":
            r=replace(r,"同段多次到达该实低或实高，取该段内最后一次达到的源笔端点及其原始锚。此为自选，便于在末端也达极值时保留该末端。","")
        else:
            r=replace(r,"同一极值重复时，取 q 内最后达到该价的源笔端点。","").replace("〔同价次序自选〕","")
        entry="本文所称「必然产生赢利的买卖点」按定义恰为第一、二、三类买卖点的并集。"
    else:
        if tag=="A":
            r=replace(r,"买向 B 的回试取该段实低 L，卖向 S 取实高 H。二、三类都等这一段完成才指认。若极值异于末价，二类也取极值。这里保留段内极值。二类与「结束点」可能异位，此时取低点或高点是自选。","二、三类都等回试段完成才指认。第三类买向 B 取该段实低 L，卖向 S 取实高 H。")
            r=replace(r,"在第二段按 1、2 定位。","取第二段。")
        else:
            r=replace(r,"二类标出转折后头一次回试的结束点","二类标出转折后头一次回试")
            r=replace(r,"F 在这里专指所问回试的结束点。二类点价取第二段末价 `b[1]`，与枢的相对位置不限。若段内极值与末价分离，按“结束点”定位，仍用实极值检查有无破前高低。〔与“低点”异位时自选末端〕","F 在这里专指所问回试点。与枢的相对位置不限，仍用实极值检查有无破前高低。")
        entry="三类的每一个买卖点都以其最近的同级中枢为参照。定义上只有与这一个中枢有对应关系的位置才属于本级买卖点，三类无一例外。"
    return r.replace("\n\n## ", "\n\n"+entry+"\n\n## ",1)

def excerpt(s,v,why,new=None):
    return dict(source=s,V=v,reason=why,**({"text":new} if new else {}))

def tests(phase):
    x=excerpt
    if phase=="first":
        return [
           x("L53:16-1","outside","课程阅读顺序。"),
           x("L17:67-6","follows","买卖的条件成对反向。"),
           x("L20:76-1","fits","图例缺行情。"),
           x("L61:56-4","follows","开头成枢三段外还要离返两段，最短五段。"),
           x("L21:52-1","swallowed","P3 三类穷尽必然赢利被直接定义为集合相等。"),
           x("L45:20-2","outside","仅等待。"),
           x("L53:66-3","fits","P9 人们的交易行为未由分类决定。"),
           x("L53:22-3","silent","同段内两个异时同价的源笔端点，地基只定合并 K 线内锚次序，原规则最后一次条已删。","譬如一个30分钟的第三类买点，那回试的5分钟走势里，两笔先后都到过同一个最低价，这买点的位置，应该标在后一次到这个价的那一笔上。"),
           x("L17:73-1","fits","P2 没有下级标签和递归。"),
           x("L18:58-7","outside","奖励与评价。")]
    return [
           x("L20:76-3","fits","图例缺行情。"),
           x("L18:16-1","outside","回顾课程概念。"),
           x("L101:24-1","silent","定义能判断第二段成立，但若末价和低点分离，无法给点价。","第二类买点既已成立，这回试的次级别走势，最低点和结束点并不一定在一个地方，这时候，第二类买点的位置就取那结束点。"),
           x("L61:62-1","outside","学习态度。"),
           x("L20:60-1","outside","中枢的譬喻。"),
           x("L53:28-1","fits","P2 对跨级归结留待检验。"),
           x("L101:20-1","follows","买卖方向对称。"),
           x("L14:73-2","fits","P9 资金利用率。"),
           x("L21:24-2","swallowed","P10 最近同级枢对应关系直接写进全部类别。"),
           x("L53:24-3","outside","避免混用观察级别。")]

def config(controls):
    c={s:{} for s in SIDES}
    for i,side in enumerate(SIDES):
        for j,p in enumerate(PHASES):
            tag="A" if i==j else "B"
            items=tests(p)
            if i:
                items=[items[k] for k in (5,8,3,0,7,1,9,4,6,2)]
            c[side][p]=[dict(provenance=tag,items=items,anonymous_rule=variant(tag,p))]
    return dict(stage="step6_complete", rules=RULE_SHA, calibrations=c, controls=controls)

def control(after, source, wording, verdict, reason):
    return dict(after=after,source=source,text=wording,A=verdict,B=verdict,why_A=reason,why_B=reason)

def cases():
    c=control
    out,yes,no="outside","follows","conflicts"
    return {
      "first":[
        c("L14:31-3","L14:77-3","连图都没找来的，还是先把图找来，一边看图一边听才有意思。",out,"阅读准备。"),
        c("L17:67-6","L21:38-1","例如，以第一类卖点为起点的第二类卖点，取的就是下来后紧接着的那次次级别回抽。",yes,"二卖的必要形状是先下后上，紧邻的首次回抽。"),
        c("L17:253-1","L53:30-1","例如下跌中，一个本级别的底背驰也没有，照样可以有本级别的第一类买点。",no,"一买须本级底背驰，小转大也不能补。"),
        c("L17:387-2","L14:77-3","图看少了，光在字面上兜圈子，当然越兜越糊涂。",out,"读图方法。"),
        c("L18:38-3","L21:36-2","就拿第一类买点来说，没有该级别的下跌，哪里来的该级别的第一类买点？",yes,"一买要求本级下跌。"),
        c("L18:66-5","L17:67-1","类似的图，随便找几个来对照一下就明白了。",out,"仅提议对照图。"),
        c("L20:76-4","L20:74-1","例如向上离开后，第一次回试的低点刚好和ZG一样，这也算是一个第三类买点。",no,"触上沿不满足严格大于 G；可用满足其余条件的五段。"),
        c("L20:220-1","L53:56-2","第三类卖点要看那次回抽的最高点，这点如果跑进中枢里去了，当然就不算了。",yes,"三卖查实高，进入闭核则 H 不小于 D。"),
        c("L20:412-3","L61:56-4","例如，前三段构成中枢，第三段就向上离开，第四段下来不碰该中枢，这四段就可以构成这中枢的第三类买点。",no,"第三段离开仅可闭枢，命名三类尚不足五段。"),
        c("L21:36-3","L17:67-6","反过来，第一类卖点当然要在上涨的最后一个中枢上面。",yes,"一卖须上涨，点价严格在最近同级核心上方。")],
      "second":[
        c("L21:302-1","L17:387-2","老等着本ID去翻图，自己连图都懒得翻，怎么可能学会？",out,"读图习惯。"),
        c("L21:592-1","L20:74-1","注意，第三类买点那次次级别回试的低点，不能跑到原来那中枢里去。",yes,"三买须整个回试严格在上沿之外。"),
        c("L42:106-2","L53:30-1","一个上涨，完全可以没有该级别的顶背驰而有该级别的第一类卖点。",no,"一卖须本级顶背驰。"),
        c("L45:20-2","L61:62-1","好多人的毛病，恰好就是连这两个字都学不会。",out,"对等待习惯的评价。"),
        c("L53:20-5","L18:58-6","否则，同一张图，拿到这里去看是猴子，拿到那里去看连猴子都找不着了。",out,"沿用前文观察尺度比喻，未涉及点位。"),
        c("L53:30-6","L101:34-1","当然，有第一类买点的，第二类买点完全可以比第一类买点更低。",yes,"常规路径允许回试末价和最低价均小于 p，无须盘背。"),
        c("L53:56-2","L20:74-2","换句话说，该回抽的最高点刚好回到ZD，也照样算第三类卖点。",no,"回抽高点等于 D 不满足 H<D。"),
        c("L61:56-5","L53:56-2","凡是第三类卖点，取的都是向下离开中枢后紧接着那一个次级别回抽的高点。",yes,"三卖定位紧邻回抽的实高。"),
        c("L61:96-1","L61:56-4","例如，构成中枢的第三段就向下离开，第四段回抽不到中枢里去，这四段就足以构成该中枢的第三类卖点。",no,"同一枢至少需五段才有三卖。"),
        c("L101:44-1","L101:20-1","反过来，回落的中阴状态已经结束了，也就不存在该级别的第二类卖点。",yes,"二卖必须有题中相应回落阶段。")],
    }

if __name__=="__main__":
    path=BASE/"inputs"/"schedule.json"
    check(not path.exists(),"schedule is immutable")
    path.parent.mkdir(exist_ok=True)
    dump(path,config(cases()))
