# Ground — earlier terms a rule may use (走势类型 run)

Each term has the one definition in force in TDS. Statements that answer the question of this run are cut out.

| Term | Definition in force | Ready |
|---|---|---|
| price, time, bar K线 | primitive | yes |
| merged bar 合并K线 | memo 015 / memo 026 | start of the chart open |
| fractal 分型 | memo 019 / memo 027 | yes |
| stroke 笔 | memo 029 | selection rule stands in the algorithm only |
| segment 线段, completed segment | memo 030: ended once a segment in the other direction breaks it | selection rule stands in the algorithm only; a segment can be redrawn when bars are added |
| center 中枢, this level | memo 022 version one (below) | yes, with inherited faults listed below |

## Center (memo 022 version one), as a rule may use it

Given completed segments `X[0:N]` with real lows and highs `L_i, H_i`:

- **Formed.** The earliest `s ≥ k` with `D = max(L_s, L_s+1, L_s+2) ≤ G = min(H_s, H_s+1, H_s+2)`. Core `[D, G]` is fixed; one shared price counts.
- **Ended.** The first `e ≥ s+2` such that `X[e]` touches `[D, G]` and ends outside it in its own direction, and the next segment `X[e+1]` (the confirming pullback `q`) stays on that side: `L_q > G` above, `H_q < D` below. Touching the edge counts as coming back.
- **Members.** `X[s:e+1]`, terminal segment `e` included, `q` excluded. Open center: `e`, `q` empty.
- **Next center.** Searched from `k = e+1`; `q` may be its first segment.
- Only the last center of a list can be open.

Outside the ground and so open for candidates: the outer range `[DD, GG]` of a center and which segments it is taken over (memo 022 does not define it; memo 023 left it as a choice; lesson 20 takes it over the Z-legs), and anything about movements.

## Faults inherited from the center

- The edge-touch rule conflicts with L20:74 (memo 041 section 002).
- No limit on the number of segments; L33:16 says nine make a larger center.
- Memo 038 N2: with members `X[s:e+1]` the outer ranges of neighbouring centers always overlap.
- Memo 043 proposes another lifecycle (not ready); this run does not use it.

**Piece.** For this run a piece is a completed segment. Pieces come in a fixed list; each starts where the last ended and runs the other way. Prices are compared after rounding to the smallest price step.
