# Memo034 — KWX full-data recalculation

Status: complete. Production Python files and specifications are unchanged.

Preferred viewing: [our033-style overlay atlas](view033/ours/index.html) and [separate KWX comparison atlas](view033/kwx-comparison/index.html). These redraw the frozen results without recalculating algorithms; original diagnostic charts remain below as evidence.

## Results
Input: `artifacts/mas/cc-chantable-20261111-134106-27c20343/`, `dce:KQ.m@jm`, 1 minute, 44,375 rows, UTC 2026-04-27 05:32 to 2026-11-09 05:36.

44,375 raw Klines → 21,424 merged Klines → 11,184 Fenxing.

| Bi mode | XD mode | Bi | Confirmed XD | Geometry matches with KWX's 217-record pool |
|---|---|---:|---:|---:|
| strong | strong | 1,862 | 181 | 103 |
| strong | weak | 1,862 | 208 | 109 |
| weak | strong | 2,587 | 247 | 75 |
| weak | weak | 2,587 | 288 | 95 |

Default: weak/weak. Native counts exclude candidate tails. KWX's pool has 215 confirmed and 2 provisional records; matching geometries are all confirmed by both. See [four-mode chart index](charts/index.html), [interactive overview](charts/comparison-four-modes.html), [PNG overview](charts/comparison-four-modes.png) and `comparison-summary.json`.

## Inputs and adapter
The 41-column header matches. Persistence protocols differ: KWX004 uses external `features.json` through `feature_path`; this checkout restores native objects through versioned `chanlab.*_features.*` context entries. A direct native read rejects populated columns without registered objects.

`experiments/xianduan034/adapter.py` exports a native **raw input** table in `adapted/`, with original context namespaced under `memo034.kwx_source_context`. All foreign objects, including higher levels, remain in lossless semantic JSON archives. Foreign result versions, selections and confirmation states are not presented as native results. Native feature columns start as NA and are then calculated from raw data.

KWX structural timestamps differ from mapped price anchors in 622 Bi and 62 XD records. Both coordinate domains are preserved; geometry comparisons use mapped price anchors. IDs are not assumed to be shared. The initial assertion equating structural timestamps with price anchors was corrected; final comparisons supersede that early attempt.

## Checks and comparison boundaries
- All 44,375 raw rows match CC's native archive; all 1,819,375 master cells checked against raw/feature/unavailable contracts, with no differences.
- Native raw, foreign CSV/JSON and all four native table/context round trips pass. `final-summary.json` verifies raw values, XD records, traces, tails and namespaced provenance after compressed export/reload.
- Independent full merge and complete three-window FX scans pass. All 4,449 selected Bi pairs pass; 924 confirmed XD successor bindings and 928 shapes including candidates pass.
- All merged price bounds/raw spans agree; only the first direction differs (`None` / `down`). All 11,184 fractals agree geometrically. Native MK/FX/Bi confirmation is intentionally undefined, unlike KWX's labels.
- Strong Bi: 1,714 geometric matches, 148 only ours, 88 only KWX. Weak Bi: 1,390 matches, 1,197 only ours, 412 only KWX. Six KWX pairs violate native whole-interval extrema; strong mode additionally finds four distance violations. This is a native-rule comparison, not a judgement under KWX's own rules.
- XD differences include upstream Bi-route and XD-rule effects; individual causes are not fully isolated. Geometry matches do not assert equal internal members or proofs. Original-theory completeness was not established here.
- Production regression: 522 passed. Experiment tests: 7 passed. Strict mypy on 11 scripts, Black and Ruff pass. Production source equals baseline `093ba2b`; source data and memo029/030 hashes are unchanged.

## Charts and audits
Four-mode atlas: 492 PNG/HTML pairs. Each mode includes one full five-panel overview, 117 overlapping 400-bar detail windows (20-bar overlap), and five individual level overviews. Separate upstream atlases contain 236 pairs. The four-mode compact overview adds one PNG/HTML pair.

Every saved HTML array and window coverage is audited against full-snapshot source coordinates. PNG files are verified; no window is recomputed. Blue=ours, orange dashed=KWX, red=unmatched native geometry, gray dashed=native candidate tail. Source styling does not equate confirmation policies. Full raw interactive overviews use close; static overviews also show the high/low envelope; detail windows show OHLC candles.

Visual review is sampled: four native and four upstream contact sheets, all four final windows, and the compact overview. This is not a claim that every page was manually inspected. See `chart-audit.json`, `visual-review.json`, and the two chart manifests.

## Runtime and resource limits
Initial recursion depth and 6,000,000-record limits failed. Three modes also exceeded 40,000,000 records. Per user instruction, independent runners set recursion to 20,000 and retry budgets to 200,000,000 without changing production code or selection semantics.

| Bi / XD | Initial states | Stored DP records, including updates | Budget | Observed derive seconds |
|---|---:|---:|---:|---:|
| strong / strong | 10,226,747 | ≤40,000,000 | 40,000,000 | 473.9 |
| strong / weak | 12,814,090 | 48,125,584 | 200,000,000 | 694.4 |
| weak / strong | 24,469,395 | 84,644,418 | 200,000,000 | 1985.0 |
| weak / weak | 30,715,773 | 132,039,206 | 200,000,000 | 2200.2 |

Times are single wall-clock observations with instrumentation/concurrent execution. Weak/strong includes the roughly 500-second pause in `scheduling.json`; these are not controlled benchmark medians. A read-only observation found a 32.9G weak/weak footprint, mostly swapped, on a 24 GiB host. The final two runs were temporarily serialized; both were resumed/completed. `ru_maxrss` measures resident memory, not total allocated/swapped footprint.

Evidence: initial recursion/budget failure logs, `state-space.json`, retry logs/metrics, `memory-observation.json`, `scheduling.json`, `environment.json` and `final-summary.json`. A read-only profiler could not obtain the process stack without administrator credentials; no password was requested. A concurrent intermediate-file read/write race during plotting was corrected using atomic replacement and the charts were rerun; see `chart-read-race.txt`.

## Reproduction
Use Python 3.11, existing production imports, and a **new output directory** to avoid mixing attempts with completed evidence:

```bash
export PYTHONPATH=src:experiments/xianduan034
export MEMO034_RUN_ROOT=artifacts/mas/xianduan-newdata/reproduce-034
.venv/bin/python experiments/xianduan034/adapter.py
MEMO034_STATE_LIMIT=200000000 .venv/bin/python experiments/xianduan034/run.py
.venv/bin/python experiments/xianduan034/finalize.py
.venv/bin/python experiments/xianduan034/compare.py
.venv/bin/python experiments/xianduan034/validate.py
```

For a failed individual mode, retain its initial evidence and run, for example:

```bash
MEMO034_BI=weak MEMO034_XD=weak MEMO034_STATE_LIMIT=200000000 .venv/bin/python experiments/xianduan034/retry.py
```

Render using a Python environment with the versions in `environment.json` (Plotly, Matplotlib, Pillow), plus pytest/mypy/Black/Ruff for checks. The actual temporary environment is `/private/tmp/tds-memo034-venv`; project dependency files are unchanged.

```bash
MPLCONFIGDIR=/private/tmp/tds-memo034-mpl /private/tmp/tds-memo034-venv/bin/python experiments/xianduan034/upstream_atlas.py
MPLCONFIGDIR=/private/tmp/tds-memo034-mpl /private/tmp/tds-memo034-venv/bin/python experiments/xianduan034/charts.py
MPLCONFIGDIR=/private/tmp/tds-memo034-mpl /private/tmp/tds-memo034-venv/bin/python experiments/xianduan034/audit.py
```

Each completed mode's native `table.csv.gz` and `context.csv.gz` are lossless gzip files. Decompress both into a temporary directory before `ChanTable.read_csv`. Default production limits remain unchanged; the runtime overrides live only in these experiment runners.
