"""Cross-check WX051 links, headings, assets and text, with no writes."""

import argparse
import collections
import hashlib
import re
import unicodedata
from pathlib import Path

import pymupdf

RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[2]
SERIES = ROOT / "docs/memo"
NAME = "memoWX_051_Bellbound"
BRAND = ROOT.parent / "obisidianCodex2MD/multi-agent-system/src/eyegorithm-brand"
HEADING = ["000", "000-a", "001", "001-a", "001-b", "002"]


def check_text(s):
    s = re.sub(r"!?\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"^#{1,3} ", "", s)
    s = unicodedata.normalize("NFKC", s).replace("­", "").replace("\u200b", "")
    return re.sub(r"\s+", "", s.replace("`", "").replace("’", "'").replace("‘", "'"))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def run(md, pdf, published):
    lines = md.read_text().splitlines()
    assert lines[0].startswith("# ") and lines.count("## References") == 1
    headings = [line.split(" ", 1)[1] for line in lines if line.startswith("#")]
    codes = [name.split(" ")[0] for name in headings[1:-1]]
    assert codes == HEADING, codes
    images = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md.read_text())
    assert [Path(name).name for name in images] == [
        "Eyegorithm_logo_crop.png",
        "route.png",
        "first-jump.jpg",
        "readings.png",
    ]
    assert all(
        Path(name).parent == Path(NAME) and (md.parent / name).is_file()
        for name in images
    )
    assert digest(md.parent / images[0]) == digest(BRAND / "Eyegorithm_logo_crop.png")
    assert digest(md.parent / images[2]) == digest(RUN / "build/jump.jpg")
    links = re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", md.read_text())
    for link in links:
        target = (SERIES / link).resolve()
        assert (
            target.is_relative_to(ROOT) and target.is_file() and target.stat().st_size
        ), link
    main, refs = md.read_text().split("## References")
    nums = re.findall(r"\[(\d+)\]", main)
    cited = list(dict.fromkeys(nums))
    cited_refs = re.findall(r"^(\d+)\. ", refs, re.MULTILINE)
    assert cited == cited_refs == [str(i + 1) for i in range(len(cited_refs))], (
        cited,
        cited_refs,
    )
    if published:
        index = (SERIES / "README.md").read_text()
        assert index.count("| WX 051 |") == 1
        line = next(line for line in index.splitlines() if "| WX 051 |" in line)
        assert f"({NAME}.md)" in line and f"({NAME}.pdf)" in line
        assert (
            index.index("| WX 049 |") < index.index(line) < index.index("| KWX 001 |")
        )
        assert digest(md) == digest(RUN / "stage" / md.name)
        for name in images:
            assert digest(md.parent / name) == digest(RUN / "stage" / name)
    with pymupdf.open(pdf) as pages:
        assert len(pages) == 2, len(pages)
        assert [toc[1] for toc in pages.get_toc()] == headings, pages.get_toc()
        assert [toc[2] for toc in pages.get_toc()] == [1, 1, 1, 1, 1, 2, 2, 2]
        extracted = []
        annots = []
        full = []
        for num, page in enumerate(pages, start=1):
            w, h = page.rect.width, page.rect.height
            boxes = [
                b[:4] for b in page.get_text("blocks") if b[1] > 46 and b[3] < h - 35
            ]
            inlines = page.get_text(clip=pymupdf.Rect(0, 44, w, h - 40))
            assert "\ufffd" not in inlines
            full.append(check_text(inlines))
            for item in page.get_links():
                path = item.get("file", item.get("uri", ""))
                assert not path.startswith(("file:", "/", "http")), path
                annots.append(path)
            for im in page.get_image_info(xrefs=True):
                source = md.parent / images[len(extracted)]
                original = pymupdf.Pixmap(str(source))
                ref = im["xref"]
                included = pymupdf.Pixmap(pages, ref)
                mask = next(row[1] for row in page.get_images() if row[0] == ref)
                if mask:
                    included = pymupdf.Pixmap(included, pymupdf.Pixmap(pages, mask))
                assert included.samples == original.samples, source
                if source.suffix == ".jpg":
                    assert pages.extract_image(ref)["image"] == source.read_bytes()
                if source.name in ("readings.png", "route.png"):
                    assert (
                        source.read_bytes() == (RUN / "src" / source.name).read_bytes()
                    )
                x, y, x1, y1 = im["bbox"]
                assert 50 <= x < x1 <= w - 50 and 48 <= y < y1 < h - 45, im["bbox"]
                assert abs((x1 - x) / (y1 - y) - im["width"] / im["height"]) < 0.001
                assert all((by1 <= y + 1 or by >= y1 - 1) for _, by, _, by1 in boxes), (
                    im["bbox"],
                    boxes,
                )
                extracted.append((im["width"], im["height"]))
            print(
                "Page",
                num,
                "pictures",
                len(page.get_image_info()),
                "link areas",
                len(page.get_links()),
            )
        assert set(annots) == set(links), (annots, links)
        expected = [
            (pix.width, pix.height)
            for pix in (pymupdf.Pixmap(str(md.parent / p)) for p in images)
        ]
        assert extracted == expected, (extracted, expected)
        joined = "".join(full)
        current = n = 0
        for row in lines:
            if not row or row.startswith("!["):
                continue
            chunk = check_text(row)
            index = joined.find(chunk, current)
            assert index == current, (
                index,
                current,
                chunk,
                joined[current : current + len(chunk) + 10],
            )
            current += len(chunk)
            n += 1
        assert current == len(joined), joined[current:]
    print(
        f"{n} text blocks, {len(links)} local links, {len(images)} pictures, {len(cited)} references"
    )
    print("Citation appearances", dict(collections.Counter(nums)))
    print(md.name, digest(md))
    print(pdf.name, digest(pdf))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", help="Use staged Markdown and named build directory")
    args = parser.parse_args()
    run(
        (RUN / "stage" if args.build else SERIES) / f"{NAME}.md",
        (RUN / "build" / args.build if args.build else SERIES) / f"{NAME}.pdf",
        not args.build,
    )
