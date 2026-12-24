"""Check final Markdown, output bytes, citations, cropped text and reviewer sets."""

import csv
import hashlib
import re
from pathlib import Path

import pymupdf
from PIL import Image

D = Path(__file__).resolve().parents[1]
M = D.parents[2] / "docs/memo"
name = "memoWX_049_Chan_zoushi"
p = M / (name + ".md")
s = p.read_text()
assert s == (D / "writing/draft.md").read_text()
assert re.findall(r"^## (\d{3}) — ", s, re.MULTILINE) == [f"{i:03d}" for i in range(6)]
assert (M / "README.md").read_text().count("| WX 049 |") == 1
for ext in (".md", ".pdf"):
    assert name + ext in (M / "README.md").read_text()
for link in re.findall(r"\]\((.*?)\)", s):
    assert (M / link).exists(), link
for img in (D / "writing/images").glob("*.png"):
    assert img.read_bytes() == (M / name / img.name).read_bytes()
body, refs = s.split("## References")
ns = list(dict.fromkeys(int(n) for n in re.findall(r"\[(\d+)(?:，[^\]]+)?\]", body)))
assert (
    ns
    == list(range(1, len(ns) + 1))
    == list(map(int, re.findall(r"^(\d+)\. ", refs, re.MULTILINE)))
)
for row in csv.DictReader((D / "sources.tsv").open(), delimiter="\t"):
    assert (
        hashlib.sha256((D.parents[2] / row["source"]).read_bytes()).hexdigest()
        == row["sha256"]
    )
for key, file in [("id", "open"), ("id", "cards")]:
    data = list(csv.DictReader((D / (file + ".csv")).open()))
    assert len(data) == len({i[key] for i in data})
    print(file, len(data))
with pymupdf.open(p.with_suffix(".pdf")) as pdf:
    assert len(pdf) == 8
    paths = [M / k for k in re.findall(r"!\[.*?\]\((.+?)\)", s)]
    pictures = 0
    targets = set()
    for page in pdf:
        blocks = page.get_text("blocks")
        assert len(blocks) > 2
        assert all(
            -1 <= x0 < x1 <= page.rect.width + 1
            and -1 <= y0 < y1 <= page.rect.height + 1
            for x0, y0, x1, y1, *_ in blocks
        )
        assert "\ufffd" not in page.get_text()
        for link in page.get_links():
            assert link["kind"] == pymupdf.LINK_LAUNCH, link
            target = link["file"]
            assert (M / target).is_file(), target
            targets.add(target)
        for info in page.get_images():
            px = pymupdf.Pixmap(pdf, info[0])
            with Image.open(paths[pictures]) as original:
                assert (px.width, px.height) == original.size
                assert px.samples == original.convert("RGB").tobytes(), paths[pictures]
            pictures += 1
        print("page", page.number + 1, len(page.get_text()), len(page.get_images()))
    assert pictures == len(paths) == 7
    assert targets == set(re.findall(r"\]\((.*?)\)", refs)), targets
    print("PDF local reference targets", len(targets))
print("verified", len(ns), "references", len(re.findall(r"\]\((.*?)\)", s)), "links")
