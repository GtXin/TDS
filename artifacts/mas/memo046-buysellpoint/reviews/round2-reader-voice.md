# memo046 round 2 — reader and voice review

Reviewed: `docs/memo/memoWX_046_Chan_buysellpoint.md` as of 2026-12-23, 340 lines, its figure `memoWX_046_Chan_buysellpoint/third-kind-cases.svg` and `example-check.json`.
Read against memo006, the Nakamoto writer profile in full, memo022 version one and memo041.
Reader model: knows memo022 and memo041, has not seen memo046. Line numbers are those of the memo file.
My own findings in sections 1 to 3 were written before opening round 1. Section 4 compares with round 1.

Checks made:
- E1 to E7 recomputed by hand under memo022 version one: segments, cores, leave and retest segments, and the A and B columns all match the table and `example-check.json`. The C column is not in `example-check.json`; I checked it by hand and it is right, but the memo cites [10] for the whole table.
- Random-path numbers match `example-check.json`: 4,557, 5,414, 10,167 with 2,379, 1,648, 3,474. 2,379 / 10,167 = 23.4%, so "23%" holds.
- Figure: E1, E2, E3 prices, core band 13 to 16, colours and titles match 001.d and 002.d.
- All relative links resolve. References are numbered in order of first appearance, [1] to [14].
- Voice scan of prose outside Appendix A and code blocks: no 然而、因此、此外、另外、例如、比如、即、换言之、因为、总之、值得注意; no question marks; no dashes; no parentheses except the title and the memo022-template headings; 我们 appears 9 times, each time proposing, choosing or defining.
- Index: `docs/memo/README.md` line 51 now has `| WX 046 | [Chan_buysellpoint — 按memo041定义买卖点（提案）](memoWX_046_Chan_buysellpoint.md) |`. The title matches the memo's H1. It was present when I checked.

## 1. Retelling, two lines per section, from that section alone

| Section | Retelling | Step I had to guess |
|---|---|---|
| 000 | The third-kind point can be defined on segments and centers now, the first and second kinds wait for unsigned divergence and movement. The memo is not ready, renames memo022's `[D,G]`, 终线段 and confirming pullback, and asks Sid and KWX for three decisions. | Decision 2 recommends L61, but whether the draft below already follows it. It does not. R2-M3. Why the three decisions differ from the three disputes of 001.e. R2-M3 |
| 001.a | Buy and sell points are classed by their relation to the nearest center. One segment is judged against one center, answering 是, 否 or 尚未, and the answer is 尚未 while the center is open. | How 最近 enters the definition, which never uses it. R2-m6. Whether a returned retest gets 否 while the center is still open. It does in 002.c. R2-M2 |
| 001.b | Five ground terms with their status. The third kind uses only segments and centers, the first two kinds rest on unsigned grounds and wait. | Whether memo023's 用户定稿 counts as 签字. R2-M4. That row 5 is also used by the third kind. R2-m7 |
| 001.c | 买点 has four senses and one claim in the lessons, only the structural sense S2 is defined. S1 is kept as a separate sense, not an old version. | Nothing. |
| 001.d | E1 shows a five-segment third-kind buy at 17, then the third-kind buy is defined as the low of the retest after memo022's terminal segment leaves upward. Clause 5 allows one point per center, and a draft without it gave points after the end. | What a 回试段 that returns to the core is, when clause 2 defines 离开段 as a terminal segment whose next segment does not return. R2-M1. What the 初稿 was. R2-m3 |
| 001.e | Three disputes from the text: touch, leave start and 第一次. The memo recommends A for touch, names L61's rule C, and reads 第一次 as readings one and three together. | Whether C is recommended. 000 says yes, this section does not say. R2-M3 |
| 001.f | The first kind is the divergence point that ends a down trend with two centers. The second kind has a narrow 2A and a wide 2B, and 2B is silent on its starting low. | Why 2B is wider when the table gives it the narrower rule on going below the first kind. R2-M5 |
| 001.g | Five sentences about what follows a point go to the claims list. Overlap of the second and third kinds is pending, and E7 shows how it can happen. | Nothing beyond R2-m8. |
| 002.a | The clauses must run on a segment snapshot, input segments and centers, output one third-kind point or 尚未 per center. Corpus, frame, ground, cases and candidates are frozen before a run. | Nothing. |
| 002.b | A table shows how far each memo041 step was carried. Nothing is sealed. | Nothing. |
| 002.c | The tree scans from the third member for a leave, then answers 尚未, a buy, a sell, or 否 and extension. | Nothing. |
| 002.d | Seven built cases under A, B and C, five random-path counts and a twelve-sentence trial. Two trial sentences go to the referee. | Whether the trial, run on the 初稿's A and B, still holds for the current clauses. R2-m3 |
| 002.e | Six kinds of evidence a formal run keeps. | Nothing. |
| 002.f | Pseudocode with switches for touch and leave start, yielding BUY3, SELL3, NO or PENDING. The default is memo022 as it is. | Nothing. |
| 003 | memo041's six questions answered for the third kind. Candidate A reduces to one sentence on memo022's terminal segment. | Which example witnesses 第一次. R2-m9 |
| 004 | memo037 is not used, KWX013 agrees with A and 2A. The trial sample did not separate voices. | Nothing. |
| 005 | Eight gaps with interim limits. Next is the ruling on the three disputes and a ten-lesson trial. | Nothing. |

## 2. Findings

### Blocking

None.

### Major

**R2-M1. 离开段 and 回试段 each name two different things.**
000 line 11 and clause 2 line 62 define 离开段 as memo022's terminal segment, and clause 2 includes "并且下一条线段没有回到核心". Under that definition a 回试段 never returns to the core, and clause 4 says so: "按条款2有 `L_q>ZG`". The memo then uses both words for a failed attempt:
- clause 5 line 65: "回试段回到核心时没有第三类点，`Z` 按memo022延伸，下一次离开再看它自己的回试段"
- 001.e line 88: "每次离开后的第一条回试段"
- 002.d line 160, E2: "回试段低点 `16=ZG`" under A, where `13→20` is not a terminal segment
- 002.d line 165, E7: "`13→8` 后 `8→20` 回到核心"
- 002.c and 002.f: "回试段回到核心 → 这条回试段为否"

A reader of memo022 cannot tell whether the check of the next segment belongs to the leave or to the third-kind point. This also makes clause 4 restate clause 2.
Rewrite with two fixed names:
- Clause 2: "`X_e` 是 `Z` 的一次离开：从 `X_{s+2}` 起，与核心有接触，沿自身方向向上结束于高于ZG或向下结束于低于ZD的线段。紧接它的线段 `X_{e+1}` 称为回试段。"
- Clause 3: "第一个没有回到核心的回试段所跟的离开，就是memo022的终线段，本文称为离开段。触及核心边界算回到核心[2]。"
- Clause 4 then stands as the price condition, and clause 5's "回试段回到核心" makes sense.
- 000 line 11: "把离开核心的线段称为离开，把紧接它的线段称为回试段，memo022的终线段就是回试段没有回到核心的那次离开。" Keep 离开段 for the terminal segment only, or drop 离开段 and say 终线段 throughout. One of the two, not both.

**R2-M2. 001.a says the answer is 尚未 while the center is open. The tree, pseudocode and E2 answer 否.**
- 001.a line 23: "中枢还没有结束时回答尚未，结束以后回答是或否"
- 002.c line 149: "回试段回到核心 → 这条回试段为否，Z 延伸"
- 002.f line 222: `yield NO(Z, e+1)` while `Z` is open
- 002.d E2: "否，Z延伸", with `Z` still open at the end of the path

The question in 001.a is about a segment, so the answer can be final before the center ends. Rewrite line 23: "一条线段结束以后就能回答。它是 `Z` 的回试段且没有回到核心时回答是，否则回答否。它还没有结束，或者它是 `Z` 某次离开之后尚未结束的回试段时，回答尚未。是和否以后不再改变，前提是memo030的线段不因新K线重画，重画引起的改变记为inherited。"

**R2-M3. 000's three decisions do not match 001.e and 005, and decision 2 points against the draft.**
- 000 lines 13 to 15 list 触边, 离开段的起点, 顺序.
- 001.e line 74 lists 触边, 离开段的起点, 第一次, "由裁判裁决". 005 rows 1 to 3 and line 260 ask Sid and KWX to rule on "001.e的三处分歧".
- 000 line 14: "我们建议跟第61课". 001.d clause 2 starts at `X_{s+2}`, 002.f defaults to `leave_after_core=False`, 005 row 2 says "暂按memo022现状". 001.e line 86 names C and gives no recommendation.

A reader of 000 expects the draft to follow L61 and expects no decision on 第一次.
Rewrite 000 as four items, or fold 顺序 into the paragraph:
- "2. **离开段的起点。** memo022允许第三条成员线段充当离开段，第61课不允许。我们建议跟第61课，记为候选C，这会改动memo022的终线段规则。裁决之前，下文的定义按memo022现状写。"
- "3. **第一次。** 我们建议每次离开都看它自己的回试段，第三类点出现以后不再有第三类点。"
- End 001.e line 86 with the same recommendation: "我们建议候选C。"
- Line 74 or 000: say once who the referee is: "裁判由Sid与KWX担任。"

**R2-M4. 签字 and 定稿 name different acts, and 001.b reads as a contradiction.**
- 000 line 5: "背驰和本级走势，这两个依据都没有签字"
- 001.b line 33, the 本级走势 row: "用户定稿"
- 003 line 238: "这条写法要等001.e的三处分歧裁决之后才能定稿"

A reader sees memo023 marked 用户定稿 and then told it is not signed. The memo means the memo041 referee's signature. Rewrite line 33's status: "用户定稿，未按memo041签字；memo041指出其分组有缺陷[1]". Rewrite line 238: "…裁决之后才能签字。" Keep 签字 for the referee's act and 定稿 only inside the status of memo023.

**R2-M5. The text says 2B is wider than 2A; the table says 2B is narrower on one row.**
Line 105: "2B比2A宽，它把小转大也收进来。" Table line 102: 2A allows a point below the first kind always, "允许，第101课说完全可以"; 2B "只在盘整背驰时允许". Neither contains the other.
Rewrite line 105: "2B在一处比2A宽，它把小转大也收进来；在另一处比2A窄，第二类买点低于第一类买点时它要求盘整背驰。2B的起点低点必须先定义，否则这条规则回答不了。"

### Minor

**R2-m1. One paragraph has five sentences, two prose paragraphs have one.**
- Line 86 has five sentences. Move the random-path sentence and the C sentence to their own paragraph: "随机路径上，这样的点占候选A全部第三类点的23%[10]。我们把'离开段在初始三条成员线段之后'记为候选C，它要求同时修改memo022的终线段规则。"
- Line 74 "三处分歧都来自原文本身，改措辞消除不了，由裁判裁决。" and line 260 are single sentences that are not lead-ins. Join line 74 with the referee sentence of R2-M3. Line 260 is the memo's last step and can stand.

**R2-m2. 回抽 and 中枢范围 remain in prose.**
- Line 76: "第21课说回抽'不触及该中枢'". Rewrite: "第21课说回试段'不触及该中枢'". The 回抽 in line 11 maps memo022's term and stays.
- Line 76: "'该中枢'也可能指整个中枢范围，不只是核心". 中枢范围 is not named elsewhere. Rewrite: "也可能指 `[DD,GG]`，不只是核心". memo022 readers know DD and GG from the L20 quote.

**R2-m3. 初稿 is a version the reader never sees.**
Lines 70, 176, 177 and 181 refer to the 初稿. Line 70 describes it, so 176 and 177 are readable. Line 181 "规则只给初稿的候选A和B" leaves open whether the trial verdicts still hold. Add one sentence after it: "初稿与现稿的差别只在条款5和离开段的位置，四句分歧的判决不受影响。" if that is so, or say which verdicts would change. Line 70's "条款5不是可有可无的" opens on a negation; rewrite: "条款5决定离开段的位置。"

**R2-m4. 第三类点 is used without being named.**
Clause 1 line 61 first uses "第三类点". Add to line 59: "第三类买点和第三类卖点合称第三类点。"

**R2-m5. Line 7 is stale.**
"一轮独立审阅" is now two. Rewrite: "两轮独立审阅".

**R2-m6. 最近 from 001.a is still not used by the definition.** This was round 1 F-C6.
Add to line 21: "第三类点只看它确认结束的那个中枢，这个中枢就是最近的中枢。"

**R2-m7. 001.b undercounts the rows the third kind uses.**
Line 37 "第三类买点只用到前两行". Clause 1 also uses row 5, "线段在这里充当次级别走势". Rewrite: "第三类买点只用到第一、二行和最后一行。"

**R2-m8. E7 assumes a first-kind point that 001.f would not give.**
Line 117 assumes 8 is a first-kind buy, but the path has one center and 001.f requires a down trend with two. Add: "这条路径只有一个中枢，8是假定的，只用来看第三类买点的位置。"

**R2-m9. 003 item 5 omits the 第一次 witness.**
Line 237 lists E2, E5 and E6 but not E3, which 002.e line 200 lists for 第一次. Rewrite: "触边由E2见证，离开段起点由E5见证，第一次由E3见证，条款5由E6见证。" The case table has no column where E3 changes; 002.d line 167 carries it in text, which is enough.

**R2-m10. The C column has no evidence file.**
The 候选C column of 002.d is not in `example-check.json`. Say so in line 155: "候选C一列为手算。" or add it to the script.

**R2-m11. Bold inline labels on list items remain.**
000 and 003 lists use bold inline headers, which the profile marks Never. Low priority, round 1 F-S5.

No issue found: scene before rule in 001.d, symbol order `X_0` to `L_q`, 回试段/延伸 used consistently except as above, figure titles and colours, table–text match in 002.d and the trial table, section hand-offs 001.g to 002.a and 002 to 003, references and links, picture folder name.

## 3. Summary of my findings

| Severity | Count | IDs |
|---|---|---|
| Blocking | 0 | |
| Major | 5 | R2-M1 to R2-M5 |
| Minor | 11 | R2-m1 to R2-m11 |

## 4. Round 1 major findings, status

Read after sections 1 to 3 were written.

| Round 1 | Status | Evidence |
|---|---|---|
| F-M1 leave start differs across definition, tree, pseudocode, 005 | Closed | Clause 2, tree, `leave_after_core=False` and 005 all start at `X_{s+2}`, C is named. A new mismatch with 000 decision 2 is R2-M3. |
| F-M2 core notation | Closed | Line 11 maps `[D,G]` to `[ZD,ZG]`. |
| F-M3 questions in headings and prose | Closed | No questions found. |
| F-M4 several names for one thing | Mostly closed | 继续, 签署, 代理, 回试线段 gone, CC代码快照 used. Open: 回抽 at line 76, R2-m2; 签字 against 定稿, R2-M4. |
| F-M5 symbols before scene | Closed | E1 and the figure open 001.d. The 001.e path `10,16,12,20,17` is still not called E5 by name, minor. |
| F-M6 case table cannot show witnesses | Closed for leave start | C column added, E5 shows 否. E3 still has no column, carried by text at line 167, R2-m9. |
| F-M7 figure labels P and F | Closed | E3 title reads "按每次离开为是"; line 155 says the blue box shows the price band only. |
| F-M8 overstated clause witnesses | Closed | Line 179 states clauses 1, 3 and 6 have no witness. |
| F-M9 index entry | Closed | README line 51. |

Of round 1's minors, F-C6 (最近) and F-S5 (bold inline labels) remain open, R2-m6 and R2-m11.

not satisfied
