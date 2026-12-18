P=[100,80,90,82,92,66,74,68,76,58,64,52,70,57,80,76,88]
N=[12,8,8,8,10,6,5,6,12,6,14,10,8,12,5,10]
x=[100.0];T=[0]
for i,n in enumerate(N):
    for k in range(1,n+1): x.append(P[i]+(P[i+1]-P[i])*k/n)
    T.append(len(x)-1)
def ema(v,n):
    a=2/(n+1);o=[v[0]]
    for z in v[1:]: o.append(a*z+(1-a)*o[-1])
    return o
for f,s in((12,26),(24,52)):
    d=[a-b for a,b in zip(ema(x,f),ema(x,s))];e=ema(d,9);h=[a-b for a,b in zip(d,e)]
    print('==',f,s,'T',T)
    # groups of negative
    g=[];cur=None
    for i,v in enumerate(h):
        if v<-1e-12:
            if cur is None:cur=[i,i,0,0]
            cur[1]=i;cur[2]-=v;cur[3]=max(cur[3],-v)
        elif cur: g.append(cur);cur=None
    if cur:g.append(cur)
    print('neg groups',[(a,b,round(c,5),round(m,3)) for a,b,c,m in g])
    for nm,i,j in(('b',4,5),('c',8,11),('c1',8,9),('c2',10,11)):
        r=range(T[i]+1,T[j]+1)
        print(nm,T[i],T[j],'cut',round(sum(max(0,-h[k]) for k in r),3),'height',round(max(-h[k] for k in r),3),'lowDIF',round(min(d[k] for k in r),3),'hist at end',round(h[T[j]],3),'argmin h',min(r,key=lambda k:h[k]))
    r=range(T[5],T[11]+30)
    print('lowest DIF after b',round(min(d[T[4]:T[8]]),3),'max DIF in B',round(max(d[T[5]:T[9]]),3),max(range(T[5],T[9]),key=lambda k:d[k]),'max DEA in B',round(max(e[T[5]+3:T[9]]),3),'min DEA',round(min(e[T[4]:T[8]]),3))
    print('lowest DIF c+tail',round(min(d[T[8]:T[12]]),3),'h after b',[round(h[k],2) for k in range(T[5]-2,T[5]+10)],'first DIF>0',next((k for k in range(1,len(d)) if d[k]>0),None))
    print('h in c',[round(h[k],2) for k in range(T[8],T[12])])
