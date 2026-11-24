# Memo034 — memo033-style viewing atlases

Presentation-only redraw of the completed44,375-bar run. Frozen result counts remain181/208/247/288. No algorithm recognition or DP recalculation; production code, original data, computed results and memo033 files are unchanged.

- [Our results](ours/index.html): raw candles, merged ranges, every visible FX, directional Bi and purple confirmed XD on one price axis; gray dashed actual candidate tails. Four-mode native strips place weak/weak last.
- [Separate KWX comparisons](kwx-comparison/index.html): our overlay above KWX's overlay, identical raw and price scales; orange KWX XD, dashed provisional XD; black x at visible endpoints of nonmatching XD geometries. Status and internal-proof equivalence are not implied by geometry matches.

Each set contains992 PNG/HTML pairs:248 views per mode (one full overview and247 detail windows),200 bars with20 overlap. There are248 native four-mode PNG strips and one eight-panel paired overview. Scope remains raw Kline through Xianduan. Header XD counts are full-snapshot totals, not per-window IDs.

The existing033 static renderer is imported and its output root changed only in the running experiment. Overview FX markers are smaller, with XD lines on top to keep44,375-bar overviews readable; every FX is retained. Detail labels and200-bar layout follow033. The HTML and PNG use the same frozen coordinates; windows clip true endpoints and never re-solve a route.

## Verification
`saved-audit.json` checks actual saved HTML, cached native/KWX geometry, original OHLC, all MK/FX/Bi/XD/tail coordinates, paired axes, unmatched endpoint markers and PNG dimensions. Each mode's detail windows cover all44,375 raw positions. Maximum file size is recorded and below100MiB.

Visual review: first-window samples, four contact sheets covering12 native and12 paired start/middle/end pages across the modes, native four-mode overview, eight-panel comparison overview, a full-size middle comparison and the default tail-review window. This is sampled review, not manual inspection of every image. Dense labels can be enlarged in HTML. The last95-bar window lies beyond the default candidate tail and correctly has raw/FX/Bi without XD; page246 shows the confirmed-to-candidate transition.

## Reproduction
From repository root, using the plotting environment recorded in the parent run:

```bash
PYTHONPATH=src:.:experiments/xianduan034 MPLCONFIGDIR=/private/tmp/tds-memo034-mpl /private/tmp/tds-memo034-venv/bin/python experiments/xianduan034/view033.py
PYTHONPATH=src:.:experiments/xianduan034 MPLCONFIGDIR=/private/tmp/tds-memo034-mpl /private/tmp/tds-memo034-venv/bin/python experiments/xianduan034/audit_view033.py
```

`--sample` writes a separate first-window preview. `--overview-only` refreshes overviews while retaining the complete manifest and detail pages. Frozen input and033 renderer hashes are in `audit.json`; presentation code hashes and final navigation checks are in `final-checks.json`.

## Sharp enlarged views
All992 native views now include SVG links in the native atlas: vector candles, lines, markers and searchable text, with no embedded raster images. Each four-mode view also has a vector HTML page embedding the four SVG panels (248 pages), keeping weak/weak last. Use browser zoom or open the individual SVG. Existing PNGs remain previews; full-overview density is unchanged. A5100×2280 first-window PNG is provided at `ours/bi-weak_xd-weak/page-001-300dpi.png`. Exporter: `experiments/xianduan034/vector033.py`; checks: `vector-audit.json`. Reuse the reproduction environment above to run the exporter; no calculation is repeated.
