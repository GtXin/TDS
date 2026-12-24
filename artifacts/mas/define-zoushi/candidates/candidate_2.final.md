# Candidate 2 — 走势类型 (one level)

Proposer 2, 2026-12-23. Inputs: `frame.md`, `ground.md`, `decisions.md`, `cases.csv`, `cards.csv`; centers from `paths.py`.

## 1. Idea

Without the term one cannot say that a stretch of pieces, cut at a definite point at each end, is one rise, one fall or one consolidation of this level, nor whether it is already over. Centers alone do not say that.

## 2. Rule

Notation: `X[i]` is piece i. It runs from point `p_i` to `p_{i+1}` and has low `L_i` and high `H_i`. A center `Z` has `s`, `e`, `q` and core `[D, G]` as in the ground.

1. **Outer range.** For a closed center, `[DD, GG] = [min L_i, max H_i]` over `X[s:e]`, so the terminal piece is left out. For the open center the range runs over `X[s]` to the last piece. `[our choice]; L20:36, L20:38 (swings around the center); D3`
2. **Relation.** Take a center `Z'` and the center `Z` before it. `Z'` is *above* `Z` if `DD' > GG`, and *below* `Z` if `GG' < DD`. In every other case the two *overlap*, and touching counts as overlap. `L17:1155, L20:36, L19:121, L42:160; D4`
3. **Grouping.** Take the centers in order. The first center opens movement 1. For each later center `Z'`, let `M` be the current movement and `Z` its last center.
   - a. If `M` is a trend and `Z'` lies beyond `Z` in `M`'s direction, `Z'` joins `M` (extension). `L18:44, L42:112, L43:46`
   - b. If `M` has only `Z` and `Z'` is above or below `Z`, `Z'` joins `M` and makes it a trend in that direction. This does not apply when the movement before `M` is a trend in that same direction. `L17:53, L23:254, L19:849; L43:22, L19:515, D5`
   - c. Otherwise `Z'` opens a new movement. `L17:51, L38:24, L38:20; D2, D3`
4. **Type.** A movement with one center is 盘整. One with two or more centers, each beyond the one before in one direction, is 上涨 if they rise and 下跌 if they fall. While the last movement has one center its type is provisional: it is 盘整 if it ends that way, and 上涨 or 下跌 if the next center joins it under 3b. `L17:51, L17:53, L35:16, L106:178, L17:553`
5. **Where movements begin and end.**
   - Movement 1 begins at `p_s` of its first center. Pieces before that belong to an earlier movement whose center is not in the list. `[our choice]`
   - Let movement k end with center `Z_b` (terminal piece `X[e_b]`), and let movement k+1 begin with center `Z_c`. They meet at one point among `p_{e_b}, …, p_{s_c}`. If k is 上涨, it is the highest of these points. If k is 盘整 and the middle of `Z_c`'s core lies below the middle of `Z_b`'s core, it is also the highest. In all other cases it is the lowest. On ties, take the earliest point. `L52:282, L38:170; point chosen [our choice]`
   - Each piece belongs to exactly one movement, the one whose begin and end points it lies between. The last movement runs to the last piece. A center is never shared. `L37:98, L31:320`
6. **Ended (完成 in the sense *ended*).**
   - Every movement except the last has ended (**yes**). The event lies at the point given in 5. It becomes known when the center that opens the next movement under 3c has formed. `L43:46, L24:36, L17:671, L59:53`
   - The last movement has **not** ended (**no**) when its only center is open. Every later center is then searched after that center's end, so the end point of this movement lies beyond the list. `L17:671, L45:24`
   - In every other case the last movement is **not yet** decided.
     - Last center closed: the answer becomes **yes** if the next center opens a new movement (3c). It becomes **no** if that center joins this movement (3a, 3b).
     - Last center open and joined under 3a or 3b: the answer becomes **yes** if its outer range comes to overlap its predecessor's, because then 3c reassigns it. If the center closes while still beyond its predecessor, the question passes to the next center.
   - A **yes** never changes back. Outer ranges only grow, so a center that opened a movement still opens one when more pieces arrive.

   Being *qualified* (L18:42, L45:24, L48:109) decides nothing here.

## 3. Test (has movement k ended?)

1. Get the memo 022 centers `Z0 … Zm` of the segments that exist so far. Compute each center's outer range by clause 1.
2. If there is no center, stop: there is no movement yet.
3. Group the centers by clause 3, keeping for each movement its centers and its direction (none for 盘整).
4. If k is not the last movement, answer **yes**. Its end point is the point from clause 5.
5. If k is the last movement and has one center, and that center is open (`e` is empty), answer **no**.
6. Otherwise answer **not yet**, and report what decides it.
   - If the last center is closed: answer yes when a center found from `e+1` falls under 3c, and no when it falls under 3a or 3b.
   - If the last center is open and joined under 3a or 3b: answer yes as soon as its outer range overlaps its predecessor's.
7. Rerun from step 1 whenever a piece is completed or redrawn.

## 4. Ground

Price, point (end of a piece), piece = completed segment (memo 030), low and high of a piece, and the memo 022 center with its formed `s`, ended `e`, members `X[s:e+1]`, terminal piece, confirming pullback `q`, core `[D, G]`, open center, and next-center search from `e+1`. Outer range, relation, movement, trend direction and boundary point are defined in the rule.

## 5. Cases

`Xa..Xb` lists the pieces each movement holds.

| # | Answer of this rule | Accepted? |
|---|---|---|
| 1 | 上涨 Z0–Z2, X0..X12 (12→31); not yet: no later center; yes if the next center is not above Z2 | yes |
| 2 | 下跌 Z0–Z2, X0..X12 (88→69); not yet (mirror of 1) | yes |
| 3 | 盘整 Z0 (provisional), X0..X7; no: Z0 is open | yes |
| 4 | 盘整 Z0 (provisional), X0..X5; not yet: decided by the next center from X3 on | yes |
| 5 | no center, no movement | yes |
| 6 | 下跌 Z0–Z2, X0..X11 (36→15); not yet: yes if Z2's outer range reaches 25 (touches Z1), else decided by the next center | yes |
| 7 | 上涨 Z0–Z1, X0..X6 (23→35), yes; 下跌 Z2–Z3, X7..X14 (35→23), not yet. The turning center Z1 is not shared | yes (first reading) |
| 8 | 下跌 Z0–Z1, X0..X7 (24→15), yes; 盘整 Z2, X8..X11, no (Z2 open) | yes (same-level reading) |
| 9 | 下跌 Z0–Z1, X0..X13 (26→9), yes; 盘整 Z2, X14..X16, yes (Z3 is below but may not make 下跌+下跌, 3b); 盘整 Z3 (provisional), X17..X21, no | yes (first reading; Z2 is same-level, not larger) |
| 10 | 盘整 Z0, X1..X3, yes; 盘整 Z1, X4..X9, not yet. X0 is lead-in | yes (two 盘整) |
| 11 | 盘整 Z0, X0..X2, yes (Z0 and Z1 touch at 13); 上涨 Z1–Z2, X3..X12, not yet | yes (not one 上涨 Z0–Z2) |
| 12 | 上涨 Z0–Z1, X0..X10 (40→56), yes; 盘整 Z2, X11..X13, yes (touch at 52; Z3 above but no 上涨+上涨); movement from Z3, X14..X17, no, type provisional | partly: the shape 上涨+盘整+(上涨) is accepted, but the middle 盘整 has a same-level center, not the "larger middle" the case names |
| 13 | 下跌 Z0–Z2, X0..X13 (27→13), yes (Z3 above Z2); 盘整 Z3 (provisional), X14..X20, no | yes |

## 6. Known costs

- L25:118, L29:351, L19:133, L29:51, L29:53: the 盘整 between two same-direction trends has a center of this level here, not a higher one (cases 9 and 12).
- L29:49, L29:55: in 下跌+盘整 the 盘整's center is of this level, not larger (case 8).
- L19:515: two falls separated by an overlapping center are not joined into one 下跌. A 盘整 is put between them.
- L38:24, L41:257: a center extended to six or more pieces stays one memo 022 center, so here it does not split into two 盘整 (inherited, D6).
- L24:118: a trend can hold fewer than nine pieces (two centers with no entry or exit piece need only seven).
- L43:40, L45:18: the cut is at an extreme point next to the last center, not at a divergence or a sell point. These are not in the ground, so where they would fall elsewhere the sentence fails.
- L38:66, L37:86, L33:58, L29:235 (C4): a movement is called ended without any divergence check, so "no divergence, not ended" can be false here.
- L42:106, L42:190, L67:172, L38:114: a 盘整 is called ended only when the next center forms, not at its third-kind point, so the yes comes later than these sentences place it.
- L33:174: 盘整+盘整 stays two movements of this level; they are not one 盘整.
