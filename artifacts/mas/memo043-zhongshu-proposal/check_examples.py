"""Arithmetic only; does not implement or validate a Zhongshu definition."""
import json
from pathlib import Path

p = [18,12,16,13,19,14,22,18]
r = [(min(a,b),max(a,b)) for a,b in zip(p,p[1:])]
d = max(a for a,b in r[:3]); g = min(b for a,b in r[:3])
assert (d,g)==(13,16)
assert r[4][0] <= g and r[6][0] > g
assert (max(r[i][1] for i in (0,2,4)), min(r[i][0] for i in (0,2,4))) == (19,12)
one = [10,18,4,10]
assert max(min(a,b) for a,b in zip(one,one[1:])) == min(max(a,b) for a,b in zip(one,one[1:])) == 10
none = [10,9,20,15]
assert max(min(a,b) for a,b in zip(none,none[1:])) > min(max(a,b) for a,b in zip(none,none[1:]))
assert min(22,16) == g
Path('artifacts/mas/memo043-zhongshu-proposal/example-check.json').write_text(json.dumps({'scope':'arithmetic, not rule validation','main_prices':p,'ranges':r,'core':[d,g],'A_terminal':5,'A_confirmation':6,'B_members':[0,1,2,3,4],'B_Z':[0,2,4],'B_outer':[12,19],'one_price':10,'touch_returns':True},indent=2)+'\n')
# Deterministic SVG price chart; no fabricated OHLC candles.
x = lambda i: 70 + i * 110
y = lambda price: 330 - (price-10)*19
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="420" viewBox="0 0 920 420">', '<rect width="920" height="420" fill="white"/>', '<g font-family="sans-serif" font-size="15">', '<text x="40" y="30">Constructed completed pieces: fixed core [13, 16]</text>', '<text x="40" y="54">Schematic index, no clock times, OHLC or upstream confirmation evidence</text>', f'<rect x="70" y="{y(g)}" width="770" height="{y(d)-y(g)}" fill="#d7eaff"/>']
for price in (12,13,16,18,22):
    svg += [f'<line x1="65" x2="850" y1="{y(price)}" y2="{y(price)}" stroke="#ddd"/>',f'<text x="30" y="{y(price)+5}">{price}</text>']
for i,(a,b) in enumerate(zip(p,p[1:])):
    color = '#d76a21' if i==5 else '#23845e' if i==6 else '#273b53'
    svg += [f'<line x1="{x(i)}" y1="{y(a)}" x2="{x(i+1)}" y2="{y(b)}" stroke="{color}" stroke-width="3"/>',f'<text x="{x(i)+48}" y="{(y(a)+y(b))/2-12}">X{i}</text>']
for i,price in enumerate(p):
    svg += [f'<circle cx="{x(i)}" cy="{y(price)}" r="4" fill="#273b53"/>',f'<text x="{x(i)-5}" y="355">{i}</text>']
svg += ['<text x="70" y="390" fill="#d76a21">X5: leave</text>','<text x="280" y="390" fill="#23845e">X6: return stays above 16</text>','</g></svg>']
Path('docs/memo/memoWX_043_Chan_zhongshu/proposed-pieces.svg').write_text('\n'.join(svg)+'\n')
print('Arithmetic assertions passed; SVG chart generated.')
