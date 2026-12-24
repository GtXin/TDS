"""Set the trials before the proposals. The driver scores only the answer list on each prefix."""
from common import base,make,dump,root
import csv,json
def build():
    rows=[]
    normal={15:8,39:4}
    def add(k,expected,source,note,p=base[:11],wt=normal,extra=None,width=4):
        x=make(p,width,wt,extra)
        rows.append(dict(id=k,expected=expected,source=source,note=note,prices=p,**x))
    add('C01',[],'L37:18','仅一枢',base[:5],{})
    add('C02',[],'L37:20','第二枢刚形成',base[:8],{})
    add('C03',[],'L37:20','看见离开，尚无回试',base[:9],{15:8})
    add('C04',[],'L37:20 + ground','回试恰好触边，未证实离开',base[:9]+[18.5,21])
    add('C05',['wait'],'query','严格分离，余量为正，下一段未知',base[:10],{15:8})
    add('C06',['yes'],'L24:24 L37:22 + query','构造上涨同向创新高，给定同向柱为 8 与 4')
    add('C07',['no'],'L24:24 + query','两段同向柱恰等',wt={15:8,39:8})
    add('C08',['no'],'L24:24 + query','后一段强',wt={15:8,39:9})
    add('C09',['no'],'L37:22','平前高',base[:10]+[20.5])
    add('C10',['no'],'L37:22','未过前高',base[:10]+[20])
    add('C11',['no'],'L37:18 + ground','两枢外围仅触边',base[:5]+[15]+base[6:11])
    add('C12',['no'],'L37:18 + ground','两枢外围重叠',base[:5]+[14.5]+base[6:11])
    add('C13',['no'],'L37:18 + query','向上移后向下离开',base[:8]+[18,12,15,10])
    add('C14',['yes'],'L24:24 L37:22 + query','高低、权重同时反射',[40-z for z in base[:11]],{15:-8,39:-4})
    add('C15',['no'],'L37:22','下跌平前低',[40-z for z in base[:10]+[20.5]],{15:-8,39:-4})
    add('C16',['yes'],'L24:24 + query','离开段有异色柱，不作抵减',wt={15:8,35:2,36:-9,39:3})
    add('C17',['no'],'L24:24 + query','逆向柱不能抵去过强的同向柱',wt={15:8,35:6,36:-9,39:3})
    add('C18',['no'],'L24:24 + query','进入和离开全零',wt={})
    add('C19',['no'],'query','确认时已用完全部余量',base[:10],{15:8,31:8})
    add('C20',['no'],'query','未给下一段，进入为零',base[:10],{})
    add('C21',['yes'],'query','读到新中枢不重写旧问题',base)
    add('C22',['no'],'query','段内实高超过末价',extra={9:[19,22]})
    add('C23',['no'],'query','先前离开段内部已有更高价格',extra={7:[17,22]})
    add('C24',['yes'],'query','末柱计入，同向柱4',wt={15:8,40:4})
    add('C25',['no'],'query','末柱计入，恰好等于8',wt={15:8,40:8})
    add('C26',['no'],'query','续接不创新高，即使同向柱小',base[:10]+[19.25])
    add('D01',None,'geometry','加长每段至24柱，同一收盘序列，两种切法',wt=None,width=24)
    add('D02',None,'geometry','将每段缩短到4柱，重算EMA',wt=None)
    add('D03',None,'geometry','左切点柱上有质量，实测左开右闭',wt={12:8,15:2,39:3})
    add('D04',None,'geometry','X第一柱决定强弱',wt={15:8,29:7,39:4})
    add('D05',None,'geometry','Z离开段从核外向上，内部触核，缺矩形右边',p=base[:4]+[18,16,19.5,18.25]+base[8:11],extra={6:[17.5,19.5],7:[17,20.5]})
    add('D06',None,'geometry','P右边缺交点，真实范围来自内部',p=[14,11,15,14.5]+base[4:11],extra={2:[13,15],3:[13,19]})
    add('D07',None,'geometry','24柱镜像',p=[40-z for z in base[:11]],wt=None,width=24)
    add('D08',None,'geometry','不只一次创新高',p=base[:11]+[20.8,22,21.5,23])
    add('D09',None,'geometry','确认时先看两种计量余额',p=base[:10],wt=None,width=24)
    add('D10',None,'geometry','完整回试，进入段从前枢第三段离开',p=[8,14,11,19,16,18.5,17,20.5,19,21],wt=None,width=24)
    return rows

if __name__=='__main__':
    rows=build()
    with (root/'cases.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k:v if type(v)==str else json.dumps(v,separators=(',',':')) for k,v in r.items()})
            print(r['id'],[(z['s'],z['e'],z['q'],z['left'],z['right']) for z in r['centers']])
