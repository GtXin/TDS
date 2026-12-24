from pathlib import Path
import csv
root=Path(__file__).resolve().parent
review=root.parent/'define-zoushi-049/trials/review'
private=root/'seal'
claims=['走势类型终要完成。','完成走势至少含一枢。','任意走势可分解。','分解是否唯一。','同向两段能否相接或合并。','趋势结束与背驰、盘整结束与第三类点的关系。']
def page(dest,prefix,name,side,title,scope,rule,items):
 assert len(items)==10 and len({s for v,s in items})==10
 assert [sum(v==value for v,s in items)for value in ('swallowed','silent')]==[1,1]
 lines=['# '+title,'','本页单独作答。只按下列规则和本页题域逐句判定，采用协议第 7 步的六种裁决，不能从其他版本补条款。请提交 '+f'`{side}-{name}.csv`'.replace('SIDE','<side>')+'，表头为 `id,verdict,reason`，每行用一句话说明理由。','',
 '## 本页题域','',scope,'','## 待验命题','']+['C'+str(i)+'　'+c for i,c in enumerate(claims,1)]+['','## 本页规则','',rule,'','## 句子','','| id | 原句 |','|---|---|']
 with (root/f'{prefix}-{name}-key.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['id','verdict'])
  for i,(v,s) in enumerate(items,1):
   k=f'{name[:1].upper()}{i:02}'
   lines.append(f'| {k} | {s} |');w.writerow([k,v])
 (dest/(name+'.md')).write_text('\n'.join(lines)+'\n')
scope='给定同一级别的一列已闭合中枢，含已查明的空列。首末指定，不跳枢。每枢给出一个确定的闭比较区间，记为 [低,高]，不另算取价。只问整列与哪一类相容。三个类型是盘整、上涨、下跌。题目中的数值均为直接给定的比较区间。'
many='两个及以上时，每对相邻枢均满足后低高于前高，判上涨。每对均满足后高低于前低，判下跌。其余多枢列排除三类。'
page(review,'open','intro','SIDE','初读前的独立判句',scope,'已查定的空列排除三类。'+many+'任意走势都能分解为同级别走势类型的连接。',[
('outside','记账时应把每一笔手续费单列。'),
('follows','[2,4]、[6,8] 两枢按此顺序可以作上涨。'),
('conflicts','[8,9]、[3,5] 合起来是上涨。'),
('silent','全列恰有一枢 [4,7]，这一列合乎盘整。'),
('follows','[1,3]、[3,4] 的相邻边相接，整列不能作上涨。'),
('outside','上课前请把图放大，便于看清标价。'),
('swallowed','任意走势都可以分解为同级别走势类型的连接。'),
('conflicts','已查明为空的这一列仍合乎下跌。'),
('follows','[9,11]、[6,7]、[1,4] 可以作下跌。'),
('outside','下课后再讨论怎样保存图片。')])
page(review,'open','midpoint','SIDE','中途的独立判句',scope,'仅有一枢时判盘整，即使其比较区间只含一个价也一样。'+many+'每个走势类型终将完成。',[
('follows','[9,9] 单独一枢合乎盘整。'),
('outside','第一张图的横轴按分钟标时间。'),
('swallowed','任何走势类型终要完成。'),
('conflicts','[6,8]、[5,7] 合起来是下跌。'),
('follows','[4,5]、[7,8]、[1,2] 先升后降，整列排除三类。'),
('outside','昨天的讲义多印了两份。'),
('conflicts','只取 [12,14] 一枢便符合上涨的条件。'),
('follows','[7,9]、[1,6] 合起来可以作下跌。'),
('silent','已经查清的空列，盘整、上涨、下跌三种都不合。'),
('outside','这个问题留到明天开课前再问。')])
page(private,'seal','intro','SIDE','独立判句一',scope,'已查定的空列排除三类。仅有一枢判盘整。每一段完成走势都至少含一个本级别中枢。',[
('follows','单独 [12,18] 一枢满足盘整条件。'),
('outside','切换画面时可保留原图的颜色。'),
('conflicts','空列符合下跌。'),
('outside','这份记录晚些时候再印。'),
('silent','[1,3]、[5,9] 连起来算上涨。'),
('conflicts','恰有一枢时，整列可以作下跌。'),
('follows','若空列的范围已经查清，便能排除三类。'),
('swallowed','任何已完成的走势至少包含一个同级别中枢。'),
('outside','下周还要核对报价的单位。'),
('follows','只有一个中枢时，不符合上涨的条件。')])
page(private,'seal','midpoint','SIDE','独立判句二',scope,'已查定的空列排除三类。'+many+'同级别走势类型的分解永远只有一种。',[
('follows','[7,8]、[10,15]、[17,18] 三枢合乎上涨。'),
('silent','只有 [9,11] 这一枢的整列符合盘整。'),
('follows','[16,18]、[13,15] 两枢可以作下跌。'),
('outside','录音到这里暂时停一下。'),
('conflicts','[4,7]、[7,10] 两枢算上涨。'),
('swallowed','同级别走势类型的分解是唯一的。'),
('outside','早市休息时再来讨论。'),
('conflicts','查明为空的这一列符合盘整。'),
('follows','给定的两枢 [8,12]、[8,13] 不能合起来作下跌。'),
('outside','记录时间时不必写到秒。')])
