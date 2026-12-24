# Candidate 1, round 2 — 走势类型 (one level)

Candidate 1 after the cuts of the minimalist (step 6), applied by the keeper on 2026-12-23. No clause added. Cut: the finality bullet of rule 2 (kept as a note), "a center belongs to one movement only" (implied), the qualifier "not open-and-pending" and its restatement in rule 5, the turn conditions of rule 5 (replaced by a reference to rule 3), "no does not arise", the unused ground term `q`. Data check of the cut rule 5: `trials/simpler_check.json`.

## 1. Idea

Without the term one cannot say which consecutive centers of a level form one trend, which center is a consolidation on its own, and at which piece one movement stops and the next begins.

## 2. Rule

Given completed segments `X[0:N]` (pieces) and their memo 022 centers `Z0 … Zm` in time order, with first segment `s_i` and terminal segment `e_i` (empty if open):

1. **Outer range.** For a closed center `Zi`, `[DD_i, GG_i]` is the lowest low and highest high of `X[s_i : e_i]` (terminal excluded). For an open center, it is the same over `X[s_i : N-1]` (the last piece excluded). `[our choice; L20:36]`
2. **Relation of neighbours.** For `Zi` and `Zi+1`: *up* if `DD_i+1 > GG_i`; *down* if `GG_i+1 < DD_i`; otherwise *overlap*. Touching counts as overlap. `L17:1155, L20:36, L20:38, L42:160; D4`
3. **Grouping.** Go through the centers from `Z0`. A movement starts at the first center `Za` not yet in a movement.
   - (a) If `r(Za, Za+1)` is *up* or *down* (call it `d`), and the movement before is not a trend in direction `d`, the movement is a **trend**: it takes `Za, …, Zb`, the longest run with `r(Zj, Zj+1) = d` for `a ≤ j < b`. Type 上涨 if `d` is up, 下跌 if down. `L17:53, L18:28, L18:44, L42:112, L43:46`
   - (b) Otherwise, the movement is `Za` alone, type **盘整**. `L17:51, L35:16, L89:65; L19:515, L43:22, D5`
4. **Pieces.** Movement `k` with first center `Za` begins at piece `s_a`. It ends with the piece before the first piece of the next movement's first center; the last movement runs to `X[N-1]`. Pieces before `s_0` belong to no movement yet. `[our choice; L57:30, L18:32]`
5. **Ended.** Movement `k` has ended (**yes**) once a movement `k+1` exists. Otherwise it has **not yet** ended; this is decided by rule 3 once the relation of the last center to the next one is final. `L29:49, L35:16, L59:53, L43:46, L17:671`

Note (not a clause). While a center is open its outer range only grows, so *overlap*, "not up" and "not down" are final as soon as they hold, and *up* or *down* is final only when the later center is closed.

## 3. Test

1. If there is no center, answer: no movement exists.
2. Compute `[DD_i, GG_i]` for each center by rule 1, and the relations by rule 2.
3. Group the centers by rule 3, left to right.
4. For movement `k`: **yes** if movement `k+1` exists, otherwise **not yet**.

## 4. Ground

Price; completed segment (piece), its low and high; memo 022 center: formed, first segment `s`, terminal `e`, open center, next center searched from `e+1`, only the last center open.
