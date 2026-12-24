# Run record — memo 041 procedure, 走势类型 (one level), 2026-12-23

Scaled trial run by Claude Code as coordinator, keeper and stand-in referee. Nothing here is signed. Detail of each step is in the files named.

| Step | What was done | Files | Deviation from memo 041 |
|---|---|---|---|
| 1 Frame | frame and ground written by the coordinator | `frame.md`, `ground.md` | referee is a stand-in, not Sid/KWX |
| 2 Read | keeper sealed 22 replies of 8 lessons by lot (13 in the lot, memo 041 asks for 15); open text 1,090 lines of lessons 7–108 that name movement types; also cut into 1,138 sentences; two readers (agents) carded it | `prepare.py`, `narrow.py`, `open/`, `cards/`, `cards.csv`, `cards_summary.json` | text filtered by terms, not every sentence; reader A covered lessons 30–108 at sentence level and lessons 7–32 at line level; agents of one model; the coordinator stopped five reader agents early by mistake and launched replacements |
| 3 Split | senses ended / qualified / decomposable | `decisions.md` | decided by the stand-in |
| 4 List | 13 cases, paths checked with the memo 022 scanner; D1–D6 | `cases.csv`, `paths.py`, `find_cases.py`, `decisions.md` | cases written by the coordinator, not the readers |
| 5 Propose | two proposers apart | `candidates/candidate_1.final.md`, `candidate_2.final.md`, `SHA256SUMS` | early drafts were mistaken for final once; the minimalist and reviewers were restarted on the final files |
| 6 Cut | minimalist on both | report in the task record | — |
| 7 Text | 40 sentences by lot (seed 4404), two reviewers, second look on split rows | `trials/sample40.csv`, `verdicts_A.csv`, `verdicts_B.csv`, `second_look.csv`, `agreement.json` | no control sentences, no spoiled-rule page |
| 7 Data | both candidates and the memo 023 scanner on 13 cases, 10,000 random paths on a coarse grid, the four real settings of memo 022 | `trials/data_check.py`, `data_check.json`, `simpler_check.py`, `simpler_check.json`; candidate 1 round 2 is also run in `data_check.py` as candidate 3 | one program per candidate, written by the coordinator from rule and test together |
| 8 Seal | not opened | — | no candidate has passed: five conflicts wait for the referee |

## Results

- Candidate 2 fails data check 4: 376 yes answers taken back and 8,686 no answers broken on random paths, 2 and 5–9 on each real setting. Cause: its open-center outer range includes the piece that later becomes the terminal segment, and its cut point can lie inside the list. The minimalist found the same with the input `30,22,27,23,26,12,15,10,14,11,23` plus `16`.
- Candidate 1 passes data check 4 for the answer "ended" on all inputs (0 yes taken back); check 3 is not met (it never answers no); check 2 is not met (case 12 partly); the type of the last, unended movement can still change. After the minimalist's cuts (`candidate_1.r1.md`) it still passes (`simpler_check.json` and candidate 3 `c3_r1` in `data_check.json`: 0 taken back).
- Clause witnesses on 10,000 paths, candidate 1: touching counts as overlap 2,020 paths, terminal excluded 1,723, open last piece excluded 144, ban on 上涨+上涨 and 下跌+下跌 35. On the real data the ban changes two of four settings, where memo 023's grouping gives two 下跌 in a row (L19:515).
- Text, 40 sentences, candidate 1: 35 same labels; 32 of 37 author sentences same verdict before the second look, 36 of 37 after. Conflicts on both reviewers: rows 13 (L21:30), 16 (L23:220), 24 (L35:16), 30 (L53:44) from D3 and D5; row 18 (L25:118) from D2. Row 5 (L17:21, claim C3): swallowed against fits, open for the referee.
- No row was silent.
- Candidate 1 round 2 on the cases (`trials/r1_cases.json`): 12 of 13 among the accepted answers, case 12 partly. Real data: no 上涨 in any setting; 2 下跌 and 4–9 盘整 per setting.

## Open for the referee

1. Rows 13, 16, 24, 30: keep D5 (no same-direction trend right after a trend) and D3 (outer overlap breaks a trend), or repair grouping.
2. Row 18 and D2: same-level method or not.
3. Row 5: is C3 swallowed.
4. The ban refers to the movement before: is this self-reference, which only looks backward in time and stops at the first movement, allowed by question 3 of memo 041 section 003.
5. Case 12: candidate 1 gives 上涨, then a same-level 盘整; the case names a larger middle 盘整 (D2).
