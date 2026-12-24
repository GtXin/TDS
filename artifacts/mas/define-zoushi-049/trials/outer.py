"""Controlled variations; fixed WX022 closed center identities."""

import itertools
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from paths import ROOT, example, observe, random_paths, real, rows, segments


def summarize(path):
    zs = [z for z in observe(segments(path)) if z["e"] is not None]

    def span(xs):
        return (min(x[2] for x in xs), max(x[3] for x in xs))

    def rel(pair):
        (a, b), (c, d) = pair
        return "U" if b < c else "D" if d < a else "X"

    choices = {
        "default": [z["outer"] for z in zs],
        "core": [z["core"] for z in zs],
        "all_members": [span(path[z["s"] : z["e"] + 1]) for z in zs],
        "same_direction_inclusive": [span(path[z["s"] : z["e"] + 1 : 2]) for z in zs],
    }
    seq = {k: "".join(map(rel, itertools.pairwise(v))) for k, v in choices.items()}
    c = Counter(pairs=len(seq["default"]))
    for k, v in seq.items():
        c[k + "_directions"] = sum(r != "X" for r in v)
        c[k + "_changed"] = sum(r != t for r, t in zip(seq["default"], v))
    return c, seq, choices


if __name__ == "__main__":
    outs = {}
    for key, path in dict(example=rows(example), **real).items():
        count, seq, ranges = summarize(path)
        outs[key] = {"count": count, "relations": seq, "ranges": ranges}
        print(key, seq)
    rand = Counter()
    for p in random_paths():
        rand.update(summarize(p)[0])
    print(rand)
    outs["random"] = rand
    (ROOT / "trials/outer.json").write_text(json.dumps(outs, indent=2) + "\n")
