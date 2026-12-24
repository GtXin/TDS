"""Hand-drawn paths for the trial. Zero-based closed center index ranges."""

import csv
import json
from pathlib import Path

from paths import example, observe, rows, segments

# Plan before seeing proposals. Input is a fixed block. 'out' means no single type.
cases = [
    ("empty", [0, 4, 1], 0, -1, "out", "D1 已查完的空列"),
    ("one", example[:5], 0, 0, "panzheng", "L17:769"),
    ("rise", example[:8], 0, 1, "up", "L17:771 L20:72"),
    ("fall", example, 1, 2, "down", "L17:771 L20:72"),
    ("turn", example, 0, 2, "out", "L17:771"),
    ("touch", [0, 4, 2, 10, 7, 9, 4, 8, 1, 3], 0, 1, "out", "L20:72 D2"),
    ("overlap", [0, 4, 2, 10, 7, 9, 3, 8, 1, 3], 0, 1, "out", "L20:72"),
    ("mirror", [-v for v in example], 0, 2, "out", "L17:771"),
    ("up3", [0, 4, 2, 10, 7, 9, 8, 16, 13, 15, 6, 8], 0, 2, "up", "L20:72"),
    ("point", [0, 4, -1, 0, -2, -1], 0, 0, "panzheng", "D1 单枢"),
    ("open", example[:7], 0, 1, "?", "D1 末枢开放"),
    ("extended", example[:7] + [8, 2, 3], 0, 1, "out", "D1 后继改变"),
]
if __name__ == "__main__":
    with Path(__file__).with_name("cases.csv").open("w") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(["id", "prices", "first", "last", "expected", "source", "centers"])
        for name, p, i, j, ans, ref in cases:
            zs = observe(segments(rows(p)))
            print(name, [(z["s"], z["e"], z["outer"]) for z in zs])
            w.writerow([name, json.dumps(p), i, j, ans, ref, json.dumps(zs)])
