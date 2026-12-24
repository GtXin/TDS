"""Compare upstream WX043 proposal B with WX022 on the very same input."""

import json
import runpy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from paths import ROOT, example, observe, real, rows, segments

data = ROOT.parent / "define-zhongshu-043/trials/data"
a, b = [runpy.run_path(str(data / f))["scan"] for f in ["from_rule.py", "from_test.py"]]
output = {}
for k, p in dict(example=rows(example), **real).items():
    for n in range(1, len(p) + 1):
        answer = a(p[:n], "B")
        assert answer == b(p[:n], "B")
    upstream = observe(segments(p))
    output[k] = {
        "043B": answer,
        "022_starts": [z["s"] for z in upstream],
        "043B_starts": [z["s"] for z in answer],
    }
    print(k, output[k]["022_starts"], output[k]["043B_starts"])
print(output["example"]["043B"])
(ROOT / "trials/ground043.json").write_text(json.dumps(output, indent=2) + "\n")
