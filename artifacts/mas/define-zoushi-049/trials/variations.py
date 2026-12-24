"""Remove one condition at a time for closed blocks, compare with each version."""

from compare import (
    ROOT,
    Counter,
    itertools,
    json,
    random_paths,
    real,
    records,
    rows,
    run,
)
from extra import tests


def span(rows):
    return min(r[2] for r in rows), max(r[3] for r in rows)


def label(rs, weak=False):
    if len(rs) <= 1:
        return "panzheng" if rs else "out"
    op = (lambda a, b: a <= b) if weak else (lambda a, b: a < b)
    if all(op(a[1], b[0]) for a, b in itertools.pairwise(rs)):
        return "up"
    if all(op(b[1], a[0]) for a, b in itertools.pairwise(rs)):
        return "down"
    return "out"


def sweep(path, total):
    zs = [z for z in records(path) if z["e"] is not None]
    for i, j in itertools.combinations(range(len(zs) + 1), 2):
        block = zs[i:j]
        total["blocks"] += 1
        a, aa, b, bb = run(block)
        choices = {
            "A": [z["outer"] for z in block],
            "B": [span(z["rows"][::2]) for z in block],
        }
        assert label(choices["A"]) == a == aa and label(choices["B"]) == b == bb
        for k, rs in choices.items():
            v = label(rs)
            total[k + "_touch"] += v != label(rs, True)
            total[k + "_single"] += len(rs) == 1
            total[k + "_omit_all_but_first_pair"] += v != label(rs[:2])
            total[k + "_compare_core"] += v != label([z["core"] for z in block])
            total[k + "_include_all"] += v != label([span(z["rows"]) for z in block])
            total[k + "_exclude_last_Z_if_terminal"] += v != label(
                [span(z["rows"][:-1:2]) for z in block]
            )
        total["different"] += a != b


if __name__ == "__main__":
    output = {}
    for k, p in real.items():
        output[k] = Counter()
        sweep(p, output[k])
    output["random"] = Counter()
    for p in random_paths():
        sweep(p, output["random"])
    output["extra"] = {k: run(records(rows(p))) for k, p in tests.items()}
    print(output["random"], output["extra"])
    (ROOT / "trials/variations.json").write_text(json.dumps(output, indent=2) + "\n")
