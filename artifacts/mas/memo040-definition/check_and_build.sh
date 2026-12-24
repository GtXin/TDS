#!/bin/sh
# Draw figures, build the PDF, check citation order, voice limits and links, and make contact sheets.
cd /Users/coder/Public/EngineGit/TDS || exit 1
A=artifacts/mas/memo040-definition
M=docs/memo/memoWX_040_definitionAboutDefinition
PY=/Users/coder/Public/EngineGit/obisidianCodex2MD/multi-agent-system/temp/tech-writing/venv/bin/python
$PY $A/make_figures.py && $PY $A/build_pdf.py $M.md $M.pdf || exit 1
$PY - "$M.md" <<'EOF'
import re, sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding="utf-8")
body, refs = s.split("## References")
order = list(dict.fromkeys(int(m) for m in re.findall(r"\[(\d+)(?:, L[\d:, L]+)?\]", body)))
listed = [int(m) for m in re.findall(r"(?m)^(\d+)\. ", refs)]
print("citations in order:", order == sorted(order) == listed, order[-1])
for n, line in enumerate(body.splitlines(), 1):
    if re.search(r"\b(however|therefore|thus|hence|moreover|because|for example|you|very)\b|[a-z] ?— ?[a-z]|–|\?", line, re.I):
        print("voice", n, line[:120])
for t in re.findall(r"\]\(([^)]+)\)", s):
    if not t.startswith("http") and not (p.parent / t).exists():
        print("missing", t)
for f, l in {(int(a), int(b)) for a, b in re.findall(r"L(\d+):(\d+)", s)}:
    assert (pathlib.Path("references/chan_theory") / f"{f:03}.md").read_text(encoding="utf-8").splitlines()[l - 1].strip()
print("words", len(body.split()))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.image as im
b = pathlib.Path("artifacts/mas/memo040-definition/build")
for old in b.glob("sheet*.png"): old.unlink()
pages = sorted((b / "pages").glob("*.png"))
for i in range(0, len(pages), 4):
    f, a = plt.subplots(1, 4, figsize=(26, 9.4))
    for k, x in enumerate(a):
        x.axis("off")
        if i + k < len(pages): x.imshow(im.imread(pages[i + k]))
    f.subplots_adjust(0, 0, 1, 1, 0.01, 0); f.savefig(b / f"sheet{i // 4 + 1}.png", dpi=100); plt.close(f)
EOF
