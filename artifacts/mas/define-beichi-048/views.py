from pathlib import Path
from PIL import Image,ImageDraw
import csv
d=Path(__file__).resolve().parent
out=d/'views'
out.mkdir(exist_ok=True)
rows=list(csv.DictReader((d/'charts.txt').open(),delimiter='\t'))
for offset in range(0,len(rows),6):
    page=Image.new('RGB',(1600,1800),'white')
    draw=ImageDraw.Draw(page)
    for j,r in enumerate(rows[offset:offset+6]):
        file=Path(r['file'])
        x,y=(j%2)*800,(j//2)*600
        draw.text((x+8,y+2),r['line']+' '+file.name,fill='#002244',font_size=21)
        if file.exists():
            im=Image.open(file).convert('RGB')
            im.thumbnail((790,560))
            page.paste(im,(x+4,y+32))
    page.save(out/f'{offset//6+1:02}.jpg',quality=89)
