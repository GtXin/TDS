"""Keeper only. Never hand out this file or keys."""
from pathlib import Path
from collections import Counter
import csv,hashlib,json
root=Path(__file__).resolve().parent
run=root.parent/'define-zoushi-049'
review=run/'trials/review'
private=root/'seal'
private.mkdir(exist_ok=True,mode=0o700)
def read(path):
 with path.open(encoding='utf-8-sig') as handle:return list(csv.DictReader(handle))
def save(path,fields,rows):
 with path.open('w',newline='',encoding='utf-8') as handle:
  w=csv.DictWriter(handle,fields,lineterminator='\n');w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
openrows=read(run/'open.csv')
old=read(run/'sentences.csv')
assert len(old)==len(openrows)==2625
assert all(all(a[k]==b[k]for k in a if k!='voice')for a,b in zip(old,openrows))
assert sum(a['voice']!=b['voice']for a,b in zip(old,openrows))==7
held=read(root/'held.csv')
# Controls extend a source paragraph at a fresh ordinal, never overwriting a real ID.
# Each explicitly uses a classification clause common to both definitions, or is unrelated.
controls=[
(44,'follows','同级别的一个趋势，不能只含一个本级别的中枢。'),
(148,'outside','下次的作业，仍请各位自己先看图，别急着看别人的答案。'),
(260,'conflicts','本级别的盘整，至少要有两个本级别的中枢。'),
(318,'follows','凡是下跌，拿本级别的中枢来数，至少要数出两个来。'),
(409,'outside','听音乐，用什么音响是一回事，有没有工夫静下来又是一回事。'),
(534,'conflicts','而同级别的上涨，只有一个本级别的中枢就足够了。'),
(564,'follows','只问图上圈出的这一段是否合乎盘整，恰有一个本级别中枢就可以。'),
(645,'outside','明天有空再上来答各位的问题。'),
(747,'conflicts','只要有两个同级别的中枢，连一个价位的高低都不必看，就可以断定这两个合起来是上涨。'),
(895,'follows','若说是一个上涨，里头总得找出至少两个该级别的中枢。'),
(1038,'conflicts','同一级别的下跌，只有一个本级别的中枢就够了。'),
(1147,'follows','把上涨、下跌都算在内，任何一个趋势都得有两个或两个以上的本级别中枢。'),
(1305,'outside','若每天只得收盘后半个钟头来看图，就别把时间全花在看消息上。'),
(1380,'outside','有些曲子只听一遍，当然听不出什么味道。'),
(1450,'follows','只取前后这两个同级别中枢，后者用来比较的最低价还高于前者用来比较的最高价，便合乎上涨。'),
(1476,'conflicts','若只看这两个中枢，后一个比较区间全在前一个之下，连一个价位都不挨着，这两个合起来就叫上涨。'),
(1573,'outside','抄一遍课文不难，难的是把自己的疑问写清楚。'),
(1769,'conflicts','单独一个本级别的中枢，无论如何都不合盘整的条件。'),
(1856,'follows','以同一个级别来说，只认一个盘整，其中就不能有两个该级别的中枢。'),
(1943,'follows','若说这三个中枢合起来是一次上涨，就不能是第二个向上移，第三个反倒整个移到第二个的下方。'),
(2009,'outside','看盘的时间少，更应该把每天的记录做好。'),
(2090,'conflicts','若一段中只含一个该级别中枢，它已同时符合本级别上涨和下跌的条件。'),
(2123,'outside','钱少的时候，把十几只股票的名字记全都费事。'),
(2200,'follows','如果这两个同级别中枢合起来算作一个上涨，就不可能同时算作一个下跌。'),
(2324,'conflicts','只要有了一个同级别中枢而尚未有第二个，这一段就已经符合了该级别趋势的条件。'),
(2359,'follows','这段有三个本级别中枢，就不合一个本级别盘整的条件。'),
(2430,'outside','手忙脚乱的时候，连买卖的数量都容易填错。'),
(2467,'follows','一个本级别的中枢，无论其区间宽窄，都不足以单独构成一个本级别的下跌。'),
(2509,'conflicts','只取前后两个中枢来比，若后者的比较区间全在前者之上，彼此不相交，这两个合起来恰好是下跌。'),
(2614,'follows','若只问本级别的盘整，所取这段恰有一个本级别中枢就合乎条件。')]
hidden=[
(5,'outside','算一笔买卖的实际成本，不要把手续费给忘了。'),
(24,'conflicts','只有一个本级别中枢的这一段，当然也合乎本级别上涨的条件。'),
(31,'follows','就一个级别说，盘整所含的该级别中枢只有一个。'),
(38,'outside','这场球的下半场比上半场好看得多。'),
(43,'conflicts','一个本级别盘整里必须有三个同级别中枢。'),
(46,'follows','说一个本级别的趋势，光有一个同级别中枢哪里够？'),
(54,'outside','论球迷的人数，不能只算到场看球的那些人。'),
(59,'conflicts','一个上涨，只要有两个本级别中枢就行，两个的高低次序完全无关。'),
(67,'follows','只看前后两个同级别中枢，后一个比较区间完全低于前一个，互不相交，便合乎一个下跌。'),
(71,'follows','就按一个级别数，有两个中枢的这一段，当然不合一个盘整的条件。')]
def pack(real,controls,dest,prefix):
 bypos={i:(v,t)for i,v,t in controls}
 rows=[];key=[]
 for i,r in enumerate(real,1):
  part=(i-1)//1000+1
  def add(k,v,t):rows.append(dict(id=k,voice=v,text=t,part=part))
  add(r['id'],r['voice'],r['text'])
  if i in bypos:
   assert r['voice'] in {'body','reply'}
   assert i==len(real) or (r['lesson'],r['line'])!=(real[i]['lesson'],real[i]['line'])
   verdict,t=bypos[i];k=r['id'].rsplit('-',1)[0]+'-'+str(int(r['sentence'])+1)
   assert t not in {s['text'] for s in real}
   add(k,r['voice'],t)
   key.append(dict(id=k,anchor=r['id'],part=part,A=verdict,B=verdict))
 assert len({x['id']for x in rows})==len(rows)
 assert set(Counter(x['part'] for x in key).values())=={10}
 assert len(key)==len(controls)
 assert {x['id']for x in key}.isdisjoint({x['id']for x in old+held+read(root/'copies.csv')})
 save(dest/'packet.csv',['id','voice','text','part'],rows)
 save(root/(prefix+'-key.csv'),['id','anchor','part','A','B'],key)
 half=(len(rows)+1)//2
 sel=lambda items:[x for x in items if x['voice'] in {'body','reply'}]
 report={'rows':len(rows),'authors':len(sel(rows)),'parts':[len([x for x in rows if x['part']==j]) for j in sorted(set(x['part']for x in rows))],'half':half,'last_before':rows[half-1]['id'],'first_after':rows[half]['id'],'authors_before':len(sel(rows[:half])),'sha256':sha(dest/'packet.csv')}
 return report
reports={'open':pack(openrows,controls,review,'open'),'seal':pack(held,hidden,private,'seal')}
(root/'packets.json').write_text(json.dumps(reports,indent=2)+'\n')
print('Open:',reports['open'])
