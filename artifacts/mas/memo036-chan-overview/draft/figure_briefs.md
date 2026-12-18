# Figure briefs — memoWX_036

Target folder: `docs/memo/memoWX_036_ChanTheoryOverview/`. Numbers come from `scripts/example_check.py` and `draft/extra_check.py`; run both before drawing. All figures are redrawn from the text; do not copy images from `references/chan_theory/`.

## Shared style
- Axes: x = bar number from the start of the example (unitless count), y = price (no unit), y upward. Positions are (x, y) = (bar number, price).
- Same meaning for the same color in all figures: price line dark; center box filled light blue; DD and GG dashed; first/second/third-kind points marked 1, 2, 3; buy side and sell side also differ by marker shape, so the figure works in grey.
- English labels, with the Chinese term once where the memo introduces it in that subsection.
- No profit, arrows "buy now", money signs, green/red up/down coloring or real instrument names.

Worked example corners P0–P16, (bar, price):
(0, 100), (12, 80), (20, 90), (28, 82), (36, 92), (46, 66), (52, 74), (57, 68), (63, 76), (75, 58), (81, 64), (95, 52), (105, 70), (113, 57), (125, 80), (130, 76), (140, 88). Straight lines between corners.
Center A: ZD 82, ZG 90, DD 80, GG 92; counted segments from bar 12 to 36. Center B: ZD 68, ZG 74, DD 66, GG 76; bars 46 to 63.

## Figures

### f01_memo_tree.svg — Figure 1, section 000, after the opening paragraph
- Concept: what the memo asks and what each section hands on.
- Sentence shown: "It starts from ordinary price bars and ends with three kinds of buy and sell point, and with a list of what the lessons leave open."
- Root: "How does Chan theory divide a chart, and how far can the result be trusted?"
- Branch "Start": 000 sources and wording; 001 the whole idea on one chart.
- Branch "Build the parts": 002 bars to segments → hands on "segments"; 003 the center → "centers with edges"; 004 movement types and levels → "trends"; 005 divergence → "the last weak move"; 006 three kinds of points → "points".
- Branch "Use them": 007 after a turn; 008 several readings; 009 the author's rules.
- Branch "Judge them": 010 claimed or shown; 011 changed rules; 012 what TDS has built; 013 open questions.
- Side nodes: Terms, References.
- Do not draw: a circle of sections, formulas, more than about ten words per node.

### f02_one_chart.svg — Figure 2, section 001, "One example"
- Concept: all names of the theory on one price path.
- Sentence shown: "The fall has two centers, A and B. The three kinds of buy point come after it, at 52, 57 and 76."
- Data: all corners P0–P16. Box A: bars 12–36, prices 82–90. Box B: bars 46–63, prices 68–74.
- Labels: prices at every corner; "center A", "center B" (中枢); "falling trend" bracket bars 0–95; "last drop, weaker" at bars 63–95; "1" at (95, 52), "2" at (113, 57), "3" at (130, 76).
- Do not draw: ZD, ZG, DD, GG or letters a, b, c (they come later); bars or candles; any axis unit; sell points.

### f03_inclusion_fractal.svg — Figure 3, section 002, "Merging bars and finding fractals"
- Concept: inclusion, merge, top fractal.
- Sentence shown: "The third lies inside the second, and the second is higher than the first, so the direction is up and the pair becomes [13, 18]."
- Data: left panel bars [10, 14], [12, 18], [13, 16], [11, 15] at x = 1 to 4. Right panel [10, 14], [13, 18], [11, 15] at x = 1 to 3. Same y scale, 8 to 20.
- Labels: "inside its neighbour" on bar 3; "direction up" between bars 1 and 2; "higher high 18", "higher low 13"; "top 18".
- Do not draw: open or close ticks, bar colors by direction, the downward merge [12, 16].

### f04_stroke.svg — Figure 4, section 002, "Strokes"
- Concept: smallest old stroke and a pair that only the new rule accepts.
- Sentence shown: "It has no free bar, but three original bars lie between the extremes."
- Left, merged bars: [13, 17], [10, 14], [12, 16], [15, 20], [17, 23], [19, 26], [16, 22]. Bottom fractal = bars 1–3, free bar = 4, top fractal = bars 5–7. Stroke line from (2, 10) to (6, 26).
- Right, raw bars: [13, 17], [10, 14], [12, 18], [13, 17], [16, 22], [18, 26], [15, 23]. Bars 3 and 4 merge to [13, 18] (show as a thin outline). Merged: [13, 17], [10, 14], [13, 18], [16, 22], [18, 26], [15, 23]. Bottom fractal = merged 1–3, top fractal = merged 4–6. Stroke line from raw bar 2 at 10 to raw bar 6 at 26. Number the three raw bars between the extremes (raw bars 3, 4, 5).
- Labels: "free bar"; "no free bar"; "3 original bars between"; fractal brackets.
- Do not draw: a shared bar between the fractals. Do not claim that 3 original bars must lie between the fractals; they lie between the extreme bars.

### f05_segment_end.svg — Figure 5, section 002, "Segments and how they end"
- Concept: case 1 and case 2.
- Sentence shown: "Left, case 1 ends at 22. Right, case 2 has a gap from 16 to 18 and ends at 24 only when the second sequence turns."
- Left path: 10, 18, 14, 22, 16, 20, 12 at x = 0 to 6. Feature elements (downward strokes) as vertical bars: [14, 18], [16, 22], [12, 20]. Overlap of the first two: 16 to 18.
- Right path: 10, 16, 13, 24, 18, 22, 15, 20, 16, 23 at x = 0 to 9. First sequence [13, 16], [18, 24], [15, 22]; gap band 16 to 18. Second sequence (upward strokes after 24) [18, 22], [15, 20], [16, 23].
- Labels: "segment ends here" at 22 and 24; "overlap"; "gap 16–18"; "second sequence: bottom fractal".
- Do not draw: the gap as a price gap between bars; the fourth downward stroke [16, 20] as an element of the first fractal.

### f06_center_anatomy.svg — Figure 6, section 003, "Its edges"
- Concept: edges and swing range of one center.
- Sentence shown: "The filled box is [68, 74]. The dashed lines at 66 and 76 mark the full swing."
- Data: (36, 92) → (46, 66) grey; (46, 66) → (52, 74) → (57, 68) → (63, 76) dark; next move (63, 76) → (75, 58) grey.
- Labels: ZD = 68, ZG = 74, DD = 66, GG = 76; "first", "second", "third" on the segments; "entering segment, not counted".
- Do not draw: the box as wide as the entering segment; DD or GG as edges of the box.

### f07_center_futures.svg — Figure 7, section 003, "What can happen next"
- Concept: extension, new center, expansion.
- Sentence shown: "The test between the second and the third compares the full swing ranges, not the boxes."
- All panels start 92→66→74→68→76, box [68, 74], dashed DD = 66.
- Extension: …→76→67→75. Z segments [66, 74], [68, 76], [67, 75], all touch the box.
- New center: …→76→58→64→54→62. Second box [58, 62], its GG = 64 < 66.
- Expansion: …→76→58→64→52→70. Second box [58, 64], its GG = 70 ≥ 66; outline both as one larger center without writing its edges.
- Do not draw: a fourth future; edges for the larger center (the lessons give no formula).

### f08_movement_types.svg — Figure 8, section 004, first part
- Concept: consolidation, trend, larger center.
- Sentence shown: "One center makes a consolidation, two separate centers make a trend, and two centers whose swing ranges touch make one larger center."
- Panel 1: 100, 80, 90, 82, 92, 70; box [82, 90].
- Panel 2: corners P0–P11 of the example; boxes A and B; gap band between GG of B = 76 and DD of A = 80.
- Panel 3: 100, 80, 90, 82, 92, 66, 74, 68, 81, 60; boxes [82, 90] and [68, 74]; GG of the later center = 81 ≥ 80.
- Do not draw: panel 1 as a flat sideways band; panel 3 boxes as overlapping.

### f09_levels.svg — Figure 9, section 004, "Levels by repetition"
- Concept: recursion f1, then f2 again and again.
- Sentence shown: "The first stair is built once. Every later stair repeats the same rule."
- Stairs: bars → fractals → strokes → segments (all under f1) → lowest center and movement type (1-minute) → f2 → 5-minute → f2 → 30-minute → … Each f2 step shows three overlapping pieces and one box.
- Note on the side: "names of steps, not lengths of time".
- Do not draw: a closed loop; a time axis; "1-minute × 5 = 5-minute".

### f10_divergence_macd.svg — Figure 10, section 005, "Comparing strength"
- Concept: new low with less strength.
- Sentence shown: "Move c reaches a lower price than b, with a smaller histogram area and half the height."
- Upper panel: example corners bars 0–105. Lower panel: histogram `hist`, with `dif` and `dea` from `scripts/example_check.py` (not doubled), same bar axis.
- Shade histogram below zero for b (bars 37–46) and c (bars 64–95). Values: area 8.07 and 7.88, greatest height 2.03 and 1.02, lowest DIF −4.69 and −4.14.
- Labels: a, A, b, B, c under the price line; "66" and "52"; "area 8.07", "area 7.88: only just smaller".
- Do not draw: the area difference as large; a claim that the smaller area causes the turn.

### f11_nesting.svg — Figure 11, section 005, "Narrowing the point"
- Concept: interval nesting in lesson 61.
- Sentence shown: "Each bracket is the weaker last move inside the one above it. All four close at point 72."
- Data: axis with point numbers 54 to 74 at equal spacing, labeled "point number, not time". Brackets 65–72, 69–72, 71–72, and a last one that starts between 71 and 72 and ends at 72. Grey comparison moves: 55–60, 65–66, 69–70.
- Do not draw: index prices, dates, or a price curve (only the order of points is taken from the text); bracket lengths as durations.

### f12_three_points.svg — Figure 12, section 006, "The second kind has three cases"
- Concept: three kinds of buy point, three cases of the second.
- Sentence shown: "Left, the worked example. Middle, the second and third kind fall together at 76. Right, the second point at 49 lies below the first at 52."
- All panels: box of center B [68, 74] at the left, then 76, 58, 64, 52.
- General: 52, 70, 57, 80, 76, 88; marks 1 at 52, 2 at 57, 3 at 76.
- Strongest: 52, 80, 76, 88; marks 1 at 52, "2 = 3" at 76.
- Weakest: 52, 70, 49, 66; marks 1 at 52, 2 at 49; no mark 3.
- Order of panels as in the caption. Do not draw: the box widened to the right of 76→58 as if the center went on (use a thin guide line at 74 only); a third point in the weakest panel.

### f13_minimum_return.svg — Figure 13, section 007, "What a divergence leads to"
- Concept: why the rebound must reach DD of the last center.
- Sentence shown: "Right, it stops at 63, and a third separate center appears."
- Both panels: 92, 66, 74, 68, 76, 58, 64, 52, box B [68, 74], dashed DD = 66.
- Left: rebound to 70, crosses 66. Right: rebound to 63; box [58, 63]; its highest point 64 marked below 66.
- Label right: "then B was not the last center".
- Do not draw: the left case as proof; the right panel as impossible in a live chart.

### f14_two_readings.svg — Figure 14, section 008, "Regrouping"
- Concept: two divisions of the same path.
- Sentence shown: "The upper brackets divide the chart at 52, the lower ones at 66."
- Data: corners P0–P16. Upper brackets: bars 0–95 "finished falling trend", 95–140 "new movement". Lower brackets: bars 0–46 "finished piece", 46 onward "larger center, still growing" with an open right end.
- Do not draw: numerical edges for the larger center; one reading as right and the other as wrong.

### f15_timeline.svg — Figure 15, section 011
- Concept: where the rules changed.
- Sentence shown: "The largest are lesson 17, where the center replaces moving averages, and lessons 62 to 67, where exact segments replace overlapping bars."
- Data: axis lessons 1 to 108. Marks: 11–16 moving averages and highs/lows (later replaced); **17** center, trend, consolidation; 20 edges and third kind; 24–27 divergence, nesting; 29 turning theorem; 37 conditions for divergence; **62–67** fractal, stroke, segment; 71, 78 additions; **72** geometry and dynamics; 81 new stroke; **84** f1 and f2; 92 midpoint monitor; **99–102** larger center, unique division.
- Emphasize the five bold marks; hatch the lessons without local text: 86, 87, 90, 91, 93, 98, 103–108.
- Do not draw: calendar spacing (the axis is lesson number); bars or arrows that suggest steady progress.

## Coverage table

| Concept or description in the draft | Subsection | Figure, or reason for none |
|---|---|---|
| Structure of the memo | 000 | Figure 1 |
| Locators and evidence words | 000 | none: wording conventions, a list is enough |
| Whole idea on one path | 001 One example | Figure 2 |
| Morphology and dynamics | 001 The view behind it | none: a split of topics, shown as a branch by the section order |
| Inclusion, merging, fractal | 002 | Figure 3 |
| Old and new stroke | 002 | Figure 4 |
| Replacing an earlier lower top | 002 | none: one sentence on a routine step |
| Feature sequence, case 1, case 2 | 002 | Figure 5 |
| Assume-and-test, merging rules | 002 | none: rules on the two cases of Figure 5 |
| Standardized segment | 002 | none: the result is the line of Figure 2, which the text points to |
| Z segments, ZD, ZG, DD, GG, entering segment | 003 Its edges | Figure 6 |
| Three futures, end of a center | 003 What can happen next | Figure 7 |
| Nine pieces, grouping 3+3+3 | 003 | partly Figure 9 (three pieces make one); no own figure, since edges depend on the grouping |
| Touching the edge | 003 | none: one inequality; drawn, it would look the same as a near miss |
| Consolidation, trend, larger center | 004 | Figure 8 |
| Principles and theorems | 004 | none: statements |
| Recursion f1, f2, levels | 004 | Figure 9 |
| a + A + b + B + c | 005 | Figure 10, letters under the price line |
| MACD comparison | 005 | Figure 10 and table |
| Consolidation divergence | 005 | none: same comparison around one box, refers to the same picture |
| Interval nesting | 005 | Figure 11 |
| Three kinds and the three cases | 006 | Figure 12 and table |
| Third-kind sell points at 74 and 64 | 006 | none in 006: read from Figure 2; could be marked in Figure 12 if space allows |
| Reduction to one kind | 006 | none: a statement about levels |
| Three outcomes after divergence | 007 | none: the outcomes are named, and the argued part is Figure 13 |
| Minimum return | 007 | Figure 13 |
| In-between stage, healthy or dangerous | 007 | none: interval 52 to 76 is visible in Figure 12, left panel; a separate drawing would repeat it |
| Midpoint monitor | 007 | none: table with six computed values |
| Small-to-large turning | 007 | none: only a necessary condition is known, and one drawing would suggest a sufficient one |
| Two readings | 008 | Figure 14 |
| Same-level decomposition | 008 | none: a rule about counting |
| Three levels at once | 008 | none: table |
| State pairs | 008 | none: table with the allowed successors |
| Author's rules, five positions | 009 | none: table; a picture could read as advice |
| Claims and support; two live cases | 010 | none: table and text; price charts of the cases would need data that is not in the run folder |
| Changes of rules | 011 | Figure 15 and table |
| TDS state, open questions | 012, 013 | none: table and list |
