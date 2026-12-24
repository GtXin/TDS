"""Audit only WX049 deliverables, without modifying the working tree."""

import csv
import hashlib
import json
import re
from pathlib import Path

import pymupdf

D = Path(__file__).resolve().parents[1]
root = D.parents[2]
m = root / "docs/memo"
stem = "memoWX_049_Chan_zoushi"
current = m / (stem + ".md")
print("Markdown SHA256", hashlib.sha256(current.read_bytes()).hexdigest())
for p in (
    current,
    D / "README.md",
    D / "sheet.md",
    D / "writing/run-log.md",
    D / "writing/qa/figures.md",
):
    text = p.read_text()
    assert not re.search(r" +$", text, re.MULTILINE), p
    for link in re.findall(r"\]\(([^)]+)\)", text):
        assert (p.parent / link).exists(), (p, link)
for n in ("left", "right"):

    def entries(name):
        with (D / "trials/review" / name).open() as f:
            return [(r["id"], r["candidate"]) for r in csv.DictReader(f)]

    assert entries("reread.csv") == entries(n + "-again.csv")
assert len(entries("after-joined.csv")) == 1544 * 2
seal = json.loads((D / "trials/seal/review/genuine-summary.json").read_text())
assert seal["authors"] == 81 and seal["disagree"] == seal["actions"] == 0
for v in ("a2", "b2", "p2"):
    report = (D / "writing" / (v + ".md")).read_text()
    assert "satisfied" in report and "not satisfied" not in report.splitlines()[-1]
with (
    pymupdf.open(current.with_suffix(".pdf")) as doc,
    pymupdf.open(D / "writing/round2/check.pdf") as old,
):
    assert len(doc) == len(old)
    diff = []
    for i, p in enumerate(doc):
        a = p.get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6))
        b = old[i].get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6))
        if a.samples != b.samples:
            diff.append(i + 1)
    print("Raster changes from reviewed copy", diff)
print("References, reviewer coverage and signoff reports consistent")
