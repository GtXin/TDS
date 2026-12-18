import re
d=open('draft/draft.md').read().split('\n')
B='/Users/coder/Public/EngineGit/TDS/references/chan_theory/%03d.md'
seen={}
for i,l in enumerate(d,1):
  for m in re.finditer(r'\[1, ([LR])(\d+):(\d+)\]',l):
    seen.setdefault((int(m[2]),int(m[3]),m[1]),[]).append(i)
for k in sorted(seen):
  L=open(B%k[0]).read().split('\n')
  t=L[k[1]-1] if k[1]<=len(L) else 'OUT OF RANGE'
  print(f"### {k[2]}{k[0]}:{k[1]} draft{seen[k]}\n{t[:1600]}")
