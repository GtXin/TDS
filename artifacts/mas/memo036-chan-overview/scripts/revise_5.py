"""Teaching-review repairs: order of 003, 005, 007; later center; self-check; new figure numbers."""
import pathlib
import re

p = pathlib.Path("/Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/draft/draft.md")
t = p.read_text(encoding="utf-8")
D = "memoWX_036_ChanTheoryOverview/"


def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:100])
    t = t.replace(a, b)


def section(start, end, new):
    """Replace everything from the line `start` up to (not including) the line `end`."""
    global t
    i, j = t.index(start), t.index(end)
    assert i < j and t.count(start) == 1 and t.count(end) == 1, start
    t = t[:i] + new + t[j:]


# ---- new figure numbers first, on the old text
files = {"f08_movement_types": "f09_movement_types", "f09_levels": "f10_levels", "f10_divergence_macd": "f11_divergence_macd",
         "f11_nesting": "f13_nesting", "f12_three_points": "f14_three_points", "f13_minimum_return": "f15_minimum_return",
         "f14_in_between": "f16_in_between", "f15_two_readings": "f17_two_readings", "f16_states": "f18_states", "f17_timeline": "f19_timeline"}
t = re.sub("|".join(files), lambda m: files[m[0]], t)
num = {8: 9, 9: 10, 10: 11, 11: 13, 12: 14, 13: 15, 14: 16, 15: 17, 16: 18, 17: 19}
t = re.sub(r"\bFigure (\d+)", lambda m: f"Figure {num.get(int(m[1]), int(m[1]))}", t)
sub("as it is in Figures 8 and 12.", "as it is in Figures 8, 9, 14 and 15.")

# ---- 001
sub("Every corner of the line is the end of a segment. The prices have no unit, and the number of bars in each segment was chosen by us.",
    "Each straight line stands for a whole segment, and its strokes are not drawn. The prices have no unit. We chose the lengths of the sixteen segments as "
    "12, 8, 8, 8, 10, 6, 5, 6, 12, 6, 14, 10, 8, 12, 5 and 10 bars.")
sub("This last drop is weaker than the drop before it.", "This last drop is weaker than the drop before it. It takes 32 bars to fall 24, where the earlier one fell 26 in 10 bars.")
sub("which is still above the zone where price had been swinging. That zone has been left upward, and 76 is the third kind.",
    "which is still above both zones in which price had been swinging since 66. They have been left upward, and 76 is the third kind.")

# ---- 002
sub("Case 2 exists since a gap means", "Case 2 exists because a gap means")

# ---- 003
fig6 = t[t.index("![Center B with its three segments"):t.index("Which segment comes first matters.")]
fig7 = t[t.index("![Three small paths: extension"):t.index("A center ends when one piece leaves it")]
fig6 = fig6.replace("the four levels ZD", "the four prices ZD").replace(
    "The entering segment 92→66 is drawn in grey and is not counted.",
    "The segments in grey are not counted. The last of them shows the end of the center, because the return stops at 64, below 68.")
fig7 = fig7.replace("**Figure 7.** Three futures of a center.", "**Figure 7.** Three futures of a center. The right panel is the worked example itself.")
section("## 003 — The Center", "### Touching the edge", f"""## 003 — The Center
A center (中枢) marks a price range in which the market stayed for a while. It is the range shared by at least three pieces in a row. At the lowest level (级别) the pieces are segments (线段) [1, L63:23], and we use segments in this section. On higher levels the pieces are finished movement types (走势类型) of the next lower level [1, L17:45], which section 004 explains.

Every later statement is about a piece entering a center, staying around it or leaving it.

### Its edges
Center B in the example has the segments 66→74, 74→68 and 68→76. The second one starts where the first ends and ends where the third starts, so its two ends are already counted, and the first and the third are enough. The lessons call them Z segments. They run in the direction in which the center formed [1, L20:66], here upward.

Let $d_1$ and $g_1$ be the low and the high of the first segment, and $d_2$ and $g_2$ those of the third, which is the second Z segment. The edges are

$$ZD = \\max(d_1, d_2), \\qquad ZG = \\min(g_1, g_2)$$

and the center is the interval [ZD, ZG] [1, L20:68]. Two more numbers describe how far price has swung around it. DD is the lowest low and GG the highest high of all Z segments, and we call [DD, GG] the swing range. The letters are the book's own names.

For center B the Z segments are [66, 74] and [68, 76]. This gives ZD = 68, ZG = 74, DD = 66 and GG = 76. Center A, from 80→90→82→92, gives ZD = 82, ZG = 90, DD = 80 and GG = 92.

{fig6}Which segment comes first matters. In a fall we start counting with the first upward segment, so 92→66 belongs to the drop and not to the center. The author confirms this in replies for a rise, where the center is counted from the high and runs down, up, down [1, R25:244]. A fall is the mirror image. He adds that this holds in the standard division, since a chart can have other readings (section 008) [1, R64:531].

### How a center ends
A center ends when one piece leaves it and the next piece, coming back, does not return inside [1, L18:64]. In the example the fall 76→58 leaves center B, the return 58→64 stops below 68, and B is finished.

### What can happen next
The interval [ZD, ZG] is fixed by the first three segments. After that, only three things can happen [1, L20:70] [1, L20:72]. We say that two ranges touch when they share at least one price.
1. **Extension (延伸).** Later Z segments still touch [ZD, ZG], and the center goes on [1, L20:70].
2. **New center (新生).** The price leaves, and a new center of the same size forms whose swing range does not touch the old one [1, L20:36].
3. **Expansion (扩展).** A second center forms, but the two swing ranges touch. The two become part of one center of the next level [1, L20:72].

{fig7}### Nine pieces make a larger center
There is a second road to a larger center. An extension cannot grow without limit at one level. Six more pieces after the first three make nine, and nine pieces count as a center of the next level [1, L33:16]. They are grouped three by three [1, L57:44], and each group is treated as one line with one low and one high [1, L54:61].

![Nine segments in three groups, and the three groups as three lines with one box]({D}f08_nine_pieces.svg)

**Figure 8.** Nine pieces, grouped three by three. The groups cover [66, 76], [65, 76] and [65, 75], and they share [66, 75]. This is the box of the next level, while the first three segments alone give [68, 74].

Different groupings can give different edges for the same chart, as the author shows in lesson 54 [1, L54:61] [1, L54:65].

""")

# ---- 004
sub("The counting start from section 003 decides this result. With 92→66 counted into B, GG would be 92, the swing ranges would touch, and the same prices would give a larger center in place of a trend.",
    "The counting start from section 003 decides this result. If the count of B started with 92→66, the edges would stay at 68 and 74, but the Z segments would be the downward ones. "
    "GG would rise to 92, the swing ranges would touch, and the same prices would give a larger center in place of a trend.")
sub("1. Every movement type must end", "- **Principle 1.** Every movement type must end")
sub("2. Every finished movement type contains", "- **Principle 2.** Every finished movement type contains")
sub("3. Any movement can be divided", "- **Theorem 1.** Any movement can be divided")
sub("4. Any movement type consists", "- **Theorem 2.** Any movement type consists")
sub("The lessons argue the second from the statement", "The lessons argue principle 2 from the statement")

# ---- 005
sub("2. c contains a third-kind point of B, which means that B has really been left [1, L37:20].",
    "2. c contains a third-kind point of B [1, L37:20]. Here it is a sell point. Price leaves B downward, and the first return, to 64, stays below the lower edge at 68. Section 006 treats this kind of point in full.")
sub("All four hold here. The return to 64 stays below the edge of B at 68, and 52 is below 66.",
    "All four hold here. A and B are both built from segments and stand apart, b is one segment while c has three, and 52 is below 66.")
table = t[t.index("| Measure below zero |"):t.index("![Price with moves b and c marked")]
fig11 = t[t.index("![Price with moves b and c marked"):t.index("The settings can change the answer.")]
section("### Comparing strength", "### Narrowing the point", f"""### Comparing strength
The lessons compare b and c with an indicator called MACD, the moving average convergence/divergence. It is built from two smoothed averages of the closing price, a fast one over 12 bars and a slow one over 26.
- DIF is the fast average minus the slow one.
- DEA is a 9-bar smoothing of DIF.
- The histogram is DIF minus DEA, drawn as bars above and below zero.

A strong fall pulls DIF down fast and leaves a large area of histogram bars below zero. We call an unbroken run of such bars a group. The averages react late, so a group goes on after the move has ended. Move b has one group and move c has two.

The main test compares the area of the groups [1, L24:24]. The height of the histogram and the depth of DIF are also named as signs [1, L25:34].

{table}{fig11}The second row of the table stops counting at the last bar of each move, and there the difference nearly vanishes. The lessons count whole groups [1, L24:36], and for a group that is still growing lesson 24 gives a shortcut, twice the area seen when the bars stop growing quickly [1, L24:28].

One more condition belongs to the test. Center B should pull DIF and DEA back near zero between the two moves [1, L24:24]. In the example DIF comes back from −5.25 to −1.38 and DEA only to −1.98. This meets the condition loosely at best, and the lessons give no number for "near".

### How much the settings matter
With averages of 24 and 52 bars in place of 12 and 26, the signs disagree on the same prices.
- The whole groups still show c as weaker, with 11.82 for b and 5.23 for c.
- The areas cut at the end of the move show c as stronger, with 3.80 and 4.91.
- The lowest DIF also shows c as stronger, with −5.91 and −6.17.

Moreover DIF comes back only to −4.56 and DEA to −4.62. The author would then say that the condition fails and that the test does not apply [1, R27:476]. So the settings decide not only the result but also whether the test may be used. All these values come from a script that places the closing prices on the straight lines of Figure 2 and starts the averages at 100. They show how the test works and prove nothing about markets.

The author calls MACD an aid that is convenient but not exact [1, L24:14]. The order of work is fixed: centers first, then the two moves to compare, and the indicator last [1, L50:20]. Lesson 15 defines two other measures from a short and a long moving average, the area between them and that area divided by time [1, L15:50] [1, L15:54], but it leaves the lengths of the averages open. In replies the author says that an exact definition exists, but he does not give it [1, R29:331] [1, R28:416].

### Divergence around one center
The same comparison can be made around a single center. A move that leaves the center with less strength than an earlier one tends to fall back into it. This weaker form is called consolidation divergence (盘整背驰) [1, L27:16].

![One center with a strong drop before it and a weaker drop after it that returns into the box]({D}f12_consolidation_divergence.svg)

**Figure 12.** Consolidation divergence. The second drop reaches a new low at 62, but more slowly than the first, and price returns into the center.

""")

# ---- 006
sub(" The second gives a second chance, and it also serves when the first kind never appeared.", " The second gives a second chance.")
i, j = t.index("In the example the rise 57→80 leaves upward"), t.index("### The second kind has three cases")
t = t[:i] + """In the example we first need the nearest center. After B, the segments 58→64, 64→52 and 52→70 overlap. The upward ones are [58, 64] and [52, 70], so ZD = 58 and ZG = 64. This later center is the one that counts when price leaves upward with 57→80. The pullback 80→76 stays above 64, so 76 is its third-kind buy point. The pullback also clears 74, the upper edge of B, and lesson 101 counts all three kinds from the swings that began at the last center of the fall [1, L101:42].

On the way down there were two third-kind sell points. Price left center A with 92→66, and the return to 74 stayed below 82. It left center B with 76→58, and the return to 64 stayed below 68.

""" + t[j:]
sub("Left, the worked example. Middle, the second and third kind fall together at 76.",
    "Left, the worked example, with the third-kind sell point of B at 64 and the later center from 58 to 64. Middle, the second and third kind fall together at 76.")
sub("He also claims that the list is complete. Every point", "He also argues that the list is complete. Every point")
sub("The support is a list of cases. Section 010 comes back to it.", "The argument goes through the cases one by one, and section 010 comes back to it.")

# ---- 007
i, j = t.index("What is argued to be certain is much less"), t.index("The argument has two gaps.")
t = t[:i] + """What is argued to be certain is much less, namely a minimum return. After a fall, the rebound must at least reach DD, the lowest point of the swings around the last center [1, L29:41]. We use this rule, because lesson 29 is the only place that gives an argument for it.

The argument can be followed with the example. The last center is B, and its DD is 66. Suppose that the rebound from 52 had stopped at 63. The moves 58→64, 64→52 and 52→63 would then share the range 58 to 63, with a highest point of 64. This would be a third center, entirely below B, so B would not have been the last center, as was assumed. A rebound to 70 raises no such difficulty.

""" + t[j:]
i, j = t.index("![Two panels: the rebound reaches 70"), t.index("### The stage in between")
t = t[:i] + f"""![Three panels: the rebound reaches 70, stops at 63 and leaves a third center, or stops at 63 without one]({D}f15_minimum_return.svg)

**Figure 15.** The argument for the minimum return, and a path that escapes it. Left, the rebound passes 66. Middle, it stops at 63, and a third separate center appears. Right, it stops at 63 again, but the ranges touch and no third center appears.

The lessons do not agree on the distance either. A later comment again names the swing range [1, R88:170], while other passages promise a return into the center itself [1, L25:30] [1, L70:40]. Lesson 98 says that a return to the original center is the only thing the theory can guarantee [2, W98:3].

The argument also begins with "B is the last center". While the chart is still running, that is exactly what is not known.

""" + t[j:]
sub("- Lesson 99 claims that a finished movement", "- Lesson 99 argues that a finished movement")
i, j = t.index("In the example the swings after 52 join center B"), t.index("![The stage between the first and the third kind")
t = t[:i] + """Lesson 108 gives the stage exact ends for the case of a bottom. The bottom is the interval from the first-kind point to the first third-kind point of the center that it sets off. A third-kind buy point completes the bottom, and a third-kind sell point means that it has failed [2, W108:1]. A bottom is thus known only when it is complete.

In the example we let the stage run from 52 to 76. This is the view on the segment level. The swings after 52 also have an effect one level up. The later center, whose swings have reached 70, touches the range of B, so the two join in a larger center, partly from the old fall and partly from the rebound. That larger center is still open at 76 and at 88, because only larger pieces could leave it.

""" + t[j:]
sub("If it reaches back to the center before that, the old direction is in danger [1, L99:43] [1, L99:45].",
    "If it reaches back to the center before that, the old direction is in danger [1, L99:43] [1, L99:45]. In Figure 16 it grows around B, the last center of the fall. Had it reached back to A, the fall would have been in danger.")
sub("Every swing, in either direction, has a low $d_n$, a high $g_n$ and a midpoint $m_n = (d_n + g_n)/2$, and",
    "Here every swing counts, in either direction, and not only the Z segments. Swing n has a low $d_n$, a high $g_n$ and a midpoint $m_n = (d_n + g_n)/2$, and")

# ---- 008
sub("then give the connecting moves the most complete shape [1, L99:37].",
    "then give the connecting moves the most complete shape [1, L99:37]. Lesson 101 nevertheless claims that every movement has exactly one division [1, L101:54], and it does not say how this fits with several readings. "
    "We take the claim to hold for the rules of construction at one fixed level, and the choice to come from changing the level or the grouping.")

# ---- 009
sub("This section reports the author's own rules. They are not advice, and this memo has not tested them.",
    "This section reports the author's own rules. They are not advice, and this memo has not tested them. A position is the amount of shares held, and a full position uses all the money set aside for them.")
sub("| Hints that an in-between stage is ending;", "| The bands run on both sides of a moving average, and their width follows the recent variation of price. Narrow bands hint that an in-between stage is ending;")

# ---- 010
i, j = t.index("**The index at 2990, July 2008.**"), t.index("The two cases differ. The fall below 2245")
t = t[:i] + """**The index at 2990, July 2008.** The case has three parts.
- What the theory said: once the fall from 6124 was finally finished, a rebound above 2990 was guaranteed [1, R105:599].
- What the author judged: the fall then running was the last one [1, R105:609]. A third large center was possible only if the new low formed no standard nested divergence, and any reader of the lessons could judge this easily at the time [1, R105:597].
- What happened, according to the editor: the index did not get back to 2990, and a third center formed [1, R105:599].

Again the conditional sentence is not refuted, whereas the judgment that its condition held appears to have been wrong, and it was the author's own judgment.

""" + t[j:]

# ---- 011, 012
sub("Two of the changes deserve a comment.\n", "The segment rule and the phrase 走势必完美 need a comment.\n")
sub("Four points matter when the code is compared with the sections above.\n", "The code differs from the sections above, or limits them, in four ways.\n")

# ---- 013
i, j = t.index("\n\nQuestions 1, 2 and 3 come first."), t.index("\n\n## Terms")
first = t[i + 2:j]
t = t[:i] + t[j:]
sub("The list holds the questions that change a result.\n", "The list holds the questions that change a result.\n\n" + first + "\n")
sub("DD and GG decide between a trend (趋势) and a larger center.",
    "DD and GG decide between a trend (趋势) and a larger center. It is also open whether the piece that leaves a center still counts for its range.")
sub("\n\n## Terms", """

### Check yourself
1. In a fall the segments 40→50→44→53 form a center. What are its edges and its swing range?
2. Center A has DD = 80, and the center below it has GG = 81. Is this a trend?
3. In the worked example, suppose that the pullback from 80 had ended at 63. Is that a third-kind buy point?
4. Which statement comes with an argument, the minimum return or the single division of every movement?
5. Two programs draw the same boxes, but only one of them reports a trend. Which questions of the list above can explain this?

Answers: (1) [44, 50] and [40, 53]. (2) No, the ranges touch, so it is one larger center. (3) No, 63 is back inside [58, 64]. (4) The minimum return, although its argument has gaps. (5) Questions 1 and 2.

## Terms""")
sub("| extension, new center, expansion |", "| ZD, ZG | – | – | lower and upper edge of a center |\n| DD, GG | – | – | lowest and highest price of the Z segments; together the swing range |\n"
    "| Z segment | Z走势段 | Z zǒushì duàn | segment that runs in the direction in which the center formed |\n| extension, new center, expansion |")
sub("| consolidation divergence | 盘整背驰 |", "| MACD | – | – | indicator built from two moving averages, used as an aid to compare strength |\n| consolidation divergence | 盘整背驰 |")
t = re.sub(r"\n{3,}", "\n\n", t)
p.write_text(t, encoding="utf-8")

caps = [int(x) for x in re.findall(r"^\*\*Figure (\d+)\.\*\*", t, re.M)]
imgs = [int(x) for x in re.findall(r"\(" + D + r"f(\d+)_", t)]
assert caps == imgs == list(range(1, 20)), (caps, imgs)
print("ok; figures in order:", caps[-1])
