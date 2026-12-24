"""Agreement between two verdict files. Usage: agreement.py SAMPLE.csv A.csv B.csv"""
import csv
import sys
from collections import Counter

S, A, B = ({r["id"].strip(): r for r in csv.DictReader(open(p, encoding="utf-8-sig"))} for p in sys.argv[1:4])
assert set(S) == set(A) == set(B)
va, vb = ({i: x[i]["verdict"].strip() for i in x} for x in (A, B))
ACT = {"conflicts", "silent", "swallowed"}


def report(ids, f, name):
    a, b = [f(va[i]) for i in ids], [f(vb[i]) for i in ids]
    same = sum(x == y for x, y in zip(a, b))
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in ca) / len(ids) ** 2
    print(f"{name}: {same} of {len(ids)}, kappa {(same / len(ids) - pe) / (1 - pe):.2f}")


ids = sorted(S, key=int)
author = [i for i in ids if not va[i] == vb[i] == "question"]
report(ids, str, "same label, all rows")
report(author, str, "same verdict, author rows")
report(author, lambda v: v in ACT, "same answer on action, author rows")
flag = [(va[i] in ACT) + (vb[i] in ACT) for i in author]
print("flagged by one:", flag.count(1), "| by both:", flag.count(2))
for i in ids:
    if va[i] != vb[i]:
        print(i, S[i]["source"], va[i], "/", vb[i], "|", S[i]["sentence"][:90])
