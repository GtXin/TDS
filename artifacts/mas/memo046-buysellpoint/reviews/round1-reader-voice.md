# memo046 round 1 — reader and voice review

Reviewed: `docs/memo/memoWX_046_Chan_buysellpoint.md` as of 2026-12-23, its figure `memoWX_046_Chan_buysellpoint/third-kind-cases.svg`, and the evidence files `example-check.json`, `corpus-search.json`, `trial/sample.json`, `trial/verdicts-r1.json`, `trial/verdicts-r2.json`.
Read against memo006, the Nakamoto writer profile in full, memo022 version one and memo041.
Reviewer reader model: knows memo022 and memo041, has not seen memo046.
Line numbers are those of the memo file.

Checks made:
- The E1 to E5 answers were recomputed by hand under memo022 version one. All five match the table and `example-check.json`.
- The random-path numbers match `example-check.json`: 10,000 / 4,557 / 5,414 / 10,167 / 2,379.
- The verdict table matches the two verdict files. 7 of 11 non-question sentences agree, and the four rows shown are the four that differ.
- The cited lines L20:70, L20:74, L21:18, L21:24, L27:56, L17:67 and L61:56 say what the memo says they say.

## 1. Retelling, two lines per section, from that section alone

| Section | Retelling | Step I had to guess |
|---|---|---|
| 000 | The third-kind point can be defined now on segments and centers. The first and second kinds wait for divergence and movement. The memo is not ready and asks Sid and KWX for three decisions. | What 回试, ZG, 离开段 and 第三条成员线段 mean. All four appear before they are defined. F-C1 |
| 001.a | A buy or sell point is a price classified by its relation to the nearest center. The memo judges one segment against one center, with yes, no or not yet as answers. | What 上游快照不重画 means. Whether 最近 means nearest in time or in price, and how it enters the definition, which never uses 最近. F-C6 |
| 001.b | Of five ground terms, only segments and centers are in force. Everything first and second kind rests on unsigned divergence and movement, so it waits. | Nothing. |
| 001.c | 买点 has five senses in the lessons, and only the structural three-kind sense is defined. S5 is a claim, not a sense. | Why S5 counts as one of 五种意思 when the table calls it 命题，不是定义. F-C7 |
| 001.d | A third-kind buy point is the low of the first retest after an upward leave whose low stays above ZG. This is exactly memo022's confirming pullback. | Which segments may be the leaving segment. Clause 2 gives no index range, and that is the disputed point of 001.e. F-M1. Also that `[ZD,ZG]` is memo022's `[D,G]`. F-M2 |
| 001.e | Two disputes come from the text: whether touching ZG counts, and whether the third member may be the leaving segment. The memo recommends A and following L61. | Which reading the definition in 001.d currently takes on the second dispute. F-M1 |
| 001.f | The first kind is the divergence point that ends a down trend. The second kind has a narrow reading 2A and a wide reading 2B, and 2B is silent on its starting low. | Nothing. |
| 001.g | Five prominent sentences about what follows a point are moved to the claims list. Non-overlap of the kinds follows from the definitions. | Nothing. |
| 002.a | Input is memo030 segments and memo022 centers. Output is one third-kind point or not yet per center, frozen before a formal run. | Why the section opens with meta-text and not from the problem left by 001.g. F-S9 |
| 002.b | A table shows how far each memo041 step was carried. Nothing is sealed. | Where the 2A and 2B cases are. They do not exist in the memo. F-T2 |
| 002.c | The tree scans for leaves from the fourth segment, checks the next segment, and returns a point, extension or not yet. | Why the main path takes the fourth segment when the definition and section 005 take memo022's third. F-M1 |
| 002.d | Five built cases, 10,000 random paths and a twelve-sentence trial check the clauses. Only L91:108 needs action. | Why the three other disagreeing rows need no action. That is memo041's rule that differences among fits, follows and outside are only counted, and it is not stated. F-C9. Also what P and F mean in the figure. F-T1 |
| 002.e | Six evidence items are required for a formal run. | Nothing beyond F-M1. |
| 002.f | The pseudocode yields BUY3, SELL3 or PENDING per center, with switches for the two disputes. | Why the default `leave_after_core=True` differs from the interim rule. F-M1 |
| 003 | memo041's six questions applied: the term is needed, one concept, grounded for the third kind, clause 6 removable, simplest form is memo022's pullback. | Nothing. |
| 004 | memo037 and KWX013 are compared. The trial sample did not separate voices. | That L54:157 in this section is the row labelled L54:63 in 002.d. F-T4 |
| 005 | Seven gaps are listed with interim limits. The next step is the referee ruling and a ten-lesson trial. | Nothing. |

## 2. Findings

Severity: blocking stops acceptance outright. A major finding must be fixed before the memo is sent to the referee. A minor finding can be fixed in the same edit.

### Blocking

None.

### Major

**F-M1. The definition, tree, pseudocode, table and interim rule take different positions on where a leave may start.**
- 001.d clause 2, line 56: "线段 `X_e` 与核心有接触…" gives no lower bound on `e`. 001.d line 62 says clauses 2 to 4 equal memo022, which starts at the third member.
- 002.c line 133: "从第四条线段起〔候选：从第三条起，即memo022现状〕" takes the L61 position as the main path.
- 002.f line 195: `leave_after_core=True` is the default.
- 005 row 2, line 235: "暂按memo022现状".
- 002.e line 189: "E5…对应条款…2". As 001.d is written now, removing clause 2 does not change E5.

Rewrite:
- Clause 2: "离开段。线段 `X_e` 不早于 `Z` 的第三条成员线段，与核心有接触，沿自身方向向上结束于高于 `ZG` 的价位，或向下结束于低于 `ZD` 的价位。"
- Write the L61 option once as a named candidate, for example 候选C: "`X_e` 在初始三段之后".
- Make the tree main path "从第三条线段起〔候选C：从第四条起〕".
- Set `leave_after_core=False` as the default, so the pseudocode follows 005.

**F-M2. The core notation differs from memo022.**
memo022 version one writes the core as `[D, G]` with `D = max(L_i)` and `G = min(H_i)`. memo046 writes `[ZD,ZG]` from line 11 onward and credits it to memo022: line 30 "核心 `[ZD,ZG]`…memo022版本一", line 55 "核心 `[ZD,ZG]` 固定不变[2]". A memo022 reader cannot match the two without guessing.
Rewrite for clause 1: "`Z` 是memo022版本一给出的本层中枢，memo022的固定区间 `[D,G]` 本文按原文第20课记为 `[ZD,ZG]`，称为核心，固定不变[2]。"

**F-M3. The memo asks questions in headings and prose.**
- 000 items 1 to 3, lines 11 to 13, are questions: "回试触及ZG算不算第三类买点。" "离开段能不能是中枢的第三条成员线段。" "是否先签第三类，再处理第一、二类。"
- 001.e line 78: "**第三条成员能否离开。**"
- 003 lines 217 to 222: "需要这个术语吗。" "只有一个概念吗。" "依据落地吗。" "只说它是什么吗。" "每条都有用吗。" "还能简化吗。"
- 002.d line 163 has a table cell "…是否一致", which is minor.

memo041 003 has the same shape in English, so the source shares the fault. Rewrite each as a statement or a label:
- 000: "1. **触边。** 回试低点等于ZG时，我们建议不构成第三类买点，与memo022中枢的触边规则一致。" "2. **离开段的起点。** 第61课要求离开段在初始三段之后，memo022允许第三条成员离开。我们建议跟第61课，这会改动memo022的终线段规则。" "3. **顺序。** 我们建议先签第三类，再处理第一、二类。"
- 001.e: "**离开段的起点。**"
- 003: "1. **术语必要。**" "2. **单一概念。**" "3. **依据落地。**" "4. **只说是什么。**" "5. **条款都起作用。**" "6. **更简单的写法。**"
- 002.d cell: "候选A的点与memo022终线段后的回抽相同的路径".

**F-M4. One thing has several names. The worst drift is 回试, 回抽 and 回调.**
001.d clause 3 names the segment after a leave 回试段, for both directions. The text then switches names:
- line 62 "确认回抽线段"
- line 154, E4: "`10→13` 回抽"
- line 163 "终线段后的回抽"
- line 222 "确认回抽线段"
- line 53 "回试线段" against "回试段" elsewhere

Rewrite: define once in clause 3, "`X_q` 是紧接 `X_e` 的线段，称为回试段，即memo022的确认回抽线段". Drop the 即 from that sentence: "…称为回试段，它就是memo022的确认回抽线段。" After that, use 回试段 only, E4 included. 回调 stays only inside quotes of 2A at line 90.

Other drift, minor, fix in the same pass:
- 延伸 and 继续 name the non-closing outcome. Line 59 has "中枢按memo022继续". Lines 74, 152 and 208 and the tree have "延伸". Pick 延伸, which is the L20:70 term.
- 第三条成员, 第三条成员线段, 初始三段 and 第三段 name one thing. Pick 第三条成员线段.
- 本级别 at line 19, 本层 at line 30 and 本级 at lines 31 and 84: say once that 本层 is memo022's level and 本级 is memo023's, or use one word.
- 签署 at lines 5, 35, 82 and 236, 签字 at line 7, and 定稿 at lines 31 and 222 name the referee's act. memo041 calls it sign or seal 封存, and 封存 is already used for sealing the replies. Use 签字 for the referee and 封存 only for the sealed replies.
- 代理 at line 170 and 审查者 in the table name the same two reviewers. Use 审查者.
- 快照 means a memo030 segment snapshot at lines 21 and 113 and a CC repository snapshot at line 296. Call the second one CC代码快照.
- 框定 and 依据 in 001.a and 001.b, then frame and ground in 002.a line 113. Use one pair.

**F-M5. The story order puts symbols before any scene.**
001.d gives six clauses with `X_e`, `X_q`, `L_q` and `H_q` before the reader has seen a single price path. The first path appears in 001.e line 78 as unnamed numbers. The figure and E1 come only in 002.d, 90 lines later. 002.b line 122 names "案例E1到E5" before they are defined.
Rewrite: put E1 and the figure at the head of 001.d. "价格依次为18、12、16、13、20、17。前三段的共同区间是 `[13,16]`，第四段从13升到20离开，第五段回落到17没有回到核心，17就是第三类买点。" Follow it with the one-sentence definition and the clauses. Call the 001.e path E5 by name. Leave the full table in 002.d.

**F-M6. The case table cannot show the clause witnesses that 002.e and 003 claim.**
The table has only the touch columns 候选A and 候选B, line 149. E3 witnesses the 第一次 reading, and E5 witnesses the leave-start reading, but neither column changes for them. E5 even puts the other dispute into the A column: "是，17，只有四段".
Rewrite: add two columns, "第一次按中枢只算一次" and "离开段在初始三段之后", with E3 giving 否 under the first and E5 giving 否 under the second. Then the line 157 text and 002.e line 189 can point at the cells.

**F-M7. The figure uses undefined labels.**
The E3 panel title reads "E3 第二次离开后回试18：P是，F否". P and F are script labels for per-leave and first-only and appear nowhere in the memo.
Rewrite the title: "E3 第二次离开后回试18：按每次离开是，按中枢只算一次否".
Minor, same figure: the blue core box runs to the right edge of each panel, past memo022's right edge `t_R`, where the terminal segment crosses `G`. Either end the box at `t_R`, or say in the lead-in that the box shows the price band only.

**F-M8. 002.d overstates the clause witnesses.**
Line 168 says "memo041数据检查第五项要求的条款见证都有了". The random rows witness only the touch rule, the 第一次 rule and the leave-start rule. Clauses 1, 3 and 6 have none, and 003 item 5 itself says clause 6 has no witness. The B-against-A row compares two candidates and is not a single-clause count.
Rewrite: "后三行说明触边、第一次和离开段起点三条规则在粗网格上经常单独决定答案。条款1、3、6没有见证，条款6在003标为可删。"

**F-M9. The memo has no index entry.**
`docs/memo/README.md` lists WX 043 and WX 045 but not WX 046. memo006 section 001 requires the entry for a new memo.
Fix: add `| WX 046 | [Chan_buysellpoint — 按memo041定义买卖点（提案）](memoWX_046_Chan_buysellpoint.md) |`.

### Minor

**F-S1. Formal connectives appear in prose.**
- Line 62: "第三类买点因此是memo022中枢结束事件上的一个价位". Rewrite: "第三类买点是memo022中枢结束时的一个价位，中枢规则错在哪里，第三类买点就继承到哪里。"
- Line 157: "我们因此按每次离开计。" Rewrite: "我们按每次离开计。"
- Line 296: "CC因此不能为本文任何候选提供实现对照。" Rewrite: "CC不能为本文任何候选提供实现对照。"
- Line 133, inside the tree: "即memo022现状". Rewrite: "〔候选C：从第四条起〕", following F-M1.
- Line 157: "同时memo022已经在 `15→22` 处结束了这个中枢" uses 同时 as a link word. Rewrite as its own sentence: "memo022在 `15→22` 处已经结束这个中枢，中枢结束了却没有第三类买点，与L53:34不合。"
- 因为, 也就是 and 而且 at lines 262, 268, 270 and 292 are inside quotes and are fine.

**F-S2. Parentheses appear in prose labels.**
Lines 84 and 86 read "**第一类买点（条件式）。**" and "**第二类买点（条件式）。**". The section title already says 条件式. Rewrite: "**第一类买点。**" and "**第二类买点。**"
Headings "Definition (What)" and similar follow the memo022 template and are left alone.

**F-S3. 我们 is used for reporting, not only for proposing or defining.**
- Line 7: "我们做了关键词检索…". Rewrite: "本次做了关键词检索、约二十段原文精读、一次十二句的判决小试和一万条随机路径的数据检查。"
- Line 62: "我们用一万条随机路径核对过，两种写法给出同样的点". Rewrite: "一万条随机路径上，两种写法给出同样的点，见002.d。"

**F-S4. Two paragraphs exceed four sentences.**
Line 7 has five sentences: move "结构沿用memo022…" and the memo025/KWX013 sentence into their own paragraph. Line 157 has five: put the E5 sentence in its own paragraph, or drop it, since F-M5 names E5 earlier.

**F-S5. Lists use bold inline headers.**
The 001.d clauses, the 000 decisions and the 003 questions all use bold inline headers. The profile marks inline-header lists Never. Clauses are referred to by number, so the labels can go: "1. `Z` 是…". Keep the labels only if the referee wants them. This is low priority.

**F-S9. The section openings do not hand a problem forward.**
- 002.a line 113 opens with "本节说的是怎样得到并检验一条定义，不是生产代码的计划。", which is meta-text. Rewrite: "001.d的条款要能在线段快照上逐段执行，才能做memo041第七步的数据检查。输入是…"
- 003 opens with "按memo041的六问做初查：" and no reason. Rewrite: "002的检查只说明条款没有写错，不说明每条都必要。memo041的六问初查如下…"
- 001.g closes on "判为follows" and 002.a does not pick that up.

**F-C1. Terms appear before their definitions in 000.**
回试, ZG, 离开段, 第三条成员线段 and 触边 are all used in 000. After the F-M3 rewrite, keep 000 in memo022 words: 确认回抽线段, `G`, 终线段, 初始第三条线段. Alternatively, add one sentence: "下文把中枢上沿 `G` 记为ZG，把离开中枢的线段称为离开段，把其后一条线段称为回试段。"

**F-C2. Symbols in 001.d are not introduced.**
The indexing of `X_e` and `X_q` is used before 002.c introduces `X_0…X_m`. Add to clause 1: "线段按时间编号为 `X_0,X_1,…`，`Z` 的初始三条成员线段为 `X_s,X_{s+1},X_{s+2}`。" This also defines `Z.s` used at line 197.

**F-C3. 上游快照不重画 is undefined.**
At line 21, write it as memo041 does: "前提是memo030的线段不因新K线重画，重画引起的改变记为inherited。"

**F-C4. 001.e line 78 counts the wrong population.**
"这样的点占全部第三类买点的23%" is wrong: the 10,167 points include sell points, per the table "候选A的第三类点总数". Rewrite: "占候选A全部第三类点的23%".

**F-C5. 003 item 6 covers only the upward case.**
"候选A等于memo022向上终线段之后确认回抽线段的最低点" leaves out the sell side. Rewrite: "候选A等于memo022终线段之后回试段的端点：向上取最低点，向下取最高点。"

**F-C6. 最近 from 001.a never enters the definition.**
001.a says the class comes from "本级别最近一个中枢", but 001.d works on any center `Z`. Add one sentence to 001.a: "第三类点只看它所确认结束的那个中枢，这个中枢就是最近的中枢。" Alternatively, drop 最近 from 001.a and keep it in the L21:24 quote.

**F-C7. 001.c line 39 miscounts the senses.**
"五种意思" conflicts with S5 being "命题，不是定义". Rewrite: "原文里的'买点'有四种意思和一条命题。"

**F-C8. The pseudocode does not return two of the answers 001.a promises.**
001.a promises 是, 否 and 尚未. The pseudocode yields no 否 for returned retests and no 尚未 at the end of the snapshot, though the tree has "快照末尾仍未离开 → 尚未". Add `yield NO(Z, e, e+1)` at the comment line and `yield PENDING(Z, None)` after the loop when nothing was yielded. Alternatively, state that only positive and pending results are emitted.

**F-C9. 002.d does not say why only L91:108 needs action.**
The reader has to infer it from memo041. Add before line 179: "按memo041第七步，fits、follows、outside之间的差别只计数。"

**F-T2. 002.b step 4 lists cases that do not exist.**
"案例E1到E5及2A、2B案例" names 2A and 2B cases, but the memo has none. Rewrite: "案例E1到E5；2A、2B尚无案例".

**F-T4. 002.d and 004 label the same sentence differently.**
The row "L54:63" in 002.d is the sampled sentence L54:157 that 004 discusses. Use "L54:157，转引L54:63" in the table.

**F-R1. Citation numbers are out of order.**
Reference [13] is first cited at line 170, before [12] at line 226. memo006 section 004 asks for numbering in order of first appearance. Swap the numbers: memo037 becomes [13] and the trial becomes [12].

**F-R2. Load-bearing lines have no Appendix A quote.**
L20:70 supports candidate A, and L27:56 decides the first kind and S4. Neither is quoted in Appendix A. Add L20:70 to A.2 and add an A.x entry for L27:56.

**F-R3. Section 000 is longer than memo006 asks.**
memo006 asks for a short paragraph in 000. 000 has two paragraphs and a list. This is acceptable for a proposal that asks for decisions. Shorten only if F-S4 is applied.

No issue found:
- Image path and the sibling folder name match memo006 section 007.
- All relative links resolve: memo025, KWX013, memo030, memo023, memo024 and memo037, the chan_theory lessons, the CC snapshot README, and the artifacts.
- Section numbering and titles follow the memo022 layout.
- No hedges were found on the mechanism.
- No question marks or dashes appear in prose.

## 3. Summary of open items

| Severity | Count | IDs |
|---|---|---|
| Blocking | 0 | |
| Major | 9 | F-M1 to F-M9 |
| Minor | 20 | F-S1 to F-S5, F-S9, F-C1 to F-C9, F-T2, F-T4, F-R1 to F-R3 |

not satisfied
