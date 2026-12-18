"""Corrections after logic review A. Every replacement must match exactly once."""
import pathlib

ROOT = pathlib.Path("/Users/coder/Public/EngineGit/TDS")
p = ROOT / "artifacts/mas/memo036-chan-overview/draft/draft.md"
f = ROOT / "docs/memo/memoWX_036_ChanTheoryOverview/figures.py"


def apply(path, pairs):
    t = path.read_text(encoding="utf-8")
    bad = [(t.count(a), a[:80]) for a, _ in pairs if t.count(a) != 1]
    assert not bad, bad
    for a, b in pairs:
        t = t.replace(a, b)
    path.write_text(t, encoding="utf-8")


apply(p, [
    # 000
    ("The geometry is well defined up to a short list of gaps. The measure of strength is not, and no lesson proves that the method is profitable.",
     "The geometry is well defined up to a short list of gaps. The measure of strength is left approximate, and no lesson proves that the method is profitable."),
    # 002
    ("The author recommends the new one to readers, since", "The author allows readers to use the new one, since"),
    # 003
    ("The lessons do not state this rule. We infer it from one count by the author [1, R102:332]. If the count",
     "The author confirms this in replies. A center inside a rise is a correction, so it is counted from the high and runs down, up, down [1, R25:244]. "
     "A fall is the mirror image. He adds that this holds in the standard division, since a chart can have other readings (section 008) [1, R64:531]. If the count"),
    ("After that, only three things can happen [1, L70:26].", "After that, only three things can happen [1, L20:70] [1, L20:72]."),
    ("They are grouped three by three, and each group is treated as one line with one low and one high [1, L57:44].",
     "They are grouped three by three [1, L57:44], and each group is treated as one line with one low and one high [1, L54:61]."),
    ("The horizontal spacing is schematic, as it is in Figures 8 and 12.",
     "The dotted outline groups the two centers and shows no price range. The horizontal spacing is schematic, as it is in Figures 8 and 12."),
    ("and two centers whose swing ranges touch make one larger center.\n\nThe counting start",
     "and two centers whose swing ranges touch make one larger center. The dotted outline shows no price range.\n\nThe counting start"),
    # 005
    ("Each value below is taken only from the bars inside the move.",
     "One more condition belongs to the test. Center B should pull DIF and DEA back near zero between the two moves [1, L24:24]. "
     "In the example DIF comes back from −5.25 to −1.38, which meets the condition only loosely, and the lessons give no number for \"near\".\n\n"
     "The averages react late. When b ends at 66, the histogram is at its deepest, and it stays below zero for six more bars. "
     "Lesson 24 therefore doubles the area seen so far once the bars stop growing quickly [1, L24:28], which estimates the whole group of bars below zero. "
     "The table gives the whole groups first, and then the area cut off at the last bar of each move."),
    ("| Histogram area | 8.07 | 7.88 | yes, by about 2% |\n| Greatest histogram height | 2.03 | 1.02 | yes, by about half |\n| Lowest DIF | −4.69 | −4.14 | yes |",
     "| Histogram area, whole groups | 14.42 | 8.13 | yes, by about 44% |\n| Histogram area, cut at the end of the move | 8.07 | 7.88 | yes, by about 2% |\n"
     "| Greatest histogram height | 2.03 | 1.02 | yes, by about half |\n| Lowest DIF | −5.25 | −4.14 | yes |"),
    ("Move c reaches a lower price than b, with a smaller histogram area and half the height.",
     "Move c reaches a lower price than b, with a smaller histogram area and half the height. The dark bars belong to the groups that start in b and in c."),
    ("The averages react late. DIF goes on falling for two bars after b has ended, to −5.25, and the histogram stays below zero for six more bars. "
     "A rule for where the measurement stops is therefore part of the test, and the lessons do not give one. The area test also passes only just. "
     "With averages of 24 and 52 bars in place of 12 and 26, the area becomes 3.80 for b and 4.91 for c, and the test fails on the same prices. "
     "The bar counts are our own choice, so these values show how the test works and prove nothing about markets.",
     "The way of measuring can change the answer. With averages of 24 and 52 bars in place of 12 and 26, the whole groups still show c as weaker, with 11.82 for b and 5.24 for c. "
     "The areas cut at the end of the move become 3.80 and 4.91, and the test fails on the same prices. A specification has to say where the measurement stops. "
     "The bar counts are our own choice, so these values show how the test works and prove nothing about markets."),
    ("We found no exact measure of strength in any lesson.",
     "Lesson 15 does define two measures from a short and a long moving average, the area between them and that area divided by time [1, L15:50] [1, L15:54], "
     "but it leaves the lengths of the averages open. In a reply the author says that an exact definition of divergence exists and that it would be of no use to most readers [1, R29:331]. He does not give it."),
    # 006
    ("and the pullback 80→76 stays above 74, the upper edge of B. On the way down",
     "and the pullback 80→76 stays above 64, the upper edge of the later center from 58 to 64 that section 007 describes. It also stays above 74, the upper edge of B, so 76 is a third-kind point of both. On the way down"),
    # 007
    ("Although some lessons say more loosely that price returns \"into\" the last center, a later comment",
     "Although lesson 25 says more loosely that price falls back at least into the last center [1, L25:30], a later comment"),
    ("A rebound to 70 raises no such difficulty.\n",
     "A rebound to 70 raises no such difficulty. A rebound that stops at 58 or lower forms no center at once, and the argument then has to wait for further pieces.\n"),
    ("The stage runs from 52 to the third-kind point at 76, and lesson 108 defines a bottom as just this interval [2, W108:1]. A bottom is thus known only when it is complete (Figure 14).",
     "Lesson 108 defines a bottom as the interval from the first-kind point to the first third-kind point of the center that it sets off. "
     "A third-kind buy point completes the bottom, and a third-kind sell point means that it has failed [2, W108:1]. "
     "In the example we let the stage run from 52 to 76, on the level of the segments (Figure 14). A bottom is thus known only when it is complete."),
    ("Each swing has a midpoint, $m_n = (d_n + g_n)/2$, and", "Every swing, in either direction, has a low $d_n$, a high $g_n$ and a midpoint $m_n = (d_n + g_n)/2$, and"),
    ("| Swing around B, with m = 71 | Midpoint | Against [68, 74] |", "| Some swings around B, with m = 71 | Midpoint | Against [68, 74] |"),
    # 008
    ("Center (中枢) B and everything after it belong to one growing larger center.",
     "Center (中枢) B and the swings after it belong to a larger center, one level up. That center is still open at 88, since a third-kind point of its own level would need larger pieces than these."),
    ("The smallest level must change first. The list is complete, so every outcome has a prepared answer, and no forecast is needed [1, L100:31].",
     "The smallest level must change first. The author holds that such a list is complete, so that every outcome has a prepared answer and no forecast is needed [1, L100:31]."),
    # 009
    ("It means that each case has an answer prepared in advance. It does not mean an automatic signal.\n\n### Side tools",
     "We read this as an answer prepared in advance for each case, and not as a finished trading program, although lesson 91 says that a computer could trade some of its states [2, W91:20].\n\n### Side tools"),
    ("into days with one, two or no overlap zones | Whether one bar may belong to two zones |", "into days with one, two or no overlap zones | – |"),
    # 010
    ("There is little doubt that the construction is more exact than most chart reading. How much of the certainty is actually carried by an argument is a separate question, and the answer differs",
     "How much of this certainty is actually carried by an argument differs"),
    ("| argued by cases |\n| Every divergence (背驰) makes a buy or sell point | [1, L24:18] | proof postponed [1, L24:20]; none found later |",
     "| argued by cases |\n| Every divergence (背驰) makes a buy or sell point | [1, L24:18] | proof postponed [1, L24:20]; a reply says it exists but cannot be given yet [1, R29:331]; none found later |"),
    ("| A larger center follows every finished movement | [1, L99:41] | claimed, with one example |",
     "| A larger center follows every finished movement | [1, L99:41] | argued from the way charts are divided; no full proof |"),
    ("It is argued here that this is the normal situation and not an accident. A statement that can never fail, whatever the chart does, places all of the risk in the premise.",
     "The two cases differ. The fall below 2245 could be seen at once, whereas \"finally finished\" can be confirmed only afterwards. "
     "This memo concludes that the second kind of premise is the serious one. A statement that can never fail, whatever the chart does, places all of the risk there."),
    ("Any claim about profit has to come from dynamics (动力学), and there the measure of strength is not defined exactly.",
     "The author does argue for profit from the geometry alone. Since every movement must be completed, one more push has to follow a second-kind point [1, L17:67], "
     "and a higher price has to follow a third-kind point even when only a consolidation (盘整) comes [1, L20:76]. He gives no size, no time limit and no cost for that push. "
     "Whether the points are profitable is therefore a question for data on what follows them, and the lessons contain no such data."),
    ("With no time limit, no finite chart can contradict either sentence.",
     "With no time limit, no finite chart can contradict either sentence. The two also pull against each other, since a center that extends without end never shows its third-kind point."),
    # 011
    ("| Second point below the first | not settled in the early lessons |", "| Second point below the first | allowed in passing [1, L53:30] |"),
    ("| the same, with a larger center first [1, L99:41] |", "| the same; we add that a larger center comes first [1, L99:41] |"),
    ("The phrase 走势必完美 keeps its name and changes its meaning. In lesson 17 it says that every movement type (走势类型) must end. In lesson 101 it says",
     "The phrase 走势必完美 changes its meaning. Lesson 17 has 走势终完美, every movement type (走势类型) must end, and lesson 21 already writes 走势必完美 in the same sense [1, L21:38]. In lesson 101 the phrase says"),
    # 013
    ("The worked example is a trend if the entering segment is left out, and a larger center if it is counted. WX 022 takes the earliest three overlapping segments [8], and this memo leaves the entering segment out.",
     "The worked example is a trend if the entering segment is left out, and a larger center if it is counted. The author counts from the high in a rise [1, R25:244]. "
     "WX 022 takes the earliest three overlapping segments [8]. On the worked example both give the same two boxes, although WX 022 starts A one segment earlier. They may differ on other charts."),
    ("Area, height and DIF can disagree, and the result can change with the averages, as section 005 shows. A specification must name one measure and its settings.",
     "Area, height and DIF can disagree, and the result can change with the place where the measurement stops, as section 005 shows. A specification must name one measure, its settings and its last bar."),
    ("Questions 1, 2 and 3 come first. They decide what counts as a trend, and divergence (背驰) and all three kinds of points are defined on top of it.",
     "Questions 1, 2 and 3 come first. The first two decide whether two centers form a trend, and so whether a divergence (背驰) and a first-kind point can exist at all. The first and the third fix the edges, and so the third-kind points."),
])

apply(f, [
    ("    in_moves = lambda k: (ex.b[0] < k <= ex.b[1] or ex.c[0] < k <= ex.c[1]) and ex.hist[k] < 0\n",
     "    groups = ((40, 52), (70, 79), (90, 96))  # whole groups below zero that start in b or c\n"
     "    assert all(ex.hist[a - 1] >= 0 and ex.hist[e + 1] >= 0 and max(ex.hist[a:e + 1]) < 0 for a, e in groups)\n"
     "    size = [-sum(ex.hist[a:e + 1]) for a, e in groups]\n"
     "    assert round(size[0], 2) == 14.42 and round(size[1] + size[2], 2) == 8.13\n"
     "    assert round(min(ex.dif[40:53]), 2) == -5.25\n"
     "    in_moves = lambda k: any(a <= k <= e for a, e in groups)\n"),
    ("    for r in (ex.b, ex.c):\n        assert round(-sum(ex.hist[k] for k in xs if in_moves(k) and r[0] < k <= r[1]), 2) == ex.measures(*r)[\"area\"]\n", ""),
    ('"area 8.07\\ngreatest height 2.03"', '"area 14.42\\ngreatest height 2.03"'),
    ('"area 7.88: only just smaller\\ngreatest height 1.02: half"', '"area 8.13 (6.36 + 1.77)\\ngreatest height 1.02"'),
    ('"below zero in b and c"', '"groups of b and c"'),
    ("    path(ax, PTS[5:8], color=GREY)\n    path(ax, PTS[7:])\n    corners(ax, PTS[7:], skip=(0,)", "    path(ax, PTS[5:])\n    corners(ax, PTS[7:], skip=(0,)"),
    ('    rounded(ax, 43.5, 53.2, 64.5, 28.3, fc="none", ec=EDGE, lw=1.1, ls=":", r=4, z=3, aspect=0.6).set_gid("solid")\n'
     '    txt(ax, 44.5, 83, "growing into one larger center", ha="left", va="bottom", size=8.5, color=EDGE)\n',
     '    bracket(ax, 46, 93.5, 82, "growing into one larger center", color=EDGE, open_right=True)\n'),
    ('"larger center (中枢), still growing"', '"part of a larger center (中枢), one level up"'),
])
print("ok")
