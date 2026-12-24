"""Plot constructed example D11, with the three intersections shown below the corresponding groups."""
from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont

out=Path(__file__).resolve().parent/'trials'
ex=json.loads((out/'nine.json').read_text())
p=ex['example']
assert p==[10,20,8,21,18,22,16,19,11,14]
ink,muted,green,red='#172F46','#48627A','#007A6F','#A54113'
img=Image.new('RGB',(1550,745),'white')
draw=ImageDraw.Draw(img)
def tag(x,y,text,size=24,color=ink,anchor='mm',bold=False):
    f=ImageFont.truetype('/System/Library/Fonts/STHeiti '+('Medium' if bold else 'Light')+'.ttc',size)
    draw.text((x,y),text,font=f,fill=color,anchor=anchor)
def x(i):return 104+149*i
def y(price):return 196+24*(22-price)
tag(46,54,'后六段都触及原核心，末三段却没有共同价',39,anchor='lm',bold=True)
tag(48,108,'构造例 D11    /    绿色带为首三段的共同区间    /    虚线按每三段分组',25,muted,'lm')
draw.rectangle((x(0),y(20),x(9),y(10)),fill='#DDF3EE')
for k in [10,20]:
    draw.line((x(0),y(k),x(9),y(k)),green,2)
    tag(60,y(k),str(k),22,green)
for i in [3,6]:
    for j in range(151,615,15):draw.line((x(i),j,x(i),j+7),muted,2)
for i in range(9):
    col=red if i in (6,8) else ink
    draw.line((x(i),y(p[i]),x(i+1),y(p[i+1])),col,6)
    tag(x(i+.5),608,'X'+str(i),23,col)
for i,k in enumerate(p):
    col=red if i>=6 else ink
    draw.ellipse((x(i)-7,y(k)-7,x(i)+7,y(k)+7),fill=col)
    tag(x(i)+(19 if i in (3,6) else 0),y(k)+(-47 if i==7 else 47 if i==8 else -28 if i%2 else 28),str(k),25,col,bold=True)
for i,t in enumerate(['首组   [10, 20]','次组   [18, 21]','末组   16 > 14，交集为空']):
    a=x(i*3)+3
    draw.rectangle((a,647,a+441,713),fill='#EFF5F8' if i<2 else '#FDEBDC')
    tag(a+220,680,t,27,green if i<2 else red,bold=True)
img.save(out/'nine.png')
