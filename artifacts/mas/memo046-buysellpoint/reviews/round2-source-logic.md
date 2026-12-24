# memo046 round 2 — source and logic review

Reviewer: adversarial source/logic reviewer (subagent). Target: `docs/memo/memoWX_046_Chan_buysellpoint.md` as of 2026-12-23 (340 lines). The only file I edited is this report. As instructed, I ran `python3 artifacts/mas/memo046-buysellpoint/check_examples.py`. It is deterministic (seed 46) and rewrites `example-check.json`. I wrote my own findings before I opened `reviews/round1-*`.

## What checked out

- **Citations.** I opened each of the 28 `[5, Lxx:yy]` references in `references/chan_theory/0xx.md` (L14:43/45, L17:67/73/77, L20:70/74/76, L21:18/24/30/36/38/40, L27:56, L29:399, L35:82, L44:28, L49:48, L53:28/30/34, L54:63/157, L61:56, L91:108, L101:34/42). Each line holds the cited text. L54:157 is a reader question (雪狼) that quotes L54:63, as 004 says. L35:82 is a reply.
- **Appendix A.** I checked each fragment between "……" marks against the source line with `<span>` tags removed. All fragments match, at the stated line numbers. Two small exceptions are m1 below, and an inserted `**` at the A.6 cut point, which is acceptable.
- **memo022 claims.** All three hold:
  - the search for the end segment starts at the initial third member (`memoWX_022_Chan_zhongshu.md:21`, tree `:83` `e=s+2`, pseudocode `:216`);
  - touching counts as returning (`:21` "触边仍算返回", `:120`);
  - a leave without a completed retest is OPEN (`:85`, `:121`).
- **E1–E7 by hand, candidates A and B.** Every cell is correct.
  - E1 = 17.
  - E2: A gives 否 for X4 and Z stays open; B gives 16.
  - E3: X4 returns at 15, then X5 `15→22` leaves and X6 has low 18 > 16.
  - E4: core `[14,17]`; X3 leaves and X4 has high 13 < 14.
  - E5: core `[12,16]`; the leave is the third member X2, and X3 has low 17.
  - E6: the next center window `[17,12]` is disjoint, so 17 is the only point.
  - E7: X4 `8→20` has high 20 ≥ 13, so it returns; X4 then leaves up, and X5 has low 17.
  - Under B, rescanning the centers with the B rule changes nothing in E1 or E3–E7.
- **C column.** E1, E2, E3, E4, E6 and E7 are correct under C, because there `first = s+3 = 3` and the leave is X3 or later. E5 is wrong; see M2.
- **Random-path table.** The script prints exactly 4,557 / 5,414 / 10,167 of which 2,379 (23.4%) / 1,648 / 3,474, and each is computed the way the memo describes:
  - B uses `centers(touch_returns=False)`.
  - F breaks after the first leave of a memo022 center.
  - The literal draft scans every `e` for every center.
  - The setup matches: 12 segments, integers 0..10, seed 46, and alternation holds.
  - The tautological "A = memo022 end" row has been dropped from the memo. Line 179 says why.
- **Trial.** In the r1/r2 JSON, the (A,B) verdicts are equal on 8 of 12 sentences. One of the 8 is the question L23:58, so the reviewers agree on 7 of 11. No sentence got silent or swallowed. All four rows in the 002.d table match the files:
  - L91:108: r1 gives A follows, B conflicts; r2 gives fits, fits.
  - L54:157: fits vs follows.
  - L35:82: fits vs follows.
  - L27:514: outside vs follows.
- **Search counts.** The pool is 687 sentences with seed 46 (`trial/sample.json`). `corpus-search.json` gives 97 lessons and 1,711 sentences.

## Findings

### M1 — major — The 001.a frame contradicts the answers that 002.c, 002.d and 002.f give, and there is no default answer

- **Location:** 001.a line 23; 001.d clause 5; 002.c line 149; 002.d E2 row; 002.f line 222; 002.e `prefix_check`.
- **Evidence:** Line 23 says "中枢还没有结束时回答尚未，结束以后回答是或否". The tree and pseudocode yield `NO(Z,e+1)` for a retest that returns while Z stays open. Table row E2 under A answers "否，Z延伸" for a Z that, by 002.f's for-else, ends the snapshot PENDING. The judged object is a pair (segment, Z), but nothing gives the answer for pairs that are never yielded: segments before `X_{s+2}`, non-leave segments, segments after Z ends.
- **Fix:** Rewrite the frame: "回试段回到核心时回答否，不再改变；Z结束后其余线段回答否；其余情形回答尚未". Add the default to 002.c/002.f, for example a final `else NO`. Make `prefix_check` match.

### M2 — major — E5 under candidate C is 尚未, not 否, and nothing computes the C column

- **Location:** 002.d E5 row, "候选C: 否". 001.e line 86. 002.e `clause_witness`.
- **Evidence:** E5 `10,16,12,20,17` has s=0 and core `[12,16]`. Under C, `first = s+3 = 3`. X3 `20→17` is down and ends at 17, which is not below 12, so it is not a leave. The loop ends and gives `PENDING(Z,None)` (002.f line 224). That is 尚未 by 001.d clause 6.
- `check_examples.py` has no C branch. Its functions are `centers` and `third_points(closed, first_only)`. So the whole C column is the drafter's hand result. It is right in six cells and wrong in the one cell that witnesses dispute 2.
- **Fix:**
  - Change the E5 C cell to "尚未，Z未结束".
  - Add a C branch to the script, with its own center scan whose end search starts at s+3, and assert all seven C cells.
  - Optionally add a sixth segment, such as `17→9`, so that E5 gives a definite C answer.

### M3 — major — Clause 5 fails the memo041 deletion test, and the witnesses claimed for it belong to clause 2

- **Location:** 001.d line 70 "条款5不是可有可无的"; 002.e `clause_witness` (E3, E6); 003 Q5 "条款5由E6见证".
- **Evidence:** Clause 2 already defines `X_e` as "从 `X_{s+2}` 起**第一条**…并且下一条线段没有回到核心的线段", which is memo022's unique end segment. Delete clause 5 from the current text: E6 still has only 17, and E3 still gives 18 with X4 not a point. Both answers come from clause 2's "第一条". The 1,648 / 3,474 counts compare against the *first draft*, which lacked the bound in clause 2. They are not a deletion of clause 5 from this draft. Clause 5 is a consequence of clause 2.
- **Fix:** Either mark clause 5 as 推论 (no witness needed), or move the "第一条/从 `X_{s+2}` 起" bound out of clause 2 into clause 5. Then E6 really witnesses clause 5, and E3 the "第一次" reading. Restate 002.e and 003 Q5 to match.

### M4 — major — 002.d assigns L54:157 the verdict conflicts, which neither reviewer gave, and 004 contradicts it

- **Location:** 002.d line 190 "L54:157按memo041的规则，只在另一种分解方法下成立的句子判为conflicts"; 004 line 246.
- **Evidence:** r1 gives fits and cites rule 5, "a second reading that the author only allows is not made false" (`verdicts-r1.json` n=2). r2 gives follows (`verdicts-r2.json` n=2). memo041 line 126 holds both rules side by side. 004 line 246 itself lists "作者允许的第二种读法与另一种分解方法怎样区分" as unresolved. Under memo041 line 140, a disagreement between two verdicts that both lead to nothing is only counted.
- **Fix:** Report L54:157 as fits / follows. State that the drafter reads memo041's division-method rule as giving conflicts, and send that reading to the referee as a question about memo041. Do not record it as the verdict.

### M5 — major — The E7 coincidence path contradicts the premise in 001.f, and "pending" is not a memo041 verdict

- **Location:** 001.g line 117; 002.d E7 row; 005 row 4.
- **Evidence:**
  - 001.f requires a first-kind point to end a downtrend with at least two centers [8]. The prefix `18,12,16,13,8` has only one center, so "假定8已由背驰判为第一类买点" cannot hold on this path. The example illustrates coincidence only under a premise that the path itself rules out.
  - A realizable variant exists. `30,22,27,24,26,18,21,12,16,13,8,20,17` gives a center `[24,27]` closed down with a third sell at 21, then Z `[13,16]` with a third buy at 17, both computed with the script's own `centers()`/`third_points()`. Each center comes from the script; whether the two count as a memo023 downtrend is still memo023's question.
  - memo041's verdicts are swallowed, outside, conflicts, silent, follows and fits, plus the mark inherited (`memoWX_041_howToDefineAConcept.md:109-116,128`). There is no "pending". memo041 has the *candidate* wait for its ground (`:184`). The same category slip appears in 001.f line 103 and 005 row 5, which call the 2B gap "silent". silent is a verdict on a sentence, not on a candidate.
- **Fix:**
  - Use the two-center path and state the remaining premise as "8是背驰点".
  - Write "L21:40 等第一、二类候选签字后再判" in place of "判为pending".
  - Describe 2B's missing start low as a gap in the candidate.
  - Add one clause to the last sentence of 001.g: a rebound from 8 that does not return makes its high Z's third *sell* point.

### m1 — minor — A.2 drops a trailing 娇注 without "……"

- **Location:** A.2, first quote.
- **Evidence:** `020.md:70` continues after "趋势及延续。*" with "（娇注：3买卖点后中枢移动趋势延续或者3买卖点后中枢扩展成高级别中枢）". The A-header (line 265) says 娇注 are kept, and that cuts are marked.
- **Fix:** Append "……" or keep the note.

### m2 — minor — Clause 6 does have a witness

- **Location:** 002.d line 179; 003 Q5.
- **Evidence:** In E2 under A, and in E5 under C, the only answer comes from clause 6, which gives 尚未. Delete clause 6 and these cases get no answer, which makes them silent.
- **Fix:** Cite E2 as clause 6's witness.

### m3 — minor — Hits "before the third member" are in fact hits before the center forms

- **Location:** 001.d line 70; 002.d table row 5.
- **Evidence:** Members `X_{s+1}` and `X_{s+2}` contain the core, so they always "return". A literal hit with `e ∈ {s, s+1}` is therefore impossible, and every one of the 3,474 hits has `e < s`.
- **Fix:** Write "中枢形成之前".

### m4 — minor — Inference about L61:56 is stated as a fact

- **Location:** 001.e line 86, "那个中枢若成立，离开段正是它的第三条成员线段".
- **Evidence:** This follows from labeling points 69–74. It is a sound reading, but the author's stated reason is only "结合律" (`061.md:56`).
- **Fix:** Write "按69–74的端点推算，…".

### m5 — minor — The L44:28 paraphrase generalizes the source

- **Location:** 001.g item 5.
- **Evidence:** `044.md:28` states only the top-divergence / third-sell direction.
- **Fix:** Write "顶背驰…第三类卖点（买点反之）", or quote the line as written.

### m6 — minor — `leave_after_core=True` is still an undefined mode

- **Location:** 002.f; line 227.
- **Evidence:** With memo022 centers, the loop runs past Z's memo022 end into the next center's segments. Line 227 admits this.
- **Fix:** Remove the parameter until C has its own scan, or make the function take C-scanned centers and bound `e` by `Z.e`.

## Round-1 findings: status

**Closed:**
- F1: clause 2 now bounds the leave position.
- F2: the tautological row was dropped and the note added.
- F4: the three readings of "第一次" are listed, and clause 5 is labeled our choice.
- F7: there are now two sentences for the referee.
- F8: L20:70 is the main support, and L21:40 is labeled a special case.
- F9: the paraphrase is fixed.
- F10: elision marks were added.
- F11: the 结合律 argument is used.
- F12: B rescans its centers.
- Reader-voice F-M1: the defaults are aligned.
- F-M2: notation line 11.
- F-M3: questions turned into labels.
- F-M5: E1 opens 001.d.
- F-M6: C column added (but see M2).
- F-M7: figure title.
- F-M8: line 179 rewritten.
- F-M9: README line 51 has the WX 046 entry.

**Partly open:**
- F3: clause 5's witnesses still fail the deletion test (M3).
- F5: there is now a coincidence path and a non-follows label, but the path contradicts 001.f and the label is not a memo041 verdict (M5).
- F6: the defaults and PENDING are fixed, but the frame/NO contradiction remains (M1), and the C mode is undefined (m6).

**New major:** M2 (E5/C) and M4 (L54:157 verdict).

## Verdict

M1–M5 are open majors. No blocking finding.

not satisfied
