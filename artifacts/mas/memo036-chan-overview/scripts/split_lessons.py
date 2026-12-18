"""Split each Chan lesson into body and replies, keeping original line numbers.

Originals in references/chan_theory are read only. Output lines are
"<original line number>\t<text>", so citations can point at the source file.
"""
import pathlib
import re
import sys

src = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
(out / "body").mkdir(parents=True, exist_ok=True)
(out / "replies").mkdir(parents=True, exist_ok=True)

START = re.compile(
    r"^\W*(\[匿名\]|\[?匿名\]?\s|缠中说禅\s*20\d\d-|每日解盘|附录|附：.*解盘|新浪网友)"
)
IMG = re.compile(r"^!\[[^\]]*\]\(([^)]*)\)")

rows = []
for path in sorted(src.glob("[0-9][0-9][0-9].md")):
    lines = path.read_text(encoding="utf-8").splitlines()
    heading = next((i for i, l in enumerate(lines) if l.startswith("# ")), 0)
    cut = len(lines)
    for i in range(heading + 1, len(lines)):
        if START.match(lines[i]):
            cut = i
            break
    title = next((l[7:] for l in lines if l.startswith("title: ")), "")
    for name, lo, hi in (("body", heading, cut), ("replies", cut, len(lines))):
        kept = []
        for i in range(lo, hi):
            text = lines[i].strip()
            if not text:
                continue
            m = IMG.match(text)
            if m:
                text = f"[IMG {m.group(1)}]"
            kept.append(f"{i + 1}\t{text}")
        (out / name / f"{path.stem}.txt").write_text("\n".join(kept) + "\n", encoding="utf-8")
        if name == "body":
            body_chars = sum(len(k) for k in kept)
        else:
            reply_chars = sum(len(k) for k in kept)
    rows.append((path.stem, title, cut + 1, body_chars, reply_chars))

with (out / "index.tsv").open("w", encoding="utf-8") as f:
    f.write("lesson\ttitle\tfirst_reply_line\tbody_chars\treply_chars\n")
    for r in rows:
        f.write("\t".join(map(str, r)) + "\n")
print("lessons", len(rows), "body", sum(r[3] for r in rows), "replies", sum(r[4] for r in rows))
