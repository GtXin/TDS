"""Run distinct rule and test implementations on one shared WX022 observation stream."""

import itertools
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import from_rule
import from_test

from fixture import cases
from paths import ROOT, observe, random_paths, real, rows, segments


def records(path):
    zs = observe(segments(path))
    for z in zs:
        z["rows"] = path[z["s"] : z["q"]]
    return zs


def run(zs):
    return tuple(
        getattr(f, "classify_" + name)(zs)
        for name in ["A", "B"]
        for f in (from_rule, from_test)
    )


def check(path, tally, issues):
    previous = {}
    tally["paths"] += 1
    for n in range(1, len(path) + 1):
        tally["prefixes"] += 1
        zs = records(path[:n])
        for i, j in itertools.combinations(range(len(zs) + 1), 2):
            block = zs[i:j]
            key = (block[0]["s"], block[-1]["s"])
            result = run(block)
            tally["blocks"] += 1
            if block[-1]["e"] is not None:
                tally["closed"] += 1
            if result[0] != result[2]:
                tally["A_B_diff"] += 1
            for k, c in enumerate("AB"):
                rule, test = result[2 * k : 2 * k + 2]
                assert rule in {"up", "down", "panzheng", "out", "?"}
                tally[c + "_" + rule] += 1
                if rule != test:
                    tally[c + "_mismatch"] += 1
                    issues.setdefault(c + "_mismatch", [path[:n], key, result])
                if key in previous:
                    for offset, part in enumerate(["rule", "test"]):
                        old = previous[key][2 * k + offset]
                        new = result[2 * k + offset]
                        if old != "?" and old != new:
                            tally[c + "_" + part + "_retracted"] += 1
                            issues.setdefault(
                                c + "_" + part + "_retracted",
                                [path[:n], key, previous[key], result],
                            )
                        if old == "?" and new != "?":
                            tally[c + "_" + part + "_to_" + new] += 1
            previous[key] = result


if __name__ == "__main__":
    output = {"cases": {}, "issues": {}}
    for name, p, i, j, ans, ref in cases:
        zs = records(rows(p))[i : j + 1]
        output["cases"][name] = [ans, *run(zs)]
    for k, path in real.items():
        output[k] = Counter()
        check(path, output[k], output["issues"])
    output["random"] = Counter()
    for path in random_paths():
        check(path, output["random"], output["issues"])
    (ROOT / "trials/data.json").write_text(
        json.dumps(output, ensure_ascii=False, indent=2) + "\n"
    )
    print(output["cases"], output["issues"], output["random"])
