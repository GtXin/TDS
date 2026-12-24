"""Check proposal B's constructed finite closures against the shared upstream scanner."""

from witness import ROOT, Counter, json, random_paths, real, records, rows, run


def extend(xs, zs):
    z = zs[-1]
    prev = zs[-2]["rows"][::2]
    sign = 1 if z["core"][0] > max(r[3] for r in prev) else -1
    t = max(sign * r[3 if sign == 1 else 2] for r in prev)
    d, g = sorted(sign * x for x in z["core"])
    a, p = [sign * v for v in xs[-1][:2]]
    assert d > t
    h = max(p, g) + 2
    for keep in (True, False):
        if p <= t and keep:
            suffix = [(p + d) / 2]
        else:
            l = (t + min(p, d)) / 2 if keep else min(p, t, d) - 2
            suffix = [h, l, h, (h + g) / 2] if a > p else [l, h, l, (l + d) / 2]
        expected = ("up" if sign == 1 else "down") if keep else "out"
        yield xs + rows([xs[-1][1]] + [sign * x for x in suffix]), expected, p <= t


def audit(path, tally):
    for n in range(1, len(path) + 1):
        xs = path[:n]
        zs = records(xs)
        if not zs or zs[-1]["e"] is not None:
            continue
        for i in range(len(zs) - 1):
            if run(zs[i:])[2:] != ("?", "?"):
                continue
            tally["unknown"] += 1
            for future, expected, cross in extend(xs, zs[i:]):
                after = records(future)[i : len(zs)]
                assert [a["s"] for a in after] == [a["s"] for a in zs[i:]]
                assert after[-1]["q"] is not None
                assert run(after)[2:] == (expected, expected), (
                    xs,
                    future,
                    expected,
                    after,
                )
                tally[expected] += 1
                tally["cross" if cross else "above"] += 1


if __name__ == "__main__":
    results = {}
    for k, p in real.items():
        results[k] = Counter()
        audit(p, results[k])
    results["random"] = Counter()
    for p in random_paths():
        audit(p, results["random"])
    print(results)
    (ROOT / "trials/witness_b.json").write_text(json.dumps(results, indent=2) + "\n")
