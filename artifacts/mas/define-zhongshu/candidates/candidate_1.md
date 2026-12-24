# Candidate 1 — 中枢 (center), one level

## Idea

A center is the band of prices shared by three consecutive pieces, and it lasts until a piece leaves it and the next piece does not touch it again.

## Rule

"Touch" means: the piece and the band have at least one price in common; a single price is enough. The low and high of a piece are the lowest and highest price reached anywhere inside it.

| # | English | 中文 | Sources |
|---|---|---|---|
| 1 Range | Three consecutive completed pieces that have at least one price in common form a center. Its range runs from the highest of their three lows, ZD, to the lowest of their three highs, ZG, both edges included. The range never changes afterwards. | 三个连续的、已完成的段，若至少有一个共同价位，就形成一个中枢。三段低点中最高的为 ZD，三段高点中最低的为 ZG，中枢区间为 [ZD，ZG]，含两端，此后不再改变。 | L17:45, L17:1055, L18:24, L20:62, L35:18, L52:284, L57:28. Single price: L54:41, L54:169. Whole range of a piece: L70:48, L78:70 |
| 2 End | A center ends when a piece after its first three, the leaving piece, is followed by a piece that does not touch the range, the return piece. The first such pair counts. The center has ended upward if the return piece lies above the range, downward if below. | 前三段之后，若某一段（离开段）的下一段（回抽段）不触及中枢区间，中枢即告结束；以最先出现的这样一对为准。回抽段在区间之上，为向上结束；在区间之下，为向下结束。 | L18:64, L20:128, L38:114, L41:317, L51:236, L98:76. Fourth leaves, fifth returns: L61:56. Touching keeps it going: L54:31, L20:70, L35:46 |
| 3 Members | The pieces from the first of the three up to the one before the leaving piece belong to the center. While it has not ended, every piece from the first on belongs to it, except that a last piece after the third that ends outside the range is not yet decided. | 从三段中的第一段起，到离开段的前一段止，都属于该中枢。中枢未结束时，自第一段起各段都属于它；只有第三段之后、终点在区间之外的最后一段，归属待定。 | L19:349, L20:70, L31:656, L68:129. Leaving piece outside: L54:45, L24:118, L76:68 |
| 4 Which three | Centers are taken one after another. The first is formed by the earliest three pieces in the list that satisfy clause 1. After a center has ended, the next is formed by the earliest such three that begin with its return piece or later and whose first piece runs down if that center ended upward, up if it ended downward. | 中枢依次确定。第一个中枢取全列中最早满足第 1 条的三段。一个中枢结束后，下一个中枢取自其回抽段起（含回抽段）最早满足第 1 条、且首段方向相反的三段：前者向上结束，首段须向下；前者向下结束，首段须向上。 | Direction: L24:62, L25:244, L23:658, L64:531. One center at a time: L30:99. Piece between: L54:45. Start at the return piece: L59:39 (28–31, then 32–35). **Own choice:** "earliest" (L54:53 allows several readings; L17:1055 and L69:161 lean this way) |

## Range

[ZD, ZG] as in clause 1. ZD = ZG is allowed. Later pieces do not alter it.

## Begin and members

- The center begins at the start point of its first piece. It exists only once its third piece is completed.
- Members are given by clause 3. A center has at least three.
- The leaving piece belongs to no center. The return piece may be the first piece of the next one.

## End

- An ended center ends in time and place where its leaving piece starts, that is at the end point of its last member (L76:68, L59:39).
- The end is *shown* only when the return piece is completed (L51:236, L106:130).
- There is no limit on the number of members. The claim about nine pieces is left untouched.

## Test

Input: completed pieces 1…n. Set s = 1, direction free.

1. For i = s, s+1, … while i+2 ≤ n: skip i if a direction is required and piece i does not have it. Compute ZD = max of the three lows, ZG = min of the three highs. Stop at the first i with ZD ≤ ZG. If there is none: **not formed** (no center, or no further one, so far).
2. **Formed**, pieces i, i+1, i+2, range [ZD, ZG].
3. For r = i+4, …, n: if low(r) > ZG or high(r) < ZD, stop. Result **ended**; r−1 is the leaving piece, r the return piece, members i…r−2.
4. If no r is found, look at the end price of piece n. Inside [ZD, ZG]: **not ended**, because piece n+1 will start there and so must touch. Outside: **not yet decided**, because piece n+1 may or may not touch.
5. After "ended": set s = r, require down if low(r) > ZG, up if high(r) < ZD, and go to 1.

Every loop is bounded by n. New pieces never change a formed center, its range, or an end once given; only "not formed", "not ended" and "not yet decided" can still change.

## Ground

Piece, start and end point, direction, low, high, completed (all `ground.md`); price; order in the list; maximum, minimum, comparison. Clause 4 refers back only to the center just before; the first center refers to none, so the recursion has a base.

## Cases

Pieces are written [low, high].

| Case | Working | Answer of the rule | Match |
|---|---|---|---|
| 1 | [20,30] [20,25] [15,25] → 20–25. Piece 4 [15,20], piece 5 [10,20] touch at 20. Piece 6 [10,17] does not | center 1–3, range 20–25, members 1–4, 5 leaves, 6 shows the end (down) | yes, first reading |
| 2 | Same three. Piece 4 [15,19] does not touch, but the first possible return is piece 5 [9,19]; it does not touch | center 1–3, 20–25, ended, shown by 5 | yes, second alternative |
| 3 | [10,18] [4,18] [4,10] → 10–10. Last price 10 is inside | center 1–3, not ended | yes |
| 4 | [9,10] [9,20] [15,20]: 15 > 10 | no center | yes |
| 5 | [12,18] [12,16] [13,16] → 13–16. 4 [13,19], 5 [14,19], 6 [14,24] touch; 7 [20,24] does not. Next must start down: 7–9 has 26 > 24, no; 8–10 starts up, skipped; 9–11 [26,30] [26,34] [28,34] → 28–30 | first center members 1–5, 6 leaves, 7 shows the end. Second 9–11, range 28–30; last price 32, end not yet decided | yes |
| 6 | First as in 5. 7–9 [20,24] [20,26] [21,26] → 21–24. Last price 21 inside | first ended; second 7–9, 21–24, not ended; 6 in neither | yes |
| 7 | 13–16. Piece 7 [16,22] touches at 16 | not ended | yes |
| 8 | 13–16. Piece 7 [18,22] does not touch | ended, 6 leaves, 7 shows it | yes |
| 9 | 13–16. Pieces 5, 6 touch; last price 22 outside | not yet decided | yes |
| 10 | 13–16. Piece 5 [18,22] does not touch | ended, members 1–3, 4 leaves, 5 shows it | yes |
| 11 | 13–16. Pieces 4–9 all touch; last price 13 inside | not ended, all belong to it | yes |
| 12 | [10,20] [15,20] [15,25] → 15–20. Piece 5 [22,32] does not touch. Next must start down from piece 5 on: 6 is the last piece | center 1–3 at the start of the list, ended upward; nothing after it | yes, by the reading the note allows |
| 13 | one piece | no center | yes |
| 14 | two pieces | no center | yes |
| 15 | [11,19] [12,16] [13,17] → 13–16. Last price 13 inside | center 1–3, range 13–16, not ended | yes |
| 16 | 1–3: 18 > 14, no. 2–4 [10,22] [10,14] [12,14] → 12–14. Piece 5 [12,20] touches, 6 [16,20] does not | center 2–4, ended upward, 5 leaves | yes |

No mismatch.

### Invented lists

| List | What it tries | Answer |
|---|---|---|
| 30 20 25 15 19 9, piece 5 also reaching 21 inside | an extreme inside brings price back | piece 5 touches 20–25; not ended by it; last price 9 outside, not yet decided |
| 18 12 16 13 22 18 21 19 20 17 | several overlapping starts after an end | 13–16 ended by 5; of 5–7, 6–8, 7–9 the earliest falling start wins: 5–7, range 19–21 |
| 30 20 25 15 19 9 17 11 16 | third piece already carries price out | 20–25 ended by 5; next must start up: 6–8 [9,17] [11,17] [11,16] → 11–16. The triple 4–6 (range 15–17) is not taken |
| 30 20 25 15 19 9 28 12 20 | same, then a large rebound | 20–25 ended by 5; next 6–8, range 12–20, which meets the old range at 20 |
| 18 12 16 13 60 55 70 | jump away | ended by 5; no second center yet |
| 18 12 16 13 22 5 9 | one piece crosses the whole range | piece 5 [5,22] touches, so the center goes on; 6 [5,9] does not; ended downward, members 1–4 |
| 10 14 10 14 10 | equal prices | center 1–3, 10–14, not ended |
| 18 12 16 13 22 16 30 17 | exact touch, then a real end | 5 touches at 16, 6 starts at 16; 7 [17,30] does not; members 1–5 |

A short script of the test gave the same answers for all lists above. It was also run on 80,000 random lists, cutting each at every length: no formed center, range or end was ever changed by later pieces.

## Cards against

| Sentence | Source | Why not followed |
|---|---|---|
| "If d1 > g2, g2 is already the third sell point" (four pieces) | L54:31, last sentence | Conflicts with "at least five" (L61:56). If the leaving piece belongs to no center (L54:45) and a center has three pieces, the return cannot come before the fifth. When extremes are end points nothing is lost but one piece of delay: if the fourth does not touch, the fifth cannot either |
| Center 69–72 ended by 74, "not 70–73", although 69–70 had left center 66–69 | L61:40, L61:56 | Uses the leaving piece of one center as first piece of the next, against L54:45 and D4. The rule begins at the return piece 70–71 and reads 70–73 if those three share a price. The author gives no prices |
| Entering piece a, then A1–A3 is the center; a is outside | L39:32, L40:17 | Followed after an earlier center. At the start of a list the direction is unknown, and the earliest three are taken (L54:31, L45:26) |
| Either grouping may be used; a start may be revised later | L54:53, L56:146, L57:42, L70:42, L99:35 | One answer per list is required |
| A new center may take over pieces from before the turn | L99:33, L88:28 | Same reason, and D4 |
| A return whose low "does not fall below ZG" is a third buy point (touch would end it) | L20:74, L53:56 | D1: L54:31, L20:128, L35:46 say a touch still belongs |
| The leaving move may be several pieces | L73:103, L69:291 | D8. For 52–55 the center comes out the same; the end may be shown earlier |
| A center exists before its third piece is completed | L87:29, L80:242, L61:96 | D6: L18:24, L19:1287 |
| Three pieces make a center and six make two; no extension | L38:24, L42:112 | Another way of dividing, named as such by the author |
| Six further pieces make a larger center | L33:16, L32:128, L92:38, L96:65 | Growth in level is outside; claim left open (D7) |
| Two centers that overlap count as one | L17:1155, L20:46 | Growth in level is outside. The rule reports both |
| Three joined pieces always overlap; an overlap of only an edge cannot happen | L19:1063 | L31:694 and L54:41 say otherwise |
| An overlap of a few points may be ignored | L47:93 | Said of the borrowed one-day sense; L54:169 rejects a threshold |

## Open

1. **Fourth or fifth piece (D5).** If the fourth piece does not touch, should the center count as ended at once? Changing `r = i+4` to `i+3` does it, but then the third piece both forms and leaves the center, and the gap demanded by D4 disappears unless a further clause is added. This is common in practice: in the random lists about one ended center in six was of this kind.
2. **What the fifth-piece rule costs.** In that same situation the return piece runs in the wrong direction to open the next center, so the next can begin only one piece later (sixth). A natural-looking triple that starts with the fourth piece is passed over, and the next center's range can overlap the old one. When extremes are end points, that overlap occurred only in this situation.
3. **Start of the list.** Taking the earliest three makes a center out of 10 20 15 25 even when price then runs straight away (case 12). The alternative, waiting until a direction is known, would need a new term.
4. **Extremes inside a piece.** A piece that only spikes back into the range counts as having touched. This follows L70:48 and L78:70 literally; L31:536 and L37:166 (chance spikes do not count) pull the other way.
5. **69–72 or 70–73 (L61:56).** Needs the prices of the lesson's chart to judge how far the author departs from D4.
