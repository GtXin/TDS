"""Coordinator additions to the draft: side tools, two figures, renumbering, logo."""
import pathlib

p = pathlib.Path("/Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/draft/draft.md")
t = p.read_text(encoding="utf-8")


def sub(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70])
    t = t.replace(old, new)


sub("# Chan Theory: An Overview from the Original Lessons\n",
    "# Chan Theory: An Overview from the Original Lessons\n\n"
    '<img src="memoWX_036_ChanTheoryOverview/Eyegorithm_logo_crop.png" width="220" alt="Eyegorithm logo">\n')

# later figures first, so that numbers stay unique
sub("f15_timeline.svg", "f17_timeline.svg")
sub("**Figure 15.** The main changes", "**Figure 17.** The main changes")
sub("Figure 15 shows the main turns", "Figure 17 shows the main turns")
sub("f14_two_readings.svg", "f15_two_readings.svg")
sub("**Figure 14.** Two readings", "**Figure 15.** Two readings")

sub("A bottom is thus known only when it is complete.\n",
    "A bottom is thus known only when it is complete (Figure 14).\n\n"
    "![The stage between the first and the third kind of point, with center B and the center after it]"
    "(memoWX_036_ChanTheoryOverview/f14_in_between.svg)\n\n"
    "**Figure 14.** The stage in between. It is the shaded part, from 52 to 76. The swings after 52 reach back "
    "into the range of center B, and only the third-kind point at 76 ends the stage.\n")

sub("Only the states with a 0 leave a choice [2, W91:12].",
    "![The four states of a stroke and the links between them]"
    "(memoWX_036_ChanTheoryOverview/f16_states.svg)\n\n"
    "**Figure 16.** The four states. From an extending stroke there is one way on. From a forming fractal there are two.\n\n"
    "Only the states with a 0 leave a choice [2, W91:12].")

sub("It means that each case has an answer prepared in advance. It does not mean an automatic signal.\n",
    "It means that each case has an answer prepared in advance. It does not mean an automatic signal.\n\n"
    "### Side tools\n"
    "Some lessons add simple aids. They are not needed for the construction in sections 002 to 006, and the author presents them as helpers.\n\n"
    "| Tool | What it does | What is not given |\n"
    "|---|---|---|\n"
    "| Classes of a trading day [1, L46:25] | Sorts a day by its eight 30-minute bars into days with one, two or no overlap zones | Whether one bar may belong to two zones |\n"
    "| Narrowing Bollinger bands [2, W90:8] | Hints that an in-between stage is ending; a 5-minute stage is read on the 30-minute bands | Band settings and a measure of \"narrow\" |\n"
    "| MACD zero line [2, W103:7] | A filter for beginners: stay away while both MACD lines are below zero | – |\n"
    "| Classes by moving averages [2, W106:14] | Sorts stocks into nine classes by the shortest of eight averages (5, 13, 21, 34, 55, 89, 144, 233) that a rebound has not yet conquered | What exactly counts as \"conquered\" |\n"
    "| Sector strength index [2, W106:20] | The mean class number of the stocks in a sector, from 1 to 9 | Weights of the stocks |\n"
    "| Handling a rebound [2, W107:10] | A rebound of one level is worked in the rhythm of the level below | – |\n\n"
    "The sector index compares where stocks stand. It is not the missing measure of strength in a divergence (背驰).\n")

p.write_text(t, encoding="utf-8")
print("ok", t.count("**Figure "), "figures")
