"""Write the fixed diagnostic examples before proponents see any output."""
from pathlib import Path
import json,csv
p=Path(__file__).resolve().parent
cases = []
def add(key,kind,source,points,expected,notes='',ranges=None):
    rows=[[a,b,min(a,b),max(a,b)] for a,b in zip(points,points[1:])]
    for i,r in (ranges or {}).items():
        rows[i][2:] = r
    assert all(l <= min(a,b) < max(a,b) <= h for a,b,l,h in rows)
    assert all((a[1]-a[0])*(b[1]-b[0])<0 for a,b in zip(rows,rows[1:]))
    cases.append((key,kind,source,json.dumps(rows),json.dumps(expected,ensure_ascii=False),notes))
add('C00','clear','empty',[],[[]])
add('C01','clear','L54:31-2',[25,16,21],[[]])
add('C02','lesson','L54:31-3',[25,16,21,11],[[dict(s=0,d=16,g=21,q=None)]])
add('C03','lesson','L54:31-5',[25,16,21,11,16],[[dict(s=0,d=16,g=21,q=None)]],'First reading up to contact with d1. Constructed prices.')
add('C04','lesson','L54:31-6; L54:41-2',[25,16,21,11,16,9,13],[[dict(s=0,d=16,g=21,q=5)],[dict(s=1,d=16,g=16,q=5)]],'Two permitted groupings on the same path, using g3 as the failed return.')
add('C05','lesson','L54:31-7',[25,16,21,11,15],[[dict(s=0,d=16,g=21,q=3)]],'Counterfactual g2 < d1. Translate the author’s sell point to evidence by L18:64.')
add('C06','lesson','L54:169-10',[16,21,11,16],[[dict(s=0,d=16,g=16,q=None)]])
add('C07','clear','L18:24-1',[16,21,11,15],[[]])
add('C08','border','L18:24-1 + choice of advancing one',[16,21,11,15,12],[[dict(s=1,d=12,g=15,q=None)]])
add('C09','border','L54:31-5 reflected',[5,14,9,19,14],[[dict(s=0,d=9,g=14,q=None)]],'Provisional symmetry at the upper edge.')
add('C10','border','L54:31-7 reflected',[5,14,9,19,15],[[dict(s=0,d=9,g=14,q=3)]])
add('C11','border','L18:64-1',[12,19,14,17,10],[[dict(s=0,d=14,g=17,q=None)]],'No return yet.')
add('C12','lesson','L18:64-1',[12,19,14,17,10,13],[[dict(s=0,d=14,g=17,q=4)]])
add('C13','border','L17:1055-2; L20:66-1..6',[8,13,10,15],[[dict(s=0,d=10,g=13,q=None)]],'Full ranges. Pair-only boundary would differ.',{0:[8,16],2:[7,15]})
add('C14','border','L54:45-1; L18:64-1',[12,19,14,17,10,13,8,11],[[dict(s=0,d=14,g=17,q=4),dict(s=4,d=10,g=11,q=None)]],'A distinct connector X3. Reuse of confirmation as next start is a proposal.')
add('C15','border','L18:24-8',[25,16,21],[[]],'Same evidence as C01. The preview to 11 has no certificate and was withheld at input.')
add('C16','border','L20:70-1',[12,19,14,17,10,15],[[dict(s=0,d=14,g=17,q=None)]],'Touches the fixed core, does not shrink it.')
add('C17','lesson','L60:20–26',[16,21,11,15],[[]],'Same as C07 but anchored at A1 following the separate incoming 25→16.')
add('C18','lesson','L60:20–26',[16,21,11,16],[[dict(s=0,d=16,g=16,q=None)]],'Same as C06. With separate incoming leg excluded B2=A1.')
add('C19','lesson','L60:20–26',[16,21,11,18],[[dict(s=0,d=16,g=18,q=None)]],'With separate incoming leg excluded B2>A1.')
add('C20','lesson','L17:285,387',[900,677,803,600],[[dict(s=0,d=677,g=803,q=None)]],'Units .001. Only the quoted bounds are given. External endpoints are illustrative.')
add('C21','lesson','L17:373-2,1055-2',[8,18,12,24],[[dict(s=0,d=12,g=18,q=None)]],'Author prices, intersection calculated from formula.')
add('C22','lesson','L33:32-2',[2860,2894,2877,2915],[[dict(s=0,d=2877,g=2894,q=None)]],'Reader one L14 reconstruction. 2860 and layout constructed. 2915 is not the core high.')
add('C23','lesson','L17:535, L18:40',[8,15,11,17,12,16],[[dict(s=0,d=11,g=15,q=None)]],'Reader one L10. Stable initial bounds.')
add('C24','lesson','L45:24–26',[5,12,8,14],[[dict(s=0,d=8,g=12,q=None)]],'Reader one L11. No movement-end decision.')
add('D12','diagnostic','L33:16; L42:112',[10,16,11,15,12,17,10,16,11,15],None,'Reader one L8. Nine pieces in a common core. Compare D11.')
for label,pts,limits in [
    ('C1',[9,17,12,15],(12,15,None)),('C2',[17,9,14,7],(9,14,None)),
    ('C3',[9,17,12],None),('C4',[8,15,4,7],None),
    ('C5',[18,10,15,8,13,9,14],(10,15,None)),('C6',[18,10,15,8,23,19],(10,15,4)),
    ('C7',[8,16,10,18,3,6],(10,16,4)),('B1a',[8,15,4,8],(8,8,None)),
    ('B1b',[8,15,4,7.99],None),('B2a',[18,10,15,8,23,15],(10,15,None)),
    ('B2b',[18,10,15,8,23,15.01],(10,15,4)),('B3',[18,10,15,8,23],(10,15,None)),
    ('B4',[8,15,4],None),('B11',[8,15,10,18,12,14,11],(10,15,None))]:
    add('R'+label,'border' if label[0]=='B' else 'clear','one-notes.md '+label,pts,
        [[dict(s=0,d=limits[0],g=limits[1],q=limits[2])]] if limits else [[]])
for label,pts,ranges in [
    ('B5',[8,15,4,7,5,9],{}),('B6',[10,20,15,26],{0:[8,24],1:[14,21],2:[12,27]}),
    ('B7',[18,10,15,8,23,19],{4:[14,23]}),('B8',[18,10,15,8,23,19,25,20],{}),
    ('B9',[18,10,15,8,23,19,25,18],{}),('B10a',[10,16,11,15,12,17,10,16,7,15],{}),
    ('B10b',[10,16,11,15,12,17,10,16,7,9],{}),('B12',[8,15,10,18,16,23,19],{}),
    ('L3',[20,15,19,10,15,6,13,2,10,3,12,1,9,0,5],{}),('L6',[20,10,19,8,18,9,16,6,14,5,17,10,25,21,29,19],{})]:
    add('R'+label,'diagnostic','one-notes.md '+label,pts,None,'Reader contrast.',ranges)
for j,(pts,limits) in enumerate([
    ([3,9,5,8],(5,8,None)),([9,3,8,5],(5,8,None)),([9,3,8],None),
    ([12,17,8,11],None),([12,17,8,12],(12,12,None)),
    ([20,12,17,8,12],(12,17,None)),([20,12,17,8,11],(12,17,3)),
    ([5,13,8,17,13],(8,13,None)),([5,13,8,17,14],(8,13,3)),
    ([10,15],None),([10,15,11],None)]):
    add('T%02d'%j,'border','two-notes.md',pts,
        [[dict(s=0,d=limits[0],g=limits[1],q=limits[2])]] if limits else [[]])
add('T11','diagnostic','two-notes.md',[10,16,13,18],None,'Price projection',{0:[10,19],2:[12,18]})
add('T12','diagnostic','two-notes.md',[20,12,17,8,11,6,10,4,9],None,'Restart')
add('T13','diagnostic','two-notes.md',[20,12,17,8,23,19,25],None,'Z versus departure')
for line in (p/'diagnostics.md').read_text().splitlines():
    if not line.startswith('| D'): continue
    key,number,note=map(str.strip,line.split('|')[1:4])
    add(key,'diagnostic','diagnostics.md',list(map(int,number.split(','))),None,note,
        {'D05':{0:[8,16],2:[7,15]},'D06':{3:[12,15]}}.get(key))
add('D11','diagnostic','L33:16-2..3',[10,20,8,21,18,22,16,19,11,14],None,'All six touch the fixed core. Last triple lacks a common price. Check the identity claim separately.')
with (p/'cases.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['id','kind','source','path','expected','notes'])
    w.writerows(cases)
print('rows',len(cases))
