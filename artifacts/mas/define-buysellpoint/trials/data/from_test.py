"""WX041 第七步。只由 A、B 的检验步骤逐项实现，输入已是固定段链。"""


def _core(x, start):
    """自 start 起最早的三段交集，闭区间可退化为一点。"""
    for s in range(start, len(x) - 2):
        u, v, w = x[s], x[s + 1], x[s + 2]
        low = max(u[2], v[2], w[2])
        high = min(u[3], v[3], w[3])
        if low <= high:
            return s, low, high
    return None


def _departure(row, low, high):
    a, b, floor, ceiling = row
    if floor <= high and ceiling >= low:
        if b > a and b > high:
            return "B"
        if b < a and b < low:
            return "S"
    return None


def _outside(row, side, low, high):
    return row[2] > high if side == "B" else row[3] < low


def _extreme(row, side):
    return row[2] if side == "B" else row[3]


def _third_a(x):
    # 甲 3–5。回试失败时直接从该段再找离开。
    answers = {}
    start = 0
    while (core := _core(x, start)) is not None:
        s, low, high = core
        for j in range(s + 2, len(x)):
            side = _departure(x[j], low, high)
            if side is None:
                continue
            q = j + 1
            if q == len(x):
                if j >= s + 3:
                    answers[s, j, side] = ("P", None)
                return answers
            if _outside(x[q], side, low, high):
                if j >= s + 3:
                    answers[s, j, side] = ("Y", _extreme(x[q], side))
                start = q
                break
        else:
            break
    return answers


def _centers_b(x):
    # 乙 14–15。每枢给出可查的最后一个 e，独立于其后三类筛选。
    start = 0
    while (core := _core(x, start)) is not None:
        s, low, high = core
        for i in range(s + 2, len(x) - 1):
            side = _departure(x[i], low, high)
            if side is not None and _outside(x[i + 1], side, low, high):
                yield s, i, low, high
                start = i + 1
                break
        else:
            yield s, len(x) - 1, low, high
            return


def _third_b(x):
    answers = {}
    for s, last, low, high in _centers_b(x):
        seen = set()
        for e in range(s + 3, last + 1):
            side = _departure(x[e], low, high)
            if side is None or side in seen:
                continue
            seen.add(side)  # 乙 18。触边失败仍占用本方向的第一次。
            q = e + 1
            if q == len(x):
                answers[s, e, side] = ("P", None)
            elif _outside(x[q], side, low, high):
                answers[s, e, side] = ("Y", _extreme(x[q], side))
    return answers


def third(candidate, x):
    """一切未列的合法 (s, e, side) 均为 N。"""
    return _third_a(x) if candidate == "A" else _third_b(x)


def _fact(f, key, expected):
    value = f.get(key)
    return None if value is None else value == expected


def _all(*terms):
    if False in terms:
        return False
    return None if None in terms else True


def _any(*terms):
    if True in terms:
        return True
    return None if None in terms else False


def _answer(value, price):
    if value is None:
        return "M", None
    return ("Y", price) if value else ("N", None)


def conditional(candidate, kind, side, p, x, f):
    """一类问 p，二类只问 x 给出的末次回试。"""
    buy = side == "B"
    if kind == 2:
        if len(x) != 2:
            return "N", None
        first, last = x
        if (first[1] > first[0]) != buy or (last[1] < last[0]) != buy:
            return "N", None

    phase = _fact(f, "phase", True)
    trend = _fact(f, "trend", "down" if buy else "up")
    ended = _fact(f, "ended", True)
    core = f.get("core")
    beyond = None if core is None else (p < core[0] if buy else p > core[1])
    div = _fact(f, "div", side)
    regular = _all(trend, ended, beyond, div)
    if kind == 1:
        return _answer(_all(phase, regular), p)

    extreme = _extreme(last, side)
    held = extreme >= p if buy else extreme <= p
    osc = _fact(f, "osc", True)
    change = _fact(f, "change", side)
    if candidate == "A":  # 甲 12–13
        other = _all(change, _any(held, osc))
        return _answer(_all(phase, _any(regular, other)), extreme)
    # 乙 11–13。检验用实极值，报点用几何末价。
    turning = _any(_all(trend, ended), change)
    other = _all(turning, _any(held, osc))
    return _answer(_all(phase, _any(regular, other)), last[1])


def locate(candidate, kind, side, row, order):
    """返回原位置与价。若无原始锚，位置留空，仍保留点价。"""
    if candidate == "B" and kind == 2:
        return (order[-1][0] if order else None), row[1]
    price = _extreme(row, side)
    if order:
        for position, value in reversed(order):
            if value == price:
                return position, price
    return None, price
