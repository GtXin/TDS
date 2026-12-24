"""Build A-only packet in a separate folder. Release explicitly after reviewers are assigned."""
from pathlib import Path
from collections import Counter
import csv,hashlib,json,sys,shutil
priv=Path(__file__).resolve().parent
trial=priv.parent/'define-beichi-048'
p=trial/'trials/seal/packets'
p.mkdir(exist_ok=True,parents=True)
vault=priv/'release'
vault.mkdir(exist_ok=True,mode=0o700)
seed=(priv/'seed').read_text()
def read(path,delim=','):
 with path.open(encoding='utf8',newline='') as f:return list(csv.DictReader(f,delimiter=delim))
def save(path,data):
 with path.open('w',encoding='utf8',newline='') as f:csv.writer(f,lineterminator='\n').writerows(data)
def tok(name,i):return hashlib.sha256(f'{seed}/seal/{name}/{i}'.encode()).hexdigest()[:10]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
gold={r['token']:r for r in read(priv/'packet_key.csv')}
key=[['page','token','id','voice','gold','parent','basis']]
header=['token','voice','text']
for page in ('check1','check2'):
 rows=read(trial/'trials/packets'/f'{page}.csv')
 rows=rows[:2]+sorted(rows[2:],key=lambda r:tok('order',r['token']))
 a=[header]
 for i,r in enumerate(rows):
  t=tok(page,i)
  a.append([t,r['voice'],r['text']])
  if i>=2:
   g=gold[r['token']]
   key.append([page,t,'',r['voice'],g['gold'],'',g['basis']])
 save(p/f'{page}.csv',a)
inputs=read(priv/'held.csv')
assert sha(priv/'held.csv')==next(h for f,h in json.loads((priv/'freeze.json').read_text())['sha256'].items() if f.endswith('/held.csv'))
controls={
'L12:52-2':('板块轮动得快，追得越勤越容易跟错。','outside','只谈操作'),
'L12:56-3':('向上的趋势背驰，假如这一段末价只是碰到前面最高的价位，没有超过，那就不能算。','follows','A3 严格创新高'),
'L12:56-7':('向上比较趋势背驰，离开那一段的同向力度比进入的还大，也照样可以成立。','conflicts','A4 力度须严格减弱'),
'L12:60-2':('各位先把这一招学好，再谈别的。','outside','只谈学习'),
'L12:64-4':('下跌中，末价还在前面最低点之上，这个末点照样可以构成本级的趋势背驰。','conflicts','A3 未创新低'),
'L12:92-1':('按周线还是按日线，先想清楚你的钱是准备放多久的。','outside','只谈周期选择'),
'L12:96-1':('谈本级的趋势背驰，前后两段同向力度一模一样，肯定不算后面减弱了。','follows','A4 相等不取'),
'L12:126-1':('本级中枢连第二个也没有，围绕头一个的两段已经可以直接算成本级趋势背驰。','conflicts','A1 需相邻两枢'),
'L12:142-1':('看图时要仔细，向下离开的末价没有到那一段自己的最低价，就不能把那个末点认作向下的趋势背驰点。','follows','A3 末价取自身最低'),
'L12:174-2':('不管涨得多快，用来判断向上趋势背驰的两个中枢，外围要是重叠了，拿这两个就判不出向上的趋势背驰。','follows','A2 外围重叠否')}
a=[header];cnt=0;before_chart=''
for r in inputs:
 t=tok('part1',len(a))
 k=r['id']
 a.append([t,r['voice'],r['text']])
 key.append(['part1',t,k,r['voice'],'','',''])
 if r['voice']=='reply':cnt+=1
 if k in controls:
  s,g,b=controls[k]
  t=tok('part1',len(a))
  a.append([t,'reply',s])
  key.append(['part1',t,'','reply',g,k,b])
  cnt+=1
 if k=='L12:96-1':before_chart=t
 if cnt==29 and r['voice']=='reply':mid=len(a)-1
assert len(a)==69 and cnt==58
assert sum(r[1]=='reply' for r in a[1:mid+1])==29
assert len(set(r[1] for r in key[1:]))==len(key)-1
assert sum(r[4]!='' for r in key[1:] if r[0]=='part1')==10
save(vault/'part1.csv',a)
save(priv/'seal_key.csv',key)
chart,=read(priv/'charts.txt','\t')
assert sha(Path(chart['file']))==chart['sha256']
shutil.copyfile(chart['file'],vault/'chart.gif')
info=f'''# 封存练习

独立完成，只评甲案。每页采用 UTF-8，字段为 token、voice、text。按出现次序阅读。判词为 outside、fits、follows、conflicts、silent 或 swallowed。具体规则按文中给定的优先次序执行。

1. 先读 check1.csv 的两条 editor 指示，仅用该页练习规则判断十条 body。保存 check1.csv，字段为 token,verdict,reason。
2. 对 part1.csv 的前 {mid} 条数据逐句读到 {a[mid][0]} 为止，表头不计。只判 reply，参考前后文。
3. 暂停，按第 1 步的方法完成 check2.csv，使用第二页自己的规则。
4. 从第 {mid+1} 条数据继续，读至末尾。chart.gif 在 {before_chart} 之后。整包合并为一份 part1.csv，按原序提交全部 58 条 reply 的 token,candidate,verdict,inherited,reason，candidate 填 A，inherited 填 0 或 1。每题给简短理由。结果写入指定独立目录。
'''
(p/'instructions.md').write_text(info)
manifest={name:sha((p if name.startswith('check') else vault)/name) for name in ['check1.csv','check2.csv','part1.csv','chart.gif']}
(priv/'seal_freeze.json').write_text(json.dumps(manifest,indent=2))
if '--release' in sys.argv:
 for name in ('part1.csv','chart.gif'):
  if (p/name).exists():assert sha(p/name)==manifest[name]
  else:shutil.copyfile(vault/name,p/name)
 print('released')
print(info)
