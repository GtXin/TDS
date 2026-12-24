"""Keeper only. Deterministic after random seed registration. Coded rows retain source order."""
import csv
from pathlib import Path
from hashlib import sha256
import secrets
from random import Random

K=Path(__file__).resolve().parent
R=K.with_name('define-zhongshu-043')
P=R/'trials'/'packets'
P.mkdir(exist_ok=True)
S=K/'coding.seed'
if not S.exists():
    S.write_text(secrets.token_hex(32))
rng=Random(S.read_text())
def write(f,fields,rows):
    with f.open('w',newline='',encoding='utf-8') as stream:
        w=csv.writer(stream,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)

def exercise(n,prompt,tests):
    out=[f'# 独立练习 {n}', '',prompt, '',
         '本页为人造练习。只按本页给出的规则、范围和命题表逐条判读。每句独立。交回 token,verdict,reason 三列，每个编号一行。','']
    keys=[]
    assert len(tests)==10
    rng.shuffle(tests)
    for i,(v,t) in enumerate(tests,1):
        token=f'C{n}{i:02d}'
        out.append(f'- {token}　{t}')
        keys.append((token,v))
    (P/f'check{n}.md').write_text('\n'.join(out)+'\n')
    write(K/f'check{n}.key.csv','token verdict',keys)

exercise(1,'''范围为判断一个交易日是否算作“强日”。每条记录给出开盘价、收盘价和成交量相对昨日的变化，价格与昨日成交量均为正。

试拟规则规定，成交量没有增加，一律不算强日。成交量增加时，收高于开算强日，收低于开不算强日。

待检验命题仅有一条。所有强日的成交量都比昨日大。''',[
    ('swallowed','所有强日的成交量都比昨日大。'),
    ('silent','今天开盘和收盘均为12元，成交量增加了10%，应当算作强日。'),
    ('follows','今天开10元收11元，成交量比昨日增加一倍，算作强日。'),
    ('conflicts','成交量下跌一半，开5元收7元的这天算强日。'),
    ('outside','看盘时要注意休息。'),
    ('follows','今天成交量没有变化，开盘10元，收盘11元，不算强日。'),
    ('outside','复核数据时应当留下原始记录。'),
    ('conflicts','成交量增加、开12元收8元的一天算强日。'),
    ('follows','只要收低于开，不管成交量如何都不算强日。'),
    ('outside','交易所的开市时间可能调整。'),
])
exercise(2,'''范围为判断一个已成立的区间是否在下一根完成的价格柱结束。区间下界严格小于上界。输入为上下界、该柱收盘价和当日是否周五。

试拟规则规定，周五一律不结束。其他日子，收盘价高于上界时结束，落在含两端的区间内时不结束。

待检验命题仅有一条。区间结束的日子都在周五以外。''',[
    ('swallowed','区间结束的日子都在周五以外。'),
    ('silent','周二区间从10至15元，收盘仅8元，区间结束。'),
    ('follows','周四区间从10至15元，收盘16元，区间结束。'),
    ('conflicts','周五区间从5至8元，收盘9元，区间结束。'),
    ('outside','日线图的颜色可以改变。'),
    ('follows','收盘落在区间内部的那根价格柱不会令区间结束。'),
    ('outside','周一成交比较清淡。'),
    ('conflicts','周一区间从10至15元，收盘15元，区间已经结束。'),
    ('follows','周五收在区间下方也不会令区间结束。'),
    ('outside','午休时可离开屏幕。'),
])

source=R/'sentences.csv'
assert sha256(source.read_bytes()).hexdigest()=='5536e2eaef914fa2c6e6945e769639dbf82d0fb6c40adfeb51c9f03ff426507f'
rows=list(csv.DictReader(source.open()))
authors=[r for r in rows if r['voice'] in ('body','reply')]
author_ids={x['id'] for x in authors}
assert len(author_ids)==1225
# Each position is an ordinal among original author rows. Source IDs refer to
# the model sentence used to build the alteration, not its placement.
probes=[
(45, 'L18:24-1','follows','就从头数，前三段都走完了，三段有一截共同的价格区间，这就有了一个中枢。'),
(94, 'L54:31-2','conflicts','从起点算，到现在总共只走完了两段，虽然第三段还没走，但这两段已经构成一个中枢。'),
(149,'L17:373-2','follows','譬如一开始的三段，最高最低都在端点，8元到18元，18元到12元，12元到24元，中枢就在12元到18元之间。'),
(201,'L17:499-1','outside','各位做功课要把特例也想一想，不要急着交卷。'),
(284,'L17:373-2','conflicts','比如从头开始，8元到18元，再回到12元，然后涨到24元，以端点为各段高低点，这头三段构成的中枢区间就是8元到24元。'),
(335,'L18:24-1','conflicts','缠中说禅走势中枢的构成，头三段完全没有共同的价位，也一样可以算这三段构成了一个中枢。'),
(389,'L42:36-2','outside','有些人一天到晚只知道夸自己的股票，亏了也不出声。'),
(452,'L54:31-2','follows','显然，从头走到这里一共才两段，不可能已经形成中枢。'),
(535,'L33:120-1','outside','板块轮动很正常，今天军工，明天又可以是别的。'),
(591,'L17:373-2','follows','例如从20元到10元到16元再到7元，高低点都在端点，开头这三段的重叠区间即中枢是10元到16元。'),
(632,'L54:31-2','follows','从起点起一共只完成第一段，连第二段都没有，当然谈不上已经形成中枢。'),
(696,'L17:373-2','conflicts','起头三段从20到10再到16最后到7，以端点为高低点，其所形成的中枢区间就是7到20。'),
(767,'L42:36-2','outside','有些人喜欢在市场里听故事，真叫他去做反而没有兴趣了。'),
(841,'L18:24-2','follows','自最初的起点数，头三段走完，有一段共同的价格区间，便可以确定一个中枢了。'),
(901,'L54:31-2','conflicts','只从原点开始算，走完第一段就已经有第一个中枢了，无须再等第二、三段。'),
(980,'L17:373-2','follows','我们就从10元开始，先上到20元，再下到13元，再上到24元，高低点就是各段端点，这三个连续的线段形成的中枢区间为13元到20元。'),
(1020,'L17:499-1','outside','做作业不要总想着先看看别人的答案。'),
(1081,'L18:24-1','conflicts','起初这三个连续线段即使有一段共同的价格区间，也绝对不可能单靠这三段形成一个中枢。'),
(1138,'L17:373-2','conflicts','例如一开始从20到15，再从15到18，最后从18到10，高低点都在各段端点，中枢区间就是10到15。'),
(1184,'L83:55-1','outside','希望大家假期好好休息，过节就不要再去想股票了。'),
]
assert all(ref in author_ids for _,ref,_,_ in probes)
# Place at line boundaries so that multi-voice fragments stay adjacent.
def prefix(r):return r['id'].split('-')[0]
where={}
for ordinal,ref,v,t in probes:
    pos=rows.index(authors[ordinal-1])
    while pos+1<len(rows) and prefix(rows[pos+1])==prefix(rows[pos]):pos+=1
    assert pos not in where
    where[pos]=(ref,v,t,authors[ordinal-1]['voice'])
# Complete the final original source line before the midpoint exercise.
cut=rows.index(authors[611])
while cut+1<len(rows) and prefix(rows[cut+1])==prefix(rows[cut]):cut+=1
known=set()
def token():
    while True:
        t=f'T{rng.randrange(100000,1000000)}'
        if t not in known:
            known.add(t)
            return t
all_ids=[]
for part,(start,end) in enumerate(((0,cut+1),(cut+1,len(rows))),1):
    packet=[];key=[]
    for pos in range(start,end):
        r=rows[pos]
        t=token()
        packet.append((t,r['voice'],r['text']))
        key.append((t,r['voice'],r['id'],'',''))
        all_ids.append(r['id'])
        if pos in where:
            ref,v,s,voice=where[pos]
            t=token()
            packet.append((t,voice,s))
            key.append((t,voice,'',ref,v))
    assert sum(bool(r[4]) for r in key)==10
    assert all(r[1] in ('body','reply') for r in key if r[4])
    assert len(packet)==len(key)
    assert not any(r['id'] in str(packet) for r in rows)
    write(P/f'part{part}.csv','token voice text',packet)
    write(K/f'part{part}.key.csv','token voice id source verdict',key)
    print(part,'total',len(packet),'rows to judge',sum(v in ('body','reply') for t,v,s in packet))
assert all_ids==[r['id'] for r in rows]
assert len(known)==1886
