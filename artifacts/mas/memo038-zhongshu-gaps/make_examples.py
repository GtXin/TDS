import sys
sys.path[:0]=['/home/user/TDS/src','/home/user/TDS']
from datetime import datetime, timedelta, timezone
from chanlab.algo.xianduan import recognize
from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
plt.rcParams['font.sans-serif']=['WenQuanYi Zen Hei']; plt.rcParams['axes.unicode_minus']=False
OUT='/mnt/project-files/memo022-vs-original/'
T0=datetime(2026,1,1,tzinfo=timezone.utc)

def expand(E, r1=0.3, r2=0.2):
    P=[E[0]]
    n=len(E)-1
    for k in range(n):
        a,b=E[k],E[k+1]; d=b-a; sg=1 if d>0 else -1
        m=min(abs(d), abs(E[k+2]-b)) if k+1<n else abs(d)
        if k>0: m=min(m,abs(a-E[k-1]))
        p1=b-sg*r1*m; p2=p1-sg*r2*m
        P+=[round(p1,4), round(p2,4), b]
    return P

def build(E):
    P=expand(E)
    want=[(3*k,3*k+3) for k in range(len(E)-1)]
    got={}
    for mode in ('strong','weak'):
        r=recognize(P,mode)
        segs=list(r['confirmed'])+list(r['tail'])
        assert segs==want, (mode,segs)
        got[mode]=(len(r['confirmed']),len(r['tail']))
    segs=[]
    nconf=got['strong'][0]
    for k,(a,b) in enumerate(want[:nconf]):
        ps=P[a:b+1]
        segs.append(Segment(k,'ex',a,b,float(a),float(b),T0+timedelta(minutes=a),T0+timedelta(minutes=b),
            ps[0],ps[-1],min(ps),max(ps),1 if ps[-1]>ps[0] else -1,T0+timedelta(minutes=b+3)))
    res=scan_zhongshus(segs)
    return P,segs,res,got

def plot(name,title,E,P,res,orig_boxes,notes,c022,corig,cite,ylim=None,c022pos=None):
    fig=plt.figure(figsize=(11,8.6),dpi=160)
    ax=fig.add_axes([0.08,0.31,0.9,0.62])
    tx=fig.add_axes([0.03,0.01,0.94,0.24]); tx.axis('off')
    ax.plot(range(len(P)),P,color='#c8c8c8',lw=0.9,label='笔（每段3笔）')
    xs=[3*k for k in range(len(E))]
    ax.plot(xs,E,color='#222222',lw=2.2,marker='o',ms=5,label='线段')
    for k,(x,y) in enumerate(zip(xs,E)):
        up = (k>0 and E[k]>E[k-1]) or (k==0 and E[1]<E[0])
        ax.annotate(f'{y:g}',(x,y),textcoords='offset points',xytext=(0,9 if up else -17),ha='center',fontsize=12,fontweight='bold')
    for k in range(len(E)-1):
        ax.text((xs[k]+xs[k+1])/2, (E[k]+E[k+1])/2, f's{k}', fontsize=11, color='#555555',ha='center',va='center',
                bbox=dict(boxstyle='round,pad=0.15',fc='white',ec='#999999',lw=0.5))
    for i,c in enumerate(res.centers):
        x0=3*c.start; x1=3*(c.terminal+1) if c.terminal is not None else 3*(c.observed_stop+1)
        h=c.high-c.low
        if h>0: ax.add_patch(Rectangle((x0,c.low),x1-x0,h,fill=True,fc='#1f77b4',alpha=0.20,ec='#1f77b4',lw=2))
        else: ax.plot([x0,x1],[c.low,c.low],color='#1f77b4',lw=4,alpha=0.8)
        lx,ly=c022pos[i] if c022pos else (x0+0.2,c.high)
        ax.text(lx,ly,f'022中枢{i+1} [D,G]=[{c.low:g},{c.high:g}]',color='#1f77b4',fontsize=11,va='center',fontweight='bold',zorder=6,
                bbox=dict(boxstyle='round,pad=0.2',fc='white',ec='#1f77b4',lw=0.8))
    for (x0,x1,lo,hi,lab,(lx,ly)) in orig_boxes:
        ax.add_patch(Rectangle((x0,lo),x1-x0,max(hi-lo,0.001),fill=False,ec='#d62728',lw=2.2,ls='--'))
        ax.text(lx,ly,lab,color='#d62728',fontsize=11,va='center',fontweight='bold',zorder=6,
                bbox=dict(boxstyle='round,pad=0.2',fc='white',ec='#d62728',lw=0.8))
    for (x,y,txt,dx,dy) in notes:
        ax.annotate(txt,(x,y),xytext=(dx,dy),textcoords='offset points',fontsize=11,color='#b00000',
                    bbox=dict(boxstyle='round,pad=0.3',fc='#fff4e5',ec='#b00000'),
                    arrowprops=dict(arrowstyle='-|>',color='#b00000',lw=1.8))
    ax.set_title(title,fontsize=16,fontweight='bold',pad=10)
    ax.set_xlabel('笔端点序号',fontsize=10); ax.set_ylabel('价格',fontsize=11)
    lo,hi=min(E),max(E); sp=hi-lo
    ax.set_ylim(*(ylim if ylim else (lo-0.12*sp, hi+0.35*sp)))
    ax.legend(handles=[Line2D([0],[0],color='#222222',lw=2.2,marker='o',label='线段'),
        Line2D([0],[0],color='#c8c8c8',lw=1,label='笔（每段3笔）'),
        Rectangle((0,0),1,1,fc='#1f77b4',alpha=0.2,ec='#1f77b4',label='memo022 中枢'),
        Rectangle((0,0),1,1,fill=False,ec='#d62728',ls='--',lw=2,label='原文读法')],loc='upper left',fontsize=10,ncol=2)
    ax.grid(alpha=0.25)
    tx.text(0.0,0.97,'memo022 结论：',fontsize=13,fontweight='bold',color='#1f77b4',va='top')
    tx.text(0.17,0.97,c022,fontsize=12.5,va='top',wrap=True)
    tx.text(0.0,0.62,'原文结论：',fontsize=13,fontweight='bold',color='#d62728',va='top')
    tx.text(0.17,0.62,corig,fontsize=12.5,va='top',wrap=True)
    tx.text(0.0,0.20,'出处：',fontsize=12,fontweight='bold',va='top')
    tx.text(0.17,0.20,cite,fontsize=11.5,va='top',color='#444444',wrap=True)
    fig.savefig(OUT+name); plt.close(fig)

def report(tag,E,res,got):
    print('==',tag,'segments(strong,weak)=',got)
    for c in res.centers:
        print('  center start',c.start,'terminal',c.terminal,'core',(c.low,c.high),'closed',c.closed)

# 1 start direction
E1=[0,30,5,20,15,22,8,13,-5,2,-3]
P,s_,r,g=build(E1); report('ex1',E1,r,g)
plot('01_起算段方向.png','差异1：中枢从哪一段算起',E1,P,r,
     [(3,18,15,20,'原文 s1–s3（下上下）[ZD,ZG]=[15,20]',(3.4,25))],
     [(18,8,'s5 跌到 8：\n022：8 > D=5，仍在中枢内\n原文：8 < 15，向下离开',40,-10),
      (21,13,'s6 反弹到 13 < 15\n原文：未返回 → 第三类卖点',40,40)],
     '取最早成立的 s0–s2（含进入段 s0），核心 [5,20]；s5、s6 都在区间内，中枢延续到 s7。',
     '上升中的中枢从高点算起，是“下上下”s1–s3，核心 [15,20]；s5 下破 15、s6 反弹 13 不回，\n第三类卖点，中枢在 s4 结束。',
     '025.md:244（作者答疑“当然是从高点开始算起，自然就是下上下的”）；020.md:62–66（回升／回调两种形成）；022 第23行',c022pos=[(1,6.5)])
# 2 GG/DD
E2=[18,12,16,13,30,15,35,20,26,21,40,30,34]
P,s_,r,g=build(E2); report('ex2',E2,r,g)
plot('02_波动区间重叠_扩展.png','差异2：没有 GG/DD，波动重叠也算两个中枢',E2,P,r,
     [(0,18,12,30,'前中枢波动 [DD,GG]=[12,30]',(0.5,28.5)),(18,30,20,35,'后中枢波动 [DD,GG]=[20,35]',(18.5,33.5))],
     [(12,30,'前 GG = 30',-120,25),(21,20,'后 DD = 20 < 前 GG = 30\n波动区间重叠',30,-60)],
     '只比核心：[13,16] 与 [21,26] 不重叠，得到两个依次上移的中枢，可当作上涨。',
     '后ZD 21 > 前ZG 16，但后DD 20 ≤ 前GG 30：中心定理二判为形成更高级别中枢（扩展），\n不是上涨。',
     '020.md:36（趋势中前后中枢“包括任何瞬间波动之间”都不能重叠）、58（级别延续定理二）、72（中心定理二）；022 第11–35行无此规则',c022pos=[(0.5,17.3),(18.5,27.5)])
# 3 nine segments
E3=[25,14,20,15,19,14.5,19.5,15.5,18.5,14,20,15,19.2,15.2,30,24,28]
P,s_,r,g=build(E3); report('ex3',E3,r,g)
plot('03_延伸九段升级.png','差异3：中枢延伸到 9 段以上不升级',E3,P,r,
     [(3,30,15,20,'原文：s1–s9 共 9 段 → 高一级别中枢',(4,11.6))],
     [(30,20,'从 s1 数到 s9 已满 9 段',40,35),(42,30,'s13 离开，s14 不回\n022 才关闭中枢',-200,0)],
     '只要回抽都回到 [15,20] 就同级别延续：一个中枢包含 s0–s13 共 14 段，级别不变。',
     '围绕中枢延伸出 9 段，应按高一级别中枢处理（例：9段延伸形成5分钟中枢）。\n注意 020.md:48–50 说单纯延伸不升级，原文自身有张力。',
     '036.md:24（“m30<9，否则就会变成周的中枢”）；080.md:466（作者答“当然是5分钟走势”）；\n099.md:37；022 第24行',c022pos=[(0.5,23)],ylim=(10.5,35))
# 4 touch ZG
E4=[10,20,15,18,15,22,18,25,21,24,19]
P,s_,r,g=build(E4); report('ex4',E4,r,g)
plot('04_回抽触边.png','差异4：回抽低点正好等于 ZG',E4,P,r,
     [(3,15,15,18,'原文 [ZD,ZG]=[15,18]（与022相同）',(3.5,13.0))],
     [(18,18,'s5 回抽低点 18 = ZG = G\n022：触边算返回，中枢继续\n原文：不跌破 ZG → 第三类买点',30,-75)],
     '“触边仍算返回”，s5 不算离开，中枢延续到 s6，s7 低点 21 > 18 才关闭。',
     's4 向上离开，s5 回试低点不跌破 ZG（等于也不算跌破）→ 第三类买点，中枢在 s4 结束。\n但中心定理一用“有重叠”，按闭区间触边又算重叠，原文在等号上自身不一致。',
     '020.md:74（第三类买点“低点不跌破ZG”）；020.md:70（中心定理一“有重叠”）；022 第19、24行',c022pos=[(0.5,19)])
# 5 zero height
E5=[10,18,6,10,4,8,3]
P,s_,r,g=build(E5); report('ex5',E5,r,g)
plot('05_零高度中枢.png','差异5（原文未定）：零高度中枢',E5,P,r,[],
     [(4.5,10,'s0=[10,18]，s1=[6,18]，s2=[6,10]\n三段只在价格 10 一点相交',40,50)],
     'D = G = 10 也承认中枢，矩形退化为水平线；s3 下破、s4 不回，中枢关闭。',
     '中枢是三段“重叠的部分”，没有说只有一个价格点算不算重叠。这是 022 自己的选择，\n不是与原文冲突。',
     '017.md:45、018.md:24（中枢定义）；022 第16、19行（允许零高度、闭区间）',ylim=(1,22),c022pos=[(0.5,11)])
