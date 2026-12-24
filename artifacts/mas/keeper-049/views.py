from PIL import Image,ImageDraw,ImageFont
import hashlib,csv
from pathlib import Path
root=Path('artifacts/mas/define-zoushi-049')
views=root/'views'
views.mkdir(exist_ok=True)
charts=list(csv.DictReader((root/'charts.txt').open(),delimiter='\t'))
font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',23)
for start in range(0,len(charts),6):
 rows=charts[start:start+6]
 page=Image.new('RGB',(1620,550*((len(rows)+1)//2)),'#e5e9ed')
 draw=ImageDraw.Draw(page)
 for j,item in enumerate(rows):
  x=810*(j%2)
  y=550*(j//2)
  p=Path(item['file'])
  assert hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256']
  with Image.open(p) as img:
   draw.rectangle([x+3,y+3,x+806,y+546],fill='#ffffff')
   draw.text((x+15,y+8),f"{item['line']}  {p.name}  {img.width}x{img.height}  ({getattr(img,'n_frames',1)}f)",font=font,fill='#123450')
   im=img.convert('RGBA');im.thumbnail((792,495))
   page.paste(im,(x+(810-im.width)//2,y+45+(495-im.height)//2),im)
   if getattr(img,'n_frames',1)>1:print('multiple frames',item['line'],getattr(img,'n_frames',1))
 page.save(views/f'{start//6+1:02}.png',compress_level=2)
print('Verified',len(charts),'charts',len(list(views.glob('*.png'))),'sheets')
