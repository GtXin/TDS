# Pass A (constructive) — memo036 draft.md

Adapted review for Markdown: no TeX scripts, upstream lint, tracker or ledger notes were run. This is not a full proof audit or a formal verification. Computed results hold for this one example only.

Line numbers refer to /Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/draft/draft.md.
Scratch is in /Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/reviews/scratch_a/ (`ex.py`, `warm.py`, `cites.py`, `cites.txt`).

**Verdict:** no blocking finding. There are 7 major findings, to fix before publishing, and 18 minor ones. All printed example numbers are arithmetically right. The main problems are three "the lessons do not…" statements that the book contradicts, and three overstated conclusions.

## Major findings

**M1. First segment of a center (003 line 133; 013 Q1 line 496)**
- Claim: "The lessons do not state this rule. We infer it from one count by the author [1, R102:332]."
- Evidence: the author states it in replies.
  - R25:244 answers why centers in a rise are 下上下: 「在上升中形成中枢的地方必然对应着调整，当然是从高点开始算起，自然就是下上下的」.
  - R64:531, on 下上下 in a rise: 「准确说，在标准分解中，可以这样认为。但首先你要明白结合律与分解多样性的关系」.
  - L20 (just above line 66) says centers form in two ways, 回升 and 回调. L20:66 says the 回升 kind is fixed by the upward pieces.
- R102:332 (four segments down, no center yet) is consistent with the rule but weak evidence for it.
- Repair: "Lesson text does not state this directly, but the author does in replies: in a rise the center is counted from the high, so it runs down-up-down [1, R25:244], and this holds 'in standard decomposition' [1, R64:531]. A fall is the mirror image." Q1 then becomes a question of authority (reply, plus the caveat about several readings), not of silence.

**M2. Where the strength measurement stops (005 line 217; Figure 10; 013 Q4)**
- Claims: "the lessons do not give one", "The area test also passes only just", and with averages 24/52 "the test fails on the same prices".
- Evidence: the lessons do give rules, and they point to the whole hump.
  - L24:28: when the bars stop lengthening quickly, 「把已经出现的面积乘2，就可以当成是该段的面积」.
  - L24:36 sums whole columns (「把三个红柱子的面积加起来」).
  - L15:50 bounds the area by the two crossings of the averages.
- The memo cuts b at bar 46, exactly where its histogram is deepest. Recomputed, summing whole humps below zero:

| Averages | b, cut at move end (memo) | c, cut | b, whole hump | c, whole humps |
|---|---|---|---|---|
| 12/26 | 8.07 | 7.88 | 14.42 | 6.36 + 1.77 = 8.13 |
| 24/52 | 3.80 | 4.91 | 11.82 | 3.89 + 1.35 = 5.24 |
| 16/35 | 5.88 | 6.19 | 12.87 | 5.00 + 1.47 = 6.47 |

- So "only just" and "fails" come mainly from the memo's own cut. With whole humps the test passes clearly for 6/13, 12/26, 16/35 and 24/52.
- The cut version is also fragile to the chosen bar counts. With b lasting 9 bars in place of 10, the areas are 7.17 and 7.74, and the test fails at 12/26.
- Repair: say the cut is ours, cite L24:28 and L15:50, and report both measurements. The better lesson is: "the stopping rule changes the result more than the averages do". Change the Figure 10 label "only just smaller" to match.

**M3. "We found no exact measure of strength in any lesson" (005 line 219; echoed at lines 16 and 439)**
- This contradicts the memo's own table at line 459. L15:50 defines 趋势力度 (area between two averages) and L15:54 defines 趋势平均力度 (that area divided by time).
- The author also says an exact version exists and withholds it.
  - R28:416, on his own indicator: 「那东西是精确，但用起来很麻烦，还要自己编指标」.
  - R29:331: 「背驰也是有精确定义的……需要用到测度论里很多的知识」.
- Repair: "Lesson 15 defines two area measures from moving averages, without fixing their lengths. Later lessons use MACD as an approximation. The author says an exact definition exists but does not give it [1, R29:331]."
- This strengthens section 010. Also add R29:331 to the row at line 421: he says a proof exists and that he cannot give it yet.

**M4. Missing MACD precondition (005 lines 203–211)**
- L24:24 makes it part of the test that the center between the two moves generally pulls DIF and DEA back near zero (「回拉到0轴附近」). L25:34 says the same. The memo omits it.
- In the example DIF recovers from −5.25 only to −1.38 (bar 65), and DEA is still about −2. "Near zero" is not clearly met.
- Repair: add the condition and say that the example meets it only loosely, and that "near" has no number.

**M5. "Any claim about profit has to come from dynamics" (010 line 439)**
- This does not follow from the sentence before it, and it conflicts with the author.
  - He derives profit for the second kind from completion, which is geometry: L17:67 (「这样的买点是绝对安全的」) and L21:38 (「赢利是必然的」).
  - He does the same for the third kind at L20:76.
- The logic gap: that a division fits every path says nothing about the future. But the frequency of what follows a geometric event, such as a third-kind point, could still carry information. That is an empirical question and needs no strength measure.
- Related: L17:57 argues principle 2 by assuming that trading never stops. That sits badly with "no condition at all" (L72:39).
- Repair: "This memo's view: the fit alone supports no profit claim. The author argues that the second and third kinds must profit because every movement must complete [1, L17:67] [1, L20:76], but he gives no size, time limit or cost. A profit claim would need data on what follows each point."

**M6. Which center, and which level, the point at 76 belongs to (006 lines 254–257; 007 lines 301–305; 008 line 334; Figures 14, 15)**
- Line 254 says the test uses the nearest center. Line 257 then tests 76 against B (74). By section 007 the nearest center at that moment is the later one, [58, 64].
- My scan finds 76 to be the first third-kind buy point of that later center as well (76 > 64), so the number survives but the reasoning does not.
- Section 007 says the stage ends at 76. Section 008 and Figure 15 let the "larger center, still growing" run on past 88.
- 76 is a third-kind point of lowest-level centers. A larger center would need a departure and a return one level up. Lesson 108 speaks of the center started by the first-kind point.
- Repair:
  - In 006: "76 lies above the later center [58, 64] and also above B, so it is a third-kind point of both."
  - In 007: say at which level the stage ends.
  - In 008 and Figure 15: say "still growing at the next level", or end the bracket at 76.

**M7. "All three kinds of points are defined on top of it" (013 line 507)**
- The third kind is defined on a center, not on a trend (L20:74). Q3 concerns the edges of larger centers and does not decide what is a trend at the current level.
- Repair: "Questions 1 and 2 decide whether two centers form a trend, and so whether a divergence and a first-kind point can exist. Questions 1 and 3 fix the edges, and so the third-kind points."

## Minor findings

1. **011 line 466.** "The phrase 走势必完美 keeps its name". Lesson 17 writes 走势**终**完美 (title and L17:29). 必 appears in lesson text by L21:38 with the old meaning. Repair: "Lesson 17 has 走势终完美. Lesson 21 already writes 走势必完美 in the same sense, and lesson 101 gives that phrase a new one."
2. **011 line 460.** Second point below the first "not settled in the early lessons". L53:30 already allows a new extreme with consolidation divergence, and R54:157 confirms it (「当然有可能，虽然很少见」). Repair: "allowed in passing [1, L53:30]".
3. **007 line 287, minimum return.** The argument as shown covers only rebounds above 58 and below 66. At 58 or lower the three moves share no interval (checked at 52, 55, 57, 58), so no third center appears. Above 58 a center appears, and it is separate below 66 and touching at 66 or more. Add: "A still smaller rebound forms no center at once. The argument then has to wait for further pieces." This also supports "outline of a proof".
4. **007 line 285.** "Some lessons say more loosely" has no citation. Use L25:32, L70 (last paragraph quoted there) or W98:3. L29:47 also requires outcomes 2 and 3 to touch the last center itself, so DD is the minimum for outcome 1.
5. **007 lines 310–319.** $m_n$ uses $d_n, g_n$, which 003 defines for Z segments only, but the table includes non-Z swings. L92 means every swing (「每一个次级震荡区间」). Say so. The table also skips 64→52 (58), 52→70 (61), 70→57 (63.5) and 57→80 (68.5) without notice.
6. **007 line 301.** Lesson 108 also says that a third-kind *sell* point appearing first means the bottom failed (W108:1). Add it, since it supports "known only when complete".
7. **010 line 423.** "Claimed, with one example" understates L99:41. It begins 「由此可见」 and is drawn from the preceding argument that connecting moves are always of a lower level than centers. Use "argued from how charts are divided; no full proof".
8. **010 line 436.** "It is argued here that this is the normal situation" rests on two selected cases. In the 2245 case the premise was directly observable, so it differs from 2990. Weaken to "These two cases suggest…" and "a conditional whose premise can be confirmed only afterwards".
9. **010 line 412.** "There is little doubt that the construction is more exact than most chart reading" is an unsupported opinion of ours. Mark it as "This memo" or delete it.
10. **010 line 441.** The two quoted sentences also pull against each other. If an extension may never end (L18:40), a third-kind point need not come (L54:67). Worth one clause.
11. **008 line 354.** "The list is complete, so every outcome has a prepared answer" is stated as fact. It is the author's claim (L100:31). Add "The author holds that".
12. **009 line 395.** "It does not mean an automatic signal" is our gloss. Lesson 38 gives an explicit program (「这是一个机械化操作，按程式来就行」), and the notes record W91:20 as saying a computer could trade some states. Label it as ours or qualify it.
13. **009 line 402.** "Whether one bar may belong to two zones" is listed as not given. L46:25 answers it for two-zone days: at least one bar lies between the zones, and 「具有单边区间的K线不从属任何一个中枢」. That excludes sharing. Replace the entry or use "–".
14. **003 line 136.** L70:26 and the lines after it list: new center up, new center down, or extension/expansion. The names 延伸, 新生, 扩张 there are the editor's. The logical set is the same. Cite L20 for the three-way split, or add "sorted differently there".
15. **003 line 147.** "Each group is treated as one line" is in L54:61, not L57:44. L57:44 gives the 3+3+3 grouping. Swap the citations.
16. **002 line 87.** "Recommends" is a little strong for 「可以用新标准」. Use "suggests" or "allows".
17. **013 line 496.** On this very path the WX 022 rule (earliest three, next search after the leaving segment) gives A starting at 100→80 but B starting at 66→74, with the same boxes [82, 90] and [68, 74]. So the contrast does not arise for B. For A, counting downward Z segments would let 92→66 count and lower DD to 66. Say this, or drop the implied clash.
18. **011 line 461.** "The same, with a larger center first" is our reconciliation of L29:35 and L99:41. L29:47 calls a same-level reverse rise normal. Mark it as ours.

## Figures (all 17 previews viewed)

- **F10:** numbers and shading match the data. The label needs the M2 change. The grey bars after bar 46 already show the part left out.
- **F14:** 66→74→68 is drawn grey and 68→76 dark, although all three belong to B. Grey meant "not counted" in Figure 6. Draw all three alike. The dotted outline also cuts off the low at 52 and the swing to 57, which belong to the later center.
- **F15:** the bracket runs past 76 and 88 (see M6).
- **F7, F8, F14:** nothing says that the dotted outline is not the larger center's price range. Add a few words to the captions.
- **F1–F6, F9, F11–F13, F16, F17:** they agree with caption, text and data. F17 shows five bold changes, as its alt text says.
- `draft/figure_briefs.md` still uses the old numbering (f14 two readings, f15 timeline) and is out of date.

## Checked and found right

**Recomputed with my own code**
- Merge to [13, 18], or [12, 16] downward, and the top fractal at 18.
- Both Figure 4 strokes, worked by hand: the left has one free merged bar, the right has none and three raw bars between the extremes.
- Segment cases: case 1 elements, overlap 16–18, end at 22. Case 2 gap 16–18, second sequence a valid bottom fractal, end at 24.
- A: 82/90/80/92. B: 68/74/66/76. Trend, since 76 < 80.
- Counting from 92→66: edges unchanged, GG 92, so a larger center.
- Third-kind sells at 74 and 64. Third-kind buy at 76.
- The four divergence conditions as the memo states them.
- MACD: 8.07/7.88, 2.03/1.02, −4.69/−4.14, low −5.25 two bars after b, six more negative bars, legs 3.96/1.52, and 24/52 = 3.80/4.91. These are right given the memo's cut.
- The 63 case: center [58, 63], high 64 < 66.
- Later center [58, 64], GG 70 ≥ 66, boxes apart. Second kind at 57.
- All six table midpoints.
- 4×4×4 = 64.
- Average classes: eight averages give nine classes, index 1 to 9.

**Source lines opened and judged faithful**
- 002: inclusion, merge direction, equal end, fractals, old and new stroke, feature sequence, both end cases, assume-and-test, standardization.
- 003: definition, ZD/ZG/GG/DD, end of a center, nine pieces, two groupings.
- Touching the edge: L20:74 「不跌破」 means outside. L54:31 with d1 = g2 means still inside. The memo is right.
- 004: definitions, principles, theorems, f1/f2, level is not time.
- 005: L37 conditions, consolidation divergence, nesting and its limit, lesson 61's four layers, 类背驰.
- 006: three kinds, first return, nearest center, and all three second-kind cases, with the labels strongest, general and weakest correctly matched.
- 007: three outcomes (「以上」 includes the same level, confirmed by L29:47), DD as minimum, healthy or dangerous, midpoint converse, small-to-large as necessary only.
- 008: associativity, two readings, same-level decomposition, the lesson 100 table.
- State pairs and links, against the part 4 notes.
- 009: the five position cases.
- 010: cases 2245 and 2990, including the separation of the author's and the editor's words.
- 011: the remaining table rows.
- 013: Q5 (L37:24 against L44:22), Q8, Q9.
- 012: memo 035 sample counts and the empty definition sections of WX 023 and WX 025.

## Not checked

- The author's web pages. All `W` citations were compared only with `notes/part4_missing_lessons.md`.
- The proof of stroke uniqueness (L77:51). I checked only that the lesson argues it.
- "None found later" and "no test on data" as full-corpus negatives. I ran keyword searches only.
- Most source images, including the lesson 54, 57 and 61 charts behind the text.
- Section 012 code files and states against the repository, and KWX 012–014.
- Links in the reference list, the PDF, and the pinyin beyond a quick read.
- The SVG files themselves; I viewed only the PNG previews.
