# How to Define a Concept in Chan Theory

## 000 — Scope

A fixed procedure would allow a concept of Chan theory 缠论 to be defined once and then checked by anyone who doubts it. Memo 040 says what a good definition is, which is grounded, sharp, conservative, faithful and testable [1]. It does not say who reads what, in which order, and when to stop. We propose eight steps that read every sentence of the lessons, try the definition against each of them and against price data, and cut every part of the rule that does no work. This is a proposal and has not been run. Status: not ready. Of the last three reviewers one still had an open point, how a tired reviewer is caught in step 7. It has been rewritten since and not reviewed again.

Three decisions are needed from Sid and KWX before a run. We suggest completed 完成 as the first concept, and a small trial on ten lessons before the full run, for the reasons in section 005. The third is theirs alone, which is who signs if the two disagree.

### Why Reading Everything Is Needed

Our copy has 108 lesson files, about 1.01 million characters and 27,608 sentences, cut at each full stop, question mark, exclamation mark and semicolon, without scraps under four characters. Take the word completed. It stands in 252 sentences that also name a movement, a center or another structure. Another 312 sentences name a structure and speak of ending in other words, without 完成. Not all of them matter, but a search for the word alone would pass over more than half of the candidates.

Finding a sentence is also not the same as using it. Memo 038 checked the center 中枢 with two reviewers and reported that the lessons have no rule for a center at a single price [2]. Lesson 54 has one, in a reply to a reader, that any overlap counts [3, L54:169]. Here L54:169 means lesson 54, line 169 of our copy. Nobody had the task of holding each line against the definition.

### The Procedure at a Glance

![Eight steps in a row, with the ways back drawn as red arrows](memoWX_041_howToDefineAConcept/f1-procedure.png)

**Figure 1.** The eight steps and the ways back. Each pass that enters step 6 counts as a round.

| Step | Who | What is done | File | Finished once |
|---|---|---|---|---|
| 1. Frame | referee | say what the concept is for and what is judged | `frame.md` | the purpose fits in one sentence |
| 2. Read | keeper, two readers | seal some replies, read all the rest, make cards | `sentences.csv`, `cards.csv` | both readers have covered the open text |
| 3. Split | readers | separate the senses of the word | `senses.md` | each card has one sense |
| 4. List | readers, referee | fix the cases and the claims to be tested | `cases.csv` | every case has an answer |
| 5. Propose | two proposers | write rival candidates | `candidates/` | each has idea, rule, test and ground |
| 6. Cut | minimalist | trace the ground, remove what does no work | `candidates/` | the questions of section 003 are answered |
| 7. Try | two text reviewers, two data reviewers, keeper | hold it against every sentence and against data | `trials/` | a full round leaves nothing open |
| 8. Seal | a new reader, two new reviewers, referee | judge the sealed replies, sign | `sheet.md` | the referee signs |

The referee is Sid and KWX. The keeper holds the sealed replies and does the counting. The other roles can be people or agents.

## 001 — Before the Definition

### Step 1. Frame

The first page is written before any reading, so that the lessons are read with a question in mind. It says what could not be said without the concept, which kind of thing it is, and what exactly is judged. The kinds are those of memo 040, such as an object, an event or a measure [1]. If the concept turns out to be a claim, there is nothing to define and the run stops.

What is judged has to allow a yes and a no. The question whether a movement is completed never gets a no, since a later bar can always complete it. The question whether a movement ended at this point gets both. Only the referee can change the frame later, or else a rule in trouble could be saved by judging less.

### Step 2. Read

The author's replies are the best test we have, since they show him using his own words on questions he did not choose. A definition written by someone who has read all of them can't be tested on them. To keep a fair test, a part of the replies is sealed before anyone reads.

The keeper prepares the text. Each sentence gets a number and a voice, which is body, reply, question or editor, and a sentence with two voices is cut in two. The keeper then draws fifteen lessons by lot. Lessons without replies, and lessons whose replies are quoted in any of our memos, are not in the lot. The replies of the drawn lessons are taken out, along with every copy of them in other lessons. If fewer than twenty of them bear on the concept, more lessons are drawn, and if the lot runs out, the number reached is written on the sheet. What remains is the open text, and it is the only copy of the lessons that anyone else gets.

Two readers go through the open text in order, each without seeing the other's work, and look at the charts as they come. A sentence that bears on the concept gets a card, whether or not it contains the word. Its neighbours are read with it, since the answer often stands beside the word and not in it.

```text
card      L45:24-2                    lesson, line, sentence
voice     body                        body or reply
role      claim                       definition, example, claim or advice
sense     formed                      filled in at step 3
text      该中枢一完成就结束            copied, never retyped
says      the movement may end as soon as its center is completed
```

The body and the replies are the author's and count as evidence. A question or an editor's note is read to understand the sentence beside it and gets no card. The keeper joins the two sets. A card that only one reader made is kept.

### Step 3. Split

One word can carry two concepts, and no single definition can then be faithful. The readers sort the cards together by what the sentences say, and the referee settles a card they can't agree on. Completed shows why this comes first. Lesson 45 says that the weakest movement ends as soon as its center is completed [3, L45:24]. Here completed means that the center has formed, and the same center could still go on. Lesson 17 speaks of a movement that is not completed and has one center so far [3, L17:671]. The center has formed, so completed here has to mean that the movement has ended.

![A path on which a center has formed early, and the movement is known to have ended later](memoWX_041_howToDefineAConcept/f2-two-senses.png)

**Figure 2.** Two senses of completed on one path, and there may be more. The later mark uses the third-kind point 第三类买卖点, where price has left the center and the next move back does not reach it. This is one reading of ended among several.

Each sense gets its own name and goes through the remaining steps alone. A sense that no later term needs is dropped.

### Step 4. List

The cases are fixed before any candidate is written, or else they would be picked to suit it. The readers build the list and the proposers do not touch it. Each case is a price path with its answer and its source, and there are three sources.

1. **Lesson cases.** Charts and replies in which the author gives the answer himself, such as the center at a single price in lesson 54 [3, L54:41].
2. **Border cases.** Paths built by hand where prices tie, a piece touches an edge, or the data begin or end. If no sentence gives the answer, the referee decides it, and it is marked as our choice.
3. **Clear cases.** Paths on which nobody disagrees, both in and out.

The list also names the claims that are to be tested later and must not be decided by wording. That every movement ends is such a claim [3, L17:29].

### What the Referee Can Do

Some sentences contradict each other, and some cases have no answer in the lessons. The run would stop at each of them without someone who decides. The referee can do four things at any step, each in writing in `decisions.md`:

1. Overrule a sentence of the author. A definition in the body outweighs a worked example, an example outweighs a reply, a reply outweighs a remark in passing, and a later correction outweighs what it corrects. This order is a guide and does not decide alone.
2. Give a case its answer, marked as our choice, and add a case the list did not foresee.
3. Take a claim off the list of claims to be tested.
4. Narrow or widen the frame. After widening, the sentences that were outside are read again from step 2.

A conflict that the referee has decided is no longer open. A silence is closed only once the rule gives an answer or the frame leaves the case out.

## 002 — From Candidates to a Definition

### Step 5. Propose

A single proposer defends the first idea that comes to mind, so two proposers work apart from the same cards and the same list. Each writes the idea in one sentence, the rule as numbered clauses, the test as steps on the bars that exist, and the ground as a list of earlier terms. Beside each clause stand the cards it comes from. A clause without a card is our own choice and is marked as one.

### Step 6. Cut

Every candidate goes through section 003 before it is tried, and again after each repair. A long rule can be made to fit anything, so a trial says little about a rule that has not been cut. If one candidate is rejected here, the other goes on alone. If both are, new proposers begin at step 5.

### Step 7. Try on Text

Two reviewers hold both candidates against the open text in one reading. Only the body and the replies get a verdict, read with their neighbours. If a sentence does not contain the word, the reviewer first writes out what it says about the concept. The verdicts are tried from the top, and the first that applies is given.

| Verdict | It applies if the sentence | What follows |
|---|---|---|
| outside | says nothing about what the frame judges, or only gives advice | nothing |
| conflicts | is made false by the rule | repair, or the referee decides |
| silent | says whether something falls under the term, or where it begins or ends, and the rule can't even with the prices in hand | repair, or the referee decides |
| swallowed | is on the list of claims to be tested, and is made true by the rule | repair |
| follows | is made true by the rule | nothing, it speaks for the rule |
| fits | can still be true or false | nothing |

The rule is always read together with its ground. If the ground alone makes the sentence false or true, the fault lies below. It is noted on the sheet as inherited, does not count as open, and the candidate is not repaired for it. If only the prices of a chart are missing, the verdict is fits.

Outside is measured by the frame and not by the rule, or else a narrow rule would escape every hard sentence. A sentence about a 30-minute or a daily chart is read at the level of the rule, since a level is not a period of time. A sentence about two levels is judged by the part that concerns ours.

The center of memo 022 shows how the verdicts work. Its frame is the center at one level. Its rule is that three consecutive completed segments overlap, one shared price included, taking the earliest three. The center ends once a segment leaves and the next one does not come back, where touching the edge counts as coming back [4].

| Sentence | Verdict |
|---|---|
| a center is broken if and only if a piece leaves and the next one does not return [3, L18:64] | follows. The author calls it a theorem, and a faithful rule makes it true |
| any overlap counts, even one price [3, L54:169] | follows. Without the words "one shared price included" it would be silent |
| in a rise the center is formed down, up, down [3, L25:244] | conflicts, since the rule takes the earliest three in any direction |
| after nine pieces a center has become a larger one [3, L33:16] | conflicts in the part about ours, since the rule lets it go on without limit |
| the decomposition theorem, that every movement can be cut into three types [3, L18:34] | outside |

If the two reviewers differ, each sees the other's reason and judges again. If they still differ, either the sentence can be read in two ways, and the referee decides how it is read, or the rule can, and the rule is repaired. The second is the one fault that a lone reviewer never sees.

A tired reviewer writes the same verdict on every line. To catch this, the keeper adds altered sentences to the text, one for each hundred, whose verdict is plain, and writes the key for each candidate. They conflict, follow or are outside, in equal parts. If a reviewer gets more than one in ten wrong, a new reviewer reads that part again. If the new one fails on the same sentences, the key is wrong and is corrected. The altered sentences are taken out before anything is counted.

Silent and swallowed can't be tested in this way, since a good rule leaves nothing silent and swallows nothing. Each reviewer first gets a separate page with ten sentences and a spoiled copy of the rule, from which one clause is missing and into which one claim has been written. A reviewer who does not find both faults is replaced before the reading begins.

### Step 7. Try on Data

The data reviewers write two programs without seeing each other's code, one from the rule and one from the test. They run on the case list, on ten thousand random paths of the pieces the ground needs, with prices on a coarse grid so that ties occur, and on the real chart of memo 022 under its four settings [4].

1. Wherever the test says yes or no, the rule says the same on that path and on every longer one, as long as the terms below stay the same. A difference is traced first, and an error in a program is corrected without a new round.
2. Every case comes out as listed.
3. Every input gets an answer, and each "not yet" can turn into yes on some longer path and into no on another.
4. The bars are added one at a time. A yes or a no that is taken back while the terms below stay the same is a fault. If the terms below have changed, it is noted on the sheet as inherited.
5. For each clause, the inputs on which it alone decides are counted. A clause that never decides goes back to question 5 of section 003.
6. If the minimalist has marked a simpler clause, the old rule and the new one are run against each other. If nothing changes, the simpler one is taken, and this counts as a repair, since the reviewers have judged the old wording.

Data cannot show that a definition is faithful, and a definition that makes money is not better for it. Real bars can also miss a border altogether. The real chart contains no center at a single price under any setting [4], so on it alone that clause would look useless.

### When the Trial Is Passed

A candidate passes once a full round leaves no conflict or silence open, nothing swallowed, every case as listed and no fault in the data. If one candidate passes, it goes on to step 8 and the other is kept as a record. If both pass, we take the one on which more later terms can rest, as memo 040 asks [1]. Between equals we take the one with fewer clauses, and then the one with fewer ground terms.

If neither passes, each proposer repairs their own candidate and it goes back to step 6. After five rounds the run stops as not ready. A repair changes the rule as little as possible and names the cards and cases it settles. A clause that gives an answer where the rule was silent can always be added. A clause that only removes a conflict with a single reply is not, and that reply goes to the referee.

If a rule grows in two rounds in a row by clauses that settle neither a tie, nor a border, nor a choice among legal answers, the referee can declare the idea wrong and not the wording. New proposers then begin again at step 5.

The first round reads all of the open text. Later rounds read the cards, the disputed sentences and a fresh sample of five hundred others. Once such a round is clean, a full reading follows and belongs to the same round.

### Step 8. Seal

Before the seal is opened, one person new to the run reads the rule once, says it back without looking, and judges five cases the readers have written for this. If a clause was forgotten, question 5 of section 003 is asked about it once more. If a case was judged wrongly and a sentence of the rule led there, that sentence is repaired. In both cases the seal stays closed.

Two reviewers new to the run then give verdicts on the sealed replies, and the referee can decide as in step 7. If nothing is left open, the referee signs, and by then every sentence we have has been read.

If a repair is needed, the sealed replies join the open text and the rule goes back to step 6, for as many rounds as are left. It can still be signed after a clean full round, but the sheet has to say that the seal was spent, since no fair test is left.

## 003 — The Minimalist Test

A definition can pass every trial and still carry parts that do nothing. The minimalist asks seven questions in this order:

1. **Is the term needed.** Take it away and look for a later term or claim that can no longer be stated. If there is none, drop the term, and the run stops.
2. **Is it one concept.** If the idea joins two purposes with "or", go back to step 3.
3. **Does it rest on something.** List every term the rule uses, check that each is in the ground, and trace it down to the primitives. A term without a definition is defined first. If the way leads back to this term at the same level or a higher one, reject the candidate. A way back at a lower level is sound as long as it ends at a stated base. If a ground term is not ready itself, write that on the sheet.
4. **Does it say only what the thing is.** Move out what usually happens to it, how a program finds it, and what to do about it. A choice among several legal answers stays, such as taking the earliest three, since it changes what the term refers to.
5. **Does each clause work.** Remove it and look for a case that changes. If none can be found or built, show that the other clauses imply it and drop it. If that can't be shown either, keep it and mark it on the sheet as not shown to be needed.
6. **Is there a simpler clause.** If no case on the list tells the two apart, mark the simpler one for the data reviewers, who run both in step 7.
7. **Is each ground term needed.** Try to state the rule with one earlier term less, and mark it as in question 6 if it works.

The center shows question 5 at work. Say only that three consecutive completed segments overlap. The path 10, 18, 4, 10 then has no answer, since its three moves share the single price 10 and the rule does not say if that is an overlap. The author has given an answer, so the clause "one shared price included" works and stays.

A shorter rule with an open conflict does not beat a longer one without. The shortest rule of all says nothing.

## 004 — Keeping the Work Apart

### Who Must Not Do What

A definition judged by its author passes. The work is split so that nobody judges their own part.

- Nobody but the keeper sees the sealed replies or the key to the altered sentences before step 8.
- Two people in one role do not see each other's work until both are done.
- Proposers do not touch the case list and give no verdicts.
- Readers and reviewers write no clause. The minimalist can cut one or mark a simpler one, and nothing else.
- A person holds one role in a run.
- A person called new has seen nothing of the run, and is new each time. For an agent, new means an empty memory.
- Everyone but the keeper and the referee gets sections 001 to 003 of this memo, the five conditions of memo 040 and the files of their step, and works where nothing else can be opened. Section 005 and our earlier memos on the concept are held back, since they hold answers. In a run on completed, the example and the figure of step 3 are held back as well.

### Files

Everything is kept in one folder for each concept, `artifacts/mas/define-<concept>/`, so that a run can be stopped and picked up by someone else. The sealed replies and the key stay with the keeper, outside this folder.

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
Overruled    sentences of the author the rule does not follow, and who decided
Grounded     question 3
Sharp        silent verdicts, reviewers who differ, data checks 1 and 3
Conservative swallowed verdicts, question 4
Faithful     the case list, conflicts, the seal
Testable     data checks 1, 3 and 4
Trials       rounds, sentences read, how many outside, seal kept or spent,
             sealed replies that conflicted and were overruled
Status       good or not, and ready to use or not, with the reason
```

## 005 — The First Run

### Start with Completed

We suggest completed as the first concept, said of a movement and in the sense of ended. Memo 040 finds that no center above the first level is ready to use until it is settled [1]. Three answers are already on the table, and they show what the run will face.

| Answer | The movement has ended once | Known trouble |
|---|---|---|
| A | it contains a center | lesson 17 has a movement with a center that is not completed [3, L17:671] |
| B | the first center of the next movement has closed, from memo 023 [5] | the grouping in memo 023 lets two falls follow each other, which lesson 19 calls one movement [3, L19:515] |
| C | a trend shows divergence 背驰, or a consolidation 盘整 its third-kind point [3, L42:106] | divergence is defined from movements in memo 024 [6], which can make a circle at one level |

### What It Costs

One full reading is about 1.01 million characters. A run needs at least four, two for the cards and two for the first round. As soon as one repair is made there is a second full round, which makes six. A second sense of the word needs its own verdicts.

A trial runs all eight steps once on ten lessons, and nothing from it is signed. It would show whether the cards and the verdicts are workable before the full price is paid. It would also show how often two reviewers differ, which nobody knows yet. The ten should include lessons 17 and 45, which carry the two senses, and one sealed lesson to rehearse step 8 without the rule of twenty replies. Lessons used in the trial are left out of the later lot.

### What It Cannot Do

Two agents built on the same model can share the same mistake, and an agent can have met the lessons before, so the seal keeps out what is in the files and not what an agent remembers. Sid and KWX sign as referee and have also written memos that hold rival answers, which can't be avoided with two people. Some of our lesson files lack the text or shorten it, so every sentence means every sentence we have [7]. The numbers in this memo, such as fifteen sealed lessons, one altered sentence in a hundred and five rounds, are first guesses to be set after the trial.

## References

1. memoWX_040_definitionAboutDefinition. [memoWX_040_definitionAboutDefinition.md](memoWX_040_definitionAboutDefinition.md)
2. memoWX_038_zhongshuGapAnalysis, item G5. [memoWX_038_zhongshuGapAnalysis.md](memoWX_038_zhongshuGapAnalysis.md)
3. 缠中说禅. 《教你炒股票》, lessons 1–108, local copy with editor's notes. [references/chan_theory/](../../references/chan_theory/)
4. memoWX_022_Chan_zhongshu, sections 001 and 002.d. [memoWX_022_Chan_zhongshu.md](memoWX_022_Chan_zhongshu.md)
5. memoWX_023_Chan_zoushi. [memoWX_023_Chan_zoushi.md](memoWX_023_Chan_zoushi.md)
6. memoWX_024_Chan_beichi. [memoWX_024_Chan_beichi.md](memoWX_024_Chan_beichi.md)
7. memoWX_036_ChanTheoryOverview, section 000. [memoWX_036_ChanTheoryOverview.md](memoWX_036_ChanTheoryOverview.md)
