"""Give build_pdf.py a Chinese mode, chosen by the _CN file name. Run once."""
import pathlib

p = pathlib.Path(__file__).with_name("build_pdf.py")
t = p.read_text(encoding="utf-8")
for a, b in [
    ("    WORK.mkdir(parents=True, exist_ok=True)\n",
     "    cn = src.stem.endswith(\"_CN\")\n    WORK = RUN / (\"build_cn\" if cn else \"build\")\n    WORK.mkdir(parents=True, exist_ok=True)\n"),
    ('WORK = ROOT / "artifacts/mas/memo036-chan-overview/build"\n', 'RUN = ROOT / "artifacts/mas/memo036-chan-overview"\n'),
    ('plain(nxt).startswith("Figure ")', 'plain(nxt).startswith("图" if cn else "Figure ")'),
    ('.write_text(HEAD, encoding="utf-8")',
     '.write_text(HEAD.replace(\'lang: "en"\', \'lang: "zh", region: "cn"\').replace("0.62em", "0.8em") if cn else HEAD, encoding="utf-8")'),
    ("Keeps the Typst source and page previews in ../build/.", "Keeps the Typst source and page previews in ../build/ (../build_cn/ for a *_CN.md memo)."),
]:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
