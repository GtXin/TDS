# memo038 中枢定义差异分析

## Task

- **ID:** 20261219-memo038-zhongshu-gaps
- **Goal:** Re-check the gaps between memo022's 中枢 definition and the original lessons with separate logic and math reviews, and write a gap-analysis memo with PDF.
- **Inputs:** `docs/memo/memoWX_022_Chan_zhongshu.md`; `references/chan_theory/`; `src/chanlab/algo/_zhongshu_scan.py`; prior comparison (`artifacts/mas/memo038-zhongshu-gaps/prior_comparison.md`, `make_examples.py`).
- **Allowed changes:** new memo038 and its folder and PDF; memo index row; `artifacts/mas/memo038-zhongshu-gaps/`; this record; `logXW.md`; `CodexMemory.md`. memo022, code and references unchanged.
- **Acceptance checks:** every cited line checked; all five examples re-run in strong and weak modes; randomized checks recorded; PDF pages opened.
- **Assignment:** Claude Code (cloud), with two independent subagents (logic review, math review).
- **Status:** done

## Result and handoff

- **Outcome:** `docs/memo/memoWX_038_zhongshuGapAnalysis.md` and PDF (9 pages, 5 figures). Five prior gaps re-ranked (nine-segment upgrade first; touch-edge downgraded because 049.md:22–30 supports 022); six new gaps N1–N6; theorem that adjacent 022 cores are strictly disjoint proven and checked on random data (0 violations).
- **Evidence:** `artifacts/mas/memo038-zhongshu-gaps/logic_review.md`, `math_review.md`, `scripts/` with outputs; PDF built with `build_pdf.py` (memo022 builder plus Linux font fallback for older Pandoc); pages 1 and 3 viewed. Key quotes 033.md:16, 032.md:128, 049.md:22–30, 078.md:70–72 re-checked by the main session.
- **Blockers:** none. The user's tech-writing reviewer agents on macOS were not reachable; independent subagents were used instead.
- **Next action:** user review; decide which supplementary-definition proposals in memo038 section 005 to adopt for memo022.
