# Pass B, round 2: repairs and reconciliation (adapted review, not a formal verification)

There is no blocking problem. Two majors and four minors are open. Line numbers refer to the current `draft.md`.

## Open problems

**1. Major, line 348: healthy or endangered contradicts the larger center that is still open.**
- Lines 342 and 375 say the larger center is still open at 88, so 76→88 belongs to its swings.
- 88 lies inside center A, [82, 90]. The swings have therefore reached back to A, but line 348 speaks of this as something that did not happen.

Replace "In Figure 16 it grows around B, the last center of the fall. Had it reached back to A, the fall would have been in danger." with:
> In Figure 16 it forms around B, the last center of the fall, which is the healthy case. The later rise to 88 goes back into the range of center A. If that rise is still counted as a swing of the larger center, the old fall is in danger by this sign.

**2. Major, line 469: section 010 contradicts section 007.**
- Line 469 says "The second half may well be sound". Line 324 gives a counterexample to exactly that half.

Replace "The second half may well be sound, but a person at the screen needs the first half, and the theory hands that back to judgment." with:
> The second half has the gaps shown in section 007. Even where it holds, a person at the screen needs the first half, and the theory hands that back to judgment.

**3. Minor, line 381: "one fixed level" is not enough for a single division.**
- L54:53 allows either of two divisions of the same chart, both with 1-minute centers (「哪一种都可以」). They differ only in grouping.

Replace the last sentence of the paragraph with:
> Lesson 54 even gives two legal divisions on one level that differ only in the grouping [1, L54:53]. We therefore take the claim to hold only once the level and the rule for grouping are both fixed.

**4. Minor, line 245: R28:416 is cited for the wrong thing.**
- The reader there asks about lesson 15's average strength. The author calls *that indicator* exact but laborious. He has therefore described it, although without the lengths.

Replace "In replies the author says that an exact definition exists, but he does not give it [1, R29:331] [1, R28:416]." with:
> Asked about the second of these, the author calls his own indicator exact but laborious to program [1, R28:416]. In another reply he says that an exact definition of divergence exists and needs measure theory, but he does not give it [1, R29:331].

**5. Minor, line 545: "the entering segment" is ambiguous.**
- The sentence is true for B's entering segment. Counting A's entering segment alone leaves DD of A at 80 and the trend intact, as the end of the same item implies.

Replace the first sentence after the heading with:
> The worked example is a trend if the segment entering B, 92→66, is left out of B, and a larger center if it is counted.

**6. Minor, line 487: the nine-piece rule applies at every level.**

Replace the last sentence with:
> Lesson 33 removes this at one level, since nine pieces make a larger center. The same rule then applies to the larger center, so the growth from level to level has no limit.

## My first-round findings
- **M1:** repaired, with the counterexample, Figure 15 and question 11. The leftover is problem 2.
- **M2, M3, M4, M5, M7:** repaired.
- **M6:** repaired, with a new row in 011. The leftover is problem 6.
- **M8:** repaired. The leftover is problem 5.
- **Minors 1, 2, 3, 5, 7, 8, 10, 11:** repaired.
- **Minor 4:** the sentence was moved to 004, and what remains is correct.
- **Minor 6:** partly repaired, see problem 4.
- **Minor 9:** the coordinator is right. L78:64 says that if price makes a new extreme before the second-sequence fractal forms, the three stretches are one segment. The memo states this correctly, so I withdraw the "book gap" label.

## Pass A majors
- **M1 (first segment), M2 (where measurement stops), M3 (exact measure), M4 (near-zero condition), M5 (profit claim), M6 (center and level of 76), M7 (what questions 1–3 decide):** all repaired. For M3 only the citation in problem 4 remains.
- The two passes do not conflict on any major finding. On minimum return, Pass A's minor 3 covered rebounds below 58. My 67/63 path is the additional gap. Both are now in the memo.

## New content verified
- **Segments:** sixteen lengths, 140 bars in total. Move c takes 12 + 6 + 14 = 32 bars to fall 24, and b falls 26 in 10.
- **Nine pieces, Figure 8:** the groups are [66, 76], [65, 76] and [65, 75], sharing [66, 75]. Each group holds its own center, and all five Z segments touch [68, 74], so it is a true extension.
- **Figure 12:** the box is [68, 74], 62 is a new low below 66, and the return to 71 is inside the box.
- **Later center:** [58, 64], with 70 as its highest point when it forms. That swing range touches B's range [66, 76], as stated.
- **Sell points:** 74 is below 82 and 64 is below 68, so both are correct.
- **004:** with 92→66 counted first, the Z segments are the downward ones and GG is 92, so the ranges touch. The triple 82→92, 92→66, 66→74 shares no price.
- **Figure 15:** the left panel passes 66. The middle gives [58, 63] with top 64, separate from B. The right gives [58, 63] with top 67, touching B.
- **Section 005:** 5.23, −5.91, −6.17, −4.56, −4.62 and −1.98 match my calculation. L24:36 does add whole histogram columns.
- **Section 006:** the across-levels example with upper edge 50 is sound.
- **76:** sections 001, 006 and 007 and Figure 14 now agree. The segment-level stage ending at 76 is compatible with a higher-level center that stays open.
- **2990 and 2245:** the three-part split matches R105:597, 599 and 609. The "100 percent" context matches L69:41.
- **Self-check:** all five answers are correct. Answer 1 gives [44, 50] and [40, 53].
- **Figure numbers:** captions and text references run consistently from 1 to 19.
- **Terms:** I found no term in the rewritten parts of sections 003 and 005–007 used without a definition or a forward reference.

## Not checked
- W citations against the blog.
- New previews other than Figures 8, 11, 12, 14, 15 and 16.
- The PDF and links.
- `reviews/pedagogy.md` and the revise scripts. I did not open them, because the draft itself was enough for these checks.

My earlier scratch folder had been moved, so the new script is `/Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/reviews/scratch_b/round2.py`.
