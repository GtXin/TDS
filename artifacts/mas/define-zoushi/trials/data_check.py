"""Step 7 data checks of memo 041 for the two final candidates of 走势类型 (one level).

Candidate 3 here is candidate 1 round 2 (candidates/candidate_1.r1.md): candidate 1 with rule 5 cut to "ended once the next
movement exists". One program per candidate, written by the coordinator from its rule and test together (memo 041 asks for two programs
written apart, one from the rule and one from the test; that was not done). The memo 023 scanner is run beside them as
a baseline. Run from the repository root:
    PYTHONPATH=src:. uv run python artifacts/mas/define-zoushi/trials/data_check.py
"""
from __future__ import annotations
import csv, hashlib, json, random, sys
from pathlib import Path
sys.path.insert(0, "artifacts/mas/define-zoushi")
from paths import legs
from chanlab.algo._zhongshu_scan import scan_zhongshus
from chanlab.algo._zoushi_scan import scan_zoushi

OUT = Path("artifacts/mas/define-zoushi/trials")
YES, NO, NOT_YET = "yes", "no", "not yet"

def outer(X, z, open_last_out, with_terminal=False):
    if z.terminal is None:
        stop = len(X) - 1 if open_last_out else len(X)
    else:
        stop = z.terminal + (1 if with_terminal else 0)
    seg = X[z.start:max(stop, z.start + 1)]
    return min(x.low for x in seg), max(x.high for x in seg)

def relation(a, b, touch="overlap"):
    if a[1] < b[0] or (touch == "apart" and a[1] == b[0]): return "up"
    if b[1] < a[0] or (touch == "apart" and b[1] == a[0]): return "down"
    return "overlap"

def group(rel, m, ban=True):
    """Clause 3 of both candidates: a trend takes the longest run of equal steps; no trend right after a trend of the same direction."""
    groups, i = [], 0
    while i < m:
        d = rel[i] if i + 1 < m else "overlap"
        prev = groups[-1][0] if groups else None
        if d != "overlap" and not (ban and prev == d):
            g = [i]
            while i + 1 < m and rel[i] == d:
                i += 1; g.append(i)
            groups.append((d, g))
        else:
            groups.append(("panzheng", [i]))
        i += 1
    return groups

def cand(X, which, ban=True, touch="overlap", with_terminal=False, open_last_out=None):
    Z = scan_zhongshus(X).centers
    if not Z: return Z, ()
    olo = (which in (1, 3)) if open_last_out is None else open_last_out
    o = [outer(X, z, olo, with_terminal) for z in Z]
    rel = [relation(a, b, touch) for a, b in zip(o, o[1:])]
    gs = group(rel, len(Z), ban)
    out = []
    for k, (kind, g) in enumerate(gs):
        first = Z[g[0]].start
        if k + 1 < len(gs):
            c = gs[k + 1][1][0]; zc = Z[c]
            if which in (1, 3):
                end = zc.start                      # cut before the next first center
                ans = YES if (which == 3 or zc.terminal is not None or rel[c - 1] == "overlap") else NOT_YET
            else:
                eb = Z[g[-1]].terminal              # extreme point among p_{e_b} .. p_{s_c}
                pts = [(X[i].start_price, i) for i in range(eb, zc.start + 1)] if eb is not None else [(X[zc.start].start_price, zc.start)]
                mid = lambda z: (z.low + z.high) / 2
                high = kind == "up" or (kind == "panzheng" and mid(zc) < mid(Z[g[-1]]))
                best = max(p for p, _ in pts) if high else min(p for p, _ in pts)
                end = min(i for p, i in pts if p == best)
                ans = YES
        else:
            end = None
            ans = NO if (which == 2 and len(g) == 1 and Z[g[0]].terminal is None) else NOT_YET
        out.append((kind, tuple(g), first, end, ans))
    return Z, tuple(out)

def baseline(X):
    Z = scan_zhongshus(X).centers
    return tuple((z.kind, tuple(z.centers), z.first_segment, z.stop_segment, z.completed) for z in scan_zoushi(X, Z).zoushi)

def prefix_checks(X, which):
    c = dict(answers=0, yes=0, no=0, not_yet=0, yes_taken_back=0, yes_moved=0, no_broken=0, not_yet_to_yes=0, not_yet_to_no=0)
    hist = [cand(X[:n], which)[1] for n in range(len(X) + 1)]
    for n, r in enumerate(hist):
        for kind, g, first, end, ans in r:
            c["answers"] += 1; c[ans.replace(" ", "_")] += 1
            later = [next((m for m in h if m[1][0] == g[0]), None) for h in hist[n + 1:]]
            if ans == YES:
                for m in later:
                    if m is None or m[4] != YES or m[:2] != (kind, g): c["yes_taken_back"] += 1; break
                    if m[3] != end: c["yes_moved"] += 1; break
            if ans == NO:   # the end lies beyond piece n-1 in every later prefix
                for m in later:
                    if m is not None and m[4] == YES and m[3] is not None and m[3] < n: c["no_broken"] += 1; break
            if ans == NOT_YET:
                fin = [m[4] for m in later if m is not None and m[1][0] == g[0]]
                c["not_yet_to_yes"] += YES in fin; c["not_yet_to_no"] += NO in fin
    return c

def witnesses(X):
    out = {}
    for which in (1, 2, 3):
        base = cand(X, which)[1]
        for name, kw in (("no_ban", {"ban": False}), ("touch_apart", {"touch": "apart"}), ("with_terminal", {"with_terminal": True}),
                         ("open_last_flip", {"open_last_out": which == 2})):
            out[f"c{which}_{name}"] = cand(X, which, **kw)[1] != base
    a, b = cand(X, 1)[1], cand(X, 2)[1]
    out["c1_c2_grouping_differs"] = [m[:2] for m in a] != [m[:2] for m in b]
    out["c1_c2_answer_differs"] = [m[4] for m in a] != [m[4] for m in b]
    out["c1_vs_memo023_grouping"] = [(m[0], m[1]) for m in a] != [(m[0], m[1]) for m in baseline(X)]
    c3 = cand(X, 3)[1]
    out["c3_vs_c1_answers"] = [m[4] for m in c3] != [m[4] for m in a]
    out["c3_vs_c1_grouping_or_cut"] = [m[:4] for m in c3] != [m[:4] for m in a]
    out["memo023_ban_only"] = [(m[0], m[1]) for m in cand(X, 3, ban=False, open_last_out=False)[1]] != [(m[0], m[1]) for m in baseline(X)]
    return out

def add(acc, d):
    for k, v in d.items(): acc[k] = acc.get(k, 0) + int(v)

def main():
    res = {"cases": []}
    for row in csv.DictReader(open("artifacts/mas/define-zoushi/cases.csv", encoding="utf-8")):
        X = legs([float(v) for v in row["prices"].split(",")])
        res["cases"].append({"id": row["id"], "c1": [list(m) for m in cand(X, 1)[1]], "c2": [list(m) for m in cand(X, 2)[1]],
                             "memo023": [list(m) for m in baseline(X)]})
    rng = random.Random(41)
    p1, p2, p3, w, ties = {}, {}, {}, {}, 0
    for _ in range(10000):
        p = [rng.randint(0, 12)]
        for i in range(rng.randint(3, 30)):
            p.append(p[-1] + rng.choice([1, 2, 3, 4]) * (1 if i % 2 == 0 else -1))
        X = legs([float(v) for v in p]); ties += len(set(p)) < len(p)
        add(p1, prefix_checks(X, 1)); add(p2, prefix_checks(X, 2)); add(p3, prefix_checks(X, 3)); add(w, witnesses(X))
    res["random"] = {"paths": 10000, "paths_with_repeated_prices": ties, "c1": p1, "c2": p2, "c3_r1": p3, "paths_changed": w}
    from chanlab.algo._zhongshu_input import project_xianduans
    from chanlab.algo.chan_table import ChanTable
    base = Path("artifacts/mas/xianduan-family/run031/full"); res["real"] = {}
    for mode in ("bi-strong_xd-strong", "bi-strong_xd-weak", "bi-weak_xd-strong", "bi-weak_xd-weak"):
        f = base / mode
        t = ChanTable.read_csv(f / "table.csv", f / "context.csv")
        X = project_xianduans(t.feature_series[mode], hashlib.sha256((f / "context.csv").read_bytes()).hexdigest())
        entry = {"segments": len(X), "centers": len(scan_zhongshus(X).centers)}
        for which in (1, 2, 3):
            r = cand(X, which)[1]; kinds = [m[0] for m in r]
            entry[f"c{which}"] = {"movements": len(r), **{k: kinds.count(k) for k in ("panzheng", "up", "down")},
                                  "kinds": "".join({"panzheng": "P", "up": "U", "down": "D"}[k] for k in kinds),
                                  **prefix_checks(X, which)}
        b = baseline(X); entry["memo023_kinds"] = "".join({"panzheng": "P", "up": "U", "down": "D"}[m[0]] for m in b)
        entry["witness"] = witnesses(X); res["real"][mode] = entry
    (OUT / "data_check.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "cases"}, ensure_ascii=False, indent=1))
    for c in res["cases"]:
        print(c["id"], "C1", c["c1"], "| C2", c["c2"])


main()
