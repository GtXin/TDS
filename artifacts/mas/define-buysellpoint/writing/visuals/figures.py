"""WX050 图稿。由本目录或移入备忘录同名图目录后重画，所需输入与环境见 record.md。"""
from pathlib import Path
import hashlib
import json
import os
import warnings
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent
CACHE = OUT / "cache"
CACHE.mkdir(exist_ok=True)
os.environ["MPLCONFIGDIR"] = str(CACHE)
os.environ["SOURCE_DATE_EPOCH"] = "0"

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, Polygon
import numpy as np
from PIL import Image
import pymupdf

# 版面以 pt 为单位，坐标原点在纸面左上方。纵向价差按线性比例换算。
W = 164 / 25.4 * 72
DPI = 508  # 20 像素 / mm
FONT = "PingFang SC"
INK, SLATE = "#192F43", "#455E70"
TEAL, OCHRE = "#00675E", "#944812"
STRIPE, PALE, RULE = "#E5F2EF", "#F0F4F6", "#B0C1C8"
BOUND, DIM = "#79A7A0", "#8094A1"
mpl.rcParams.update({"font.family": FONT, "font.weight": 500, "svg.fonttype": "path",
                     "svg.hashsalt": "wx050", "path.simplify": False, "axes.unicode_minus": False,
                     "lines.solid_capstyle": "round", "lines.dash_capstyle": "butt",
                     "lines.solid_joinstyle": "round", "figure.facecolor": "white"})
warnings.filterwarnings("error", message=r"Glyph .* missing from font.*")
for weight in (400, 500, 600):
    ft = fm.get_font(fm.findfont(fm.FontProperties(family=FONT, weight=weight), fallback_to_default=False))
    assert ft.family_name == FONT
REPORT = {"environment": {"font": FONT, "matplotlib": mpl.__version__, "numpy": np.__version__,
                           "width_mm": 164, "dpi": DPI}, "inputs": {}, "assets": {}}
BASE = next(p for p in OUT.parents if (p / "artifacts/mas/define-buysellpoint/inputs/real.json").is_file())
D = "artifacts/mas/define-buysellpoint/"
M = "artifacts/mas/memo022-zs/"

def load(filename):
    data = (BASE / filename).read_bytes()
    REPORT["inputs"][filename] = hashlib.sha256(data).hexdigest()
    return json.loads(data)

diag = load(D + "trials/diagnostics.json")
cases = diag["constructed"]

def core(prices, start=0):
    p = np.asarray(prices[start:start+4])
    assert len(p) == 4 and np.all(np.diff(p)[:-1] * np.diff(p)[1:] < 0)
    return max(np.minimum(p[:-1], p[1:])), min(np.maximum(p[:-1], p[1:]))

def check(prices, start, edge, exit_segment, origin=0, actual=None):
    """复算指定起段后首次满足严格回试的终段。题中实区间优先。"""
    p = np.array(prices)
    assert np.all(np.diff(p)[:-1] * np.diff(p)[1:] < 0)
    s = start - origin
    d, g = core(p, s)
    assert (d, g) == edge and d <= g
    def span(i):
        return (actual or {}).get(str(i), sorted(p[i:i+2]))
    found = None
    for e in range(s + 2, len(prices) - 2):
        a, b = span(e)
        lo, hi = span(e+1)
        if a <= g and b >= d:
            if (p[e] < p[e+1] and p[e+1] > g and lo > g) or \
               (p[e] > p[e+1] and p[e+1] < d and hi < d):
                found = e+origin
                break
    assert found == exit_segment, (prices, start, found, exit_segment)
    REPORT.setdefault("checks", []).append({"start": start, "origin": origin, "core": list(edge),
                                           "end_segment": found, "prices": list(prices),
                                           "actual": actual or {}})

class Page:
    def __init__(self, name, height):
        self.name, self.h = name, height
        self.fig = plt.figure(figsize=(W/72, height/72), dpi=216)
        self.ax = self.fig.add_axes((0, 0, 1, 1))
        self.ax.set(xlim=(0, W), ylim=(height, 0))
        self.ax.axis("off")
        self.texts = []

    def t(self, x, y, label, size=9.6, color=INK, align="center", weight=500, halo=False):
        txt = self.ax.text(x, y, str(label), ha=align, va="center", fontsize=size, weight=weight,
                           color=color, clip_on=False, zorder=10,
                           bbox=dict(boxstyle="square,pad=0.08", fc="white", ec="none") if halo else None)
        self.texts.append(txt)

    def line(self, x, y, a, b, color=INK, lw=1.35, ls="-", z=3):
        if ls == "-":
            self.ax.plot([x,a], [y,b], lw=lw, color=color, zorder=z)
            return
        # 部分 SVG 阅读器忽略 dasharray。按实际长度逐段画，保证虚线在印刷中可见。
        length = np.hypot(a-x,b-y)
        dash,gap = np.array(ls[1])*lw
        for start in np.arange(0,length,dash+gap):
            u = np.array([start,min(start+dash,length)])/length
            self.ax.plot(x+u*(a-x),y+u*(b-y),lw=lw,color=color,zorder=z,solid_capstyle="butt")

    def rect(self, x, y, w, h, color=STRIPE, z=0):
        self.ax.add_patch(Rectangle((x,y),w,h,fc=color,ec="none",zorder=z))

    def node(self, x, y, color=INK, mark="o", size=4.6, hollow=False):
        self.ax.plot(x,y, marker=mark, ms=size, mfc="white" if hollow else color,
                     mec=color, mew=1.35 if hollow else .65, zorder=7)

    def arrow(self, x, y, end, color=SLATE):
        self.line(x,y,end-2,y,color,.85)
        self.ax.add_patch(Polygon([[end-4.8,y-2.25],[end,y],[end-4.8,y+2.25]],color=color,lw=0))

    def band(self,x0,x1,y,d,g):
        self.rect(x0,y(g),x1-x0,y(d)-y(g))
        for k in (d,g): self.line(x0,y(k),x1,y(k),BOUND,.62,z=1)

    def bracket(self, a, b, y, label, color=SLATE):
        self.line(a,y,b,y,color,.7)
        for x in (a,b): self.line(x,y,x,y+3.3,color,.7)
        self.t((a+b)/2, y-7.3, label, 9.15, color)

    def chain(self, x, y, prices, start=0, colors=None, rings=(), squares=(), labels=None, offsets=None):
        cols, shifts = colors or {}, offsets or {}
        for k in range(start,len(prices)-1):
            self.line(x(k), y(prices[k]), x(k+1), y(prices[k+1]), cols.get(k,INK),
                      1.8 if k in cols else 1.45)
        for k in range(start,len(prices)):
            v = prices[k]
            c = cols.get(k-1, INK) if k>start else INK
            self.node(x(k),y(v),c,"s" if k in squares else "o",6 if k in rings else 4.3,k in rings)
            if labels is not None and k not in labels: continue
            prev = prices[k-1] if k>start else prices[k+1]
            dx,dy = shifts.get(k,(0,-10 if v>prev else 10))
            self.t(x(k)+dx,y(v)+dy,v,9.7,c,weight=600)

    def save(self):
        self.fig.canvas.draw()
        renderer = self.fig.canvas.get_renderer()
        boxes = []
        small = min(t.get_fontsize() for t in self.texts)
        assert small >= 8.5
        for t in self.texts:
            box = t.get_window_extent(renderer)
            assert self.fig.bbox.contains(*box.get_points()[0]) and self.fig.bbox.contains(*box.get_points()[1]), (self.name,t.get_text(),box)
            for p, prev in boxes:
                if box.overlaps(prev):
                    raise ValueError((self.name, t.get_text(), p.get_text()))
            boxes.append((t,box))
        svg, png = (OUT / (self.name + "." + ext) for ext in ("svg","png"))
        self.fig.savefig(svg, metadata={"Date": None})
        self.fig.savefig(png, dpi=DPI)
        tree = ET.parse(svg)
        assert not tree.findall(".//{*}image") and tree.findall(".//{*}path")
        with Image.open(png) as img:
            assert abs(img.width-3280)<=1 and min(img.info["dpi"])>500
            dims=list(img.size)
            img.resize((1290,round(img.height*1290/img.width)),Image.Resampling.LANCZOS).save(CACHE / png.name)
        with Image.open(png) as img: img.verify()
        with pymupdf.open(svg) as pdf:
            page=pdf[0]
            scale=1290/page.rect.width
            px=page.get_pixmap(matrix=pymupdf.Matrix(scale,scale),alpha=False)
            preview=Image.frombytes("RGB",(px.width,px.height),px.samples)
            preview.save(CACHE / (self.name + "-svg.png"))
        with Image.open(CACHE / png.name) as img:
            reference=img.convert("RGB").resize(preview.size)
            error=np.mean(np.abs(np.array(preview,dtype=float)-np.array(reference)))
            assert error < 4, (self.name,error)
        REPORT["assets"][self.name] = {"height_mm":round(self.h/72*25.4,2), "png_px":dims,
                                       "min_pt":small, "text_count":len(boxes),
                                      "preview_rgb_mean_abs_error":round(float(error),4),
                                      "sha256":{v.name:hashlib.sha256(v.read_bytes()).hexdigest() for v in (svg,png)}}
        plt.close(self.fig)

def position():
    p = Page("position",132)
    p.line(W/2,10,W/2,124,RULE,.55)
    for half,prices,extreme in [(0,[20,17,19,18],"实低"),(1,[10,13,11,12],"实高")]:
        a = half * W/2
        x = lambda i: a+18+i*45
        y = lambda v: 31+17*(max(prices)-v)
        p.t(a+5,9,"反弹" if half else "回落",10.6,INK,"left",600)
        p.t(a+223,9,"假设价位",9.1,SLATE,"right")
        p.chain(x,y,prices,rings=(1,),squares=(3,),labels=[0,2],offsets={0:(0,10 if half else -10)})
        p.node(x(1),y(prices[1]),TEAL,"o",6.5,True)
        p.t(x(1),y(prices[1])+(-11 if half else 11),f"{extreme} {prices[1]}",10.1,TEAL,weight=600)
        p.t(x(3)+9,y(prices[3]),f"末价 {prices[-1]}",9.8,INK,"left",600)
        p.arrow(x(0)-6,105,a+224)
        for i,label in enumerate(("段首 0","1","2","末端 3")):
            p.line(x(i),102,x(i),108,SLATE,.85)
            p.t(x(i),117,label,9.25,SLATE)
        p.t(a+196,93,"后段提供证据",9.2,SLATE)
    assert np.all(np.array([20,17,19,18])+np.array([10,13,11,12])==30)
    p.save()

def third():
    p = Page("third",248)
    x = lambda k: 92 + 64*k
    p.t(4,10,"点号",9.25,SLATE,"left")
    for k in range(6): p.t(x(k),10,k,9.25,SLATE)
    p.bracket(x(0),x(3),36,"成枢三段")
    p.bracket(x(3)+3,x(4)-2,36,"X[3] 离开")
    p.bracket(x(4)+2,x(5),36,"X[4] 回试")
    orig = cases["ordinary"]["prices"]
    for n, prices in enumerate([orig, [30-v for v in orig]]):
        d,g = [(13,16),(14,17)][n]
        check(prices,0,(d,g),3)
        y = lambda v: 59+101*n+8*(max(prices)-v)
        p.band(82,459,y,d,g)
        p.t(4,56+101*n,"三卖" if n else "三买",10.8,TEAL,"left",600)
        p.t(4,76+101*n,"核心",9.1,SLATE,"left")
        p.t(4,90+101*n,f"[{d}, {g}]",10,INK,"left",600)
        p.chain(x,y,prices,colors={3:SLATE,4:TEAL},rings=(5,),labels=range(5))
        p.t(x(5)+8,y(prices[5]),"13 < 14" if n else "17 > 16",10.1,TEAL,"left",600)
    p.line(4,142,460,142,RULE,.53)
    p.t(4,241,"假设价位",9.2,SLATE,"left")
    p.save()

def turns():
    p = Page("turns",169)
    p.t(4,9,"本级转折、背驰和中阴阶段由题给定",9.6,SLATE,"left")
    p.line(348,9,370,9,OCHRE,1.5,(0,(4,2.6)))
    p.t(377,9,"另换回试末价",9.45,OCHRE,"left")
    p.line(W/2,30,W/2,162,RULE,.55)
    for n,vals in enumerate(([8,12,9,7],[22,18,21,23])):
        a=n*W/2
        x=lambda k:a+37+67*k
        y=lambda v:47+13*((23 if n else 13)-v)
        side,edge=("卖",17) if n else ("买",13)
        p.t(a+5,28,side+"侧",10.6,INK,"left",600)
        p.line(a+5,y(edge),a+221,y(edge),BOUND,.85)
        p.t(a+221,y(edge)+(9 if n else -9),f"末枢{'上' if n else '下'}沿 {edge}",9.25,SLATE,"right")
        p.line(x(1),y(vals[1]),x(2),y(vals[3]),OCHRE,1.45,(0,(4,2.6)))
        p.chain(x,y,vals[:3],colors={1:TEAL},rings=(0,2),labels=[1],offsets={1:(0,-16 if n else 16)})
        p.node(x(2),y(vals[3]),OCHRE,"s",5,True)
        p.t(x(0),y(vals[0])+(-11 if n else 11),f"一{side} {vals[0]}",10,INK,weight=600)
        p.t(x(2)+10,y(vals[2]),f"二{side} {vals[2]}",10,TEAL,"left",600)
        p.t(x(2)+10,y(vals[3]),vals[3],10,OCHRE,"left",600)
        p.bracket(x(0),x(1)-2,160,"第一段")
        p.bracket(x(1)+2,x(2),160,"第二段")
    assert np.all(np.array([8,12,9,7])+np.array([22,18,21,23])==30)
    p.save()

def order():
    p=Page("order",130)
    x=lambda k:62+42*(k-66)
    p.t(4,9,"点号",9.35,SLATE,"left")
    for i in range(66,75):
        p.t(x(i),9,i,9.3,SLATE)
        p.line(x(i),19,x(i),111,PALE,.9,z=0)
    for n, (a, groups,end) in enumerate([
            (66,[(69,"三段成枢"),(70,"离开"),(71,"回试")],"三买"),
            (72,[(73,"下跌"),(74,"反弹")],"二卖"),
            (69,[(72,"三段成枢"),(73,"第四段"),(74,"第五段")],"三卖"),
            (70,[(72,"前两段"),(73,"第三段"),(74,"第四段")],"作者排除")]):
        y=29+24*n
        p.t(4,y,f"从 {a} 起",9.35,INK,"left",600)
        if n==1: p.t(x(72)-9,y,"72 转折",9.4,SLATE,"right")
        c = TEAL if n!=3 else OCHRE
        cur=a
        for i,(b,label) in enumerate(groups):
            shaded=(n in (0,2) and i==0 or n==3 and i<2)
            p.rect(x(cur)+.7,y-7.7,x(b)-x(cur)-1.4,15.4,STRIPE if shaded else PALE)
            p.t((x(cur)+x(b))/2,y,label,9.25,INK)
            p.line(x(cur),y-6.7,x(cur),y+6.7,SLATE,.85)
            cur=b
        p.node(x(cur),y,c,"o" if n!=3 else "s",5.4,True)
        p.t(x(cur)+9,y,end,9.9,c,"left",600)
    p.t(4,122,"每行单独计段。",9.25,SLATE,"left")
    p.save()

def bases():
    p=Page("bases",380)
    prices=cases["L61_prices"]
    assert prices == [16,11,17,10,22,18,24,10,15]
    x=lambda i:109+i*39.8
    p.t(4,9,"点号",9.3,SLATE,"left")
    for k in range(9): p.t(x(k),9,66+k,9.3,SLATE)
    for n,base in enumerate((66,69,70)):
        top=23+118*n
        rows=cases["L61_bases"][str(base)]["rows"]
        y=lambda v:top+32+4.42*(24-v)
        for row in rows:
            s,d,g,e,q=row["start"],*row["core"],row["terminal"],row["confirmation"]
            check(prices,s,(d,g),e,66)
            assert q==e+1 and row["point"]==q+1 and prices[q+1-66]==row["price"]
            p.band(x(s-66)-5,x(q-66+1)+14 if s!=66 else x(5)-12,y,d,g)
            p.bracket(x(s-66),x(s-63),top+13,f"核心 [{d}, {g}]")
        p.t(4,top+25,("从 66 顺推","另从 69 起","另从 70 起")[n],10.5,INK,"left",600)
        if n==0:
            p.t(4,top+45,"71 回试",9.55,TEAL,"left")
            p.t(4,top+61,"下一枢从 70 起",9.35,SLATE,"left")
        else:
            p.t(4,top+46,"72 至 73",9.6,SLATE,"left")
            p.t(4,top+62,"第四段" if n==1 else "第三段",10.3,TEAL,"left",600)
        if n==1:
            p.line(x(7),y(10),x(8),y(19),OCHRE,1.4,(0,(4,2.5)))
            p.node(x(8),y(19),OCHRE,"s",5,True)
            p.t(x(8)+7,y(19)-2,"19",9.7,OCHRE,"left",600)
            p.line(113,top+86,133,top+86,OCHRE,1.45,(0,(4,2.5)))
            p.t(139,top+86,"若 73 后反弹到 19",9.4,OCHRE,"left")
        cols={6:TEAL,7:TEAL}
        if n==0: cols.update({3:TEAL,4:TEAL})
        p.chain(x,y,prices,base-66,cols,(5,8) if n==0 else (8,),offsets={8:(13,0)})
        if n<2:p.line(4,top+113,460,top+113,RULE,.55)
    p.t(4,371,"假设价位",9.1,SLATE,"left")
    check(prices[:-1]+[19],69,(18,22),None,66)
    p.save()

def retry():
    p=Page("retry",150)
    vals=cases["retry"]["prices"]
    check(vals,0,(13,16),5)
    assert cases["retry"]["rows"][0]["attempts"]==[[3,"B",-1],[5,"B",2]]
    x=lambda k:80+47*k
    y=lambda v:52+7.6*(22-v)
    p.t(4,9,"点号",9.25,SLATE,"left")
    for i in range(8):p.t(x(i),9,i,9.2,SLATE)
    p.bracket(x(0),x(3),33,"成枢三段")
    p.bracket(x(3)+3,x(5)-1.5,33,"第一次离开与回试")
    p.bracket(x(5)+1.5,x(7),33,"第二次离开与回试")
    p.t(4,51,"假设价位",9.1,SLATE,"left")
    p.t(4,92,"核心",9.25,SLATE,"left")
    p.t(4,108,"[13, 16]",9.9,INK,"left",600)
    p.band(69,459,y,13,16)
    p.chain(x,y,vals,colors={4:OCHRE,6:TEAL},rings=(5,7),labels=[0,1,2,3,4,6])
    p.t(x(5),y(15)+9,"15",9.8,OCHRE,weight=600)
    p.t(x(7)+9,y(18),"18",9.8,TEAL,"left",600)
    p.save()

def touch():
    p=Page("touch",269)
    x=lambda k:86+51*k
    p.t(4,9,"课文点号",9.25,SLATE,"left")
    for i,letter in enumerate(("g₀","d₁","g₁","d₂","g₂","d₃","g₃")):
        p.t(x(i),9,letter,10,SLATE)
    p.bracket(x(0),x(3),34,"成枢三段")
    p.bracket(x(3)+3,x(4),34,"第四段")
    p.bracket(x(4)+3,x(5),34,"第五段")
    p.bracket(x(5)+3,x(6),34,"第六段")
    for n,vals in enumerate(([25,16,21,11,16,9,13],[25,16,21,11,15])):
        check(vals,0,(16,21),2 if n else 4)
        y=lambda v:56+122*n+4.6*(25-v)
        p.band(76,457 if not n else 343,y,16,21)
        p.t(4,y(24),"未到下沿" if n else "触及下沿",10,INK,"left",600)
        p.t(4,y(20),"核心",9.1,SLATE,"left")
        p.t(4,y(17),"[16, 21]",9.8,INK,"left",600)
        p.chain(x,y,vals,colors={3:TEAL} if n else {3:OCHRE,5:TEAL},
                rings=(4,) if n else (4,6),labels=[0,1,2,3] if n else [0,1,2,3,5])
        if n:
            p.t(x(4)+9,y(15),"15  三卖",10.25,TEAL,"left",600)
        else:
            p.t(x(4),y(16)-10,"16  震荡",9.9,OCHRE,weight=600)
            p.t(x(6)+9,y(13),"13  三卖",10.25,TEAL,"left",600)
            p.line(x(1),148,x(4),148,SLATE,.75)
            for k in (1,4):p.line(x(k),144,x(k),148,SLATE,.75)
            p.t((x(1)+x(4))/2,156,"另从 d₁ 起，三段只共有 16",9.15,SLATE)
    check([25,16,21,11,16],0,(16,21),None)
    check([25,16,21,11,16,9,13],1,(16,16),4)
    p.t(4,260,"假设价位",9.1,SLATE,"left")
    p.save()

def sequence():
    p=Page("sequence",190)
    p.t(4,10,"WX024",9.7,INK,"left",600)
    p.t(4,25,"所需次序",9.25,SLATE,"left")
    p.t(104,17,"末枢向下离开",9.9,INK,weight=600)
    p.arrow(143,17,169)
    p.t(249,17,"反弹全程低于下沿，回试结束",9.8,INK,weight=600)
    p.arrow(325,17,349)
    p.t(405,17,"底背驰候选点",9.9,INK,weight=600)
    p.line(4,39,460,39,RULE,.6)
    vals=cases["amended_prices"][-8:]
    assert vals==[21,12,16,13,15,8,20,17]
    check(vals,6,(13,16),11,6)
    assert cases["amended"]["rows"][1]["attempts"]==[[10,"S",-7],[11,"B",1]]
    x=lambda i:80+47*i
    y=lambda v:83+5.15*(21-v)
    p.t(4,54,"点号",9.25,SLATE,"left")
    for i in range(8):p.t(x(i),54,i+6,9.25,SLATE)
    p.t(4,82,"构造例",10.35,INK,"left",600)
    p.t(4,110,"核心",9.1,SLATE,"left")
    p.t(4,125,"[13, 16]",9.85,INK,"left",600)
    p.band(70,459,y,13,16)
    p.chain(x,y,vals,colors={4:OCHRE,5:TEAL,6:TEAL},rings=(7,),squares=(4,),
            labels=(0,1,2,3,5,6))
    p.t(x(4),y(15)-13,"补入 15",9.65,INK,weight=600)
    p.t(x(7)+9,y(17),"17",10,TEAL,"left",600)
    p.bracket(x(0),x(3),180,"成枢三段")
    p.bracket(x(4),x(5)-1.5,180,"向下离开")
    p.bracket(x(5)+1.5,x(6)-1.5,180,"穿过核心")
    p.bracket(x(6)+1.5,x(7),180,"回试")
    p.t(4,174,"假设价位",9.1,SLATE,"left")
    p.save()

def bar_range(page, data, x, y):
    """逐根绘制真实高低价。不插值、不跨越断点补 K 线。"""
    rows = np.array([v["x"] for v in data])
    assert np.all(np.diff(rows)==1)
    assert all(b["low"] <= min(b["open"],b["close"]) <= max(b["open"],b["close"]) <= b["high"] for b in data)
    page.ax.vlines(x(rows),y(np.array([v["low"] for v in data])),
                   y(np.array([v["high"] for v in data])),lw=.43,color="#A5B5BE",zorder=2)

def series(page, points, x, y, color, lw, z):
    xx,yy = np.array(points).T
    page.ax.plot(x(xx), y(yy), color=color,lw=lw,zorder=z)

def data_key(p, x, y):
    for k in (0,2,4,6):
        p.line(x+k,y-3-(k%3),x+k,y+2+(k%4),DIM,.65)
    p.t(x+12,y,"K 线高低价",9.1,SLATE,"left")
    p.line(x+74,y,x+90,y,"#677F91",.85)
    p.t(x+95,y,"笔",9.15,SLATE,"left")
    p.line(x+119,y,x+135,y,INK,1.65)
    p.node(x+127,y,INK,"o",3.55)
    p.t(x+140,y,"已确认线段",9.1,INK,"left")

def market(raw):
    tag,key = "bi-strong_xd-strong","strong/strong"
    full = load(M+"results.json")[tag]
    anchors = load(D+"inputs/anchors.json")[key]
    ranges = load(D+"inputs/real.json")[key]
    own = load(D+"trials/ownership.json")["details"][tag]
    segs = full["segments"][4:10]
    assert len({s["snapshot_id"] for s in segs})==1
    points = [(int(s["start_x"]),int(s["start_price"])) for s in segs]
    points.append((int(segs[-1]["end_x"]),int(segs[-1]["end_price"])))
    assert points==[(772,2616),(810,2655),(872,2549),(1063,2731),(1187,2613),(1539,2953),(1607,2820)]
    pens = full["pens"][segs[0]["source_start"]:segs[-1]["source_stop"]]
    assert len(pens)==40
    assert all(a[2:]==b[:2] for a,b in zip(pens,pens[1:]))
    knots = [b[:2] for b in pens]+[pens[-1][2:]]
    assert all(v in (raw[u]["low"],raw[u]["high"]) for u,v in knots)
    for i,s in enumerate(segs,4):
        a = anchors[i]
        vals = [s[k] for k in ("start_price","end_price","low","high")]
        assert vals==ranges[i]
        assert (a["i"],a["a"],a["b"])==(s["id"],s["start_x"],s["end_x"])
        assert raw[a["a"]]["utc"]==s["start_time"] and raw[a["b"]]["utc"]==s["end_time"]
        assert raw[a["confirmed"]]["utc"]==s["confirmed_at"]
        subset=full["pens"][s["source_start"]:s["source_stop"]]
        ends=[q[:2] for q in subset]+[subset[-1][2:]]
        assert ends[0]==[a["a"],vals[0]] and ends[-1]==[a["b"],vals[1]]
        assert [min(t[1] for t in ends),max(t[1] for t in ends)]==vals[2:]
        for attr,price in zip(("lo","hi"),vals[2:]):
            assert [t[0] for t in ends if t[1]==price]==a[attr]
    comp=[]
    for mode,s,d,g in [("022",4,2616,2655),("043B",5,2613,2655)]:
        row, = [t for t in own[mode] if t[0]==9]
        assert row == [9,"B",2820,s,d,g,10-s]
        assert (max(r[2] for r in ranges[s:s+3]),min(r[3] for r in ranges[s:s+3]))==(d,g)
        check([v for t,v in points],s,(d,g),8,4)
        comp.append([row[3],int(row[4]),int(row[5]),row[0]-1,row[0],int(row[2])])
    row, = [r for r in diag["snapshots"][key]["rows"] if r["start"]==4]
    assert row["anchors"]==[1607] and row["price"]==2820 and row["evidence"]==1814
    assert row["evidence"]==max(a["confirmed"] for a in anchors[4:10])
    assert raw[1607]["utc"]=="2025-02-13T01:00:00+00:00" and raw[1814]["utc"]=="2025-02-26T01:00:00+00:00"
    REPORT["market"] = {"anchors":points, "pen_count":len(pens), "rows":836,
                        "snapshot":segs[0]["snapshot_id"], "owner_columns":["s","D","G","e","q","L"],
                        "comparison":comp, "return_low":raw[1607], "evidence":raw[1814]}
    p = Page("market",323)
    p.t(4,9,"豆粕   dce:KQ.m@m   15 分钟",9.75,INK,"left",600)
    data_key(p,263,9)
    x=lambda i:45+(i-772)*396/835
    y=lambda v:46+(2950-v)*.389
    p.t(4,29,"原价",9.1,SLATE,"left")
    for k in range(2550,2951,100):
        p.line(37,y(k),449,y(k),"#D9E2E6",.48,z=0)
        p.t(30,y(k),k,9.05,SLATE,"right")
    p.line(37,220,449,220,RULE,.7)
    for i in (772,900,1050,1200,1350,1500,1607):
        p.line(x(i),220,x(i),223,RULE,.8)
        p.t(x(i),230,i,9.05,SLATE)
    p.t(449,245,"原始 K 线序号",9.25,SLATE,"right")
    bar_range(p,raw[772:1608],x,y)
    series(p,knots,x,y,"#657E91",.84,3)
    series(p,points[:5],x,y,INK,1.52,4)
    series(p,points[4:],x,y,TEAL,1.85,5)
    for k,(row,v) in enumerate(points):
        dx,dy=[(0,11),(0,-12),(0,11),(0,-15),(0,11),(0,-12),(-5,12)][k]
        c=TEAL if k>=5 else INK
        p.node(x(row),y(v),c,"o",5.8 if k==6 else 4.25,k==6)
        p.t(x(row)+dx,y(v)+dy,v,10.05,c,weight=600)
    p.t(340,141,"X[8] 向上离开",9.7,TEAL,weight=600)
    p.line(334,132,330,110,TEAL,.75)
    p.t(400,90,"X[9] 回试",9.7,TEAL,weight=600)
    p.line(423,89,432,86,TEAL,.75)
    xs=[7,124,192,249,311,371,452]
    p.line(4,255,460,255,SLATE,.8)
    p.line(4,275,460,275,RULE,.6)
    p.line(4,320,460,320,SLATE,.8)
    for line,items in enumerate([["取法","起段 s","下沿 D","上沿 G","离开 e","回试 q","回试最低价"],
                                  ["WX022",*comp[0]],["WX043 B",*comp[1]]]):
        for k,v in enumerate(items):
            c=(TEAL if k in (1,2) else INK) if line else SLATE
            p.t(xs[k],[265,286,307][line],v,9.4 if not line else 9.9,c,
                "right" if k else "left",600 if line and k in (1,2) else 500)
    p.save()

def replay(raw):
    t=load(D+"trials/trace.json")
    logpath=D+"trials/trace.log"
    data=(BASE/logpath).read_bytes()
    REPORT["inputs"][logpath]=hashlib.sha256(data).hexdigest()
    log=data.decode()
    for n in (730,744,745,1812,1815,10060):
        r=t[str(n)]
        assert f'{n} {r["last_bar"]} {len(r["segments"])} ' in log and raw[n-1]["utc"]==r["last_bar"]
    a,b=t["744"],t["745"]
    assert a["segments"][:3]==b["segments"] and len(a["segments"])==5 and len(b["segments"])==3
    assert a["closures"]==[["S",702,2699,[1,3,4,2766,2824,189,488,634,702],730,1]]
    assert b["closures"]==[] and a["knots"][:-1]==b["knots"][:-1]
    assert a["knots"][-2:]==[[216,719,2683],[219,727,2655]] and b["knots"][-1]==[223,741,2636]
    assert t["729"]["closures"]==[] and t["730"]["closures"][0][1:3]==[702,2699]
    assert all(c[1]!=1607 for c in t["1811"]["closures"])
    REPORT["cutoffs"]={}
    for n in (729,730,744,745,1811,1812,1813,1814,1815,10060):
        rec=t[str(n)]
        assert raw[n-1]["utc"]==rec["last_bar"]
        target=702 if n<1000 else 1607
        matches=[c for c in rec["closures"] if c[1]==target]
        assert len(matches)<=1
        REPORT["cutoffs"][str(n)]={"last_row":n-1,"last_utc":rec["last_bar"],
                                   "segments":len(rec["segments"]), "target":target,
                                   "point":matches[0][2] if matches else None,
                                   "evidence":matches[0][4] if matches else None}
    assert all(t[str(n)]["closures"][1][1:3]==[1607,2820] for n in (1812,1813,1814,1815,10060))
    assert [t[str(n)]["closures"][1][4] for n in (1812,1813,1814,1815,10060)]==[1811,1812,1812,1814,1814]
    for r in (a,b):
        assert [208,702,2699] in r["knots"]
        assert all(v in (raw[u]["low"],raw[u]["high"]) for _,u,v in r["knots"])
        for seg in r["segments"]:
            aa,bb,low,high,u,v,lo,hi,_e,s,q=seg
            ends=r["knots"][s:q+1]
            assert ends[0][1:]==[u,aa] and ends[-1][1:]==[v,bb]
            assert min(j[2] for j in ends)==low and max(j[2] for j in ends)==high
            assert lo==[j[1] for j in ends if j[2]==low] and hi==[j[1] for j in ends if j[2]==high]
    check([3116,2766,2824,2645,2699],1,(2766,2824),3,1)
    REPORT["replay"]={n:{"rows_inclusive":[189,int(n)-1],"counts":len(t[n]["segments"]),
                         "displayed_ranges":t[n]["segments"][1:], "tail_pen":t[n]["knots"][-2:],
                         "closures":t[n]["closures"]} for n in ("744","745")}
    p=Page("replay",271)
    p.t(4,10,"豆粕   15 分钟",9.75,INK,"left",600)
    p.t(124,10,"原价",9.2,SLATE,"left")
    data_key(p,263,10)
    x=lambda i:125+(i-189)*321/555
    for j,n in enumerate((744,745)):
        y=lambda v:40+j*105+.14*(3116-v)
        rec=t[str(n)]
        segs=rec["segments"][1:]
        points=[[s[4],s[0]] for s in segs]+[[segs[-1][5],segs[-1][1]]]
        assert points==[[189,3116],[441,2766],[488,2824],[634,2645],[702,2699]][:5-2*j]
        p.t(4,40+105*j,f"输入 {n} 根",10.6,INK,"left",600)
        p.t(4,58+105*j,f"确认到 X[{len(segs)}]",9.7,SLATE,"left")
        p.t(4,76+105*j,"三卖标记消失" if j else "三卖 2699",10.3,OCHRE if j else TEAL,"left",600)
        p.t(4,99+105*j,"末笔 719 → "+("741" if j else "727"),9.05,SLATE,"left")
        if j==0:
            p.band(x(189),x(719),y,2766,2824)
            p.t(137,98,"核心 [2766, 2824]",9.3,SLATE,"left")
        bar_range(p,raw[189:n],x,y)
        series(p,[v[1:] for v in rec["knots"] if v[1]>=189],x,y,"#6B8290",.86,3)
        series(p,points[:3],x,y,INK,1.64,4)
        if not j: series(p,points[2:],x,y,TEAL,1.84,5)
        for k,(r,v) in enumerate(points):
            c=TEAL if k>2 else INK
            dx,dy=[(0,-11),(-2,11),(0,-13),(0,11),(0,16)][k]
            p.node(x(r),y(v),c,"o",6 if k==4 else 4.3,k==4)
            p.t(x(r)+dx,y(v)+dy,int(v),9.6,c,weight=600)
        if j:
            p.t(x(702),y(2699)+16,"笔端 2699",9.4,SLATE,weight=600)
        p.line(x(702),y(2699)+10,x(702),y(2699)+5,SLATE,.75)
    p.line(4,126,460,126,RULE,.55)
    p.line(x(189),231,x(744),231,RULE,.7)
    for i in (189,315,441,488,563,634,702):
        p.line(x(i),231,x(i),234,RULE,.85)
        p.t(x(i),242,i,9.15,SLATE)
    p.t(452,260,"原始 K 线序号",9.3,SLATE,"right")
    p.save()

def main():
    for name,lo,endpoint,closed in [("ordinary",17,17,True),("inward",16,17,False),("interior",17,18,True)]:
        r=cases[name]
        assert r["prices"][-1]==endpoint and r["actual"].get("4",[endpoint,20])==[lo,20]
        assert r["rows"][0]["closed"]==closed
        check(r["prices"],0,(13,16),3 if closed else None,0,r["actual"])
        check([30-k for k in r["prices"]],0,(14,17),3 if closed else None,0,{"4":[10,30-lo]})
    position()
    third()
    turns()
    order()
    bases()
    retry()
    touch()
    sequence()
    prov=load("references/proj009data/provenance.json")
    assert prov["symbol"]=="dce:KQ.m@m" and prov["period"]=="15m"
    raw=load(M+"chart-source.json")["raw"]
    assert len(raw)==prov["row_count"]==10060 and all(v["x"]==i for i,v in enumerate(raw))
    market(raw)
    replay(raw)
    (OUT/"checks.json").write_text(json.dumps(REPORT,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(len(REPORT["checks"]),"组段链检查，",len(REPORT["assets"]),"幅图。")

if __name__ == "__main__":
    main()
