# memo046 round 3 — source and logic review

Reviewer: adversarial source/logic reviewer (subagent). Target: `docs/memo/memoWX_046_Chan_buysellpoint.md` as of 2026-12-23 (345 lines). The only file I edited is this report. Running `check_examples.py` also rewrites `example-check.json`. The script is deterministic and its output matches the memo. I wrote the findings in sections 1–2 before I opened `reviews/`.

## 1 — What checked out

- **Citations (item 1).** I printed all 29 cited lines: L14:43/45, L17:67/73/77, L20:70/74/76, L21:18/24/30/36/38/40, L27:56/514, L29:399, L35:82, L44:28, L49:48, L53:28/30/34, L54:63/157, L61:56, L91:108 and L101:34/42. Each line holds the cited text. The one exception is L44:28, see n5. L29:399 is the author's answer. L35:82 and L27:514 are replies. L54:157 is the reader 雪狼 quoting L54:63.
- **Appendix A.** I split every quoted fragment at "……", removed HTML and `*`, and matched it against the source. All fragments in A.1–A.7 are verbatim at the stated lines. The A.2 theorem fragment also occurs at `020.md:128`, which does not matter.
- **memo022 (item 2).** Four claims hold.
  - The end segment is searched for from the initial third member (`memoWX_022:21`, `:52`, tree `e=s+2`).
  - Touching the edge counts as returning (`:21`, `:120`).
  - The core is fixed (`:21`, `:56`).
  - The next center is searched for from `q=e+1` (`:54`).
  - So "memo022允许第三条成员线段充当离开段" is correct, and so is "条款2到5合起来就是memo022的终线段规则".
- **E1–E7 by hand (item 4).**
  - Every cell under A, B and C is correct.
  - **A.**
    - E1: core [13,16]. X3 leaves and X4 has low 17 > 16.
    - E2: X4 has low 16 = ZG, so it returns. X4 is not a leave, so Z stays open.
    - E3: X4 returns at 15. X5 leaves and X6 has low 18.
    - E4: core [14,17]. X2 ends at 17, which is not above 17. X3 leaves and X4 has high 13 < 14.
    - E5: core [12,16]. The leave is the third member X2, and X3 has low 17.
    - E6: the next window [17,20], [10,17], [10,12] is disjoint, and there is no X7. Deleting "第一次" adds a sell at 12 (X5, X6).
    - E7: Z1 is [24,27]. X2 ends at 24 = ZD, which is not below, and X3 ends at 26. X4 leaves and X5 has high 21 < 24, a sell. Z2: the window from k=5 is disjoint, so s=6 and the core is [13,16]. X9 leaves down and X10 has high 20, so it returns. X10 leaves up and X11 has low 17, a buy.
  - **B.** B changes only the retest test and leaves the leave test strict. It gives the same answers, except 16 in E2.
  - **C.** C starts at s+3. It is the same in every case except E5, where X3 is down and is not a leave, so the loop ends and the answer is 尚未.
- **Script (item 5).** It ran and all assertions passed. The output was 4,557 / 1,999 / 5,414 / 10,167 of which 2,379 (23.4%, the memo's "23%") / 1,648 / 3,474. Each figure is computed the way the memo says.
  - B rescans its centers with `touch_returns=False`.
  - C rescans with `leave_after_core=True`.
  - F stops after the first leave of a memo022 center.
  - The literal draft scans every `e` for every center. This matches the clauses in backup `…231114…`, which had no position bound.
  - The setup is 12 segments on the integers 0..10 with seed 46. The direction can be forced to turn only at the first step, so alternation holds.
  - "形成之前" is the right label, because a member always contains the core. Every hit therefore has `e<s`.
- **Trial (item 8).** The (A,B) pairs agree on 7 of the 11 sentences that are not questions. L23:58 is the question, and both reviewers wrote no card. No sentence is silent or swallowed. All four rows of the 002.d table match `verdicts-r1.json` and `verdicts-r2.json`. The pool is 687 and the seed is 46. `corpus-search.json` gives 97 lessons and 1,711 sentences.
- **Verdict names (item 7).** fits, follows, outside, conflicts, silent, swallowed and inherited are used as in memo041:109–128. "Differences among fits, follows and outside are only counted" is memo041:140. The E7 path in 001.g is the same path as row E7. Its last sentence, a rebound from 8 that does not return gives a third sell, is correct.
- **memo044 and memo045 (item 9).** 001.b matches section 000 of both memos.
  - memo044 is a proposal and not ready.
  - memo045 is a proposal that does not go through completion. Force 力度 is its main blocker.
  - memo043 is an unsigned proposal.

## 2 — Findings

### N1 — major — Candidate C, which the memo recommends, can hold a center open forever and block every later center

- **Location:** 001.e "离开段的起点"; 000 item 2; 005 row 2.
- **Evidence:** Under C, the end search starts at `X_{s+3}`. Suppose the third member overshoots the core and no later segment touches the core. Then Z never ends. memo022 looks for the next center only after Z ends, so no later center can form.
  - Path `10,16,12,20,17,25,22,30,27,35` with the script's own `centers()`:
    - A gives `[12,16]` closed at e=2, then `[22,25]`.
    - C gives only `[12,16]`, still open. The trend above it has no center at all.
  - On the seed-46 random paths, 362 of 10,000 end with a C center that is open and has at least three later segments, none of which touch the core. This is a lower bound.
  - 001.e names only one cost, "requires changing memo022's end rule". This cost, which also reaches memo023 trends, is not stated.
- **Fix:** State this consequence and the example in 001.e. Then do one of the following before recommending C:
  - give C a rule for the overshooting third member, for example a new formation search, or the first later segment that leaves;
  - withdraw the recommendation and leave the choice to the referee with both costs on the table.
  - Add the path as an E8 case and assert it in the script.

### N2 — major — The bold one-line definition reads as the "first leave" sense that the memo rejects

- **Location:** 001.d line 59, "第三类买点是中枢第一次被离开而回试段没有回到核心时，回试段的最低点".
- **Evidence:** The natural reading is "the retest of the center's first leave, if it does not return". That is reading 2 in 001.e. Under it, E3 gives no point, which is the very contrast 002.d draws ("E3在'中枢第一次离开后的回试段'这一读法下为否"). Clause 5 instead takes the first leave *whose retest does not return*, and gives 18. The headline thus restates the disputed word "第一次" in the rejected sense.
- **Fix:** Reword it, for example: "第三类买点是离开段的回试段第一次没有回到核心时，该回试段的最低点", or "…memo022终线段之后那条回试段的最低点".

### n1 — minor — "七个案例的三列答案都由脚本断言" overstates the B column

- **Location:** 002.d line 157.
- **Evidence:** `check_examples.py` asserts B only for E2, with `price == 16`. The B values for E1 and E3–E7 are computed, and they match the table, but nothing asserts them.
- **Fix:** Add B assertions for all seven cases, or reword the sentence.

### n2 — minor — The definition gives no answer for pairs it does not yield (part of round-2 M1 is still open)

- **Location:** 001.a; 001.d clauses 5–6; 002.c; 002.f.
- **Evidence:** The frame judges every pair (segment, Z). The clauses say 是, 否 for a retest that returns, and 否 after Z ends. They say nothing about members, segments before `X_{s+2}`, or later segments that are not retests. The tree also writes "X_e 回答否" for a segment that does not leave. That mixes the role of leave with the object judged, and the pseudocode never yields such an answer.
- **Fix:** Add to clause 5: "其余已结束线段对Z回答否". In the tree, change "X_e 回答否" to "不是离开段".

### n3 — minor — Clauses 3 and 6 overlap, and clause 3 has no witness of its own

- **Location:** 001.d clauses 3 and 6; 003 Q5.
- **Evidence:** "回试段要有结束证据" and "线段还没有结束时回答尚未" do the same work. memo041 Q5 (`:186`) says a clause the others imply should be dropped.
- **Fix:** Merge the two clauses, or cite a case that separates them.

### n4 — minor — 003 Q6 says "端点" where clause 4 says lowest price

- **Location:** 003 Q6.
- **Evidence:** memo022 takes `L_i` from the extremes of all the strokes in a segment, "不只取线段两个端点" (`memoWX_022:11`). Clause 4 uses `L_{e+1}`.
- **Fix:** Write "回试段的最低价（向下取最高价）".

### n5 — minor — The L44:28 citation misses the buy-side line (round-2 m5 still open)

- **Location:** 001.g item 5.
- **Evidence:** `044.md:28` is the top-divergence and third-sell sentence. The bottom-divergence and third-buy sentence that the memo paraphrases is `044.md:30`.
- **Fix:** Cite `[5, L44:28, L44:30]`.

### n6 — minor — The deferral of the first and second kinds cites a memo041 rule that applies only in part

- **Location:** 001.b line 37; 003 Q3.
- **Evidence:** memo041 Q3 (`:184`) makes a candidate wait only if "a term has no definition at all". memo023 version zero and memo024 version zero are definitions, though not signed. Only force 力度 (memo045 route) has no definition.
- **Fix:** Cite Q3 for force, and cite readiness in `ground.md` (memo041:44, :128) for memo023 and memo024.

### n7 — minor — L91:108 was not judged again as memo041 requires

- **Location:** 002.d, after the trial table.
- **Evidence:** memo041:140 says that when one verdict is conflicts, each reviewer sees the other's reason and judges again. That step was not run, and the memo does not say it was skipped.
- **Fix:** Say that it was not run, and add it to 005 row 6.

### n8 — minor — "两位审查者都按第63行的正文判决" holds only for reviewer 1

- **Location:** 004.
- **Evidence:** r1 cites "lines 63-65". r2's reason does not name a line.
- **Fix:** Write "两位审查者都按转引的第54课正文判决".

### n9 — minor — 002.d's claim that each check decides the answer "单独" is too strong

- **Location:** 002.d line 182.
- **Evidence:** B and C change the center scan. Their counts therefore include paths where a later center differs because an earlier one ended differently. These are not single-clause effects.
- **Fix:** Write "经常改变答案，包括后续中枢的连锁变化".

## 3 — Round-2 major findings: status

| Round 2 | Status | Evidence |
|---|---|---|
| M1 frame vs NO, no default | **partly open, now minor (n2)** | The frame now reads per segment, so the NO answer to a returned retest no longer contradicts it. There is still no default answer for pairs that are never yielded. |
| M2 E5 under C; no C computation | closed | The E5 C cell is "尚未，Z未结束". The script has `leave_after_core` and asserts all seven C cells. |
| M3 clause-5 deletion test | closed | "第一次" has moved to clause 5. Deleting it adds sell 12 in E6, as the script asserts with `lit6 e=[3,5]`. |
| M4 L54:157 verdict | closed | 002.d reports fits/follows and sends the drafter's conflicts reading to the referee as a question about memo041. |
| M5 E7 premise and "pending" | closed | It uses the two-center path with the premise "8是背驰点". "pending" and "silent" have been removed. The third-sell clause has been added. |

Round-2 minors m1, m3, m4 and m6 are closed. m2 is mostly addressed. m5 is still open (n5).

## 4 — Verdict

There is no blocking finding. Two majors are open: N1, the cost of candidate C, and N2, the one-line definition.

not satisfied
