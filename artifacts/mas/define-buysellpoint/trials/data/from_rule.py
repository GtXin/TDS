"""WX041 第七步，按甲、乙两份规则判断给定快照。"""


def _departure(row, d, g):
    """触及闭核且沿本段方向越界，返回所对应的买卖方向。"""
    a, b, low, high = row
    if low <= g and high >= d:
        if b > a and b > g:
            return "B"
        if b < a and b < d:
            return "S"
    return None


def _extreme(side, row):
    return row[2] if side == "B" else row[3]


def third(candidate, x):
    """从本次左端重取上游中枢列。省略的合法键一律为否。"""
    points = {}
    s, n = 0, len(x)
    while s + 2 < n:
        d = max(x[s][2], x[s + 1][2], x[s + 2][2])
        g = min(x[s][3], x[s + 1][3], x[s + 2][3])
        if d > g:
            s += 1
            continue

        # 终段从第三段起算，乙案的分向首次离开只从第四段起算。
        used = set()
        for e in range(s + 2, n):
            side = _departure(x[e], d, g)
            if side is None:
                continue
            eligible = e >= s + 3 and (candidate == "A" or side not in used)
            q = e + 1
            if q == n:
                if eligible:
                    points[s, e, side] = ("P", None)
                return points

            price = _extreme(side, x[q])
            outside = price > g if side == "B" else price < d
            if outside:
                if eligible:
                    points[s, e, side] = ("Y", price)
                # 不命名也照常结束，上游从确认段重新选枢。
                s = q
                break
            if candidate == "B" and e >= s + 3:
                used.add(side)
        else:
            break  # 当前枢开放，不能另立下一枢。
    return points


def _matches(value, expected):
    return None if value is None else value == expected


def _all_conditions(*facts):
    if False in facts:
        return False
    return None if None in facts else True


def _either(left, right):
    if left is True or right is True:
        return True
    if left is None or right is None:
        return None
    return False


def conditional(candidate, kind, side, p, x, f):
    """只使用本题给定的独立事实，None 保留到相应的合取或析取。"""
    buy = side == "B"
    if kind == 2:
        if len(x) != 2 or x[0][0] != p:
            return ("N", None)
        first_up = x[0][1] > x[0][0]
        second_down = x[1][1] < x[1][0]
        if first_up != buy or second_down != buy:
            return ("N", None)

    trend = _matches(f.get("trend"), "down" if buy else "up")
    trend_end = _all_conditions(trend, f.get("ended"))
    core = f.get("core")
    outside = None if core is None else (p < core[0] if buy else p > core[1])
    regular = _all_conditions(trend_end, outside, _matches(f.get("div"), side))
    basis, price = regular, p
    if kind == 2:
        extreme = _extreme(side, x[1])
        held = extreme >= p if buy else extreme <= p
        change = _matches(f.get("change"), side)
        other = change if candidate == "A" else _either(trend_end, change)
        basis = _either(regular, _all_conditions(other, _either(held, f.get("osc"))))
        price = extreme if candidate == "A" else x[1][1]

    result = _all_conditions(f.get("phase"), basis)
    if result is None:
        return ("M", None)
    return ("Y", price) if result else ("N", None)


def locate(candidate, kind, side, row, order):
    """给已成立的点返回原位置和价格，位置不作整数转换。"""
    if candidate == "B" and kind == 2:
        return order[-1][0], row[1]
    extreme = _extreme(side, row)
    for position, price in reversed(order):
        if price == extreme:
            return position, price
    raise ValueError("源笔端点序列未给出该段实极值")
