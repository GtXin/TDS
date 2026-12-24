# Round 3 — reader and voice review of memo046

Reviewer: Claude subagent, 2026-12-23. Read: memo046 lines 1–345, the figure SVG source, memo006, writer-profile.md in full, memo022 001–002, memo041 000–003, `example-check.json`. The findings in sections 1–4 were written before opening any earlier review file. Nothing else was edited.

Index: `docs/memo/README.md` line 51 has the WX 046 entry. The entry is present and its link works.

## 1. Two-line retelling, section by section

Each retelling uses only that section. "Guess" marks a step the reader has to supply.

| Section | Retelling | Guess |
|---|---|---|
| 000 | The third-kind point needs only segments and centers, so it can be defined now. First and second kinds wait for divergence and level movement. The memo is not ready, it renames `[D,G]` as `[ZD,ZG]`, names the leaving segment and the retest segment, and asks the referee for three decisions. | The leaving segment is defined as lying "中枢之后", but item 2 then says memo022 lets the third member be the leaving segment. The reader has to guess which one holds. Candidate C is named here, but A and B are not, and 005 later uses them. |
| 001.a | Each buy point relates to the nearest center, and the third kind marks where the center ends. The judged object is one segment and one center. The answer is not yet, yes or no, and it is final unless memo030 redraws. | Which segment's low is judged is left open, and only 001.d shows it is the retest segment. The claim that without the term one "说不出中枢结束在哪个价位" clashes with memo022, whose right edge already sits at a price. |
| 001.b | The ground table: the third kind uses the segment and center rows. The first and second kinds rest on unsigned rows, so they wait. | "第六步第三问": memo041 step 6 only points to section 003, and the question is 003 question 3. |
| 001.c | "买点" has four senses and one claim. Only S2 is defined here, and S1 is a separate sense, not an older version. | None. |
| 001.d | Scene E1, then a one-sentence definition and six clauses. Clauses 2–5 equal memo022's end-segment rule. The word "第一次" cannot be dropped. | The one-sentence definition can be read as reading 2, which 001.e rejects. The 3,474-path count is presented as evidence for "第一次", but it bears on where the leave starts. |
| 001.e | There are three divergences: touch, where the leave starts, and "first". The memo recommends A, C and readings 1 and 3. | E5 is used without a label. E2 and E3 are promised for 001.e but never cited there. The three readings have no names. |
| 001.f | The first kind is a conditional on trend divergence. The second kind has candidates 2A and 2B, and the start low of 2B is a gap. | None. |
| 001.g | Five claims about what follows go to testing. The overlap of the second and third kinds is shown on one path. | The path is E7 of 002.d, which goes unsaid here. Overlap is a claim about what a point is, not about what follows, and it sits in a list of after-claims. |
| 002.a | The input is the segment snapshot and the centers. The output is one third-kind point per center, or not yet. | The output omits the 否 answers that 002.c and 002.f produce. |
| 002.b | A table gives the status of the eight memo041 steps. | None. |
| 002.c | A decision tree over leaving segments and retests. | None. |
| 002.d | Seven built cases with answers under A, B and C. There are six random-path counts and a twelve-sentence text trial. | "第一次按中枢只算一次" is a fourth name for reading 2. "初稿" is never defined. The memo does not say whether L91:108 was judged again as memo041 requires. |
| 002.e | The evidence a full run must keep. | None. |
| 002.f | Pseudocode. The default parameters are memo022 as it stands. | `leave_after_core` says core, but C means after the three seed members. |
| 003 | The six minimalist questions, answered in a first pass. | Q1 says the term is needed to say where a center ends. Q6 says candidate A is memo022's end rule plus one endpoint. A reader sees the tension and gets no answer. |
| 004 | memo037 is set aside, and KWX013 agrees with A and 2A. The sampling flaw and three memo041 rule questions are listed. | None. |
| 005 | Eight open items and the next step. | The memo041 rule questions that 002.d says go to the referee have no row. |

## 2. Findings

No blocking findings.

### Major

M1. The definition of the leaving segment in 000 contradicts clause 2 and 000 item 2.
- Quote 000: "中枢之后沿自身方向结束在核心以外的线段称为离开段"
- Quote 001.d clause 2: "离开段 `X_e` 从 `X_{s+2}` 起，与核心有接触"
- Under memo022 the leaving segment may be the third member, as in E5, so it is not "中枢之后". Core contact is also missing.
- Rewrite: "从中枢第三条成员线段起，与核心有接触、沿自身方向结束在核心以外的线段称为离开段，紧接离开段的一条线段称为回试段。"

M2. The one-sentence definition admits the reading that 001.e rejects.
- Quote: "第三类买点是中枢第一次被离开而回试段没有回到核心时，回试段的最低点。"
- "中枢第一次被离开" reads as reading 2, under which E3 is no. Clause 5 gives yes.
- Rewrite: "第三类买点是离开段的回试段第一次没有回到核心时，这条回试段的最低点。"

M3. The figure and 001.e do not match.
- Quote 001.d: "E2和E3是001.e要用的两条变体。"
- 001.e cites neither E2 nor E3. The figure titles use candidates A and B, which are not defined until 001.e: "E1 五段：17>16，A、B都是第三类买点", "E2 回试段低点16=ZG：A否，B是".
- Rewrite: in 001.e, end the touch paragraph with "E2的回试段低点等于ZG，候选A回答否，候选B回答是。" End the first-time paragraph with "E3的第一次回试回到核心，第二次离开后的18按条款5是第三类买点，按第二种读法为否。" Then say in 001.d that the figure titles use the candidates of 001.e.
- Move this sentence from 002.d to just below the figure: "图中蓝色矩形只表示核心的价格范围，不表示memo022矩形的左右边。" A memo022 reader otherwise reads the box as the memo022 rectangle.

M4. E5 and E7 are used before they are defined.
- Quote 001.e: "E5在候选C下回答尚未，中枢还没有结束。" The path `10,16,12,20,17` is in the paragraph before, but the label E5 is first given in the 002.d table.
- Rewrite: "价格 `10,16,12,20,17`，记为E5，只有四段……" Do the same in 001.g: "价格……记为E7".

M5. The three readings of "第一次" carry no fixed names, and 002.d uses a fourth wording.
- Quotes: 001.e "这句话有三种读法：每次离开后的第一条回试段；中枢第一次离开后的回试段；第三类点出现以后，不再有第三类点". 002.d "E3在'中枢第一次离开后的回试段'这一读法下为否". 002.d table "第一次按中枢只算一次与按条款5计".
- The reader has to guess that "按中枢只算一次" is reading 2. The script key `A_strict_first_only` confirms it.
- Rewrite: name the readings 读法一、读法二、读法三 in 001.e, then use "读法二与条款5给出不同结果的路径" in the table and "E3在读法二下为否" in 002.d.

M6. The evidence for "第一次" is credited with a count that tests a different clause.
- Quote: "条款5里'第一次'三个字不能省。……初稿只写了离开和回试的价格条件，没有限定位置，……在3,474条上给出中枢形成之前的点[12]。"
- A point given before the center forms is excluded by clause 2, "从 `X_{s+2}` 起", not by "第一次". "初稿" is never defined, and it is draft history, which memo006 003 says to remove.
- Rewrite: "条款5里'第一次'三个字不能省……见002.d的E6。条款2的起点也不能省，去掉它，一万条随机路径中有3,474条在中枢形成之前给出点，另有1,648条在中枢结束之后给出点[12]。" Do the same for the two "初稿" rows in the 002.d table.

M7. The necessity claim in 001.a and 003 Q1 clashes with the memo's own admission and with memo022.
- Quote 001.a: "没有这个概念，就说不出中枢结束在哪个价位上。"
- Quote 001.d: "条款2到5合起来就是memo022的终线段规则。"
- memo022 already fixes the end segment and a right edge at `G` or `D`. What memo022 lacks is a named price for the retest's extreme, which is where later movement starts.
- Rewrite 001.a: "第三类买卖点标记中枢结束后回试的价位[5, L53:34]，memo022给出终线段，但没有给这个价位命名。"

M8. The 001.g overlap paragraph has six sentences and is misplaced.
- Quote: "第21课说第一类与第二类、第一类与第三类不重合……之后不会再有它的第三类买点。"
- The limit is 2–4 sentences. Overlap says what a point is, not what follows it, so it does not belong among 001.g's after-claims.
- Rewrite: move the paragraph to the end of 001.f as its own subsection, "重合", and split it into two paragraphs: first the L21:40 claim and the wait for 001.f, then the E7 walk-through.

### Minor

m1. "我们按memo041的八步程序[1]审查买卖点": this "我们" reviews rather than proposes, defines or chooses. Rewrite: "本文按memo041的八步程序[1]审查买卖点".

m2. "按memo041第六步第三问" should say "按memo041第003节第三问" or "第六步所用的第三问". Step 6 only points to section 003.

m3. Reference numbers break first-appearance order. In 001.b, [10] is cited before [9]. Swap them, or cite memo024 before memo044 by renumbering. memo006 004 requires AMA order.

m4. The figure legend uses "绿：回试段q" and "红圈：候选点", while the text uses `X_{e+1}`, 回试段 and 第三类点. Rewrite: "绿：回试段e+1　红圈：回试段低点". This keeps one name per thing.

m5. The text uses both "结构三类买卖点" in 001.c and "三类结构买卖点" in 003 Q2. Use the first everywhere.

m6. The clauses do not answer for a segment inside the center that is neither a leaving segment nor a retest. 001.a asks about any segment. Add to clause 5: "不是回试段的线段对 `Z` 回答否。"

m7. 002.a "输出是每个中枢的第三类点……或者尚未" omits the 否 answers that 002.c and 002.f yield. Add "，以及回答否的回试段".

m8. In 001.e, `dn>ZG`, `gn<ZD` appear without definition. Add "第n个次级别走势的低点dn、高点gn".

m9. In 002.f, `leave_after_core` should become `leave_after_seed`. C means after the three seed members, not after the core.

m10. In 002.d, "需要处理的是L91:108" does not say whether the two reviewers saw each other's reasons and judged again, as memo041 step 7 requires when one verdict is conflicts. State that flatly, either way.

m11. 005 has no row for the memo041 rule questions. 002.d sends one to the referee and 004 lists three. Add the row: "memo041的三处规则不清 | 送裁判，本文不改". This hands the problem forward.

m12. The closing line of 005 is a one-sentence paragraph that is not a lead-in. Join it to a one-sentence statement of what signing the third kind unlocks, or keep it, since it is the hand-off line.

m13. The title carries parentheses, "（提案）". Headings are not prose, so this is acceptable. It is noted only because the index entry copies it.

## 3. Voice

A grep of lines 1–265 outside code blocks finds no 然而、因此、此外、另外、例如、比如、即、换言之、因为、总之 or 值得注意. It finds no parentheses or dashes in prose and no questions. The exempt hits are the pseudocode's `# 默认即 memo022` and the A.2 quote's "换言之". Claims come first in 000, 001.d and 001.e. Limits are stated flatly, as in 002.d: "它只检查脚本，不检查定义，这里不列". The only paragraph over four sentences is 001.g's, covered in M8.

## 4. 000 against 001.e and 005

- Touch: 000 item 1 recommends no point at `=ZG`. 001.e recommends A. 005 row 1 uses A for now. These are consistent.
- Where the leave starts: 000 item 2 recommends C, says it changes memo022 and says the text follows memo022 until a ruling. 001.e and 005 row 2 agree. The definition sentence in 000 contradicts this, as covered in M1.
- First time: 000 item 3 matches 001.e's choice of readings 1 and 3, and 005 row 3.
- The figure's E1, E2 and E3 match the 002.d table and the script output in `example-check.json`. I checked all seven cases by hand.

## 5. Round 2 major findings still open

I read `round2-reader-voice.md` after writing sections 1 to 4.

| Round 2 major | Status | Evidence in the current memo |
|---|---|---|
| R2-M1: 离开段 and 回试段 each name two things | Closed in the clauses, with one remnant in 000 | Clause 2 now defines 离开段 as any leave with core contact. Clause 5 names the first one that satisfies clause 4 memo022's 终线段. 000 still says "中枢之后…称为离开段", which is M1 above. |
| R2-M2: 尚未 against 否 while the center is open | Closed | 001.a: "线段还没有结束时回答尚未，结束以后回答是或否". The answer for a whole center is stated separately. |
| R2-M3: 000's decisions do not match 001.e and 005 | Closed | 000 now lists 触边、离开段的起点、第一次, recommends C, says the text follows memo022 until a ruling and names the referee. 001.e: "并建议采用它". 005 rows 1–3 match. |
| R2-M4: 签字 against 定稿 | Closed | 001.b: "memo023为用户定稿，未经memo041签字". 003 Q6: "才能签字". |
| R2-M5: whether 2B is wider than 2A | Closed | 001.f now says "2B在一处比2A宽……在另一处比2A窄". |

No round 2 major is fully open. The only remnant is the R2-M1 wording in 000, now M1.

Round 2 minors still open: R2-m2, 回抽 and "整个中枢范围" in 001.e. R2-m3, 初稿, now M6. R2-m4, 第三类点 is never named as the joint term, and 000 item 3 uses it first. R2-m6, 最近 is not used by the definition. R2-m7, "第三类买点只用到前两行" while clause 1 uses row 5. R2-m9, 003 Q5 still omits E3. R2-m11, bold inline labels. Closed: R2-m1, R2-m5, R2-m8, since E7 now has two centers, and R2-m10, since `C_leave_after_core` is in `example-check.json`.

## 6. Verdict

There are no blocking findings, 8 major and 13 minor. The round 2 majors are closed. The new majors come from a fresh-reader pass: the 000 definition, the one-sentence definition, the figure-to-001.e link, unlabeled E5 and E7, the unnamed readings, misattributed evidence, the necessity claim and one six-sentence paragraph. Each is a local rewrite. None changes the definition or the candidates.

not satisfied
