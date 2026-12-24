"""Pre-registered inputs. Neither the two candidate programs nor their rules enter this file."""
from hashlib import sha256
from pathlib import Path
from random import Random
from collections import Counter
from itertools import pairwise
import csv
import json

D=Path(__file__).resolve().parent
SEED=20261224050
B,S="B","S"
CASES=[]

def pack(a):
    return json.dumps(a,separators=(",",":"),ensure_ascii=False)

def make(prices,extra=None):
    x=[]
    for i,(a,b) in enumerate(pairwise(prices)):
        assert a!=b and (not x or (a-b)*(x[-1][0]-x[-1][1])<0),(prices,i)
        lo,hi=(extra or {}).get(i,(min(a,b),max(a,b)))
        assert lo<=min(a,b)<=max(a,b)<=hi
        x.append([a,b,lo,hi])
    return x

def third(id,side,path,s,e,answer,source,why,extra=None,rank="check"):
    x=make(path,extra)
    assert 0<=s<=e-2 and e<len(x)
    CASES.append([id,rank,3,side,path[0],pack(x),s,e,"",answer,source,why])

def cond(id,side,path,answer,source,why,extra=None,rank="check",**overrides):
    kind=1 if len(path)==1 else 2
    f=dict(trend="down" if side==B else "up",core=[13,16],ended=True,div=side,
           change="none",phase=True,osc=False)
    f.update(overrides)
    assert len(path)==1 or len(path)>=3
    CASES.append([id,rank,kind,side,path[0],pack(make(path,extra)),"","",pack(f),
                  answer,source,why])

def fixed():
    CASES.clear()
    b=[18,12,16,13,20,17]
    s=[12,18,14,17,10,13]
    a=[16,11,17,10,22,18,24,10,15] # 66..74
    t="L20:74-1"
    u="L20:74-2"
    v="L20:76-4"
    w="L61:56-4"
    m="L21:40-2"
    l="L101:24-3"
    k="L53:30-4"
    third("T01",B,b,0,3,"Y@17",t,"离开后首段低点严格高于上沿")
    third("T02",S,s,0,3,"Y@13",u,"反向，首段高点严格低于下沿")
    third("T03",S,b,0,3,"N",u,"同一离开换问卖向")
    third("T04",B,b[:-1]+[15],0,3,"N",t,"回试进入核心")
    third("T05",S,s[:-1]+[15],0,3,"N",u,"回抽进入核心")
    third("T06",B,b[:-1]+[16],0,3,"N|Y@16",t,"只碰上沿。等号待决",rank="open")
    third("T07",S,s[:-1]+[14],0,3,"N|Y@14",u,"只碰下沿。等号待决",rank="open")
    third("T08",B,b[:-1],0,3,"P","自拟，T01/T04","已有合向离开，缺紧邻回试")
    third("T09",S,s[:-1],0,3,"P","自拟，T02/T05","镜像待定")
    third("T10",S,b[:-1],0,3,"N","自拟，T03","方向已错，后续不能救")
    third("T11",B,[16,12,18,16,20,17],0,3,"Y@17","自拟，ground 4","前三段只交于 16，末两段独立")
    third("T12",B,[18,12,23,20,25,22],0,3,"N","自拟，ground 4","所问起段没有三段共同价")
    third("T13",B,b,0,3,"N",t,"实低为 15，单看末价 17 会误报",{4:[15,20]})
    third("T14",B,b[:-1]+[18],0,3,"Y@17",t,"实低 17，末价 18，以第三类的低点为对照",{4:[17,20]})
    third("T15",S,s[:-1]+[12],0,3,"Y@13",u,"实高 13，末价 12",{4:[10,13]})
    third("T16",B,b+[24,19],0,5,"N",v,"已闭合，不能再给同一枢第二次三买")
    third("T17",B,b[:-1]+[15,22,18],0,5,"Y@18|N",v,"上次进核。这是第一次成功，非第一次离开",rank="open")
    third("T18",B,b[:-1]+[16,22,18],0,5,"Y@18|N",v,"上次触边，再走一次",rank="open")
    third("T19",B,[10,16,12,20,17],0,2,"N",w,"第 3 段兼离开，按五段原句不足。与上游比较")
    third("T20",S,[25,16,21,11,15],0,2,"N",w,"四段镜像，按五段原句不足")
    third("T21",B,[18,12,16,13,16],0,3,"N","自拟，ground 4","末价未越上沿，不发待定")
    third("T22",B,[18,12,16,13,22,19,24],0,4,"N","自拟，ground 4","指定离开候选段向下，实区间触核，末段向上",{4:[15,22]})
    third("T23",B,b+[24,19],1,3,"N","自拟，ground 4","重叠的另一组三段不在这一次扫描表内")
    third("T24",B,[18,12,16,13,20,15,22,18],0,3,"N",t,"不可跳过第一次回试去借后来的 18")
    third("T25",B,[18,12,16,13,20,17],0,3,"N|Y@16",t,"恰触核的内部低点，末价未碰",{4:[16,20]},rank="open")
    third("T26",B,[10,16,12,20],0,2,"N",w,"已有三段而无回试，按五段原句已可否")
    third("T27",B,[18,12,16,13,20,15,22],0,5,"N|P",v,"二次离开未见回试，视首次口径而异",rank="open")
    third("T28",S,[10,16,12,20,17,22,11,15],2,5,"N","自拟，ground 4","早于接续左端，前枢的离开段不能起下一枢")
    third("T29",S,[10,16,12,20,17,22,11,15],3,5,"N",w,"前枢关闭后从 3 起，第三段若兼离开，仍少独立一段")
    third("H71",B,a,0,3,"Y@18","L61:40-5","第 66 点起，指第 71 点。数字自拟")
    third("H74a",S,a,3,6,"Y@15","L61:56-5","第 66 点起同时索取第 69 点起的枢，检验全表能否容纳这一归属",rank="owner")
    third("H74b",S,a,4,6,"N","L61:56-3","第 66 点起，作者排除第 70 点起的枢")
    third("H74c",S,a[3:],0,3,"Y@15","L61:56-5","另从第 69 点起问。原题指认的位置")
    third("H74d",S,a[4:],0,2,"N","L61:56-3","单从第 70 点起也只有四段")
    third("H74e",S,a[3:-1],0,3,"P","自拟，H74c","离开已见，末段未给")
    third("H74f",S,a[3:-1]+[19],0,3,"N","自拟，H74c","多给一段反弹到核内")
    third("C23",B,[21,12,16,13,15,8,11,7,20,17],0,7,"N",v,"先前下离开是否已把此枢结束，指定后段重问同枢")
    third("C24",B,[21,12,16,13,15,8,20,17],0,5,"Y@17|N",m,"从低点一步跨过旧枢再试。此处没有给出一买证据",rank="open")
    third("C25",B,[18,12,16,13,20,17],0,3,"Y@17",t,"价 17 重现时问点价，另附 synthetic-anchors.json",rank="anchors")
    cond("F01",B,[8],"Y@8","L17:67-3,L21:36-2,L53:30-1","已给下跌、结束、下方、本级底背驰")
    cond("F02",S,[22],"Y@22","L21:52-1,L53:30-1","已给上涨及镜像事实")
    cond("F03",B,[8],"N","L53:30-6","小转大，没有本级底背驰",div="none",change=B)
    cond("F04",S,[22],"N","L53:30-6","反向小转大",div="none",change=S)
    cond("F05",B,[8],"N","L21:36-1,L53:30-1","单枢盘整且无本级趋势背驰",trend="range",div="none")
    cond("F06",B,[8],"M","自拟，ground 6","裸低点，缺全部结构证据",trend=None,ended=None,core=None,div=None,change=None,phase=None,osc=None)
    cond("F07",B,[8],"N","L17:67-3","还在下跌中，未结束也无背驰",ended=False,div="none")
    cond("F08",B,[8],"M|Y@8","L53:30-1,L17:67-3","明示本级底背驰，未交代结束",rank="open",ended=None)
    cond("F09",S,[8],"N","L53:30-1","给底背驰，反问卖点",trend="down",div=B)
    cond("F10",B,[8],"N|Y@8","L101:44-1","结束后的阶段解释另有争议",phase=False,rank="open")
    cond("S01",B,[8,20,17],"Y@17",m,"已给常规前提，一步过枢再回试")
    cond("S02",S,[24,10,15],"Y@15","L61:56-1,L101:20-1","只借 72 到 74 的形状，另给二卖的同层前提",core=[18,22])
    cond("S03",B,[8,13,7],"Y@7","L101:34-1","回试跌破起价，已给盘整背驰",osc=True)
    cond("S04",B,[8,13,7],"Y@7|N","L101:34-1,L53:30-4","越过前低且明示无盘整背驰，原句的一般是否必要",rank="open")
    cond("S05",S,[22,16,23],"Y@23","L101:20-1,L101:34-1","回抽越过前高，有盘整背驰",osc=True)
    cond("S06",B,[8,13,8],"Y@8","L101:24-3,L53:30-4","同价不同时，按未创新低推，非原文逐价判例")
    cond("S07",B,[8,15,10],"Y@10","L21:38-2","二买在中枢下")
    cond("S08",B,[8,18,14],"Y@14","L21:38-2","二买在中枢内")
    cond("S09",B,[8,20,18],"Y@17|Y@18","L21:38-1,L101:24-1","实低 17，末价 18",{1:[17,20]},rank="open")
    cond("S10",S,[22,12,16],"Y@17|Y@16","L21:38-1,L101:24-1","实高与结束点分离",{1:[12,17]},rank="open")
    cond("S11",S,[22,12,18],"Y@18",k,"明示小转大且本级无一卖，未创新高",div="none",change=S)
    cond("S12",B,[8,15,9],"Y@9",k,"镜像小转大",div="none",change=B)
    cond("S13",B,[8,15,7],"Y@7",k,"小转大后更低且给定盘整背驰",div="none",change=B,osc=True)
    cond("S14",B,[8,15,7],"N|Y@7",k,"小转大后更低且无盘整背驰",div="none",change=B,rank="open")
    cond("S15",B,[8,15,10,18,14],"N|Y@14","L101:42-2,L53:34-2","仅给较迟回试。另有二三之间的震荡买点时才涉及借称",rank="open")
    cond("S16",B,[8,15,9],"M","自拟，ground 6","只给价格路线，缺全部结构证据",trend=None,ended=None,core=None,div=None,change=None,phase=None,osc=None)
    cond("S17",B,[8,6,7],"N",l,"低点后次序倒置")
    cond("S18",B,[8,15,9],"N","L101:44-1","题给回升中阴已过",phase=False)
    cond("S19",B,[8,15,9],"N|M|Y@9",k,"无已给一类，也未证小转大，普通低点能否起算",div="none",change=None,rank="open")
    cond("S20",S,[22,15,19],"Y@19","L101:20-1","通常二卖")
    cond("S21",B,[8,15,9],"N|Y@9",k,"明示既无本级背驰也非小转大，普通低点能否起算",div="none",change="none",rank="open")
    cond("S22",S,[22,16,22],"Y@22","L101:20-1,L53:30-4","平高但位置不同，按未创新高推，非原文逐价判例")
    for no,flag in enumerate((True,False,None)):
        cond("S"+str(23+no),B,[8,15,9],"Y@7|Y@9|N|M","L53:30-4,L101:24-1","小转大，回试末价较高而段内破低，盘背三种事实",
             {1:[7,15]},rank="open",div="none",change=B,osc=flag)
        cond("S"+str(26+no),S,[22,15,21],"Y@23|Y@21|N|M","L53:30-4,L101:24-1","小转大，回抽末价较低而段内破高，盘背三种事实",
             {1:[15,23]},rank="open",div="none",change=S,osc=flag)
    for case,side,pp in [("F11",B,13),("F12",B,14),("F13",S,16)]:
        cond(case,side,[pp],"N","L21:36-2,L21:52-1","故意把转折给在核心边上或里面，检查同层位置限制，尚未证明前提相容",rank="probe")
    fields="id rank kind side p x s e facts answer source explanation".split()
    assert len(set(r[0] for r in CASES))==len(CASES)
    with (D/"cases.csv").open("w",newline="") as f:
        wri=csv.writer(f,lineterminator="\n")
        wri.writerow(fields)
        wri.writerows(CASES)
    print("cases",len(CASES),Counter(r[1] for r in CASES))

if __name__=="__main__":
    fixed()
