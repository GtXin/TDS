"""Rebuild independent raw snapshots. Track changes instead of copying the final endpoints."""
import json
from pathlib import Path
from chanlab.algo._zhongshu_input import project_xianduans
from chanlab.algo.bi import BiSeries
from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.kline import KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries
from chanlab.algo.xianduan import XianduanSeries

source='samples/chan_table/dce-KQ.m-at-m_15m_20241028_20260819_{}_v20261108.csv'
raw=KlineTSeries.read_csv(*(source.format(t) for t in ('chan_table','context')))
ids={b.timestamp:i for i,b in enumerate(raw)}
assert len(ids)==10060
def snapshot(n):
    bars=KlineTSeries(raw[:n])
    merged=MergedKlineSeries.derive_from(bars,{"initialization":"UP"},"memo015")
    fx=FenxingSeries.derive_from(merged,{},"memo019")
    for bm in ('strong','weak'):
        pens=BiSeries.derive_from(fx,{'distance_mode':bm},'memo029')
        for xm in ('strong','weak'):
            xd=XianduanSeries.derive_from(pens,{'xd_mode':xm})
            segs=project_xianduans(xd,'0'*64)
            rows=[[s.start_price,s.end_price,s.low,s.high,s.start_x,s.end_x,ids[s.confirmed_at]] for s in segs]
            assert all(u<v<=w<n for *_,u,v,w in rows)
            yield f'{bm}/{xm}',rows

out={}
for x in [*range(1000),5497,5498,5499,10059]:
    for mode,segments in snapshot(x+1):
        history=out.setdefault(mode,[])
        if not history or history[-1]['segments']!=segments or x>=5497:
            history.append(dict(x=x,segments=segments))
    if x%100==99: print(x,flush=True)
frozen=json.loads(Path(__file__).with_name('real.json').read_text())
for k,h in out.items():
    print(k,len(h),[(r['x'],len(r['segments'])) for r in h])
    assert h[-1]['segments']==frozen[k]['segments']
Path(__file__).with_name('live.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
