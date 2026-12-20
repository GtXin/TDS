# Memo024 版本零 — independent logic review (2026-12-20)

An independent subagent reviewed the first draft of 版本零 against memo022 001, memo023 版本零 (PR 2 branch) and Appendix A. Findings and how they were handled:

1. X could end before the third buy point (P = top of the 终线段, before the 回抽). Fixed: in an uptrend P must come after the confirming 回抽.
2. Requiring a 终线段 for 盘整背驰 contradicts lesson 24 (万科: 盘整背驰 first, third buy point later) and lesson 37 (no third point → 盘整背驰). Fixed: only the uptrend case needs the 终线段; 盘整 X starts at the first break above G.
3. 背驰 was not tied to the 走势 type, so 扩展 or a 下跌 could yield a 背驰 of neither kind. Fixed: condition 1 (type is 上涨 or 盘整).
4. Missing rectangle edges, t₀ undefined. Fixed: no judgement when an edge is missing; t₀ = end of previous 走势, left 待定 with memo023.
5. n and type are provisional while the 走势 runs. Stated.
6. Table overclaims (rectangle edges are our choice, lesson 19 support, new-high support for 盘整). Fixed and re-cited (lesson 24 上海 example).
7. Revocation also on F(X) ≥ F(E): covered, since F(X) is recomputed with each new P. Stated.
8. Ties for P, which price, mapping times to K-lines, E-direction missing from the text block. Fixed.

No circularity found: consequences (回到B, 背驰-转折定理) stay out of the definition.

## Second round (2026-12-20): logic review and math review of the repaired 版本零

Sid's tech-writing reviewer agents live on his Mac, which was not reachable, so two new independent subagents were used: one logic review, one math review (with a synthetic numeric walk-through, MACD 12/26/9, two separated centers; F(E)=4.67, F(X)=2.08).

Verified correct: E's start price is below Zₙ.D whenever memo023 上涨 holds; F(X) never decreases as P moves, so 成立/撤销 cannot flip-flop without bound; strict new-high handles ties; no bar is counted in both E and X.

Repaired:
- 盘整 X had no anchor and could start inside Z₁: now each strict break above G after the initial third segment starts an X, which ends on return into [D, G].
- Cases that fell through (n ≥ 2 without upward 终线段 or new high, n = 0, 扩展, 下跌, missing rectangle edge) are listed as 不判断 in condition 1.
- Boundary bars: k(t) defined; new high over bars before k(X start); k(P) > k(X start); F over (k(start), k(end)].
- E's start price defined (line price at t_R, or the low at t₀); "E 向上" is now a stated requirement; the unconditional "自动满足" claim was removed because memo023's 外围 may make 上涨 impossible (moved to 待定).
- Condition 6: completion uses the up segment ending at P; status freezes when Zₙ₊₁ forms or X ends; recheck list completed; marked as this version's choice.
- F(E) = 0 case and EMA initial value stated; warm-up length left 待定.
- 依据 table: lesson 19 removed from the n ≥ 2 row; 盘整 new-high row limited to breaks above the center; lesson 61 revocation described as 力度-based.
- Note that t₀ must not be defined by 背驰 (avoids circularity with lesson 33's answer).

## Third round (2026-12-20): condensed rewrite

Sid found 版本零 wordy. It was rewritten as one-sentence definition → 术语 table → five conditions → 状态 → 不判断 → text block → 依据 table (8.3 KB → 6.1 KB). An independent equivalence review compared it with the previous version. Fixed: the freeze rule now covers Zₙ₊₁ forming in 盘整 too ("先到为准") and keeps "does not change with later n or type"; 撤销 explicitly covers 候选 and 成立; 候选 still open at freeze does not 成立 (new explicit choice); restored the t₀ 待定 item, the "见001.a" pointer and the subject of the E start price; "背驰" in 定义 marked as 候选; text block aligned with the conditions; t₀ circularity note moved to the t₀ row; 不判断 and the KWX comparison shortened.
