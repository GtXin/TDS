import sys; sys.path.insert(0,'/tmp/review')
from common import *
src=open('/tmp/review/randtest2.py').read()
exec(src[src.index('def scan_variant'):src.index('def segs_interior')])
def H_L(E): return [max(E[k],E[k+1]) for k in range(len(E)-1)],[min(E[k],E[k+1]) for k in range(len(E)-1)]
E1=[0,30,5,20,15,22,8,13,-5,2,-3]
S=segs_from_E(E1)
print('ex1 022 on s1.. (original start):',[(c.start+1,c.terminal+1 if c.terminal is not None else None,c.low,c.high) for c in scan_zhongshus(S[1:]).centers])
E2=[18,12,16,13,30,15,35,20,26,21,40,30,34]; H,L=H_L(E2)
Z1=[0,2,4]; Z2=[6,8]
print('ex2 Zn: C1 gn',[H[j] for j in Z1],'dn',[L[j] for j in Z1],'GG1',max(H[j] for j in Z1),'DD1',min(L[j] for j in Z1))
print('ex2 Zn: C2 gn',[H[j] for j in Z2],'dn',[L[j] for j in Z2],'GG2',max(H[j] for j in Z2),'DD2',min(L[j] for j in Z2))
print('ex2 ZG1=min(g1,g2)=',min(H[0],H[2]),'ZD1=',max(L[0],L[2]),' ZG2=',min(H[6],H[8]),'ZD2=',max(L[6],L[8]))
E4=[10,20,15,18,15,22,18,25,21,24,19]
print('ex4 base   :',scan_variant(segs_from_E(E4),False))
print('ex4 strict(touch closes):',scan_variant(segs_from_E(E4),True))
E5=[10,18,6,10,4,8,3]; H,L=H_L(E5)
for s in (0,1,2):
    print('ex5 window',s,'core',[max(L[s:s+3]),min(H[s:s+3])])
E3=[25,14,20,15,19,14.5,19.5,15.5,18.5,14,20,15,19.2,15.2,30,24,28]
c=scan_zhongshus(segs_from_E(E3)).centers[0]
print('ex3 members',c.start,'..',c.terminal,'count',c.terminal-c.start+1,'; 9th member counted from s1 is s9; from s0 is s8')
H,L=H_L(E3); print('ex3 per-member contact with [15,20]:',[ (j,L[j]<=20 and H[j]>=15) for j in range(14)])
