# memo046 round 1 — source and logic review

Reviewer: adversarial source/logic reviewer (subagent). Scope: `docs/memo/memoWX_046_Chan_buysellpoint.md` as of 2026-12-23. No file edited except this report. Running `check_examples.py` (as asked) rewrote `artifacts/mas/memo046-buysellpoint/example-check.json`. The script is deterministic (seed 46), and its printed stats match the memo. My own checks were scratch scripts in `/tmp/rv046/`, outside the repo.

## What checked out

- **Lesson citations.** I opened every `[5, Lxx:yy]` (L14:43, L14:45, L17:67, L17:73, L17:77, L20:70, L20:74, L20:76, L21:18, L21:24, L21:30, L21:36, L21:38, L21:40, L27:56, L27:514, L29:399, L35:82, L44:28, L49:48, L53:28, L53:30, L53:34, L54:63, L61:56, L91:108, L101:34, L101:42). Each line says what the memo claims. Wording caveats are listed below as F8 and F9.
- **Appendix A.** A.1–A.6 are verbatim after HTML spans are removed, and the line numbers are right. Elisions are marked with "……". The exception is A.3/L24, where text before and after the quote is cut without a mark (F10).
- **memo022 claims.** All three hold. The search for the end segment starts at the initial third segment: `memoWX_022_Chan_zhongshu.md:24` ("从初始第三条线段起") and `:51` (`e=s+2`). Touching counts as returning: `:24` ("触边仍算返回") and `:121`. The leave and retest conditions in clauses 2–4 match `:24`/`:51`. The exception is the position/"first" bounds; see F1.
- **E1–E5 by hand.** All correct.
  - E1: core `[13,16]`. Segment 3 `13→20` leaves; the retest low is 17>16, so A and B both give 17.
  - E2: retest low 16=ZG, so A gives no point and B gives 16.
  - E3: segment 3 leaves and the retest at 15 returns. Segment 5 `15→22` touches the core and ends above 22>16; the retest low is 18, so the point is 18. memo022 ends the center at e=5.
  - E4: core `[14,17]`. `17→10` leaves; the retest high is 13<14, so it is a third sell point at 13.
  - E5: core `[12,16]`. e=2 (the third member) leaves; the retest is 17, giving a point in four segments.
- **Random-path table.** The script output matches the memo: 10,000/10,000; 4,557; 5,414; 10,167 points, of which 2,379 have the third member as the leave (23.4%). I recomputed B with centers built under B's own touching rule (`centers(touch_returns=False)`). That also gives 4,557 paths, so the B count stands.
- **Trial claims.** I checked them against `trial/verdicts-r1.json` and `verdicts-r2.json`.
  - The two reviewers' (A,B) verdicts are the same on 8 of 12 sentences. One of those 8 is the reader question (no card), so they agree on 7 of 11, as the memo says.
  - No sentence got silent or swallowed.
  - The four rows that differ (L91:108, L54:157→L54:63, L35:82, L27:514) are reported correctly.
  - L91:108: R1 gives A follows / B conflicts, R2 gives fits/fits.
  - Both reviewers tie memo022's earliest-triple choice to the author's first decomposition.

## Findings

### F1 — major — 001.d clauses 2–4 are not "正是memo022的终线段条件": they lack both position bounds

- **Location:** 001.d clauses 2–5 and the paragraph after them; 003 Q6.
- **Evidence:** memo022 bounds the end segment twice: "从初始第三条线段起，**首次**满足…" (`memoWX_022_Chan_zhongshu.md:24`, `:51`). As written, clauses 2–4 bound `e` neither from below (after Z has formed) nor from above (before Z has ended).
  - **Counterexample after the end:** `18,12,16,13,20,17,10,12`. Z is `[13,16]` and memo022 closes it at e=3, q=4, giving a third buy at 17. Segment 5 `17→10` touches the core and ends below 10<13. Its retest `10→12` has H=12<13. So the literal clauses also make 12 a third sell point of the same Z.
  - **Counterexample before formation:** `1,5,4,6,4,9,0,1,0,6,5,6,0`. The center starting at s=6 has core `[0,1]`. Segment 0 `1→5` touches it and ends above 5>1, and its retest low is 4>1. So the clauses produce a "third buy" of a center that does not exist yet.
  - **Random paths (seed 46):** reading clauses 2–4 literally against every memo022 center gives a point after memo022's end in 1,648 of 10,000 paths, and a leave before the third member in 3,474 paths (`/tmp/rv046/b.py`).
  - This also breaks L20:76 "必须是第一次" under its most natural reading: after a third-kind point, later pullbacks are not third-kind points.
- **Fix:** Add a clause: "`X_e` 的位置不早于 `Z` 的初始第三条线段，且 `Z` 尚未由更早的离开结束；每个 `Z` 至多一个第三类点". Better still, adopt 003 Q6 now: define the point as "memo022终线段 `e` 之后确认回抽 `q` 的最低（最高）点". Either way the claim "正是" must wait until the clauses match.

### F2 — major — The 10,000-path "全部一致" check is tautological and does not test the clauses as written

- **Location:** 002.d, first row of the random-path table and the paragraph after it ("只说明001.d的条款没有写错").
- **Evidence:** `check_examples.py` `third_points()` loops over the centers returned by the memo022-style `centers()`. It bounds `e` by `range(z["s"]+2, min(z["q"], …))`, i.e. memo022's own s+2 start and q stop, and then applies the same test. So "A equals 022 end" compares the scan with itself under memo022's bounds. It cannot detect F1, and F1 is exactly the case where the clauses as written differ.
- **Fix:** Write the A check from the clause text alone, with no access to memo022's e/q. It would then have shown F1. Until then, state that the row confirms the script, not 001.d. Also, 002.e `rule_vs_test` should require that the rule-side program not reuse the center scanner's loop bounds.

### F3 — major — Clause-witness claims for clause 5 (and partly clause 2) do not meet the deletion test

- **Location:** 002.d paragraph after the random-path table ("条款见证都有了"); 002.e `clause_witness`; 003 Q5.
- **Evidence:** memo041's witness test asks whether deleting a clause changes an answer.
  - Clause 3 already fixes `q=e+1` for each leave. If clause 5 is deleted, E3 still gives 18, so E3 does not witness clause 5.
  - E3 and the 5,414 count compare per-leave against a different clause ("first leave only"), not against deleting clause 5.
  - E5 witnesses the *proposed* addition "离开段在初始三段之后", not clause 2 as written.
  - Clause 5's real job is the missing bound from F1: at most one point per Z, and nothing after Z ends.
- **Fix:** Re-state the witnesses:
  - E2 witnesses clause 4's strict inequality.
  - E5 witnesses the leave-position bound.
  - `18,12,16,13,20,17,10,12` witnesses the "at most once per Z / Z still open" clause from F1.
  - Either drop clause 5 as redundant with clause 3, or rewrite it as that bound.

### F4 — major — The argument against "first only" in 002.d assumes memo022's end rule

- **Location:** 002.d, E3 paragraph ("同时memo022已经在 `15→22` 处结束了这个中枢…与L53:34不合").
- **Evidence:** The argument shows that "first only" plus memo022's end rule gives a center that ends with no third-kind point. A reader holding "first only" would pair it with a different end rule: the center keeps extending after its first leave fails. The conflict with L53:34 comes from mixing the two readings, so per-leave has not been shown to follow from the source.
  - L20:76 ("并不是任何回调回抽都是第三类买卖点，必须是第一次") is at least as naturally read as "no second point after a third-kind point". The proposal does not secure that reading (F1).
  - Per-leave is therefore our choice, consistent with memo022, and not something the text forces.
- **Fix:** State clause 5 as a choice ("我们选每次离开计，因为与memo022终线段一致"). List the three readings of "第一次": per leave, first leave of Z, and no second point after a third-kind point. Send the choice to the referee next to the two disputes in 001.e, or tie it explicitly to the memo022 end rule. Don't present it as derived from L53:34.

### F5 — major — 001.g's "follows" for "1/2/3 never coincide except 2 and 3" is not implied by 001.d/001.f

- **Location:** 001.g, last paragraph.
- **Evidence:**
  - 001.f is explicitly conditional: background divergence and level trend are unsigned (001.b). A verdict that depends on unsigned grounds is at best inherited or pending, not follows.
  - "第二类在第一类之后" holds only for 2A. 2B needs no first-kind point (001.f table), and its starting low is silent. So 1–2 non-coincidence under 2B is not decided.
  - 1–3 non-coincidence works only if both points refer to the same center. The step "the first-kind point lies below the downtrend's last center, which is the nearest memo022 center" uses memo023/024 structure that is not signed.
  - 2–3 coincidence (L21:40 "只有…也只有这种情况") needs a path, which the memo does not show. Under candidate A tied to memo022 (F1 fix), a center that the downtrend already left with a confirmed down exit is closed. It cannot later receive the third buy that L21:40 describes ("上破前面下跌的最后一个中枢…回抽不触及该中枢"). Coincidence is possible only while the last center is still open. For example, with Z `[13,16]`: `…16→10, 10→14 (returns), 14→8, 8→20, 20→17` makes 17 both a 2A point and a third buy if 8 is a first-kind point. This should be shown, and the excluded closed-center reading recorded.
  - Also, 001.g says the non-coincidence follows "由定义直接推出", but L21:40 itself gives this argument ("一个在中枢之下、一个在中枢之上"). That is the source's argument, not one derived from our definition.
- **Fix:** Mark the L21:40 sentence as pending (it depends on 001.f grounds) or put it on the claims list. Add the 2–3 coincidence path, and record that a third buy relative to an already-closed downtrend center is excluded by the memo022-based definition.

### F6 — major — 002.f pseudocode is ill-defined over memo022 centers and inconsistent with the stated defaults

- **Location:** 002.c (tree default "从第四条线段起"), 002.f (`leave_after_core=True` default, loop bounds, PENDING), 005 row 2 ("暂按memo022现状").
- **Evidence:**
  - **Defaults disagree.** The tree and pseudocode default to leave-after-core, while 001.d and 005 say the provisional rule is memo022's current behaviour (third member allowed).
  - **Ill-defined scan.** The pseudocode iterates `for Z in centers` (memo022 output) but scans `e` up to `last_segment-1` with no upper bound at Z's memo022 end. With `leave_after_core=True` and an E5-shaped center, memo022 has already closed Z at s+2 and started the next center from q. The pseudocode then keeps scanning Z's core over segments that belong to the next center. The same happens with `strict=False`: B stops at a touch, while memo022's center continues. The memo admits the mismatch but leaves the function undefined. It needs either its own center scan or a stated bound.
  - **PENDING is unreachable.** memo022's input holds only completed segments (`memoWX_022_Chan_zhongshu.md:47`, `:122`), so `not completed(X[e+1])` never fires on that input. The case where `X[e]` is the last completed segment is outside the loop (`e ≤ last_segment-1`), and nothing is yielded when the loop ends without a leave, although the tree says "快照末尾仍未离开 → 尚未".
  - **Early "否".** A retest that is still in progress but has already reached ZG can safely be answered "否" before it ends, because its low can only fall further. 001.a says only "尚未" is possible before the segment ends. This is harmless but contradicts 002.e `prefix_check` wording.
- **Fix:** Default to `leave_after_core=False` to match 005, or change 005. Bound `e` by Z's own end, or derive the point directly from memo022's (e,q). Treat a leave with no following completed segment, and the end of the loop, as PENDING. Optionally allow early 否 and say so in 001.a.

### F7 — minor — "需要处理的句子只有L91:108一句" contradicts the L54:63 row

- **Location:** 002.d, trial paragraph.
- **Evidence:** The L54:63 row says "应由裁判确认这是inherited". R2 notes that under the earliest-triple division, g7 *is* a third sell, while the author's second decomposition says it is not (`trial/verdicts-r2.json` n=2). memo041 lines 125–128 say "A sentence that holds only under another method of dividing the chart conflicts, and the referee decides". So this sentence also needs action.
- **Fix:** List L54:63 (sample id L54:157) as a second item for the referee.

### F8 — minor — L21:40 is a special-case description, cited as general support for the strict inequality

- **Location:** 001.e, the "触边" paragraph and the support row of the A/B table.
- **Evidence:** In `021.md:40`, "回抽不触及该中枢" describes the 2–3 coincidence case ("凌厉地直接上破前面下跌的最后一个中枢"). "该中枢" may mean the whole center range up to GG, which is stricter than ZG. The general theorem is L20:74. Stronger support for A is in the same theorem family: L20:70 makes leaving strict ("dn>ZG或gn<ZD", `020.md:70`, which needs the raw line, because HTML stripping removes "<ZD").
- **Fix:** Cite L20:70's strict ">" as the main support for A. Mark L21:40 as a special-case description whose "中枢" may refer to more than the core.

### F9 — minor — Source paraphrase stated as stronger than the source

- **Location:** 001.a first sentence.
- **Evidence:** L21:24 says "所有买卖点都必然对应着与该级别最靠近的一个中枢的关系". It does not say that the relation *determines the category*. That is our reading.
- **Fix:** Write "原文说每个买卖点都对应它与最近中枢的关系[L21:24]；我们用这一关系区分类别".

### F10 — minor — Appendix A.3 cuts L24 without elision marks

- **Location:** Appendix A.3, first quote.
- **Evidence:** In `021.md:24`, text precedes the quote ("归纳上述…同样有效。") and follows it ("**而中枢有三种情况…**"). A.3 drops both without "……", while the other quotes do mark cuts.
- **Fix:** Add "……" at both ends.

### F11 — minor — L61:56 contains stronger evidence for dispute 2 than the memo uses

- **Location:** 001.e, second dispute; A.5.
- **Evidence:** In the same line, `061.md:56`, the author rejects center 70–73 "因为这里需要满足结合律". With 74 as the retest high, center 70–73 would make the third member 72–73 the leave. That is exactly the E5 shape, and the author rejects it on associativity grounds, not only by the "至少5段" count.
- **Fix:** Quote the 结合律 sentence in A.5 and cite it in 001.e as a direct ruling on E5.

### F12 — minor — The script's B branch uses memo022 (A-rule) centers

- **Location:** 002.d, row "候选B与候选A给出不同结果的路径 4,557条"; `check_examples.py` `third_points(closed=True)`.
- **Evidence:** B points are searched inside centers built with touching counted as returning, so the downstream centers are A's. I recomputed with `centers(touch_returns=False)` and got the same 4,557 paths, so the number stands. The method should still match 001.e's statement that B changes memo022.
- **Fix:** Compute B with its own center scan, or note in the script that the path count is unchanged under a consistent B.

## Verdict

F1–F6 are major and open.

not satisfied
