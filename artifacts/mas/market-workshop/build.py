"""Run from repo root via PYTHONPATH=src .venv/bin/python artifacts/mas/market-workshop/build.py"""
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

from chanlab.algo.kline import Kline, KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries
from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.bi import BiSeries

root = Path(__file__).resolve().parent
with (root / 'finance-charts-apple.csv').open() as f:
    rows = [[r[0], *[float(v) for v in r[1:6]]] for r in list(csv.reader(f))[1:]]
bars = tuple(Kline('AAPL','1d','Plotly',datetime.fromisoformat(r[0]).replace(tzinfo=timezone.utc), *r[1:]) for r in rows)

def snapshot(n):
    merged = MergedKlineSeries.derive_from(KlineTSeries(bars[:n]),{'initialization':'UP'},'015')
    fx = FenxingSeries.derive_from(merged,{},'019')
    bi = BiSeries.derive_from(fx,{'distance_mode':'strong'},'029')
    return [[*bi.explain(b.id)['raw_anchors'],b.start_price,b.end_price] for b in bi]

def build():
    import sys
    from zoneinfo import ZoneInfo
    sys.path.insert(0, str(root.parent / 'memo047-visualization/figures'))
    import chandata as lab
    d = lab.load()
    z = lab.scan_zhongshus(lab.as_segments(d, d.bi)).centers
    window = [v for v in z if d.bi[v.start][0] >= 430 and d.bi[v.terminal][2] <= 1040]
    checks = json.loads((root.parent / 'memo047-visualization/figures/checks.json').read_text())
    actual = [[d.bi[v.start][0], d.bi[v.terminal][2],v.low,v.high] for v in window]
    assert actual == checks['stroke_centers']
    h = lab.macd(d.c)[2]
    areas = [-a[a<0].sum() for a in (h[603:635],h[831:873])]
    assert round(areas[1]/areas[0],3)==checks['ratio_C_over_A']
    print(actual, [d.bi[v.confirmation][2] for v in window],areas)
    sample = [[d.t[i].astimezone(ZoneInfo('Asia/Shanghai')).strftime('%m/%d %H:%M'),d.o[i],d.h[i],d.l[i],d.c[i]] for i in range(810,922)]
    strokes = [[a-810,b-810,p,q] for a,p,b,q,_ in d.bi if 810<=a and b<=921]
    assert len(strokes)==7
    paths = {n:snapshot(n) for n in range(60,151)}
    for n,route in paths.items():
        for a,b,p,q in route:
            assert 0<=a<b<n and p in rows[a][2:4] and q in rows[b][2:4]
    data = dict(stock=rows[:150],paths=paths,sample=sample,strokes=strokes)
    (root/'index.html').write_text((root/'template.html').read_text().replace('__DATA__',json.dumps(data)))
if __name__ == '__main__':
    build()
