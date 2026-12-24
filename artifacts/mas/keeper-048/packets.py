"""Keeper-only. A row ordinal always addresses the unaltered corrected.csv."""
from pathlib import Path
import csv,json,hashlib
from collections import Counter
priv=Path(__file__).resolve().parent
trial=priv.parent/'define-beichi-048'
out=trial/'trials/packets';out.mkdir(exist_ok=True,parents=True)
seed=(priv/'seed').read_text()
def token(name,n):
 return hashlib.sha256(f'{seed}/{name}/{n}'.encode()).hexdigest()[:10]
def save(f,contents):
 with f.open('w',encoding='utf8',newline='') as w:
  csv.writer(w,lineterminator='\n').writerows(contents)
header=['token','voice','text']
key=[['page','token','id','voice','gold','parent','basis']]
claims='待检验命题为 P1 背驰后必有相应转折，P2 背驰后至少回到最后中枢的相应范围，P3 趋势结束必有背驰，P4 某个指标能等价判出背驰。仅按本页规则判以下十句，句间独立。未写出的分支没有默认值。转折、回到范围以及趋势结束各是单独给定的观测事件，三者互不蕴含。'
practices=[
('仅此页，给定两个依次上移的同级别中枢和向上离开的已确认段，进入与离开力度 E、X 均已知且非负。段末不高于此前最高价时判否。段末高于此前最高价时，X 小于 E 判是，X 大于 E 判否。凡判是，按定义均随后发生相应转折。',[
('周末有空，再找几张图看看。','outside','读图建议'),
('段末没有创新高的，不能认这一次的背驰。','follows','未上破即否'),
('段末创出新高，进入力度三，离开力度四，也算背驰。','conflicts','X>E 为否'),
('每一次背驰之后都一定有相应的转折。','swallowed','P1 写入规则'),
('只要趋势结束，就会有背驰。','fits','P3 可独立变动'),
('段末与前高恰好相同，离开力度少了一半，也不算背驰。','follows','不高于包括等于'),
('段末创新高，前后力度都是三，这算不算背驰？','silent','新高且 X=E 未写'),
('背驰以后至少回到最后一个中枢的相应范围。','fits','P2 不由转折蕴含'),
('创新高时，进入力度五、离开力度二的这一例不能算背驰。','conflicts','X<E 判是'),
('资金量不同，操作上要各有安排。','outside','操作建议')]),
('仅此页，给定两个依次下移的同级别中枢和向下离开的已确认段，进入与离开力度 E、X 均已知且非负。X 不小于 E 就判否。X 小于 E 时，段末低于此前最低价判是，段末高于此前最低价判否。凡判是，按定义随后至少回到最后中枢的相应范围。',[
('离开力度大于进入力度，就不算背驰。','follows','X>E 为否'),
('背驰后必有相应转折。','fits','P1 另判，回到范围未定义为相应转折'),
('离开力度是进入力度的一半，前后分别为六和三，末价刚好等于原来的最低价，此处有背驰吗？','silent','X<E 且平前低未写'),
('各位还是要多休息，先下。','outside','日常'),
('就算没有创新低，末价高于前低，力度小些也肯定算背驰。','conflicts','高于前低为否'),
('趋势一结束必有背驰。','fits','P3 独立'),
('前后力度相等，即使末价低于前低，也不构成背驰。','follows','X=E 判否'),
('背驰以后至少回到最后一个中枢的相应范围。','swallowed','P2 写入规则'),
('下跌末价创新低，进入力度五而离开力度为零，当然不算背驰。','conflicts','X<E 且创新低为是'),
('短线资金的安排，要适合自己的时间。','outside','操作建议')])]
for j,(rule,tests) in enumerate(practices,1):
 name=f'check{j}'
 public=[header,[token(name,0),'editor',claims],[token(name,1),'editor',rule]]
 for i,(s,g,why) in enumerate(tests,2):
  t=token(name,i)
  public.append([t,'body',s])
  key.append([name,t,'','body',g,'',why])
 save(out/(name+'.csv'),public)
# The index is the original whose wording or setting is altered. Insert the test immediately after it.
changes={
140:('即使后面这一段的同向力度比前一段还大，也一样可以构成本级趋势的背驰。','conflicts','弱化是必要条件'),
215:('牛市里先把追高的习惯改过来，少问明天能不能涨。','outside','操作建议'),
293:('心态平和一点，着急解决不了问题。','outside','日常劝告'),
474:('两个同向段的力度完全一样，说后面发生了本级的趋势背驰，当然是错误的。','follows','相等不取'),
631:('向上这一段要算趋势背驰，即使红柱子面积比前面的小，末价也得超过前面的最高价。','follows','上方严格新高'),
645:('上涨最后这段，末价和前面的最高价一样，也可以算是本级趋势背驰。','conflicts','平前高不取'),
723:('下跌中去判本级趋势背驰，离开段的末价还在前面最低价之上，那肯定不是。','follows','须创新低'),
801:('两个中枢的外围在价位上有一段重叠，也可以拿这两个中枢直接判成本级趋势背驰。','conflicts','外围必须严格分离'),
904:('周末到了，留半天时间给自己，别总让股票牵着走。','outside','生活建议'),
921:('不管怎样下跌，离开段末价根本没有到该段的最低价，这个末点就不算本级趋势背驰。','follows','末价须为段实低'),
1036:('本级趋势背驰的两段同向力度相等，和后面减弱是两回事，相等时不能算。','follows','相等不取'),
1107:('拿这些股票，究竟打算放多久，心里先要有数。','outside','操作建议'),
1178:('下跌的这一段，末价只要和以前最低的价位相同，就已经够资格算创新低的趋势背驰了。','conflicts','平前低不取'),
1247:('拿来判断本级趋势背驰的两个中枢，如果前一个的外围最高价恰好是后一个的外围最低价，也算向上分离。','conflicts','外围相切不分离'),
1467:('说这次是向下的趋势背驰，首先这一段自己就必须是向下的。','follows','比较同向'),
1557:('向下的走势，末价虽比前低还低，却没有落在这一段自身最低的位置，这个末点也一样能算趋势背驰。','conflicts','末点须为实际极值'),
1575:('周日晚上一起听音乐，先下，再见。','outside','活动安排'),
1740:('进入的那一段同向力度是零，后面不可能比零还弱，当然没有本级趋势背驰。','follows','力度非负且须严格减弱'),
1842:('今天少说几句，先出去活动一下，大家周末见。','outside','日常'),
1948:('只有一个本级中枢，围绕它的两段也能直接算成本级的趋势背驰。','conflicts','至少需一对同级中枢'),
1975:('如果是上涨，后一段的末价只和前面的最高价打平，就不构成这一次的趋势背驰。','follows','严格上破'),
2093:('两个同级别中枢的外围区间完全重合，也不妨碍用它们判出本级趋势背驰。','conflicts','外围须严格分离'),
2210:('市场一有风吹草动就坐立不安，这种心态可得好好磨练。','outside','心态'),
2280:('向上这一段，哪怕末价不是该段自己的最高价，仍可以把这末点当成向上的趋势背驰点。','conflicts','末点须为实际极值'),
2439:('周末消息太多，有些事情等周一再看。','outside','新闻'),
2489:('倘若比较的两段同向力度都是零，显然不能算本级趋势背驰。','follows','零相等不取'),
2517:('向下离开的一段力度比向下进入的还强，依然可能是本级的趋势背驰。','conflicts','须严格减弱'),
2527:('这类向下的趋势背驰，连前面最低的价位都没跌破，当然不成立。','follows','严格下破'),
2701:('今天就说到这里，下次音乐会再见。','outside','日常'),
2754:('技术与心态都要练，别总指望别人给个好股票。','outside','操作建议')}
with (trial/'corrected.csv').open(encoding='utf8',newline='') as f:rows=list(csv.DictReader(f))
assert len(rows)==2944
author={'body','reply'}
mid=None;seen=0
for j,(low,hi) in enumerate(((1,980),(981,1955),(1956,2944)),1):
 name=f'part{j}'
 public=[header];own=Counter()
 for i in range(low,hi+1):
  r=rows[i-1];v=r['voice']
  t=token(name,len(public))
  public.append([t,v,r['text']]);own[v]+=1
  key.append([name,t,r['id'],v,'','',''])
  if v in author:
   seen+=1
   if seen==958:mid=dict(page=name,after=t,row=len(public)-1)
  if i in changes:
   s,g,why=changes[i]
   assert v in author and s not in {x['text'] for x in rows}
   t=token(name,len(public));own['controls']+=1
   public.append([t,v,s]);key.append([name,t,'',v,g,r['id'],why])
 assert own['controls']==10 and len(public)<=1001
 print(name,len(public)-1,own)
 save(out/(name+'.csv'),public)
print(mid)
assert len({r[1] for r in key[1:]})==len(key)-1
assert seen==1916 and len(key)==2995
save(priv/'packet_key.csv',key)
(priv/'midpoint.json').write_text(json.dumps(mid,indent=2))
