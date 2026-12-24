# Ground — earlier terms a rule may use

Each term has the one definition in force in TDS. Statements that answer the question of the run are cut out.

| Term | Definition in force | Ready |
|---|---|---|
| price, time, bar K线 | primitive | yes |
| merged bar 合并K线 | bars merged so that no bar contains its neighbour (memo 015) | start of the chart open |
| fractal 分型 | three neighbouring merged bars whose first step goes one way and second step the other (memo 019) | yes |
| stroke 笔 | joins a top fractal and a bottom fractal under six conditions (memo 029) | selection rule stands in the algorithm only |
| segment 线段 | an odd number of at least three consecutive strokes, the first three sharing a price, ended once a segment in the other direction breaks it (memo 030) | selection rule stands in the algorithm only |
| completed 已完成, of a segment | the next segment has broken it (memo 030) | yes |

**Piece.** What the rule works on. For this run a piece is a completed segment. It has

- a start point and an end point, each a time and a price, with unequal prices,
- a direction, up or down,
- a low and a high, the lowest and highest price reached inside it. Usually these are its two end points, but a segment can go beyond them inside. Lesson 78 (078.md:70–72) says that such a segment can be put into a standard form in which the low and high are the end points.

Pieces come in a fixed list. Each starts where the last one ended and runs the other way. Prices are compared after rounding to the smallest price step.
