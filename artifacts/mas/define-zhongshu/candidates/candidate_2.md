# Candidate 2: 中枢 (center)

**What the author uses it for.** A center is his exact replacement for the vague "trading range" (L64:385). It names a price zone where buyers and sellers have contested three times (L82:34, L83:29), so that every later move can be judged against one fixed zone. A move that goes out and is pulled back is only oscillation, however far it went (L52:364, L54:75, L97:138). A move that is not pulled back has left, and only then may one speak of a next center (L49:64, L38:114, L98:76). The term therefore needs two things: a zone that no later price can shift, and a test of whether the market came back to it. The rule is built from these two, and his formula (L18:24) and his theorem on breaking (L18:64) are used as the check.

## Idea

A center is the price zone shared by three consecutive pieces, and it lasts until the market, having gone out of the zone, turns back towards it and does not reach it.

一句话：中枢是连续三段共有的价格区间；价格离开后回头却够不着这个区间，中枢就结束。

## Rule

Words used. *Outside* means strictly above the upper edge or strictly below the lower edge. A piece *reaches* the range if it shares at least one price with it, lows and highs inside the piece included.

| # | English | 中文 | Source |
|---|---|---|---|
| 1 | **Forming.** Three consecutive completed pieces that share at least one price form a center. Its range runs from the highest of their three lows to the lowest of their three highs, both edges included, and never changes. | **形成。** 连续三个已完成的段，若至少有一个共同价位，就形成一个中枢。区间从三段低点中的最高者到三段高点中的最低者，含两端，此后不再改变。 | L17:45, L18:24, L20:62; one price is enough L54:169, L54:41; whole range of a piece L70:48, L78:70; fixed L20:30, L52:284, L19:349 |
| 2 | **End.** After the third piece, a *return* is a completed piece that starts outside the range and runs towards it. The center ends with the first return that does not reach the range. The piece just before that return is the *leaving piece*. | **结束。** 第三段之后，起点在区间之外、朝区间方向运行的已完成的段，叫回抽。第一个够不着区间的回抽一完成，中枢就结束。它前面的那一段叫离开段。 | L18:64, L54:157, L38:114, L20:76; completed L51:236, L81:95; touching is reaching L54:31, L20:128 (D1). Counting from the fourth piece: L54:31 last sentence, **own choice** against L61:56 |
| 3 | **Members.** To the center belong its three forming pieces and all later pieces before the leaving piece. | **成员。** 形成中枢的三段，以及其后、离开段之前的各段，都属于这个中枢。 | L68:129, L19:349, L54:31, L31:656 |
| 4 | **Where to look.** There is one center at a time. The first is sought from piece 1 of the list. The next is sought from the return that ended the last one, or two pieces later if no piece would otherwise lie between the two centers. If the three pieces from a start share no price, move the start on by two pieces. The first start that succeeds counts. | **起点。** 同一时间只有一个中枢。第一个中枢从第一段找起；下一个中枢从结束上一个中枢的那次回抽找起，若这样两个中枢之间一段也不剩，就再往后两段。从某一段起的三段没有共同价位，起点就后移两段。最先找到的算数。 | one at a time L30:99; a piece between L54:45, L24:118 (D4); first piece against the run L24:62, L25:244 (D3); no sharing of pieces L37:98. Earliest start, and steps of two at the start of the list: **own choice** |

Why steps of two. The return runs against the leaving piece, so after a leave upwards the center starts with a falling piece, and after a leave downwards with a rising one. This is the direction asked for in L24:62. The step also keeps it. Neighbouring pieces always share their joint, so three pieces have no common price only when the third lies wholly beyond the first, on the side to which the second runs. A failed start therefore shows that the market is running against its first piece, and the next first piece against that run comes two later. The same reasoning holds at the start of the list, so no separate rule is needed there.

## Range

From the highest of the three lows (ZD) to the lowest of the three highs (ZG), edges included. It may be one price. Later pieces do not move it. For an ordinary list this equals the formula from the first and third pieces alone (L20:66).

## Begin and members

The center begins at the start point of its first forming piece. It exists from the moment the third piece is completed. Members are the three forming pieces and every later piece up to, but not including, the leaving piece. When the fourth piece is already the return that fails, the third piece is both a forming piece and the leaving piece. It stays a member, and clause 4 keeps two other pieces free before the next center.

## End

The center ends when the first failing return is completed. Its last member ends at the start of the leaving piece (or at the end of the third piece, if that is the leaving piece). The return may be the first piece of the next center. Nothing about the distance, strength or number of pieces ends a center.

## Test

Input: the completed pieces known so far, numbered 1 to n.

1. Set s = 1.
2. If piece s+2 does not exist, answer **no (further) center formed yet** and stop.
3. ZD = highest low, ZG = lowest high of pieces s, s+1, s+2. If ZD > ZG, add 2 to s and go to 2. Otherwise answer **formed**, range ZD to ZG.
4. Go through k = s+3, s+4, … n. Piece k is a failing return if it is a falling piece that starts above ZG and has its low above ZG, or a rising piece that starts below ZD and has its high below ZD. At the first such k answer **ended**: piece k−1 leaves, piece k shows it.
   - Set s = k if k−1 > s+2 (a free piece lies between), otherwise s = k+2. Go to 2.
5. If there is no such k, look at the end price of piece n. Inside ZD to ZG, edges included: **not ended**. Outside: **not yet decided**, and it is also open whether piece n is a member.

The loop only moves forward, so it stops. New pieces never change an answer "formed" or "ended".

## Ground

Price, time; piece = completed segment with start, end, direction, low and high (ground.md). *Outside*, *reaches*, *return* and *leaving piece* are explained in the rule from these. There is no recursion inside one level.

## Cases

Worked by hand, then cross-checked with a short script.

| Case | Working | Answer | Match |
|---|---|---|---|
| 1 | 1–3: lows 20, 20, 15, highs 30, 25, 25 → 20–25. Piece 4 rises 15→20, touches 20. Piece 5 falls 20→10, starts inside. Piece 6 rises 10→17 < 20, fails. | 1–3, 20–25, ended; 5 leaves, 6 shows it; members 1–4 | yes |
| 2 | 1–3: 20–25. Piece 4 rises 15→19 < 20, fails. | 1–3, 20–25, ended, shown by 4; piece 3 is the leaving piece | yes |
| 3 | lows 10, 4, 4, highs 18, 18, 10 → 10–10. Last price 10 is inside. | 1–3, 10–10, not ended | yes |
| 4 | lows 9, 9, 15, highs 10, 20, 20: 15 > 10. Next start, piece 3, lacks pieces. | no center | yes |
| 5 | 1–3: lows 12, 12, 13, highs 18, 16, 16 → 13–16. Piece 7 falls 24→20 > 16, fails. Start 7: 20, 20, 26 / 24, 30, 30: 26 > 24. Start 9: lows 26, 26, 28, highs 30, 34, 34 → 28–30. Last price 32 is outside. | first 13–16, members 1–5, 6 leaves, 7 shows it; second 9–11, 28–30, not yet decided | yes |
| 6 | First as in 5. Start 7: lows 20, 20, 21, highs 24, 26, 26 → 21–24. Last price 21 is inside. | second 7–9, 21–24, not ended; 6 in neither | yes |
| 7 | 13–16. Piece 7 falls 22→16, touches 16. | not ended | yes |
| 8 | 13–16. Piece 7 falls 22→18 > 16, fails. | ended; 6 leaves, 7 shows it | yes |
| 9 | 13–16. Pieces 4–6 all reach it. Last price 22 is outside. | not yet decided | yes |
| 10 | 13–16. Piece 5 falls 22→18 > 16, fails. | ended; 4 leaves, 5 shows it | yes |
| 11 | 13–16. Pieces 4–9 all reach it. Last price 13 is inside. | not ended, members 1–9 | yes |
| 12 | 1–3: lows 10, 15, 15, highs 20, 20, 25 → 15–20 (allowed at the start of the list). Piece 4 falls 25→22 > 20, fails; 3 is the leaving piece. Next start is piece 6, which lacks pieces. | 1–3, 15–20, ended, shown by 4; no center after it | yes |
| 13 | one piece | no center | yes |
| 14 | two pieces | no center | yes |
| 15 | lows 11, 12, 13, highs 19, 16, 17 | 13–16, not ended (last price 13) | yes |
| 16 | Start 1: lows 18, 10, 10, highs 22, 22, 14: 18 > 14. Start 3: lows 10, 12, 12, highs 14, 14, 20 → 12–14. Piece 6 falls 20→16 > 14, fails. | 3–5, 12–14, ended, shown by 6; none before piece 2 | yes |

No mismatch.

The author's own prices: 8, 18, 12, 24 gives 12–18 (L17:373). Range 4087–4122 with a return only to 4077 gives ended (L57:34).

**Tricky lists**

| List | Point tested | Answer |
|---|---|---|
| 18 12 16 13 22 18, piece 5 dips to 16 inside | extreme inside the return | it reaches 16; not yet decided (last price 18) |
| 18 12 16 13 19 17 21 18, piece 5 dips to 15 inside | a piece that reaches the range but ends outside, then a piece running away | piece 6 rises 17→21, so it is no return. Piece 7 falls 21→18 and fails. 6 leaves, 7 shows it |
| 18 12 16 13 22 18 21 17 20 19 | several overlapping starts | earliest counts: 5–7, 18–21, not 7–9 |
| 18 12 16 13 22 18 24 10 15 8 14 9 13 | the leaving piece is also the third piece | second center 5–7, 18–22, piece 7 leaves, 8 shows it. Next start is 10, not 8: 10–12, 9–13. See Open 2 |
| 18 12 16 13 60 55 | a jump inside a piece | ended; 4 leaves, 5 shows it |
| 18 12 16 13 22 5 14 | a return that crosses the whole range | it reaches the range; not ended |
| 10 12 10 12 10 | equal prices | 1–3, 10–12, not ended |
| 10 9 20 15 30 25 40 28 35 | list that opens in a run | starts 1 and 3 fail; 5–7, 28–30 |

The script also ran 200,000 random lists, half of them with extremes inside pieces. In none did a longer list revise an answer "formed" or "ended", did two centers lie without a piece between them, or did a second center start in the wrong direction. Where all extremes are end points, "the first return that fails" was always simply "the first piece after the third that does not reach the range".

## Cards against

| Sentence | Sources | Why not followed |
|---|---|---|
| A third-type point needs at least five pieces, and 74 is not the third sell point of 70–73 | L61:56 | L54:31 says that with g2 < d1 the fourth piece already is that point, and the theorem L18:64 is "if and only if". When the search begins at 69 the rule gives his reading: 69–72, 72–73 leaves, 73–74 returns. |
| The return may stop exactly at the edge and the center is still over | L20:74, L53:56 | D1 |
| Connected pieces always overlap, never at an edge only | L19:1063 | his own later answers L31:694, L54:169 (D2) |
| Direction does not matter; the same pieces can be grouped otherwise; the start may be revised later | L43:172, L38:24, L54:53, L56:146, L69:161, L99:33–35, L70:42 | a sharp rule needs one answer (D3); L64:531 calls down-up-down the standard decomposition |
| A piece of the old center opens the new one | L57:42, L56:144, L88:28 | another grouping (D4) |
| The center is there before the third piece is completed | L87:29, L61:96, L80:242 | D6 |
| The leaving move can be three numbered pieces | L73:103, L69:291 | D8 |
| Very small overlaps may be ignored | L47:93, L47:123 | borrowed sense for one day's chart |
| Two centers that slightly overlap count as one | L17:1155, L46:25 | growth in level is outside this run |
| Extension is judged by pieces in one direction only (Zn) | L20:66–70, L20:128 | same result in ordinary lists; the return shows it one piece earlier, as L18:64 does |
| Nine pieces make a larger center | L33:16, L32:128, L92:38, L96:65 | not decided here (D7); the rule sets no limit and says nothing about larger levels |

## Open

1. **Four or five pieces (D5).** The rule takes four. Waiting for a fifth piece adds nothing: in case 2 piece 5 only runs further away and is no return at all.
2. **When the third piece leaves.** L54:45 (D4) wants a free piece between two centers. The rule obeys, and so skips the start at the failing return and begins two pieces later. In the list 18 12 16 13 22 18 24 10 15 8 14 9 13 it passes over 8–10 (range 10–14) and takes 10–12 (range 9–13). If the referee lets the third piece itself be the connection, delete the words "or two pieces later if …" from clause 4. Only in this situation can the ranges of two successive centers overlap (compare L49:56).
3. **Start of the list.** Earliest start means that the first center can have the wrong direction for a run that began earlier (case 12), and that cutting off the beginning of a list can change its first centers. L38:170 and L31:204 want the list to begin at the end of the previous movement; this one level cannot say where that is.
4. **One reading.** The author allows several groupings. The rule names one of them.
