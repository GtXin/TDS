"""Two records with identical endpoints, cores and default outers; different Z envelopes."""

from compare import ROOT, json, records, rows, run

report = {}
for idx in [4, 5]:
    p = rows([4, 0, 3, 1, 10, 7, 9, 8, 16, 13])
    p[idx][2] = 4
    zs = records(p)
    assert run(zs) == ("out", "out", *(["out"] * 2 if idx == 4 else ["up"] * 2))
    report[idx] = {"zs": zs, "answer": run(zs)}


def key(r):
    return [{k: v for k, v in z.items() if k != "rows"} for z in r["zs"]]


assert key(report[4]) == key(report[5])
print(key(report[4]))
(ROOT / "trials/interior.json").write_text(json.dumps(report, indent=2) + "\n")
