# Minimalist report, step 6 — 走势类型 (one level), 2026-12-23

Saved by the keeper from the minimalist agent's final reply (it was told to write no file). Applies to `candidates/candidate_1.final.md` and `candidates/candidate_2.final.md`. Wording condensed; findings, cases and verdicts unchanged.

The two candidates group the centers in the same way (C1 rule 3 and C2 clause 3 are the same procedure). They differ in the open-center outer range (C1 leaves out the last piece, C2 keeps it), the cut point (C1 at `s_c`, C2 at an extreme point), and the last movement with one open center (C1 not yet, C2 no).

## Candidate 1

- **Q1 needed:** yes; without it C1–C4 and the purpose of the frame cannot be stated.
- **Q2 one concept:** yes; one object with one event.
- **Q3 grounded:** all terms trace to segments and memo 022 `s`, `e`, open. Rule 3(a) refers to "the movement before", the term itself at the same level; movement k depends only on earlier movements and the first has none, so the chain has a base. Section 003 read literally rejects any way back at the same level; the referee should confirm. `q` is listed in the ground but unused.
- **Q4 only what it is:** the rule 2 bullet (outer ranges only grow, so overlap is final) is a lemma: while a center is open `X[s:N-1]` only widens, and when it closes `e ≥` the earlier `N-1`, so `X[s:N-1] ⊆ X[s:e]`. Keep as a note. Rule 5 "no does not arise" is a remark and contradicts its own turn condition. Rule 5 "yes", second sentence, restates rule 3.
- **Q5 each clause works:**

| Clause | Witness or proof | Keep |
|---|---|---|
| R1 outer range rather than cores | case 10: cores apart would give 上涨 Z0–Z1 | keep |
| R1 terminal left out | case 1: with X3 included Z0 = [10,20] overlaps Z1 | keep |
| R1 open center leaves out the last piece | input A below | keep |
| R2 touching counts as overlap | case 11 would become one 上涨 Z0–Z2 | keep |
| R2 bullet (finality) | implied by R1 and the ground | note |
| R3(a) longest run | case 1 | keep |
| R3(a) ban on same-direction trend | case 12 (and case 9) change without it | keep |
| R3(b) 盘整 | case 3 | keep |
| R3 "a center belongs to one movement only" | implied by R3 | drop |
| R4 pieces; pieces before `s_0` | case 7; case 10 | keep |
| R5 yes if movement k+1 exists | every multi-movement case | keep |
| R5 "…first center not open-and-pending" | never applies: a pending center is part of movement k | drop |
| R5 not-yet turn conditions | implied by R3 once the last relation is final; as written wrong for a 盘整 | replace by a reference to rule 3 |

- **Q6 simpler:** the `s_c` cut and the single "not yet" are already simpler than candidate 2's; marked for the data reviewers.
- **Verdict:** repair rule 5 by cuts only, then go on.

## Candidate 2

- **Q1, Q2:** as candidate 1; cut "Centers alone do not say that" from the idea.
- **Q3:** core midpoint built from D and G, grounded. Clause 5 sentence 2 ("pieces before belong to an earlier movement whose center is not in the list") presumes C3; cut it. Members `X[s:e+1]` and `q` unused.
- **Q4:** "It becomes known when …" is how the end is found; move to the Test. "A yes never changes back. Outer ranges only grow" is a claimed property, false under its own clause 1.
- **Q5:** clause 1 (open range keeps the last piece) makes a yes flip back (input A′): repair. Extreme-point cut (case 7), core-midpoint rule (case 9), ties to the earliest point (untested), "no" for one open center (case 3) all change answers. Clause 4 "each beyond the one before" and "each piece in exactly one movement" are implied.
- **Q6:** C1's `s_c` cut is simpler and no listed case fixes where pieces are cut.
- **Verdict:** repair clause 1, or cut "never changes back"; cut clause 5's lead-in and the implied sentences.

## Inputs where the candidates differ

- **Input A:** `30,22,27,23,26,12,15,10,14,11,23`. Z0 s=0 e=4 core [23,27] outer [22,30]; Z1 s=5 open core [12,14]. C1: Z1 outer over X5..X8 = [10,15], below Z0, not final → 下跌 Z0–Z1, not yet. C2: Z1 outer [10,23] overlaps → 盘整 Z0 ended (cut at p4 = 26), 盘整 Z1 no.
- **Input A′:** append `16`. Z1 closes with e=9, outer [10,15], below Z0. Both give 下跌 Z0–Z1, not yet. C2's earlier yes for 盘整 Z0 has changed back; C1's answer stays.
- **Case 7:** C1 上涨 X0–X7, C2 上涨 X0..X6 (ends at the top, 35).
- **Case 13:** C1 下跌 X0–X14, C2 X0..X13. **Case 3:** C1 not yet, C2 no.
