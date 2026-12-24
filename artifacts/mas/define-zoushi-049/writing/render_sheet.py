"""Render the unsigned WX041 trial sheet from the actual two-column Markdown."""

import json
import re
from pathlib import Path

import pymupdf
import typst

D = Path(__file__).resolve().parent.parent
q = lambda x: json.dumps(x, ensure_ascii=False)
cells = []
targets = set()
for l in (D / "sheet.md").read_text().splitlines():
    if not l.startswith("| "):
        continue
    k, v = map(str.strip, l.strip("|").split("|"))
    if k == "项":
        continue
    chunks = []
    pos = 0
    for m in re.finditer(r"\[(.*?)\]\((.*?)\)", v):
        assert (D / m[2]).is_file()
        targets.add(m[2])
        chunks.append(q(v[pos : m.start()]))
        chunks.append("link(" + q(m[2]) + ",text(fill: blue," + q(m[1]) + "))")
        pos = m.end()
    chunks.append(q(v[pos:].replace("**", "")))
    cells.append("[" + k + "],[#(" + " + ".join(chunks) + ")],")
assert len(cells) == 13
source = (
    r"""
#set page(paper:"a4",margin:(x:18mm,top:16mm,bottom:18mm))
#set text(lang:"zh",font:("PingFang SC","Songti SC"),size:11.5pt,fill:rgb("#17394b"))
#set par(leading:0.66em)
#let green=rgb("#066762")
#let blue=rgb("#195b98")
#let orange=rgb("#963c17")
#text(size:9pt,fill:green,weight:"bold")[WX 049    /    本级走势] #h(1fr) #text(size:9pt)[WX 041    ·    第 005 节    /    十课预演]
#v(2mm)
#text(size:21pt,weight:"bold")[走势类型相容性] #h(1fr) #text(size:12pt,fill:orange,weight:"bold")[提案未签署]
#v(1.3mm)
#line(length:100%,stroke:1.4pt + green)
#v(0.5mm)
#show table.cell.where(x:0): set text(weight:"bold",fill:green)
#show table.cell.where(y:12): set text(weight:"bold",fill:orange)
#table(columns:(27mm,1fr),align:(left+horizon,left+horizon),
  stroke:(x,y)=>(bottom:0.45pt + rgb("#c7d9d9")),
  fill:(x,y)=> if y == 12 {rgb("#fff1e8")} else if x==0 {rgb("#eaf5f4")},
  inset:(x:6pt,y:7.8pt),
"""
    + "\n".join(cells)
    + r"""
)
#v(2mm)
#text(size:9pt,fill:blue)[#link("../../../docs/memo/memoWX_049_Chan_zoushi.pdf")[阅读全文]   ·   #link("README.md")[试验记录]   ·   #link("trials/followup/README.md")[逐卡补查]] #h(1fr) #text(size:9pt)[2026 年 12 月 24 日]
"""
)
typ = D / "build/sheet.typ"
typ.parent.mkdir(exist_ok=True)
typ.write_text(source)
pdf = D / "sheet.pdf"
data = typst.compile(str(typ), root=str(D.parents[2]))
with pymupdf.open(stream=data, filetype="pdf") as doc:
    assert len(doc) == 1, len(doc)
    p = doc[0]
    assert "未签署" in p.get_text() and "待裁" in p.get_text()
    links = {l["file"] for l in p.get_links()}
    assert all((D / t).exists() for t in links) and links == targets | {
        "README.md",
        "trials/followup/README.md",
        "../../../docs/memo/memoWX_049_Chan_zoushi.pdf",
    }
    assert all(
        0 < x0 < x1 < p.rect.width and 0 < y0 < y1 < p.rect.height
        for x0, y0, x1, y1, *_ in p.get_text("blocks")
    )
    print("one page", len(links), "links", len(p.get_text()), "characters")
    p.get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6)).save(D / "build/sheet.png")
pdf.write_bytes(data)
