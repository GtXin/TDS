"""Export lossless zoomable native SVG charts from audited frozen geometry."""

from __future__ import annotations

import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import matplotlib as mpl
import matplotlib.pyplot as plt
from view033 import OUT, STYLE, draw


def sha(path: Path) -> str:
    """Fingerprint an input without modifying it."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def vector_strips() -> None:
    """Assemble four sharp SVG panels without duplicating large vector files."""
    rows: list[dict[str, Any]] = json.loads((OUT / "manifest.json").read_text())
    windows = list(dict.fromkeys(r["window"] for r in rows))
    index = OUT / "ours/index.html"
    html = index.read_text()
    for window in windows:
        panels = [r for r in rows if r["window"] == window]
        dest = OUT / "ours" / f"four-modes-{window}-vector.html"
        body = "".join(
            f'<p>{r["mode"]} · <a href="{Path(r["native"]).relative_to("ours")}.svg">Open SVG</a></p>'
            f'<img src="{Path(r["native"]).relative_to("ours")}.svg" style="width:100%;height:auto">'
            for r in panels
        )
        dest.write_text(
            '<!doctype html><meta charset="utf-8"><title>Memo034 vector four-mode view</title><style>body{font:16px system-ui;margin:16px}img{display:block}</style><h1>Four-mode vector view</h1><p>Use browser zoom to enlarge. All panels use SVG vectors; default weak/weak is last.</p>'
            + body
        )
        old = f'<a href="four-modes-{window}.png">Four-mode PNG</a>'
        new = f' · <a href="{dest.name}">Four-mode vector view</a>'
        if new not in html:
            html = html.replace(old, old + new)
    index.write_text(html)


def main() -> None:
    """Render every native view as vectors and add discoverable atlas links."""
    STYLE.ROOT = OUT / "figures"
    mpl.rcParams["svg.fonttype"] = "none"
    mpl.rcParams["svg.hashsalt"] = "memo034-native-vector"
    manifest: list[dict[str, Any]] = json.loads((OUT / "manifest.json").read_text())
    sources = {r["figure"]: sha(STYLE.ROOT / r["figure"]) for r in manifest}
    outputs = []
    for i, row in enumerate(manifest):
        dest = OUT / (row["native"] + ".svg")
        render_row = dict(row, mode=row["mode"], window=row["window"])
        fig, ax = plt.subplots(figsize=(17, 7.6), layout="constrained")
        draw(ax, render_row)
        ax.set_xlabel("Original raw bar position (calendar gaps compressed)")
        fig.suptitle(
            f"Memo034 | {row['mode']} | {row['window']} | raw[{row['start']}:{row['stop']})",
            fontsize=11,
        )
        fig.savefig(dest, format="svg", metadata={"Date": None})
        plt.close(fig)
        root = ET.parse(dest).getroot()
        assert not list(root.iter("{http://www.w3.org/2000/svg}image"))
        assert list(root.iter("{http://www.w3.org/2000/svg}text"))
        assert dest.stat().st_size < 100 * 1024 * 1024
        outputs.append(
            {"file": str(dest.relative_to(OUT)), "bytes": dest.stat().st_size}
        )
        if i % 40 == 0:
            print(f"SVG {i+1}/{len(manifest)}", flush=True)
    assert all(sha(STYLE.ROOT / name) == value for name, value in sources.items())
    index = OUT / "ours/index.html"
    html = index.read_text()
    html = re.sub(
        r'(<a href="([^"]+)\.png">PNG</a>)(?! · <a[^>]+>SVG)',
        lambda m: m[1]
        + (
            f' · <a href="{m[2]}.svg">SVG — sharp zoom</a>'
            if (index.parent / (m[2] + ".svg")).exists()
            else ""
        ),
        html,
    )
    if 'id="vector-note"' not in html:
        html = html.replace(
            "<h1>",
            '<p id="vector-note"><b>High-quality zoom:</b> use SVG links for sharp lines and text at any magnification, or HTML for interactive zoom. SVGs preserve the original geometry; full overviews remain dense. <a href="bi-weak_xd-weak/page-001.svg">Default first window SVG</a> · <a href="bi-weak_xd-weak/overview.svg">Default overview SVG</a></p><h1>',
            1,
        )
    index.write_text(html)
    assert len(outputs) == 992
    for link in re.findall(r'href="([^"]+)"', html):
        assert (index.parent / link).exists(), link
    (OUT / "vector-audit.json").write_text(
        json.dumps(
            {
                "native_svg_count": len(outputs),
                "embedded_raster_images": 0,
                "searchable_vector_text": True,
                "saved_geometry_hashes_unchanged": True,
                "native_index_links": "PASS",
                "largest_svg_bytes": max(r["bytes"] for r in outputs),
                "files": outputs,
            },
            indent=2,
        )
    )
    print(
        "PASS: 992 vector SVGs; no raster images; saved geometry unchanged", flush=True
    )


if __name__ == "__main__":
    main()
