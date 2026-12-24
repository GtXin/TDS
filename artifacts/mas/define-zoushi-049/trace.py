import csv
from pathlib import Path

r = Path(__file__).resolve().parent
index = {
    "L17:51": "one point",
    "L17:53": "rise fall up3 turn mirror",
    "L17:769": "one point",
    "L17:771": "rise fall up3 turn mirror",
    "L20:36": "touch overlap",
    "L20:38": "touch overlap",
    "L20:72": "rise fall touch overlap",
    "L18:42": "rise up3",
    "L18:64": "open rise extended",
    "L38:24": "six",
    "L42:112": "six",
    "L19:515": "weak/strong 5–8",
    "L38:28": "turn partitions",
    "L38:30": "turn partitions",
    "L17:59": "empty",
    "L17:373": "8,18,12,24",
    "L45:24": "one",
    "L45:26": "one",
}
with (r / "case-trace.csv").open("w") as out:
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["id", "role", "sense", "related_path", "status", "source_context"])
    for c in csv.DictReader((r / "cards.csv").open()):
        if c["role"] not in ("definition", "example"):
            continue
        path = index.get(c["id"].split("-")[0], "")
        w.writerow(
            [
                c["id"],
                c["role"],
                c["sense"],
                path,
                "line-level analogue" if path else "context only",
                c["text"],
            ]
        )
