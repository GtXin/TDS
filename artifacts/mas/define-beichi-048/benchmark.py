"""Third calculation for clause sensitivity. Independent programs are in trials/."""
from collections import Counter
from math import floor
def detail(d,p,z,mode,skip=''):
    s=d['segments']
    q=z['q']
    i=q+1
    up=p['gg']<z['dd']
    down=z['gg']<p['dd']
    moved=up or down
    a,b=s[z['e']][:2]
    sign=1 if up else -1
    if not moved:
        if skip=='strict' and (p['gg']==z['dd'] or z['gg']==p['dd']): sign=1 if p['gg']==z['dd'] else -1
        elif skip=='move': sign=1 if b>a else -1
        else: return 'no','overlap',{}
    if sign*(b-a)<0 and skip!='direction': return 'no','opposite',{}
    l,r,x=(s[p['e']][4],s[z['s']][4],s[z['e']][4]) if mode=='A' else (p['right'],z['left'],z['right'])
    if None in (l,r,x) or (l>=r and skip!='ordered'): return 'missing','geometry',{}
    v=s[min(i,len(s)-1)][5]
    def F(u,w):
        return sum(t*sign if skip=='signed' else max(t*sign,0) for t in d['h'][floor(u)+int(skip!='left'):floor(w)+int(skip!='right')])
    E,X=F(l,r),F(x,v)
    t=dict(E=[l,r,E],X=[x,v,X],m=E-X,delta=sign)
    if len(s)==i:
        if X>=E and skip!='early':return 'no','spent',t
        return 'wait','open',t
    peak=lambda j: sign*s[j][3 if sign>0 else 2]
    old=max(peak(j) if skip!='endpoints' else max(s[j][0]*sign,s[j][1]*sign) for j in range(p['e'] if skip=='shorter' else p['s'],i))
    b=sign*s[i][1]
    if b!=peak(i) and skip!='own': return 'no','internal',t
    if (b<old or (b==old and skip!='tie')) and skip!='record':return 'no','short',t
    if (X>E or (X==E and skip!='equal')) and skip!='power':return 'no','power',t
    return 'yes','pass',t

def pairs(d):
    return [(p,z) for p,z in zip(d['centers'],d['centers'][1:]) if z['q'] is not None]
def report(d,c,source,rows):
    diff=False
    for p,z in pairs(d):
        ans=[]
        for mode in 'AB':
            y,reason,t=detail(d,p,z,mode)
            c[mode+'.'+y]+=1
            c[mode+'_'+reason]+=1
            ans.append(y)
            if rows is not None:rows.append(dict(source=source,p=p['s'],z=z['s'],q=z['q'],mode=mode,y=y,reason=reason,**t))
            for skip in ('strict','move','direction','own','record','tie','power','equal','early','signed','left','right','endpoints','shorter','ordered'):
                alt=detail(d,p,z,mode,skip)[0]
                if skip in ('ordered','shorter'): assert y==alt
                if alt!=y:c[mode+'!'+skip]+=1
        c['pairs']+=1
        c['/'.join(ans)]+=1
        if ans[0]!=ans[1]:
            diff=True
            c['diff']+=1
    c['paths']+=1
    if diff:c['paths_diff']+=1
    if pairs(d):c['paths_any']+=1

if __name__=='__main__':
    from common import *
    from make_cases import build
    stats={}
    for label,it in [('random',enumerate(random_paths())),('real',real()),('cases',((r['id'],r) for r in build()))]:
        c=Counter()
        rows=[] if label!='random' else None
        for source,d in it:report(d,c,source,rows)
        stats[label]=dict(c)
        print(label,c)
        if rows:dump('trials/'+label+'-rows.json',rows)
    dump('trials/sensitivity.json',stats)
