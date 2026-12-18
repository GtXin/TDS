"""Check every 「quote」 in a notes file against its cited source line.

Usage: python3 -I check_quotes.py NOTES.md [NOTES.md ...]
A quote is checked against every citation that follows it before the next
quote on the same line; it passes if one cited line contains it. Also checks
that each cited line exists, is not empty, and is in the stated part
(L = lesson body, R = reply section) by looking it up in corpus/. For lessons
84-108 the corpus has no split, so the last lesson line is read from the "End"
column of the lesson table in notes/part3_084-108.md.
"""
import re
import sys
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
SRC = RUN.parents[2] / "references" / "chan_theory"
CITE = re.compile(r"\[([LR])(\d+):(\d+)")


def clean(s):
    s = re.sub(r"<[^>]*>", "", s).replace("*", "")
    return re.sub(r"\s+", "", s)


def lines(n, cache={}):
    if n not in cache:
        cache[n] = (SRC / f"{n:03d}.md").read_text(encoding="utf-8").split("\n")
    return cache[n]


def lesson_ends():
    t = (RUN / "notes" / "part3_084-108.md").read_text(encoding="utf-8")
    return {int(a): int(b) for a, b in re.findall(r"^\| (\d+) \|.*\| (\d+) \|$", t, re.M)}


def part(kind, n, cache={}):
    if n >= 84:
        if "ends" not in cache:
            cache["ends"] = lesson_ends()
        end = cache["ends"][n]
        return range(1, end + 1) if kind == "L" else range(end + 1, len(lines(n)) + 1)
    if (kind, n) not in cache:
        p = RUN / "corpus" / ("body" if kind == "L" else "replies") / f"{n:03d}.txt"
        cache[kind, n] = {int(m) for m in re.findall(r"^(\d+)\t", p.read_text(encoding="utf-8"), re.M)} if p.exists() else set()
    return cache[kind, n]


bad = quotes = 0
cites = set()
# Reader question and answer that the corpus split left in the body file.
EXCEPT = {("R", 81, 171)}
for name in sys.argv[1:]:
    for i, row in enumerate(Path(name).read_text(encoding="utf-8").split("\n"), 1):
        for k, n, l in CITE.findall(row):
            cites.add((k, int(n), int(l)))
        bits = re.split(r"「([^」]*)」", row)
        for j in range(1, len(bits), 2):
            found = []
            for t in range(j + 1, len(bits), 2):
                found = CITE.findall(bits[t])
                if found:
                    break
            quotes += 1
            if not found:
                found = CITE.findall(row)
            pieces = [clean(p) for p in bits[j].split("……") if p]
            if not any(all(p in clean(lines(int(n))[int(l) - 1]) for p in pieces) for _, n, l in found):
                bad += 1
                print(f"QUOTE {Path(name).name}:{i} {bits[j][:60]} -> {found}")
for k, n, l in sorted(cites):
    src = lines(n)
    if l > len(src) or not clean(src[l - 1]):
        bad += 1
        print(f"EMPTY [{k}{n}:{l}]")
    elif l not in part(k, n) and (k, n, l) not in EXCEPT:
        bad += 1
        print(f"PART  [{k}{n}:{l}] not in corpus part")
print(f"{quotes} quotes, {len(cites)} distinct cited lines, {bad} problems")
