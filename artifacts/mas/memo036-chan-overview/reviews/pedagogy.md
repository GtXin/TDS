**Pedagogy review: /Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/draft/draft.md**

**Verdict:** not ready yet. There are three blocking gaps, all around the third-kind point. The order of sections 001 to 006 is sound. Figure 1 matches the headings, and section 000 alone gives the start, the end and the answer. I read all 17 figures and the memo, and did not check citations. A simulated reading is not evidence of real learning.

## Blocking

**B1. The center that makes 76 a third-kind point is never worked out (006, L265; also L55, L313).**
- The test needs the upper edge 64 of a "later center … that section 007 describes". That is a forward pointer, and section 007 never computes the edges either.
- Figure 12 draws only B and its edge 74, so it appears to contradict the text. L55 ("the zone where price had been swinging") also reads as B.
- Insert at L265: "After B, the segments 58→64, 64→52 and 52→70 overlap. The upward ones are [58, 64] and [52, 70], so ZD = 58 and ZG = 64. This later center is the nearest one when price leaves at 80."
- Draw the box [58, 64] in the left panel of Figure 12. Change L55 to "above both zones in which price had been swinging".

**B2. The sell side of the third kind is used before it is introduced, and is never drawn (005, L196 and L200; 006, L265; 007, L299 and L330).**
- Section 001 introduces only buy points. Condition 2 of divergence then needs "a third-kind point of B".
- At L196 write: "c contains a third-kind point of B, here a sell point: price leaves B downward and the first return, to 64, stays below the lower edge 68 (section 006)."
- Extend Figure 6 to 58→64, labelled "return stops at 64, below 68: B is finished". This also illustrates L145.
- Mark 74 and 64 as third-kind sell points in a section 006 figure.

**B3. Two statements about the example seem to conflict (007, L313 and Figure 14; 008, L346 and Figure 15).**
- The stage in between ends at 76, yet the larger center is "still open at 88".
- Add after L313: "This is the view on the segment level. One level up, the larger center is still open at 76 and at 88, since only larger pieces could leave it."

## Major: order and size of steps

**M1. Center formula (003, L121–125).**
- "First and third segment" become $d_1$ and $d_2$, while Figure 6 says first, second, third. A reader will put the second segment into $d_2$.
- "Lies between" does not explain why the second can be dropped.
- Replace with: "The second segment starts where the first ends and ends where the third starts, so its two ends are already counted. Below, $d_1, g_1$ belong to the first segment and $d_2, g_2$ to the third."
- Add: "We call [DD, GG] the swing range." The term is used from L138 on but never defined.

**M2. Main line of 003.** Use this order:
1. The center with segments (L127), then the general definition (L116), which now needs movement types from 004.
2. Edges.
3. How a center ends (L145), then the three futures, since "new center" presupposes leaving.
4. Nine pieces.
5. Touching the edge.

At L133 keep the first three sentences, and move the "if the count started with 92→66" case to L163, where its effect matters. State that the right panel of Figure 7 is the worked example itself.

**M3. Main line of 005.**
- L200 checks only conditions 2 and 4. Add: "A and B are both built from segments. b is one segment and c is three, so b is not the larger."
- Define "group" before L207: "A group is an unbroken run of histogram bars on one side of zero. Move b has one, move c has two (6.36 + 1.77)."
- The doubling rule at L207 is introduced with "therefore", but no table row uses it. Cut it or add its result.
- Move L218–225 under a heading "How much the settings matter". Move the bar counts to section 001.
- Reduce the two replies at L227 to: "In replies the author says an exact definition exists, but he does not give it [1, R29:331]."

**M4. Main line of 007.**
- Split L313 into three parts: the larger center, the definition of a bottom, and the stage in the example.
- At L293, state the rule used (DD) and its reason first, and put the other passages last.

**M5. One division or several (008, L339; 010, L430; 011, L479).** "Several legal readings" and "exactly one division" are never reconciled. Add one sentence in 008 saying whether the priority rule of lesson 99 is meant to remove the choice, or that the lessons leave this open. Needs a source check.

**M6. Evidence words are not used as defined (L29–33).**
- The larger center is "claims" at L309 but "argued" at L435.
- Completeness is "claims" at L282 but "argued by cases" at L432.
- Align them, since this distinction is the memo's main promise.

**M7. Trading words in 009 (L389–418).** "Position", "full position", "settlement rules" and "Bollinger bands" are unexplained. Add: "A position is the amount of shares held; a full position uses all the money set aside." Gloss Bollinger bands as a band around a moving average whose width follows recent price variation.

## Pictures

| Item | Picture needed? | Repair |
|---|---|---|
| Sell points at 74 and 64 | Yes | Markers in existing figures (B2) |
| Counterexample with 67 | Yes | Third panel in Figure 13: 76→58→67→52→63, box [58, 63], highest point 67 above DD 66. Its caption now says "must reach"; write "The argument that the rebound reaches the last center's range, and a path that escapes it" |
| Nine pieces, 3+3+3 | Yes | It is the only concrete step up a level. Try 66→74→68→76→69→75→65→73→67→75. Groups [66, 76], [65, 76], [65, 75] share [66, 75] |
| Consolidation divergence | Yes, small | One center, a strong and a weak exit, then a return. It is used again at L271 |
| Healthy or endangered | No | Tie it to Figure 14: "Here the larger center grows around B, the last center of the fall. If it reached back to A, the fall would be in danger." Check against lesson 99 |
| First and third kind across levels (L277) | No | The sentence is enough |

Figure 17 says "turning theorem", a name the text never uses; write "outcomes after a divergence". `grey_sheet.png` shows older versions of Figures 10, 14 and 15.

## Following the example by hand

- **Geometry:** yes for A, B and the trend test. No for the later center until B1 is fixed.
- **"Weaker" at L53:** nothing lets the reader see it. Add: "It needs 32 bars to fall 24, where the drop before it fell 26 in 10 bars."
- **MACD:** no. The text omits that closes lie on straight lines between corners (please confirm in the script), and it gives no averaging formula. State both, with EMA_t = EMA_{t−1} + 2/(n+1) · (close_t − EMA_{t−1}), or say "these values come from a script; read them, do not recompute them".

## Can the reader answer the five questions?

The memo has no self-check. Add one after section 013:
1. **Center.** Segments 40→50→44→53 in a fall: give the edges and the swing range. *[44, 50] and [40, 53].*
2. **Trend.** A has DD = 80. B below it has GG = 81. Is this a trend? *No, one larger center.*
3. **Points.** The pullback from 80 ends at 63, not 76. Is it a third-kind buy point? *No, it is back inside [58, 64].*
4. **Evidence.** Which has an argument, the minimum return or the single division of any movement? *The first, with gaps; the second is only claimed.*
5. **Coding.** Two programs draw the same boxes, but only one finds a trend. Which open questions explain this? *1 and 2.*

At present questions 1, 2 and 5 are answerable, 3 depends on B1, and 4 on M6.

## Improvements

- **"Touch":** define once, at L137: "Two ranges touch when they share at least one price."
- **"Level":** the alt text at L129 says "four levels ZD, ZG, DD, GG"; write "four prices". Keep "level" for 级别.
- **$d_n$, $g_n$ at L322:** these meant Z segments only, and now mean every swing. Say so.
- **L257:** "also serves when the first kind never appeared" contradicts the definition at L254. Move it to L337.
- **L45:** add "Each straight line stands for a whole segment; its strokes are not drawn."
- **L168–171:** label the items Principle 1, Principle 2, Theorem 1, Theorem 2.
- **L446:** too many ideas. Split into what he said, what he judged, and what happened. Drop the 99% bracket.
- **L509:** split after "the same two boxes", and put L521 before the list.
- **Terms table:** add ZD/ZG, DD/GG (swing range), Z segment and MACD.
- **Padding:** cut "The center is the idea the rest of the theory hangs on", "It should be noted that" (L305), "Two of the changes deserve a comment" (L477) and "Four points matter when" (L498). At L102 write "because", not "since".

## For math review (suspicion, not an error)

The rise to 80 equals DD of A. If the leaving segment 57→80 counts toward the later center's GG, that center would touch A's swing range. Check this against open question 2.

