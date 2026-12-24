"""Agreement of the two text reviewers on sample40, per candidate (memo 041 step 7)."""
import csv, json, collections
A = {r["row"]: r for r in csv.DictReader(open("verdicts_A.csv", encoding="utf-8-sig"))}
B = {r["row"]: r for r in csv.DictReader(open("verdicts_B.csv", encoding="utf-8-sig"))}
act = {"swallowed", "conflicts", "silent"}
res = {}
for c in ("label_c1", "label_c2"):
    a = [A[k][c].split()[0] for k in sorted(A, key=int)]; b = [B[k][c].split()[0] for k in sorted(A, key=int)]
    auth = [i for i in range(40) if a[i] != "question" and b[i] != "question"]
    res[c] = {"rows": 40, "same_label": sum(x == y for x, y in zip(a, b)),
              "author_rows": len(auth), "same_verdict_author": sum(a[i] == b[i] for i in auth),
              "act_both": [i + 1 for i in auth if a[i] in act and b[i] in act],
              "act_one": [i + 1 for i in auth if (a[i] in act) != (b[i] in act)],
              "counts_A": dict(collections.Counter(a)), "counts_B": dict(collections.Counter(b)),
              "differ": [(i + 1, a[i], b[i]) for i in range(40) if a[i] != b[i]]}
json.dump(res, open("agreement.json", "w"), indent=1); print(json.dumps(res, indent=1))
