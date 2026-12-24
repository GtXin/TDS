"""Build the memo 049 PDF, adapted from 044 (copied from the memo 041 builder, itself from memo040) with Pandoc and Typst, TDS folder as root.

Usage: build_pdf.py MEMO.md OUT.pdf
Keeps the Typst source and page previews in ../build/ (../build_cn/ for a *_CN.md memo). Differs from the
tech-writing renderer in three ways: root folder, Chinese fallback font,
and figure + caption kept on one page with fitted table columns.
"""

import json
import math
import pathlib
import re
import subprocess
import sys

import pymupdf
import pypandoc
import typst

RUN = pathlib.Path(__file__).resolve().parent
ROOT = RUN.parents[2]  # TDS folder, so it runs on macOS or Linux
HEAD = """#set text(font: ("Times New Roman", "Liberation Serif", "Songti SC", "PingFang SC", "Noto Serif CJK SC", "WenQuanYi Zen Hei"), size: 11pt, lang: "en")
#set par(justify: false, leading: 0.62em)
#set heading(numbering: none)
#set text(fill: rgb("#19303f"))
#show heading: set text(font: ("Helvetica Neue", "PingFang SC", "Heiti SC"), fill: rgb("#12485a"))
#show table.cell.where(y: 0): set table.cell(fill: rgb("#e4f1f0"))
#show heading: set block(above: 1.3em, below: 0.7em, sticky: true)
#show figure: set figure(supplement: none)
#show figure.where(kind: table): set block(breakable: true)
#show table: set text(size: 9.5pt)
#show table.cell: set align(left)
#show table.cell.where(y: 0): set text(weight: "bold")
#set table(inset: 5pt, stroke: 0.4pt + rgb("#b8c0ca"))
#show link: set text(fill: rgb("#1f5a99"))
#show raw: set text(font: ("DejaVu Sans Mono", "Noto Sans Mono CJK SC", "Songti SC", "PingFang SC", "WenQuanYi Zen Hei Mono"))
"""


def plain(node):
    if isinstance(node, dict):
        if node.get("t") == "Str":
            return node["c"]
        if node.get("t") in ("Space", "SoftBreak"):
            return " "
        if node.get("t") in ("Code", "Math"):
            return node["c"][1]
        return plain(node.get("c", ""))
    if isinstance(node, list):
        return "".join(plain(x) for x in node)
    return ""


def wide(s):
    return sum(2 if ord(ch) > 0x2E80 else 1 for ch in s)


def fit(table):
    """Column widths from the text: longest word as floor, square root of total as weight."""
    c = table["c"]
    rows = [r for r in c[3][1]] + [r for body in c[4] for r in body[3]]
    cells = [[plain(cell[4]) for cell in r[1]] for r in rows]
    n = len(c[2])
    weight = []
    for k in range(n):
        col = [r[k] for r in cells]
        longest = max(wide(w) for s in col for w in (s.split() or [""]))
        mean = sum(wide(s) for s in col) / len(col)
        if max(wide(s) for s in col) <= 10:  # keep short labels on one line
            longest = max(wide(s) for s in col) + 2
        weight.append(
            max(longest + 4, min(max(wide(s) for s in col) + 2, 6 * math.sqrt(mean)))
        )
    for k in range(n):
        c[2][k][1] = {"t": "ColWidth", "c": weight[k] / sum(weight)}


def main(src, out):
    src, out = pathlib.Path(src).resolve(), pathlib.Path(out).resolve()
    cn = True
    WORK = RUN / "build"
    WORK.mkdir(parents=True, exist_ok=True)
    text = src.read_text(encoding="utf-8")
    text = re.sub(
        r'<img src="([^"]+)" width="(\d+)" alt="([^"]*)">',
        r"![\3](\1){width=\2px}",
        text,
    )
    text = re.sub(
        r"\[(\d+), (?=[LRW]\d)", "[\\1,\u00a0", text
    )  # keep a citation on one line
    pandoc = pypandoc.get_pandoc_path()
    ast = subprocess.run(
        [pandoc, "--from=commonmark_x-implicit_figures", "--to=json"],
        input=text,
        text=True,
        capture_output=True,
        check=True,
    ).stdout
    doc = json.loads(ast)

    def walk(node):
        if isinstance(node, dict):
            if node.get("t") == "Image":
                target = (src.parent / node["c"][2][0]).resolve()
                assert target.is_file(), target
                node["c"][2][0] = "/" + target.relative_to(ROOT).as_posix()
                if not node["c"][0][2]:
                    node["c"][0][2] = [
                        ["width", "29%" if "logo" in target.name else "98%"]
                    ]
            if node.get("t") == "Table":
                fit(node)
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    def tighten(node):
        """Chinese needs no space after a bold lead-in that ends in full-width punctuation."""
        if isinstance(node, dict):
            node = node.get("c", [])
        if isinstance(node, list):
            for k in range(len(node) - 2, -1, -1):
                if (
                    isinstance(node[k], dict)
                    and node[k].get("t") == "Strong"
                    and isinstance(node[k + 1], dict)
                    and node[k + 1].get("t") == "Space"
                    and plain(node[k])[-1:] in ("。", "？")
                ):
                    del node[k + 1]
            for v in node:
                tighten(v)

    walk(doc)
    if cn:
        tighten(doc["blocks"])
    blocks, figures, i = [], 0, 0
    raw = lambda s: {"t": "RawBlock", "c": ["typst", s]}
    while i < len(doc["blocks"]):
        b = doc["blocks"][i]
        nxt = doc["blocks"][i + 1] if i + 1 < len(doc["blocks"]) else {}
        if (
            b["t"] == "Para"
            and len(b["c"]) == 1
            and b["c"][0]["t"] == "Image"
            and plain(nxt).startswith("图" if cn else "Figure ")
        ):
            blocks += [
                raw("#block(breakable: false, above: 1.2em, below: 1.4em)["),
                b,
                nxt,
                raw("]"),
            ]
            figures += 1
            i += 2
            continue
        math = nxt.get("t") == "Para" and nxt["c"][0].get("c", [{}])[0] == {
            "t": "DisplayMath"
        }
        if cn and b["t"] == "Para" and math:
            blocks += [raw("#block(breakable: false)["), b, nxt, raw("]")]
            i += 2
            continue
        if b["t"] == "Table" and len(b["c"][4][0][3]) <= 8:
            blocks += [
                raw("#[#show figure.where(kind: table): set block(breakable: false)"),
                b,
                raw("]"),
            ]
            i += 1
            continue
        if b["t"] == "CodeBlock":
            blocks += [raw("#block(breakable: false)["), b, raw("]")]
            i += 1
            continue
        blocks.append(b)
        i += 1
    doc["blocks"] = blocks
    (WORK / "header.typ").write_text(
        HEAD.replace('lang: "en"', 'lang: "zh", region: "cn"').replace(
            "0.62em", "0.8em"
        )
        if cn
        else HEAD,
        encoding="utf-8",
    )
    typ = WORK / "memo.typ"
    subprocess.run(
        [
            pandoc,
            "--from=json",
            "--to=typst",
            "--wrap=none",
            "--standalone",
            "--variable=papersize:a4",
            "--include-before-body=" + str(WORK / "header.typ"),
            "--output=" + str(typ),
        ],
        input=json.dumps(doc),
        text=True,
        check=True,
    )
    t = typ.read_text(encoding="utf-8")
    assert t.count('  paper: "a4",\n') == 1
    t = t.replace(
        "  font: (),\n", '  font: ("Liberation Serif", "WenQuanYi Zen Hei"),\n'
    )  # older Pandoc writes an empty font list
    t = t.replace('  paper: "a4",\n', '  paper: "a4",\n  margin: (x: 22mm, y: 20mm),\n')
    t = t.replace(
        "paper: paper,",
        "paper: paper, "
        + 'header: [#set text(size: 8pt, fill: rgb("#527585"))\nWX 049    /    走势 #h(1fr) TDS    ·    研究提案\n#line(length: 100%, stroke: 0.45pt + rgb("#8dabad"))],',
    )
    t = t.replace(
        "== References",
        "#pagebreak(weak: true)\n== References\n#set par(leading: 0.92em)\n#set enum(spacing: 0.62em)",
    )
    t = t.replace("`后.GG < 前.DD`", "#box[`后.GG < 前.DD`]")
    typ.write_text(t, encoding="utf-8")
    typst.compile(str(typ), output=str(out), root=str(ROOT))
    pages = WORK / "pages"
    pages.mkdir(exist_ok=True)
    for old in pages.glob("page-*.png"):
        old.unlink()
    with pymupdf.open(out) as pdf:
        fonts = sorted({f[3] for p in pdf for f in p.get_fonts()})
        for k, page in enumerate(pdf, 1):
            page.get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6)).save(
                pages / f"page-{k:03}.png"
            )
        print(len(pdf), "pages,", figures, "figures with captions; fonts:", fonts)


main(*sys.argv[1:3])
