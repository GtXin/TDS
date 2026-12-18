# Pass B (adversarial, independent): memo036 draft.md

This is an adapted review of a Markdown memo. It is not a full upstream proof audit or a formal verification: no ledger, tracker or lint was run.

I did not open `reviews/`, `scripts/revise_*.py`, `draft_v*.md`, `run-log.md` or `notes/part*_issues.md`, so there is no reconciliation with Pass A. I did read `outline.md` and `scripts/example_check.py`. The bars per segment come from that script, because the memo does not state them. The calculations are my own code, except that I also ran the TDS scanner `_zhongshu_scan.py` on the worked path.

**Result: no blocking finding, 8 major, 11 minor.** The most serious is M1: the minimum-return argument has a counterexample that the memo's chosen numbers hide.

## 1. Claim map
1. Bars, fractals, strokes and segments give a clean zigzag. A segment ends by case 1 or case 2 (002).
2. A center has edges from Z segments 1 and 2. It ends when a return stays outside, and it has three futures (003).
3. The number of centers gives trend or consolidation. The test is GG and DD apart, and it depends on where counting starts (004).
4. Structure plus weaker c gives divergence. The MACD result depends on how it is measured (005).
5. 52, 57 and 76 are the three points, and the first and third kind never coincide (006).
6. The rebound must reach DD of the last center. The larger center and the in-between stage follow (007).
7. The path has two legal readings (008).
8. The strong claims are conditional, untested or unproved (010). Later rules replace earlier ones (011).
9. TDS implements the parts up to lowest-level centers (012). The open questions follow from this (013).

**Dangerous steps**
- "Rebound below DD, therefore a third separate center" (007).
- "Never the same point" (006).
- 76 as third-kind point of B after B has already ended at 64 (006).
- The 24/52 test used as a counterexample to the method (005).
- The L18 "endless extension" used in the criticism (010).
- The statement that both counting starts agree on the example (013).

## 2. Major findings

### M1. Minimum return: counterexample (007 "What a divergence leads to", Figure 13)
- **Claim:** the rebound must at least reach DD, since otherwise a third center appears "entirely below B".
- **Path:** 100, 80, 90, 82, 92, 66, 74, 68, 76, 58, **67**, 52, **63**.
- **All premises hold:**
  - A and B form a trend.
  - 67 < ZD = 68, so it is a valid third-kind sell point.
  - 52 is a new low.
- **Result:** the center is [58, 63], but its GG is 67, which is at least DD_B = 66. By the memo's own test, and by L20:72, this is an expansion and not a separate third center. The rebound still stopped at 63, below 66.
- **Scope:** it fails for every first return between 66 and 68. The memo's value of 64 hides this.
- **Whose fault:** the gap is in the book (L29:41). The memo repeats the argument as sound, apart from its two stated limits.
- **Repair:** add "this works because 64 is also below 66; if the return had reached 67, the two swing ranges would touch, B would expand, and the rebound need not reach 66". Change the 010 row to "outline of a proof, with a gap".

### M2. DD or the center itself: one-sided source selection (007)
- The memo sets aside L25:30 as "more loosely" worded and adopts DD because "a later comment again names its swing range" (R88:170).
- It omits later or equal sources that say the price returns to the center itself:
  - W98:3: 「理论只能保证其回拉原来的中枢」. This is lesson text and later than R88.
  - L44:36.
  - L70:40: 「必然回抽到最后一个1分钟的中枢之内」.
  - Comment 099:143: 「理论所要求的最低幅度回到最后一个类中枢」.
- L29:73 supports the DD reading.
- **Repair:** say that the sources differ, that lesson 29 alone gives an argument and names DD, and that W98:3 is later and says "center". Add it to the list in 013.

### M3. "The first and the third kind can never be the same point" is false as worded (006)
- The next subsection says that all three kinds are first-kind points at different levels.
- **Counterexample:** put the worked fall 100→52 above an older center one level up with ZG = 50. The fall is a finished movement one level down, and it is the first return to that larger center. Then 52 is first-kind at the lower level and third-kind at the higher level.
- L21:40 has the same unqualified wording, but its context is one level and one center.
- **Repair:** "On one level and for the same center, …".

### M4. "76 is a third-kind point of both" contradicts the memo's own bullets (001, 006, table in 007)
- The memo says "only the first return counts" and "the test uses the nearest center". It also says in 003 that B "is finished" at 64.
- For 57→80→76, the nearest center is [58, 64]. B's first failed return was 64.
- R38:114 says that the third-kind point and the end of extension are the same event.
- There is support for B, from another angle: L101:30 and L101:42 treat the points as results of the oscillation that started from the last center of the fall.
- **Repair:** call 76 the third-kind point of the center [58, 64]. Add that it also clears B's upper edge, and that lesson 101 counts it from the oscillation begun at B. Adjust 001 ("the old center has been left upward") and the table row in 007.

### M5. The 24/52 example breaks the lesson's own precondition (005, reused in 013 question 4)
- L24:24 requires B to pull **both** lines back near zero. R27:476 is strict: otherwise the case 「根本就不满足条件」.

| Setting | Lowest DIF after b | Highest DIF in B | Highest DEA in B | Lowest DIF in c |
|---|---|---|---|---|
| 12/26 | −5.25 | −1.38 | −1.98 | −4.14 |
| 24/52 | −5.91 | −4.56 | −4.62 | **−6.17** |

- At 24/52 the lines never come back near zero, so the author would say the test does not apply. The memo reports "the test fails on the same prices" without saying this.
- It also omits that lowest DIF shows c as **stronger** at 24/52.
- For 12/26 it gives only DIF, although the condition names DEA too.
- **Repair:** disclose all three points. The honest conclusion is that the settings decide even whether the precondition holds.

### M6. Superseded rule used against the author (010 "must eventually"), and a missing row in 011
- 010 sets L54:67 against L18:40, "an extension may go on without end".
- 003 says "an extension cannot grow without limit at one level" (L33:16). L92:38 repeats that more than nine swings raise the level.
- L20:48 and L20:50 say even more strongly that extension can **never** give a larger center. Lesson 33 reverses that. This is a real rule change, and the 011 table lacks it.
- **Repair:** add the row "long extension: never a larger center (L20:50) → nine pieces make one (L33:16)". In 010, say that lesson 33 removes the conflict at one level and only the missing time limit remains.

### M7. Support for principle 2 is passed on as a fact, and the worked example refutes it (004)
- **Claim:** "the fact that up, down and up again always share a price range at some level" (L17:57).
- Three triples in the memo's own path share no range:
  - 82→92→66→74
  - 68→76→58→64
  - 70→57→80→76
- "At some level" does not help at the lowest level, where pieces have no inner centers.
- **Whose fault:** the gap is in the book. The word "fact" is the memo's.
- **Repair:** write "from the statement that …", and add that three pieces in a row need not overlap, for example 82→92→66→74.

### M8. Question 1 in 013 understates its own point
- **Claim:** on the worked example both starts "give the same two boxes … They may differ on other charts."
- I ran the TDS scanner on the path. The boxes [82, 90] and [68, 74] are indeed the same.
- With A starting at 100→80, its Z segments are the downward ones, and 92→66 overlaps [82, 90]. By the memo's Z rule this gives DD_A = 66 and GG_A = 100.
- Then GG_B = 76 is at least 66, so the stretch is a **larger center and not a trend**. If the leaving segment is excluded, DD_A stays 80 and the trend survives.
- **Repair:** say that the boxes agree, but that the trend result on this same example depends on whether the leaving segment enters DD.

## 3. Minor findings
1. **005, number.** The 24/52 area for c is 3.88618 + 1.34651 = 5.23269, so **5.23**, not 5.24.
2. **007, number.** The later center [58, 64] has "highest point 70". By the memo's own rules the upward segment 57→80 still overlaps [58, 64], so GG = **80**. The expansion result is unchanged. Write "already 70".
3. **007, edge case.** "Stops at 58 or lower forms no center at once" is wrong at exactly 58. L54:41 accepts a center of one price, and so does WX 022, as 012 says. Write "below 58".
4. **003, missing effect.** If counting starts with 92→66, DD of B also changes, to 58, since 76→58 becomes a touching Z segment. Only GG is mentioned.
5. **005, doubling rule.** Doubling the cut areas gives 16.13 for b (true 14.42) and 15.77 for c (true 8.13). "Estimates the whole group" fails for c, because c contains two separate groups. Say that the rule applies to one group that is still growing.
6. **005, the author's exact measure.** "He does not give it" needs R28:412–416. There a reader asks about lesson 15's 趋势平均力度, and the author answers that 「本ID那个指标 … 是精确」 but must be programmed. So the exact indicator is plausibly the lesson 15 average, with the lengths still missing. R29:331, which mentions measure theory, may mean something else.
7. **010, the 2990 case.**
   - The memo omits the author's counter-position. R105:597 says a third center is possible only if the new low forms no standard nested divergence, and that any reader of the lessons can judge this easily at the time. This stands directly against "can be confirmed only afterwards" and should be quoted. It also sharpens the memo's criticism.
   - The bracket with "99%" is labelled 娇注, the editor's note. Say so beside "perhaps his own".
8. **010, the 2245 case.** The sentence stands in a list introduced by 「有什么可百分百确定的呢」 (L69:41). This is useful context and not in the memo.
9. **002, case 2.** Path 10→16→13→24→18→22→15→30→20→25→12→20→14→26. Tested literally, 24 passes case 2 and 30 passes case 1. The end at 24 is "confirmed" although price has since made 30. The gap is in the book. Add "before price passes the assumed top", or list it in 013, since 000 promises a short list of gaps.
10. **008, citation.** "Unique and mechanical" is cited to L38:20, which has only the uniqueness. 机械化 is in L38:30.
11. **005, reproducibility.** The table cannot be reproduced from the text. Give the bars per segment (12, 8, 8, 8, 10, 6, 5, 6, 12, 6, 14, 10, 8, 12, 5, 10) and say that the averages start at 100.

## 4. Held up under attack
- **002:** the merge example in both directions, the fractal at 18, case 1 ending at 22, and case 2 ending at 24 with gap 16–18. Old and new stroke wording matches L77:49 and L81:117.
- **003–004:**
  - Edges from Z segments 1 and 3 equal the edges from all three segments, because the middle segment spans the gap between them.
  - All printed values for A and B are right, and 76 < 80.
  - "Extension" and "ending" gave consistent results on the cases I worked by hand. I found no order in which a later box overlaps the old one after a third-kind point.
- **005, at 12/26:**
  - Areas 14.42 and 8.13 (44%), and 8.07 and 7.88 (2%).
  - Heights 2.03 and 1.02; DIF −5.25 and −4.14.
  - The −1.38 is correct, at bar 65. Six more bars stay below zero after b.
  - The inner legs are 1.52 and 3.96.
- **005, at 24/52:** 11.82, 3.80 and 4.91 are right.
- **007:** the midpoint table, and the one-way statement under the strict edge rule.
- **008:** both readings of the path, the four states, and 64.
- **Negative claims, searched over the local lessons and replies:**
  - I found no data test. L38:34 only suggests computing over history, and L13:28 only asserts a rate of about 90%.
  - I found no later proof that divergence gives a turn, and no number for "near" zero.
- **007 and 013 on the author:** small-to-large has only a necessary condition (L44:34). The conflict between L37:24 and L44:22 is real.
- **012:**
  - All named files exist. The commit and date are right.
  - The counts 10,060, 6,200, 3,027, 480, 53 and 8 match memo 035.
  - The strict edge rule and zero-height centers are confirmed in code and in WX 022.
  - WX 023 and WX 025 have empty definition sections. WX 024 does not, and the memo does not say otherwise.
- **Figures:** 1, 2, 5, 7, 8, 10–15 and 17 agree with the text, apart from the points above.

## 5. Not checked
- The W citations were checked only against `part4_missing_lessons.md`, not on the blog.
- Figures 3, 4, 6, 9 and 16 were not opened. The charts inside the source lessons were not opened either.
- The index prices in 010 were not checked against market data.
- The TDS test suite and pipeline were not run. I ran only the center scanner.
- The keyword search can miss paraphrases. The corpus was not read in full.
- Pinyin, reference links and the PDF were not checked.

Scratch scripts: `g.py`, `geo.py`, `macd.py` and `seg.py`, in `/Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/scratch_b/`.
