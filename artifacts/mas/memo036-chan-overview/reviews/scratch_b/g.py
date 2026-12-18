import re,sys,glob
D='/Users/coder/Public/EngineGit/TDS/references/chan_theory/'
n=int(sys.argv[1])
for pat in sys.argv[2:]:
    print('===',pat); k=0
    for f in sorted(glob.glob(D+'[0-9]*.md')):
        for i,l in enumerate(open(f,encoding='utf8'),1):
            l=re.sub('<[^>]+>','',l)
            for m in re.finditer(pat,l):
                k+=1
                if k<=n: print(f"{f[-6:-3]}:{i} {l[max(0,m.start()-90):m.end()+150].strip()}")
                break
    print('total lines',k)
