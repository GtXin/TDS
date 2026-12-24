"""Draw author sentences on the center for an agreement trial. Usage: draw_sample.py SEED OUT.csv [EXCLUDE.csv]"""
import csv
import pathlib
import random
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
TAG = r"</?[a-zA-Z][^>]*>|\*"
READER = r"匿名|\d{4}-\d\d-\d\d \d\d:|新浪网友|请教|请问|楼主|缠姐|缠MM|LZ"  # reader lines, found by markers only

rows = []
for f in sorted((ROOT / "references/chan_theory").glob("[0-9]*.md")):
    for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        text = re.sub(TAG, "", line)
        if not text.strip() or line.lstrip().startswith("!["):
            continue
        author = text.split("==")[-1] if "==" in text else text
        if re.search(READER, author):
            continue
        s = [x.strip() for x in re.split(r"(?<=[。！？!?；])", author) if len(re.sub(r"\W", "", x)) >= 4]
        for k, x in enumerate(s):
            if "中枢" in x and not re.match(r"[（(]?(娇|注)", x):
                rows.append((f"L{int(f.stem)}:{n}", s[k - 1] if k else "", x, s[k + 1] if k + 1 < len(s) else ""))
seen = set()
if len(sys.argv) > 3:
    seen = {r["sentence"] for r in csv.DictReader(open(sys.argv[3], encoding="utf-8-sig"))}
rows = [r for r in dict.fromkeys(rows) if r[2] not in seen]
random.seed(int(sys.argv[1]))
pick = sorted(random.sample(rows, 40), key=lambda r: tuple(map(int, r[0][1:].split(":"))))
with open(sys.argv[2], "w", encoding="utf-8-sig", newline="") as h:
    w = csv.writer(h)
    w.writerow(["id", "source", "before", "sentence", "after"])
    w.writerows([i, *r] for i, r in enumerate(pick, 1))
print(len(rows), "sentences in the lot;", " ".join(r[0] for r in pick))
