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
    D / "writing/qa/bridge.md",
    D / "trials/followup/README.md",
    D / "trials/followup/referee.md",
    root / "mas/tasks/20261224-memo049-zoushi.md",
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
for v in ("a2", "b2", "p2", "a3", "b3", "p3"):
    report = (D / "writing" / (v + ".md")).read_text()
    assert (
        "satisfied" in report.splitlines()[-1].lower()
        and "not satisfied" not in report.splitlines()[-1].lower()
    )
with (
    pymupdf.open(current.with_suffix(".pdf")) as doc,
    pymupdf.open(D / "writing/round3/check.pdf") as old,
):
    assert len(doc) == len(old)
    diff = []
    for i, p in enumerate(doc):
        a = p.get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6))
        b = old[i].get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6))
        if a.samples != b.samples:
            diff.append(i + 1)
    print("Raster changes from reviewed copy", diff)
with (
    (D / "case-trace.csv").open() as src,
    (D / "trials/followup/cards.csv").open() as new,
):
    old_cards = list(csv.DictReader(src))
    annotations = list(csv.DictReader(new))
assert len(annotations) == len(old_cards) == 413
assert all(
    all(a[k] == b[k] for k in ("id", "source_context", "role", "sense"))
    for a, b in zip(old_cards, annotations, strict=True)
)
assert [
    sum(x["followup"] == k for x in annotations)
    for k in ["复算", "缺图", "待裁", "语境"]
] == [67, 180, 102, 64]
with (D / "trials/followup/referee.csv").open() as f:
    refs = list(csv.DictReader(f))
assert len(refs) == 74 and len({x["group"] for x in refs}) == 9
assert sum(bool(x["B"]) for x in refs) == 68
assert sum(x["disagree"] == "AB" for x in refs) == 16
print(
    "References, supplemental cases, reviewer coverage and writing reports consistent"
)
