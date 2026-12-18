"""Extra numbers used in draft.md beyond scripts/example_check.py. Standard library only."""
import contextlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
with contextlib.redirect_stdout(io.StringIO()):
    import example_check as ex

P = ex.P


def included(x, y):
    return (x[0] <= y[0] and x[1] >= y[1]) or (y[0] <= x[0] and y[1] >= x[1])


# 002: inclusion, direction up, then a top fractal
r = [(10, 14), (12, 18), (13, 16), (11, 15)]
assert not included(r[0], r[1]) and included(r[1], r[2])
up = (max(r[1][0], r[2][0]), max(r[1][1], r[2][1]))
down = (min(r[1][0], r[2][0]), min(r[1][1], r[2][1]))
print("merged up", up, "merged down", down, "| next included?", included(up, r[3]),
      "| top fractal", ex.fractal([r[0], up, r[3]], "top"))


def merge(raw):
    """Merge left to right; returns (low, high, number of raw bars)."""
    out = [(*raw[0], 1)]
    for b in raw[1:]:
        last = out[-1]
        if included(last[:2], b):
            rising = len(out) < 2 or last[1] > out[-2][1]
            f = max if rising else min
            out[-1] = (f(last[0], b[0]), f(last[1], b[1]), last[2] + 1)
        else:
            out.append((*b, 1))
    return out


# 002: smallest strokes for figure 4
old = [(13, 17), (10, 14), (12, 16), (15, 20), (17, 23), (19, 26), (16, 22)]
new = [(13, 17), (10, 14), (12, 18), (13, 17), (16, 22), (18, 26), (15, 23)]
for name, raw in (("old", old), ("new", new)):
    m = merge(raw)
    iv = [b[:2] for b in m]
    n = len(m)
    print(name, "merged", iv, "bottom", ex.fractal(iv[:3], "bottom"), "top", ex.fractal(iv[-3:], "top"),
          "| free merged bars between the fractals", n - 6, "| raw bars between extremes", len(raw) - 4)

# 003: effect of counting the entering segment into the center
for name, i in (("A", 0), ("B", 4)):
    print("counted from the entering segment:", name, ex.center(i))
print("then GG of B < DD of A?", ex.center(4)["GG"], "<", ex.center(0)["DD"], ex.center(4)["GG"] < ex.center(0)["DD"])

# 005: the two falling legs inside c
print("leg 76->58", ex.measures(ex.t_end[8], ex.t_end[9]), "| leg 64->52", ex.measures(ex.t_end[10], ex.t_end[11]))
b, c = ex.measures(*ex.b), ex.measures(*ex.c)
print("area c/b", round(c["area"] / b["area"], 3), "height c/b", round(c["height"] / b["height"], 3))
for pair in ((6, 13), (10, 22), (12, 26), (24, 52)):
    dif = [x - y for x, y in zip(ex.ema(ex.closes, pair[0]), ex.ema(ex.closes, pair[1]))]
    h = [x - y for x, y in zip(dif, ex.ema(dif, 9))]
    a = [round(sum(-v for v in h[lo + 1:hi + 1] if v < 0), 2) for lo, hi in (ex.b, ex.c)]
    print("area b, c with averages", pair, a, "c weaker" if a[1] < a[0] else "c NOT weaker")

# 007: midpoints around B; m = 71
print("m of B", (68 + 74) / 2)
for i in range(5, 15):
    lo, hi = ex.seg(i)
    print(f"{P[i]}->{P[i + 1]} midpoint {(lo + hi) / 2}")
print("two smallest levels: 4**3 =", 4 ** 3)
