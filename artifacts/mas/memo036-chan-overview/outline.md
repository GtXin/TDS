# Outline — memoWX_036 Chan theory overview

Target: 5,500–7,500 words, 12–15 figures. Headings `## NNN — Title`; unnumbered `### ` subheads where useful. Compact: short paragraphs, then bullets. No walls of citations: at most one or two locators per statement.

Citation locator in the memo: `[1, L17:45]` = reference 1 (the book), lesson 17, line 45 of the local file. `R` instead of `L` = the author's comment or reply, weaker. `W` = web copy of a lesson missing locally (part 4 notes). Other memos: [2], [3] ...

## Evidence words (use strictly)
- "defines" = the book's definition. "claims" = stated, no proof in the book. "argues" = some reasoning is given. "this memo" = our inference or arithmetic.

## Fixed notation (book symbol → memo)
- Z segments: d_n, g_n low and high of the n-th one. ZD = max(d1, d2), ZG = min(g1, g2). DD = min d_n, GG = max g_n.
- Midpoints of lesson 92: m_n = (d_n+g_n)/2 and m = (ZD+ZG)/2 (the book calls them Zn and Z; renamed to avoid the clash with Z segments).
- a + A + b + B + c: capitals are centers, small letters connecting moves.
- "fractal" is 分型, not mathematical fractal 分形 [L82:28]. Say once.

## The worked example (checked by scripts/example_check.py)
Segment end points: 100, 80, 90, 82, 92, 66, 74, 68, 76, 58, 64, 52, 70, 57, 80, 76, 88. Prices have no unit; bars per segment are chosen.
- Center A from 80→90→82→92: ZD 82, ZG 90, DD 80, GG 92. Center B from 66→74→68→76: ZD 68, ZG 74, DD 66, GG 76. GG_B 76 < DD_A 80, so a fall (trend).
- 74 is the third-kind sell point of A; 64 that of B.
- b = 92→66. c = 76→58→64→52, new low 52 < 66. MACD(12,26,9) bars below zero: area 8.07 for b, 7.88 for c; greatest height 2.03 against 1.02; lowest DIF −4.69 against −4.14. The area test passes only just: say so.
- First-kind buy 52. Rebound to 70 ≥ DD_B 66. Had it stopped at 63, the move 58→64→52→63 would be a third center [58, 63] with GG 64 < DD_B 66, and B would not have been the last one. This is lesson 29's argument [L29:41] in numbers.
- 58→64→52→70 gives [58, 64], GG 70 ≥ DD_B 66 while 64 < 68: B and this center make a larger one [L20:72].
- Second-kind buy 57 (> 52, the general case). Third-kind buy 76: leaves upward to 80, pullback low 76 > ZG_B 74.
- The rebound pieces are segments, so levels here are the lowest ones.

Segment cases: case 1 strokes 10→18→14→22→16→20→12: feature elements [14,18], [16,22], [12,20], no gap, ends at 22. Case 2 strokes 10→16→13→24→18→22→15→20→16→23: elements [13,16], [18,24], [15,22], gap 16–18, ends at 24 only because the second sequence [18,22], [15,20], [16,23] forms a bottom fractal.

## Sections
- **000 — Background.** Preview: figure 1 (tree of the memo). Starts from price bars, ends with three kinds of points and an honest list of what is open. Answer in short. What to read first. Evidence words and locators. Sources and the gap in lessons 84–108.
- **001 — The theory on one chart.** Plain words, no formulas. What problem it answers: a price chart has no obvious parts. Three ideas: build parts by rule; repeat one rule upward through levels; act only where a part ends. The worked example as a picture with all names on it. Market view: classify, do not predict. Morphology (geometry) and dynamics (strength) split [L72].
- **002 — From bars to segments.** Inclusion, fractal, stroke (old/new), segment, feature sequence two cases, assume-and-test, standardisation. Numeric small cases.
- **003 — The center.** Definition, three segments, ZG/ZD, Z segments, GG/DD, extension, what ends it, three futures, nine-segment rule, grouping 3+3+3, equality question.
- **004 — Movement types and levels.** Consolidation, trend, principle 1 and 2, decomposition theorems, recursion f1/f2, why not circular, level is not time nor chart period.
- **005 — Divergence.** a+A+b+B+c conditions, strength and MACD, consolidation divergence, interval nesting with lesson 61's four layers.
- **006 — The three kinds of buy and sell point.** Definitions, table, worked example, reduction to the first kind, second-kind three cases, coincidence of two and three, completeness claim.
- **007 — After a turn.** Turning theorem, minimum return with numbers, in-between stage, larger center law, small-to-large turning (necessary only), monitor of oscillation, healthy/dangerous.
- **008 — One chart, several readings.** Associativity, multiple readings, same-level decomposition, complete classification on several levels, state pairs if recovered.
- **009 — How the author uses it.** Operating level, buy at buy points, oscillation handling, capital rules; reported as the author's rules, not advice.
- **010 — What is claimed and what is shown.** Claims table with status; certainty moves into the premise; two live cases (2245 and 2990); why geometry alone says nothing about profit; untestable "must eventually".
- **011 — How the book changed its own rules.** Timeline figure and table of winning versions.
- **012 — What TDS has built.** Table: concept → memo → code → state (from memoWX_035, dated 2026-12-09 reading).
- **013 — Open questions for the specification.** Short list, each with why it matters to code.
- Terms table (English, Chinese, pinyin, one line). References.

## Voices
Nakamoto for 002–006 mechanisms; Charman for 007, 010, 011 comparison and limits. Same terms throughout. Plain English.
