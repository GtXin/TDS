from pathlib import Path
import re,hashlib,csv,collections,json
folder=Path(__file__).resolve().parent
out=folder.parent/'define-zoushi-049'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def source(n):return Path(f'references/chan_theory/{n:03}.md')
def norm(s):return re.sub('[^a-zA-Z0-9\u4e00-\u9fff]','',s).lower()
# Ranges for main post, comments, reader quotations, editors.
assert json.loads((folder/'screen.json').read_text())['draw'][0]==47
body={17:(15,103),18:(10,66),19:(17,39),20:(24,90),33:(10,38),38:(10,38),42:(12,46),45:(12,36),47:(15,47),53:(10,44)}
question={
17:'117-119 129-131 141-145 155-157 173-181 193-197 207-213 233-235 245-249 267-281 291-295 309-313 323-329 347-349 359-369 393-401 417-419 437-441 481-483 495 507-509 519-521 529-531 541-549 559-561 571-573 589-593 605-607 617-619 629-637 647-649 659-665 681-687 697-699 709-711 721-725 737-741 805-809 853-857 873-881 895-897 911-915 925-935 949-955 961 967 973 983-985 995-999 1009-1019 1029-1031 1041-1049 1063-1071 1081-1085 1095-1099 1109-1111 1121-1125 1131 1141-1145 1151 1161-1169',
42:'64 70 76 94 100 106 112 118 124 130 136 142 148 154 160 166 178 184 190 196 202 208 214 220 226 232 238',
45:'58',
18:'',
19:'73-75 87-89 99-101 113-117 123-129 143-147 161-165 175-185 195-201 215-217 227-231 261-263 273-275 285-287 301-305 315-319 327 337-345 357-365 375-381 391-395 407-409 421-429 439-443 459-463 477-485 497-499 509-511 521-523 535-539 549-551 561-571 581-583 593-609 619-621 631-633 643-649 659-671 681-689 699-707 717-721 733-735 745-747 759-761 771-775 787-797 813-815 825-827 843-845 859-861 871-879 889-891 909-913 929-931 941-959 969-971 991-999 1011-1013 1023-1031 1045-1059 1069-1071 1081-1083 1095-1099 1125-1127 1145-1147 1163-1165 1181-1183 1199-1205 1217-1221 1231-1233 1249-1251 1261-1263 1273-1281 1293-1301 1317-1319 1329-1331 1341-1347 1363-1365 1377-1379 1389-1391 1403-1405',
20:'136-144 156-162 170-174 182-186 194-198 214-218 228-232 244-248 260-264 278-284 314-316 326-330 352-362 370-376 384-390 394-396 400-402 406-410 418-424 432-438 446-452 474-484',
33:'46-56 62-68 74-78 84-94 102-106 110-116 124-132 138-142 148-158 164-172 192-196 210 214 220 226 232 234 240 246 252 258 264 270 282 290 296 302 308 314 320 326 332 338 344 348 352 358',
38:'54 60 66 72 78 84 90 96 102 108 114 120 126 128 134 140 146 152 158 164 170 176 182 188',
47:'71 77 83 91 93 99 105 111 117 123 129',
53:'90 96 102 114 120 126 132 138 144 150 156'}
editor={17:'23 35 39 105 411 757 833',18:'14 46 48 60 68 88',19:'41 43 45 51 59 249 901 1153',20:'26 28 100 108 296 304 312',33:'30 34 40 96 118 272 274 276 362',38:'16 36 40',42:'48',45:'48',47:'49 63',53:'48-76'}
def inside(s,i):
 for pair in s.split():
  bounds=list(map(int,pair.split('-')))
  if bounds[0]<=i<=bounds[-1]:return True
 return False
def voices(n,i,t):
 k=(n,i)
 if inside(editor[n],i):return [('editor',t)]
 if k in {(45,40),(45,50)}:
  a,b=t.strip('=').split('=====',1);return [('editor',a),('reply',b)]
 if k==(18,78):
  a,b=t.split('每日解盘');return [('reply',a),('editor','每日解盘'+b)]
 if k==(38,170):
  parts=re.split(r'\s+={1,2}\s+|(?=  [23]、)',t)
  assert len(parts)==6,parts
  return list(zip(['question','reply']*3,parts))
 if k==(42,154):
  parts=re.split(r'\s+==\s+|\s+-{8}\s+',t)
  assert len(parts)==4,parts
  return list(zip(['question','reply']*2,parts))
 if k==(42,178):
  parts=re.split(r'\s+(?:==|－－－－|=)\s+',t)
  assert len(parts)==4,parts
  return list(zip(['question','reply']*2,parts))
 if k==(42,70):
  a,b=re.split(r'\s+==\s+',t);b,c=b.split('前天这段回复');c,d=re.split(r'\s+=\s+',c)
  return [('question',a),('reply',b),('question','前天这段回复'+c),('reply',d)]
 if inside(question[n],i):
  if n in (33,38,42,45,47,53) and (n!=33 or i>=210):
   hits=list(re.finditer(r'(?:[=＝]+|[-－]+)\s*\*\*',t))
   if hits:
    m=hits[-1];return [('question',t[:m.start()]),('reply',t[m.end():])]
   assert k in {(38,126),(47,83)},k
  return [('question',t)]
 return [('body' if i<=body[n][1] else 'reply',t)]
def glosssplit(v,t):
 pos=0
 for m in re.finditer(r'[(（](?:娇注|娇|娇加注|加注|注)[:：]',t):
  if m.start()<pos:continue
  yield v,t[pos:m.start()]
  at=m.end();depth=1
  while depth and at<len(t):
   depth+=int(t[at] in '(（')-int(t[at] in ')）');at+=1
  yield 'editor',t[m.start():at]
  pos=at
 yield v,t[pos:]
time=r'20[01][0-9]-\d\d-\d\d\s+\d\d[:：]\d\d[:：]\d\d'
def clean(t):
 t=re.sub(r'</?(?:span|strong|em|br)\b[^>]*>','',t)
 t=re.sub(r'!\[.*?\]\(.*?\)','',t)
 t=t.replace('*','').strip('* #').replace('486e105c010007pr','')
 t=re.sub(r'(?:缠中说禅|缠中说缠)\s*[：:]?\s*(?='+time+'|$)','',t)
 t=re.sub(r'[（(]?'+time+r'\s*[)）]?\s*(?:\[举报\])?',' ',t).strip()
 t=re.sub(r'\[?匿名\]\s*[^ ]*\s*','',t)
 t=re.sub(r'486e105c\w+', '', t)
 t=re.sub(r'^_+|_+$','',t).strip()
 if t.strip(' ：:') in ('wy1499','总书记','任我行','x股者','心宇','小糊小舞','两只老虎','demarking','yahwang','Anytime','空读','小明','石猴'):return ''
 if t.startswith(('Anytime ', '空读 ', '小糊小舞 ', '两只老虎 ')):t=t.split(None,1)[1]

 return t
rows=[];charts=[];sources=[]
for n,(start,end) in body.items():
 p=source(n);sources.append([n,str(p),digest(p)])
 for i,l in enumerate(p.read_text().splitlines(),1):
  if i<start or not l.strip() or (n,i) in {(17,19),(20,26)}:continue
  held=n==47 and i>47
  for path in re.findall(r'!\[.*?\]\((.*?)\)',l):
   f=p.parent/path
   charts.append([held,f'L{n}:{i}',str(f),digest(f) if f.is_file() else 'MISSING'])
  t=re.sub(r'</?(?:span|strong|em|br)\b[^>]*>','',l.strip())
  ix=0
  for a,x in voices(n,i,t):
   for v,b in glosssplit(a,clean(x)):
    for c in re.split(r'(?<=[。；？！;?!．])|(?<=\.)(?!\d)|(?<=\.)(?<!\d\.)(?=\d)',b):
     c=c.strip(' \t*-=＝－—')
     if len(c)<4 or not norm(c):continue
     ix+=1
     rows.append([held,f'L{n}:{i}-{ix}',n,i,ix,v,c])
sealed=[r for r in rows if r[0]]
openrows=[r for r in rows if not r[0]]
def save(p,records,delimiter=','):
 with p.open('w',encoding='utf-8',newline='') as f:csv.writer(f,delimiter=delimiter,lineterminator='\n').writerows(records)
def normid(row):return norm(row[-1])
protected={normid(r) for r in sealed if r[-2]!='editor'}
copies=[r for r in openrows if normid(r) in protected]
openrows=[r for r in openrows if r not in copies]
for d,f in [(sealed,folder/'held.csv'),(openrows,folder/'check.csv'),(copies,folder/'copies.csv')]:
 save(f,[['id','lesson','line','sentence','voice','text']]+[r[1:] for r in d])
def grams(t,k):return set(t[i:i+k] for i in range(len(t)-k+1))
def audit(base,k):
 big=' '.join(norm(t) for t in base)
 g=grams(big,k)
 for row in sealed:
  t=norm(row[-1])
  if len(t)>=4 and (t in big or grams(t,k)&g):print('match',row[1],t[:10],len(t))
audit([r[-1] for r in openrows],9)
audit([x.read_text() for x in Path('docs/memo').rglob('*.md')],9)
print('author',collections.Counter(r[-2] for r in openrows),'held',collections.Counter(r[-2] for r in sealed),'charts',len(charts))
opening,closed=({h for x,i,p,h in charts if x==flag} for flag in [False,True])
assert not opening & closed
assert len(rows)==len(set(r[1] for r in rows))
assert not {norm(r[-1]) for r in openrows}&{norm(r[-1]) for r in sealed if r[-2]!='editor'}
out.mkdir(exist_ok=True)
(out/'sentences.csv').write_bytes((folder/'check.csv').read_bytes())
save(out/'sources.tsv',[['lesson','source','sha256']]+sources,'\t')
for flag,target in [(False,out),(True,folder)]:
 save(target/'charts.txt',[['line','file','sha256']]+[row[1:] for row in charts if row[0]==flag],'\t')
counts=collections.Counter(r[5] for r in openrows)
def row(label,rows):
 c=collections.Counter(r[5] for r in rows)
 return f"| {label} | {len(rows)} | {c['body']} | {c['reply']} | {c['question']} | {c['editor']} | {c['body']+c['reply']} |"
report=['# Open packet','', 'Use sentences.csv in file order and the image references in charts.txt. Do not open the raw lessons or other images. Text is UTF-8. Each ID is a lesson, a physical source line, and an ordinal among retained fragments on that line.','',
'| Lesson | Rows | Body | Reply | Question | Editor | Author |','|---|---:|---:|---:|---:|---:|---:|']
report.extend(row(n,[r for r in openrows if r[2]==n]) for n in body)
report.extend([row('Total',openrows),'',
f'{len([1 for x,*_ in charts if not x])} linked image occurrences, {len(opening-{"MISSING"})} distinct byte sequences, {sum(1 for x,i,p,h in charts if not x and h=="MISSING")} unresolved image references. No chart is supplied for an unlinked mention. The sources and image references carry SHA-256 hashes.','',
f'Lesson 47 was drawn from four pre-screened lessons on this topic. The keeper searched memo Markdown for source references and shared passages. Everything after the chosen lesson’s main post, including questions, market notes and their images, is withheld. The duplicate check removed {len(copies)} matching fragments from the open set. The rehearsal waives the twenty-reply minimum. The draw, matching records and held packet remain with the keeper.','',
'Formatting, dates, user headers and separators are omitted. Chinese and Latin full stops, questions, exclamations and semicolons split sentences. Decimal points between digits remain. Each physical line or voice change ends a fragment. Fragments under four characters including punctuation are dropped. Read adjoining fragments together, especially around editor insertions. Source spellings and repetitions within the open material are retained.','',
'The main post is body. Subsequent author posts and answers are reply. Questions include reader comments and quotations embedded by readers. Marked glosses, editorial headings, the unrelated commentary at L33:276 and the reprint at L53:48–76 are editor. L53:40–44 follows a divider before the explicit reprint and has no explicit byline of its own. Retained as body provisionally, with authorship uncertain. These assignments require human review. Please report disputed IDs.'])
(out/'coverage.md').write_text('\n'.join(report)+'\n')
print('\n'.join(report[:20]))
