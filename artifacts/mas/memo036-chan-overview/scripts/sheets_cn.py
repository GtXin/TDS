"""Join page previews two by two at reading size for inspection."""
import pathlib

from PIL import Image

W = pathlib.Path("/Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/build_cn")
out = W / "sheets"
out.mkdir(exist_ok=True)
for old in out.glob("*.png"):
    old.unlink()
pages = sorted((W / "pages").glob("page-*.png"))
for i in range(0, len(pages), 2):
    ims = [Image.open(p).convert("RGB") for p in pages[i:i + 2]]
    s = Image.new("RGB", (sum(m.width for m in ims), ims[0].height), "white")
    x = 0
    for m in ims:
        s.paste(m, (x, 0))
        x += m.width
    s.save(out / f"s{i + 1:02}.png")
print(len(pages), "pages")
