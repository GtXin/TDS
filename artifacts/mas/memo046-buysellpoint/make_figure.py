"""Draw the three constructed third-kind cases of memo046 as one SVG."""
PANELS = [
    ("E1 五段：17>16，A、B都是第三类买点", [18, 12, 16, 13, 20, 17], (13, 16), 4, "17"),
    ("E2 回试段低点16=ZG：A否，B是", [18, 12, 16, 13, 20, 16], (13, 16), 4, "16"),
    ("E3 第二次离开后回试18：按每次离开为是", [18, 12, 16, 13, 20, 15, 22, 18], (13, 16), 6, "18"),
]
W, H, PAD, TOP = 320, 230, 52, 40
lo, hi = 10, 23
def y(p): return TOP + (hi - p) / (hi - lo) * (H - TOP - 30)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*3}" height="{H}" font-family="PingFang SC, Noto Sans CJK SC, sans-serif" font-size="12">',
       '<rect width="100%" height="100%" fill="white"/>']
for k, (title, pts, (zd, zg), q, label) in enumerate(PANELS):
    x0 = k * W; step = (W - 2 * PAD) / (len(pts) - 1)
    def x(i): return x0 + PAD + i * step
    out.append(f'<text x="{x0+W/2}" y="18" text-anchor="middle" font-weight="bold">{title}</text>')
    out.append(f'<rect x="{x(0)}" y="{y(zg)}" width="{x(len(pts)-1)-x(0)}" height="{y(zd)-y(zg)}" fill="#cfe3f7" stroke="#4a7fb5"/>')
    out.append(f'<text x="{x0+6}" y="{y(zg)+4}" fill="#4a7fb5">ZG {zg}</text><text x="{x0+6}" y="{y(zd)+4}" fill="#4a7fb5">ZD {zd}</text>')
    for i in range(len(pts) - 1):
        colour = "#e07b00" if i == q - 1 else ("#2e9e44" if i == q else "#333")
        out.append(f'<line x1="{x(i)}" y1="{y(pts[i])}" x2="{x(i+1)}" y2="{y(pts[i+1])}" stroke="{colour}" stroke-width="2.4"/>')
    for i, p in enumerate(pts):
        out.append(f'<circle cx="{x(i)}" cy="{y(p)}" r="2.6" fill="#333"/><text x="{x(i)}" y="{y(p)+(15 if i%2 else -7)}" text-anchor="middle" font-size="10">{p}</text>')
    out.append(f'<circle cx="{x(q+1)}" cy="{y(pts[q+1])}" r="6" fill="none" stroke="#c0392b" stroke-width="1.8"/>')
    out.append(f'<text x="{x0+W/2}" y="{H-8}" text-anchor="middle" fill="#555">橙：离开段e　绿：回试段q　红圈：候选点 {label}</text>')
out.append("</svg>")
open("docs/memo/memoWX_046_Chan_buysellpoint/third-kind-cases.svg", "w", encoding="utf-8").write("\n".join(out))
print("ok")
