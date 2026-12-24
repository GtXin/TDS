"""Read-only audit against the WX050 Markdown, original assets and every rendered page.
Run with the tech-writing interpreter, passing --published to include final repository copies.
"""

import argparse
import json
import re
from hashlib import sha256
from pathlib import Path
from unicodedata import normalize
from urllib.parse import unquote

import pymupdf

D = Path(__file__).resolve().parent
W = D / "writing"
ROOT = D.parents[2]
DEST = ROOT / "docs/memo"
STEM = "memoWX_050_Chan_buysellpoint"
LOGO = "Eyegorithm_logo_crop.png"
ORIGINAL = "lesson061-image001.jpg"
TARGET = r"(?<!!)\[([^\]\n]+)\]\(([^)]+)\)"
ASSET = r"!\[([^\]\n]+)\]\(([^)]+)\)"


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def compact(t):
    return (
        re.sub(r"\s+", "", normalize("NFKC", t)).replace("\u00ad", "").replace("−", "-")
    )


def rows_to_check(md):
    for row in md.splitlines():
        if (
            not row
            or row.startswith(("<img", "![", "```"))
            or re.fullmatch("[|: -]+", row)
        ):
            continue
        row = re.sub(TARGET, r"\1", row)
        row = re.sub(r"^(#+|\d+\.)\s*", "", row).replace("**", "").replace("`", "")
        row = re.sub("<!--.+?-->", "", row)
        for word in row.split("|"):
            if word.strip():
                yield compact(word)


def local_file(target):
    if target.startswith("https://"):
        assert target.startswith("https://blog.sina.com.cn/s/blog_")
        return
    rel, _, line = unquote(target).partition("#")
    assert not Path(rel).is_absolute()
    full = (DEST / rel).resolve()
    assert full.is_relative_to(ROOT) and full.is_file(), full
    if line:
        assert re.fullmatch(r"L\d+(?:-L\d+)?", line)
        seq = list(map(int, re.findall(r"\d+", line)))
        assert 0 < seq[0] <= seq[-1] <= len(full.read_text().splitlines()), target


def sources(md, published):
    text, refs = md.split("## References\n")
    assert md.startswith(
        '# 买卖点的位置与依据\n<img src="' + STEM + "/" + LOGO + '" width="220"'
    )
    assert not re.search(
        r"[；;：？?！!](?!\[)",
        re.sub(r"https?://[^\s)]*|<!--[\s\S]*?-->", "", text).replace("![", "["),
    )
    assert not any(line.rstrip() != line for line in md.splitlines())
    headers = re.findall("^## (.+)", md, re.MULTILINE)
    assert [t.split(" — ")[0] for t in headers] == [f"{i:03d}" for i in range(6)] + [
        "附录 A",
        "附录 B",
        "References",
    ]
    assert re.findall("^### (.+?) — ", md, re.MULTILINE) == [
        "000-a",
        *[
            f"{n:03d}.{chr(97 + k)}"
            for n, count in enumerate([0, 4, 6, 2, 3])
            for k in range(count)
        ],
        "A.1",
        "A.2",
    ]
    expected = list(range(1, 32))
    assert (
        list(map(int, dict.fromkeys(re.findall(r"(?<!X)\[(\d+)\]", text)))) == expected
    )
    assert list(map(int, re.findall(r"^\[(\d+)\]", refs, re.MULTILINE))) == expected
    links = [s for _, s in re.findall(TARGET, refs)]
    for s in links:
        local_file(s)
    names = [LOGO] + [
        str(Path(link).relative_to(STEM)) for alt, link in re.findall(ASSET, text)
    ]
    assert len(names) == len(set(names)) == 14
    assert list(map(int, re.findall(r"^\*\*图 (\d+)\*\*", text, re.MULTILINE))) == list(
        range(1, 14)
    )
    assert (
        len(re.findall(r"^!\[.+?\]\(.+?\)\n\n\*\*图 \d+\*\*", text, re.MULTILINE)) == 13
    )
    assert set(names) == {p.name for p in (W / STEM).iterdir()}
    for name in names:
        path = W / STEM / name
        source = W / "visuals" / name
        if name == ORIGINAL:
            source = ROOT / "references/chan_theory/061/image001.jpg"
        if name == LOGO:
            source = (
                ROOT.parent
                / "obisidianCodex2MD/multi-agent-system/src/eyegorithm-brand"
                / name
            )
            if not source.is_file():
                source = ROOT / "docs/memo/memoWX_049_Chan_zoushi" / name
        assert digest(source) == digest(path)
        if published:
            assert digest(DEST / STEM / name) == digest(path)
    if published:
        assert sorted(p.name for p in DEST.glob("memoWX_050*")) == [
            STEM,
            STEM + ".md",
            STEM + ".pdf",
        ]
        index = (DEST / "README.md").read_text()
        assert index.count("| WX 050 |") == 1
        for ext in (".md", ".pdf"):
            assert digest(DEST / (STEM + ext)) == digest(W / (STEM + ext))
            assert index.count("](" + STEM + ext + ")") == 1
    return names, set(links)


def ordered_text(doc, source):
    pages = [compact(page.get_text()) for page in doc]
    all_text = "".join(pages)
    offset = 0
    units = list(rows_to_check(source))
    for unit in units:
        pos = all_text.find(unit, offset)
        assert pos >= 0, (unit[:100], offset, all_text[offset : offset + 90])
        offset = pos + len(unit)
    table_pages = []
    for item in re.findall(r"(?m)(?:^\|[^\n]+\|\n)+", source):
        table = "".join(rows_to_check(item))
        (page_no,) = (i for i, page in enumerate(pages, 1) if table in page)
        assert all_text.count(table) == 1
        table_pages.append(page_no)
    return len(units), table_pages


def raster(doc, name):
    src = pymupdf.Pixmap(str(W / STEM / name))
    (page,) = (
        p
        for p in doc
        if any(row[2:4] == (src.width, src.height) for row in p.get_images())
    )
    (row,) = (r for r in page.get_images() if r[2:4] == (src.width, src.height))
    embedded = pymupdf.Pixmap(doc, row[0])
    if row[1]:
        embedded = pymupdf.Pixmap(embedded, pymupdf.Pixmap(doc, row[1]))
    assert embedded.samples == src.samples
    return page.number + 1


def sheet_check():
    md = (D / "sheet.md").read_text()
    with pymupdf.open(D / "sheet.pdf") as sheet:
        assert len(sheet) == 1
        page = sheet[0]
        text_count, table_pages = ordered_text(sheet, md)
        assert table_pages == [1, 1]
        targets = {v[1] for v in re.findall(TARGET, md)}
        assert len(targets) == 25
        assert targets == {r.get("uri", r.get("file")) for r in page.get_links()}
        assert all((D / u).is_file() for u in targets)
        assert (
            digest(D / "build/sheet.png")
            == sha256(
                page.get_pixmap(matrix=pymupdf.Matrix(1.57, 1.57)).tobytes("png")
            ).hexdigest()
        )
        print(
            "1-page rehearsal record",
            text_count,
            "text rows or cells",
            len(targets),
            "unique links",
        )


def public_links(published):
    """Check public evidence links, leaving the blinded packets and author fragments alone."""
    count = 0
    for page in D.rglob("*.md"):
        rel = page.relative_to(D)
        if "paper" in rel.parts or "build" in rel.parts:
            continue
        if page.name in {"argument.md", "draft-fragment.md", STEM + ".md"}:
            # Those three store links relative to docs/memo, never to this archive.
            continue
        for _, href in re.findall(TARGET, page.read_text()):
            if "://" in href:
                continue
            raw, _, spot = unquote(href).partition("#")
            path = (page.parent / raw).resolve()
            if not published and path.parent == DEST and path.stem == STEM:
                path = W / path.name
            assert path.is_relative_to(ROOT) and path.exists(), (page, href)
            assert not any(
                part.startswith("keeper-") for part in path.relative_to(ROOT).parts
            )
            if spot:
                assert re.fullmatch(r"L\d+(?:-L\d+)?", spot)
                indexes = [int(t) for t in re.findall(r"\d+", spot)]
                assert (
                    0 < indexes[0] <= indexes[-1] <= len(path.read_text().splitlines())
                ), (page, href)
            count += 1
    print("Verified", count, "local evidence links")


def main(published):
    assert __debug__
    public_links(published)
    sheet_check()
    md_path = W / (STEM + ".md")
    md = md_path.read_text()
    assert "<!--" not in md
    names, urls = sources(md, published)
    report = json.loads((D / "build/report.json").read_bytes())
    pdfpath = W / (STEM + ".pdf")
    assert report["sha256"] == digest(md_path) and report["pdf"] == digest(pdfpath)
    assert (
        names == report["images"]
        and report["captions"] == 13
        and len(report["tables"]) == 8
    )
    assert not report["warnings"]
    with pymupdf.open(pdfpath) as doc:
        assert len(doc) == len(report["pages"])
        assert raster(doc, LOGO) == 1 and raster(doc, ORIGINAL) == len(doc) - 1
        plain = ""
        actual = set()
        for i, (page, item) in enumerate(zip(doc, report["pages"], strict=True), 1):
            raw = page.get_text()
            plain += raw
            assert "\ufffd" not in raw and f"{i} / {len(doc)}" in raw
            png = D / "build/pages" / f"page-{i:03d}.png"
            assert item["png"] == digest(png)
            assert (
                item["png"]
                == sha256(
                    page.get_pixmap(matrix=pymupdf.Matrix(1.65, 1.65)).tobytes("png")
                ).hexdigest()
            )
            assert (
                item["text_end"] < 786 and item["text_top"] >= 49 and item["lines"] > 6
            ), (i, item)
            for span in page.get_text("blocks"):
                box = pymupdf.Rect(span[:4])
                assert (
                    page.rect.contains(box)
                    and box.x0 >= 48
                    and box.x1 <= page.rect.width - 44
                ), (i, box)
            for item_link in page.get_links():
                assert page.rect.contains(item_link["from"])
                actual.add(item_link.get("uri", item_link.get("file")))
        assert actual == urls, (urls - actual, actual - urls)
        assert list(map(int, re.findall(r"^图 *(\d+)　", plain, re.MULTILINE))) == list(
            range(1, 14)
        )
        count, table_pages = ordered_text(doc, md)
        assert len(table_pages) == 8
        print(
            "Table pages",
            table_pages,
            "Both original raster images match the PDF pixel for pixel",
        )
        print(
            "pages",
            len(doc),
            "render files",
            len(report["pages"]),
            "reference groups",
            31,
            "unique links",
            len(urls),
            "assets",
            len(names),
            "text rows or cells",
            count,
            "published",
            published,
        )
        print("md", digest(md_path), "pdf", digest(pdfpath))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--published", action="store_true")
    main(parser.parse_args().published)
