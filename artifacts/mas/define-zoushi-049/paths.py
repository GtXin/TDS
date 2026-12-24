"""PYTHONPATH=src .venv/bin/python -B artifacts/mas/define-zoushi-049/paths.py"""

import hashlib
import itertools
import json
import random
from datetime import UTC, datetime, timedelta
from pathlib import Path

from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
from chanlab.algo._zoushi_scan import Members, scan_zoushi

ROOT = Path(__file__).resolve().parent
source = ROOT.parent / "define-zhongshu-043/inputs/real.json"
assert (
    hashlib.sha256(source.read_bytes()).hexdigest()
    == "4302d14bb7d84fceb30f86b6e847adfaa053617fc1efe6c661fa66794aae1832"
)
real = json.loads(source.read_text())
example = [0, 4, 2, 10, 7, 9, 1, 4, 2, 10, 7]


def rows(p):
    return [[a, b, min(a, b), max(a, b)] for a, b in itertools.pairwise(p)]


def segments(path):
    def t(i):
        return datetime(2000, 1, 1, tzinfo=UTC) + timedelta(minutes=i)

    return [
        Segment(
            i,
            "fixed",
            i,
            i + 1,
            i,
            i + 1,
            t(i),
            t(i + 1),
            a,
            b,
            l,
            h,
            1 if b > a else -1,
            t(i + 1),
        )
        for i, (a, b, l, h) in enumerate(path)
    ]


def observe(xs):
    zs = scan_zhongshus(xs).centers
    result = scan_zoushi(xs, zs)
    return [
        {
            "s": z.start,
            "e": z.terminal,
            "q": z.confirmation,
            "core": [z.low, z.high],
            "outer": [o.low, o.high],
        }
        for z, o in zip(zs, result.outers)
    ]


def random_paths():
    rng = random.Random(49041)
    for i in range(10000):
        p = [0]
        direction = rng.choice([-1, 1])
        for j in range(rng.randint(3, 38)):
            p.append(p[-1] + direction * rng.randint(1, 7))
            direction = -direction
        yield rows(p)


if __name__ == "__main__":
    paths = {}
    for key, path in dict(example=rows(example), **real).items():
        xs = segments(path)
        zs = scan_zhongshus(xs).centers
        paths[key] = {"centers": observe(xs), "relations": {}, "groups": []}
        for m in Members:
            out = scan_zoushi(xs, zs, m)
            paths[key]["relations"][m.value] = [r.kind for r in out.relations]
        paths[key]["groups"] = [
            [g.kind, g.centers, g.completed] for g in scan_zoushi(xs, zs).zoushi
        ]
        print(key, paths[key]["relations"]["before_terminal"], paths[key]["groups"])
    paths["example_history"] = [
        observe(segments(rows(example[:i]))) for i in range(2, 12)
    ]
    (ROOT / "trials/baseline.json").write_text(json.dumps(paths, indent=2) + "\n")
