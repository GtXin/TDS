"""WX050 导读树。按草稿标题顺序逐项核验，再画主干和分支。"""
from pathlib import Path
import hashlib
import os
import re
import warnings
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
MEMO = HERE.parent / "memoWX_050_Chan_buysellpoint.md"
os.environ["MPLCONFIGDIR"] = str(HERE / "cache")
os.environ["SOURCE_DATE_EPOCH"] = "0"

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Polygon
import numpy as np
from PIL import Image
import pymupdf

ROOT = "一个点所据的转折和中枢"
# 每节一组。依次为原题、交给下一节的内容、右侧分支。
# 最末三级标题为空时，直接说明该节所做的事。
ROWS = [
    ("000 — 范围", "要查的那次回试", [
        ("000-a — 读图次序", "从一次回试开始，查明依据和确认时刻"),
    ]),
    ("001 — 三类买卖点", "转折或中枢的位置", [
        ("001.a — 线段的三个时刻", "分清极值、段末和确认的时刻"),
        ("001.b — 第三类与中枢", "从中枢查离开和回试，找第三类"),
        ("001.c — 第一类与第二类", "在转折处查一类，再数两段查二类"),
        ("001.d — 74 的两项依据", "从 72 和 69 分别数到 74，查两项依据"),
    ]),
    ("002 — 判定", "甲乙两案的答复", [
        ("002.a — 问项和答复", "一次只问一类，分清待定和缺项"),
        ("002.b — 计算次序", "固定级别和左端，依次找中枢"),
        ("002.c — 第三类的判定树", "先看哪一段离开，再查紧跟的一段回试"),
        ("002.d — 从 66 算到 74", "从 66 算到 74，再换起段重算"),
        ("002.e — 转折与回试的条件", "核对转折和背驰，查回试所处的阶段"),
        ("002.f — 伪代码", "按伪代码逐段复算甲乙两案"),
    ]),
    ("003 — 两处限制", "须检验的条件", [
        ("003.a — 第一次与触边", "看从哪次离开起算，回试是否触边"),
        ("003.b — 同一中枢的结束方向", "查同一中枢能否向两个方向结束"),
    ]),
    ("004 — 检验", "两案都漏了 74 的归属", [
        ("004.a — 例题与原文", "用原文核对例题的答复"),
        ("004.b — 同价点的归属", "换起段，查同一个点归哪个中枢"),
        ("004.c — 逐根重算", "逐根重算，查标记何时出现或撤下"),
    ]),
    ("005 — 待决的取舍", "待核的原句", [
        ("", "列出起段、段数和转折证据的待决问题"),
    ]),
    ("附录 A — 原文与原图", "原课的条件", [
        ("A.1 — 转折和回试", "核对转折和回试的原句"),
        ("A.2 — 第 61 课原图", "按第 61 课原图核对 71 和 74"),
    ]),
    ("附录 B — 代码边界", "程序出处", [
        ("", "区分项目已有的代码和试验程序"),
    ]),
    ("References", "", [
        ("", "按引文号查回原课、数据和程序"),
    ]),
]
W, H = 164/25.4*72, 420
FONT = "PingFang SC"
INK, TEAL, OCHRE, SLATE = "#192F43", "#00675E", "#944812", "#455E70"
BRANCH, TRUNK = "#89A6B0", "#50847E"
mpl.rcParams.update({"font.family":FONT, "font.weight":500, "figure.facecolor":"white", "text.hinting":"none",
                     "svg.fonttype":"path", "svg.hashsalt":"wx050-guide",
                     "lines.solid_capstyle":"round", "path.simplify":False})
warnings.filterwarnings("error", message=r"Glyph .* missing from font.*")

def check_heads():
    expected=[]
    for title, _, leaves in ROWS:
        expected.append((2,title))
        expected.extend((3,original) for original,_ in leaves if original)
    actual=[]
    fenced=False
    for line in MEMO.read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if fenced: continue
        match=re.match(r"^(##+)\s+(.+)$",line)
        if match:actual.append((len(match[1]),match[2].strip()))
    assert actual==expected, (expected,actual)
    assert len(actual)==27 and sum(h==2 for h,_ in actual)==9
    assert len(set(item for _,item in actual))==27
    print("标题与次序一致，主标题 9 个，子标题 18 个。")
    return [item.split(" — ")[0] for _,item in actual]

def make():
    keys=check_heads()
    for weight in (500,600):
        prop=fm.FontProperties(family=FONT,weight=weight)
        assert fm.get_font(fm.findfont(prop,fallback_to_default=False)).family_name==FONT
    fig=plt.figure(figsize=(W/72,H/72),dpi=216)
    ax=fig.add_axes((0,0,1,1))
    ax.set(xlim=(0,W),ylim=(H,0))
    ax.axis("off")
    words=[]
    rules=[]
    def text(x,y,label,size=10.1,c=INK,w=500):
        words.append(ax.text(x,y,label,ha="left",va="center",color=c,fontsize=size,weight=w,zorder=8))
    def line(x,y,u,v,c=BRANCH,lw=.72):
        ax.plot([x,u],[y,v],lw=lw,color=c,zorder=1)
        rules.append((x,y,u,v))
    def point(x,y,r=3.8,c=TEAL,hollow=False):
        ax.plot([x],[y],marker="o",ms=r,mfc="white" if hollow else c,mec=c,mew=1.15 if hollow else .3,zorder=4)
    def down(x,y):
        ax.add_patch(Polygon([[x-2.35,y-3.1],[x+2.35,y-3.1],[x,y+2.1]],fc=TRUNK,ec="none",zorder=4))
    # 纸面坐标用 pt，原点在左上。分支纵坐标由上到下严格递增。
    ys=[[34],[55,70,85,100],[121,136,151,166,181,196],[217,232],
        [253,268,283],[304],[325,340],[361],[387]]
    ys=[[v+23 for v in group] for group in ys]
    assert [len(v) for v in ys]==[len(row[-1]) for row in ROWS]
    assert np.all(np.diff(sum(ys,[]))>=15)
    centers=[(v[0]+v[-1])/2 for v in ys]
    stem,branch=11,164
    text(25,20,ROOT,11.5,INK,600)
    # 示意只画原课的下行和回试次序，不给点号配价格。
    text(197,11,"72",10.35,INK,600)
    line(218,10,305,35,INK,1.6)
    point(218,10,4.4,INK)
    point(305,35,4.4,INK)
    text(284,40,"73",10.35,INK,600)
    line(305,35,417,15,TEAL,1.8)
    point(417,15,5.45,TEAL,True)
    text(426,15,"74",10.35,TEAL,600)
    text(250,9,"下行",9.6,INK)
    text(353,11,"回试",9.6,TEAL)
    point(stem,20,6.8,TEAL,True)
    line(stem,20,stem,centers[-1],TRUNK,.88)
    down(stem,39)
    for i,(heading,next_item,leaves) in enumerate(ROWS):
        mid=centers[i]
        code,_,title=heading.partition(" — ")
        point(stem,mid,4.75,TEAL)
        line(stem,mid,19,mid,TRUNK,.85)
        text(25,mid,code,10.6,TEAL,600)
        if title:text(67,mid,title,10.65,INK,600)
        if next_item:
            transfer=(mid+centers[i+1])/2
            down(stem,transfer)
            text(28,transfer,next_item,9.45,OCHRE)
        line(128 if title else 99,mid,branch,mid)
        if len(leaves)>1:
            line(branch,ys[i][0],branch,ys[i][-1])
            point(branch,mid,3.2,BRANCH)
        for (original,desc),y in zip(leaves,ys[i]):
            line(branch,y,179,y)
            if original:
                sub=original.partition(" — ")[0]
                text(186,y,sub,9.85,SLATE,600)
                text(231,y,desc,10.45)
            else:
                text(186,y,desc,10.45)
    fig.canvas.draw()
    renderer=fig.canvas.get_renderer()
    boxes=[]
    rendered=[word.get_text() for word in words]
    assert [word for word in rendered if word in keys]==keys
    assert all(str(word).count(char)==0 for word in rendered for char in "：:；;？?=+<>[]")
    assert rendered[0]==ROOT and all(label in rendered for _,label,_ in ROWS[:-1])
    for word in words:
        assert word.get_fontsize()>=9.0
        box=word.get_window_extent(renderer)
        assert all(fig.bbox.contains(*pt) for pt in box.get_points()),word.get_text()
        for prev,old in boxes:
            assert not box.overlaps(prev),(old,word.get_text())
        boxes.append((box,word.get_text()))
        points=ax.transData.inverted().transform(box.get_points())
        left,bottom=points[0]
        right,top=points[1]
        for x,y,u,v in rules:
            # Check the segment itself. Its bounding box includes blank space on a slope.
            tx=mpl.transforms.Bbox.from_extents(left-.6,top-.6,right+.6,bottom+.6)
            assert not mpl.path.Path([(x,y),(u,v)]).intersects_bbox(tx,filled=False),(word.get_text(),x,y,u,v)
    print("文字块",len(words),"最小字号",min(t.get_fontsize() for t in words),
          "pt，宽 164 mm，高",round(H/72*25.4,2),"mm。")
    svg,png=HERE/"guide.svg", HERE/"guide.png"
    fig.savefig(svg,metadata={"Date":None})
    fig.savefig(png,dpi=508)
    plt.close(fig)
    xml=ET.parse(svg)
    assert xml.findall(".//{*}path") and not xml.findall(".//{*}image")
    with pymupdf.open(svg) as doc:
        page=doc[0]
        scale=1290/page.rect.width
        px=page.get_pixmap(matrix=pymupdf.Matrix(scale,scale),alpha=False)
        view=Image.frombytes("RGB",(px.width,px.height),px.samples)
    with Image.open(png) as img:
        assert img.width==3280 and min(img.info["dpi"])>500
        ref=img.convert("RGB").resize(view.size,Image.Resampling.LANCZOS)
        err=np.mean(abs(np.asarray(ref,dtype=float)-np.asarray(view)))
        print(img.size,"预览 RGB 平均绝对误差",round(float(err),3))
        assert err<4
    for p in (svg,png):print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())

if __name__=="__main__":
    make()
