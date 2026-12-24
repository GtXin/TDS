"""按 A-test、B-test 的操作顺序，对给定的连续枢块判型。"""


def _range(rows):
    return min(row[2] for row in rows), max(row[3] for row in rows)


def classify_A(zs):
    if not zs:
        return "out"
    if len(zs) == 1:
        return "panzheng"

    possible = {"up", "down"}
    a, b = zs[0]["outer"]
    for z in zs[1:]:
        if z["e"] is not None:
            lo, hi = z["outer"]
        else:
            rows = z["rows"]
            d, g = z["core"]
            x, y, low, high = rows[-1]
            touch = low <= g and high >= d
            can_leave = touch and ((y > x and y > g) or (y < x and y < d))
            lo, hi = _range(rows[:-1] if can_leave else rows)
        if lo <= b:
            possible.discard("up")
        if hi >= a:
            possible.discard("down")
        if not possible:
            return "out"
        a, b = lo, hi
    if zs[-1]["e"] is None:
        return "?"
    return next(iter(possible))


def classify_B(zs):
    if not zs:
        return "out"
    if len(zs) == 1:
        return "panzheng"

    ranges = [_range(z["rows"][::2]) for z in zs]
    up_ok = down_ok = True
    for (a, b), (lo, hi) in zip(ranges, ranges[1:]):
        if lo <= b:
            up_ok = False
        if hi >= a:
            down_ok = False
        if not up_ok and not down_ok:
            return "out"

    last = zs[-1]
    if last["e"] is not None:
        return "up" if up_ok else "down"
    d, g = last["core"]
    x, p, low, high = last["rows"][-1]
    a, b = ranges[-2]
    if up_ok:
        t = b
    else:
        t = -a
        d, g = -g, -d
        x, p, low, high = -x, -p, -high, -low
    if p > t or (low <= g and high >= d and p < x and p < d):
        return "?"
    return "out"
