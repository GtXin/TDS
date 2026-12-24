from pathlib import Path
import csv,re,hashlib
from collections import Counter
here=Path(__file__).resolve().parent
out=here.with_name('define-zhongshu-043')
src=Path('references/chan_theory')
assert int((here/'lot').read_text())==60
starts={17:15,18:10,20:24,33:10,42:12,45:12,54:17,60:14,63:11,83:15}
ends={17:103,18:66,20:90,33:38,42:46,45:36,54:87,60:64,63:37,83:39}
def ranges(s):
 return {i for a,b in zip(*[iter(map(int,s.split()))]*2) for i in range(a,b+1)}
questions={
17:ranges('117 121 129 133 141 147 155 159 173 183 193 199 207 215 233 237 245 251 267 283 291 297 309 315 323 331 347 351 359 371 393 403 417 421 437 443 481 485 495 497 507 511 519 521 529 533 541 551 559 563 571 575 589 595 605 609 617 621 629 639 647 651 659 667 681 689 697 701 709 713 721 727 737 743 805 811 853 859 873 883 895 899 911 917 925 937 949 957 961 963 967 969 973 975 983 987 995 1001 1009 1021 1029 1033 1041 1051 1063 1073 1081 1087 1095 1101 1109 1113 1121 1127 1131 1133 1141 1147 1151 1153 1161 1171'),
20:ranges('136 144 156 162 170 174 182 186 194 198 214 218 228 232 244 248 260 264 278 284 314 316 326 330 352 362 370 376 384 390 394 396 400 402 406 410 418 424 432 438 446 452 474 484'),
33:ranges('46 56 62 68 74 78 84 94 102 106 110 116 124 132 138 142 148 158 164 172 194 196'),
60:ranges('90 92 134 138 148 160 168 172')}
editors={17:{19,35,411,105},18:{46,48,68,88},20:{26,28,100,108},33:{40,96,118,272,274,276,362},42:{48},45:{48},54:{89,111,113,123,179,181,183},60:{56,60,72,96,98,100,102,112,116},63:{39},83:{17,103}}
date=r'(?:2?00\d)-\d\d-\d\d\s+\d\d[:：]\d\d[:：]\d\d'
annotations=r'([【（(](?:娇注?|注)[：:\s][^）)】]*[）)】])'
def parts(n,i,s):
 v='editor' if i in editors[n] else 'question' if i in questions.get(n,()) else 'body' if i<=ends[n] else 'reply'
 if i==starts[n]:v='editor'
 s=re.sub(r'</?span[^>]*>|\*|\[举报\]','',s).strip()
 if n==54 and i in (157,169):
  s=s.replace('  3 按照',' %% 3 按照').replace('  2 “',' %% 2 “').replace('   问题2',' %% 问题2')
  for x in s.split('%%'):
   a,b=x.split('==',1);yield 'question',a;yield 'reply',b
  return
 if n in (33,42,45,54) and v=='reply' and i>={33:210,42:64,45:58,54:129}[n]:
  ms=list(re.finditer(r'\s(?:=+|-{2,})\s+',s))
  if ms:
   m=ms[-1];yield 'question',s[:m.start()];yield 'reply',s[m.end():];return
 yield v,s
def parse(n,i,x):
 k=0
 for v,s in parts(n,i,x):
  s=re.sub(r'^(?:.{0,21}?)?'+date,'',s.strip()).strip()
  s=re.sub(r'[(（]?'+date+r'\s*[)）]?','',s).strip()
  s=re.sub(r'^=+[^=]*={3,}', '',s).strip()
  if s.strip('：: ') in ('缠中说禅','石猴','x股者','总书记') or re.fullmatch(r'\[匿名\]\s*\S+',s): continue
  for b,frag in enumerate(re.split(annotations,s)):
   for t in re.split(r'(?<=[。？！；!?;])|(?<=[^.0-9])\.(?![.0-9])',frag):
    t=t.strip().strip('=-').strip()
    if len(re.sub(r'\s|[。？！；!?;]','',t))<4 or not re.search(r'[a-zA-Z0-9一-龥]',t):continue
    k+=1
    yield (f'L{n}:{i}-{k}',n,i,'editor' if b%2 else v,t)
rows=[];seal=[];charts=[];notes=[]
for n,start in starts.items():
 path=src/f'{n:03}.md'
 lines=path.read_text().splitlines()
 notes.append((path,len(lines),hashlib.sha256(path.read_bytes()).hexdigest()))
 for i,x in enumerate(lines,1):
  if i<start or not x.strip():continue
  closed=n==60 and i>64
  for m in re.finditer(r'!\[[^\]]*\]\(([^)]*)\)',x):
   p=src/m[1]
   if not closed:charts.append(f'L{n}:{i}\t{p}')
  x=re.sub(r'!\[[^\]]*\]\([^)]*\)','',x)
  (seal if closed else rows).extend(parse(n,i,x))
def norm(t):return re.sub(r'[^a-z0-9一-龥]','',t.lower())
protected={norm(x[-1]) for x in seal if x[3] in ('question','reply')}
copies=[x for x in rows if norm(x[-1]) in protected]
rows=[x for x in rows if x not in copies]
for path,data in [(out/'sentences.csv',rows),(here/'sealed.csv',seal),(here/'copies.csv',copies)]:
 with path.open('w') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['id','lesson','line','voice','text']);w.writerows(data)
 print(path,len(data),Counter(r[3] for r in data))
(out/'charts.txt').write_text('\n'.join(charts)+'\n')
(out/'sources.tsv').write_text('source\tlines\tsha256\n'+''.join('\t'.join(map(str,r))+'\n' for r in notes))
print('images',len(charts))
