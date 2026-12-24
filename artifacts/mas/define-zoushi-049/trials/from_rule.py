"""Classify a fixed block using the two candidate rule documents."""


def _envelope(rows):
    return min(row[2] for row in rows), max(row[3] for row in rows)


def _departure(z):
    """Direction of a possible departure still awaiting the next segment."""
    start, end, low, high = z["rows"][-1]
    d, g = z["core"]
    if high < d or low > g:
        return None
    if end > start and end > g:
        return "up"
    if end < start and end < d:
        return "down"
    return None


def _classify(ranges):
    if not ranges:
        return "out"
    if len(ranges) == 1:
        return "panzheng"
    rising = falling = True
    for (lo, hi), (next_lo, next_hi) in zip(ranges, ranges[1:]):
        rising &= next_lo > hi
        falling &= next_hi < lo
    if rising:
        return "up"
    if falling:
        return "down"
    return "out"


def classify_A(zs):
    """Use the pre-departure outer range, excluding a possible final e."""
    ranges = [z["outer"] for z in zs]
    if len(zs) < 2 or zs[-1]["e"] is not None:
        return _classify(ranges)
    last = zs[-1]
    rows = last["rows"]
    ranges[-1] = _envelope(rows[:-1] if _departure(last) else rows)
    return "out" if _classify(ranges) == "out" else "?"


def classify_B(zs):
    """Use each center's same-direction segments, including e if eligible."""
    ranges = [_envelope(z["rows"][::2]) for z in zs]
    result = _classify(ranges)
    if result not in ("up", "down") or zs[-1]["e"] is not None:
        return result

    last = zs[-1]
    price = last["rows"][-1][1]
    lo, hi = ranges[-2]
    # A price across the boundary will enter the next Z unless that row
    # immediately confirms the current departure and belongs outside the center.
    if result == "up":
        return "?" if price > hi or _departure(last) == "down" else "out"
    return "?" if price < lo or _departure(last) == "up" else "out"
