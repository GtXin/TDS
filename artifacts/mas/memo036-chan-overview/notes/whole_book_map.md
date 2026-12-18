# Whole-book map: from bar to buy/sell point

Winning versions only. One citation per step. "Sub-level" = one level lower. Up case; the down case is the mirror image.

## 1. Dependency chain

| Step | Object | Built from the step before by | Best citation |
|---|---|---|---|
| 1 | Bar [d, g] | only low d and high g count | [L62:28] |
| 2 | Merged bar | bars in inclusion are joined, left to right; up: higher high and higher low | [L65:33] |
| 3 | Fractal (分型) | three merged bars; top: the middle has the highest high and the highest low | [L62:32] |
| 4 | Stroke (笔) | neighbouring top and bottom fractals, enough bars between; old rule here, relaxed rule [L81:117] | [L77:49] |
| 5 | Segment (线段) | at least three strokes, the first three overlap | [L65:61] |
| 6 | End of a segment | fractal of the feature sequence (strokes against the segment): case 1 no gap; case 2 gap [L67:34] | [L67:30] |
| 7 | Lowest center (中枢) | overlap of three consecutive segments, with extremes moved to the ends [L78:70] | [L63:23] |
| 8 | Interval | 「ZG= min(g1、g2),ZD=max(d1、d2)」, center = [ZD, ZG] | [L20:68] |
| 9 | Consolidation, trend | finished movement with one center [L17:51], or two or more in one direction without any overlap of their fluctuations | [L17:53] |
| 10 | Next level | three consecutive movement types that overlap make the center one level higher; same rule again at every level (f2) | [L84:65] |
| 11 | Third-kind point | sub-level leaves the last center, first sub-level pullback stays outside; strictly, by lesson 54 [L54:31] | [L20:74] |
| 12 | Divergence (背驰) | trend a+A+b+B+c, new extreme, c weaker than b, after a third-kind point of B [L37:20] | [L37:18] |
| 13 | First-kind point | the divergence point of that level | [L101:22] |
| 14 | Second-kind point | end of the second sub-level piece after the first-kind point; may lie lower, or coincide with the third | [L101:24] |
| 15 | Locating the point | interval nesting: divergence segment inside divergence segment | [L27:40] |

```mermaid
graph LR
  B[Bar] -->|"L65:33"| M[Merged bar] -->|"L62:32"| F[Fractal] -->|"L77:49"| S[Stroke]
  S -->|"L65:61, end L67:30"| SG[Segment] -->|"L63:23"| C[Center ZD ZG]
  C -->|"L17:53"| T[Movement type]
  T -->|"L84:65"| C
  C -->|"L20:74"| P3[Third kind]
  T -->|"L37:18"| D[Divergence]
  P3 -->|"L37:20"| D
  D -->|"L101:22"| P1[First kind]
  P1 -->|"L101:24"| P2[Second kind]
  D -.->|"L27:40 nesting"| P1
```

- Steps 1–6 are f1 (free choice, if unique [L84:63]). Steps 7–10 repeat as f2. Steps 11–15 use the result on one chosen level.
- The arrow from movement type back to center goes up one level each time; it is not a circle [L35:14].
- The first-kind point also needs the comparison of strength, which the book never defines exactly. Steps 1–11 are geometry; 12 onward belong to dynamics [L72:47].
- After a first-kind point: a return to the fluctuation range of the last center [L29:41], then a center at least one level higher [L99:41]. Without divergence at this level (small-to-large turn), start from the second kind [L53:30].

## 2. Timeline

| Lessons | Introduced | Replaced later? |
|---|---|---|
| 1–10 | Attitude; trade only what can be traded; three independent systems | stays as background |
| 11–16 | Moving-average contacts; first version of points 1 and 2; rise and fall by highs and lows | yes, by 17–21 (center) |
| 17–18 | Center, movement type, two principles, decomposition theorems; base = three overlapping bars | base replaced by 62–67; the rest stays |
| 20–21 | ZG, ZD, GG, DD; growth of level; third kind; completeness claim | touching case tightened in 54 |
| 24–27 | Divergence with MACD; consolidation divergence; nesting | MACD lowered to an aid in 50; structural conditions added in 37 |
| 29–30 | Turning theorem, three outcomes; market preconditions | preconditions limited to dynamics in 72; outcome sharpened in 99 |
| 33–40 | Several readings, recursion, associativity, conditions for divergence, same-level decomposition | recursion restated as f1, f2 in 84 |
| 43–45 | Two ways of turning; small-to-large, necessary condition only | second kind as remedy in 53 |
| 46–61 | Day classes; operating mode; worked charts; three kinds restated; nesting in four layers | loose "segment" replaced by 62–67 |
| 62–71 | Fractal, inclusion, stroke, segment, feature sequence, two cases, assume-and-test | 67 replaces 64–65 on the end of a segment; 71, 78 add to 67 |
| 72–73 | Morphology and dynamics; two kinds of opportunity | stays |
| 77–83 | Uniqueness of strokes; odd segments; standardisation; relaxed stroke; psychology | 81 relaxes 62 and 77; old stroke remains allowed |
| 84 | f1, f2; level is not time; self-isomorphic | replaces the word self-similar of 81 |
| 85–87 | Anecdotes; one-track reading (text of 86 missing) | – |
| 88–93 | In-between stage; certain larger center; midpoint monitor; inside/outside relation (90, 91, 93 missing) | – |
| 94–100 | Decision by classification; law of the larger center; three levels at once | 99 and 100 complete 89 and 49 |
| 101–102 | Second kind in three cases; 走势必完美 as unique decomposition | restates 17 and 53 |
| 103–108 | Geometry and energy, mechanical operation, averages, rebounds, bottom | lesson texts missing in this copy |

Main breaks: 17 (center replaces averages), 62–67 (exact base replaces overlapping bars), 72 (two parts of the theory), 84 (recursion in two functions), 99–102 (what follows a finished type; unique decomposition).
