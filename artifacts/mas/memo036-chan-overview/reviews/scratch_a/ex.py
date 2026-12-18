from fractions import Fraction as F
P=[100,80,90,82,92,66,74,68,76,58,64,52,70,57,80,76,88]
N=[12,8,8,8,10,6,5,6,12,6,14,10,8,12,5,10]
iv=[(min(a,b),max(a,b)) for a,b in zip(P,P[1:])]
def ctr(i): s=iv[i:i+3]; return max(x[0] for x in s),min(x[1] for x in s),min(s[0][0],s[2][0]),max(s[0][1],s[2][1])
for i in range(14):
  zd,zg,dd,gg=ctr(i); print(i,P[i:i+4],'ZD,ZG',zd,zg,'DD,GG',dd,gg,'' if zg>zd else 'EMPTY')
# third-kind: after centre starting i, first leave+return
def third(i):
  zd,zg,_,_=ctr(i)
  for k in range(i+3,len(iv)-1):
    a,b=iv[k],iv[k+1]
    if P[k+1]>zg and b[0]>zg: return ('buy',P[k+2],k)
    if P[k+1]<zd and b[1]<zd: return ('sell',P[k+2],k)
for i in (1,5,9): print('third',P[i:i+4],third(i))
cl=[100.0]; end=[0]
for (a,b),n in zip(zip(P,P[1:]),N):
  cl+=[float(a+F(b-a)*k/n) for k in range(1,n+1)]; end.append(len(cl)-1)
def ema(x,n,warm=None):
  r=x[0]; o=[r]
  for v in x[1:]: r=r*(n-1)/(n+1)+v*2/(n+1); o.append(r)
  return o
def macd(f,s,g=9):
  d=[x-y for x,y in zip(ema(cl,f),ema(cl,s))]; e=ema(d,g); return d,e,[x-y for x,y in zip(d,e)]
def meas(h,d,lo,hi): z=[-v for v in h[lo+1:hi+1] if v<0]; return round(sum(z),3),round(max(z),3),round(min(d[lo+1:hi+1]),3)
for f,s in ((12,26),(24,52),(6,13),(8,17),(10,22),(16,35)):
  d,e,h=macd(f,s); print(f,s,'b',meas(h,d,end[4],end[5]),'c',meas(h,d,end[8],end[11]),'legs',meas(h,d,end[8],end[9]),meas(h,d,end[10],end[11]))
d,e,h=macd(12,26)
print('ends',end); print('after b',[(i,round(d[i],2),round(h[i],2)) for i in range(44,66)])
print('DIF at corners',[(P[k],round(d[end[k]],2),round(e[end[k]],2)) for k in range(17)])
print('max DIF,DEA in B..76', max(d[46:66]),max(e[46:66]))
# area continued until hist turns positive
def ext(lo): 
  i=lo+1
  while h[i]>=0:i+=1
  t=0;s=i
  while i<len(h) and h[i]<0: t-=h[i];i+=1
  return s,i-1,round(t,2)
print('whole negative humps b',ext(end[4]),'c1',ext(end[8])); 
runs=[];i=0
while i<len(h):
  j=i
  while j<len(h) and (h[j]<0)==(h[i]<0): j+=1
  runs.append((i,j-1,round(sum(h[i:j]),2)));i=j
print('runs',runs)
# sensitivity to bars per segment: swap c length
for r in (52,55,57,58,60,63,65,66,70):
  s=[(58,64),(52,64),(52,r)]; zd=max(x[0] for x in s);zg=min(x[1] for x in s);gg=max(64,r); print('rebound',r,zd,zg,'center' if zg>zd else 'no center','GG',gg,'separate' if gg<66 else 'touches')
for i in range(5,16): print(P[i],P[i+1],sum(iv[i])/2)
# segments via feature sequence
def feat(p,up): # down strokes if up
  return [(min(a,b),max(a,b)) for a,b in zip(p,p[1:]) if (b<a)==up]
print(feat([10,18,14,22,16,20,12],True),feat([10,16,13,24,18,22,15,20,16,23],True),feat([24,18,22,15,20,16,23],False))
print('--- whole humps by parameter')
for f,s in ((6,13),(12,26),(16,35),(24,52)):
  d,e,h=macd(f,s); runs=[];i=0
  while i<len(h):
    j=i
    while j<len(h) and (h[j]<0)==(h[i]<0): j+=1
    if h[i]<0: runs.append((i,j-1,round(-sum(h[i:j]),2)))
    i=j
  print(f,s,runs)
# warm-up dependence: prepend flat/falling prices
print('--- WX022 earliest-first scan (touch counts as inside)')
k=0
while k+2<len(iv):
  lo=max(x[0] for x in iv[k:k+3]);hi=min(x[1] for x in iv[k:k+3])
  if lo>hi: k+=1;continue
  e=None
  for j in range(k+3,len(iv)-1):
    r=iv[j+1]
    out=iv[j][0]<lo or iv[j][1]>hi
    if out and (r[1]<lo or r[0]>hi): e=j;break
  print('start',P[k],'->',P[k+1],[lo,hi],'ends with leaving',None if e is None else (P[e],P[e+1]))
  if e is None: break
  k=e+1
