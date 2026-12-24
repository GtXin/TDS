"""Keeper only. Adapted from keeper-043/extract.py, using the same line ranges in 17 and 20 as a starting point."""
import csv, re, hashlib
from collections import Counter
from pathlib import Path
from draw import here, source, order, fixed
def norm(t):
    return re.sub('[^a-z0-9一-龥]','',t.lower())

out = here.with_name('define-buysellpoint')
chosen = order[0]
assert chosen == 14
starts = {14:27,17:15,18:10,20:24,21:10,42:12,45:12,53:10,61:22,101:12}
ends   = {14:77,17:103,18:66,20:90,21:58,42:46,45:36,53:44,61:66,101:68}
assert set(starts)==set(ends)==fixed|{chosen}

def ranges(s):
    pairs = iter(map(int,s.split()))
    return {i for a,b in zip(pairs,pairs) for i in range(a,b+1)}

questions={
17:ranges('117 121 129 133 141 147 155 159 173 183 193 199 207 215 233 237 245 251 267 283 291 297 309 315 323 331 347 351 359 371 393 403 417 421 437 443 481 485 495 497 507 511 519 521 529 533 541 551 559 563 571 575 589 595 605 609 617 621 629 639 647 651 659 667 681 689 697 701 709 713 721 727 737 743 805 811 853 859 873 883 895 899 911 917 925 937 949 957 961 963 967 969 973 975 983 987 995 1001 1009 1021 1029 1033 1041 1051 1063 1073 1081 1087 1095 1101 1109 1113 1121 1127 1131 1133 1141 1147 1151 1153 1161 1171'),
20:ranges('136 144 156 162 170 174 182 186 194 198 214 218 228 232 244 248 260 264 278 284 314 316 326 330 352 362 370 376 384 390 394 396 400 402 406 410 418 424 432 438 446 452 474 484'),
14:ranges('105 107 117 119 129 131 141 145 157 159 169 171 183 189 199 201 211 213 231 233 245 253 265 267 287 289 299 301 311 315 327 329 341 343 379 381 391 393 403 405 415 417 427 429 439 441 451 455 465 469 481 483 493 495 549 551 561 563 577 579 591 595 605 607 617 619 629 631 645 647 659 661 671 675 685 699 717 719 739 743 763 767 787 789 805 807 817 819 829 831 847 849 859 861 873 875 885 889'),
21:ranges('116 120 130 136 146 148 168 170 180 186 196 198 214 218 240 242 252 256 266 268 278 280 296 298 314 318 332 334 344 346 364 366 376 378 390 394 404 410 424 424 442 448 460 462 474 476 486 488 498 500 506 506 512 512 522 524 534 536 546 552 558 558 564 564 574 576'),
}
# Verified embedded copies of earlier replies, inside later questions.
for n,within in {14:{185},17:{277,311,439,633,997},21:{408,444,548}}.items():
    questions[n] -= within
editors={
14:{67,75,79,103,361,523,727},
17:{19,23,35,39,105,411,757,833},
18:{14,46,48,60,68,88},
20:{26,28,40,100,108,296,304,312},
21:{14,*range(60,75)},
42:{48},45:{48},
53:{40,*range(46,77)},
61:{36,48,54,84,86,92,104,106,114,116,132,134,144,150,158,168},
101:{36,46,70,102}
}
date = r'(?:2?00\d)-\d\d-\d\d\s+\d\d[:：]\d\d[:：]\d\d'
annotations = r'([【（(]\s*(?:娇(?:加?注)?|注)[：:\s][^）)】]*[）)】])'
image_pattern = re.compile(r'!\[[^\]]*\]\(([^)]*)\)')
split_q = re.compile(r'\s(?:=+|-{2,}|－{2,})\s+')
headers = re.compile(r'(?:\[匿(?:名)?\]\s*\S+|缠中说禅)\s*[:：]?\s*'+date)
# Both ASCII and Chinese dots are sometimes decimal marks. Numeric adjacency is decisive.
stop = re.compile(r'(?<!\d)[。.]|[。.](?!\d)|[？！；!?;]')
def peel(s):
    return re.sub(r'</?span[^>]*>|\*|\[举报\]','',s).strip()

def parts(n,i,s):
    v = ('editor' if i in editors[n] or i == starts[n] else
         'question' if i in questions.get(n,()) else 'body' if i<=ends[n] else 'reply')
    if (n,i) in {(17,19),(20,26)}:
        return
    if (n,i)==(14,95):
        a,b=s.split('每日解盘',1)
        yield 'reply',a
        yield 'editor','每日解盘'+b
        return
    if (n,i)==(20,354):
        return
    if (n,i)==(45,58):
        s=s.removeprefix('[匿名] 小八  ')
    if (n,i)==(18,78):
        a,b=s.split('每日解盘',1)
        yield 'reply',a
        yield 'editor','每日解盘'+b
        return
    if (n,i)==(21,322):
        a,b=s.split(' 惭愧啊楼主',1)
        yield 'reply',a
        yield 'question','惭愧啊楼主'+b
        return
    if (n,i)==(17,195):
        a,b=s.split('次级别的走势怎样',1)
        yield 'reply',a
        yield 'question','次级别的走势怎样'+b
        return
    if (n,i)==(17,211):
        yield 'body',s
        return
    if n==53 and i in (56,58,62,64,66,68,70,74):
        # Retrospective article. Attribute only delimited passages independently traced to the local book.
        a={56:'第三类买卖点定理',58:'离开中枢必须是次级别',62:'如果a+A',64:'中枢震荡中次级别',
           66:'必须注意，对于趋势的转折来说',68:'“缠中说禅走势中枢”定理三',70:'用MACD判断背驰',74:'1、如果在今天跳空'}[i]
        left=s.index(a)
        right=s.index('从上述解盘可见') if i==74 else len(s) if i==56 else s.rindex('”')
        yield 'editor',s[:left]
        yield 'reply' if i in (58,74) else 'editor' if i==66 else 'body',s[left:right]
        yield 'editor',s[right:]
        return
    if n in (42,45,53) and v=='reply' and i>={42:64,45:58,53:90}[n]:
        chunks=split_q.split(s)
        if (n,i)==(42,70):
            assert len(chunks)==4
            a,b=chunks[2].split('前天这段回复',1)
            yield 'question',chunks[0]
            yield 'question',chunks[1]
            yield 'reply',a
            yield 'question','前天这段回复'+b
            yield 'reply',chunks[3]
            return
        if (n,i) in {(42,154),(42,178)}:
            assert len(chunks)==4
            yield from zip(['question','reply','question','reply'],chunks)
            return
        if (n,i)==(53,96):
            assert len(chunks)==3
            yield from zip(['reply','question','reply'],chunks)
            return
        if len(chunks)>1:
            for part in chunks[:-1]:
                yield 'question',part
            yield 'reply',chunks[-1]
            return
    if (n,i) in {(45,40),(45,50)}:
        _,a,b=s.split('=====',2)
        yield 'editor',a
        yield 'reply',b
        return
    yield v,s

def pieces(s):
    pos=0
    for m in stop.finditer(s):
        yield s[pos:m.end()]
        pos=m.end()
    yield s[pos:]

def parse(n,i,x):
    k=0
    for v,s in parts(n,i,x):
        s=headers.sub('¶',s).strip()
        s=re.sub(r' +486e105c[a-z0-9]{8}', '',s)
        s=re.sub(r'^[a-zA-Z0-9一-龥]{1,12}\s*'+date,'',s).strip()
        s=re.sub(r'[(（]?'+date+r'\s*[)）]?','¶',s).strip()
        s=s.strip('=-_－ ').strip()
        if s.strip('：: ')=='缠中说禅' or re.fullmatch(r'\[匿(?:名)?\]\s*\S+',s):
            continue
        fragments = [s] if v=='editor' else re.split(annotations,s)
        for b,frag in enumerate(fragments):
            for t in (t for section in frag.split("¶") for t in pieces(section)):
                t=t.strip().strip('=-_－').strip()
                if t.strip('：: ')=='缠中说禅':
                    continue
                if len(re.sub(r'\s|[。？！；!?;.]','',t))<4 or not re.search(r'[a-zA-Z0-9一-龥]',t):
                    continue
                k+=1
                yield (f'L{n}:{i}-{k}',n,i,'editor' if b%2 else v,t)

def write_rows(file,data):
    with file.open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['id','lesson','line','voice','text'])
        w.writerows(data)
    print(file.name,len(data),dict(Counter(r[3] for r in data)))

def write_rows_charts(file,data):
    file.write_text(''.join(f'{p}\t{q}\n' for p,q in data))

def extract():
    rows=[]; seal=[]; charts=[]; sealed_charts=[]; notes=[]; missing=[]
    for n,start in starts.items():
        path=source/f'{n:03}.md'
        lines=path.read_text().splitlines()
        notes.append((path,len(lines),hashlib.sha256(path.read_bytes()).hexdigest()))
        for i,x in enumerate(lines,1):
            if i<start or not x.strip():
                continue
            closed=n==chosen and i>ends[n]
            for m in image_pattern.finditer(x):
                p=source/m[1]
                assert p.is_file() and p.stat().st_size, (p,i)
                (sealed_charts if closed else charts).append((f'L{n}:{i}',p))
            x=peel(image_pattern.sub('',x))
            data=list(parse(n,i,x))
            if x and not data and re.search(r'[一-龥a-zA-Z]',x):
                missing.append((n,i,x))
            for row in data:
                assert row[4] in x, row[0]
            (seal if closed else rows).extend(data)
    protected={norm(x[-1]) for x in seal if x[3] in ('question','reply')}
    copies=[x for x in rows if x[1]!=chosen and norm(x[-1]) in protected]
    rows=[x for x in rows if x not in copies]
    assert len(set(x[0] for x in rows+seal+copies))==len(rows+seal+copies)
    for path,data in [(out/'sentences.csv',rows),(here/'sealed.csv',seal),(here/'copies.csv',copies)]:
        write_rows(path,data)
    write_rows_charts(out/'charts.txt',charts)
    write_rows_charts(here/'sealed_charts.txt',sealed_charts)
    (out/'sources.tsv').write_text('source\tlines\tsha256\n'+''.join('\t'.join(map(str,r))+'\n' for r in notes))
    (here/'scrap_audit.tsv').write_text(''.join('\t'.join(map(str,r))+'\n' for r in missing))
    print('images',len(charts),len(set(p for i,p in charts)))
    return rows,seal,copies

if __name__=='__main__':
    extract()
