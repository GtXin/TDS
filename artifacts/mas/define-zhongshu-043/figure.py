"""Build a plot of measured bars and strokes. Run via uv run --no-project --with pillow."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

folder = Path("artifacts/mas/memo022-zs")
sample = json.loads((folder/"results.json").read_text())["bi-weak_xd-weak"]
bars = json.loads((folder/"chart-source.json").read_text())["raw"]
xds = sample["segments"][:4]
assert [[r["low"], r["high"]] for r in xds] == [[2952,3116],[3005,3103],[2808,3083],[2808,2844]]
img = Image.new("RGB", (1800,940), "#ffffff")
draw = ImageDraw.Draw(img)
ink,grey,teal,orange = "#132F48","#466176","#007E77","#AA4B15"
def label(x,y,s,size=23,col=ink,anchor="lm",bold=False):
    f = ImageFont.truetype("/System/Library/Fonts/STHeiti "+("Medium" if bold else "Light")+".ttc",size)
    draw.text((x,y),s,fill=col,font=f,anchor=anchor)
def line(x1,y1,x2,y2,col,width=1):
    draw.line((x1,y1,x2,y2),fill=col,width=width)
def x(i):return round(117+4.61*(i-20))
def y(p):return round(198+(3130-p)*1.67)
label(60,53,"中间段把核心下界从 2952 抬到 3005",44,ink,bold=True)
label(61,112,"豆粕连续合约   /   15 分钟   /   笔弱、线段弱   /   2024 年 10—11 月   /   横轴按原始 K 线序号排列",25,grey)
for l,h,fill in [(3005,3083,"#d0f2ec"),(2952,3005,"#ffe8d8")]:
    draw.rectangle([x(28),y(h),x(324),y(l)],fill=fill)
for price in [3116,3083,3005,2952,2900,2844,2808]:
    col=teal if price in (3083,3005) else orange if price==2952 else grey
    line(x(20),y(price),x(370),y(price),col if col!=grey else "#DFE6EB")
    label(97,y(price),str(price),23,col,"rm")
for i in range(20,371):
    b=bars[i]
    assert b["x"]==i
    col="#7b92a0" if b["close"]>b["open"] else "#435f76"
    line(x(i),y(b["low"]),x(i),y(b["high"]),col,1)
    line(x(i),y(b["open"]),x(i),y(b["close"]),col,3)
for a,b,c,d in sample["pens"][2:26]:
    line(x(a),y(b),x(c),y(d),ink,3)
for i,r in enumerate(xds):
    a,b = x(r["start_x"]),x(r["end_x"])
    line(a,186,a,778,"#91a8b7",2)
    label((a+b)/2,166,f'X{i}   [{int(r["low"])}, {int(r["high"])}]',22,ink,"mm",True)
for i in (28,208,270,324,358):
    label(x(i),802,str(i),21,grey,"mm")
line(x(358),186,x(358),778,"#91a8b7",2)
for i,p in [(28,3026),(208,3005),(270,3083),(324,2808),(358,2844)]:
    draw.ellipse((x(i)-6,y(p)-6,x(i)+6,y(p)+6),fill=ink)
for a,fill,s in [(65,"#d0f2ec","三段共同区间  [3005, 3083]"),(620,"#ffe8d8","只看 X0 和 X2 多出的部分  [2952, 3005)")]:
    draw.rectangle((a,862,a+38,894),fill=fill)
    label(a+56,878,s,25,teal if a==65 else orange)
line(1380,878,1430,878,ink,4)
label(1450,878,"源笔折线",25,ink)
img.save(Path(__file__).with_name("trials")/"real-core.png")
