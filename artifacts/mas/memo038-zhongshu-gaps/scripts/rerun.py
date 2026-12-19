import sys; sys.path.insert(0,'/tmp/review')
from common import *
EX={'ex1':[0,30,5,20,15,22,8,13,-5,2,-3],
'ex2':[18,12,16,13,30,15,35,20,26,21,40,30,34],
'ex3':[25,14,20,15,19,14.5,19.5,15.5,18.5,14,20,15,19.2,15.2,30,24,28],
'ex4':[10,20,15,18,15,22,18,25,21,24,19],
'ex5':[10,18,6,10,4,8,3]}
for tag,E in EX.items():
    P,info=recog_check(E)
    print('=====',tag,'E=',E)
    print(' strokes P=',P)
    for m,i in info.items(): print(' ',m,'match3each=',i['ok'],'confirmed',i['nconf'],'tail',i['ntail'])
    H=[max(E[k],E[k+1]) for k in range(len(E)-1)]; L=[min(E[k],E[k+1]) for k in range(len(E)-1)]
    print('  segs (L,H):',' '.join(f's{k}[{L[k]:g},{H[k]:g}]{"↑" if E[k+1]>E[k] else "↓"}' for k in range(len(H))))
    for name,segs in (('all',segs_from_E(E)),('confirmed_only',segs_from_E(E)[:info['strong']['nconf']])):
        r=scan_zhongshus(segs)
        print(f'  scan[{name}] n={len(segs)}')
        for c in r.centers:
            st,te=c.start,c.terminal; stop=te if te is not None else c.observed_stop-1
            mem=range(st,stop+1)
            GG=max(H[k] for k in mem); DD=min(L[k] for k in mem)
            print(f'    center s={st} e={te} q={c.confirmation} core[D,G]=[{c.low:g},{c.high:g}] members={stop-st+1} GG/DD=[{DD:g},{GG:g}] closed={c.closed} diag={c.diagnostics}')
        print('    unformed',r.unformed)
        print('    decisions',[(d.stage,d.index,d.outcome) for d in r.decisions])
