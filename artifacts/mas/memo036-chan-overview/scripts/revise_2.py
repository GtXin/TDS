"""Text fixes after the figures: MACD window, schematic spacing notes."""
import pathlib

p = pathlib.Path("/Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/draft/draft.md")
t = p.read_text(encoding="utf-8")


def sub(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70])
    t = t.replace(old, new)


sub("For the example the values are...",
    "Each value below is taken only from the bars inside the move.")
sub("The area test passes only just. With averages",
    "The averages react late. DIF goes on falling for two bars after b has ended, to −5.25, and the histogram "
    "stays below zero for six more bars. A rule for where the measurement stops is therefore part of the test, "
    "and the lessons do not give one. The area test also passes only just. With averages")
sub("and ends at 24 only when the second sequence turns.\n\n- Case 1",
    "and ends at 24 only when the second sequence turns. The horizontal spacing is schematic.\n\n- Case 1")
sub("The test between the second and the third compares the full swing ranges, not the boxes.",
    "The test between the second and the third compares the full swing ranges, not the boxes. "
    "The horizontal spacing is schematic, as it is in Figures 8 and 12.")
p.write_text(t, encoding="utf-8")
print("ok")
