"""Two memo033-style atlases from frozen memo034 geometry, without recognition."""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import importlib
import json
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from compare import ROOT, read, signature
from matplotlib.collections import LineCollection, PathCollection
from PIL import Image
from plotly.offline import get_plotlyjs
from plotly.subplots import make_subplots

MODES = (("strong", "strong"), ("strong", "weak"), ("weak", "strong"), ("weak", "weak"))
OUT = ROOT / "view033"
STYLE: Any = importlib.import_module("experiments.zhongshu033.render")


def digest(path: Path) -> str:
    """Fingerprint a frozen input or rendering dependency."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def spans(n: int) -> list[tuple[str, int, int]]:
    """Use the exact200-bar/20-overlap convention from memo033."""
    return [("overview", 0, n)] + [
        (f"page-{i+1:03}", a, min(a + 200, n)) for i, a in enumerate(range(0, n, 180))
    ]


def clipped(
    records: list[dict[str, Any]], kind: str, a: int, b: int
) -> list[dict[str, Any]]:
    """Select visible objects without changing actual line endpoints."""
    if kind == "fx":
        return [r for r in records if a <= r["anchor"] < b]
    if kind == "mk":
        return [r for r in records if r["raw_start"] < b and r["raw_stop"] > a]
    return [r for r in records if r["start_raw"] < b and r["end_raw"] >= a]


def xy(records: list[dict[str, Any]], a: int) -> tuple[list[Any], list[Any], list[Any]]:
    """Create separated source-coordinate lines and stable object hover IDs."""
    xs: list[Any] = []
    ys: list[Any] = []
    custom: list[Any] = []
    for r in records:
        xs.extend([r["start_raw"] - a, r["end_raw"] - a, None])
        ys.extend([r["start_price"], r["end_price"], None])
        custom.extend([[r["id"], r["start_raw"], r["end_raw"]]] * 2 + [None])
    return xs, ys, custom


def figure(
    raw: list[dict[str, Any]], data: dict[str, Any], source: str, a: int, b: int
) -> Any:
    """Build the native033 layer order and China-market palette."""
    fig = go.Figure()
    n = b - a
    for direction, color, fill in (
        ("up", "#dc2626", "rgba(220,38,38,.10)"),
        ("down", "#16a34a", "rgba(22,163,74,.10)"),
        (None, "#64748b", "rgba(100,116,139,.10)"),
    ):
        xs: list[Any] = []
        ys: list[Any] = []
        custom: list[Any] = []
        for r in clipped(data["mk"], "mk", a, b):
            if r["direction"] != direction:
                continue
            left, right = (
                max(a, r["raw_start"]) - a - 0.42,
                min(b, r["raw_stop"]) - a - 0.58,
            )
            xs.extend([left, right, right, left, left, None])
            ys.extend([r["low"], r["low"], r["high"], r["high"], r["low"], None])
            custom.extend([[r["id"], r["raw_start"], r["raw_stop"]]] * 5 + [None])
        fig.add_trace(
            go.Scatter(
                x=xs,
                y=ys,
                fill="toself",
                fillcolor=fill,
                mode="lines",
                line={"color": color, "width": 0.5},
                name=f"merged {direction}",
                customdata=custom,
                meta={"kind": "mk", "direction": direction},
                hovertemplate="MK%{customdata[0]} raw[%{customdata[1]}:%{customdata[2]})<extra></extra>",
            )
        )
    bars = raw[a:b]
    fig.add_trace(
        go.Candlestick(
            x=list(range(n)),
            open=[r["open"] for r in bars],
            high=[r["high"] for r in bars],
            low=[r["low"] for r in bars],
            close=[r["close"] for r in bars],
            customdata=[[i, r["timestamp"]] for i, r in enumerate(bars, a)],
            increasing_line_color="#dc2626",
            decreasing_line_color="#16a34a",
            name="OHLC",
            meta={"kind": "raw"},
        )
    )
    for kind, symbol, color in (
        ("top", "triangle-down", "#16a34a"),
        ("bottom", "triangle-up", "#dc2626"),
    ):
        points = [r for r in clipped(data["fx"], "fx", a, b) if r["kind"] == kind]
        fig.add_trace(
            go.Scatter(
                x=[r["anchor"] - a for r in points],
                y=[r["price"] for r in points],
                mode="markers+text" if n < 1000 else "markers",
                text=[f"FX{r['id']}" for r in points],
                textposition="top center" if kind == "top" else "bottom center",
                textfont={"size": 9},
                marker={
                    "symbol": symbol,
                    "color": color,
                    "size": 10 if n < 1000 else 3,
                    "line": {"color": "white", "width": 0.7},
                },
                name=f"{kind} fractal",
                customdata=[[r["id"], r["anchor"]] for r in points],
                meta={"kind": "fx", "side": kind},
                hovertemplate="FX%{customdata[0]} raw=%{customdata[1]}<br>price=%{y}<extra></extra>",
            )
        )
    for kind in ("bi", "xd", "tail"):
        points = clipped(data.get(kind, []), kind, a, b)
        groups = (
            ("up", "down")
            if kind == "bi"
            else (
                ("confirmed", "provisional")
                if source == "KWX" and kind == "xd"
                else ("all",)
            )
        )
        for group in groups:
            rows = [
                r
                for r in points
                if (
                    r["direction"] == group
                    if kind == "bi"
                    else r["status"] == group if group != "all" else True
                )
            ]
            x, y, custom = xy(rows, a)
            color = (
                ("#dc2626" if group == "up" else "#16a34a")
                if kind == "bi"
                else (
                    "#777777"
                    if kind == "tail"
                    else "#d97706" if source == "KWX" else "#9c27b0"
                )
            )
            fig.add_trace(
                go.Scatter(
                    x=x,
                    y=y,
                    mode="lines",
                    line={
                        "color": color,
                        "width": 2 if kind == "bi" else 4,
                        "dash": (
                            "dash"
                            if kind == "tail" or group == "provisional"
                            else "solid"
                        ),
                    },
                    name=f"{kind.upper()} {group}",
                    customdata=custom,
                    meta={"kind": kind, "group": group},
                    hovertemplate=f"{source} {kind.upper()}"
                    + "%{customdata[0]} raw[%{customdata[1]},%{customdata[2]}]<extra></extra>",
                )
            )
        if n < 1000:
            for r in points:
                left, right = max(a, r["start_raw"]), min(b - 1, r["end_raw"])
                middle = (left + right) / 2
                price = r["start_price"] + (r["end_price"] - r["start_price"]) * (
                    middle - r["start_raw"]
                ) / (r["end_raw"] - r["start_raw"])
                label = (
                    f"Bi{r['id']}"
                    if kind == "bi"
                    else f"XD{r['id']}" if kind == "xd" else f"T{r['id']}"
                )
                fig.add_annotation(
                    x=middle - a,
                    y=price,
                    text=label,
                    showarrow=False,
                    yshift=8 if kind == "bi" else -10,
                    font={
                        "size": 10,
                        "color": (
                            "#4338ca"
                            if kind == "bi"
                            else "#d97706" if source == "KWX" else "#9c27b0"
                        ),
                    },
                    bgcolor="rgba(255,255,255,.7)",
                )
    lo, hi = min(r["low"] for r in bars), max(r["high"] for r in bars)
    pad = max((hi - lo) * 0.12, 2)
    fig.update_layout(
        width=1700,
        height=760,
        showlegend=False,
        margin={"l": 60, "r": 35, "t": 65, "b": 55},
        xaxis={
            "range": [-0.5, n - 0.5],
            "rangeslider": {"visible": False},
            "title": "Raw position relative to this window; calendar gaps compressed",
        },
        yaxis={"range": [lo - pad, hi + pad], "title": "Price"},
        template="plotly_white",
        meta={"source": source, "start": a, "stop": b},
    )
    return fig


def row_for(fig: Any, name: str, mode: str, a: int, b: int) -> dict[str, Any]:
    """Persist exact geometry for the unchanged memo033 PNG renderer."""
    path = OUT / "figures" / f"{name}.json"
    path.write_text(fig.to_json())
    return {
        "figure": path.name,
        "mode": mode,
        "window": name.split("-")[-1],
        "start": a,
        "stop": b,
    }


def draw(ax: Any, row: dict[str, Any], compact: bool = False) -> None:
    """Reuse memo033's renderer with the same trace/annotation conventions."""
    STYLE.draw(ax, row, compact)
    if row["stop"] - row["start"] > 1000:
        for collection in ax.collections:
            if isinstance(collection, PathCollection):
                collection.set_sizes([1.5 if compact else 2.5])
                collection.set_alpha(0.65)
            elif isinstance(collection, LineCollection):
                colors: Any = collection.get_colors()
                if len(colors) and any(
                    all(
                        abs(float(value) - expected) < 0.002
                        for value, expected in zip(colors[0][:3], rgb)
                    )
                    for rgb in (
                        (156 / 255, 39 / 255, 176 / 255),
                        (217 / 255, 119 / 255, 6 / 255),
                        (119 / 255, 119 / 255, 119 / 255),
                    )
                ):
                    collection.set_zorder(6)


def unmatched(
    rows: list[dict[str, Any]], other: list[dict[str, Any]], a: int, b: int
) -> list[dict[str, Any]]:
    """Locate unmatched XD endpoints using the frozen geometric contract."""
    common = {signature(r, "xd") for r in other}
    return [r for r in clipped(rows, "xd", a, b) if signature(r, "xd") not in common]


def mark(ax: Any, records: list[dict[str, Any]], a: int, b: int) -> None:
    """Mark visible unmatched endpoints without moving any geometry."""
    points = [
        (r[f"{side}_raw"], r[f"{side}_price"])
        for r in records
        for side in ("start", "end")
        if a <= r[f"{side}_raw"] < b
    ]
    if points:
        ax.scatter(
            [p[0] for p in points],
            [p[1] for p in points],
            marker="x",
            s=24,
            color="#111827",
            linewidths=1,
            zorder=6,
        )


def paired(
    ours: Any,
    kwx: Any,
    only_ours: list[dict[str, Any]],
    only_kwx: list[dict[str, Any]],
    a: int,
    b: int,
    title: str,
) -> Any:
    """Place independently labelled source overlays on identical axes."""
    fig = make_subplots(
        rows=2,
        cols=1,
        shared_xaxes=True,
        shared_yaxes=True,
        vertical_spacing=0.09,
        subplot_titles=(
            "Our full snapshot",
            "KWX snapshot — original confirmed/provisional states",
        ),
    )
    for panel, base, delta in ((1, ours, only_ours), (2, kwx, only_kwx)):
        for trace in base.data:
            values = copy.deepcopy(trace.to_plotly_json())
            fig.add_trace(values, row=panel, col=1)
        for ann in base.layout.annotations:
            values = ann.to_plotly_json()
            fig.add_annotation(**values, row=panel, col=1)
        points = [
            (r["id"], r[f"{side}_raw"], r[f"{side}_price"])
            for r in delta
            for side in ("start", "end")
            if a <= r[f"{side}_raw"] < b
        ]
        fig.add_trace(
            go.Scatter(
                x=[p[1] - a for p in points],
                y=[p[2] for p in points],
                customdata=[[p[0], p[1]] for p in points],
                mode="markers",
                marker={"symbol": "x", "color": "#111827", "size": 8},
                name="Unmatched XD endpoints",
                meta={"kind": "difference", "source_panel": panel},
                hovertemplate="unmatched XD%{customdata[0]} raw=%{customdata[1]}<extra></extra>",
            ),
            row=panel,
            col=1,
        )
    fig.update_layout(
        title=title, width=1700, height=1200, showlegend=False, template="plotly_white"
    )
    fig.update_xaxes(range=[-0.5, b - a - 0.5], rangeslider_visible=False)
    fig.update_yaxes(range=list(ours.layout.yaxis.range))
    return fig


def check(
    fig: Any, data: dict[str, Any], raw: list[dict[str, Any]], a: int, b: int
) -> None:
    """Audit every layer's exported coordinates against its frozen records."""
    candle = next(t for t in fig.data if t.type == "candlestick")
    assert list(candle.x) == list(range(b - a))
    for field in ("open", "high", "low", "close"):
        assert list(getattr(candle, field)) == [r[field] for r in raw[a:b]]
    for trace in fig.data:
        kind = trace.meta["kind"]
        if kind == "raw":
            continue
        if kind == "fx":
            rows = [
                r
                for r in clipped(data[kind], kind, a, b)
                if r["kind"] == trace.meta["side"]
            ]
            assert list(trace.x) == [r["anchor"] - a for r in rows] and list(
                trace.y
            ) == [r["price"] for r in rows]
        elif kind in ("bi", "xd", "tail"):
            rows = clipped(data.get(kind, []), kind, a, b)
            group = trace.meta["group"]
            if kind == "bi":
                rows = [r for r in rows if r["direction"] == group]
            elif group != "all":
                rows = [r for r in rows if r["status"] == group]
            x, y, custom = xy(rows, a)
            assert (
                list(trace.x) == x
                and list(trace.y) == y
                and list(trace.customdata) == custom
            )
        elif kind == "mk":
            rows = [
                r
                for r in clipped(data[kind], kind, a, b)
                if r["direction"] == trace.meta["direction"]
            ]
            x, y = [], []
            for r in rows:
                left, right = (
                    max(a, r["raw_start"]) - a - 0.42,
                    min(b, r["raw_stop"]) - a - 0.58,
                )
                x.extend([left, right, right, left, left, None])
                y.extend([r["low"], r["low"], r["high"], r["high"], r["low"], None])
            assert list(trace.x) == x and list(trace.y) == y


def write_png(
    rows: list[dict[str, Any]],
    dest: Path,
    title: str,
    delta: list[list[dict[str, Any]]] | None = None,
    compact: bool = False,
) -> None:
    """Render one, two, or four native033 panels with a shared price scale."""
    height = 7.6 if len(rows) == 1 else 12 if len(rows) <= 4 else 24
    fig, axes = plt.subplots(
        len(rows),
        1,
        figsize=(17, height),
        sharex=True,
        sharey=True,
        squeeze=False,
        layout="constrained",
    )
    for i, (ax, row) in enumerate(zip(axes[:, 0], rows, strict=True)):
        draw(ax, row, compact)
        if delta is not None:
            mark(ax, delta[i], row["start"], row["stop"])
    axes[-1, 0].set_xlabel("Original raw bar position (calendar gaps compressed)")
    fig.suptitle(title, fontsize=11)
    fig.savefig(dest, dpi=100)
    plt.close(fig)


def main() -> None:
    """Generate both complete, separately navigable presentation sets."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true")
    parser.add_argument("--overview-only", action="store_true")
    args = parser.parse_args()
    global OUT
    if args.sample:
        OUT = OUT / "sample"
    for path in (OUT / "figures", OUT / "ours", OUT / "kwx-comparison"):
        path.mkdir(parents=True, exist_ok=True)
    STYLE.ROOT = OUT / "figures"
    (OUT / "plotly.min.js").write_text(get_plotlyjs())
    sources = (
        [
            ROOT / "roundtrip/raw.csv",
            ROOT / "upstream.json.gz",
            ROOT / "kwx-normalized.json.gz",
        ]
        + [ROOT / f"bi-{bm}.json.gz" for bm in ("strong", "weak")]
        + [ROOT / f"bi-{bm}_xd-{xm}.json.gz" for bm, xm in MODES]
        + [Path("experiments/zhongshu033/render.py")]
    )
    hashes = {str(p): digest(p) for p in sources}
    with (ROOT / "roundtrip/raw.csv").open() as stream:
        raw = list(csv.DictReader(stream))
    for r in raw:
        for field in ("open", "high", "low", "close", "volume"):
            r[field] = float(r[field])
    upstream, kwx = read("upstream.json.gz"), read("kwx-normalized.json.gz")
    own = {}
    for bm, xm in MODES:
        key = f"bi-{bm}_xd-{xm}"
        pens, result = read(f"bi-{bm}.json.gz")["records"], read(f"{key}.json.gz")
        tail = [
            {
                "id": i,
                "start_raw": pens[a]["start_raw"],
                "end_raw": pens[b - 1]["end_raw"],
                "start_price": pens[a]["start_price"],
                "end_price": pens[b - 1]["end_price"],
            }
            for i, (a, b) in enumerate(result["tail"])
        ]
        own[key] = {
            "mk": upstream["mk"],
            "fx": upstream["fx"],
            "bi": pens,
            "xd": result["records"],
            "tail": tail,
        }
    all_spans = spans(len(raw))
    previous = (
        json.loads((OUT / "manifest.json").read_text()) if args.overview_only else []
    )
    if args.overview_only:
        all_spans = all_spans[:1]
    if args.sample:
        all_spans = [all_spans[1]]
    manifest = []
    for wi, (window, a, b) in enumerate(all_spans):
        foreign_fig = figure(raw, kwx, "KWX", a, b)
        check(foreign_fig, kwx, raw, a, b)
        foreign_row = row_for(
            foreign_fig, f"kwx-{window}", "KWX | XD215 confirmed +2 provisional", a, b
        )
        native_rows, paired_rows, paired_delta = [], [], []
        for bm, xm in MODES:
            key = f"bi-{bm}_xd-{xm}"
            data = own[key]
            fig = figure(raw, data, "Ours", a, b)
            title = f"Memo034 | {key} | {window} | raw[{a}:{b})"
            fig.update_layout(title=title)
            check(fig, data, raw, a, b)
            row = row_for(
                fig, f"{key}-{window}", f"Ours | {key} | XD{len(data['xd'])}", a, b
            )
            native_rows.append(row)
            native_folder, compare_folder = (
                OUT / "ours" / key,
                OUT / "kwx-comparison" / key,
            )
            native_folder.mkdir(exist_ok=True)
            compare_folder.mkdir(exist_ok=True)
            fig.write_html(
                native_folder / f"{window}.html", include_plotlyjs="../../plotly.min.js"
            )
            write_png(
                [row],
                native_folder / f"{window}.png",
                title
                + " | raw + merged + all FX + Bi + XD; purple XD; gray candidate tail",
            )
            ours_delta, foreign_delta = unmatched(
                data["xd"], kwx["xd"], a, b
            ), unmatched(kwx["xd"], data["xd"], a, b)
            pair = paired(
                fig,
                foreign_fig,
                ours_delta,
                foreign_delta,
                a,
                b,
                title + " | top: ours; bottom: KWX; black x: unmatched XD endpoints",
            )
            pair.write_html(
                compare_folder / f"{window}.html",
                include_plotlyjs="../../plotly.min.js",
            )
            # Pairing must preserve each base trace exactly; only axes are reassigned.
            originals = list(fig.data) + [None] + list(foreign_fig.data) + [None]
            for actual, expected in zip(pair.data, originals, strict=True):
                if expected is None:
                    continue
                for field in ("x", "y", "open", "high", "low", "close"):
                    if hasattr(expected, field):
                        assert getattr(actual, field) == getattr(expected, field)
            write_png(
                [row, foreign_row],
                compare_folder / f"{window}.png",
                title + " | top: ours; bottom: KWX; black x: unmatched XD endpoints",
                [ours_delta, foreign_delta],
            )
            paired_rows.extend([row, foreign_row])
            paired_delta.extend([ours_delta, foreign_delta])
            manifest.append(
                {
                    "mode": key,
                    "window": window,
                    "start": a,
                    "stop": b,
                    "native": f"ours/{key}/{window}",
                    "comparison": f"kwx-comparison/{key}/{window}",
                    "figure": row["figure"],
                    "kwx_figure": foreign_row["figure"],
                    "only_ours_ids": [r["id"] for r in ours_delta],
                    "only_kwx_ids": [r["id"] for r in foreign_delta],
                }
            )
        write_png(
            native_rows,
            OUT / "ours" / f"four-modes-{window}.png",
            f"Memo034 | {window} | raw[{a}:{b}) | 033 overlay style; default weak/weak at bottom",
            compact=True,
        )
        if window == "overview":
            write_png(
                paired_rows,
                OUT / "kwx-comparison/four-modes-overview.png",
                "Memo034 | four pairs: ours above KWX | default weak/weak last | black x: unmatched XD endpoints",
                paired_delta,
                compact=True,
            )
        if wi % 10 == 0:
            print(window, wi + 1, "/", len(all_spans), flush=True)
        (OUT / "manifest.json").write_text(json.dumps(manifest))
    if args.overview_only:
        updates = {(row["mode"], row["window"]): row for row in manifest}
        manifest = [updates.get((row["mode"], row["window"]), row) for row in previous]
        all_spans = spans(len(raw))
        (OUT / "manifest.json").write_text(json.dumps(manifest))
    for collection in ("ours", "kwx-comparison"):
        windows_html = []
        for window, a, b in all_spans:
            links = "".join(
                f'<a href="bi-{bm}_xd-{xm}/{window}.html">Bi {bm} / XD {xm}</a> · <a href="bi-{bm}_xd-{xm}/{window}.png">PNG</a><br>'
                for bm, xm in MODES
            )
            strip = (
                f'<a href="four-modes-{window}.png">Four-mode PNG</a><br>'
                if collection == "ours"
                else (
                    '<a href="four-modes-overview.png">All four paired modes PNG</a><br>'
                    if window == "overview"
                    else ""
                )
            )
            windows_html.append(f"<h2>{window} — raw [{a},{b})</h2>{strip}{links}")
        (OUT / collection / "index.html").write_text(
            '<!doctype html><meta charset="utf-8"><style>body{font:16px system-ui;max-width:1100px;margin:30px auto}a{color:#4338ca}h2{margin-top:30px}</style>'
            + f"<h1>Memo034 — {collection}</h1><p>033 overlay style: raw candles + merged ranges + every FX + Bi + XD. 200 bars / 20 overlap. Purple: native XD; amber: KWX XD; gray dashed: native candidate; amber dashed: KWX provisional. Black x in paired charts marks unmatched XD endpoints. Native and KWX confirmation policies differ. Scope: raw Kline through Xianduan.</p>"
            + '<p><a href="bi-weak_xd-weak/page-001.html">Default weak/weak: first window</a> · <a href="bi-weak_xd-weak/overview.html">Default overview</a></p>'
            + "".join(windows_html)
        )
    (OUT / "index.html").write_text(
        '<!doctype html><meta charset="utf-8"><h1>Memo034 — two viewing sets</h1><p><a href="ours/index.html">Our results — memo033 overlay style</a></p><p><a href="kwx-comparison/index.html">Separate paired comparison with KWX</a></p><p>Full frozen results reused; no recognition or DP recalculation. Every detail window uses true global endpoints. Default weak/weak is last.</p>'
    )
    coverage: dict[str, set[int]] = {key: set() for key in own}
    for row in manifest:
        if row["window"] != "overview":
            coverage[row["mode"]].update(range(row["start"], row["stop"]))
        for base in (row["native"], row["comparison"]):
            assert (OUT / f"{base}.html").is_file()
            with Image.open(OUT / f"{base}.png") as image:
                image.verify()
    if not args.sample:
        assert all(points == set(range(len(raw))) for points in coverage.values())
    assert all(digest(Path(path)) == value for path, value in hashes.items())
    (OUT / "audit.json").write_text(
        json.dumps(
            {
                "native_figures": len(manifest),
                "paired_figures": len(manifest),
                "four_mode_native_strips": len(all_spans),
                "full_raw_coverage": {k: len(v) for k, v in coverage.items()},
                "every_layer_coordinates": "PASS",
                "paired_coordinates_unchanged": "PASS",
                "png_files": "PASS",
                "frozen_inputs_unchanged": hashes,
                "sample_only": args.sample,
            },
            indent=2,
        )
    )
    print("complete", len(manifest), "native and", len(manifest), "paired", flush=True)


if __name__ == "__main__":
    main()
