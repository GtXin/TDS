"""Render the working copy with the memo's relative image paths, no canonical edits."""

import subprocess
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

import pymupdf

w = Path(__file__).resolve().parent
d = w.parent
subprocess.run([sys.executable, str(w / "assemble.py")], check=True)
s = (w / "draft.md").read_text()
tmp = s.replace(
    "](memoWX_049_Chan_zoushi/", "](../../../../docs/memo/memoWX_049_Chan_zoushi/"
)
pdf = d / "build/check.pdf"
# This adjusted path is only needed for the local compile. Keep the reviewed
# source in draft.md, resolved relative to docs/memo/ for final delivery.
with NamedTemporaryFile(mode="w", dir=w, suffix=".md", encoding="utf-8") as temp:
    temp.write(tmp)
    temp.flush()
    subprocess.run(
        [sys.executable, str(d / "build_pdf.py"), temp.name, str(pdf)],
        check=True,
    )
with pymupdf.open(pdf) as doc:
    for p in doc:
        t = p.get_text().splitlines()[2:-1]
        print(
            p.number + 1,
            len(t),
            str(t[:1])[:42],
            str(t[-1:])[-42:],
            len(p.get_images()),
        )
