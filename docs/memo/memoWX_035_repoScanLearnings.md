# TDS: A Memo-First Pipeline for Chan Theory

## 000 — Background
A reader of this repository needs to know what the code computes, in what order, and how far each result can be trusted. The README still describes an empty scaffold and the project memory holds 69KB of history, so neither one answers that directly. We record here what a full reading of the repository found on 2026-12-09, at commit 6a3ba99. TDS turns raw bars into Chan theory structures through a chain of six parts: raw bars, merged bars, fractals, strokes, segments and centers. Each part is a pair of immutable classes that keeps its exact source and a trace of every decision, forming a chain that can be replayed from the raw bars. Each part is specified in a memo before it is coded, and each result is checked against an independent reference and against real data. The results are correct for a fixed snapshot as long as the rules in the memos are the intended rules. The pipeline does not run incrementally, and the parts after centers are not written. This memo covers the code under `src/chanlab/`, the tests, the experiments, the memos, the task records and the generated evidence.

## 001 — Pipeline
Chan theory defines each structure on top of the one before it [1]. A stroke is drawn between fractals, a fractal is read from merged bars, and a merged bar is built from raw bars. An error in one part is carried into every part after it without any sign.

To keep an error from passing silently, each part is written as a record class and a series class with the same six members [2]. A series holds its `source_series`, which is the exact upstream object and not a copy, its records, its `config`, a `rule_tree_ref` naming the memo rules, a `trace` of decisions and a `trace_by_point` mapping from each record to its decisions. A series cannot be built in an invalid state, since construction calls `validate()`, and `validate()` recomputes the result from the source and compares.

Every series is computed from the whole input at once. We call this a fixed snapshot. A new bar means a new snapshot and a full recomputation, and no result from one snapshot is patched into the next.

The steps to compute one snapshot are as follows:

1. Raw bars are read from a CSV file into a `KlineTSeries`.
2. Adjacent raw bars that contain one another are merged into a `MergedKlineSeries`.
3. Every window of three merged bars is classified, and the tops and bottoms form a `FenxingSeries`.
4. A route of strokes through the fractals is selected by dynamic programming into a `BiSeries`.
5. Segments are selected from the strokes and confirmed by the segments that follow them, giving a `XianduanSeries`.
6. Centers are scanned from the confirmed segments into a `ZhongshuSeries`.

## 002 — Raw Bars
A raw bar is one `Kline` with nine fields: symbol, period, source, timestamp, open, high, low, close and volume [3]. The timestamp must be timezone-aware UTC, the prices must be finite with low at or below open and close and high at or above them, and the volume cannot be negative. A `KlineTSeries` accepts bars of one symbol and one period only, in strictly increasing time.

Indicators are kept out of both classes. A raw bar is never changed after it is read, so every later part can point back to a raw index and find the same values.

## 003 — Merged Bars
The problem with raw bars is that one bar often sits inside its neighbour, and such a pair has no direction. We define inclusion as either bar containing the other, with equal bounds counted as inclusion [4]. When a merged bar and the next raw bar are in inclusion, the pair is merged in the current direction, taking the higher high and the higher low when the direction is up and the lower high and the lower low when it is down. When they are not in inclusion, the merged bar is saved, and the raw bar starts a new merged bar whose direction is up if its high is higher.

Each merged bar records the half-open range of raw bars it covers. The ranges must partition the raw bars with no hole, and no two adjacent merged bars may be in inclusion, so a broken merge is rejected at construction.

A snapshot may open with a pair in inclusion before any direction exists. The memo does not pick one answer, so the code takes an `initialization` policy: `UP`, `DOWN`, `BOTH`, `OUTER` or `UNSET` [4]. `BOTH` computes the up and down results side by side and `UNSET` stops and returns the pending state. The experiments all use `UP`.

## 004 — Fractals
A fractal is a turning point read from three adjacent merged bars. The code compares the first bar with the second and the second with the third. If the direction goes up then down the window is a top at the high of the middle bar, and if it goes down then up the window is a bottom at its low [5].

Every window is examined and every decision is traced, including the windows that give no fractal. Windows overlap, so two fractals can share merged bars. No fractal is dropped at this stage, since choosing among fractals is the job of the strokes.

A merged bar can cover several raw bars, and more than one of them may touch the extreme price. The `anchor_tie` setting picks the first or the last of them as the raw anchor of the fractal, with `FIRST` as the default. On the 10,060-bar sample the two settings give different anchors for 542 fractals.

## 005 — Strokes
A stroke joins a top and a bottom, and most pairs of fractals do not qualify. A pair is accepted only if the two fractals are of opposite kinds, their middle bars are far enough apart, the top bar is higher than the bottom bar in both high and low, and no merged bar between them goes above the top or below the bottom [6]. The distance is 4 merged bars in `strong` mode and 3 in `weak` mode, and the code falls back to `weak` when no mode is given.

Many routes of connected strokes can pass these checks, and a scan from left to right can lock in an early choice that blocks every later stroke. The first two designs in this repository failed that way on real data and were withdrawn. The design in memo029 selects the route over the whole snapshot [6]. It takes the earliest fractal that can start any stroke, then the latest fractal that a route can reach, then the route with the most strokes to that end.

The selection is a dynamic program over fractal positions [7]. For each fractal it keeps the largest number of strokes that reaches it and the fractal before it on that route. A sparse table answers the range check between two fractals in constant time, so the cost is one check per pair of fractals. The merged bars before the first stroke and after the last are reported as unresolved ranges and are never forced into a stroke.

## 006 — Segments
A segment is an odd run of at least three strokes whose first three strokes overlap in price and whose end lies beyond its start in its own direction [8]. `strong` mode also requires the end to lie beyond the end of the first stroke. This mode is independent of the stroke distance mode, so there are four combinations.

The shape alone does not make a segment real. A segment is confirmed only when the strokes after it break it. The design in memo021 was judged unsuccessful by the user, and an early version of memo030 confirmed each segment from a certificate of its own that the selected route did not have to contain. In the current design, called XD030-E, a segment S is confirmed only through the actual segment T that follows it on the same route, and in one case through the segment U after T as well [8].

The evidence for a break is a certificate found in the feature sequence, which is the run of strokes against the direction of the segment after inclusion is removed [9]. There are three kinds: a turn with no gap, a turn with a gap that needs a second turn in the opposite feature sequence, and a direct break named `direct_071`. A second dynamic program then walks states of two adjacent segments and selects the route with the most confirmed segments, and among those the one with the latest confirmed end [10]. The last one or two segments on the route have no successor to confirm them, so they are kept apart as the tail.

The number of states grows quickly with the number of strokes. The selection carries a budget of 6,000,000 states and raises an error once the budget is passed. It never drops states quietly to stay under it.

## 007 — Centers
A center is the price range that three consecutive confirmed segments share. The scan takes the earliest such three, with the lower bound at the highest low and the upper bound at the lowest high, and a range of zero height is allowed [11]. The bounds are fixed once the center is formed.

A center ends when a segment leaves the range in its own direction and the next segment stays outside it. That next segment confirms the ending and may start the next center. If the snapshot ends first, the center is kept as open, with no confirmation time.

The left and right edges of the drawn rectangle are where the first and last segments cross the bounds, measured on the straight line between segment endpoints. If a line doesn't cross a bound, the center is kept and the missing edge is recorded as a diagnostic. No coordinate is invented to close the box. The rule set has no switches, and the result is labeled a segment-level center only, without any claim about recursive levels.

## 008 — Master Table
The six series are compact and each one indexes the series before it, which is hard for a person or another program to read. The `ChanTable` puts everything back on the raw time axis, one row per raw bar, in 41 fixed columns [2]. Ten columns hold the raw bar and 31 hold feature IDs, start and end markers, directions, kinds and bounds.

A series is registered on the table under a key, and its upstream series is registered with it if it is missing. The feature columns in the CSV file are a projection for reading. The full series travels in a companion context file, so a table that is written and read back restores the same objects, traces included.

Columns for parts that are not written yet must hold `NA`, and the table rejects anything else. This covers the movement, divergence and buy/sell point columns.

## 009 — Memos, Tasks and Evidence
Code written straight from a reading of Chan theory cannot be checked, since nobody can say afterwards which rule it meant to follow. In TDS the rule is written first. A concept memo gives the definition, an algorithm tree, a worked example, helper contracts and pseudocode, and a separate memo records the implementation and its checks. Memo015 specifies merged bars and memo026 implements them, and the same pairing holds for 019 and 027, 029 and 028, 030 and 031, 022 and 033.

An implementation memo may not change its concept memo. If the two disagree, the conflict goes to the user. Most of the work so far was done by Codex agents under `AGENTS.md`, and the user's decisions are the only source of rule changes.

Every unit of work has a task record in `mas/tasks/` stating the goal, the allowed changes, the checks actually run and the next action. Every repository change has a line in `logXW.md`. The generated charts and evidence files are kept in `artifacts/`, which holds about 12,900 files and 3.2GB of the 4.9GB checkout.

## 010 — Measurements
The test suite has 522 cases and passes in about 14 seconds when `PYTHONPATH=src` is set. Without it the tests cannot import `chanlab`, as `pyproject.toml` declares no package.

The pipeline was measured on two real datasets, with these counts...

| | 15-minute sample `dce:KQ.m@m` | 1-minute data `dce:KQ.m@jm` |
|---|---|---|
| Raw bars | 10,060 | 44,375 |
| Merged bars | 6,200 | 21,424 |
| Fractals | 3,027 | 11,184 |
| Strokes, strong / weak | 480 / 682 | 1,862 / 2,587 |
| Segments, strong strokes, strong / weak | 53 / 57 | 181 / 208 |
| Segments, weak strokes, strong / weak | 79 / 89 | 247 / 288 |
| Centers, same four orders | 8 / 8 / 11 / 14 | not computed |

The first column is the sample in `samples/chan_table/` [12]. The second is a master table supplied by KWX from the CC reference implementation, and memo034 compares our results with it level by level [13]. A difference from CC is recorded as a difference, not as an error on either side.

The 1-minute run shows the cost of segment selection. The weak strokes with weak segments combination produced 132,039,206 states, took 2,200 seconds and used 32.9GiB of memory on a machine with 24GiB. The budget was raised to 200,000,000 states in the experiment script only, and the production default is still 6,000,000.

## 011 — Limits
The pipeline works on a fixed snapshot. It has no incremental mode, no permanent confirmation and no resume from an earlier result, so a live feed would have to recompute everything on each bar.

Segment selection is still too expensive for long inputs, as the 1-minute run shows. Its coverage of the complex cases in the original lessons is not proven, and the project memory says so.

Movement types, divergence, buy/sell points and interval nesting exist as memos only. `src/chanlab/api/` and `web/` are empty, and the planned backend and website are not started.

The README still says application code is unselected. A reader who trusts it will miss about 3,500 lines of working algorithm code.

## 012 — Conclusion
We have described a pipeline that turns raw bars into merged bars, fractals, strokes, segments and centers, with each rule written in a memo before it is coded. We started with the problem that an error in one part passes silently into the next, and the answer in every part is the same: immutable records, an exact reference to the source, and a trace that validation replays. Strokes and segments are selected over the whole snapshot by dynamic programming, since local scans locked in choices that blocked the route. Every unresolved range is reported. No state is dropped quietly. The results on 10,060 and 44,375 raw bars are reproducible from the files in the repository, and their agreement with the original theory rests on the memos being right. The cost of segment selection and the lack of an incremental mode are still open. The remaining Chan structures can be added as further parts of the same chain.

## References
1. [memoWX_008_ChanLargePicture.md](memoWX_008_ChanLargePicture.md)
2. [memoWX_009_designPatternForChanFeatures.md](memoWX_009_designPatternForChanFeatures.md)
3. [kline.py](../../src/chanlab/algo/kline.py)
4. [memoWX_015_Chan_mergedkline.md](memoWX_015_Chan_mergedkline.md), implemented in [merged_kline.py](../../src/chanlab/algo/merged_kline.py)
5. [memoWX_019_Chan_fenxing.md](memoWX_019_Chan_fenxing.md), implemented in [fenxing.py](../../src/chanlab/algo/fenxing.py)
6. [memoWX_029_Chan_bi.md](memoWX_029_Chan_bi.md)
7. [bi.py](../../src/chanlab/algo/bi.py)
8. [memoWX_030_Chan_xianduan.md](memoWX_030_Chan_xianduan.md)
9. [_xianduan_events.py](../../src/chanlab/algo/_xianduan_events.py)
10. [_xianduan_select.py](../../src/chanlab/algo/_xianduan_select.py)
11. [memoWX_022_Chan_zhongshu.md](memoWX_022_Chan_zhongshu.md), implemented in [_zhongshu_scan.py](../../src/chanlab/algo/_zhongshu_scan.py)
12. [samples/chan_table/README.md](../../samples/chan_table/README.md)
13. [memoWX_034_xiamduan_newData.md](memoWX_034_xiamduan_newData.md)
