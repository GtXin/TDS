"""Verify integer membership near boundaries independently of floating-point crossing representation."""
from common import *
from math import floor
from fractions import Fraction
from make_cases import build
def verify(d):
    total=0
    for c in d['centers']:
        for label,segment in [('left','s'),('right','e')]:
            if c[segment] is None:continue
            a,b,_,_,u,v,w=d['segments'][c[segment]]
            rising=a<b
            y=c['d'] if rising==(label=='left') else c['g']
            x=u+(v-u)*(Fraction(y)-Fraction(a))/(Fraction(b)-Fraction(a))
            if not u<=x<=v:
                assert c[label] is None
            else:
                assert floor(x)==floor(c[label]),(x,c[label])
                total+=1
    return total
for label,it in [('random',random_paths()),('cases',build()),('real',(d for _,d in real()))]:
    print(label,sum(verify(d) for d in it))
