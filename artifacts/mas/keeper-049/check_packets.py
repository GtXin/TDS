from pathlib import Path
from tempfile import TemporaryDirectory
import csv,hashlib,shutil,json
import score
from score import here,base,read,index,mark
def save(file,rows):
 with file.open('w',newline='') as f:
  writer=csv.DictWriter(f,list(rows[0]),lineterminator='\n');writer.writeheader();writer.writerows(rows)
for scope,folder,source in [('open',base/'review',base.parent/'open.csv'),('seal',here/'seal',here/'held.csv')]:
 with TemporaryDirectory(dir=here) as tmp:
  tmp=Path(tmp)
  shutil.copy(folder/'packet.csv',tmp/'packet.csv')
  ctr=index(here/f'{scope}-key.csv')
  rows=read(tmp/'packet.csv')
  actual=[(r['id'],r['voice'],r['text']) for r in rows if r['id'] not in ctr]
  assert actual==[(r['id'],r['voice'],r['text']) for r in read(source)]
  assert len({r['id']for r in rows})==len(rows)
  assert all(r['voice'] in {'body','reply'} for r in rows if r['id'] in ctr)
  for phase in ['intro','midpoint']:
   data=read(here/f'{scope}-{phase}-key.csv')
   page=(folder/(phase+'.md')).read_text()
   assert len(data)==10 and all('| '+r['id']+' |' in page for r in data)
   for r in data:r['reason']='test'
   path=tmp/f'left-{phase}.csv';save(path,data)
   assert mark('left',phase,scope,directory=tmp)['pass_page']
   for issue in ['silent','swallowed']:
    wrong=[dict(r,verdict='fits')if r['verdict']==issue else r for r in data]
    save(path,wrong)
    assert not mark('left',phase,scope,directory=tmp)['pass_page']
  result=[]
  for r in rows:
   if r['voice'] not in ('body','reply'):continue
   k=r['id'];a=ctr.get(k,dict(A='outside',B='outside'))
   result.append(dict(id=k,A=a['A'],B=a['B'],groundA=0,groundB=0,reasonA='test',reasonB='test'))
  path=tmp/'left.csv'
  save(path,result)
  assert mark('left','packet',scope,directory=tmp)['all_complete_parts_passed']
  assert mark('left','half',scope,directory=tmp)['all_complete_parts_passed']
  for n in [1,2]:
   for r in result:
    if r['id']==list(ctr)[n-1]:r['A']='fits'
   save(path,result)
   assert mark('left','packet',scope,directory=tmp)['all_complete_parts_passed']==(n==1)
print('Verified both packet transfers, IDs, page gates, midpoint, pass/fail thresholds.')
