"""L38:24 and L42:112 hand construction; hold the six members fixed."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from paths import ROOT, observe, rows, segments

p = [0, 8, 4, 8, 4, 8, 2, 3]
x = rows(p)


def core(r):
    return [max(t[2] for t in r), min(t[3] for t in r)]


r = {
    "prices": p,
    "triple_cores": [core(x[:3]), core(x[3:6])],
    "six": observe(segments(x[:6])),
    "seven": observe(segments(x)),
}
assert r["triple_cores"] == [[4, 8], [4, 8]]
assert len(r["seven"]) == 1 and r["seven"][0]["e"] == 5 and r["seven"][0]["q"] == 6
print(r)
(ROOT / "trials/six.json").write_text(json.dumps(r, indent=2) + "\n")
