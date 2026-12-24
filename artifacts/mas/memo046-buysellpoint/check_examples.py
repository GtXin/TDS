"""Arithmetic and clause-witness checks for memo046 (third-kind point candidates).

Constructed inputs only: each segment is a straight move between two endpoints, so its
low and high are its endpoints. Segments alternate in direction and all are completed.
Center rule follows memo022 version one: earliest three consecutive segments with
ZD=max(L), ZG=min(H), ZD<=ZG; the end segment e is the first segment, from the third
member on, that touches the core and ends beyond it, while the next segment q=e+1
does not return (touching the edge counts as returning). The next center is searched
from q. Candidates for the third-kind point at the low (high) of segment q:
  A  strict  : L_q > ZG      (up)   H_q < ZD   (down)   = memo022 end condition
  B  closed  : L_q >= ZG     (up)   H_q <= ZD  (down)   (L20:74 "不跌破")
  P  per leave : q is the first retest after its own leave segment e
  F  first only: q is the first retest after the first leave from this center
Run from the repository root: python3 artifacts/mas/memo046-buysellpoint/check_examples.py
"""
import json, random

def segs(points):
    return [(points[i], points[i + 1]) for i in range(len(points) - 1)]

def lo(s): return min(s)
def hi(s): return max(s)

def centers(points, touch_returns=True, leave_after_core=False):
    """memo022-style scan. Returns list of dicts with s, ZD, ZG, e, q, dir."""
    X = segs(points); out = []; s = 0
    while s + 2 < len(X):
        ZD = max(lo(X[s]), lo(X[s + 1]), lo(X[s + 2])); ZG = min(hi(X[s]), hi(X[s + 1]), hi(X[s + 2]))
        if ZD > ZG:
            s += 1; continue
        z = {"s": s, "ZD": ZD, "ZG": ZG, "e": None, "q": None, "dir": None}
        for e in range(s + (3 if leave_after_core else 2), len(X) - 1):
            a, b = X[e]; q = X[e + 1]
            touches = lo(X[e]) <= ZG and hi(X[e]) >= ZD
            if not touches:
                continue
            if b > a and b > ZG and (lo(q) > ZG if touch_returns else lo(q) >= ZG):
                z.update(e=e, q=e + 1, dir="up"); break
            if b < a and b < ZD and (hi(q) < ZD if touch_returns else hi(q) <= ZD):
                z.update(e=e, q=e + 1, dir="down"); break
        out.append(z)
        if z["q"] is None:
            break
        s = z["q"]
    return out

def third_points(points, closed=False, first_only=False, leave_after_core=False):
    """Third-kind points of the first center found from each start, by candidate."""
    X = segs(points); res = []
    for z in centers(points, touch_returns=not closed, leave_after_core=leave_after_core):
        ZD, ZG = z["ZD"], z["ZG"]; seen_leave = False
        stop = z["q"] if z["q"] is not None else len(X) - 1
        for e in range(z["s"] + (3 if leave_after_core else 2), min(stop, len(X) - 1)):
            a, b = X[e]; q = X[e + 1]
            if not (lo(X[e]) <= ZG and hi(X[e]) >= ZD):
                continue
            up = b > a and b > ZG; down = b < a and b < ZD
            if not (up or down):
                continue
            if first_only and seen_leave:
                break
            seen_leave = True
            ok = (lo(q) >= ZG if closed else lo(q) > ZG) if up else (hi(q) <= ZD if closed else hi(q) < ZD)
            if ok:
                res.append({"center_s": z["s"], "q": e + 1, "kind": "3buy" if up else "3sell",
                            "price": lo(q) if up else hi(q)})
                break
    return res

CASES = {
    "E1 minimal 3buy (L61:56 five pieces)": [18, 12, 16, 13, 20, 17],
    "E2 retest touches ZG": [18, 12, 16, 13, 20, 16],
    "E3 second leave": [18, 12, 16, 13, 20, 15, 22, 18],
    "E4 minimal 3sell": [12, 18, 14, 17, 10, 13],
    "E5 third member leaves (four pieces)": [10, 16, 12, 20, 17],
    "E6 second leave after the end": [18, 12, 16, 13, 20, 17, 10, 12],
    "E8 candidate C leaves the center open": [10, 16, 12, 20, 17, 25, 22, 30, 27, 35],
    "E7 two centers, rebound from 8 runs through the core": [30, 22, 27, 24, 26, 18, 21, 12, 16, 13, 8, 20, 17],
}
report = {"cases": {}}
for name, p in CASES.items():
    report["cases"][name] = {
        "points": p, "centers_022": centers(p),
        "A_strict_per_leave": third_points(p), "B_closed_per_leave": third_points(p, closed=True),
        "A_strict_first_only": third_points(p, first_only=True),
        "C_leave_after_core": third_points(p, leave_after_core=True),
        "centers_C": centers(p, leave_after_core=True)}

c = report["cases"]
assert (c["E1 minimal 3buy (L61:56 five pieces)"]["centers_022"][0]["ZD"], c["E1 minimal 3buy (L61:56 five pieces)"]["centers_022"][0]["ZG"]) == (13, 16)
assert c["E1 minimal 3buy (L61:56 five pieces)"]["A_strict_per_leave"] == [{"center_s": 0, "q": 4, "kind": "3buy", "price": 17}]
assert c["E2 retest touches ZG"]["A_strict_per_leave"] == []
assert c["E2 retest touches ZG"]["B_closed_per_leave"][0]["price"] == 16
assert c["E2 retest touches ZG"]["centers_022"][0]["e"] is None
assert c["E3 second leave"]["A_strict_per_leave"] == [{"center_s": 0, "q": 6, "kind": "3buy", "price": 18}]
assert c["E3 second leave"]["A_strict_first_only"] == []
assert c["E3 second leave"]["centers_022"][0]["e"] == 5
z4 = c["E4 minimal 3sell"]["centers_022"][0]
assert (z4["ZD"], z4["ZG"]) == (14, 17)
assert c["E4 minimal 3sell"]["A_strict_per_leave"] == [{"center_s": 0, "q": 4, "kind": "3sell", "price": 13}]

z5 = c["E5 third member leaves (four pieces)"]
assert (z5["centers_022"][0]["ZD"], z5["centers_022"][0]["ZG"], z5["centers_022"][0]["e"]) == (12, 16, 2)
assert z5["A_strict_per_leave"] == [{"center_s": 0, "q": 3, "kind": "3buy", "price": 17}]

def literal_points(points):
    """Clauses 2-4 of the first draft read literally: any segment that touches the core of a
    memo022 center and leaves it, with a non-returning next segment, at any position."""
    X = segs(points); res = []
    for z in centers(points):
        ZD, ZG = z["ZD"], z["ZG"]
        for e in range(len(X) - 1):
            a, b = X[e]; q = X[e + 1]
            if not (lo(X[e]) <= ZG and hi(X[e]) >= ZD):
                continue
            if (b > a and b > ZG and lo(q) > ZG) or (b < a and b < ZD and hi(q) < ZD):
                res.append({"center_s": z["s"], "e": e, "end_e": z["e"]})
    return res

z6 = c["E6 second leave after the end"]
assert z6["A_strict_per_leave"] == [{"center_s": 0, "q": 4, "kind": "3buy", "price": 17}]
lit6 = [p for p in literal_points(CASES["E6 second leave after the end"]) if p["center_s"] == 0]
assert [p["e"] for p in lit6] == [3, 5]  # literal reading adds a third sell at 12 after the end
c["E6 second leave after the end"]["literal_first_draft"] = lit6
z7 = c["E7 two centers, rebound from 8 runs through the core"]
assert [(z["ZD"], z["ZG"]) for z in z7["centers_022"]] == [(24, 27), (13, 16)]
assert [(x["kind"], x["price"]) for x in z7["A_strict_per_leave"]] == [("3sell", 21), ("3buy", 17)]
# candidate C column of the memo table
C = {k: [(x["kind"], x["price"]) for x in v["C_leave_after_core"]] for k, v in c.items()}
assert C["E1 minimal 3buy (L61:56 five pieces)"] == [("3buy", 17)]
assert C["E2 retest touches ZG"] == []
assert C["E3 second leave"] == [("3buy", 18)]
assert C["E4 minimal 3sell"] == [("3sell", 13)]
assert C["E5 third member leaves (four pieces)"] == [] and c["E5 third member leaves (four pieces)"]["centers_C"][0]["e"] is None
assert C["E6 second leave after the end"] == [("3buy", 17)]
assert C["E7 two centers, rebound from 8 runs through the core"] == [("3sell", 21), ("3buy", 17)]

z8 = c["E8 candidate C leaves the center open"]
assert [(z["ZD"], z["ZG"], z["e"]) for z in z8["centers_022"]][:2] == [(12, 16, 2), (22, 25, None)] or \
       [(z["ZD"], z["ZG"]) for z in z8["centers_022"]][:2] == [(12, 16), (22, 25)]
assert [(z["ZD"], z["ZG"], z["e"]) for z in z8["centers_C"]] == [(12, 16, None)]

# Random coarse-grid zigzags: where do the clauses decide alone, and does A equal the 022 end?
rng = random.Random(46)
N, LEN, GRID = 10000, 13, 10
stats = {"paths": N, "segments_per_path": LEN - 1, "grid": f"integers 0..{GRID}",
         "paths_with_center": 0, "paths_with_A": 0, "A_equals_022_end": 0, "A_differs_022_end": 0,
         "B_differs_A": 0, "F_differs_P": 0,
         "A_points": 0, "A_points_leave_is_third_member": 0,
         "literal_after_end": 0, "literal_before_third_member": 0, "C_differs_A": 0, "C_last_center_open_3plus_untouched": 0}
for _ in range(N):
    p = [rng.randint(0, GRID)]
    up = rng.random() < 0.5
    while len(p) < LEN:
        if up and p[-1] == GRID or not up and p[-1] == 0:
            up = not up  # no room in this direction; turn instead
        nxt = rng.randint(p[-1] + 1, GRID) if up else rng.randint(0, p[-1] - 1)
        p.append(nxt); up = not up
    zs = centers(p)
    if zs: stats["paths_with_center"] += 1
    A = third_points(p); B = third_points(p, closed=True); F = third_points(p, first_only=True)
    if A: stats["paths_with_A"] += 1
    ends = [(z["s"], z["q"]) for z in zs if z["q"] is not None]
    if [(a["center_s"], a["q"]) for a in A] == ends: stats["A_equals_022_end"] += 1
    else: stats["A_differs_022_end"] += 1
    if B != A: stats["B_differs_A"] += 1
    if third_points(p, leave_after_core=True) != A: stats["C_differs_A"] += 1
    zc = centers(p, leave_after_core=True)
    if zc and zc[-1]["e"] is None:
        Xs = segs(p); z = zc[-1]
        later = Xs[z["s"] + 3:]
        if len(later) >= 3 and not any(lo(x) <= z["ZG"] and hi(x) >= z["ZD"] for x in later):
            stats["C_last_center_open_3plus_untouched"] += 1
    lit = literal_points(p)
    if any(x["end_e"] is not None and x["e"] > x["end_e"] for x in lit): stats["literal_after_end"] += 1
    if any(x["e"] < x["center_s"] + 2 for x in lit): stats["literal_before_third_member"] += 1
    for a in A:
        stats["A_points"] += 1
        if a["q"] - 1 == a["center_s"] + 2: stats["A_points_leave_is_third_member"] += 1
    if F != A: stats["F_differs_P"] += 1
stats["note"] = ("A_equals_022_end compares the scan with itself (same loop bounds); it checks the script, "
                 "not the definition. literal_* count the first draft's clauses read without position bounds.")
report["random"] = stats
assert stats["A_differs_022_end"] == 0, "candidate A should coincide with the memo022 end evidence"
json.dump(report, open("artifacts/mas/memo046-buysellpoint/example-check.json", "w"), indent=1)
print(json.dumps(stats))
print("all assertions passed")
