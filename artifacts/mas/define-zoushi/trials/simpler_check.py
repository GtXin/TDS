"""Check 6 of memo 041 step 7: the minimalist's simpler clause 5 for candidate 1 ("yes once the next movement exists")."""
import json, random, sys
sys.path.insert(0, "artifacts/mas/define-zoushi/trials"); sys.argv = ["x"]
import importlib.util
spec = importlib.util.spec_from_file_location("dc", "artifacts/mas/define-zoushi/trials/data_check.py")
src = open("artifacts/mas/define-zoushi/trials/data_check.py").read().replace("\nmain()\n", "\n")
dc = {}; exec(compile(src, "data_check.py", "exec"), dc)
legs = dc["legs"]; cand = dc["cand"]

def simple(X):
    Z, r = cand(X, 1)
    return tuple((k, g, f, e, ("yes" if e is not None else a)) for k, g, f, e, a in r)

rng = random.Random(41); changed = taken_back = 0
for _ in range(10000):
    p = [rng.randint(0, 12)]
    for i in range(rng.randint(3, 30)):
        p.append(p[-1] + rng.choice([1, 2, 3, 4]) * (1 if i % 2 == 0 else -1))
    X = legs([float(v) for v in p])
    changed += simple(X) != cand(X, 1)[1]
    hist = [simple(X[:n]) for n in range(len(X) + 1)]
    for n, r in enumerate(hist):
        for m in r:
            if m[4] == "yes":
                for h in hist[n + 1:]:
                    x = next((y for y in h if y[1][0] == m[1][0]), None)
                    if x is None or x[:2] != m[:2] or x[4] != "yes" or x[3] != m[3]:
                        taken_back += 1; break
res = {"paths": 10000, "paths_where_answers_differ": changed, "simpler_yes_taken_back": taken_back}
open("artifacts/mas/define-zoushi/trials/simpler_check.json", "w").write(json.dumps(res)); print(res)
