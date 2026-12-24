"""TDS WX051 renderer, adapted from define-zoushi-049/build_pdf.py.

Use the tech-writing environment. Read staged Markdown and matching sibling assets
by default, or give the published Markdown path. Each build has a fresh directory.
"""

import argparse
import os
import re
import shutil
import subprocess
from pathlib import Path

import pymupdf
import pypandoc
import typst

RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[2]
MEMO = "memoWX_051_Bellbound"
DEFAULT = RUN / "stage" / (MEMO + ".md")
BUNDLED = (
    Path.home()
    / ".cache/codex-runtimes/codex-primary-runtime/dependencies/native/poppler/bin"
)
PREAMBLE = r"""
#set document(title: __TITLE__, author: "TDS", date: datetime(year: 2026, month: 12, day: 24), keywords: ("WX051", "Bellbound", "AAPL"))
#let ink = rgb("#183441")
#let teal = rgb("#155864")
#let muted = rgb("#456873")
#let sans = ("Helvetica Neue", "Arial", "Liberation Sans")
#set page(paper: "a4", margin: (x: 19mm, top: 18mm, bottom: 18mm),
  header-ascent: 4mm, footer-descent: 5mm,
  header: [
    #set text(font: sans, size: 8.4pt, fill: muted, weight: "medium")
    WX 051 #h(.5em) / #h(.5em) BELLBOUND #h(1fr) TDS #h(.6em) · #h(.6em) 24 DEC 2026
    #v(2pt)
    #line(length: 100%, stroke: 0.55pt + rgb("#9ebcbf"))
  ],
  footer: context [
    #set text(font: sans, size: 8.5pt, fill: muted)
    #align(right)[#counter(page).display("1") #h(2pt) / #h(2pt) #counter(page).final().first()]
  ])
#set text(font: ("Times New Roman", "Liberation Serif"), size: __BODY__pt, fill: ink, lang: "en")
#set par(justify: false, leading: .51em, spacing: .82em)
#set heading(numbering: none)
#show heading: set text(font: sans, fill: teal)
#show heading: set block(above: 11pt, below: 6pt, sticky: true)
#show heading.where(level: 1): set text(size: 23pt, weight: "bold")
#show heading.where(level: 2): set text(size: 15pt, weight: "bold")
#show heading.where(level: 3): set text(size: 12.3pt, weight: "bold")
#show heading.where(level: 3): set block(above: 8pt, below: 4.5pt)
#show link: set text(fill: rgb("#165e88"))
#show link: underline.with(offset: 1.5pt, stroke: 0.38pt + rgb("#7fa9bc"))
#show raw: set text(font: ("Menlo", "Liberation Mono"), size: 9.8pt)
"""
REFS = r"""
#show heading.where(level: 2): set text(size: 12.3pt)
#set text(size: 10.8pt)
#set par(leading: .48em)
#set enum(spacing: .70em, numbering: n => [#text(fill:muted)[#n.]])
"""


def compile_pdf(md, folder, size):
    title = md.read_text().splitlines()[0].removeprefix("# ")
    text = md.read_text()

    def width(match):
        name = match.group(2)
        path = md.parent / name
        assert path.is_file() and path.resolve().is_relative_to(ROOT)
        w = "25%" if "logo" in name else "100%"
        return f"![{match.group(1)}](/{path.resolve().relative_to(ROOT).as_posix()}){{width={w}}}"

    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", width, text)
    body = pypandoc.convert_text(
        text,
        "typst",
        format="commonmark_x-implicit_figures-tex_math_dollars",
        extra_args=["--wrap=none"],
    )
    # CommonMark is also used for amounts in USD. Leave dollar signs as text.
    body = body.replace(
        "=== 001-b ",
        "#pagebreak(weak: true)\n#set par(leading: .58em, spacing: .96em)\n#show heading: set block(above: 15pt, below: 8pt)\n=== 001-b ",
    )
    body = body.replace("== References", REFS + "\n== References")
    body = re.sub(
        r"\s+(?=\\\[\d+\\\])", lambda m: "~" if m.group() == " " else m.group(), body
    )
    typ = folder / "memo.typ"
    head = PREAMBLE.replace("__TITLE__", f'"{title}"').replace("__BODY__", str(size))
    typ.write_text(head + body)
    pdf = folder / (MEMO + ".pdf")
    typst.compile(str(typ), output=str(pdf), root=str(ROOT))
    with pymupdf.open(pdf) as doc:
        print(len(doc), "pages")
        for i, page in enumerate(doc, 1):
            links = [a.get("uri", a.get("file")) for a in page.get_links()]
            boxes = [b[:4] for b in page.get_text("blocks") if b[1] > 45 and b[1] < 787]
            print(
                i,
                "body bottom",
                round(max(b[3] for b in boxes), 1),
                "figures",
                len(page.get_images()),
                links,
            )
            page.get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6)).save(
                folder / f"mupdf-{i}.png"
            )
        (folder / "extracted.txt").write_text("\n".join(p.get_text() for p in doc))
    utility = shutil.which(
        "pdftoppm", path=os.pathsep.join([os.environ["PATH"], str(BUNDLED)])
    )
    if utility:
        subprocess.run(
            [utility, "-png", "-r", "130", str(pdf), str(folder / "page")], check=True
        )
        print("Poppler", utility)
    return pdf


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="New build directory name, e.g. r01")
    parser.add_argument("--source", type=Path, default=DEFAULT)
    parser.add_argument("--size", type=float, default=11.7)
    args = parser.parse_args()
    out = RUN / "build" / args.version
    out.mkdir()
    print(compile_pdf(args.source.resolve(), out, args.size))
