"""Compare WX050's printed data against the evidence, independently of the PDF check."""

import argparse
import json
import re
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

from checks import ROOT, D, obj, rows

MEMO = Path("memoWX_050_Chan_buysellpoint.md")


def check_grid(table):
    assert table[0][3:] == ["甲买", "甲卖", "乙买", "乙卖", "每案待定"]
    raw = obj("inputs/real", D)
    pivots = obj("inputs/structures", D)
    terminal = obj("verification")["rolling"]["final"]
    labels = rows("labels-final.csv")
    fields = {"strong": "强", "weak": "弱"}
    targets = {}
    for mode, segments in raw.items():
        name = "、".join(fields[t] for t in mode.split("/"))
        centers = pivots[mode]["centers"]
        actual = Counter(
            (r["candidate"], r["side"]) for r in labels if r["mode"] == mode
        )
        extracted = Counter()
        active = {}
        for candidate in "AB":
            for s, e, side, answer in terminal[mode][candidate]:
                if answer == "P":
                    assert e == len(segments) - 1 and candidate not in active
                    active[candidate] = (s, e, side)
                    continue
                assert answer.startswith("Y@") and segments[e + 1][
                    2 if side == "B" else 3
                ] == float(answer[2:])
                extracted[candidate, side] += 1
        assert actual == extracted
        if active:
            assert list(active) == ["A", "B"] and active["A"] == active["B"]
        targets[name] = [
            len(segments),
            sum(t[4] is not None for t in centers),
            *(actual[c, side] for c in "AB" for side in "BS"),
            int(bool(active)),
        ]
    targets["合计"] = [sum(col) for col in zip(*targets.values(), strict=True)]
    assert [r[0] for r in table[1:]] == list(targets)
    issues = []
    for row in table[1:]:
        for field, value, wanted in zip(
            table[0][1:], row[1:], targets[row[0]], strict=True
        ):
            if int(value) != wanted:
                issues.append(f"{row[0]} {field} 印作 {value}，证据为 {wanted}")
    for col in zip(*table[1:], strict=True):
        if col[0] in targets:
            continue
        if sum(map(int, col[:-1])) != int(col[-1]):
            issues.append("分档数与合计不符 " + ", ".join(col))
    return issues


def check_time(table):
    trace = obj("trace")
    bars = rows("references/proj009data/dce-kqm-m-15m.csv", ROOT)
    assert [int(r[0].replace(",", "")) for r in table[1:]] == [
        1811,
        1812,
        1813,
        1814,
        1815,
        len(bars),
    ]
    for num, value, segments, price, evidence in table[1:]:
        n = int(num.replace(",", ""))
        stamp = datetime.fromtimestamp(int(bars[n - 1]["timestamp"]), UTC)
        t = trace[str(n)]
        assert stamp.isoformat() == t["last_bar"] and value == stamp.strftime(
            "%Y-%m-%d %H:%M"
        )
        assert int(segments) == len(t["segments"])
        hits = [hit for hit in t["closures"] if hit[:3] == ["B", 1607, 2820]]
        if not hits:
            assert price == evidence == "未见" and n == 1811
        else:
            (hit,) = hits
            assert int(price) == hit[2] and int(evidence) == hit[4]
            assert hit[3][:5] == [4, 8, 9, 2616, 2655] and hit[4] < n


def check_quotes(table):
    keys = [
        [(17, 67), (21, 38)],
        [(20, 74), (20, 74), (20, 76)],
        [(53, 30), (53, 30)],
        [(101, 22), (101, 24), (101, 34), (101, 44)],
    ]
    for row, sources in zip(table[1:], keys, strict=True):
        quotes = re.findall("“([^”]+)”", row[1])
        for quote, (lesson, n) in zip(quotes, sources, strict=True):
            assert f"第 {lesson} 课" in row[0] and str(n) in row[0]
            path = ROOT / f"references/chan_theory/{lesson:03}.md"
            line = path.read_text().splitlines()[n - 1]
            stripped = re.sub(r"<[^>]+>|\*|\s", "", line)
            assert quote in stripped, (quote, path, n)
    return sum(map(len, keys))


def check_tables(md):
    tables = []
    for block in re.findall(r"(?m)(?:^\|[^\n]+\|\n)+", md):
        head, _, *body = block.splitlines()
        table = [[c.strip() for c in r[1:-1].split("|")] for r in (head, *body)]
        assert len(set(map(len, table))) == 1
        tables.append(table)
    directions, states, example, facts, grid, timeline, quotes, intervals = tables
    for table, expected in [
        (directions, ["三买", "三卖"]),
        (states, ["是", "否", "待定", "缺项"]),
        (facts, list("TEOVCKWF")),
    ]:
        assert [r[0] for r in table[1:]] == expected
    (case,) = (r for r in rows("cases.csv", D) if r["id"] == "H74a")
    x = json.loads(case["x"])
    assert list(map(int, example[0][1:])) == list(range(66, 75))
    assert list(map(int, example[1][1:])) == [x[0][0], *(t[1] for t in x)]
    assert (
        json.loads(next(r for r in rows("cases.csv", D) if r["id"] == "H74c")["x"])
        == x[3:]
    )
    issues = check_grid(grid)
    check_time(timeline)
    n = check_quotes(quotes)
    for j, ((a, b, low, high), label, ends, span) in enumerate(
        zip(
            obj("bounds")["illustration"]["path"],
            *(r[1:] for r in intervals),
            strict=True,
        )
    ):
        assert (label, ends, span) == (f"X[{j}]", f"{a}→{b}", f"[{low},{high}]")
    assert not issues, issues
    print(
        f"Checked 8 table layouts, 9 example prices, 35 counts, 6 UTC records, {n} quotations, 6 intervals."
    )


if __name__ == "__main__":
    assert __debug__
    ap = argparse.ArgumentParser()
    ap.add_argument("--memo", type=Path, default=D / "writing" / MEMO)
    check_tables(ap.parse_args().memo.read_text())
