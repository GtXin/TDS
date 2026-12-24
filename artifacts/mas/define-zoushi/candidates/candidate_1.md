# Candidate 1 — 走势类型 (one level)

## 1. Idea

Without the term one cannot say which consecutive centers of a level form one trend, which center is a consolidation on its own, and at which piece one movement stops and the next begins.

## 2. Rule

Given completed segments `X[0:N]` (pieces) and their memo 022 centers `Z0 … Zm` in time order, with first segment `s_i` and terminal segment `e_i` (empty if open):

1. **Outer range.** For a closed center `Zi`, `[DD_i, GG_i]` is the lowest low and highest high of `X[s_i : e_i]` (terminal excluded). For an open center, it is the same over `X[s_i : N-1]` (the last piece excluded, since it may become the terminal). `[our choice; L20:36]`
2. **Relation of neighbours.** For `Zi` and `Zi+1`: *up* if `DD_i+1 > GG_i`; *down* if `GG_i+1 < DD_i`; otherwise *overlap*. Touching counts as overlap. `L17:1155, L20:36, L20:38, L42:160; D4`
   - Outer ranges only grow while a center is open, so *overlap*, "not up" (`DD_i+1 ≤ GG_i`) and "not down" (`GG_i+1 ≥ DD_i`) are final as soon as they hold. *Up* or *down* is final only when `Zi+1` is closed. `[our choice; L20:46]`
3. **Grouping.** Go through the centers from `Z0`. A movement starts at the first center `Za` not yet in a movement.
   - (a) If `r(Za, Za+1)` is *up* or *down* (call it `d`), and the movement before is not a trend in direction `d`, the movement is a **trend**: it takes `Za, Za+1, …, Zb`, the longest run with `r(Zj, Zj+1) = d` for `a ≤ j < b`. Type 上涨 if `d` is up, 下跌 if down. `L17:53, L18:28, L18:44, L42:112, L43:46`
   - (b) Otherwise (overlap, no `Za+1` yet, or a trend in the same direction would follow a trend in that direction), the movement is `Za` alone, type **盘整**. `L17:51, L35:16, L89:65; L19:515, L43:22, D5`
   - A center belongs to one movement only. `L37:98, L31:320`
4. **Pieces.** Movement `k` with first center `Za` begins at piece `s_a`. It ends with the piece before the first piece of the next movement's first center; the last movement runs to `X[N-1]`. Pieces before `s_0` belong to no movement yet. `[our choice; L57:30, L18:32]`
5. **Ended.** Let `Zb` be the last center of movement `k`.
   - **yes** if a movement `k+1` exists and its first center is not open-and-pending (see "not yet"). For a trend this means `Zb+1` exists and the relation to it is finally not `d`; for a 盘整, that `Za+1` exists and is overlap, or that rule 3(b) keeps `Za` alone. `L29:49, L35:16, L59:53, L43:46`
   - **not yet** if there is no next center, or if the last center is open and its relation to the center before is a non-final *up*/*down* that makes it part of this movement. Then:
     - for a trend with no next center (or for a 盘整 with no next center): yes, once a next center forms whose outer range reaches back to `Zb`'s (overlap) or lies on the other side; for a trend, no (it is extended), once a next center closes still beyond in direction `d`; for a 盘整, its type turns to trend once a next center closes apart in an allowed direction. `L18:42, L17:553, L17:671, L24:36`
     - for a movement whose last center `Zb` is open and pending: yes (ending at `Zb-1`) if `Zb`'s outer range comes to overlap `Zb-1`'s; otherwise it stays as grouped once `Zb` closes. `L20:46, L43:46`
   - **no** does not arise: a center that continues a movement is grouped into it by rule 3, so every movement followed by another has ended (yes), and only the last one or two can be not yet.

## 3. Test

Input: completed segments so far and their memo 022 centers. Question: has movement `k` ended?

1. If there is no center, answer: no movement exists.
2. Compute `[DD_i, GG_i]` for each center by rule 1.
3. For each pair `Zi, Zi+1`, compute the relation by rule 2 and mark it final or not.
4. Group the centers by rule 3, left to right, recording for each movement its type and its first and last center.
5. If movement `k` does not exist, answer: no such movement.
6. If movement `k+1` exists and its first center is not open-and-pending, answer **yes**.
7. Otherwise answer **not yet**, with the turn conditions of rule 5.

## 4. Ground

Price; completed segment (piece), its direction, low and high; memo 022 center: formed, ended, first segment `s`, terminal `e`, confirming pullback `q`, open center, next center searched from `e+1`, only the last center open.

## 5. Cases

| Case | Answer of this rule | Accepted? |
|---|---|---|
| 1 | 上涨 Z0–Z2 (X0–X12); not yet ended | yes |
| 2 | 下跌 Z0–Z2 (X0–X12); not yet ended | yes |
| 3 | 盘整 Z0 so far (X0–X7); not yet ended | yes |
| 4 | No lead-in; 盘整 Z0 so far (X0–X5); not yet ended | yes |
| 5 | No movement | yes |
| 6 | 下跌 Z0–Z2 (Z2 open, outer [17,22] below Z1); not yet ended | yes |
| 7 | 上涨 Z0–Z1 (X0–X7) ended; 下跌 Z2–Z3 (X8–X14), Z3 open; not yet ended | yes (first reading) |
| 8 | 下跌 Z0–Z1 (X0–X8) ended, since Z2's high 24 ≥ 13; 盘整 Z2 so far, not yet ended | yes (same-level reading) |
| 9 | 下跌 Z0–Z1 (X0–X13) ended (Z2 overlaps Z1); 盘整 Z2 (X14–X17) ended, because 下跌 Z2–Z3 would follow 下跌; 盘整 Z3 so far, not yet ended | yes (下跌, then 盘整 Z2, then …) |
| 10 | Lead-in X0; 盘整 Z0 (X1–X4) ended; 盘整 Z1 (X5–X9) so far, not yet ended | yes |
| 11 | 盘整 Z0 (X0–X3) ended (touch at 13); 上涨 Z1–Z2 (X4–X12), not yet ended | yes |
| 12 | 上涨 Z0–Z1 (X0–X10) ended (touch at 52); 盘整 Z2 (X11–X14) ended, because 上涨 Z2–Z3 would follow 上涨; 盘整 Z3 so far (X15–X17), not yet ended | partly: it has the shape 上涨+盘整+… of the first answer, but the middle is the same-level Z2, not a larger center |
| 13 | 下跌 Z0–Z2 (X0–X14) ended, since Z3's high 24 ≥ 11; 盘整 Z3 so far, not yet ended | yes |

## 6. Known costs

- L25:118, L19:133, L29:351, L29:357: a consolidation after a trend, or between two same-direction trends, is a same-level center here, not a higher-level one (D2).
- L20:38, L20:46: overlapping centers give two 盘整 at this level, not a larger center (D3; the larger center is outside the level).
- L20:54, L99:41: a trend can end with an opposite same-level center apart (case 7) without any larger center forming.
- L33:58, L42:106, L43:40, L38:66, L49:56: the end of a trend is read from the next center's position, not from a divergence; a trend can be declared ended where no divergence has been measured (C4 left open; divergence is not in the ground).
- L42:190, L38:152, L33:190, L67:172: a 盘整 ends at the start of the next movement's first center, not at the end of the third-kind point's pullback.
- L38:24, L41:257, L29:53: the number of pieces in one center is not limited (D6, inherited from memo 022), so six or nine pieces may stay one 盘整.
- L16:19, L17:63: the lead-in pieces before the first center belong to no movement, so not every stretch is cut into movements (C3).
