from pathlib import Path
import csv,collections,json
private=Path(__file__).resolve().parent
p=private.parent/'define-beichi-048'
def read(name):
 with (p/name).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def save(path,rows):
 with path.open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
  w.writeheader();w.writerows(rows)
a=read('sentences.csv')
patch={17:'(娇：低点）',393:'(娇：后期的盘整类型）',1952:'(娇注，前面句有误。',1954:'）'}
for i,s in patch.items():
 old=a[i-1]['text']
 assert old.count(s)==1
 a[i-1]['text']=old.replace(s,'')
for i in (815,1289,1290,1291,1953):a[i-1]['voice']='editor'
assert a[1283]['voice']=='editor'
def byid(rows):
 m={r['id']:r for r in rows}
 assert len(rows)==len(m)
 return m
master=byid(a)
left,right=[byid(read(f'reader{i}.csv')) for i in (1,2)]
both=set(left)&set(right); union=set(left)|set(right)
assert union<=set(master)
skip={i for i in union if master[i]['voice'] not in ('body','reply')}
cards=[]
for r in a:
 i=r['id']
 if i in union-skip:
  row=r.copy()
  for n,src in enumerate([left,right],1):
   for k in ('role','sense','says'):row[k+str(n)]=src.get(i,{}).get(k,'')
  cards.append(row)
save(p/'corrected.csv',a)
save(p/'cards.csv',cards)
stats=dict(voices=collections.Counter(r['voice'] for r in a),reader1=len(left),reader2=len(right),skipped=sorted(skip),both=len(both-skip),only1=len(set(left)-set(right)-skip),only2=len(set(right)-set(left)-skip),role_different=sum(left[i]['role']!=right[i]['role'] for i in both-skip),sense_different=sum(left[i]['sense']!=right[i]['sense'] for i in both-skip),total=len(cards))
print(stats)
(private/'join.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2))
