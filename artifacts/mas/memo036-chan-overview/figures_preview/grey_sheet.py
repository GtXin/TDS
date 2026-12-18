"""Contact sheet of all previews in grey, to check that nothing depends on colour."""
from pathlib import Path
from PIL import Image

here = Path(__file__).resolve().parent
ims = [Image.open(p).convert("L") for p in sorted(here.glob("f[0-9]*.png"))]
w = 800
ims = [i.resize((w, round(i.height * w / i.width))) for i in ims]
rows = [ims[k:k + 3] for k in range(0, len(ims), 3)]
sheet = Image.new("L", (3 * w, sum(max(i.height for i in r) for r in rows)), 255)
y = 0
for r in rows:
    for k, i in enumerate(r):
        sheet.paste(i, (k * w, y))
    y += max(i.height for i in r)
sheet.save(here / "grey_sheet.png")
