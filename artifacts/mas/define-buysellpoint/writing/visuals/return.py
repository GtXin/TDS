"""按四个截点画两张 WX050 回试图。仅读离线快照，复核选中笔端与原始 K 线。"""
import csv
import gzip
import hashlib
import json
import os
from pathlib import Path
import warnings
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "artifacts/mas/define-buysellpoint/inputs/events-direct.json.gz").is_file())
DATA = ROOT / "artifacts/mas/define-buysellpoint"
os.environ["MPLCONFIGDIR"] = str(HERE / "cache")
os.environ["SOURCE_DATE_EPOCH"] = "0"

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fonts
import numpy as np
from PIL import Image
import pymupdf

FONT = "PingFang SC"
WIDTH = 164 / 25.4 * 72
INK, SLATE, TEAL, OCHRE = "#192F43", "#455E70", "#00675E", "#944812"
RULE, GRID = "#B0C1C8", "#D9E2E6"
mpl.rcParams.update({"font.family":FONT, "font.weight":500, "svg.fonttype":"path", "svg.hashsalt":"wx050",
                     "path.simplify":False, "lines.solid_capstyle":"round", "lines.solid_joinstyle":"round",
                     "figure.facecolor":"white"})
warnings.filterwarnings("error",message=r"Glyph .* missing from font.*")
for w in (500,600):
    prop=fonts.FontProperties(family=FONT,weight=w)
    assert fonts.get_font(fonts.findfont(prop,fallback_to_default=False)).family_name == FONT

def read_json(path):
    with (gzip.open if path.suffix==".gz" else open)(path, "rt", encoding="utf-8") as file:
        return json.load(file)

def read_rows(name):
    with (DATA / "trials" / name).open("r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))

EVENTS=DATA/"inputs/events-direct.json.gz"
record=read_json(DATA/"inputs/event-checks.json")
assert hashlib.sha256(EVENTS.read_bytes()).hexdigest()==record["compressed_extra_sha256"]
stops=read_json(EVENTS)
fx=read_json(DATA/"inputs/prefixes.json.gz")["fx"]
raw=read_json(ROOT/"artifacts/mas/memo022-zs/chart-source.json")["raw"]
appeared=read_rows("appeared.csv")
visibility=read_json(DATA/"trials/visibility.json")["settings"]
changed_end=read_rows("changed-end.csv")
WEAK,STRONG="weak/weak","strong/strong"
assert len(raw)==10060 and all(row["x"]==i for i,row in enumerate(raw))

def points(n,mode,first,stop=None):
    """笔端序号 first 至 stop，末端也取。取当前截点的选路。"""
    snap=stops[str(n)]
    route=snap[mode.split("/")[0]]
    ids=route[first:stop+1 if stop is not None else None]
    nodes=[]
    for f in ids:
        value,k,first_n,last_n=fx[f]
        assert f < snap["nf"] and k < n and first_n <= n
        assert value in (raw[k]["low"],raw[k]["high"])
        nodes.append((k,int(value)))
    assert all(a[0]<b[0] for a,b in zip(nodes,nodes[1:]))
    assert all((a[1]-b[1])*(b[1]-c[1])<0 for a,b,c in zip(nodes,nodes[1:],nodes[2:]))
    return nodes

def segment(n,mode,i):
    seg=stops[str(n)][mode][i]
    a,b,lo,hi,u,v,lo_hits,hi_hits,ev,first,stop=seg
    knots=points(n,mode,first,stop)
    assert (knots[0],knots[-1])==((u,a),(v,b)) and stop-first==len(knots)-1
    assert min(t[1] for t in knots)==lo and max(t[1] for t in knots)==hi
    assert [k for k,p in knots if p==lo]==lo_hits and [k for k,p in knots if p==hi]==hi_hits
    assert ev < n
    return seg

def core(n,mode,s):
    spans=[segment(n,mode,i) for i in range(s,s+3)]
    return max(t[2] for t in spans), min(t[3] for t in spans)

def confirm(n,mode,s,e,q,expected):
    segs=stops[str(n)][mode]
    d,g=core(n,mode,s)
    assert q==e+1 and (d,g)==expected
    for i in range(s,q):
        assert segs[i][1]==segs[i+1][0] and segs[i][5]==segs[i+1][4]
        assert segs[i][10]==segs[i+1][9]
    eligible=[]
    for i in range(s+2,e+1):
        a,b,L,H,*_=segment(n,mode,i)
        _,_,lo,hi,*_=segment(n,mode,i+1)
        if L<=g and H>=d and ((a<b and b>g and lo>g) or (a>b and b<d and hi<d)):
            eligible.append(i)
    assert eligible==[e] and segs[q][2]>g
    value,seqa,seqb,low_at=segs[q][2],segs[q][4],segs[q][5],segs[q][6][0]
    proof=max(t[8] for t in segs[s:q+1])
    owner=[s,e,q,d,g,segs[s][4],segs[e][4],seqa,seqb]
    row,=[r for r in appeared if r["mode"]==mode and int(r["n"])==n and int(r["q"])==q]
    cols=("s","e","q","D","G","raw_s","raw_e","raw_q","raw_q_stop")
    assert [float(row[c]) for c in cols]==owner
    assert row["side"]=="B" and int(row["raw_point"])==low_at and float(row["price"])==value
    assert float(row["q_end"])==segs[q][1] and int(row["interior"])==(seqb!=low_at)
    assert row["bar_utc"]==raw[n-1]["utc"] and row["point_utc"]==raw[low_at]["utc"]
    assert int(row["evidence"])==proof and row["evidence_utc"]==raw[proof]["utc"]
    assert [n,["B",low_at,value],owner,proof] in visibility[mode]["first"]
    assert [mode,"appears"] in record["events"][str(n)]
    return int(proof)

def check():
    frames=(8109,8110,8198,8199,8249,8250)
    for n in frames:
        assert n in record["adjacent_lengths"]
        assert stops[str(n)][WEAK][62:66]==stops["8109"][WEAK][62:66]
        assert core(n,WEAK,62)==(2823,2847)
        assert segment(n,WEAK,65)[:6]==[2823,3000,2823,3000,7980,8008]
    assert len(stops["8109"][WEAK])==66
    for n,row,price,ev in [(8110,8060,2958,8109),(8198,8060,2958,8122),(8199,8145,2933,8198),
                            (8249,8145,2933,8207),(8250,8060,2958,8122)]:
        seg=segment(n,WEAK,66)
        assert seg[:9]==[3000,price,price,3000,8008,row,[row],[8008],ev]
        if n in (8110,8199,8250):
            assert confirm(n,WEAK,62,65,66,(2823,2847))==ev
    assert raw[8014]["high"]==3001
    assert segment(8250,WEAK,67)[:9]==[2958,3034,2933,3034,8060,8206,[8145],[8206],8249]
    assert [r["at_n"] for r in visibility[WEAK]["losses"] if r["at_n"] in (8199,8250)]==[8199,8250]
    assert len(stops["8198"][STRONG])==41
    assert segment(8199,STRONG,41)==[3204,2933,2823,3204,7593,8145,[7980],[7593],8198,350,389]
    assert confirm(8199,STRONG,36,40,41,(2736,2789))==8198
    assert segment(8249,STRONG,41)[5]==8145 and segment(8250,STRONG,41)[5:7]==[7980,[7980]]
    row,=[r for r in changed_end if r["mode"]==STRONG and r["n"]=="8250"]
    assert [int(row[k]) for k in ("raw_point","old_end","new_end")]==[7980,8145,7980]
    print("复核弱笔弱线段 6 个截点、强笔强线段 4 个截点，4 条出现记录与两次替换。")

class Canvas:
    """图上坐标单位为 pt，原点在左上。"""
    def __init__(self,name,height):
        self.name,self.height=name,height
        self.fig=plt.figure(figsize=(WIDTH/72,height/72),dpi=216)
        self.ax=self.fig.add_axes((0,0,1,1))
        self.ax.set(xlim=(0,WIDTH),ylim=(height,0))
        self.ax.axis("off")
        self.words=[]

    def text(self,x,y,txt,sz=9.55,c=INK,align="center",w=500):
        self.words.append(self.ax.text(x,y,str(txt),ha=align,va="center",fontsize=sz,color=c,weight=w,zorder=10))

    def line(self,x0,y0,x1,y1,c=RULE,lw=.6,z=0):
        self.ax.plot([x0,x1],[y0,y1],color=c,lw=lw,zorder=z)

    def marker(self,x,y,c=INK,s=4.4,ring=False,shape="o"):
        self.ax.plot([x],[y],marker=shape,ms=s,mec=c,mfc="white" if ring else c,mew=1.3 if ring else .6,zorder=7)

    def pens(self,path,x,y,c,lw,z):
        xx,yy=np.asarray(path).T
        self.ax.plot(x(xx),y(yy),lw=lw,color=c,zorder=z)

    def save(self):
        self.fig.canvas.draw()
        renderer=self.fig.canvas.get_renderer()
        boxes=[]
        for t in self.words:
            b=t.get_window_extent(renderer)
            assert t.get_fontsize()>=9.05
            assert all(self.fig.bbox.contains(*pt) for pt in b.get_points()), t.get_text()
            for box,name in boxes:assert not b.overlaps(box),(t.get_text(),name)
            boxes.append((b,t.get_text()))
        png=HERE/(self.name+".png")
        svg=HERE/(self.name+".svg")
        self.fig.savefig(png,dpi=508)
        self.fig.savefig(svg,metadata={"Date":None})
        plt.close(self.fig)
        xml=ET.parse(svg)
        assert xml.findall(".//{*}path") and not xml.findall(".//{*}image")
        with pymupdf.open(svg) as doc:
            page=doc[0]
            sc=1290/page.rect.width
            pix=page.get_pixmap(matrix=pymupdf.Matrix(sc,sc),alpha=False)
            view=Image.frombytes("RGB",(pix.width,pix.height),pix.samples)
        with Image.open(png) as img:
            assert img.width==3280 and min(img.info["dpi"])>500
            ref=img.convert("RGB").resize(view.size,Image.Resampling.LANCZOS)
            diff=np.mean(abs(np.array(ref,dtype=float)-np.array(view)))
            assert diff<4
            print(self.name,img.size,round(self.height*25.4/72,2),"mm，预览 RGB 平均绝对误差",round(float(diff),3))
        print(svg.name,hashlib.sha256(svg.read_bytes()).hexdigest())
        print(png.name,hashlib.sha256(png.read_bytes()).hexdigest())

def changed():
    p=Canvas("changed",267)
    x=lambda k:104+(k-8008)*1.104
    p.text(4,10,"弱笔、弱线段",9.75,INK,"left",600)
    p.text(82,10,"核心 [2823, 2847]",9.35,SLATE,"left")
    p.line(223,10,243,10,TEAL,1.75)
    p.text(249,10,"回试段 X[66] 内的笔",9.35,INK,"left")
    p.line(370,10,390,10,"#7A8D9D",.85)
    p.text(396,10,"其余笔",9.35,SLATE,"left")
    p.line(4,23,460,23)
    p.text(47,34,"输入根数",9.2,SLATE,"right")
    p.text(455,34,"最晚证据行",9.2,SLATE,"right")
    for k in (8008,8060,8145,8206):
        p.text(x(k),34,f"行 {k}",9.15,SLATE)
    for j,n in enumerate((8109,8110,8199,8250)):
        frame=stops[str(n)][WEAK]
        t=59+j*52
        y=lambda v:t+.337*(3000-v)
        p.text(47,t+7,n,10.4,INK,"right",600)
        p.text(x(8008)-8,t,3000,9.55,INK,"right")
        for k in (8008,8060,8145,8206):
            if k > n-1: continue
            p.line(x(k),t-11,x(k),t+24,GRID,.48)
        path=points(n,WEAK,frame[65][10])
        p.pens(path,x,y,"#788C9B",.85,3)
        p.marker(x(8008),y(3000),INK,4.3)
        if n==8109:
            p.text(x(8145),t+7,"X[66] 尚未确认",9.6,SLATE,"left")
            p.text(455,t+7,"—",10,SLATE,"right")
        else:
            seg=frame[66]
            knots=points(n,WEAK,*seg[-2:])
            p.pens(knots,x,y,TEAL,1.8,4)
            end,low=seg[5],int(seg[2])
            p.marker(x(end),y(low),TEAL,5.7,True)
            p.text(x(end),y(low)+(8 if n==8199 else 10),low,10,TEAL,w=600)
            p.text(455,t+7,seg[8],9.85,INK,"right")
        if n==8250:
            p.marker(x(8145),y(2933),OCHRE,4.4,True,"s")
            p.text(x(8145),y(2933)+11,"2933 属于 X[67]",9.25,OCHRE)
        if j!=3:p.line(4,t+38,460,t+38,GRID,.55)
    p.text(4,260,"X[65] 从 2823 升至 3000",9.15,SLATE,"left")
    p.text(455,260,"横轴按原始 K 线序号等距排列",9.15,SLATE,"right")
    p.save()

def interior():
    p=Canvas("interior",251)
    n=8199
    seg=stops[str(n)][STRONG][41]
    path=points(n,STRONG,*seg[-2:])
    a,b,low,high,u,v,hit,_,proof,*_=seg
    assert len(path)==40 and hit==[7980]
    p.text(4,10,"强笔、强线段",9.75,INK,"left",600)
    p.text(84,10,"输入 8199 根",9.4,SLATE,"left")
    p.text(159,10,"X[41] 回试",9.65,INK,"left",600)
    for i in (0,2,4,6):
        p.line(289+i,6-i%3,289+i,13+i%4,"#718798",.75)
    p.text(301,10,"K 线高低价",9.25,SLATE,"left")
    p.line(372,10,391,10,INK,1.35)
    p.text(397,10,"笔",9.25,INK,"left")
    x=lambda k:46+(k-u)*393/(v-u)
    y=lambda value:47+(3204-value)*.35
    p.text(4,29,"原价",9.2,SLATE,"left")
    for level in (3200,3100,3000,2900):
        p.line(37,y(level),452,y(level),GRID,.52)
        p.text(29,y(level),level,9.05,SLATE,"right")
    p.line(37,y(2789),452,y(2789),TEAL,.75)
    p.text(29,y(2789),2789,9.05,TEAL,"right")
    p.text(47,y(2789)-9,"核心上沿",9.3,TEAL,"left")
    rows=raw[u:v+1]
    assert len(rows)==553
    assert min(bar["low"] for bar in rows)==low and max(bar["high"] for bar in rows)==high
    assert all(bar["low"]<=min(bar["open"],bar["close"])<=max(bar["open"],bar["close"])<=bar["high"] for bar in rows)
    p.ax.vlines(x(np.arange(u,v+1)), y(np.array([bar["low"] for bar in rows])),
                y(np.array([bar["high"] for bar in rows])),lw=.6,color="#A4B7C1",zorder=2)
    p.pens(path,x,y,INK,1.32,4)
    p.marker(x(u),y(a),INK,4.65)
    p.text(x(u)+8,y(a)-12,"起价 3204",9.9,INK,w=600)
    p.marker(x(v),y(b),OCHRE,5.6,True,"s")
    p.text(x(v)+10,y(b)+19,"末价 2933",10,OCHRE,"right",600)
    p.marker(x(hit[0]),y(low),TEAL,6.1,True)
    p.line(x(hit[0])+5,y(low),x(hit[0])+17,y(low),TEAL,.8,4)
    p.text(x(hit[0])+21,y(low),"实低 2823",10.2,TEAL,"left",600)
    p.line(37,209,452,209,RULE,.68)
    for k in (7593,7700,7800,7900,7980,8060,8145):
        p.line(x(k),209,x(k),212,RULE,.8)
        p.text(x(k),219,k,9.05,TEAL if k==7980 else OCHRE if k==8145 else SLATE,
               w=600 if k in (7980,8145) else 500)
    p.text(4,241,"最晚证据在行 8198",9.2,SLATE,"left")
    p.text(452,241,"原始 K 线序号",9.2,SLATE,"right")
    p.save()

if __name__=="__main__":
    check()
    changed()
    interior()
