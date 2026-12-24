import re,sys
from pathlib import Path
for n in sys.argv[1:]:
 n=int(n)
 print('L',n)
 for i,l in enumerate(Path(f'references/chan_theory/{n:03}.md').read_text().splitlines(),1):
  v=re.sub('<[^>]+>','',l).strip()
  v=re.sub(r'200\d-\d+-\d+\s+\d+:\d+:\d+','',v).strip()
  if v.strip(' ：:*') in {'','缠中说禅','[举报]'}:continue
  print(i,v[:27],v[-12:] if len(v)>35 else '')
