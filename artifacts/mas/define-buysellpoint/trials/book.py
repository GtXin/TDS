"""Link both readers' grouped cases to available evidence. Exercise extra stated numbers
after the case freeze. They are not independent answers from the author.
"""

from collections import Counter
from itertools import pairwise, product

from restart import chain
from verify import HERE, N, ask, check_files, core, short, write

KEYS = ["trend", "core", "ended", "div", "change", "phase", "osc"]
questions = []


def test(name, k, side, path, f=None, key=None, adjust=None, note=""):
    x = chain(path)
    if adjust is not None:
        x[adjust[0]][2:] = adjust[1:]
    assert all((a[1] - a[0]) * (b[1] - b[0]) < 0 for a, b in pairwise(x))
    assert all(lo <= min(a, b) < max(a, b) <= hi for a, b, lo, hi in x)
    facts = {key: None for key in KEYS} | (f or {})
    if k == 3:
        s, e = key
        values = [short(ask("third", c, x).get((s, e, side), N)) for c in "AB"]
        marker = (key, core(x, s))
    else:
        values = [
            short(ask("conditional", c, k, side, path[0], x, facts)) for c in "AB"
        ]
        marker = facts
    questions.append([name, k, side, x or path, marker, *values, note])
    return tuple(values)


def main():
    check_files()
    assert __debug__
    for side, v, core_, seq in [
        ("B", 7, [10, 12], [7, 11, 9]),
        ("S", 23, [18, 20], [23, 19, 21]),
    ]:
        common = {
            "trend": "down" if side == "B" else "up",
            "core": core_,
            "div": side,
            "ended": True,
        }
        for k in (1, 2):
            p = seq if k == 2 else [v]
            assert test("二A3", k, side, p, common, note="原题未交中阴事实") == (
                "M",
                "M",
            )
            assert (
                test(
                    "二A3",
                    k,
                    side,
                    p,
                    dict(**common, phase=True),
                    note="另补所问点的阶段",
                )
                == (f"Y@{p[-1]}",) * 2
            )
    for side, seq, zone in [
        ("B", [11, 19, 14, 20, 16], [15, 17]),
        ("S", [29, 21, 26, 20, 24], [23, 25]),
    ]:
        basic = {"trend": "down" if side == "B" else "up", "ended": True, "core": zone}
        for j in (0, 2, 4):
            k = 1 if not j else 2
            test(
                "一A1",
                k,
                side,
                seq[: j + 1],
                basic,
                note="未给阶段与本级背驰，卖侧末枢按反形补",
            )
            test(
                "一A1",
                k,
                side,
                seq[: j + 1],
                dict(**basic, div=side, phase=True),
                note="补齐常规事实",
            )
    for side, start, more in [
        ("B", [14, 10, 12, 10, 16], [13, 12, 11]),
        ("S", [8, 12, 10, 12, 6], [9, 10, 11]),
    ]:
        for j, pt in enumerate(more):
            assert test("二C3", 3, side, start + [pt], key=(0, 3)) == (
                (f"Y@{pt}",) * 2 if j == 0 else ("N", "N")
            )
        assert test("二C3", 3, side, start, key=(0, 3), note="只到离开末段") == (
            "P",
            "P",
        )
        retrace = [17, 14] if side == "B" else [5, 8]
        test(
            "二C3", 3, side, start + [more[0]] + retrace, key=(0, 5), note="该枢已结束"
        )
    for side, start, more, other in [
        ("B", [20, 12, 18, 12, 25], [20, 18, 16], [27, 21]),
        ("S", [11, 18, 12, 18, 5], [10, 12, 14], [3, 9]),
    ]:
        for pt in more:
            q = start + [pt]
            test("一B1", 3, side, q, key=(0, 3), note="给定核心，前三段另构")
            test("一B1", 3, side, q + other, key=(0, 5), note="再试一次，前三段另构")
    for name, p0, stem in [
        ("一C3", 2400, [1600, 998, 1558, 998]),
        ("二D3", 3000, [1600, 998, 1558, 998]),
    ]:
        for pt in (1600, 1558, 1500):
            test(
                name,
                3,
                "B",
                stem + [p0, pt],
                key=(0, 3),
                note="给定年枢，前三段另构，仅查同形条件",
            )
    for side, p, a, prices in [
        ("S", 23, 15, [21, 23, 25]),
        ("B", 11, 19, [13, 11, 9]),
        ("B", 7, 15, [9]),
        ("S", 23, 15, [24]),
    ]:
        tag = "一F2" if len(prices) == 3 else "二G2"
        for b, osc in product(prices, [True, False]):
            f = {"div": "none", "change": side, "osc": osc}
            assert test(tag, 1, side, [p], f, note="外给小转大，本级明无背驰") == (
                "N",
                "N",
            )
            test(tag, 2, side, [p, a, b], f, note="所问回试阶段未交")
            test(tag, 2, side, [p, a, b], dict(**f, phase=True), note="另补阶段为真")
    for name, path, side, zone in [
        ("二I1", [7, 11, 6], "B", [10, 12]),
        ("二I1", [7, 11, 7], "B", [10, 12]),
        ("二I1", [7, 11, 8], "B", [10, 12]),
        ("二I1", [23, 19, 24], "S", [18, 20]),
        ("一J1", [11, 23, 19], "B", [15, 17]),
        ("一J1", [11, 16, 9], "B", [15, 17]),
        ("一J1", [11, 16, 13, 17, 14], "B", [15, 17]),
        ("二I1", [7, 11, 8, 12, 9], "B", [10, 12]),
    ]:
        f = {
            "div": side,
            "trend": "down" if side == "B" else "up",
            "ended": True,
            "phase": True,
            "core": zone,
        }
        test(name, 2, side, path, f, note="把外给转折拆成独立常规事实，含镜像与借称题")
        if path == [7, 11, 8]:
            assert test(
                name, 2, side, path, f, adjust=(1, 6, 11), note="段内极值另给"
            ) == ("Y@6", "Y@8")
    for pos in (0, 1):
        path = [4244, 4305, 4276, 4312, 4244, 4272][pos:]
        assert test(
            "二H2", 3, "S", path, key=(0, 3 - pos), note="69 起或 70 起，拟价"
        ) == (("Y@4272",) * 2 if pos == 0 else ("N", "N"))
    write(
        HERE / "book.csv",
        "source kind side input conditions_or_center A B scope",
        questions,
    )
    print(len(questions), Counter(r[0] for r in questions))
    print(Counter((a, b) for *_, a, b, n in questions))


if __name__ == "__main__":
    main()
