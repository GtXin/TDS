"""Chinese layout details in build_pdf.py, and one comma in the references. Run once."""
import pathlib

p = pathlib.Path(__file__).with_name("build_pdf.py")
t = p.read_text(encoding="utf-8")
for a, b in [
    ("    walk(doc)\n    blocks, figures, i = [], 0, 0\n", '''    def tighten(node):
        """Chinese needs no space after a bold lead-in that ends in full-width punctuation."""
        if isinstance(node, dict):
            node = node.get("c", [])
        if isinstance(node, list):
            for k in range(len(node) - 2, -1, -1):
                if (isinstance(node[k], dict) and node[k].get("t") == "Strong" and isinstance(node[k + 1], dict)
                        and node[k + 1].get("t") == "Space" and plain(node[k])[-1:] in ("。", "？")):
                    del node[k + 1]
            for v in node:
                tighten(v)

    walk(doc)
    if cn:
        tighten(doc["blocks"])
    blocks, figures, i = [], 0, 0
'''),
    ("        blocks.append(b)\n        i += 1\n", '''        math = nxt.get("t") == "Para" and nxt["c"][0].get("c", [{}])[0] == {"t": "DisplayMath"}
        if cn and b["t"] == "Para" and math:
            blocks += [raw("#block(breakable: false)["), b, nxt, raw("]")]
            i += 2
            continue
        if cn and b["t"] == "Table" and len(b["c"][4][0][3]) <= 8:
            blocks += [raw("#[#show figure.where(kind: table): set block(breakable: false)"), b, raw("]")]
            i += 1
            continue
        blocks.append(b)
        i += 1
'''),
]:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")

m = pathlib.Path("/Users/coder/Public/EngineGit/TDS/docs/memo/memoWX_036_ChanTheoryOverview_CN.md")
s = m.read_text(encoding="utf-8")
assert s.count("第1–108课, 本地版本") == 1
m.write_text(s.replace("第1–108课, 本地版本", "第1–108课，本地版本"), encoding="utf-8")
