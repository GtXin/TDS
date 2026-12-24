"""Reader examples (supplementary) and recall questions. No candidate-specific fixtures."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from paths import ROOT, observe, rows, segments

P = [0, 6, 2, 5, 3, 9, 7, 8, 7.5, 12, 10]
Q = [0, 10, 5, 16, 13, 18, 11]
tests = {
    "oneA": [8, 18, 12, 24],
    "oneB": P,
    "oneC": [20 - x for x in P],
    "oneD": P[:6] + [6] + P[7:],
    "oneE": P[:6] + [5.5] + P[7:],
    "oneF": P[:6] + [5] + P[7:],
    "oneG": P[:6],
    "oneH": [3, 7, 2, 3, 1, 2],
    "oneI": [3, 7, 1, 2],
    "oneL": [8, 18, 12, 24, 20],
    "two1": Q[:3],
    "two2": Q[:5],
    "two3": [24, 14, 19, 8, 11, 6, 13, 12],
    "two4": Q + [17, 10, 17, 14, 20, 19],
    "two5": Q,
    "two5a": Q + [12],
}
if __name__ == "__main__":
    report = {}
    for k, p in tests.items():
        z = observe(segments(rows(p)))
        print(k, [(a["s"], a["e"], a["outer"]) for a in z])
        report[k] = {"prices": p, "centers": z}
    (ROOT / "trials/extra.json").write_text(json.dumps(report, indent=2) + "\n")
