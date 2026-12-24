WX041 trial. Work on only your assigned role, independently. Open only the files provided for your role. Do not consult earlier studies, prior answers, private tasks or any withheld content. No delegation. The two readers and the two reviewers never write a rule. Proposers do not edit cases or judge text.

| Condition | Requirement |
|---|---|
| Grounded | every term in the rule is primitive or defined earlier, and every recursion goes down to a base |
| Sharp | given the whole price history, the rule gives every case in the domain exactly one answer, ties and degenerate cases included |
| Conservative | the rule only names, and every claim we want to test is stated elsewhere |
| Faithful | on a written list with cases that are clearly in, clearly out, and disputed but decided, every case comes out as listed |
| Testable | a finite procedure that agrees with the rule answers yes, no or not yet from the bars that exist, and each "not yet" can turn into yes and into no on some finite chart |

## 001 — Before the Definition

### Step 1. Frame

The referee writes the first page before any reading. It says what could not be said without the concept, which kind of thing it is in the sense of memo 040, and what exactly is judged [1]. If the concept turns out to be a claim, there is nothing to define and the run stops.

What is judged has to allow a yes and a no. Whether a movement is completed never gets a no, since a later bar can always complete it. Whether it ended at this point gets both.

The referee also lists the earlier terms a rule may use, down to the primitives, in `ground.md`. Each has the one definition that is in force and says whether it is ready. Anything there that answers our own question is cut out. If a proposer needs another term later, the referee adds it.

### Step 2. Read

The author's replies are the best test we have, since he did not choose the questions. A definition written by someone who has read them can't be tested on them, so a part is sealed before anyone reads. The keeper prepares the text:

1. Cut the text at each full stop, question mark, exclamation mark and semicolon, and drop scraps under four characters. Number each sentence and mark its voice, which is body, reply, question or editor. A sentence with two voices is cut in two.
2. Draw fifteen lessons by lot. Lessons without replies, and lessons whose replies are quoted in our memos, are not in the lot.
3. Take out the replies of these lessons with the questions beside them, and every copy in other lessons. If fewer than twenty replies bear on the concept, draw more. If the lot runs out, write the number on the sheet.
4. Hand out the rest, which is the open text. Nobody else gets another copy of the lessons.

Two readers go through the open text in order and apart, with the charts. Each sentence of the body or a reply that bears on the concept gets a card, with or without the word, and is read with its neighbours. Questions and editor's notes are read for context and get no card. The keeper joins the two sets and keeps a card that only one reader made. A reader who finds a wrong voice reports it.


### Step 3. Split

If the same word has several meanings, assign each card one sense, recording any disagreements. Each sense gets its own name. The referee picks the one to define now, and another sense gets its own run and its own seal.

### Step 4. List

The readers fix the cases before any candidate is written, or else they would be picked to suit it. Each case is a price path with its answer and its source. If the author gives no prices, a path of the same shape is drawn and marked as ours.

1. **Lesson cases.** Copy the answer given, including both alternatives if both are allowed.
2. **Border cases.** Paths built by hand where prices tie, a piece touches an edge, or the data begin or end. If no sentence gives the answer, the referee decides it, and it is marked as our choice.
3. **Clear cases.** Paths on which nobody disagrees, both in and out.

The list also names the claims that are to be tested later and must not be decided by wording. That every movement ends is such a claim [3, L17:29].

### What the Referee Can Do

Some sentences contradict each other, and some cases have no answer in the lessons. The referee can do four things at any step, each in writing in `decisions.md`:

1. Overrule a sentence of the author. A definition in the body outweighs a worked example, an example outweighs a reply, a reply outweighs a remark in passing, and a later correction outweighs what it corrects. This order is a guide and does not decide alone.
2. Give a case its answer, and add a case the list did not foresee.
3. Put a claim on the list of claims to be tested, or take one off.
4. Narrow or widen the frame. After widening, the sentences that were outside are read again from step 2.

## 002 — From Candidates to a Definition

### Step 5. Propose

Two proposers work apart from the same cards and the same list. Each writes the idea in one sentence, the rule as numbered clauses, the test as steps on the bars that exist, and the ground as a list of earlier terms. Beside each clause stand the cards it comes from. A clause without a card is our own choice and is marked as one.

### Step 6. Cut

The minimalist takes every candidate through section 003, and again after each repair. If one is rejected, the other goes on alone. If both are, new proposers begin at step 5.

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
- A sentence that says where a later term stands is not outside if that is where ours begins or ends.
- If the parts of a sentence differ, conflicts goes before silent, and both go before the rest. A sentence about two levels is judged by the part about ours, and is outside if it does not say when ours begins, ends or stops being one. A daily chart is read at the level of the rule, since a level is not a period of time.
- A sentence that names other pieces than ours is judged with our pieces in their place. If it says that our pieces are the wrong ones, it conflicts.
- A second reading that the author only allows is not made false by a rule that picks another. A sentence that holds only under another method of dividing the chart conflicts, and the referee decides which method is ours.

Where ground alone decides a verdict, flag it as inherited. Report such conflicts separately.

A difference between two verdicts that both lead to nothing is only counted. If one of the two is conflicts, silent or swallowed, each reviewer sees the other's reason and judges again. A reviewer also reports a claim about what usually happens that the rule makes true and the list lacks. If the two still differ, the referee says whether the sentence can be read in two ways or the rule can. In the second case the rule is repaired.

### Step 7. Try on Data

For each candidate the data reviewers write two programs without seeing each other's code, one from the rule and one from the test. They run on the case list, on the same ten thousand random paths of the pieces the ground needs, with prices on a coarse grid so that ties occur, and on the real chart of memo 022 under its four settings [4].

1. Wherever the test says yes or no, the rule says the same on that path and on every longer one. A difference is traced first, and an error in a program is corrected without a new round.
2. Every case comes out as listed.
3. Every input gets an answer. For each kind of "not yet" there is a longer path that turns it into yes and one that turns it into no, found by chance or built by hand.
4. The bars are added one at a time, and a yes or a no is never taken back.
5. For each clause, the inputs on which it alone decides are counted. A clause that never decides needs a built case, since real bars can miss a border.
6. A simpler clause marked in section 003 is run against the old one. If nothing changes it is taken, which counts as a repair.

A segment can still be redrawn when a new bar arrives, and the center built on it then changes through no fault of its own rule. In checks 1 and 4 such a change is noted on the sheet as inherited.

Data cannot show that a definition is faithful, and a definition that makes money is not better for it.

### When the Trial Is Passed

1. **What a round reads.** The first round reads all of the open text. Later rounds read the cards, the disputed sentences and five hundred fresh others. If such a round is clean, the rest is read as part of the same round. The data checks run every time.
2. **What passes.** A candidate passes once a round has read all of the text with no conflict or silence open, nothing swallowed, every case as listed and no fault in the data. A conflict is closed once the referee has decided it. A silence is closed only once the rule gives an answer or the frame leaves the case out.
3. **Which one wins.** If one passes, it goes to step 8 and the other is kept as a record. If both pass, the referee takes the one on which more later terms can rest, as memo 040 asks [1]. Between equals it is the one with fewer clauses, then the one with fewer ground terms.
4. **Repair.** If neither passes, each proposer repairs their own candidate as little as possible, names the cards and cases this settles, and returns it to step 6. A clause that fills a silence is allowed. A clause that only removes a conflict with a single reply is not, and that reply goes to the referee.
5. **A new idea.** If a rule grows in two rounds in a row by clauses that settle neither a tie, nor a border, nor a choice, the referee can drop the idea. A new proposer then begins at step 5, and the count of rounds goes on.
6. **When to stop.** If nothing has passed after five rounds, the run stops as not ready.

### Step 8. Seal

Before the seal is opened, one person new to the run reads the rule once, says it back without looking, and judges five cases the readers have written for this. A forgotten clause is put to question 5 of section 003 once more. A sentence of the rule that led to a wrong judgement is repaired. If the rule changes in either way, it goes back to step 6 with the seal still closed.

Two new reviewers, checked like the first two with ten altered sentences among the replies, then give verdicts on the sealed replies, and the referee can decide as in step 7. If nothing is left open, the referee signs. If a repair is needed, the sealed replies join the open text and the rule goes back to step 6 for the rounds that are left. It can still be signed after a clean full round and another new reader, and the sheet then says that the seal was spent.

## 003 — The Minimalist Test

The minimalist asks six questions in this order:

1. **Is the term needed.** Take it away and look for a later term or claim that can no longer be stated. If there is none, drop the term, and the run stops.
2. **Is it one concept.** If the idea joins two purposes with "or", the run goes back to step 3.
3. **Does it rest on something.** Trace every term the rule uses through `ground.md` down to the primitives. If the way leads back to this term at the same level or a higher one, reject the candidate. A way back at a lower level is sound as long as it ends at a stated base. If a term has no definition at all, the candidate waits until that term has had its own run, and the other goes on alone. If no candidate is left that can go on, the run pauses.
4. **Does it say only what the thing is.** Move out what usually happens to it, how a program finds it, and what to do about it. A choice among several legal answers stays, since it changes what the term refers to.
5. **Does each clause work.** Remove it and look for a case that changes. If none can be found or built, show that the other clauses imply it and drop it. If that can't be shown either, keep it, and the sheet says that the definition is not ready to use.
6. **Is there a simpler clause, or one ground term less.** If no case on the list tells the two apart, mark the simpler one for the data reviewers.

