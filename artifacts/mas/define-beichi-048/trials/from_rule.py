"""Independent evaluation of A-rule and B-rule on a supplied snapshot."""

from math import floor


def scan(doc, mode):
    if mode not in ("A", "B"):
        raise ValueError(mode)
    segments, centers, h = doc["segments"], doc["centers"], doc["h"]

    def force(direction, left, right):
        return sum(
            max(direction * h[x], 0)
            for x in range(floor(left) + 1, floor(right) + 1)
        )

    def judge(p, z):
        q = z["q"]
        i = q + 1
        if p["gg"] < z["dd"]:
            direction, extreme = 1, 3
        elif z["gg"] < p["dd"]:
            direction, extreme = -1, 2
        else:
            return "no"
        leave = segments[z["e"]]
        if (leave[1] - leave[0]) * direction <= 0:
            return "no"

        if mode == "A":
            start = segments[p["e"]][4]
            stop = segments[z["s"]][4]
            departure = leave[4]
        else:
            start, stop, departure = p["right"], z["left"], z["right"]
            if None in (start, stop, departure) or start >= stop:
                return "missing"

        entry = force(direction, start, stop)
        if i == len(segments):
            # Free future prices can clear all previous extremes. Future
            # weights can add zero or arbitrarily much to this lower bound.
            lower_bound = force(direction, departure, segments[q][5])
            return "wait" if lower_bound < entry else "no"

        target = segments[i]
        price = target[1]
        new_extreme = price == target[extreme] and all(
            direction * price > direction * segments[j][extreme]
            for j in range(p["s"], i)
        )
        weaker = force(direction, departure, target[5]) < entry
        return "yes" if new_extreme and weaker else "no"

    return [
        judge(p, z)
        for p, z in zip(centers, centers[1:])
        if z["q"] is not None
    ]
