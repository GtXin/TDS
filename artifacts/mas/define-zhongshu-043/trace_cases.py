"""Index every card either reader labelled definition/example by its source situation."""
import csv
from pathlib import Path
p=Path(__file__).resolve().parent
groups = [
('L17', '45 47 201 299 383 385 767 1055 1103 1129','C01 C02 C07 C15 C21','共同价格与已确认部件'),
('L17','217 239 285 317 387','C20','580991 区间。日线分组只能核对给出的范围'),
('L17','373','C21','原数三段'),
('L17','565','RC1 RC2','方向'),
('L17','977','—','单位K线初始化'),
('L18','24','C01 C02 C07 C15 C21','三段交集与完成证据'),
('L18','52','C14','同层连接。跳空不在当前输入合同内'),
('L20','30 32 34','C23 C14','形成后延伸或再成'),
('L20','36','RB8 RB9','外围与核心'),
('L20','48','—','同价封板不符合非零交替段'),
('L20','62 66 68 126','RC1 RC2 C13 RB6 T11','双方向、实际极值与 Z 段'),
('L20','76 220 286 332 334 398 412','C11 C12 C16','离开与回试。只测关系，不复原行情'),
('L20','176 206 208','C14 C23 D12','延伸、新生与升级的区分'),
('L20','364 392','C01 C15 C21','部件和层级前提'),
('L33','16 198 200 308 358','D11 D12 RB10a RB10b','九段或另一级别的解释'),
('L33','24 26 28 240 344','C11 C12 C16','离返。跳空与力度另议'),
('L33','32','C22','已给核心与外围高点，补画其他点'),
('L33','160 258','—','另一个递归起点'),
('L42','112 160','D12 RB8 RB9','同级分解、扩展与外围'),
('L45','24 26 42 46','C24 C15','最早形成。走势结束另议'),
('L54','27 29 31 37 39 41','C01 C02 C03 C04 C05 C06','最初三段与两种分组'),
('L54','45 47 49 51 55 57 59 61 63 65 79 177','RL3 C14 T12','连接与多义。只比较本层输出'),
('L54','67 93 97 103 115 135 139 145 151 157','C11 C12 C16','离返，走势级别和完整原行情不可复原'),
('L54','75','—','低于输入级别的运动后缀'),
('L54','169','C06 RB1a RB1b','单价'),
('L60','20 22 24 26 28 30 32 36','C17 C18 C19','起算点及相等边界'),
('L60','46 48 54 58','C15 RL6','层次及待确认段'),
('L63','21 23 47','C15 C21','给定线段的级别与形成。无原图全价'),
('L83','25 29','—','上游结构或经验命题'),
('L83','45 53 69 73 75','C11 C12 C16','未归与已归。只测抽象关系')]
cases = {c['id'] for c in csv.DictReader((p/'cases.csv').open())}
lookup={(lesson,n):(ids,scope) for lesson,lines,ids,scope in groups for n in lines.split()}
rows=[]
for c in csv.DictReader((p/'cards.csv').open()):
    if not {c['role_one'],c['role_two']}&{'definition','example'}:continue
    label=c['id'].split('-')[0]
    ids,scope=lookup.get(tuple(label.split(':')),('—','层级、走势分类、词义、历史图例或下游判断。保留原句作文字审查'))
    assert ids=='—' or set(ids.split()) <= cases
    rows.append([c['id'],ids,scope,c['says']])
with (p/'case-trace.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['card','related_paths','limits','reader_gloss'])
    w.writerows(rows)
print(len(rows),sum(r[1]!='—' for r in rows))
