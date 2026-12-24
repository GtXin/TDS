"""Arithmetic check of memo045 constructed example. Not a detector; segment endpoints are given, not derived from bars."""
import json

def seg(v, i):
    a, b = v[i], v[i + 1]
    return {"i": i, "lo": min(a, b), "hi": max(a, b), "up": b > a}

def core(v, s):
    xs = [seg(v, s + k) for k in range(3)]
    return max(x["lo"] for x in xs), min(x["hi"] for x in xs)

def amp(a, b):  # demo force only: relative amplitude, KWX method 1; not the definition of 力度
    return abs(b - a) / a

main = [8, 14, 11, 13, 19, 16, 18.5, 17, 20.5, 19, 21, 19.5]
out = {}
zd1, zg1 = core(main, 0); out["Z1_core"] = [zd1, zg1]
assert (zd1, zg1) == (11, 13)
# Z1 ends upward: X3 leaves above ZG, X4 low 16 > 13
assert main[4] > zg1 and min(main[4], main[5]) > zg1
gg1 = max(seg(main, 0)["hi"], seg(main, 2)["hi"]); dd1 = min(seg(main, 0)["lo"], seg(main, 2)["lo"])
out["Z1_outer_by_Zlegs"] = [dd1, gg1]; assert (dd1, gg1) == (8, 14)
zd2, zg2 = core(main, 4); out["Z2_core"] = [zd2, zg2]; assert (zd2, zg2) == (17, 18.5)
gg2 = max(seg(main, 4)["hi"], seg(main, 6)["hi"]); dd2 = min(seg(main, 4)["lo"], seg(main, 6)["lo"])
out["Z2_outer_by_Zlegs"] = [dd2, gg2]; assert (dd2, gg2) == (16, 19)
assert dd2 > gg1  # Z2 above Z1
# Z2 ends upward: X7 17->20.5, X8 low 19 > ZG 18.5
assert main[8] > zg2 and min(main[8], main[9]) > zg2
E = (main[3], main[4]); X = (main[7], main[10]); P = main[10]
before_X = max(main[:8]); out["max_before_X"] = before_X
assert P > before_X
fE, fX = amp(*E), amp(*X); out["F_demo_E"] = round(fE, 4); out["F_demo_X"] = round(fX, 4)
assert fX < fE
# branch 1: next up segment exceeds P before a new center -> A: new P', B: P=21 no
P2 = 21.5; out["branch1_F_demo_X"] = round(amp(X[0], P2), 4); assert amp(X[0], P2) < fE
# branch 2: falls to <= GG2 before exceeding P -> B closes yes
b2 = main + [20.5, 18.8]; assert max(b2[11:]) < P and b2[-1] <= gg2
# clause witness: pullback X8 to 18 (<= ZG2) means Z2 has not ended upward
assert 18 <= zg2
# tie: equal demo force gives no (strict)
out["checks"] = "all assertions passed"
print(json.dumps(out, ensure_ascii=False, indent=1))
