"""WX050. Adapted from artifacts/mas/memo044-zoushi/build_pdf.py, the WX041/040 series builder.
Pass the Markdown and output PDF. Pandoc commonmark_x to Typst. One preview per page.
"""

import json
import math
import pathlib
import re
import subprocess
import sys
from hashlib import sha256

import pymupdf
import pypandoc
import typst

RUN = pathlib.Path(__file__).resolve().parent
ROOT = RUN.parents[2]
BASE = RUN / "build"
HEAD = r"""#let ink = rgb("#19344b")
#let accent = rgb("#006c70")
#let rule = rgb("#b8c9ce")
#let cinnamon = rgb("#89471e")
#let han = ("PingFang SC", "Heiti SC")
#let book = ("Times New Roman", "Songti SC", "PingFang SC")
#set document(date: none, title: "买卖点的位置与依据", author: "TDS · WX050")
#set page(paper: "a4", margin: (x: 21mm, top: 20mm, bottom: 20mm),
  header: context if counter(page).get().first() > 1 [
    #set text(size: 8.1pt, font: han, fill: ink, weight: "medium")
    TDS #h(3mm) WX050 #h(3mm) 买卖点 #h(1fr) 十课试跑 #h(3mm) 研究提案
    #v(-.45em)
    #line(length: 100%, stroke: 0.5pt + rule)
  ],
  footer: context [
    #set text(size: 8.4pt, font: han, fill: ink)
    #line(length: 100%, stroke: 0.45pt + rule)
    #v(-.4em)
    缠论结构研究 #h(1fr) #counter(page).display("1 / 1", both: true)
  ])
#set text(font: book, size: 10.5pt, lang: "zh", region: "cn", fill: rgb("#132536"))
#set par(justify: true, leading: 0.635em, spacing: 0.86em)
#set heading(numbering: none)
#show heading: set block(above: 1.15em, below: 0.6em, sticky: true)
#show heading: set par(justify: false)
#show heading: set text(font: han, fill: ink, weight: "semibold")
#show heading.where(level: 1): set text(size: 19.1pt)
#show heading.where(level: 2): set text(size: 15.3pt)
#show heading.where(level: 3): set text(size: 12.25pt, fill: accent)
#show heading.where(level: 4): set text(size: 10.8pt)
#show strong: set text(weight: "bold", fill: ink)
#show link: set text(fill: rgb("#125980"))
#show raw: set text(font: ("Menlo", "PingFang SC"), size: 9.1pt)
#show raw.where(block: true): it => block(fill: rgb("#f2f6f7"), width: 100%, radius: 2pt, inset: 8pt, breakable: false)[#set par(leading: 0.415em, justify: false); #it]
#show figure: set figure(supplement: none)
#show figure.where(kind: table): set block(breakable: true)
#show table: set text(size: 9.5pt)
#show table: set par(justify:false, leading: 0.55em)
#show table.cell.where(y: 0): set text(font: han, weight: "medium", fill: ink)
#set table(inset: (x: 5pt,y: 4.35pt), stroke: (x: none, y: 0.33pt + rule), fill: (_, y) => if y == 0 { rgb("#dfedef") } else if calc.even(y) { rgb("#f5f8f9") })
#set enum(spacing: 0.52em)
#set list(spacing: 0.52em)
#let caption(body) = block(width: 100%, above: 4pt, below: 5pt)[
    #set text(font: han, size: 9pt, fill: ink)
    #set par(justify: false, leading: 0.57em)
    #body
]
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


def fit(table, custom):
    c = table["c"]
    rows = list(c[3][1]) + [r for body in c[4] for r in body[3]]
    vals = [[plain(cell[4]) for cell in r[1]] for r in rows]
    weights = []
    for col in zip(*vals, strict=True):
        mean = sum(map(wide, col)) / len(col)
        high = max(map(wide, col))
        weight = (
            high + 2.7
            if high <= 15
            else max(17, min(high + 2.7, 6.25 * math.sqrt(mean)))
        )
        weights.append(weight)
    if custom:
        assert len(custom) == len(weights), (custom, weights)
        weights = custom
    for k, v in enumerate(weights):
        c[2][k][1] = {"t": "ColWidth", "c": v / sum(weights)}
    return "|".join(vals[0])


def raw(s):
    return {"t": "RawBlock", "c": ["typst", s]}


def build(src, out, scale=1.65):
    src, out = pathlib.Path(src).resolve(), pathlib.Path(out).resolve()
    base = BASE
    base.mkdir(parents=True, exist_ok=True)
    styling = RUN / "writing" / "layout.json"
    layout = json.loads(styling.read_text()) if styling.exists() else {}
    text = src.read_text()
    text = re.sub(
        r'<img src="([^"]+)" width="(\d+)" alt="([^"]*)">',
        r"![\3](\1){width=\2px}",
        text,
    )
    # Source paragraphs stay independently readable in Markdown. Layout controls are external.
    pandoc = pypandoc.get_pandoc_path()

    def invoke(args, body):
        p = subprocess.run(
            [pandoc, *args], input=body, text=True, capture_output=True, check=False
        )
        if p.stderr:
            print(p.stderr, file=sys.stderr)
        p.check_returncode()
        return p.stdout

    doc = json.loads(
        invoke(["--from=commonmark_x-implicit_figures", "--to=json"], text)
    )
    count = 0
    images = []
    tables = {}

    def visit(node):
        nonlocal count
        if isinstance(node, dict):
            if node.get("t") == "Image":
                c = node["c"]
                target = (src.parent / c[2][0]).resolve()
                assert target.is_file(), target
                images.append(target.name)
                c[2][0] = "/" + target.relative_to(ROOT).as_posix()
                width = layout.get("widths", {}).get(target.stem)
                if width or not c[0][2]:
                    c[0][2] = [["width", width or "100%"]]
            if node.get("t") == "Table":
                count += 1
                tables[str(count)] = fit(node, layout.get("tables", {}).get(str(count)))
            for c in node.values():
                visit(c)
        if isinstance(node, list):
            for c in node:
                visit(c)

    visit(doc)
    first, blocks, figs = doc["blocks"], [], 0
    starts = set(layout.get("starts", []))
    matched = set()
    refs = False
    seq = 0
    i = 0
    while i < len(first):
        b = first[i]
        follow = first[i + 1] if i + 1 < len(first) else {}
        name = plain(b)
        for tok in starts:
            if name.startswith(tok):
                assert tok not in matched, (tok, name)
                if blocks:
                    blocks.append(raw("#pagebreak(weak: true)"))
                matched.add(tok)
        if b["t"] == "Header" and name == "References":
            blocks.append(
                raw(
                    "#set text(size: 10.1pt)\n#set par(justify: false, leading: 0.58em, spacing: 0.62em)"
                )
            )
            refs = True
        if b["t"] == "Para" and len(b["c"]) == 1 and b["c"][0]["t"] == "Image":
            if "Eyegorithm_logo_crop" in str(b):
                blocks += [raw("#block(above: 1pt, below: 7pt)["), b, raw("]")]
                i += 1
                continue
            assert plain(follow).startswith("图"), (name[:30], plain(follow)[:30])
            blocks += [
                raw(
                    "#block(breakable: false, above: 4pt, below: 6pt)[\n#align(center)["
                ),
                b,
                raw("]\n#caption["),
                follow,
                raw("]\n]"),
            ]
            figs += 1
            i += 2
            continue
        if b["t"] == "Table":
            seq += 1
            if str(seq) not in layout.get("long", []):
                blocks += [
                    raw(
                        "#block(breakable: false, width: 100%)[\n#show figure.where(kind: table): set block(breakable: false)"
                    ),
                    b,
                    raw("]"),
                ]
                i += 1
                continue
        if b["t"] == "Para" and refs:
            blocks.extend(
                [
                    raw("#block(breakable: false, above: 6pt, below: 6pt)["),
                    b,
                    raw("]\n#v(6pt)"),
                ]
            )
        else:
            blocks.append(b)
        i += 1
    assert matched == starts, starts - matched
    doc["blocks"] = blocks
    (base / "header.typ").write_text(HEAD)
    typ = base / "memo.typ"
    body = invoke(["--from=json", "--to=typst", "--wrap=none"], json.dumps(doc))
    for phrase in layout.get("break_before", []):
        assert body.count(phrase) == 1, phrase
        body = body.replace(phrase, "#linebreak()" + phrase)
    src_typ = HEAD + "\n" + body
    typ.write_text(src_typ)
    payload, warnings = typst.compile_with_warnings(str(typ), root=str(ROOT))
    messages = [str(m) for m in warnings]
    (base / "typst-warnings.txt").write_text("\n".join(messages))
    if messages:
        print("WARN", messages[:4])
    out.write_bytes(payload)
    folder = base / "pages"
    folder.mkdir(exist_ok=True)
    report = {
        "md": src.name,
        "sha256": sha256(src.read_bytes()).hexdigest(),
        "images": images,
        "captions": figs,
        "tables": tables,
        "warnings": messages,
        "pdf": sha256(payload).hexdigest(),
        "pages": [],
    }
    with pymupdf.open(out) as pdf:
        report["fonts"] = sorted({f[3] for page in pdf for f in page.get_fonts()})
        print(len(pdf), "pages", figs, "figures", count, "tables", report["fonts"])
        for no, page in enumerate(pdf, 1):
            png = folder / f"page-{no:03}.png"
            page.get_pixmap(matrix=pymupdf.Matrix(scale, scale)).save(png)
            lines = [s for s in page.get_text().splitlines() if s.strip()]
            middle = [
                b for b in page.get_text("blocks") if 43 < b[1] < page.rect.height - 45
            ]
            entry = {
                "page": no,
                "images": len(page.get_images()),
                "links": len(page.get_links()),
                "lines": len(lines),
                "top": lines[:4],
                "bottom": lines[-5:],
                "text_top": min((round(b[1], 1) for b in middle), default=0),
                "text_end": max((round(b[3], 1) for b in middle), default=0),
                "png": sha256(png.read_bytes()).hexdigest(),
            }
            report["pages"].append(entry)
            print(
                no,
                entry["images"],
                entry["text_end"],
                " ".join(lines[:4])[:56],
                "…",
                " ".join(lines[-6:])[-50:],
            )
        for old in folder.glob("page-*.png"):
            if int(old.stem.split("-")[-1]) > len(pdf):
                old.unlink()
    (base / "report.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False) + "\n"
    )


if __name__ == "__main__":
    assert __debug__
    build(*sys.argv[1:3])
