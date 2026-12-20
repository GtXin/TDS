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
