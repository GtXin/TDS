from pathlib import Path
import re,hashlib,csv,collections,json
folder=Path(__file__).resolve().parent
out=folder.parent/'define-beichi-048'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def source(n):return Path(f'references/chan_theory/{n:03}.md')
def norm(s):return re.sub('[^a-zA-Z0-9\u4e00-\u9fff]','',s).lower()
# Ranges for main post, comments, reader quotations, editors.
body={12:(12,44),17:(15,103),24:(10,44),25:(10,38),27:(10,66),29:(29,95),37:(10,30),42:(12,46),45:(12,36),64:(23,53)}
question={
12:'78-80 106-108 114-122 136-138 148-150 180',
17:'117-119 129-131 141-145 155-157 173-181 193-197 207-213 233-235 245-249 267-281 291-295 309-313 323-329 347-349 359-369 393-401 417-419 437-441 481-483 495 507-509 519-521 529-531 541-549 559-561 571-573 589-593 605-607 617-619 629-637 647-649 659-665 681-687 697-699 709-711 721-725 737-741 805-809 853-857 873-881 895-897 911-915 925-935 949-955 961 967 973 983-985 995-999 1009-1019 1029-1031 1041-1049 1063-1071 1081-1085 1095-1099 1109-1111 1121-1125 1131 1141-1145 1151 1161-1169',
24:'48-58 66-68 78-80 88-90 100-114 124-126 134 142-144 156-158 166-168 178-182 190-192',
25:'58 62 64 100 102 118 124 130-132 140-142 150 166 170 176 184-186 192 196 202 212 218 228 244 248-250 262 268 274 280 282 292 300 312-314 320 328 334-336 350 358-360 366-372 378-380 392-394 406-408 418-420 428-430 440-442 456-458 466-468 478-480 490-492 500-504 512-514 524-530 546 556-560 568 578 590 600 608-612',
27:'74-76 84-86 94-96 104-106 114-120 132-136 144-146 158-160 178-200 204-212 218-244 260 266 272-274 284 290 296 302 308 314 320 326 332 336 342 346-350 360 366 372 378 390 396 408-410 424 430 436 442 446-454 464 470 476 478 484 490 496 502 508 514 520 526 530-538',
29:'127-129 137-139 147-153 159-161 169-171 181-183 191-205 215-217 227-231 243 253-255 271 279-291 299-301 313-315 321-327 335-337 345-347 353 361 369-371 379-381 389-393 401 407',
37:'60-66 72 78 80 86 92 98 104 110 116 122 128 134 140 148 154 160 166',
42:'64 70 76 94 100 106 112 118 124 130 136 142 148 154 160 166 178 184 190 196 202 208 214 220 226 232 238',
45:'58',
64:'359 367 373 379 385 391 397 403 409 415-417 423 427 435 441 447 503 507 511 519-521 531 537 543'}
editor={12:'48 68',17:'23 35 39 105 411 833',24:'46 208 212 216',25:'40 52 70 92 108 400',27:'62 162 168 172',29:'67 97 107 359',37:'28 32 40 42 54',42:'48',45:'48',64:'249 449 467'}
def inside(s,i):
 for pair in s.split():
  bounds=list(map(int,pair.split('-')))
  if bounds[0]<=i<=bounds[-1]:return True
 return False
def voices(n,i,t):
 k=(n,i)
 if inside(editor[n],i):return [('editor',t)]
 if k in {(42,154),(27,514)}:
  pattern=r'\s+==\s+|\s+-{8}\s+' if n==42 else r'\s+==\s+|  (?=谢谢缠姐姐)'
  parts=re.split(pattern,t)
  assert len(parts)==4,parts
  return list(zip(['question','reply']*2,parts))
 if k==(64,423):
  j=t.index('[匿名]')
  return [('editor',t[:j])]+voices(n,417,t[j:])
 if k==(25,62):
  j=t.index('看来各位');return [('question',t[:j]),('reply',t[j:])]
 if k==(29,395):
  j=t.index('2、');return [('reply',t[:j]),('question',t[j:])]
 if k==(37,98):
  parts=re.split(r'== | = (?=你要好好)|(?=[23]、)',t)
  assert len(parts)==6,parts
  return list(zip(['question','reply']*3,parts))
 if k==(42,178):
  parts=re.split(r'\s+(?:==|－－－－|=)\s+',t)
  assert len(parts)==4,parts
  return list(zip(['question','reply']*2,parts))
 if k==(42,70):
  a,b=re.split(r'\s+==\s+',t);b,c=b.split('前天这段回复');c,d=re.split(r'\s+=\s+',c)
  return [('question',a),('reply',b),('question','前天这段回复'+c),('reply',d)]
 if inside(question[n],i):
  if k not in {(27,390),(27,396),(27,520),(27,526)}:
   hits=list(re.finditer(r'(?:[=＝]+|[-－]+)\s*\*\*',t))
   if k==(25,212):hits=list(re.finditer('===',t))
   if hits:
    m=hits[-1];return [('question',t[:m.start()]),('reply',t[m.end():])]
  return [('question',t)]
 return [('body' if i<=body[n][1] or (n==24 and i>206) else 'reply',t)]
def glosssplit(v,t):
 pos=0
 for m in re.finditer(r'[(（](?:娇注|加注|注)[:：]',t):
  if m.start()<pos:continue
  yield v,t[pos:m.start()]
  at=m.end();depth=1
  while depth and at<len(t):
   depth+=int(t[at] in '(（')-int(t[at] in ')）');at+=1
  yield 'editor',t[m.start():at]
  pos=at
 yield v,t[pos:]
time=r'200[6-8]-\d\d-\d\d\s+\d\d[:：]\d\d[:：]\d\d'
def clean(t):
 t=re.sub(r'</?(?:span|strong|em|br)\b[^>]*>','',t)
 t=re.sub(r'!\[.*?\]\(.*?\)','',t)
 t=t.replace('**','').strip('* #').replace('486e105c010007pr','')
 t=re.sub(r'(?:缠中说禅|缠中说缠)\s*[：:]?\s*(?='+time+'|$)','',t)
 t=re.sub(r'[（(]?'+time+r'\s*[)）]?\s*(?:\[举报\])?',' ',t).strip()
 t=re.sub(r'\[匿名\]\s*[^ ]*\s*','',t)
 return t
rows=[];charts=[];sources=[]
for n,(start,end) in body.items():
 p=source(n);sources.append([n,str(p),digest(p)])
 for i,l in enumerate(p.read_text().splitlines(),1):
  if i<start or (n,i) in {(17,19),(25,366),(27,194)}:continue
  held=n==12 and i>44
  for path in re.findall(r'!\[.*?\]\((.*?)\)',l):
   f=p.parent/path
   charts.append([held,f'L{n}:{i}',str(f),digest(f) if f.is_file() else 'MISSING'])
  t=re.sub(r'</?(?:span|strong|em|br)\b[^>]*>','',l.strip())
  ix=0
  for a,x in voices(n,i,t):
   for v,b in glosssplit(a,clean(x)):
    for c in re.split(r'(?<=[。；？！;?!])|(?<=\.)(?!\d)|(?<=\.)(?<!\d\.)(?=\d)',b):
     c=c.strip(' \t*-=＝－—')
     if len(c)<4 or not norm(c):continue
     ix+=1
     rows.append([held,f'L{n}:{i}-{ix}',n,i,ix,v,c])
sealed=[r for r in rows if r[0]]
openrows=[r for r in rows if not r[0]]
def save(p,records,delimiter=','):
 with p.open('w',encoding='utf-8',newline='') as f:csv.writer(f,delimiter=delimiter,lineterminator='\n').writerows(records)
for held,f in [(True,folder/'held.csv'),(False,folder/'check.csv')]:
 save(f,[['id','lesson','line','sentence','voice','text']]+[r[1:] for r in rows if r[0]==held])
def grams(t,k):return set(t[i:i+k] for i in range(len(t)-k+1))
def audit(base,k):
 big=' '.join(norm(t) for t in base)
 g=grams(big,k)
 for row in sealed:
  t=norm(row[-1])
  if len(t)>=4 and (t in big or grams(t,k)&g):print('match',row[1],t[:10],len(t))
audit([r[-1] for r in openrows],9)
audit([x.read_text() for x in Path('docs/memo').glob('*.md')],9)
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
'Lesson 12 was drawn by a keeper-only random ordering of four conservatively screened lessons. The screen excluded explicit lesson-line and source-file citations and checked memo text for repeated passages. The entire portion after the main lesson, including questions, market posts and linked images, is withheld. The duplicate check found no second copy of a held exchange in the open set. Generic headings and short greetings are not exchanges. The twenty-reply minimum is waived for this rehearsal. Screen and lot records are retained separately.','',
'Front matter, formatting, dates, user headers, and separators are excluded. Sentences split at Chinese and Latin full stops, questions, exclamations and semicolons, preserving decimal points. A line or voice change ends a fragment. Fragments under four characters including terminal punctuation are dropped. Read adjoining fragments together, especially around editor insertions. The transcription preserves source spellings and repeated passages.','',
'The main post and its repeated worked examples in L24 are body. Later author posts and replies are reply. Questions include comments, quotations embedded by readers and uncertain attributions. L27 comments signed 缠中说缠 and L37 comments signed 石猴 are context. Marked glosses and editorial headings are editor. Voice assignments are manual judgments. Report disputed IDs separately.'])
(out/'coverage.md').write_text('\n'.join(report)+'\n')
print('\n'.join(report[:20]))
