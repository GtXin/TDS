"""Minimal witness to definiteness vs nonacceptance, checked independently of submitted reviews."""
from pathlib import Path
import json
out=Path(__file__).resolve().parent
def witness(last,extr=None,sign=1):
 values=[160,120,140,100,110,70,112,60,65,last]
 seg=[]
 for i,(a,b) in enumerate(zip(values,values[1:])):
  lo=min(a,b);hi=max(a,b)
  if i==3:lo=85
  if i==4:hi=115
  if i==8 and extr:lo=extr
  if sign<0:a,b,lo,hi=200-a,200-b,200-hi,200-lo
  assert lo<=min(a,b)<max(a,b)<=hi
  if i:assert (a-b)*(seg[-1][0]-seg[-1][1])<0 and seg[-1][1]==a
  seg.append([a,b,lo,hi,3*i,3*i+3,3*i+3])
 def center(first):
  for s in range(first,len(seg)-2):
   d=max(x[2] for x in seg[s:s+3]);g=min(x[3] for x in seg[s:s+3])
   if d<=g:break
  else:raise ValueError('no center')
  for e in range(s+2,len(seg)-1):
   a,b,l,h,*_=seg[e]
   if h<d or l>g:continue
   if (b>a and b>g and seg[e+1][2]>g) or (b<a and b<d and seg[e+1][3]<d):break
  else:raise ValueError('no exit')
  left=d if seg[s][1]>seg[s][0] else g
  return dict(s=s,e=e,q=e+1,D=d,G=g,DD=min(x[2] for x in seg[s:e]),GG=max(x[3] for x in seg[s:e]),left_exists=min(seg[s][:2])<=left<=max(seg[s][:2]))
 p=center(0);z=center(p['q'])
 assert tuple(p[k] for k in ('s','e','q'))==(0,2,3)
 assert tuple(z[k] for k in ('s','e','q'))==(3,6,7)
 assert not z['left_exists']
 direction=-1 if z['GG']<p['DD'] else 1 if p['GG']<z['DD'] else 0
 assert direction==-sign
 assert (seg[6][1]-seg[6][0])*direction>0
 assert (seg[8][1]-seg[8][0])*direction>0
 peak=lambda k:seg[k][3] if direction>0 else seg[k][2]
 limit=max(direction*peak(i) for i in range(8))
 new=direction*seg[8][1]>limit
 endpoint=seg[8][1]==peak(8)
 assert not(new and endpoint)
 return dict(segments=seg,P=p,Z=z,direction=direction,strict=new,endpoint=endpoint,prior=direction*limit)
examples=[witness(62),witness(55,50),witness(60,None,-1)]
(out/'priority_witnesses.json').write_text(json.dumps(examples,indent=2))
for m in examples:print(m['P'],m['Z'],m['strict'],m['endpoint'],m['prior'])
