# Run log — memo036 Chan theory overview

| Step | What was done | Result |
|---|---|---|
| Setup | Coordinator read TDS AGENTS.md, memo006, index, memo008, memo035, KWX 009/010/012/013/014 definitions; doctor.py reported no errors | Brief, task record and outline written |
| Corpus | `scripts/split_lessons.py` split 108 lessons into body and replies with original line numbers; originals untouched | `corpus/` |
| Research 1–3 | `tech-researcher` three times, one after another: lessons 1–45, 46–83, 84–108 | `notes/part1_*`, `part2_*`, `part3_*`, `whole_book_map.md` |
| Source gap | Twelve late lessons have no original lesson text locally; the sibling copy in `cc/chanOrig/html` has the same gap (coordinator checked) | Follow-up search started |
| Quote check | `check_quotes.py`: 496 quotes; 4 flagged, all in part 1 (3 ellipsis legends, 1 at L20:70, opened by the coordinator: the quote is right) | pass |
| Coordinator check | 48 central lines opened directly in the book | agree with the notes |
| Worked example | `scripts/example_check.py` | all conditions hold; MACD area test passes narrowly |
| Research 4 | `tech-researcher`: missing lesson texts found on the author's Sina blog | `notes/part4_missing_lessons.md`; corrects part 3 on the state pairs, average classes and lesson 103. eczsc.com, linked from memo008, no longer hosts the lessons |
| Draft | `tech-drafter`, sections 000–013; coordinator added side tools and two figures | `draft/draft_v0_drafter.md`, `scripts/revise_1.py` |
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

## Chinese edition
- Text translated by the coordinator from the final English memo; `scripts/check_cn.py` compares citations, formulas, intervals, paths, table rows and figures section by section. About 50 cited source lines printed by `scripts/cn_phrases.py` and compared with the Chinese wording.
- Figures: `tech-visuals`, `figures_cn.py` imports the English `figures.py` and swaps only the labels; English folder checksums unchanged.
- PDF: `build_pdf.py` with Chinese mode, work folder `build_cn/`; 26 pages, all opened.
- Separate review of the Chinese text against the English memo: no major, 17 minor findings, all repaired in `scripts/revise_cn.py`; the repairs were not reviewed again.
