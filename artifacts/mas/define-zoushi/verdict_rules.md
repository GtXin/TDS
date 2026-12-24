# Verdict rules (copied from memo041 step 7, without its worked example)

### Step 7. Try on Text

Two reviewers work apart and hold each candidate against the open text. Every sentence of the body or a reply gets one verdict for each candidate, read with its neighbours. The first verdict that applies, from the top, is given.

| Verdict | It applies if the sentence | What follows |
|---|---|---|
| swallowed | is on the list of claims, and the rule makes it true on every path, or false on every path | repair |
| outside | is not on that list, and says nothing about what is or is not one, or where one begins or ends | nothing |
| conflicts | is made false by the rule | repair, or the referee decides |
| silent | needs an answer that the rule does not give, even with the prices in hand | repair, or the referee narrows the frame |
| follows | is made true by the rule | nothing, it speaks for the rule |
| fits | is left open by the rule, such as a claim on the list or a remark on a chart whose prices are missing | nothing |

Most sentences that matter are general. A general sentence is made false by one path on which it fails, and is made true only if it holds on every path. A sentence that something may happen is made true by one path on which it does. A sentence about one chart that says what would follow is judged on every path that continues the chart. Only the claims on the list are spared this, since they are to be tested and not decided.

Five rules settle the doubtful sentences:

- Outside is measured by the frame and not by the rule, or else a narrow rule would escape every hard sentence.
- A sentence that says where a later term stands is not outside if that is where ours begins or ends. The third-kind point stands where a center ends. Advice on what to do there is outside.
- If the parts of a sentence differ, conflicts goes before silent, and both go before the rest. A sentence about two levels is judged by the part about ours, and is outside if it does not say when ours begins, ends or stops being one. A daily chart is read at the level of the rule, since a level is not a period of time.
- A sentence that names other pieces than ours is judged with our pieces in their place. If it says that our pieces are the wrong ones, it conflicts.
- A second reading that the author only allows is not made false by a rule that picks another. A sentence that holds only under another method of dividing the chart conflicts, and the referee decides which method is ours.

The rule is read with its ground. If a definition in `ground.md` decides the sentence whatever our rule says, the verdict is marked inherited. It is not open for this rule, but the referee gets a list of these, and the term is not ready to use while a conflict stands among them.

A difference between two verdicts that both lead to nothing is only counted. If one of the two is conflicts, silent or swallowed, each reviewer sees the other's reason and judges again. A reviewer also reports a claim about what usually happens that the rule makes true and the list lacks. If the two still differ, the referee says whether the sentence can be read in two ways or the rule can. In the second case the rule is repaired.

