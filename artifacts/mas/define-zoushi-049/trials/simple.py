"""Alternative finite calculations in cut.md, section 6. No selection of new rules."""

from compare import *


def simple(zs, variant):
    if not zs:
        return "out"
    if len(zs) == 1:
        return "panzheng"

    def limits(z):
        rs = z["rows"]
        if z["q"] is None:
            a, b, l, h = rs[-1]
            d, g = z["core"]
            leave = l <= g and h >= d and (b > max(a, g) or b < min(a, d))
        if variant == "A":
            if z["q"] is not None:
                return z["outer"]
            picked = rs[:-1] if leave else rs
        else:
            picked = rs[::2]
            if z["q"] is None and not leave:
                picked = picked + [[b] * 4]
        return min(v[2] for v in picked), max(v[3] for v in picked)

    lo, hi = limits(zs[0])
    l, h = limits(zs[1])
    if hi < l:
        sign = "up"
    elif lo > h:
        sign = "down"
    else:
        return "out"
    for z in zs[2:]:
        lo, hi = l, h
        l, h = limits(z)
        if not (hi < l if sign == "up" else lo > h):
            return "out"
    return sign if zs[-1]["e"] is not None else "?"


def validate(path, tally):
    for n in range(1, len(path) + 1):
        zs = records(path[:n])
        for i, j in itertools.combinations(range(len(zs) + 1), 2):
            z = zs[i:j]
            a, b = simple(z, "A"), simple(z, "B")
            assert run(z) == (a, a, b, b), (path, n, z, run(z), a, b)
            tally["comparisons"] += 1
            tally["open"] += z[-1]["q"] is None


if __name__ == "__main__":
    output = {}
    for k, p in real.items():
        output[k] = Counter()
        validate(p, output[k])
    for k in ("random", "overshoot", "hand"):
        output[k] = Counter()
    for i, p in enumerate(random_paths()):
        validate(p, output["random"])
        if i < 1000:
            for j, row in enumerate(p):
                row[2] -= (j + i) % 3
                row[3] += (j + 2 * i) % 4
            validate(p, output["overshoot"])
    for _, p, *_ in cases:
        validate(rows(p), output["hand"])
    for j in (4, 5):
        p = rows([4, 0, 3, 1, 10, 7, 9, 8, 16, 13])
        p[j][2] = 4
        validate(p, output["hand"])
    p = rows([4, 0, 3, 1, 10, 7, 13, 11, 12, 6, 8, 1])
    p[9][3] = 11
    validate(p, output["hand"])
    print(output)
    (ROOT / "trials/simple.json").write_text(json.dumps(output, indent=2) + "\n")
