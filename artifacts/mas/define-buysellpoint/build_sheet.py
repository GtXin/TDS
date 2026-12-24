"""Set the keeper's Markdown record on one A4 page. Run with the tech-writing interpreter."""

import json
import re
from pathlib import Path

import pymupdf
import pypandoc
import typst
from build_pdf import HEAD, ROOT, fit
from check_pdf import TARGET, compact, rows_to_check

D = Path(__file__).resolve().parent
B = D / "build"


def main():
    src = (D / "sheet.md").read_text()
    doc = json.loads(
        pypandoc.convert_text(src, "json", format="commonmark_x-implicit_figures")
    )
    tables = [b for b in doc["blocks"] if b["t"] == "Table"]
    assert len(tables) == 2
    for table, weights in zip(tables, [[1.1, 3.5], [1, 6]], strict=True):
        fit(table, weights)
    raw = pypandoc.convert_text(
        json.dumps(doc), "typst", format="json", extra_args=["--wrap=none"]
    )
    pre = HEAD.replace("买卖点的位置与依据", "买卖点　十课试跑单").replace(
        "缠论结构研究 #h", "TDS   WX050   试跑记录　未签署 #h"
    )
    pre = (
        pre.replace("9.5pt", "11.5pt")
        .replace("10.5pt", "11.6pt")
        .replace("4.35pt", "8.25pt")
        .replace("0.86em", "1.25em")
        .replace("0.635em", "0.73em")
    )
    raw = raw.replace("align: (auto,auto,)", "align: (center,left,)")
    source = B / "sheet.typ"
    source.write_text(pre + "\n" + raw)
    pdf, warnings = typst.compile_with_warnings(str(source), root=str(ROOT))
    assert not warnings, warnings
    with pymupdf.open(stream=pdf, filetype="pdf") as t:
        assert len(t) == 1, len(t)
        page = t[0]
        page.get_pixmap(matrix=pymupdf.Matrix(1.57, 1.57)).save(B / "sheet.png")
        targets = {v[1] for v in re.findall(TARGET, src)}
        assert targets == {r.get("uri", r.get("file")) for r in page.get_links()}
        for f in targets:
            assert (D / f).resolve().is_file(), f
        visible = compact(page.get_text())
        missing = [s for s in rows_to_check(src) if s not in visible]
        assert not missing, missing
        print(
            "one page",
            len(targets),
            "distinct local destinations",
            len(visible),
            "normalized characters",
        )
    (D / "sheet.pdf").write_bytes(pdf)


if __name__ == "__main__":
    assert __debug__
    main()
