import re,sys
for arg in sys.argv[1:]:
 n,lo=map(int,arg.split(','))
 print('\nL',n)
 for i,l in enumerate(open(f'references/chan_theory/{n:03}.md'),1):
  l=re.sub('<[^>]+>','',l.strip())
  if not l or i<lo or re.match('!\\[|^[-=＝]{2,}$|^[(（]?200[67]-..-.. ..:..:..|^\\**缠中说禅\\**[：:]|^\\*?\\*?缠中说禅 *200',l):continue
  mid=''.join(f'/{x.group()[:2]}{l[x.end():].strip()[:5]}' for x in re.finditer('[=＝—－]+|[-]{2,}',l) if x.end()<len(l))
  print(f'{i}{l[:5]}{mid}',end=' ')
 print()
