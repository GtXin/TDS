"""Check the worked examples planned for memo036. Standard library only.

Main example: segment end points of a fall with two centers, a divergence
and the three kinds of buy point. Bars between end points are straight lines;
the durations are chosen, so MACD values illustrate and prove nothing.
"""

P = [100, 80, 90, 82, 92, 66, 74, 68, 76, 58, 64, 52, 70, 57, 80, 76, 88]
BARS = [12, 8, 8, 8, 10, 6, 5, 6, 12, 6, 14, 10, 8, 12, 5, 10]  # bars per segment


def seg(i):
    """Price interval [low, high] of segment i, from P[i] to P[i+1]."""
    return min(P[i], P[i + 1]), max(P[i], P[i + 1])


def overlap(*iv):
    return max(a for a, _ in iv), min(b for _, b in iv)


def center(i):
    """Center from three consecutive segments i, i+1, i+2."""
    s = [seg(i), seg(i + 1), seg(i + 2)]
    zd, zg = overlap(*s)
    z = [s[0], s[2]]  # the two Z segments
    assert (zd, zg) == (max(d for d, _ in z), min(g for _, g in z))
    return dict(ZD=zd, ZG=zg, DD=min(d for d, _ in z), GG=max(g for _, g in z))


A, B, C = center(1), center(5), center(9)
print("A", A, "\nB", B, "\nC (58-64, 64-52, 52-70)", C)
print("trend A->B (later GG < earlier DD):", B["GG"], "<", A["DD"], B["GG"] < A["DD"])
print("third-kind sell of A: pullback high 74 < ZD_A", 74 < A["ZD"])
print("third-kind sell of B: pullback high 64 < ZD_B", 64 < B["ZD"])
print("c makes a new low: 52 < 66", 52 < 66)
print("rebound 70 reaches DD_B", 70 >= B["DD"], "| enters [ZD,ZG] of B", 70 >= B["ZD"])
print("B and C ranges touch -> larger center:", C["GG"] >= B["DD"], "and ZG_C < ZD_B", C["ZG"] < B["ZD"])
print("second-kind buy 57 > 52", 57 > 52, "| third-kind buy: 76 > ZG_B", 76 > B["ZG"], "and > ZG_C", 76 > C["ZG"])
low_rebound = [58, 64, 52, 63]
print("if the rebound stopped at 63: GG of C would be", max(64, 63), "< DD_B", B["DD"], "-> third separate center")

closes, t_end = [float(P[0])], [0]
for i, n in enumerate(BARS):
    closes += [P[i] + (P[i + 1] - P[i]) * k / n for k in range(1, n + 1)]
    t_end.append(len(closes) - 1)


def ema(x, n):
    out, a = [x[0]], 2 / (n + 1)
    for v in x[1:]:
        out.append(out[-1] + a * (v - out[-1]))
    return out


dif = [a - b for a, b in zip(ema(closes, 12), ema(closes, 26))]
dea = ema(dif, 9)
hist = [a - b for a, b in zip(dif, dea)]


def measures(lo, hi):
    h = [-v for v in hist[lo + 1:hi + 1] if v < 0]
    return dict(area=round(sum(h), 2), height=round(max(h), 2), low_dif=round(min(dif[lo + 1:hi + 1]), 2))


b, c = (t_end[4], t_end[5]), (t_end[8], t_end[11])
print("b 92->66", b, measures(*b), "slope", round(26 / (b[1] - b[0]), 2))
print("c 76->52", c, measures(*c), "slope", round(24 / (c[1] - c[0]), 2))
print("c last leg 64->52", measures(t_end[10], t_end[11]))


def fractal(x, kind):
    (d1, g1), (d2, g2), (d3, g3) = x
    top = g2 > max(g1, g3) and d2 > max(d1, d3)
    bottom = d2 < min(d1, d3) and g2 < min(g1, g3)
    return top if kind == "top" else bottom


def gap(x, y):
    return max(x[0], y[0]) > min(x[1], y[1])


c1 = [(14, 18), (16, 22), (12, 20)]
print("case 1: gap", gap(c1[0], c1[1]), "top", fractal(c1, "top"))
c2, second = [(13, 16), (18, 24), (15, 22)], [(18, 22), (15, 20), (16, 23)]
print("case 2: gap", gap(c2[0], c2[1]), "top", fractal(c2, "top"), "second sequence bottom", fractal(second, "bottom"))
