"""Draw memo045 constructed example as SVG (no dependencies)."""
import sys
v = [8, 14, 11, 13, 19, 16, 18.5, 17, 20.5, 19, 21, 19.5]
W, H, L, R, T, B = 720, 360, 50, 20, 20, 40
lo, hi = 7, 22.5
x = lambda i: L + i * (W - L - R) / (len(v) - 1)
y = lambda p: T + (hi - p) * (H - T - B) / (hi - lo)
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="12">',
     '<rect width="100%" height="100%" fill="white"/>']
for p in range(8, 23, 2):
    s.append(f'<line x1="{L}" x2="{W-R}" y1="{y(p):.1f}" y2="{y(p):.1f}" stroke="#eee"/><text x="{L-8}" y="{y(p)+4:.1f}" text-anchor="end" fill="#666">{p}</text>')
def box(i0, i1, a, b, c, label):
    s.append(f'<rect x="{x(i0):.1f}" y="{y(b):.1f}" width="{x(i1)-x(i0):.1f}" height="{y(a)-y(b):.1f}" fill="{c}" fill-opacity="0.18" stroke="{c}"/>')
    s.append(f'<text x="{x(i0)+4:.1f}" y="{y(b)-5 if b < 18 else y(19.9):.1f}" fill="{c}">{label}</text>')
box(0, 3, 11, 13, "#1f77b4", "Z′ 核心 [11,13]")
box(4, 7, 17, 18.5, "#1f77b4", "Z 核心 [17,18.5]")
s.append(f'<line x1="{x(4):.1f}" x2="{x(11):.1f}" y1="{y(19):.1f}" y2="{y(19):.1f}" stroke="#2ca02c" stroke-dasharray="5,4"/><text x="{x(11)-4:.1f}" y="{y(19)+14:.1f}" text-anchor="end" fill="#2ca02c">Z.GG=19</text>')
def path(i0, i1, c, w):
    pts = " ".join(f"{x(i):.1f},{y(v[i]):.1f}" for i in range(i0, i1 + 1))
    s.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{w}"/>')
path(0, len(v) - 1, "#444", 1.5)
path(3, 4, "#d62728", 3); path(7, 10, "#ff7f0e", 3)
s.append(f'<text x="{(x(3)+x(4))/2-30:.1f}" y="{y(16):.1f}" fill="#d62728">E 13→19</text>')
s.append(f'<text x="{x(10)+6:.1f}" y="{y(21)-6:.1f}" fill="#ff7f0e">P=21</text><text x="{x(8)-10:.1f}" y="{y(22)+2:.1f}" fill="#ff7f0e">X 17→21</text>')
for i, p in enumerate(v):
    s.append(f'<circle cx="{x(i):.1f}" cy="{y(p):.1f}" r="2.5" fill="#444"/><text x="{x(i):.1f}" y="{H-B+18}" text-anchor="middle" fill="#666">{i}</text>')
s.append('</svg>')
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(s))
