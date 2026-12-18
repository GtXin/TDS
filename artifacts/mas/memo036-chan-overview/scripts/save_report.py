"""Save a reviewer's returned report: save_report.py TRANSCRIPT START_MARKER OUT."""
import json
import pathlib
import sys

src, marker, out = sys.argv[1:4]
best = ""


def walk(o):
    global best
    if isinstance(o, str):
        i = o.find(marker)
        if i >= 0 and len(o) - i > len(best):
            best = o[i:]
    elif isinstance(o, dict):
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)


for line in open(src, encoding="utf-8"):
    if marker in line or marker.encode("ascii", "backslashreplace").decode() in line:
        walk(json.loads(line))
pathlib.Path(out).write_text(best + "\n", encoding="utf-8")
print(len(best), "characters;", best[:60].replace("\n", " "))
