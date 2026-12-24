"""Diagnostic of WX023 conditions on fixed closed blocks only. Not a selector."""

import itertools
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from paths import (
    ROOT,
    Members,
    example,
    random_paths,
    real,
    rows,
    scan_zhongshus,
    scan_zoushi,
    segments,
)


def splits(edges, ban=True):
    # (first remaining vertex, previous trend) -> all eligible complete suffixes.
    n = len(edges) + 1

    def walk(i, prev):
        if i == n:
            yield ()
            return
        for j in range(i, n):
            k = "P" if j == i else edges[i]
            if j > i and (k == "X" or edges[j - 1] != k or (ban and prev == k)):
                break
            for tail in walk(j + 1, k):
                yield ((i, j, k),) + tail

    return list(walk(0, None))


def check(path):
    xs = segments(path)
    zs = [z for z in scan_zhongshus(xs).centers if z.closed]
    if not zs:
        return None
    results = {}
    for policy in [Members.BEFORE_TERMINAL, Members.WITH_TERMINAL, Members.CORE]:
        out = scan_zoushi(xs, zs, policy)
        edges = "".join(
            {"up": "U", "down": "D", "overlap": "X"}[r.kind] for r in out.relations
        )
        valid = splits(edges)
        minimum = min(map(len, valid))
        shortest = [p for p in valid if len(p) == minimum]
        greedy = tuple(
            (
                z.centers[0],
                z.centers[-1],
                {"up": "U", "down": "D", "panzheng": "P"}[z.kind],
            )
            for z in out.zoushi
        )
        assert greedy in splits(edges, False)
        assert (
            all((e == "X") for e in edges)
            if policy == Members.WITH_TERMINAL
            and all(a.terminal + 1 == b.start for a, b in itertools.pairwise(zs))
            else True
        )
        results[policy.value] = {
            "n": len(zs),
            "edges": edges,
            "total": len(valid),
            "without_ban": len(splits(edges, False)),
            "minimum": minimum,
            "shortest": shortest,
            "greedy": greedy,
            "passes_ban": greedy in valid,
        }
    return results


if __name__ == "__main__":
    record = {k: check(p) for k, p in dict(example=rows(example), **real).items()}
    print([(k, v["before_terminal"]) for k, v in record.items()])
    counts = Counter()
    for path in random_paths():
        result = check(path)
        if result is None:
            counts["empty"] += 1
            continue
        a = result["before_terminal"]
        counts["nonempty"] += 1
        counts["multiple"] += a["total"] > 1
        counts["multiple_shortest"] += len(a["shortest"]) > 1
        counts["ban_rejects_greedy"] += not a["passes_ban"]
        counts["with_terminal_has_direction"] += any(
            e != "X" for e in result["with_terminal"]["edges"]
        )
    print(counts)
    (ROOT / "trials/partitions.json").write_text(
        json.dumps({"paths": record, "random": counts}, indent=2) + "\n"
    )
