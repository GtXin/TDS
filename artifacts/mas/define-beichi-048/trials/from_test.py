"""WX041 independent scanner from the A and B test procedures."""

from math import floor


def scan(doc, mode):
    """Return one decision per adjacent center pair with a confirmed return."""
    if mode not in ("A", "B"):
        raise ValueError(mode)
    segments = doc["segments"]
    centers = doc["centers"]
    weights = doc["h"]

    def measure(direction, left, right):
        return sum(
            max(0, direction * weights[x])
            for x in range(floor(left) + 1, floor(right) + 1)
        )

    def decision(previous, current):
        q = current["q"]
        i = q + 1
        e = current["e"]
        if previous["gg"] < current["dd"]:
            direction = 1
        elif current["gg"] < previous["dd"]:
            direction = -1
        else:
            return "no"
        a, b = segments[e][:2]
        if direction * (b - a) <= 0:
            return "no"

        if mode == "A":
            left = segments[previous["e"]][4]
            right = segments[current["s"]][4]
            start = segments[e][4]
            end = segments[q][5]
        else:
            left, right, start = previous["right"], current["left"], current["right"]
            if None in (left, right, start) or left >= right:
                return "missing"
            end = segments[i if i < len(segments) else q][5]

        incoming = measure(direction, left, right)
        outgoing = measure(direction, start, end)
        if outgoing >= incoming:
            return "no"
        if i >= len(segments):
            return "wait"

        history = segments[previous["s"] : q + 1]
        _, price, low, high, _, last, _ = segments[i]
        if direction == 1:
            if price != high or price <= max(row[3] for row in history):
                return "no"
        elif price != low or price >= min(row[2] for row in history):
            return "no"

        if mode == "A":
            outgoing += measure(direction, end, last)
            if outgoing >= incoming:
                return "no"
        return "yes"

    return [
        decision(previous, current)
        for previous, current in zip(centers, centers[1:])
        if current["q"] is not None
    ]
