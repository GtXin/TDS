# sensitivity of b/c area to history before bar 0 and bars per segment (memo data otherwise)
P=[100,80,90,82,92,66,74,68,76,58,64,52,70,57,80,76,88]
N=[12,8,8,8,10,6,5,6,12,6,14,10,8,12,5,10]
def run(pre,N):
  cl=pre+[100.0];end=[len(cl)-1]
  for (a,b),n in zip(zip(P,P[1:]),N):
    cl+=[a+(b-a)*k/n for k in range(1,n+1)];end.append(len(cl)-1)
  def ema(x,n):
    r=x[0];o=[r]
    for v in x[1:]: r+=2/(n+1)*(v-r);o.append(r)
    return o
  d=[x-y for x,y in zip(ema(cl,12),ema(cl,26))];h=[x-y for x,y in zip(d,ema(d,9))]
  A=lambda lo,hi:round(sum(-v for v in h[lo+1:hi+1] if v<0),2)
  return A(end[4],end[5]),A(end[8],end[11])
print('base',run([],N))
print('rise before 70->100 in 30 bars',run([70+k for k in range(30)],N))
print('flat 100',run([100.0]*50,N))
for k in (8,9,11,12): M=N[:];M[4]=k;print('b bars',k,run([],M))
