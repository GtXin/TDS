"""Auxiliary WX022 boundary test. Compare each cut against all later horizons."""

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from paths import ROOT, observe, random_paths, real, rows, segments


def signature(zs, r):
    return tuple(
        (z["s"], z["e"], *z["outer"])
        if z["e"] is not None and z["e"] < r
        else (z["s"], "cross")
        for z in zs
        if z["s"] < r
    )


def audit(path, tally):
    xs = segments(path)
    history = [observe(xs[:k]) for k in range(len(xs) + 1)]
    tally["paths"] += 1
    for r in range(1, len(xs) - 1):
        want = signature(history[r + 2], r)
        tally["cuts"] += 1
        tally["changed_after_one"] += signature(history[r + 1], r) != want
        tally["changes_admissibility_after_one"] += (
            "cross" in [x[1] for x in signature(history[r + 1], r)]
        ) != ("cross" in [x[1] for x in want])
        for later in history[r + 3 :]:
            tally["later_comparisons"] += 1
            if signature(later, r) != want:
                raise AssertionError((path, r, want, later))


if __name__ == "__main__":
    result = {}
    for end in (9, 11):
        p = [0, 4, 2, 10, 7, 12, end]
        z = observe(segments(rows(p)))
        result[str(end)] = {"prices": p, "centers": z, "cut4": signature(z, 4)}
    assert result["9"]["cut4"] == ((0, 2, 0, 4), (3, "cross"))
    assert result["11"]["cut4"] == ((0, 2, 0, 4),)
    for k, path in real.items():
        result[k] = Counter()
        audit(path, result[k])
    result["random"] = Counter()
    for path in random_paths():
        audit(path, result["random"])
    print(result)
    (ROOT / "trials/bound.json").write_text(json.dumps(result, indent=2) + "\n")
