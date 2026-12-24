"""Reclassify disputed voices without losing the keeper's original labels."""

import csv
from pathlib import Path

D = Path(__file__).resolve().parent
question = {f"L19:205-{i}" for i in range(2, 7)}
question.update(["L42:70-5", "L42:154-2"])
with (D / "sentences.csv").open() as f, (D / "open.csv").open("w") as out:
    r = csv.DictReader(f)
    w = csv.DictWriter(out, fieldnames=r.fieldnames, lineterminator="\n")
    w.writeheader()
    for row in r:
        if row["id"] in question:
            row["voice"] = "question"
        w.writerow(row)
