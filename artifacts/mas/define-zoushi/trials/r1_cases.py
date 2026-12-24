"""Answers of candidate_1.r1.md (cut rule 5) on the 13 cases and the four real settings."""
import csv, json, hashlib
from pathlib import Path
src = open("artifacts/mas/define-zoushi/trials/data_check.py").read().replace("\nmain()\n", "\n")
dc = {}; exec(compile(src, "data_check.py", "exec"), dc)
def r1(X):
    return [(k, list(g), f, e, "yes" if e is not None else "not yet") for k, g, f, e, a in dc["cand"](X, 1)[1]]
out = {"cases": {}, "real": {}}
for row in csv.DictReader(open("artifacts/mas/define-zoushi/cases.csv", encoding="utf-8")):
    out["cases"][row["id"]] = r1(dc["legs"]([float(v) for v in row["prices"].split(",")]))
from chanlab.algo._zhongshu_input import project_xianduans
from chanlab.algo.chan_table import ChanTable
for mode in ("bi-strong_xd-strong", "bi-strong_xd-weak", "bi-weak_xd-strong", "bi-weak_xd-weak"):
    f = Path("artifacts/mas/xianduan-family/run031/full") / mode
    t = ChanTable.read_csv(f / "table.csv", f / "context.csv")
    X = project_xianduans(t.feature_series[mode], hashlib.sha256((f / "context.csv").read_bytes()).hexdigest())
    out["real"][mode] = [(k, g, s, e, a) for k, g, s, e, a in r1(X)]
Path("artifacts/mas/define-zoushi/trials/r1_cases.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
for k, v in out["cases"].items(): print(k, v)
for k, v in out["real"].items(): print(k, len(X if False else v), [(m[0], m[1], m[2], m[3], m[4]) for m in v])
