"""Keeper only. B rehearsal materials must remain in the restricted folder."""
import csv
from pathlib import Path
from random import Random

K = Path(__file__).resolve().parent
P = K / "rehearsal"
P.mkdir(exist_ok=True)
rng = Random("seal." + (K / "coding.seed").read_text())

def write(f, fields, rows):
    with f.open("w", newline="", encoding="utf-8") as stream:
        w = csv.writer(stream, lineterminator="\n")
        w.writerow(fields.split())
        w.writerows(rows)

def exercise(n, prompt, items):
    assert len(items)==10 and {x[0] for x in items} >= {"swallowed","silent"}
    rng.shuffle(items)
    text = [f"# B 独立练习 {n}", "", prompt, "",
            "只按本页的范围、规则和命题表逐条独立判读。交回 token,verdict,reason 三列，每个编号一行。", ""]
    keys=[]
    for i,(v,t) in enumerate(items, 1):
        token=f"Q{n}{i:02d}"
        text.append(f"- {token}　{t}")
        keys.append((token,v))
    (P/f"check{n}.md").write_text("\n".join(text)+"\n")
    write(K/f"seal.check{n}.key.csv", "token verdict", keys)

exercise(1, """范围为从给定起点判断开头三段是否已经形成最低层中枢并确定核心。各段方向交替且已经确认，端点为实际极值。

试用规则规定，未齐三段不能形成。前三段齐时，令 d 为三低中的最高值，g 为三高中的最低值。若 d<g 则形成，核心为 [d,g]。若 d>g 则未形成。另规定只有含中枢者才称为完成的走势。

待检验命题仅有一条。每个完成的走势都含中枢。""", [
    ("swallowed","每个完成的走势都含中枢。"),
    ("silent","从10到19到6到10的三段已经形成一个核心为单价10的中枢。"),
    ("follows","从10到19到12到20的头三段核心为[12,19]。"),
    ("conflicts","从10到19到12到20的头三段核心为[10,20]。"),
    ("follows","从10到19到6到8的头三段尚未形成中枢。"),
    ("conflicts","前三段从10到19到6到8已经形成中枢。"),
    ("outside","做作业应当先独立思考。"),
    ("outside","周末休市。"),
    ("follows","只有一段时还没有形成中枢。"),
    ("conflicts","只要已经有两段且有一截重叠，就已经形成中枢。"),
])
exercise(2, """范围为给定已形成中枢的核心 [d,g]，其中 d<g，判断其后紧接的第一条已确认线段是否确认中枢结束。该段实区间为 [l,h]，l<h。

试用规则规定，若 l>g 或 h<d，则确认结束。若 l<g 且 h>d，则此次不确认。另规定已纳入九段的一律算作已经形成高级别中枢。

待检验命题仅有一条。已纳入九段必然形成高级别中枢。以下价格例均取核心 [10,15]。""", [
    ("swallowed","已纳入九段必然形成高级别中枢。"),
    ("silent","紧接一段的区间为[15,20]，本段不确认结束。"),
    ("follows","紧接一段的区间为[16,20]，本段确认结束。"),
    ("follows","紧接一段的区间为[7,9]，本段确认结束。"),
    ("conflicts","紧接一段的区间为[12,19]，本段确认结束。"),
    ("conflicts","紧接一段的区间为[17,22]，本段不确认结束。"),
    ("follows","紧接一段的区间为[12,14]，本段不确认结束。"),
    ("outside","节日前要留意交易时间的变化。"),
    ("outside","资金不能全部压在一只股票上。"),
    ("outside","复盘时要好好休息。"),
])

rows=list(csv.DictReader((K/'sealed.csv').open()))
original=[r for r in rows if r["voice"]=="reply"]
assert len(original)==46
# One 10-control packet, split at a context boundary to repeat the checks.
probes={
 4: ('L18:24-1','follows','开头走完的三段只要有一截共同价格，就够形成中枢了。'),
 9: ('L54:31-2','conflicts','从起点看，走完头两段就已经构成一个中枢，完全用不着有第三段。'),
 11:('L17:499-1','outside','你先自己把这几道功课想清楚，多问不如多看。'),
 16:('L17:373-2','conflicts','譬如一开始三段从8到15，再到11，最后到19，端点就是高低点，中枢是8到19。'),
 19:('L54:31-2','follows','一共才走完两段，当然还没有形成中枢。'),
 25:('L42:36-2','outside','整天听股评，还不如自己找图来研究一下。'),
 30:('L17:373-2','follows','例如从最初的20到11到17到8，各段的端点就是高低点，头三段中枢就是11到17。'),
 33:('L18:24-1','conflicts','从头算那三段虽然完全没有共同的价位，也一定构成一个中枢。'),
 36:('L33:120-1','outside','板块轮动是常事，今天不动的以后也可以走好。'),
 43:('L54:31-5','follows','开头三段构成的中枢是10元至14元，紧接一段最低正好14元，最高18元，还是触及中枢的震荡。'),
}
tokens=set()
def token():
    while True:
        t=f"S{rng.randrange(100000,1000000)}"
        if t not in tokens:
            tokens.add(t)
            return t
count=0
packets=[[],[]]
keys=[[],[]]
for row in rows:
    idx=int(count>=22)
    t=token()
    packets[idx].append((t,row['voice'],row['text']))
    keys[idx].append((t,row['voice'],row['id'],'',''))
    if row['voice']!='reply':continue
    count+=1
    if count in probes:
        source,verdict,text=probes[count]
        t=token()
        packets[idx].append((t,'reply',text))
        keys[idx].append((t,'reply','',source,verdict))
assert [x[2] for x in keys[0]+keys[1] if x[2]]==[x['id'] for x in rows]
for i,(packet,key) in enumerate(zip(packets,keys),1):
    assert sum(bool(x[-1]) for x in key)==5
    write(P/f'part{i}.csv','token voice text',packet)
    write(K/f'seal.part{i}.key.csv','token voice id source verdict',key)
    print(i,len(packet),sum(r[1]=='reply' for r in packet))
