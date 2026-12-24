"""The random inputs are produced independently of the candidates and outputs."""
import hashlib
import json
import random
from pathlib import Path


def random_paths():
    rng = random.Random(430041)
    for i in range(10_000):
        p = 100
        sign = rng.choice((-1, 1))
        path = []
        for j in range(rng.randrange(3, 41)):
            q = p + sign * rng.randint(1, 5)
            lo, hi = sorted((p, q))
            if i % 2:
                lo -= rng.randrange(3)
                hi += rng.randrange(3)
            path.append([p, q, lo, hi])
            p, sign = q, -sign
        yield path


if __name__ == "__main__":
    paths = list(random_paths())
    report = dict(seed=430041, paths=len(paths), prefixes=sum(len(x)+1 for x in paths),
                  endpoints_only_even_indices=5000, allow_interior_extrema_odd_indices=5000,
                  unique=len({str(x) for x in paths}),
                  sha256=hashlib.sha256(json.dumps(paths, separators=(",", ":")).encode()).hexdigest())
    Path(__file__).with_name("paths.json").write_text(json.dumps(report, indent=2)+"\n")
    print(report)
