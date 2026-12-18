"""Index, memory, task record, run log and event log for memo036. Run once."""
import datetime
import pathlib
import shutil
from zoneinfo import ZoneInfo

R = pathlib.Path("/Users/coder/Public/EngineGit/TDS")
now = datetime.datetime.now(ZoneInfo("America/Los_Angeles"))
iso = now.isoformat(timespec="seconds")


def sub(path, a, b):
    t = path.read_text(encoding="utf-8")
    assert t.count(a) == 1, (path, t.count(a), a[:60])
    path.write_text(t.replace(a, b), encoding="utf-8")


index = R / "docs/memo/README.md"
assert "WX 036" not in index.read_text(encoding="utf-8")
backup = R / "docs/memo/backups" / f"README__{now:%Y%m%d_%H%M%S_%f}.md"
shutil.copy2(index, backup)
row = "| WX 035 | [Repository scan learnings](memoWX_035_repoScanLearnings.md) |\n"
sub(index, row, row + "| WX 036 | [Chan theory overview](memoWX_036_ChanTheoryOverview.md) ([PDF](memoWX_036_ChanTheoryOverview.pdf)) |\n")

mem = R / "CodexMemory.md"
sub(mem, "Updated: 2026-12-09\n", "Updated: 2026-12-16\n")
sub(mem, "## Confirmed decisions\n", "## Confirmed decisions\n"
    "- 2026-12-16 [Memo036](docs/memo/memoWX_036_ChanTheoryOverview.md) gives the English overview of the whole theory from the 108 lessons. "
    "Source gaps found: the local book lacks the lesson text of 86, 87, 90, 91, 93, 98 and 103–108 and parts of 88, 99 and 102; the links are in its reference 2. "
    "Open for the specification (its section 013), not yet decided by the user: where the count of a center starts and whether the leaving segment enters DD/GG, "
    "since these two choices decide trend or larger center on the same boxes.\n")

task = R / "mas/tasks/20261216-memo036-chan-overview.md"
sub(task, "- **Status:** running\n", "- **Status:** complete\n")
sub(task, "- Pending. Brief: `artifacts/mas/memo036-chan-overview/brief.md`.",
    "- **Outputs:** `docs/memo/memoWX_036_ChanTheoryOverview.md`, `.pdf` (27 pages) and the sibling folder with 19 figures, `figures.py` and the logo.\n"
    "- **Checks:** 164 cited book lines exist and 33 local links resolve; two separate logic reviews, a teaching review and one recheck, all findings repaired; every PDF page opened.\n"
    "- **Limits:** model review, not a formal proof check; author replies were keyword-searched and not all read; blog citations rest on the research notes; section 012 repeats the state in memo035; no trading test.\n"
    "- **Records:** `artifacts/mas/memo036-chan-overview/` (`run-log.md`, `notes/`, `reviews/`, `scripts/`).")

run = R / "artifacts/mas/memo036-chan-overview/run-log.md"
with run.open("a", encoding="utf-8") as f:
    f.write("""| Draft | `tech-drafter`, sections 000–013; coordinator added side tools and two figures | `draft/draft_v0_drafter.md`, `scripts/revise_1.py` |
| Visuals | `tech-visuals`, two rounds; 19 figures from `figures.py`, layout check, previews opened | `docs/memo/memoWX_036_ChanTheoryOverview/`, `figures_preview/` |
| Logic review A | `tech-math-reviewer`, constructive: 0 blocking, 7 major, 18 minor; source lines opened by the coordinator | `reviews/pass_a.md`, `scripts/revise_2.py`, `revise_3.py` |
| Logic review B | new `tech-math-reviewer`, independent: 0 blocking, 8 major, 11 minor; counterexample to the minimum return recomputed. Its minor 9 was not a gap (lesson 78 line 64) | `reviews/pass_b.md`, `scripts/revise_4.py` |
| Teaching review | `tech-pedagogy-reviewer`: 3 blocking, 7 major | `reviews/pedagogy.md`, `scripts/revise_5.py` |
| Recheck | reviewer B on the repairs, reconciled with pass A: 2 major, 4 minor, all repaired | `reviews/pass_b_round2.md`, `scripts/revise_6.py` |
| Build | `scripts/build_pdf.py` (Pandoc, Typst, Times New Roman with Songti SC); 27 pages, all opened | `docs/memo/memoWX_036_ChanTheoryOverview.pdf` |

Verdict: ready, with the limits in the task record. Revision rounds: 2.

## Concepts and figures
The figure briefs in `draft/figure_briefs.md` hold the first concept table with the old numbers. Final map:

| Concept | Section | Figure |
|---|---|---|
| Memo structure | 000 | 1 |
| Whole idea on one path | 001 | 2 |
| Inclusion, fractal; strokes; end of a segment | 002 | 3; 4; 5 |
| Center and its end; three futures; nine pieces | 003 | 6; 7; 8 |
| Movement types; levels | 004 | 9; 10 |
| MACD comparison; single center; nesting | 005 | 11; 12; 13 |
| Three kinds and cases, sell point at 64 | 006 | 14 |
| Minimum return and counterexample; in-between stage | 007 | 15; 16 |
| Two readings; four states | 008 | 17; 18 |
| Changes of rules | 011 | 19 |
| Author's rules, claims, TDS state, open questions | 009, 010, 012, 013 | none: tables and lists |
""")

log = R / "logXW.md"
with log.open("a", encoding="utf-8") as f:
    f.write(f"\n- **{iso} | Claude Code | Memo036 created** — At the user's request, read the original lessons in `references/chan_theory/` and wrote `docs/memo/memoWX_036_ChanTheoryOverview.md`, its PDF (27 pages) and "
            f"`docs/memo/memoWX_036_ChanTheoryOverview/` (19 figures, plotting script, logo) with the `/tech-writing` workflow. The local book lacks the text of twelve late lessons and parts of three more; they were read on the author's blog (87 from an archive) and only summarized. "
            f"Verified: two separate logic reviews, a teaching review and a recheck with all findings repaired; 164 cited lines exist; 33 local links resolve; every PDF page opened. Backed up the index to `docs/memo/backups/{backup.name}` and added WX 036; updated `CodexMemory.md` and `mas/tasks/20261216-memo036-chan-overview.md`; working files in `artifacts/mas/memo036-chan-overview/`. "
            f"Found two dead eczsc.com links in memo008 (references 9 and 10); not changed. No production code, data, references or other memos changed; no commit or push.\n")
print(iso, backup.name)
