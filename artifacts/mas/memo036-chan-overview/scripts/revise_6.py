"""Final corrections after the recheck."""
import pathlib
import re

p = pathlib.Path("/Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/draft/draft.md")
t = p.read_text(encoding="utf-8")
pairs = [
    ("In Figure 16 it grows around B, the last center of the fall. Had it reached back to A, the fall would have been in danger.",
     "In Figure 16 it forms around B, the last center of the fall, which is the healthy case. The later rise to 88 goes back into the range of center A. If that rise is still counted as a swing of the larger center, the old fall is in danger by this sign."),
    ("The second half may well be sound, but a person at the screen needs the first half, and the theory hands that back to judgment.",
     "The second half has the gaps shown in section 007. Even where it holds, a person at the screen needs the first half, and the theory hands that back to judgment."),
    ("We take the claim to hold for the rules of construction at one fixed level, and the choice to come from changing the level or the grouping.",
     "Lesson 54 even gives two legal divisions on one level that differ only in the grouping [1, L54:53]. We therefore take the claim to hold only once the level and the rule for grouping are both fixed."),
    ("In replies the author says that an exact definition exists, but he does not give it [1, R29:331] [1, R28:416].",
     "Asked about the second of these, the author calls his own indicator exact but laborious to program [1, R28:416]. In another reply he says that an exact definition of divergence exists and needs measure theory, but he does not give it [1, R29:331]."),
    ("The worked example is a trend if the entering segment is left out, and a larger center if it is counted.",
     "The worked example is a trend if the segment entering B, 92→66, is left out of B, and a larger center if it is counted."),
    ("Lesson 33 removes this at one level, since nine pieces make a larger center, but it sets no limit for the larger one.",
     "Lesson 33 removes this at one level, since nine pieces make a larger center. The same rule then applies to the larger center, so the growth from level to level has no limit."),
]
bad = [(t.count(a), a[:80]) for a, _ in pairs if t.count(a) != 1]
assert not bad, bad
for a, b in pairs:
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")

memo = pathlib.Path("/Users/coder/Public/EngineGit/TDS/docs/memo/memoWX_036_ChanTheoryOverview.md")
memo.write_text(t, encoding="utf-8")
book = pathlib.Path("/Users/coder/Public/EngineGit/TDS/references/chan_theory")
cites = sorted(set(re.findall(r"\[1, [LR](\d+):(\d+)\]", t)))
for n, line in cites:
    rows = (book / f"{int(n):03}.md").read_text(encoding="utf-8").split("\n")
    assert int(line) <= len(rows) and rows[int(line) - 1].strip(), (n, line)
links = re.findall(r"\]\(([^)]+)\)", t) + re.findall(r'src="([^"]+)"', t)
local = [x for x in links if not x.startswith("http")]
for x in local:
    assert (memo.parent / x).exists(), x
print(len(cites), "book lines exist;", len(local), "local links and images resolve")
