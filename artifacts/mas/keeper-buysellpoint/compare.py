"""Check candidate lessons against active memos. Hits require inspection because some are boilerplate."""
from pathlib import Path
from draw import here,source,order
import re, hashlib, csv
def norm(s):
    return re.sub('[^a-z0-9一-龥]','',re.sub(r'<[^>]*>|\d{4}-\d\d-\d\d\s+\d\d:\d\d:\d\d|!\[[^\]]*\]\([^)]*\)','',s).lower())
def compare(n,t,ng=8):
    ls={s[i:i+ng]:(j,i) for j,x in enumerate(t,1) for s in [norm(x)] for i in range(len(s)-ng+1)}
    for p,m in texts.items():
        for i in range(len(m)-ng+1):
            if m[i:i+ng] in ls:
                j,b=ls[m[i:i+ng]]
                y=norm(t[j-1])
                if i and b and y[b-1]==m[i-1]: continue
                w=ng
                while b+w<len(y) and i+w<len(m) and y[b+w]==m[i+w]: w+=1
                yield (n,j,w,p,y[b:b+w])
if __name__=='__main__':
    paths=sorted(Path('docs/memo').glob('*.md'))
    texts={p.name:norm(p.read_text()) for p in paths}
    (here/'active_memos.tsv').write_text(''.join(f'{p}\t{hashlib.sha256(p.read_bytes()).hexdigest()}\n' for p in paths))
    with (here/'matches.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        for n in order[:6]:
            t=(source/f'{n:03}.md').read_text().splitlines()
            for row in sorted(compare(n,t)):
                w.writerow(row)
