# Proposer brief — step 5 of memo 041, concept 走势类型 (one level)

You are a **proposer**. You hold one role. You write one candidate definition. You do not change the case list and give no verdicts.

Read in full: `frame.md`, `ground.md`, `decisions.md`, `cases.csv`, `cards.csv` (all in `artifacts/mas/define-zoushi/`). You may run `PYTHONPATH=src:. uv run python artifacts/mas/define-zoushi/paths.py <comma-separated endpoint prices>` from the repository root to see memo 022 centers of a path.
Do NOT open: `docs/memo/`, `src/` other than through that script, `experiments/`, `artifacts/mas/define-zhongshu/`, `artifacts/mas/define-zoushi-keeper/`, other files in `candidates/`, `cards/`. No web.

Write `candidates/candidate_<N>.md` with exactly these parts:

1. **Idea.** One sentence: what could not be said without the term.
2. **Rule.** Numbered clauses. Beside each clause, the card sources it comes from (e.g. `L17:53, L35:16`), or `[our choice]`. It must say, for a list of completed segments and its memo 022 centers: how the pieces from the first center on are grouped into movements, the type of each, where each begins and which pieces/centers belong to it, and when each has ended (yes / no / not yet, with what would turn not yet into yes or no). Define any term you need beyond the ground (outer range, relation between centers …) inside the rule.
3. **Test.** Numbered steps a program runs on the segments that exist so far, giving yes, no or not yet for "has movement k ended".
4. **Ground.** The earlier terms the rule uses, from `ground.md` only.
5. **Cases.** For every case in `cases.csv`, the answer your rule gives, and whether it is among the accepted answers.
6. **Known costs.** Sentences in `cards.csv` your rule makes false, in one line each.

Keep the rule as short as it can be while answering the frame. Do not use divergence (背驰) or buy/sell points as primitives: they are not in the ground. If a clause needs one, say so in Known costs instead.

Return the full text of the candidate in your reply as well, and run `wc -l` on the file you wrote.
