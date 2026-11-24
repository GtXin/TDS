# 线段新数据验证

## 000 — Scope
Use KWX’s master table to recalculate and plot Xianduan with our Python implementation, then compare results at each level with KWX’s existing results. Use the table’s raw OHLCV columns as calculation inputs; retain KWX’s calculated features as comparison results. Differences must be investigated before being classified as errors.

Execution was authorized on 2026-11-23. Keep production Python files unchanged; use an independent adapter and experiment scripts. The user also authorized increasing runtime recursion and state limits.

## 001 — Data and validation scope
Use KWX’s 44,375-row, 1-minute dataset for `dce:KQ.m@jm`, covering 2026-04-27 05:32 through 2026-11-09 05:36 UTC. Validate the pipeline from raw Klines through merged Klines, Fenxing, Bi, and Xianduan.

The input package is described in KWX004.[1] Its files are:

| File | Purpose |
|---|---|
| [ChanTable.csv](../../artifacts/mas/cc-chantable-20261111-134106-27c20343/ChanTable.csv) | Master table containing raw market data and KWX feature mappings |
| [context.csv](../../artifacts/mas/cc-chantable-20261111-134106-27c20343/context.csv) | Source, configuration, and selected-series metadata |
| [features.json](../../artifacts/mas/cc-chantable-20261111-134106-27c20343/features.json) | KWX feature records for comparison |
| [cc_native_snapshot.json](../../artifacts/mas/cc-chantable-20261111-134106-27c20343/cc_native_snapshot.json) | Preserved CC results for tracing differences |
| [import_report.json](../../artifacts/mas/cc-chantable-20261111-134106-27c20343/import_report.json) | Import mappings and diagnostics |
| [verification.json](../../artifacts/mas/cc-chantable-20261111-134106-27c20343/verification.json) | Published verification receipt and file hashes |
| [comparison.json](../../artifacts/mas/cc-chantable-20261111-134106-27c20343/comparison.json) | Existing batch comparison evidence |

The original standalone `klines.csv` was outside the published package; use the raw columns preserved in the master table. Keep source files unchanged. Our Bi and Xianduan calculations follow memo029 and memo030, with implementation interfaces documented in memo028 and memo031.[2–5]

## 002 — Configuration and execution plan
### 002.a — Load the master table and check compatibility
1. Record input hashes, code and algorithm versions, source metadata, and selected KWX series.
2. Check schema and Chan-object compatibility: timestamps and timezones, ordering, IDs versus sequence positions, endpoint and source mappings, missing values, and unavailable feature groups.
3. Check read/write round trips for the table and companion data, including preservation of raw values, metadata, and feature mappings. Record unsupported fields or formats explicitly.

### 002.b — Recalculate and plot
1. Starting from the raw Kline columns, calculate merged Klines, Fenxing, Bi, and Xianduan using our Python implementation. Record the effective configuration for all four combinations of Bi strong/weak and Xianduan strong/weak.
2. Save plots for each level and overall views for all four combinations. Include full-range overviews and detailed windows covering the entire dataset; check window coverage and cross-window endpoints.
3. Save generated outputs under a separate run directory in `artifacts/mas/`, with commands, configuration, and an index linking results and charts.

### 002.c — Compare results and visualize differences
1. Compare raw values, then calculated structures at each level using source positions, timestamps, prices, and membership mappings rather than assuming IDs are shared. Report counts, endpoints, confirmation states, and uncovered ranges where applicable.
2. Classify differences as input, rule, implementation, or plotting differences. Keep unresolved cases explicit; a difference from KWX alone does not establish an error in either implementation.
3. Summarize differences by level and configuration, and highlight their locations in comparison charts. Link each finding to its source records and evidence.

## 003 — Execution log and result updates
**Status:** Completed on 2026-11-23 for the full fixed snapshot. Production Python files, source data, and memo029/030 are unchanged. Independent experiment scripts and runtime-limit overrides were used.[6]

### 003.a — Input and compatibility checks → 002.a

| Check | Result |
|---|---|
| Raw input | All 44,375 rows match the native CC archive: timestamps, instrument, source, indices, and OHLCV. UTC ordering and raw indices pass. |
| Master-table mappings | All 1,819,375 cells across 41 columns checked, including 1,375,625 feature/unavailable cells. Six selected groups' IDs, markers, direction/kind/bounds, and unavailable `NA` values agree with the sidecars. |
| Direct feature import | Unsupported: KWX004 uses an external `features.json` and `feature_path`; this checkout restores native objects through versioned `chanlab.*_features.*` context entries. The 41-column header itself matches. |
| Adapter | Exports a native raw ChanTable, retaining original context under `memo034.kwx_source_context` and archiving all foreign objects separately. Native features are recalculated from raw data; foreign confirmation states are not relabelled as native states. |
| Read/write checks | Raw-domain, native raw table, foreign CSV/JSON, and all four recalculated native feature tables round-trip successfully. Native raw values, XD records, traces, and tails remain equal. |
| Endpoint conventions | KWX structural timestamps differ from mapped price anchors in 622 Bi and 62 XD records. Both are retained; geometry comparisons use mapped price anchors. |

Evidence: [adapter report](../../artifacts/mas/xianduan-newdata/run034/adapted/adapter-report.json), [compatibility](../../artifacts/mas/xianduan-newdata/run034/compatibility.json), [independent validation](../../artifacts/mas/xianduan-newdata/run034/validation.json), [final native-export checks](../../artifacts/mas/xianduan-newdata/run034/final-summary.json).

### 003.b — Recalculation and plots → 002.b
Full input: **44,375 raw Klines → 21,424 merged Klines → 11,184 Fenxing**. Merged initialization is `UP`; FX anchor policy is `FIRST`. Bi weak/strong use merged-center gaps 3/4; Xianduan weak/strong are independent settings.

| Bi | XD | Bi count | Confirmed XD | DP records / budget | Observed derive seconds | Plots |
|---|---|---:|---:|---:|---:|---|
| strong | strong | 1,862 | 181 | ≤40,000,000 / 40,000,000 | 473.9 | [Ours](../../artifacts/mas/xianduan-newdata/run034/view033/ours/bi-strong_xd-strong/overview.html) · [KWX](../../artifacts/mas/xianduan-newdata/run034/view033/kwx-comparison/bi-strong_xd-strong/overview.html) |
| strong | weak | 1,862 | 208 | 48,125,584 / 200,000,000 | 694.4 | [Ours](../../artifacts/mas/xianduan-newdata/run034/view033/ours/bi-strong_xd-weak/overview.html) · [KWX](../../artifacts/mas/xianduan-newdata/run034/view033/kwx-comparison/bi-strong_xd-weak/overview.html) |
| weak | strong | 2,587 | 247 | 84,644,418 / 200,000,000 | 1985.0 | [Ours](../../artifacts/mas/xianduan-newdata/run034/view033/ours/bi-weak_xd-strong/overview.html) · [KWX](../../artifacts/mas/xianduan-newdata/run034/view033/kwx-comparison/bi-weak_xd-strong/overview.html) |
| weak | weak | 2,587 | 288 | 132,039,206 / 200,000,000 | 2200.2 | [Ours](../../artifacts/mas/xianduan-newdata/run034/view033/ours/bi-weak_xd-weak/overview.html) · [KWX](../../artifacts/mas/xianduan-newdata/run034/view033/kwx-comparison/bi-weak_xd-weak/overview.html) |

The default is **weak Bi / weak XD**. Counts exclude actual candidate tails. The preferred viewing atlases now follow memo033: raw candles, merged ranges, every FX, Bi and XD on one price axis. Each of the two sets has **992 PNG/HTML pairs**: four modes × (one overview +247 detail windows), with200-bar windows and20-bar overlap. Native four-mode strips and a separate paired KWX overview are provided. Initial diagnostic charts remain available as historical evidence; all frozen endpoints and result counts are unchanged.

[Our results — 033 style](../../artifacts/mas/xianduan-newdata/run034/view033/ours/index.html) · [Separate KWX comparison atlas](../../artifacts/mas/xianduan-newdata/run034/view033/kwx-comparison/index.html)

![Our four-mode overlay — 033 style](memoWX_034_xiamduan_newData/view033-ours-overview.png)

Shared price and raw-position scales; weak/weak is last. This first set contains our results only: red/green candles and directional Bi, translucent merged ranges, FX markers, purple confirmed XD and gray dashed candidate tails. All FX remain in the overview; their markers are smaller so XD lines remain visible.

Initial recursion and 6,000,000-record limits failed on this input; three modes also exceeded 40,000,000 records. Authorized retries used recursion limit 20,000 and a 200,000,000-record budget. A weak/weak memory observation reached 32.9G footprint on a 24 GiB host, causing extensive paging; the final two runs were temporarily serialized without losing progress. Reported times are single wall-clock observations, including concurrent scheduling and a roughly 500-second pause in weak/strong, not controlled benchmark medians. See [runtime records](../../artifacts/mas/xianduan-newdata/run034/README.md#runtime-and-resource-limits).

### 003.c — Comparison and difference summary → 002.c

| Level | Comparison | Classification |
|---|---|---|
| Raw Kline | All source values equal | Input consistency passes |
| Merged Kline | All 21,424 raw spans and price bounds equal; only the first direction differs (`None` versus `down`) | Initialization convention |
| Fenxing | All 11,184 windows, anchors, kinds, and prices equal | Geometry equal; confirmation policies differ |
| Strong Bi | 1,862 versus KWX 1,802; 1,714 exact geometric matches | Eligibility and route-selection differences |
| Weak Bi | 2,587 versus KWX 1,802; 1,390 exact geometric matches | Eligibility and route-selection differences |

Independent checks find 6 KWX Bi that fail our full-interval extreme condition; strong mode additionally finds 4 center-distance failures. These establish different rule contracts, not errors under KWX's own configuration. Individual remaining route-choice causes are not fully isolated.

KWX's XD pool has **215 confirmed and 2 provisional** records. Our counts below contain confirmed records only; native tails are separate. Matches compare raw anchors, prices, and direction, not IDs or equality of internal Bi memberships/proofs.

| Bi / XD | Our confirmed XD | Geometry matches with KWX pool | Only ours | Only KWX |
|---|---:|---:|---:|---:|
| strong / strong | 181 | 103 | 78 | 114 |
| strong / weak | 208 | 109 | 99 | 108 |
| weak / strong | 247 | 75 | 172 | 142 |
| weak / weak | 288 | 95 | 193 | 122 |

All matched XD geometries are labelled confirmed by both implementations. XD differences can inherit different Bi routes as well as different XD rules; this run does not attribute every difference solely to the XD algorithm. No plotting-coordinate discrepancy was found in the saved HTML audits.

Evidence: [comparison summary](../../artifacts/mas/xianduan-newdata/run034/comparison-summary.json), [complete difference records](../../artifacts/mas/xianduan-newdata/run034/differences.json.gz), [KWX Bi checked against native rules](../../artifacts/mas/xianduan-newdata/run034/kwx-bi-native-rule-check.json.gz).

![Default tail review — 033 style](memoWX_034_xiamduan_newData/view033-ours-tail.png)

This tail-review window shows the confirmed prefix, candidate tail, and remaining undecided raw range; these are not missing input bars. The separate KWX set uses our overlay above KWX on the same scales, with black x marking visible endpoints of unmatched XD geometries.

![Separate KWX comparison — first window](memoWX_034_xiamduan_newData/view033-kwx-first.png)

### 003.d — Completion status

| Check | Outcome |
|---|---|
| Source data and provenance | Published receipt hashes and all protected input/spec hashes pass |
| Independent geometry | Full merge and all fractal windows pass; 4,449 distinct selected Bi pairs and 924 confirmed XD adjacency bindings checked; 928 XD shapes including tails pass |
| Persistence | Four native table/context exports reload with exact raw data, XD records, traces, tails, and namespaced source context |
| Regression and tools | 522 existing tests; 7 experiment tests; strict mypy on 11 scripts; Black and Ruff pass |
| Chart audit | 492 four-mode pairs, 236 upstream pairs, and the four-mode overview pass saved-coordinate/file checks; all detail windows cover the full raw dataset |
| Visual review | Sampled four native contact sheets and four upstream contact sheets; reviewed each mode's final window and the four-mode overview at full size. Not every page was manually inspected |
| Production preservation | `src/chanlab/` equals baseline `093ba2b`; memo029/030 and the original data package remain unchanged |
| Next action | User review of differences; any format unification or algorithm optimization is separate work |

[Chart audit](../../artifacts/mas/xianduan-newdata/run034/chart-audit.json) · [Visual review](../../artifacts/mas/xianduan-newdata/run034/visual-review.json) · [Environment](../../artifacts/mas/xianduan-newdata/run034/environment.json) · [Execution task](../../mas/tasks/20261123-memo034-newdata.md)

### 003.e — Viewing redraw following memo033
The two independent atlases are complete:992 native overlay pairs and992 paired KWX comparison pairs, plus248 native four-mode strips and one all-mode paired PNG. Saved layers, paired axes, difference endpoints, PNG files and full raw coverage pass. Start/middle/end samples and the overview/tail views were visually checked; not every page was manually reviewed. This is a presentation-only update, using the existing033 renderer with denser-overview marker sizing; computed results and production code are unchanged.[7]

[Saved chart audit](../../artifacts/mas/xianduan-newdata/run034/view033/saved-audit.json) · [Visual review](../../artifacts/mas/xianduan-newdata/run034/view033/visual-review.json) · [Original diagnostic atlas](../../artifacts/mas/xianduan-newdata/run034/charts/index.html)

## 004 — 问题与待确认项
- The master header is shared, but feature-sidecar protocols and object/status contracts are not unified. This adapter supplies native raw input and preserves foreign results for comparison; it does not make all foreign feature objects native instances.
- Larger runtime limits apply only to this experiment. Production defaults remain unchanged; reproduce through the recorded runner. State storage and paging are material performance limits on this input.
- Bi/XD differences remain under their respective frozen rules. Per-case causal isolation and original-theory completeness were not established by this comparison.

## 005 — 结论与下一步
Full-data adaptation, four-mode recalculation, persistence checks, comparison records, and plots are complete. Raw data, merged price/range geometry, and all fractals agree with KWX; Bi and XD differences are recorded with status and rule boundaries preserved. Review the difference atlas before deciding whether to unify exchange formats or optimize the current implementation.

## References
[1] [KWX004 — CC data import and ChanTable conversion](memoKWX_004_CCToChanTable.md)

[2] [Memo029 — Bi algorithm](memoWX_029_Chan_bi.md)

[3] [Memo030 — Xianduan algorithm](memoWX_030_Chan_xianduan.md)

[4] [Memo028 — Bi implementation](memoWX_028_biFamily.md)

[5] [Memo031 — Xianduan implementation](memoWX_031_xianduanFamily.md)

[6] [Memo034 run report and reproduction commands](../../artifacts/mas/xianduan-newdata/run034/README.md)

[7] [033-style viewing report and reproduction](../../artifacts/mas/xianduan-newdata/run034/view033/README.md)
