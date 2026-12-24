"""Read center-border colors in the original WX047 Figure 15 PNG, without rendering it again."""
from pathlib import Path
import numpy as np
from PIL import Image

path = Path(__file__).resolve().parents[3] / 'docs/memo/memoWX_047_ChanVisualStyle/fig13_integrity.png'
rgb = np.array(Image.open(path).convert('RGB'))
assert rgb.shape == (695,1849,3)
for name, ink in [('baseline','e08a1e'),('Teyvat','a8803f'),('Craftworld','fff3d6')]:
    mask = (rgb == list(bytes.fromhex(ink))).all(axis=2)
    counts = mask.sum(axis=1)
    ids = np.flatnonzero(counts >= 25)
    groups = np.split(ids,np.where(np.diff(ids)>1)[0]+1)
    mid = [(int(g[0])+int(g[-1]))/2 for g in groups]
    print(name, ids,mid)
    assert len(mid)==2 and abs(mid[1]-mid[0]-114)<=1
    if name=='baseline':
        reference=np.array(mid)
    assert abs(reference-mid).max()<=1
