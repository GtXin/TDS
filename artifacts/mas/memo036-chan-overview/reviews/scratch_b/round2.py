def rng(p): return (min(p),max(p))
def cen(p):
    a=rng(p[0:2]);c=rng(p[2:4])
    return (max(a[0],c[0]),min(a[1],c[1])),(min(a[0],c[0]),max(a[1],c[1]))
P=[66,74,68,76,69,75,65,73,67,75]
g=[P[0:4],P[3:7],P[6:10]]
R=[rng(x) for x in g];print('groups',R,'share',max(a for a,b in R),min(b for a,b in R),'inner centers',[cen(x)[0] for x in g])
print('all Z touch [68,74]',all(min(P[i:i+2])<=74 and max(P[i:i+2])>=68 for i in range(0,9,2)))
for q in ([66,74,68,76],[58,64,52,70],[58,64,52,63],[58,67,52,63],[40,50,44,53],[80,90,82,92]): print(q,cen(q))
N=[12,8,8,8,10,6,5,6,12,6,14,10,8,12,5,10];print(len(N),sum(N),sum(N[8:11]))
