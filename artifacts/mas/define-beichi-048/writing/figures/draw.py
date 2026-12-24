"""Draw WX048 plates 1–3 with checked geometry on a linear raw-bar axis.

From the TDS root on macOS (STHeiti), with the cached matplotlib 3.11.2,
numpy 2.4.6, Pillow 13.0.0 environment, run

    uv run --offline --no-project --with matplotlib --with pillow python -B artifacts/mas/define-beichi-048/writing/figures/draw.py

Use --svg to export an additional vector version. Figures 1/2 use the artificial
fixture in ../fragment.md. Figure 3 uses ../../inputs/provenance.md, with no
implied live signal. All axes use quotation units unless marked as raw-bar
positions. Histogram heights are the nearest millionth of a quotation unit.
"""
import json
import math
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
RUN = HERE.parents[1]
sys.path.insert(0, str(RUN.parents[2] / 'src'))
cache = TemporaryDirectory(dir=HERE, prefix=".mpl-")
os.environ["MPLCONFIGDIR"] = cache.name
import matplotlib as mpl

mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Rectangle
from PIL import Image
from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus

if not __debug__:
    raise RuntimeError("Run without -O to verify figure data.")
mpl.rcParams.update({'svg.hashsalt': 'WX048', 'axes.unicode_minus': False})
FONTS = [FontProperties(fname=f"/System/Library/Fonts/STHeiti {weight}.ttc")
         for weight in ("Light", "Medium")]
W, L, R = 468, 46, 451  # points at 6.5 inches physical width
INK, SUB, GRID = '#132c40', '#475d70', '#dce3e9'
EC, XC, CORE = '#006b68', '#ac431d', '#3b628e'
TOUCHED, AMBER = '#ffe5a9', '#86420b'
PRICES = [15, 11, 14, 13, 19, 16, 18.5, 17, 20.5, 19, 21]
V = np.arange(0, 241, 24)


def fixture():
    """Dummy UTC intervals express ordinal time only. Seeded extrema equal endpoints."""
    def stamp(x):
        return datetime(2000, 1, 1, tzinfo=timezone.utc) + timedelta(minutes=int(x))

    segments = []
    for i, (a, b) in enumerate(zip(PRICES, PRICES[1:])):
        u, v = map(int, V[i:i+2])
        segments.append(Segment(i, 'wx048-demo', i, i+1, u, v, stamp(u), stamp(v),
                                a, b, min(a, b), max(a, b), 1 if a < b else -1, stamp(v+1)))
    p, z = scan_zhongshus(segments).centers
    assert [(c.start, c.terminal, c.confirmation, c.low, c.high, c.left.x, c.right.x)
            for c in [p, z]] == [(0, 3, 4, 13, 14, 6, 76), (4, 7, 8, 17, 18.5, 100, 1248/7)]
    close = np.interp(np.arange(241), V, PRICES)
    assert list(close[V]) == PRICES
    h = histogram(close)
    by_start = [(72, 96), (168, 240)]
    by_edge = [(p.right.x, z.left.x), (z.right.x, 240)]
    assert [area(h, a, b, 1) for a, b in by_start+by_edge] == [8463132, 8683138, 8966179, 7555627]
    removed = [set(columns(a, b))-set(columns(c, d)) for (a, b), (c, d) in zip(by_start, by_edge)]
    added = set(columns(*by_edge[0]))-set(columns(*by_start[0]))
    changes = [sorted(x) for x in [removed[0], added, removed[1]]]
    assert changes == [list(range(73, 77)), list(range(97, 101)), list(range(169, 179))]
    assert [[x for x in group if h[x] > 0] for group in changes] == [
        [75, 76], [97, 98, 99], list(range(172, 179))]
    assert [area(h, group[0]-1, group[-1], 1) for group in changes] == [129025, 632072, 1127511]
    assert [area(h, a, 217, 1) for a, _ in (by_start[1], by_edge[1])] == [5880976, 4753465]
    assert segments[-1].confirmed_at == stamp(241) and len(h) == 241
    return p, z, h, by_start, by_edge, changes


def columns(a, b):
    return range(math.floor(a)+1, math.floor(b)+1)


def area(h, a, b, side):
    return sum(max(0, side*int(h[x])) for x in columns(a, b))


def histogram(close):
    """Continuous EMA history from the first close, round-to-even at 10**6."""
    def ema(values, n):
        out = [float(values[0])]
        for value in values[1:]:
            out.append(out[-1] + (float(value)-out[-1])*2/(n+1))
        return np.array(out)

    dif = ema(close, 12) - ema(close, 26)
    return np.rint(2e6*(dif-ema(dif, 9))).astype(np.int64)


def plate(height, title, note):
    fig = plt.figure(figsize=(W/72, height/72), dpi=144, facecolor='white')
    fig.text(4/W, 1-11/height, title, fontproperties=FONTS[1], size=12, va='center', color=INK)
    fig.text(1-5/W, 1-11/height, note, ha='right', fontproperties=FONTS[0],
             size=9, va='center', color=SUB)
    return fig


def panel(fig, top, bottom, xlim, ylim, ticks=(), unit=""):
    height = fig.get_figheight()*72
    ax = fig.add_axes([L/W, 1-bottom/height, (R-L)/W, (bottom-top)/height],
                      xlim=xlim, ylim=ylim)
    ax.set_axis_off()
    for y in ticks:
        ax.axhline(y, color=GRID, linewidth=.5, zorder=-8)
        label(ax, xlim[0], y, str(y), color=SUB, align='right', dx=-7, size=8.4)
    if unit:
        label(ax, xlim[0], ylim[1], unit, dx=-7, dy=5, size=8.6, align='right', bold=True)
    return ax


def label(ax, x, y, s, *, size=9, bold=False, color=INK, align='center', dx=0, dy=0):
    return ax.annotate(s, (x, y), xytext=(dx, dy), textcoords='offset points',
                       fontsize=size, fontproperties=FONTS[int(bold)], color=color,
                       ha=align, va='center', annotation_clip=False, clip_on=False, zorder=12)


def axis(ax, ticks):
    y = ax.get_ylim()[0]
    ax.axhline(y, color=SUB, lw=.65, clip_on=False)
    label(ax, ax.get_xlim()[0], y, '原始柱号' if ticks[0] == 0 else '柱号', color=SUB,
          align='right', dx=-7 if ticks[0] == 0 else -15, dy=-10, size=8.2)
    for x in ticks:
        ax.plot([x], [y], marker='|', markersize=3, markeredgewidth=.65, c=SUB, clip_on=False)
        label(ax, x, y, str(x), color=SUB, dy=-10, size=8.5)


def box(ax, left, right, low, high):
    assert left is not None and left < right
    ax.add_patch(Rectangle((left, low), right-left, high-low, lw=1, ec=CORE,
                           fc='#dae8f5', zorder=-4))


def point(ax, x, y, color, filled=True, size=4.2):
    ax.plot(x, y, 'o', ms=size, mfc=color if filled else 'white', mec=color,
            mew=.95, zorder=8, clip_on=False)


def path(ax, p, z, accent):
    for c in p, z:
        box(ax, c.left.x, c.right.x, c.low, c.high)
    for i in range(10):
        color = EC if i == 3 else XC if i >= 7 else INK
        ax.plot(V[i:i+2], PRICES[i:i+2], color=color if accent else INK,
                lw=2.5 if accent and i in (3, 7, 8, 9) else 1.55,
                solid_capstyle='round', clip_on=False)
    for x, y in zip(V, PRICES):
        point(ax, x, y, INK, True, size=2.7 if not accent else 3.1)


def span(ax, y, a, b, s, color, *, offset=9):
    """Exact continuous cuts with open left / closed right markers."""
    ax.plot([a, b], [y, y], lw=1.55, color=color, solid_capstyle='butt', clip_on=False)
    point(ax, a, y, color, False)
    point(ax, b, y, color)
    label(ax, (a+b)/2, y, s, dy=offset, size=8.8, bold=True, color=color)


def bars(ax, h, x0, x1, ranges, side, width):
    x = np.arange(x0, x1+1)
    colors = np.full(len(x), '#9aaab7', dtype='<U7')
    for (l, r), c in zip(ranges, (EC, XC)):
        colors[(x > l) & (x <= r) & (side*h[x] > 0)] = c
    ax.bar(x, h[x]/1e6, width=width, color=colors, linewidth=0, clip_on=False, zorder=2)
    ax.axhline(0, color=INK, linewidth=.6, zorder=4)


def export(fig, stem):
    """Check no text runs off the page or overlaps other typography."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    boxes = []
    texts = [*fig.texts, *(t for a in fig.axes for t in a.texts)]
    for text in texts:
        r = text.get_window_extent(renderer=renderer)
        assert fig.bbox.contains(r.x0, r.y0) and fig.bbox.contains(r.x1, r.y1), text.get_text()
        for other, old in boxes:
            assert not r.overlaps(old), (text.get_text(), other)
        boxes.append((text.get_text(), r))
    out = HERE / (stem+'.png')
    fig.savefig(out, dpi=360, metadata={'Title': fig.texts[0].get_text()})
    with Image.open(out) as im:
        assert im.width == 2340 and abs(im.info['dpi'][0]-360) < .1
        print(stem, im.size, len(boxes), 'labels')
        im.verify()
    if '--svg' in sys.argv:
        fig.savefig(HERE / (stem+'.svg'), metadata={'Date': None})
    plt.close(fig)


def first(p, z):
    """Which movements enter and leave Z? Illustrative prices, exact coordinates."""
    fig = plate(210, '进入与离开中枢 Z 的两个区间', '构造示例　每段 24 柱')
    ax = panel(fig, 34, 151, (0, 240), (10.5, 22.5), [11, 13, 15, 17, 19, 21], '价格')
    for x in V:
        ax.axvline(x, color=GRID, lw=.45, ls=(0, (2, 3)), zorder=-7)
    path(ax, p, z, True)
    label(ax, 39, 16.3, 'P　13 至 14', color=CORE, size=9.4, bold=True)
    ax.plot([39, 39], [15.55, 14], lw=.7, color=CORE)
    label(ax, 139, 14.2, 'Z　17 至 18.5', color=CORE, size=9.4, bold=True)
    ax.plot([139, 139], [14.95, 17], lw=.7, color=CORE)
    label(ax, 192, 20.5, '前高 20.5', dy=9, color=INK)
    label(ax, 240, 21, '新高 21', align='right', dy=9, color=XC, bold=True)
    label(ax, 84, 16, 'E', dx=-12, size=12, color=EC, bold=True)
    label(ax, 207, 18, 'X', dy=-4, size=12, color=XC, bold=True)
    axis(ax, V)
    rail = panel(fig, 173, 205, (0, 240), (0, 32))
    label(rail, 0, 11, '按段起点取柱', align='left', bold=True)
    span(rail, 8, 72, 96, 'E　进入 Z', EC, offset=11)
    span(rail, 8, 168, 240, 'X　离开 Z', XC, offset=11)
    export(fig, '01-path')


def second(p, z, h, by_start, by_edge, changes):
    """Which raw bars change membership? Signed MACD and two aligned windows."""
    fig = plate(354, '移动切点，三处取柱随之改变', '构造示例　只累加正柱')
    price = panel(fig, 34, 122, (0, 240), (10, 22.5), [11, 14, 17, 20], '价格')
    hist = panel(fig, 157, 234, (0, 240), (-.65, .65), [-.5, 0, .5], 'MACD')
    rail = panel(fig, 260, 323, (0, 240), (0, 63))
    for ax in price, hist:
        for group in changes:
            ax.axvspan(group[0]-.5, group[-1]+.5, fc=TOUCHED, zorder=-6, lw=0)
    path(price, p, z, False)
    for c, name, x, y in [(p, 'P', 40, 16.4), (z, 'Z', 138, 14)]:
        label(price, x, y, name, bold=True, color=CORE, size=10)
        price.plot([x,x], [y-.9, c.high] if name=='P' else [y+.9, c.low], lw=.75, color=CORE)
    for x, y in [(p.right.x, p.high), (z.left.x, z.high), (z.right.x, z.high)]:
        point(price, x, y, CORE, False, size=3.5)
    label(price, 240, 21, '第 240 柱　高价 21', dy=10, align='right', bold=True, color=XC)
    for group, change, dx, ha in zip(changes, ('减', '加', '减'), (-4, 4, 0), ('right', 'left', 'center')):
        x = (group[0]+group[-1])/2
        label(price, x, 10, f'{change} {group[0]}–{group[-1]}', dx=dx, dy=-14,
              align=ha, color=AMBER, size=8.9, bold=True)
        price.annotate('', xy=(x, 10), xytext=(0, -9 if not dx else -16),
                       textcoords='offset points', arrowprops={'arrowstyle':'-', 'color':AMBER, 'lw':.75})
    bars(hist, h, 0, 240, [(72, 100), (168, 240)], 1, .81)
    axis(hist, V)
    for y, name, windows in [(45, '段起点', by_start), (14, '矩形边', by_edge)]:
        label(rail, 0, y+3, name, align='right', dx=-7, size=8.8, bold=True)
        rail.axhline(y, lw=.5, color=GRID, zorder=-6)
        for (a, b), k, c in zip(windows, 'EX', [EC, XC]):
            span(rail, y, a, b, f'{k}　{columns(a,b)[0]}–{columns(a,b)[-1]}', c, offset=10)
    point(rail, 0, -12, INK, False)
    label(rail, 0, -12, '起点不计', dx=7, align='left', size=8.6, color=SUB)
    point(rail, 39, -12, INK)
    label(rail, 39, -12, '终点计入', dx=7, align='left', size=8.6, color=SUB)
    label(rail, 240, -12, '第 241 柱只作确认证据，不计入 X。', size=8.8, align='right', color=SUB)
    export(fig, '02-cuts')


def third():
    """Separate endpoint/evidence times in the first two weak/weak centers."""
    raw = json.loads((RUN.parent/'memo022-zs/chart-source.json').read_text())['raw']
    data = json.loads((RUN/'inputs/real.json').read_text())['weak/weak']
    assert len(raw) == 10060
    assert all(r['x']==x and [r[k] for k in ('high', 'low', 'close')] == row
               for x, (r, row) in enumerate(zip(raw, data['bars'], strict=True)))
    seg = data['segments']
    p, z = data['centers'][:2]
    assert [(c['s'], c['e'], c['q'], c['d'], c['g']) for c in [p,z]] == [
        (0,2,3,3005,3083), (3,6,7,2808,2824)]
    assert p['left'] is None and p['g'] > max(seg[0][:2])
    assert seg[7] == [2616,2655,2616,2655,772,800,849]
    assert seg[8] == [2655,2549,2549,2655,800,872,911]
    assert raw[800]['high'] == 2655 and raw[872]['low'] == 2549
    close = np.array([r['close'] for r in raw])
    h = histogram(close)
    start = [(seg[p['e']][4],seg[z['s']][4]), (seg[z['e']][4],seg[8][5])]
    edge = [(p['right'],z['left']), (z['right'],seg[8][5])]
    assert start == [(270,324), (488,872)]
    assert [area(h, l, r, -1) for l,r in start+edge] == [404871338,529087535,375142048,479752083]
    x0, x1 = 250, 920
    assert histogram(close[:x1+1]).tolist() == h[:x1+1].tolist()
    assert -36 < min(h[x0:x1+1]/1e6) < max(h[x0:x1+1]/1e6) < 16
    fig = plate(326, '豆粕 15 分钟　端点与确认相隔多少柱？', '固定快照　笔弱、线段弱')
    price = panel(fig, 32, 181, (x0,x1), (2490,3130),
                  [2500,2600,2700,2800,2900,3000,3100], '价格')
    hist = panel(fig, 212, 281, (x0,x1), (-36,16), [-30,-20,-10,0,10], 'MACD')
    rail = panel(fig, 292, 324, (x0,x1), (0,32))
    price.plot(np.arange(x0,x1+1), close[x0:x1+1], c='#8a9eae', lw=.6, zorder=1)
    box(price, z['left'], z['right'], z['d'], z['g'])
    # P has no left crossing. Render its known edge alone.
    price.plot([p['right']]*2, [p['d'],p['g']], c=CORE, lw=1.5)
    label(price, 307, 3053, 'P　左交点缺失', color=CORE, bold=True, align='left')
    price.plot([p['right'],301],[3053,3053], lw=.7, c=CORE)
    label(price, 425, 2917, 'Z　2808 至 2824', color=CORE, bold=True)
    price.plot([425,425], [2889,2824], c=CORE, lw=.7)
    for i in range(1,9):
        a,b,_,_,u,v,_ = seg[i]
        col = EC if i==2 else XC if i>=6 else INK
        price.plot([u,v],[a,b], c=col, lw=1.55, solid_capstyle='round', zorder=3)
        point(price,v,b,col,size=3.1)
    label(price, 800, 2655, '2655', dx=-6, dy=6, color=XC, bold=True, align='right')
    label(price, 872, 2549, '2549', dx=0, dy=-8, color=XC, bold=True, align='center')
    # Endpoint callouts stop on the plotted path. Confirmation guides do not
    # imply a price and run to the baseline, using dashed lines.
    for x, y, foot, text, color, ls in [
            (800, 3053, 2655, '回抽末端在第 800 柱', INK, '-'),
            (849, 2981, 2490, '回抽的快照证据在第 849 柱', CORE, (0,(3,2))),
            (872, 2909, 2549, '第 8 段在第 872 柱见低点', INK, '-'),
            (911, 2837, 2490, '第 8 段的快照证据在第 911 柱', CORE, (0,(3,2)))]:
        label(price, 698, y, text, align='right', bold=True, color=color, size=8.6)
        price.plot([705,x,x],[y,y,foot], lw=.66, c=color, ls=ls, zorder=.15)
    # Key the two kinds of plotted price, not the time of any trading decision.
    for x, color, text in [(270, '#8a9eae','收盘价'),(395,INK,'线段')]:
        price.plot([x,x+24], [2585,2585], c=color, lw=1 if x==270 else 1.55)
        label(price,x+33,2585,text,align='left',color=SUB,size=8.8)
    axis(price, [250,324,400,488,580,660,735,800,872,920])
    bars(hist, h, x0, x1, start, -1, .94)
    for a, b in start:
        for x in (a,b):
            hist.axvline(x, lw=.5, ls=(0,(2,2)), c=SUB, zorder=-2)
    label(rail,250,9,'段起点',align='right',dx=-7,bold=True,size=8.8)
    for (a,b), k, c in zip(start, 'EX', [EC,XC]):
        span(rail,9,a,b,f'{k}　{a+1}–{b}',c,offset=11)
    label(rail, 406, 9, '累加负柱绝对值', color=SUB, size=8.6)
    export(fig, '03-soymeal')


if __name__ == '__main__':
    demo = fixture()
    first(*demo[:2])
    second(*demo)
    third()
