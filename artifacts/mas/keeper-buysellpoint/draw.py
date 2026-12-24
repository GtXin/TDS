"""Reproducible order, independent of the contents and selected row count."""
from pathlib import Path
import hashlib, re, csv

here = Path(__file__).resolve().parent
source = Path('references/chan_theory')
fixed = {17,18,20,21,42,45,53,61,101}
seed = 'WX041:005:buysellpoint:2026-12-24'
def ticket(n):
    return hashlib.sha256(f'{seed}:{n:03}'.encode()).hexdigest()
order = sorted(set(range(1,109))-fixed,key=ticket)
if __name__ == '__main__':
    with (here/'tickets.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['lesson','sha256_ticket','point_mentions'])
        for n in order:
            t=(source/f'{n:03}.md').read_text()
            w.writerow((n,ticket(n),len(re.findall('买点|卖点|一买|二买|三买|一卖|二卖|三卖',t))))
