import re,sys
for arg in sys.argv[1:]:
 n,lo,hi,m=(list(map(int,arg.split(',')))+[0,0,0])[:4]
 print('L',n)
 for i,l in enumerate(open(f'references/chan_theory/{n:03}.md'),1):
  l=re.sub('<[^>]+>','',l.strip())
  if not l or i<lo or hi and i>hi:continue
  print(f'{i}{l[:m or 12]}',end=' ')
 print()
