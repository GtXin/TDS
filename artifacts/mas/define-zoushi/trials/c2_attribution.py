"""Candidate 2 with only its open-center outer range changed to candidate 1's rule: how many failures remain.
Result on the 10,000 random paths of data_check.py (seed 41): yes taken back 0, no broken 8,214."""
import random
src = open("artifacts/mas/define-zoushi/trials/data_check.py").read().replace("\nmain()\n", "\n"); dc = {}; exec(compile(src, "x", "exec"), dc)
orig = dc["cand"]
def c2fix(X, which, **kw):
    if which == 2: kw.setdefault("open_last_out", True)
    return orig(X, which, **kw)
dc["cand"] = c2fix
rng = random.Random(41); tot = {}
for _ in range(10000):
    p = [rng.randint(0, 12)]
    for i in range(rng.randint(3, 30)): p.append(p[-1] + rng.choice([1, 2, 3, 4]) * (1 if i % 2 == 0 else -1))
    for k, v in dc["prefix_checks"](dc["legs"]([float(x) for x in p]), 2).items(): tot[k] = tot.get(k, 0) + v
print({"yes_taken_back": tot["yes_taken_back"], "no_broken": tot["no_broken"]})
