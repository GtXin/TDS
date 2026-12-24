"""Keeper's script, step 2 of memo 041 for 走势 (movement type): mark voices, seal replies by lot, write the open reading files.

Usage: prepare.py KEEPER_DIR   (the sealed replies go to KEEPER_DIR, outside the run folder)
Scaled run: only lines that contain a term around the center are handed out, with a short neighbour line.
"""
import csv
import pathlib
import random
import re
import sys

RUN = pathlib.Path(__file__).resolve().parent
ROOT = RUN.parents[2]
KEEP = pathlib.Path(sys.argv[1])
KEEP.mkdir(parents=True, exist_ok=True)
TERMS = r"走势类型|盘整|趋势|走势.{0,10}(完成|完美|结束|走完)|(完成|完美|结束|走完).{0,6}走势|走势终完美|上涨\+|下跌\+|\+上涨|\+下跌"
clean = lambda s: re.sub(r"</?[a-zA-Z][^>]*>|\*", "", s).strip()
norm = lambda s: re.sub(r"\W", "", s)

lines = {}
for f in sorted((ROOT / "references/chan_theory").glob("[0-9]*.md")):
    for n, raw in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        t = clean(raw)
        if t and not raw.lstrip().startswith("!["):
            lines[int(f.stem), n] = t


def reply(text):
    """Author's part of a question-and-answer line, or None."""
    parts = re.split(r"\s=+\s", " " + text)
    return parts[-1].strip() if len(parts) > 1 else None


# the lot: lessons with replies on the center, none of whose replies our memos quote
quoted = {17, 18, 19, 20, 21, 29, 33, 35, 36, 38, 39, 40, 42, 43, 45, 51, 52, 63, 80, 84, 99}
for p in (ROOT / "docs/memo").glob("*.md"):
    text = p.read_text(encoding="utf-8")
    refs = re.findall(r"[LR](\d{1,3}):(\d+)", text) + re.findall(r"\b(\d{3})\.md:(\d+)", text)
    quoted |= {int(a) for a, b in refs if reply(lines.get((int(a), int(b)), ""))}
bears = {}
for (a, n), t in lines.items():
    r = reply(t)
    if r and re.search(TERMS, r):
        bears.setdefault(a, []).append((n, r))
lot = sorted(set(bears) - quoted)
random.seed(44)
order = random.sample(lot, len(lot))
sealed, count = [], 0
for a in order:
    if len(sealed) >= 8 and count >= 20:
        break
    sealed.append(a)
    count += len(bears[a])
keys = {norm(r) for a in sealed for _, r in bears[a] if len(norm(r)) >= 12}
with open(KEEP / "sealed.csv", "w", encoding="utf-8-sig", newline="") as h:
    w = csv.writer(h)
    w.writerow(["id", "source", "question", "reply"])
    k = 0
    for a in sorted(sealed):
        for n, r in bears[a]:
            k += 1
            w.writerow([k, f"L{a}:{n}", re.split(r"\s=+\s", " " + lines[a, n])[0].strip()[-400:], r])

# open reading files
out, copies = [], 0
ids = sorted(lines)
for i, key in enumerate(ids):
    a, n = key
    t = lines[key]
    if not re.search(TERMS, t):
        continue
    r = reply(t)
    if a in sealed and r is not None:
        continue
    if any(k in norm(t) for k in keys):
        copies += 1
        continue
    voice = "reply" if r else "reader or stamp" if re.search(r"匿名|新浪网友|\d{4}-\d\d-\d\d \d\d:", t) else "body or reply"
    before = ""
    if len(t) < 60 and i and ids[i - 1][0] == a and not (a in sealed and reply(lines[ids[i - 1]])):
        before = f"   (before: {lines[ids[i - 1]][-160:]})\n"
    out.append((a, f"[L{a}:{n} | {voice}]\n{before}{t}\n"))
total = sum(len(x) for _, x in out)
acc, cutoff = 0, 0
for a, x in out:
    acc += len(x)
    if acc >= total / 2:
        cutoff = a
        break
(RUN / "open").mkdir(exist_ok=True)
for name, test in (("part1.txt", lambda a: a <= cutoff), ("part2.txt", lambda a: a > cutoff)):
    body = "\n".join(x for a, x in out if test(a))
    (RUN / "open" / name).write_text(body, encoding="utf-8")
    print(name, len(body), "characters", body.count("\n[L") + 1, "lines")
print("lessons in the lot:", len(lot), "| sealed:", len(sealed), "| sealed replies:", k, "| copies removed:", copies,
      "| first part ends at lesson", cutoff)
