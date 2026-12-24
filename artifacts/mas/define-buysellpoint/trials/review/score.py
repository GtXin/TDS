"""Post hoc executable readings of the five questions. No changes to paper or answer key."""

import sys
from itertools import pairwise
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from verify import N, ask, check_files, dump, short

answers = {}


def geometry(points):
    assert all(
        (a - b) * (b - c) < 0
        for a, b, c in zip(points, points[1:], points[2:], strict=False)
    )
    return [[a, b, min(a, b), max(a, b)] for a, b in pairwise(points)]


def retest(label, path, leave, side, expected):
    index = (0, leave, side)
    xs = geometry(path)
    val = short(ask("third", "A", xs).get(index, N))
    assert val == expected, (label, val)
    answers[label] = [path, index, val]


def conditional(label, prices, facts, side, expected):
    k = 1 if len(prices) == 1 else 2
    t = ask("conditional", "A", k, side, prices[0], geometry(prices), facts)
    assert short(t) == expected, (label, t)
    answers[label] = [prices, side, k, facts, expected]


def main():
    assert __debug__
    check_files()
    buy = {
        "trend": "down",
        "core": [10, 12],
        "ended": True,
        "div": "B",
        "phase": True,
        "change": None,
        "osc": None,
    }
    conditional("1a", [7], buy, "B", "Y@7")
    conditional("1b", [7, 11, 8], buy, "B", "Y@8")
    conditional("1b_no_phase", [7, 11, 8], {**buy, "phase": None}, "B", "M")
    retest("1c", [14, 10, 12, 7, 11, 8], 3, "B", "N")
    conditional("2a", [7, 16, 13], buy, "B", "Y@13")
    retest("2b", [14, 10, 12, 7, 16, 13], 3, "B", "Y@13")
    retest("2c_first_stays", [14, 10, 12, 7, 16, 13, 17, 14], 3, "B", "Y@13")
    retest("2c_later", [14, 10, 12, 7, 16, 13, 17, 14], 5, "B", "N")
    sell = {**buy, "trend": "up", "core": [4276, 4305], "div": "S"}
    q3 = [4244, 4305, 4276, 4312, 4244, 4272]
    q4 = [23, 15, 21]
    small = {**sell, "core": None, "div": "none", "change": "S", "ended": None}
    for f, code in ((None, "M"), (True, "Y"), (False, "N")):
        for lab, t, p in [("3a", sell, q3[3:]), ("4b", small, q4)]:
            conditional(
                lab + "_" + str(f),
                p,
                {**t, "phase": f},
                "S",
                code if code != "Y" else "Y@" + str(p[-1]),
            )
    retest("3b", q3, 3, "S", "Y@4272")
    retest("3c", q3[1:], 2, "S", "N")
    conditional("4a", [23], {**small, "phase": None}, "S", "N")
    head = [14, 10, 12, 10, 16]
    retest("5t", head, 3, "B", "P")
    retest("5a", head + [13], 3, "B", "Y@13")
    retest("5b", head + [11], 3, "B", "N")
    dump(here / "calls.json", answers)
    print("Five questions, A, including additional hypotheses:", len(answers), "checks")


if __name__ == "__main__":
    main()
