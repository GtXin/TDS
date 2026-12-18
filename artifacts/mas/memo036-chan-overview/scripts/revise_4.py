"""Corrections after independent logic review B. Every replacement must match exactly once."""
import pathlib

p = pathlib.Path("/Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/draft/draft.md")
t = p.read_text(encoding="utf-8")
pairs = [
    # 001
    ("It rises to 80 and falls back only to 76, which is still above center B. The old center has been left upward, and 76 is the third kind.",
     "It rises to 80 and falls back only to 76, which is still above the zone where price had been swinging. That zone has been left upward, and 76 is the third kind."),
    # 002
    ("but the second sequence of case 2 is merged strictly [1, L78:66].",
     "but the second sequence of case 2 is merged strictly [1, L78:66]. If price passes the assumed top before that second sequence turns, the old segment simply goes on [1, L78:64]."),
    # 003
    ("but GG would rise from 76 to 92.", "but GG would rise from 76 to 92, and DD would fall from 66 to 58, since 76→58 would then count as well."),
    # 004
    ("The lessons argue the second from the fact that up, down and up again always share a price range at some level [1, L17:57].",
     "The lessons argue the second from the statement that up, down and up again always produce a center at some level [1, L17:57]. "
     "Three pieces in a row need not overlap at their own level, however. In the example 82→92, 92→66 and 66→74 share no price."),
    # 005
    ("In the example DIF comes back from −5.25 to −1.38, which meets the condition only loosely, and the lessons give no number for \"near\".",
     "In the example DIF comes back from −5.25 to −1.38 and DEA only to −1.98. This meets the condition loosely at best, and the lessons give no number for \"near\"."),
    ("[1, L24:28], which estimates the whole group of bars below zero.", "[1, L24:28], which estimates one whole group of bars below zero while it is still growing."),
    ("The way of measuring can change the answer. With averages of 24 and 52 bars in place of 12 and 26, the whole groups still show c as weaker, with 11.82 for b and 5.24 for c. "
     "The areas cut at the end of the move become 3.80 and 4.91, and the test fails on the same prices. A specification has to say where the measurement stops. "
     "The bar counts are our own choice, so these values show how the test works and prove nothing about markets.",
     "The settings can change the answer. With averages of 24 and 52 bars in place of 12 and 26, three signs disagree on the same prices.\n"
     "- The whole groups still show c as weaker, with 11.82 for b and 5.23 for c.\n"
     "- The areas cut at the end of the move show c as stronger, with 3.80 and 4.91.\n"
     "- The lowest DIF also shows c as stronger, with −5.91 and −6.17.\n\n"
     "Moreover DIF comes back only to −4.56 and DEA to −4.62. The author would then say that the condition fails and that the test does not apply [1, R27:476]. "
     "So the settings decide not only the result but also whether the test may be used. "
     "The segments of the example last 12, 8, 8, 8, 10, 6, 5, 6, 12, 6, 14, 10, 8, 12, 5 and 10 bars, and the averages start at 100. "
     "These counts are our own choice, so the values show how the test works and prove nothing about markets."),
    ("He does not give it.", "He does not give it. Another reply calls his own indicator exact but too laborious for most readers, "
     "in answer to a question about the second measure of lesson 15 [1, R28:416]. The two replies may mean different things."),
    # 006
    ("It also stays above 74, the upper edge of B, so 76 is a third-kind point of both.",
     "That center is the nearest one, so 76 is its third-kind point. The pullback also clears 74, the upper edge of B, "
     "and lesson 101 counts the three kinds as results of the swings that began at the last center of the fall [1, L101:42]."),
    ("The first and the third kind can never be the same point, since one lies below the center and the other above it [1, L21:40].",
     "On one level and for the same center, the first and the third kind can never be the same point, since one lies below the center and the other above it [1, L21:40]. "
     "Across levels they can. If the whole fall to 52 were the first return to an older, larger center whose upper edge is 50, then 52 would be a first-kind point of the small level and a third-kind point of the large one."),
    # 007
    ("Although lesson 25 says more loosely that price falls back at least into the last center [1, L25:30], a later comment again names its swing range as the minimum [1, R88:170], and that reading is used here.",
     "A later comment again names the swing range [1, R88:170]. Other passages promise more, a return into the center itself [1, L25:30] [1, L70:40], "
     "and lesson 98 says that a return to the original center is the only thing the theory can guarantee [2, W98:3]. "
     "We use DD, since lesson 29 is the only place that gives an argument."),
    ("A rebound that stops at 58 or lower forms no center at once, and the argument then has to wait for further pieces.\n",
     "\n\nThe argument has two gaps.\n"
     "- A rebound that stops below 58 forms no center at once, and one has to wait for further pieces.\n"
     "- The return before the last push matters as well. If it had reached 67 in place of 64, it would still be a third-kind sell point, because 67 is below 68. "
     "With a rebound to 63 the new center would be [58, 63], but its highest point of 67 would touch the swing range of B. "
     "By the rule of section 003 this is an expansion of B and not a third center. The rebound has then stopped below 66, and nothing contradicts it. "
     "This counterexample is ours.\n"),
    ("whose highest point of 70 reaches into the range of B.", "whose swings have reached 70 and so touch the range of B."),
    ("| 80→76 | 78 | above; 76 is the third-kind buy point |", "| 80→76 | 78 | above; 76 is the third-kind buy point of section 006 |"),
    # 008
    ("The author claims that this division is unique and mechanical [1, L38:20].", "The author claims that this division is unique [1, L38:20] and suits mechanical work [1, L38:30]."),
    # 010
    ("| outline of a proof, if the center was the last |", "| outline of a proof, with the gaps shown in section 007 |"),
    ("a structure like a third-kind buy point would form on the monthly chart [1, L69:45].",
     "a structure like a third-kind buy point would form on the monthly chart [1, L69:45]. The sentence stands in a list that answers the question of what can be said with 100 percent certainty [1, L69:41]."),
    ("He allowed in general for a third large center [1, R105:597]. He still judged that the fall then running was the last one, and a bracket in the local copy, perhaps his own, puts this at 99% rather than 100% [1, R105:609].",
     "He allowed for a third large center, but only if the new low formed no standard nested divergence, and he added that any reader of the lessons could judge this easily at the time [1, R105:597]. "
     "He judged that the fall then running was the last one. A bracket marked as the editor's puts this at 99% rather than 100% [1, R105:609]."),
    ("Again the theorem survives, whereas the judgment that its condition held appears to have been wrong.",
     "Again the conditional sentence is not refuted, whereas the judgment that its condition held appears to have been wrong, and it was the author's own judgment."),
    ("whereas \"finally finished\" can be confirmed only afterwards.", "whereas \"finally finished\" was judged at the time and turned out wrong only afterwards."),
    ("A third-kind point will appear if the time is long enough [1, L54:67], yet an extension may go on without end [1, L18:40]. With no time limit, no finite chart can contradict either sentence. "
     "The two also pull against each other, since a center that extends without end never shows its third-kind point.",
     "A third-kind point will appear if the time is long enough [1, L54:67]. With no time limit, no finite chart can contradict that sentence. "
     "Lesson 18 even let an extension go on without end [1, L18:40]. Lesson 33 removes this at one level, since nine pieces make a larger center, but it sets no limit for the larger one."),
    # 011
    ("| Touching the edge of a center | counts as outside",
     "| Long extension | never makes a larger center [1, L20:50] | nine pieces make one [1, L33:16] |\n| Touching the edge of a center | counts as outside"),
    # 013
    ("On the worked example both give the same two boxes, although WX 022 starts A one segment earlier. They may differ on other charts.",
     "On the worked example both give the same two boxes, but WX 022 starts A one segment earlier, at 100→80. The Z segments of A are then the downward ones. "
     "If the leaving segment 92→66 enters its range, DD of A falls to 66 and the trend becomes a larger center."),
    ("\n\nQuestions 1, 2 and 3 come first.",
     "\n11. **How far must a rebound go after a divergence?** Lesson 29 says DD, and other passages say the center itself. Section 007 shows a path on which even DD is not reached.\n\nQuestions 1, 2 and 3 come first."),
]
bad = [(t.count(a), a[:90]) for a, _ in pairs if t.count(a) != 1]
assert not bad, bad
for a, b in pairs:
    t = t.replace(a, b)
t = t.replace("raises no such difficulty. \n\nThe argument", "raises no such difficulty.\n\nThe argument")
p.write_text(t, encoding="utf-8")
print("ok", len(t.split()), "words")

# the counterexample, recomputed
P = [100, 80, 90, 82, 92, 66, 74, 68, 76, 58, 67, 52, 63]
s = [tuple(sorted(P[i:i + 2])) for i in range(12)]
zd, zg = max(x[0] for x in s[9:12]), min(x[1] for x in s[9:12])
gg = max(s[9][1], s[11][1])
assert (zd, zg, gg) == (58, 63, 67) and 67 < 68 and gg >= 66 and 63 < 66
assert max(82, 66, 66) > min(92, 92, 74) or (max(82, 66, 66), min(92, 92, 74)) == (82, 74)
print("counterexample holds")
