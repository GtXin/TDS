# How to Define a Concept in Chan Theory

## 000 — Scope

**[Claude Code](../../mas/tasks/20261223-memo041-define-concept.md)** wrote the procedure. Subagents tested reviewer agreement and checked logic and usability.

A fixed procedure would allow a concept of Chan theory 缠论 to be defined once and then checked by anyone who doubts it. Memo 040 says what a good definition is, which is grounded, sharp, conservative, faithful and testable [1]. We propose eight steps to get one. They read every sentence of the lessons, try rival definitions against those sentences and against price data, and cut every part that does no work. The result is one signed page. This is a proposal. The text has passed review, but only small parts of the procedure have been tried.

A full run takes at least fifteen people or agents. Sid and KWX are the referee, who writes the frame, settles open cases and conflicts, and signs. It needs at least four full readings of the lessons at about 1.01 million characters each, six as soon as one repair is made, and up to 110,000 verdicts in the first round. Three decisions are needed before it starts:

1. **The first concept.** We suggest completed 完成.
2. **A trial on ten lessons before the full run.** We suggest yes. It takes twelve more people or agents, who can't join the full run.
3. **Who signs if Sid and KWX disagree.** This is theirs alone.

### Why Reading Everything Is Needed

Our copy has 108 lesson files and 27,608 sentences. The word completed stands in 252 sentences that also name a structure, such as a movement or a center. Another 312 speak of a structure ending in other words. Not all of them matter, but a search for the word alone would pass over more than half of these sentences.

Finding a sentence is also not the same as using it. Memo 038 reported that the lessons have no rule for a center 中枢 at a single price [2]. Lesson 54 has one, that any overlap counts [3, L54:169]. Here L54:169 means lesson 54, line 169 of our copy.

### The Procedure at a Glance

![Eight steps in a row, with the ways back drawn as red arrows](memoWX_041_howToDefineAConcept/f1-procedure.png)

**Figure 1.** The eight steps and the main ways back. Each pass that enters step 6 counts as a round, and the run has five.

| Step | Who | What is done | File | Finished once |
|---|---|---|---|---|
| 1. Frame | referee | say what the concept is for, what is judged and what it may rest on | `frame.md`, `ground.md` | the purpose fits in one sentence |
| 2. Read | keeper, two readers | seal some replies, read the rest, make cards | `sentences.csv`, `cards.csv` | both readers have covered the open text |
| 3. Split | readers | separate the senses of the word | `senses.md` | each card has one sense |
| 4. List | readers, referee | fix the cases and the claims to be tested | `cases.csv` | every card that defines or gives an example has a case |
| 5. Propose | two proposers | write rival candidates | `candidates/` | each has idea, rule, test and ground |
| 6. Cut | minimalist | trace the ground, remove what does no work | `candidates/` | the questions of section 003 are answered |
| 7. Try | two text reviewers, two data reviewers, keeper | hold each candidate against every sentence and against data | `trials/` | a full round leaves nothing open |
| 8. Seal | a new reader, two new reviewers, keeper, referee | judge the sealed replies, sign | `sheet.md` | the referee signs |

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

```text
card      L45:24-2                    lesson, line, sentence
voice     body                        body or reply
role      claim                       definition, example, claim or advice
sense     formed                      filled in at step 3
text      该中枢一完成就结束            copied, never retyped
says      the weakest movement ends as soon as its center is completed
```

### Step 3. Split

One word can carry two concepts, and no single definition can then be faithful. The readers sort the cards together by what the sentences say, and the referee settles a card they can't agree on. Lesson 45 says that the weakest movement ends as soon as its center is completed [3, L45:24]. The center has formed and could still go on. Lesson 17 speaks of a movement that is not completed and has one center so far [3, L17:671]. There completed has to mean that the movement has ended.

![A path on which a center has formed early, and the movement is known to have ended later](memoWX_041_howToDefineAConcept/f2-two-senses.png)

**Figure 2.** Two senses of completed on one path. The later mark follows lesson 42 and uses the third-kind point 第三类买卖点, where price has left the center and the next move back does not reach it.

Each sense gets its own name. The referee picks the one to define now, and another sense gets its own run and its own seal.

### Step 4. List

The readers fix the cases before any candidate is written, or else they would be picked to suit it. Each case is a price path with its answer and its source. If the author gives no prices, a path of the same shape is drawn and marked as ours.

1. **Lesson cases.** The author gives the answer himself, such as that one shared price makes a center [3, L54:169]. If he allows two answers, the case lists both.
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
- A sentence that says where a later term stands is not outside if that is where ours begins or ends. The third-kind point stands where a center ends. Advice on what to do there is outside.
- If the parts of a sentence differ, conflicts goes before silent, and both go before the rest. A sentence about two levels is judged by the part about ours, and is outside if it does not say when ours begins, ends or stops being one. A daily chart is read at the level of the rule, since a level is not a period of time.
- A sentence that names other pieces than ours is judged with our pieces in their place. If it says that our pieces are the wrong ones, it conflicts.
- A second reading that the author only allows is not made false by a rule that picks another. A sentence that holds only under another method of dividing the chart conflicts, and the referee decides which method is ours.

The rule is read with its ground. If a definition in `ground.md` decides the sentence whatever our rule says, the verdict is marked inherited. It is not open for this rule, but the referee gets a list of these, and the term is not ready to use while a conflict stands among them.

The center of memo 022 shows how this works. The frame is the center at one level. The rule is that three consecutive completed segments overlap, one shared price included, taking the earliest three. The center ends once a segment leaves and the next one does not come back, where touching the edge counts as coming back [4].

| Sentence | Verdict |
|---|---|
| any overlap counts, even one price [3, L54:169] | follows. Without the words "one shared price included" it would be silent |
| a return that touches the edge still makes a third-kind point [3, L20:74] | conflicts, since the rule counts touching as coming back. The referee decides |
| after nine pieces a center has become a larger one [3, L33:16] | conflicts in the part about ours, since the rule lets it go on without limit |
| on this chart that is only the center going on [3, L19:819] | fits, since the prices are missing |
| every movement can be cut into three types [3, L18:34] | outside, since it is not on the list and says nothing about centers |

A difference between two verdicts that both lead to nothing is only counted. If one of the two is conflicts, silent or swallowed, each reviewer sees the other's reason and judges again. A reviewer also reports a claim about what usually happens that the rule makes true and the list lacks. If the two still differ, the referee says whether the sentence can be read in two ways or the rule can. In the second case the rule is repaired.

### Checking the Reviewers

A tired reviewer writes the same verdict on every line. The keeper hands out the text in parts of a thousand sentences, and each part holds ten altered ones whose verdict is plain for each candidate. Some conflict, some follow and some are outside. The keeper takes them out before the verdicts are counted. If a reviewer gets more than one of the ten wrong, a new reviewer reads that part again. If the new one fails on the same sentences, the referee says whether the key or the rule is at fault.

Silent and swallowed can't be planted, since a good rule produces neither. Before the first part and again halfway, each reviewer gets a page from the keeper with ten sentences, the list of claims, and a spoiled copy of the rule with one clause missing and one claim written in. A reviewer who misses either fault is replaced, and a new one reads the parts since the last page that was passed. If two in a row miss the same fault, the referee looks at the page.

### Step 7. Try on Data

For each candidate the data reviewers write two programs without seeing each other's code, one from the rule and one from the test. They run on the case list, on the same ten thousand random paths of the pieces the ground needs, with prices on a coarse grid so that ties occur, and on the real chart of memo 022 under its four settings [4].

1. Wherever the test says yes or no, the rule says the same on that path and on every longer one. A difference is traced first, and an error in a program is corrected without a new round.
2. Every case comes out as listed.
3. Every input gets an answer. For each kind of "not yet" there is a longer path that turns it into yes and one that turns it into no, found by chance or built by hand.
4. The bars are added one at a time, and a yes or a no is never taken back.
5. For each clause, the inputs on which it alone decides are counted. A clause that never decides needs a built case, since real bars can miss a border. The real chart contains no center at a single price.
6. A simpler clause marked in section 003 is run against the old one. If nothing changes it is taken, which counts as a repair.

A segment can still be redrawn when a new bar arrives, and the center built on it then changes through no fault of its own rule. In checks 1 and 4 such a change is noted on the sheet as inherited.

Data cannot show that a definition is faithful, and a definition that makes money is not better for it.

### When the Trial Is Passed

1. **What a round reads.** The first round reads all of the open text. Later rounds read the cards, the disputed sentences and five hundred fresh others. If such a round is clean, the rest is read as part of the same round. The data checks run every time.
2. **What passes.** A candidate passes once a round has read all of the text with no conflict or silence open, nothing swallowed, every case as listed and no fault in the data. A conflict is closed once the referee has decided it. A silence is closed only once the rule gives an answer or the frame leaves the case out.
3. **Which one wins.** If one passes, it goes to step 8 and the other is kept as a record. If both pass, the referee takes the one on which more later terms can rest, as memo 040 asks [1]. Between equals it is the one with fewer clauses, then the one with fewer ground terms.
4. **Repair.** If neither passes, each proposer repairs their own candidate as little as possible, names the cards and cases this settles, and returns it to step 6. A clause that fills a silence is allowed. A clause that only removes a conflict with a single reply is not, and that reply goes to the referee.
5. **A new idea.** If a rule grows in two rounds in a row by clauses that settle neither a tie, nor a border, nor a choice such as taking the earliest three, the referee can drop the idea. A new proposer then begins at step 5, and the count of rounds goes on.
6. **When to stop.** If nothing has passed after five rounds, the run stops as not ready.

### Step 8. Seal

Before the seal is opened, one person new to the run reads the rule once, says it back without looking, and judges five cases the readers have written for this. A forgotten clause is put to question 5 of section 003 once more. A sentence of the rule that led to a wrong judgement is repaired. If the rule changes in either way, it goes back to step 6 with the seal still closed.

Two new reviewers, checked like the first two with ten altered sentences among the replies, then give verdicts on the sealed replies, and the referee can decide as in step 7. If nothing is left open, the referee signs. If a repair is needed, the sealed replies join the open text and the rule goes back to step 6 for the rounds that are left. It can still be signed after a clean full round and another new reader, and the sheet then says that the seal was spent.

## 003 — The Minimalist Test

The minimalist asks six questions in this order:

1. **Is the term needed.** Take it away and look for a later term or claim that can no longer be stated. If there is none, drop the term, and the run stops.
2. **Is it one concept.** If the idea joins two purposes with "or", the run goes back to step 3.
3. **Does it rest on something.** Trace every term the rule uses through `ground.md` down to the primitives. If the way leads back to this term at the same level or a higher one, reject the candidate. A way back at a lower level is sound as long as it ends at a stated base. If a term has no definition at all, the candidate waits until that term has had its own run, and the other goes on alone. If no candidate is left that can go on, the run pauses.
4. **Does it say only what the thing is.** Move out what usually happens to it, how a program finds it, and what to do about it. A choice among several legal answers stays, such as taking the earliest three, since it changes what the term refers to.
5. **Does each clause work.** Remove it and look for a case that changes. If none can be found or built, show that the other clauses imply it and drop it. If that can't be shown either, keep it, and the sheet says that the definition is not ready to use.
6. **Is there a simpler clause, or one ground term less.** If no case on the list tells the two apart, mark the simpler one for the data reviewers.

The center shows question 5 at work. Without the clause "one shared price included", the path 10, 18, 4, 10 has no answer, since its three moves share only the price 10. The clause stays.

## 004 — Keeping the Work Apart

### Who Must Not Do What

- A person holds one role in a run. A person called new has seen nothing of it, and is new each time. For an agent, new means an empty memory.
- Nobody but the keeper sees the sealed replies or the key to the altered sentences before step 8.
- Two people in one role do not see each other's work until both are done.
- Proposers do not touch the case list and give no verdicts. Readers and reviewers write no clause. The minimalist can cut a clause or mark a simpler one.

The keeper gives each person sections 001 to 003, the five conditions of memo 040, their row of the table, these bans and the files of their step. From step 5 on they also get `ground.md`, and the data reviewers get the chart of memo 022 with its settings. Nothing else can be opened where they work. Every example here that concerns the concept of the run is taken out first, along with section 005 and our earlier memos on it, since these hold answers. The text reviewers do not get the part on checking the reviewers.

Everything is kept in `artifacts/mas/define-<concept>/`, so that someone else can pick up a stopped run. The sealed replies and the key stay with the keeper, outside this folder.

### The Definition Sheet

The keeper fills in the sheet from the files, and it fits on one page. A memo is written only once the sheet is signed.

```text
Term         name, the word in the lessons, its kind
Idea         one sentence, what could not be said without it
Domain       what is judged, from the frame
Rule         numbered clauses, each with its cards, or marked as our choice
Test         steps on the bars that exist, with yes, no or not yet
Ground       earlier terms, whether each is ready, faults inherited from them
Cases        one that is in, one that is out, and one for each clause
             whose answer changes without it
Decisions    sentences overruled, claims taken off, changes of the frame
Conditions   grounded from question 3, sharp from silent verdicts and data
             check 3, conservative from swallowed verdicts and question 4,
             faithful from conflicts, the case list and the seal,
             testable from data checks 1, 3 and 4
Trials       rounds, sentences read, how many outside, how often two reviewers
             differed, seal kept or spent, verdicts on the sealed replies
Status       good or not, and ready to use or not, with the reason
```

## 005 — The First Run

### What Has Been Tried

Agents tried the verdicts of step 7 on December 23, 2026 [5]. Two of them judged the same 40 sentences on the center, drawn by lot, without seeing each other's work. The rules for general and doubtful sentences were then written, and two new agents judged 40 other sentences.

| | First trial | Second trial, with the new rules |
|---|---|---|
| Sentences by the author | 30 | 32 |
| Same verdict | 26 | 30 |
| Need something done, found by both | 3 | 1 |
| Need something done, found by one only | 2 | 1 |

Most of the agreement is on sentences where nothing has to be done. Of the seven where something might, both agents found four. One of the others is the conflict over touching the edge [3, L20:74], which a lone reviewer could have missed. No sentence was silent or swallowed, so these two verdicts are untried, and small wording fixes came after the second trial.

Another agent took the answer of memo 023 to completed through the questions of section 003 and the verdicts, on ten lines [5]. It came out with conflicts on three lines that tie the end of a movement to divergence 背驰 or the third-kind point [3, L33:58, L38:152, L42:106], and probable ones on two more. The rest of the procedure has not been run.

### Start with Completed

We suggest completed as the first concept, said of a movement and in the sense of ended. Memo 040 finds that no center above the first level is ready to use until it is settled [1]. Two rival answers are already on the table. In memo 023 a movement has ended once the first center of the next one has closed, but its grouping lets two falls follow each other [6], which lesson 19 calls one movement [3, L19:515]. That is a fault of the ground and would keep the term from being ready. In lesson 42 a trend ends by divergence and a consolidation 盘整 by its third-kind point [3, L42:106], but memo 024 defines divergence from movements [7], which can make a circle at one level.

### The Trial on Ten Lessons

The trial runs all eight steps once, and nothing from it is signed. The ten include lessons 17, 42 and 45 and one sealed lesson to rehearse step 8 without the rule of twenty replies, and the referee picks the rest. The trial has done its work if every step has left its file and the referee can say what to change. Its lessons are left out of the later lot, and its people, except the keeper and the referee, out of the full run.

### What It Cannot Do

Two agents built on the same model can share a mistake, and an agent may have met the lessons before, which no seal can undo. Sid and KWX are the referee and have also written memos with rival answers. Some of our lesson files lack text or shorten it, so every sentence means every sentence we have [8]. The numbers in this memo are first guesses.

## References

1. memoWX_040_definitionAboutDefinition. [memoWX_040_definitionAboutDefinition.md](memoWX_040_definitionAboutDefinition.md)
2. memoWX_038_zhongshuGapAnalysis, item G5. [memoWX_038_zhongshuGapAnalysis.md](memoWX_038_zhongshuGapAnalysis.md)
3. 缠中说禅. 《教你炒股票》, lessons 1–108, local copy with editor's notes. [references/chan_theory/](../../references/chan_theory/)
4. memoWX_022_Chan_zhongshu, sections 001 and 002.d. [memoWX_022_Chan_zhongshu.md](memoWX_022_Chan_zhongshu.md)
5. Trials of step 7, samples, instructions, verdicts and results. [artifacts/mas/memo041-define-concept/trial/](../../artifacts/mas/memo041-define-concept/trial/)
6. memoWX_023_Chan_zoushi. [memoWX_023_Chan_zoushi.md](memoWX_023_Chan_zoushi.md)
7. memoWX_024_Chan_beichi. [memoWX_024_Chan_beichi.md](memoWX_024_Chan_beichi.md)
8. memoWX_036_ChanTheoryOverview, section 000. [memoWX_036_ChanTheoryOverview.md](memoWX_036_ChanTheoryOverview.md)
