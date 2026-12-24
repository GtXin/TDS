"""Classify open cards once, preserving both readings. No synthetic ground truth for missing lesson paths."""
from pathlib import Path
from collections import Counter
import csv
base=Path(__file__).parent
def rows(name):
    return list(csv.DictReader((base/name).open()))
r1,r2=({r['id']:r for r in rows('reader%d.csv'%i)} for i in [1,2])
hints={
 '24:22':'C01/C06 只验两枢和同向，级别缺',
 '24:24':'C06/C07/C08 面积，完成缺',
 '24:28':'人寿上涨，作者判背驰。C06 只模拟方向和次序，估算未验',
 '24:36':'上海盘整，先未创新高、再未成枢、后面积小。C09 类比第一处，异义',
 '25:22':'连续涨停，作者限制指标。当前无对应数据',
 '27:14':'C01/C06 排除一枢，百枢延伸未验',
 '27:16':'C01 一枢不能判本义，盘整另题',
 '29:41':'C14 模拟下行。后果 P2 另验',
 '37:18':'C01/C11/C12 异级和同一趋势未验',
 '37:20':'C03/C04 不回只是必要位置，完整结构未验',
 '37:22':'C06/C09/C10/C14/C15 两侧极值，窗口自选',
 '37:24':'缺次级别中枢，保留原文要求',
 '42:106':'P3 另验，不能用结束标记反推',
 '64:41':'仅给比较对 104→105 和 110→111，排除 108→109，缺全部原始数据'}
names={'结构':'结构','趋势':'趋势','指标':'指标','力度':'力度','背驰段':'背驰段','回枢':'回枢','盘整':'盘整','转折':'转折','终结':'终结','均线':'均线','微型':'微型','级别':'级别','时序':'时序','类中枢':'微型','异义':'异义'}
out=[]
for row in rows('cards.csv'):
    key=row['id']
    a=r1.get(key,{})
    b=r2.get(key,{})
    role={x.get('role') for x in [a,b]}
    sense=next(names[x.get('sense')] for x in [a,b] if x)
    loc=key[1:].split('-')[0]
    if loc in ['24:36','27:16']: sense='盘整'
    if loc in ['37:18','37:20','37:22','37:24','27:14']: sense='趋势'
    if loc=='27:22': sense='背驰段'
    if loc in ['24:24','25:22']: sense='指标'
    case=hints.get(loc,'原句留作定性题，未配独立路径') if role.intersection(['example','definition']) else ''
    out.append([key,sense,a.get('sense'),b.get('sense'),case])
with (base/'case-index.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['id','sense','reader1','reader2','case'])
    w.writerows(out)
print(len(out),Counter(r[1] for r in out),sum(bool(r[-1]) for r in out),sum(r[-1].startswith('原句') for r in out),sum(bool(r[2] and r[3] and r[2]!=r[3]) for r in out))
