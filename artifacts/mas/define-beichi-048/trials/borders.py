"""Additional cut and missing-geometry challenges. Never included in the precommitted case answers."""
from common import base,make,dump
from compare import scan
from benchmark import pairs,detail
out=[]
def probe(code,d,expect):
    y=[scan(d,m)[0] for m in 'AB']
    assert y==expect,(code,y)
    p,z=pairs(d)[0]
    out.append(dict(case=code,answers=y,segments=d['segments'],p=p,z=z,h=d['h']))
probe('before-Z',make(base[:11],4,{15:8,39:4},{3:[13,22]}),['no','no'])
probe('Z-left',make(base[:9]+[20,21],4,{15:8,39:4},{4:[16,19.5],5:[16,19.5],6:[17,19.5]}),['yes','missing'])
probe('E-length',make([15,11,14,13,19,16,21,20,22,21.5,23],4,{18:8,39:4}),['yes','yes'])
probe('priority',make([160,120,140,100,110,70,112,60,65,62],4,{},{3:[85,110],4:[70,115]}),['no','missing'])
probe('priority-internal',make([160,120,140,100,110,70,112,60,65,55],4,{},{3:[85,110],4:[70,115],8:[50,65]}),['no','missing'])
dump('trials/borders.json',out)
print([r['case'] for r in out])
