# A Definition about the Definition

## 000 — Scope

A standard for definitions would allow every definition in this project to be judged without arguing from taste. TDS defines bars, strokes, segments, centers and movement types, and each was argued on its own terms, so two people who disagree have no agreed way to tell a wrong definition from an unfinished one. We propose a standard of five conditions that a definition either meets or fails, and a method for meeting them. This memo rewrites memo 039, which is left as it was. The standard is a proposal, not yet a decision.

### One Chart, Two Readings

A price goes from 10 up to 18, down to 4, and back up to 10. Each of the three moves is a completed segment 线段, and the three have exactly one price in common, 10. One reader says this is a center 中枢, the price range that three consecutive segments share. The other says a single price is not a range, and sees no center.

![The same three segments, read as a center at 10 and as no center](memoWX_040_definitionAboutDefinition/f01-two-readings.png)

**Figure 1.** One chart and two readings of it.

Looking harder at the chart won't settle this, since both readers see the same three lines. The definition in lesson 18 won't settle it either. It calls the center the part that overlaps and does not say whether one price is enough [1, L18:24], where L18:24 means lesson 18, line 24 of our copy. The answer comes thirty-six lessons later, in a reply to a reader who asked exactly this. Any overlap counts, even one price [1, L54:169], and lesson 54 uses such a center itself [1, L54:41]. Memo 022 has the same rule and writes it into the definition [2].

The rule existed, but it was not where a reader of the definition would find it. We need a way to find such missing sentences before the argument starts.

### Preview

```text
How can a definition be judged without arguing from taste
├─ 001  The definitions that already work
│       one shown in full, four properties, three holes
│       gives the next section: what to look for
├─ 002  What Chan theory defines, and where it breaks
│       classes, kinds of terms, their state, three words that cause trouble
│       gives the next section: the faults a standard must catch
├─ 003  What four fields ask of a definition
│       philosophy, mathematics, semantics, algorithms, and a check on the reader
│       gives the next section: one definition in three forms
├─ 004  What a good definition is
│       five conditions, what stays out, the standard applied to itself
│       gives the next section: conditions to run on a real term
└─ 005  How to get one
        the method, the center, the upgrade, the reader, what is left out,
        the checklist, the conclusion
```

The answer in short is that a good definition is grounded, sharp, conservative, faithful and testable. By this standard, the growth of a center into a larger one, the upgrade 升级, is not part of what a center is. The memo assumes a reader who knows price bars and has seen a Chan theory chart. A reader in a hurry can take Figure 1, section 004 and the checklist.

## 001 — The Ideal We Already Have

### One Definition in Full

The first terms of the theory are close to ideal, and the fractal 分型 is the closest. Bars are first merged 合并, so that no bar contains its neighbour and each step from one bar to the next goes clearly up or clearly down. Take three neighbouring merged bars. If the first step goes up and the second goes down, the three form a top fractal, and if the first goes down and the second goes up, a bottom fractal [3] [4].

![Three merged bars with the middle one highest, and three with the middle one lowest](memoWX_040_definitionAboutDefinition/f02-fractal.png)

**Figure 2.** A top fractal and a bottom fractal.

That is the whole definition. A person learns it in a minute, a program that follows the same words marks the same bars, and a dispute is settled by looking at three of them.

### Four Terms and Their Properties

| Term | What the rule looks at | What ends the search | What still had to be chosen |
|---|---|---|---|
| Merged bar 合并 [3] | two neighbouring bars and the direction before them | no neighbour contains another | the direction at the very start of a chart |
| Fractal 分型 [4] | three neighbouring merged bars | the third bar | nothing about the shape |
| Stroke 笔 [5] | a top fractal, a bottom fractal and the bars between them | six conditions hold | how far apart the two fractals must be, strong or weak |
| Segment 线段 [6] | at least three strokes, and the strokes after them | the next piece breaks this one | whether the end must pass the end of its first stroke, strong or weak |

Four properties make them work. The rule looks at a limited part of the chart, rests on terms from the rows above, and says when to stop. Each open choice is named, so two people who disagree can say which choice they disagree about.

The segment looks like an exception, since it ends when the next segment breaks it. It is not a circle. A piece that could be a segment is first recognized from strokes alone, and whether one such piece breaks another is also checked on their strokes [6].

### Three Holes

Even these terms are not finished. The first hole is the start of a chart. If the first two bars contain each other there is no direction before them, and memo 015 lists four ways to begin without choosing one [3].

The second hole is larger. The conditions decide whether a stroke is legal, but a chart can have several legal chains of strokes.

![Five turning points joined by four strokes, and the same chart with two of them skipped](memoWX_040_definitionAboutDefinition/f03-two-chains.png)

**Figure 3.** Two chains on one chart, drawn as a schematic.

To get one drawing, the program has to pick a chain. It takes the earliest start, then the latest end, then the most strokes [5]. Both chains in Figure 3 start and end together, so the third step picks the one with four strokes. The third hole is the same one for segments, where the program takes the most confirmed segments, then the latest end [6].

The lessons claim that both divisions are unique [1, L77:59, L77:99], but our memos do not claim that the chain we pick is the author's. The selection rules stand in the algorithm sections of memos 029 and 030 and not in the definitions. A selection rule changes what the words refer to, so it belongs in the definition.

## 002 — A Scan of Chan Theory

### A Theory of Classes

Chan theory 缠论 sorts price movements into classes. Its author holds that price cannot be predicted, but that the possible structures can be sorted with clear borders, and the trader lets the market choose among them [1, L45:28]. A class is nothing more than its border, so the theory stands or falls with its definitions.

The two main classes above the segment are the center and the movement type 走势类型. At the lowest level, three consecutive segments that overlap make a center. A completed movement that contains one center is a consolidation 盘整, and one that contains two or more centers, clearly separate and all in one direction, is a trend 趋势 [1, L17:53].

![A price path with one center, and a longer one with two rising centers](memoWX_040_definitionAboutDefinition/f04-movements.png)

**Figure 4.** One center, and two separate centers rising. A completed movement of the first kind is a consolidation, and of the second kind a trend.

One level up, the pieces are no longer segments but completed movements, and three of them that overlap make a larger center. A center is then built from movements and a movement is sorted by its centers. The author says himself that this would be a circular definition, and breaks the circle with the level 级别, where each level is built from the one below [1, L35:14]. The bottom level can be replaced by any other start as long as it divides the chart in one way only [1, L84:63, L84:65].

Two remarks in the lessons bear on every definition here. The author calls the level a classification that grows out of his rules [1, L84:71], and he also says that centers exist on their own, like things seen through a microscope [1, L63:21]. Both can be true. The rules are chosen, but once they are chosen, nobody gets to choose whether a given chart contains a center. He also says that having several readings 多义性 is not vagueness 含糊性, since a good decomposition gives one answer under its own rule [1, L38:20]. Section 004 takes this over as a condition.

### The Kinds

The lessons define things of different kinds, and they have to be sorted before they are judged. A principle is not a bad definition. It is no definition at all.

| Kind | What it does | In the lessons |
|---|---|---|
| Primitive | is taken as given | price, time, bar K线 |
| Object | says what counts as one of these | merged bar, fractal, stroke, segment, center, movement type |
| Index | says which step of the construction | level |
| Event | says how an object changes | extension 延伸, upgrade 升级 |
| Principle | claims something about all objects | every movement type must end 走势终完美 [1, L17:29] |
| Measure | assigns a size | strength 力度 |
| Judgement or point | compares or places, given all of the above | divergence 背驰, buy and sell points 买卖点 |

### The State of the Terms

The trouble is not spread evenly. The terms near the bars are nearly settled, and the terms from the movement type upward are not.

![Six groups of terms from the bars upward, with the state of each](memoWX_040_definitionAboutDefinition/f05-terms.png)

**Figure 5.** The state of the terms in TDS on December 23, 2026.

The center at one level is defined and implemented [2], and memo 038 lists where it differs from the lessons [7]. The movement type has a definition in memo 023, with several choices still to be confirmed, among them which segments count toward the highest and lowest price around a center, and when a movement is completed [8]. Divergence has a proposed definition with a provisional measure [9]. Buy and sell points are defined in KWX 013 [10], while the definition section of WX 025 is still empty [11]. Centers above the first level are not defined in TDS at all.

### Three Words

Three words account for most of the trouble.

The first word is completed 完成. Higher levels are built from completed pieces, so nothing above the first level can start without it. For a segment the lessons give rules for where it ends, with later additions [1, L67:30, L67:34]. For a movement type, lesson 18 says that completion is obvious on the lower chart [1, L18:24], and that the key is whether a new center appears [1, L18:44]. The second remark is a real criterion, but it does not say at which bar the old movement ended or when the new center counts. The first gives a reader who doesn't find it obvious nothing to check.

The second word is strength 力度. Divergence compares the strength of two moves, and lesson 24 offers MACD for this as a convenient method that is not absolutely exact [1, L24:14]. In a reply the author says that divergence has an exact definition which needs measure theory, and does not give it [1, L29:331].

The third word is upgrade. A center can keep going, as price leaves its range and comes back again and again, and this is called extension. Once there are nine pieces, lesson 33 puts them into three groups of three. Each group makes a center of its own, and the three groups together make a larger one [1, L33:16]. Lesson 20 says that extension can never make a larger center [1, L20:50]. In a reply the author keeps the limit of nine, says it is easy to understand from the definition, and makes an exception for a price that does not move at all [1, L32:128]. He does not say whether the limit is part of the definition or something that follows from it. Section 005 comes back to this.

## 003 — Four Accounts of a Definition

A center that depends on who is looking, a movement that is obvious to one reader only, and a word that is never explained are different faults. Four fields have each found ways that a definition goes wrong, and each has a repair. Teaching is not a fifth account, but it shows what reaches the reader.

### Philosophy

The oldest account says that a definition states what a thing is, by naming its kind and the difference that sets it apart [12]. The problem is that nobody can check an essence. Later writers split the question, so that a real definition says what the thing is and a nominal one says only how the word will be used [13]. Pascal allows geometry only the second kind. It is free, but it carries two rules, that no obscure term is left undefined and that only known or explained terms are used to define others [14].

A free definition can't be false, but it can be useless. Carnap repairs this with explication, which replaces an inexact concept already in use by an exact one that stays similar to it, is fruitful, and is as simple as the rest allows [15]. This is the case in TDS. The lessons already use the word center, so we are not free, but their usage has gaps, so we have to choose.

Some words have no single condition behind them. Wittgenstein finds nothing common to everything called a game, but a border can still be drawn for a purpose [16]. Philosophy leaves us with the kind of the thing and the reason to name it, but no way to decide a given case.

### Mathematics

Mathematics needs every term to rest on earlier ones. Pascal saw that the chain has to stop somewhere, at words that nothing clearer could explain [17]. These are the primitives, and a system has them whether or not it lists them.

A definition can fail here with every word clear. The equation f(x) = f(x) looks like a definition, but every function satisfies it, so it determines nothing. Set f(0) = 1 and f(x+1) = 3 f(x), and exactly one function is left, with the values 1, 3, 9, 27 [18]. The base and the step do the work.

A definition can also contradict itself. Russell took the set of all sets that are not members of themselves. If it is a member of itself it is not, and if it is not then it is. The repair was to build sets in stages, each from the stages before it [19]. Lesson 35 makes this repair for Chan theory, with levels as the stages [1, L35:14].

Mathematics also shows that the best condition need not be the first one found. A prime is taught as a number divided only by 1 and itself, but the property that does most of the work is that a prime dividing a product must divide one of its factors [20]. 6 fails it, since 6 divides 4 times 3 and divides neither. Above 1, both conditions pick out the same whole numbers. Mathematics gives us terms that stand on a base, but it cannot say whether the term is the one we meant.

### Semantics

A word has the things it applies to, and it has a way of picking them out, which Frege calls its sense [21]. Two rules can agree on every chart so far and part on the next one, so agreement on drawings is not agreement on meaning. A new case that separates them can be built by hand, which is why memo 038 uses price paths that no data set supplied [7].

Two faults look alike and need different repairs. An ambiguous word has several meanings, and is repaired by naming one of them. A vague word has borderline cases that no inquiry can settle [22]. The several readings of a chart are the first fault, and disappear once the level and the grouping are named. The words "obvious on the lower chart" are the second. Frege asks that a definition decide for any object whether it falls under the concept [23]. For our purposes a stated domain is enough. We don't care whether a piece of music has a center, but we do care about a return that stops exactly on the edge.

Logic asks that a definition prove nothing new about the old terms [13]. We ask for more, that a claim we want to test stays out of the definition. If "price returns to the center" were written into the definition of divergence, the claim would be true by wording and no chart could ever test it. Memo 024 keeps it out as a result to be tested [9]. Semantics gives us one meaning and a sharp border, but it does not say whether anyone can carry out the test.

### Algorithms

An algorithm is a finite list of exact instructions that can be carried out without insight [24]. A specification says what counts as right, and the program is judged against it, not the other way round [25]. If the only statement of a rule is the program itself, the program cannot be wrong, since nothing is left to compare it with.

A sharp condition is still not always one that can be computed. Whether a given program ever stops is a sharp question, and no procedure answers it for every program [24]. A trader has the same problem in a simpler form, since the bars after today are missing. For our purposes a condition has to be decided from the bars that exist, or say that it is not decided yet.

The step from an idea to an exact rule can never be closed by proof alone. Turing and others replaced the informal idea of calculation by exact machines, and every exact version picked out the same functions, but Post still warned that calling this a definition hides the need to keep checking it [24]. Algorithms give us a finite test with one result, but not whether the rule was worth testing.

### Teaching

A definition that is right on paper can still fail in the reader. Tall and Vinner separate the definition, a form of words, from the image, everything the word calls up in a person's mind [26]. Edwards and Ward found students who could state a definition, explain it, and then reason from the image instead [27]. Two people can agree on every word of the center and still see different boxes.

Contrast repairs the image. Each part of a rule needs a case that lacks only that part [28], and the definition should carry these cases with it.

### The Framework

The four accounts do not compete, since each looks at a different part of the same thing.

| Account | What it asks for | What it counts as failure | What it cannot settle |
|---|---|---|---|
| Philosophy | the thing, its kind and the reason to name it | the wrong kind, no purpose | whether a given case is in or out |
| Mathematics | terms that rest on earlier terms | a circle, an empty term | whether the term is the one we meant |
| Semantics | one meaning and a sharp border | ambiguity, vagueness | whether anyone can carry out the test |
| Algorithms | a finite test with one result | no end, no answer, a wrong answer | whether the rule was worth testing |

We propose to write every definition in three forms on one ground. The idea says what the term is for, with cases that are clearly in and clearly out. The rule is the condition that decides what falls under the term. The test is a finite procedure that applies the rule to the bars that exist. The ground is the list of terms the rule uses, each of them primitive or defined before.

![The idea, the rule and the test, joined by faithfulness and correctness, on the ground of earlier terms](memoWX_040_definitionAboutDefinition/f06-framework.png)

**Figure 6.** One definition in three forms, with two joints between them.

Written this way, the fractal and the center look as follows.

| Form | Fractal | Center, one level |
|---|---|---|
| Idea | a point where price turns | the price range the market keeps coming back to |
| Rule | of two neighbouring steps, one goes up and the other down | the prices shared by three consecutive completed segments, one shared price included, taking the earliest three |
| Test | compare three merged bars | take the highest of the three lows and the lowest of the three highs, and compare them |
| Ground | merged bars | segments, prices, time |

The two joints are of different kinds. The test is correct if it always agrees with the rule, which can be proved, or checked against a second program. The rule is faithful if it agrees with the idea, which one case can refute and no proof can establish.

For the fractal the three forms are nearly the same sentence, so neither joint has room to slip. For the center there is a gap between the idea and the rule. The idea does not say whether one shared price is enough, so the rule has to, and the rule our two readers were given was silent. No work on the program could have helped them, since a program can only follow a rule that is there.

## 004 — What a Good Definition Is

The framework says where a definition can break. The ground can be missing, the rule can be silent or can claim too much, the rule can miss the idea, and the test can be impossible to carry out. We turn each of these into a condition.

> **Definition.** A definition is a rule that fixes the use of one new term over a stated domain, using only terms that are primitive or already defined.
>
> **Good definition.** A definition is good if it is grounded, sharp, conservative, faithful and testable.

| Condition | It holds if | One way to fail it |
|---|---|---|
| Grounded | every term in the rule is primitive or defined earlier, and every recursion goes down to a base | a center explained by the larger center it will become |
| Sharp | given the whole price history, the rule gives every case in the domain exactly one answer, ties and degenerate cases included | no rule for three segments that share one price |
| Conservative | the rule only names, and every claim we want to test is stated elsewhere | "divergence is where price turns back" |
| Faithful | on a written list with cases that are clearly in, clearly out and disputed, every case comes out as listed | a rule for the center under which no chart ever has a trend |
| Testable | a finite procedure that agrees with the rule answers yes, no or not yet from the bars that exist, and each "not yet" names what would end it | a center that ends when price never comes back |

None of the five can be traded for another. A condition that has not been checked is reported as open, and a definition with an open condition is not yet good. A definition also inherits the faults of the terms it rests on. Whether the program is correct is a separate matter, checked in the method and not part of the definition.

### Faithful Needs a List

No proof can show that a rule agrees with an idea, so the written list stands in for the idea. The cases are fixed before the rule, or else the rule will be used to pick them. If a case appears that the list did not foresee, the list is extended by a decision and the definition is judged again.

### Sharp and Testable

Sharp is about what the rule says, and testable is about what the bars can show. Suppose a center ended only when price never comes back to it. Given the whole price history there is always one answer, so the rule is sharp. No finite chart can ever say yes, since the price may still return tomorrow, so the rule is not testable.

Memo 022 has a rule that can be tested. A center has ended once a segment leaves the range in its own direction and the next completed segment does not come back to it [2]. A price runs 18, 12, 16, 13, 19, 14, 22, and its first three segments share 13 to 16. Price has left once already, to 19, and came back to 14. Now it has left again, to 22, and the next segment is missing, so the answer is not yet. If that segment falls to 18 and stops above 16, the answer is yes. If it falls to 16 or lower, the center goes on.

![A center still open at the last bar, and the same center ended by one more segment](memoWX_040_definitionAboutDefinition/f07-not-yet.png)

**Figure 7.** The same center before and after the segment that decides it. The box ends where the leaving segment crosses 16.

"Not yet" is only allowed with an event that would end it. A program that always says "not yet" tests nothing.

### Choosing Between Good Definitions

If several definitions of one term meet all five conditions, we take the more fruitful one, on which more of the later terms can rest, and between equals the simpler one. Neither can save a definition that fails a condition. A simple definition that is vague is only a short one.

### What a Definition Is Not

Four things get written into definitions and belong elsewhere.

| What gets written in | Where it belongs |
|---|---|
| what always happens to the thing | a claim, to be proved or tested |
| what the thing turns into | an event, defined after both ends of the change |
| how the program finds it | the test |
| what to do about it | a trading rule |

A choice among several legal answers stays in, since it changes what the term refers to.

### The Definition Applied to Itself

A standard that failed its own conditions would be of little use. This one rests on a few words taken as primitive, which are term, rule, domain, case and procedure. It claims nothing about whether a good definition makes money. Given a case list, each condition asks a question that has one answer, and the checklist in section 005 is its test.

Its faithfulness is open. We did not write a list of good and bad definitions before the rule, as the method asks. The terms of section 001 show what such a list would hold. The fractal should pass. The merged bar should fail until the start of the chart has a rule, and the stroke and the segment should fail as terms for a whole chart until their selection rules are in the definition. A movement type whose completion is only called obvious should fail as well.

## 005 — How to Get a Good Definition

### The Method

A rule is made of clauses, such as "consecutive" and "completed" in the rule for the center. The steps to reach a good one are as follows:

1. State the purpose in one sentence that says what could not be done without the term.
2. Collect the cases before the rule. Write down some that are clearly in, some that are clearly out, and the disputed ones, each with its source.
3. Name the kind from section 002 and the domain. If it turns out to be a claim, move it out. If it is an event, define both ends of the change first.
4. List every term the idea uses and trace each one down to the primitives. Define a missing term first.
5. Write the rule, including ties, degenerate cases, the start of the chart, the last bar, and the choice among several legal answers.
6. Take each clause away in turn and look for a case that changes. Without "consecutive", three segments far apart in time could make a center. If no case can be found or built, try to show that the other clauses imply this one, and then drop it.
7. Write the test from the rule. Have a second person or program apply the rule without seeing the first result, and compare. A difference is a fault in the rule or in one of the two, and it must be traced.
8. Run the case list. Record the version, each choice made, and what each choice rejects.

The order matters most in steps 2 and 3. Once a rule exists, the cases it handles well come to mind first. The work will still go back from step 7 to step 5 several times, since most definitions are the finishing touch of organizing a subject and not its beginning [29].

### The Center as a Test Case

We do not run the whole method here. We take the one-level center of memo 022, which already exists, and judge it. Its domain is one fixed list of completed segments. Three charts that differ only in the last price show the border.

![Three price paths that differ only in the last price, 14, 10 and 8](memoWX_040_definitionAboutDefinition/f08-cases.png)

**Figure 8.** One clause, varied alone. The last price is 14, then 10, then 8.

With 14 the segments share 10 to 14, a center. With 8 they share nothing. With 10 they share one price, and this is the chart our two readers disagreed about. Memo 022 counts it, and so does the author.

| Condition | Memo 022, one level | Why |
|---|---|---|
| Grounded | holds | it uses completed segments, prices and time, and inherits what is open in the segment |
| Sharp | holds | one shared price counts, touching the edge counts as a return, and the earliest three segments are taken |
| Conservative | holds | it makes no claim about what follows |
| Faithful | open | no list of cases has been agreed |
| Testable | holds | a finite scan, with open centers reported as open |

Four conditions hold and one is open, so the definition is not yet shown to be good. This is our reading of memo 022, not a new test of it, and it comes with two limits. The answer holds for one fixed list of segments. If the list starts at a different segment the centers can change [7], and if new bars change the last segments, an ended center can open again.

The next step is to agree the list of cases. The one-price chart belongs on it, with lesson 54 as its source. So do the differences in memo 038, which also proposes changes to memo 022 that the list will have to decide [7]. This is a decision for Sid and KWX.

### The Upgrade

The harder question is whether growing into a larger center is part of what a center is. The path in Figure 9 has nine segments, and memo 022 sees one center from 15 to 20 that keeps going. Lesson 33 sees more. The segments fall into three groups of three, the groups share the prices from 14.5 to 19.5, and that is a center one level up.

![Nine segments around one center, and the same nine in three groups that share a range](memoWX_040_definitionAboutDefinition/f09-nine-pieces.png)

**Figure 9.** Nine segments read as one center that keeps going, and as three groups that make a larger one.

Suppose the growth were part of the definition. The center at level 1 would then be defined by the center at level 2, which it becomes. The center at level 2 is built from pieces that contain centers at level 1. Each of the two waits for the other, and neither can be decided first. Such a definition is not grounded.

![Terms that rest on pieces below reach the segments; a center that includes its upgrade makes a circle](memoWX_040_definitionAboutDefinition/f10-circle.png)

**Figure 10.** Arrows point from a term to what its definition uses.

The number nine is not the problem. A rule that says a center stops after eight pieces only counts the center's own pieces, so it is grounded. A rule that says a center becomes a larger center at nine names the larger center, and is not. Changing nine to another number helps neither.

The upgrade is sound once it is put after both centers. We propose this order:

1. **Unit of level 0.** A completed segment.
2. **Center of level n, for n of 1 or more.** The price range shared by three consecutive completed units of level n−1, with a rule for the choice of the three and for the end of the center.
3. **Unit of level n, for n of 1 or more.** A completed movement type whose largest centers are of level n [1, L35:20].
4. **Upgrade.** The event in which the pieces of one center of level n, regrouped by a stated rule, are read as a center of level n+1.

Lines 2 and 3 take turns, and each uses only what was built before it. The upgrade comes last and is not used by the lines above it.

### What the Order Leaves Open

The order says where each open question sits. There are five.

The first is the word completed in line 3. Memo 023 calls a movement completed when the first center of the next movement has closed, and marks this as a choice to be confirmed, along with how centers are grouped into movements [8]. Nothing above level 1 is grounded until this is settled, so it comes first.

The second is the end of a center above level 1. The rule of memo 022 needs pieces that go up and down in turn. Segments do, but completed movements need not, so line 2 has no rule for the end yet once n is 2 or more.

The third is the regrouping in line 4. The three groups in Figure 9 all lie inside one center, so they are not units by line 3. By line 2 the chart has no center of level 2, and by line 4 it is read as one. Either the upgrade is a second way to make a center, and the definition has to say so, or the regrouping belongs in the rule of line 2. The grouping itself is also open, since lesson 54 divides one chart in two legal ways and gets two centers with different edges [1, L54:61, L54:65].

The fourth is expansion 扩展. Lesson 20 also makes a larger center from two centers whose ranges are separate, but whose swings touch [1, L20:72]. The order does not cover this.

The fifth is the limit on the number of pieces. Lesson 33 uses one, while lesson 38 has a way of dividing a chart at one fixed level that needs no extension at all [1, L38:24]. Since the author divides charts both with the limit and without it, we read it as a choice and not as a result. Memo 022 sets no limit, and Sid has decided to leave it so for now.

### How Many Levels a Chart Can Have

The levels run out on any chart. By line 2 a center of level 1 needs at least 3 segments. A center of level 2 needs three separate units, each with a center of level 1 inside, so it needs at least 9. Level 3 needs at least 27, and level n at least $3^n$. A chart of N segments has no center above level $\log_3 N$.

![27 segments grouped by threes into nine, three and one](memoWX_040_definitionAboutDefinition/f11-nesting.png)

**Figure 11.** A lower bound. A center of level 3 cannot have fewer than 27 segments.

One sample in TDS has 53 segments and 8 centers under the strong settings [30]. By the count of segments, $3^3 = 27$ is within 53 and $3^4 = 81$ is not, so nothing above level 3 is possible. The count of centers says more. A center of level 3 needs nine centers of level 1, and there are only eight, so nothing above level 2 is possible there. The bound covers centers built by line 2 only, not those made by an upgrade or an expansion.

### Explaining It to a Person

The rule is written for the reader who checks. A reader who meets the term for the first time needs another order:

1. Say what the term is for.
2. Show one worked example with numbers. Beginners learn more from a studied solution than from solving, since they have fewer things to hold in mind at once [31].
3. Give the rule, one clause at a time.
4. Show a case that fails one clause and only that clause, as in Figure 8. What never varies is not noticed [32].
5. Move from the drawn chart to the symbols, not the other way [33].
6. Ask the reader to judge a new case and to say which clause decided it.

The sixth step tests the definition as much as the reader. If a careful person gets it wrong and can point to the sentence that led there, the sentence is at fault. When an expert says a thing is obvious, a clause is missing.

### What the Standard Leaves Out

The check of faithfulness is the weakest part. Two people who share the same mistaken idea can agree on a list of cases, and the definition will pass while the idea is missed. Fixing the list before the rule and taking each case from a named source reduces the risk and does not remove it.

We have shown one way to fail each condition, but not that each can fail while the other four hold. The standard has been applied to one term condition by condition, and there only by reading. It has not been tried on divergence, where the difficulty is a measure and not a border. A good definition is still not always a useful one in trading. Only the later claims and their tests can show that.

### The Checklist

The first six lines check the five conditions. The last three check the work, and a definition is ready to use once all nine can be answered yes:

1. Every term used is primitive or defined earlier, and every recursion goes down to a base.
2. The domain is stated, and ties, degenerate cases, the first bar and the last bar have an answer.
3. A choice among several legal answers is stated in the definition.
4. No sentence claims what will happen next.
5. The case list was fixed before the definition was judged, and every case comes out as listed.
6. The bars that exist give yes, no or not yet, and each "not yet" names what would end it.
7. The purpose and the kind are written down.
8. A second person or program got the same result from the words alone.
9. Each clause has a case that would change without it.

### Conclusion

We have proposed a standard for definitions that rests on five conditions. We started with the terms that already work, where the idea, the rule and the test are nearly one sentence, and looked at what is lost as they move apart. A good definition rests on earlier terms, gives one answer in every case, claims nothing, agrees with the cases it was made for, and can be tested on the bars that exist. The step from the rule to the test can be proved, but the step from the idea to the rule can only be tested, so the cases are written down before the rule. By this standard the upgrade is not part of the center. It is an event that comes after both centers, and it can be defined once a completed movement and the regrouping are.

## References

`L35:14` means lesson 35, line 14 of the local copy. The lesson lines were read again for this memo. References 12 to 29 and 31 to 33 are carried over from memo 039, where several classics were read through the encyclopedia entries and papers named here, accessed on December 23, 2026.

1. 缠中说禅. 《教你炒股票》, lessons 1–108, local copy with editor's notes. [references/chan_theory/](../../references/chan_theory/)
2. memoWX_022_Chan_zhongshu. [memoWX_022_Chan_zhongshu.md](memoWX_022_Chan_zhongshu.md)
3. memoWX_015_Chan_mergedkline. [memoWX_015_Chan_mergedkline.md](memoWX_015_Chan_mergedkline.md)
4. memoWX_019_Chan_fenxing. [memoWX_019_Chan_fenxing.md](memoWX_019_Chan_fenxing.md)
5. memoWX_029_Chan_bi. [memoWX_029_Chan_bi.md](memoWX_029_Chan_bi.md)
6. memoWX_030_Chan_xianduan. [memoWX_030_Chan_xianduan.md](memoWX_030_Chan_xianduan.md)
7. memoWX_038_zhongshuGapAnalysis. [memoWX_038_zhongshuGapAnalysis.md](memoWX_038_zhongshuGapAnalysis.md)
8. memoWX_023_Chan_zoushi. [memoWX_023_Chan_zoushi.md](memoWX_023_Chan_zoushi.md)
9. memoWX_024_Chan_beichi. [memoWX_024_Chan_beichi.md](memoWX_024_Chan_beichi.md)
10. memoKWX_013_Chan_buysellpoint. [memoKWX_013_Chan_buysellpoint.md](memoKWX_013_Chan_buysellpoint.md)
11. memoWX_025_Chan_buysellpoint. [memoWX_025_Chan_buysellpoint.md](memoWX_025_Chan_buysellpoint.md)
12. Aristotle. Texts on definition: *Topics* I.5 and VI.4, *Posterior Analytics* II.3 and II.7. Selected by Cohen SM, University of Washington. [DefinitionTexts.pdf](https://staff.washington.edu/smcohen/433/DefinitionTexts.pdf)
13. Gupta A, Mackereth S. Definitions. *Stanford Encyclopedia of Philosophy*. Sections 1 and 2. [plato.stanford.edu](https://plato.stanford.edu/entries/definitions/)
14. Pascal B. *The Art of Persuasion*. Harvard Classics, 1909–14. [dhspriory.org](https://dhspriory.org/kenny/PhilTexts/Pascal/minorworks/7.html)
15. Leitgeb H, Carus A. Rudolf Carnap, supplement on methodology. *Stanford Encyclopedia of Philosophy*. [plato.stanford.edu](https://plato.stanford.edu/entries/carnap/methodology.html)
16. Wittgenstein L. *Philosophical Investigations*, §§66–68, as quoted in Family resemblance. *Wikipedia*. [en.wikipedia.org](https://en.wikipedia.org/wiki/Family_resemblance)
17. Pascal B. *Of the Geometrical Spirit*. Harvard Classics, 1909–14. [dhspriory.org](https://dhspriory.org/kenny/PhilTexts/Pascal/minorworks/9.html)
18. Dean W, Naibo A. Recursive functions. *Stanford Encyclopedia of Philosophy*. [plato.stanford.edu](https://plato.stanford.edu/entries/recursive-functions/)
19. Holmes MR. Alternative axiomatic set theories. *Stanford Encyclopedia of Philosophy*. Sections 2 and 4. [plato.stanford.edu](https://plato.stanford.edu/entries/settheory-alternative/)
20. Tappenden J. Mathematical concepts and definitions. In: Mancosu P, ed. *The Philosophy of Mathematical Practice*. Oxford University Press; 2008. [PDF](https://public.websites.umich.edu/~tappen/mathematical_concepts_and_defs.pdf)
21. Speaks J. Frege's theory of sense. Lecture notes, with quotations from *On Sense and Reference*. [academicweb.nd.edu](https://academicweb.nd.edu/~jspeaks/courses/mcgill/415/frege-sense.html)
22. Sorensen R. Vagueness. *Stanford Encyclopedia of Philosophy*. [plato.stanford.edu](https://plato.stanford.edu/entries/vagueness/)
23. Frege G. *Grundgesetze der Arithmetik* II, §56, as quoted and discussed by Blanchette P. [PDF](https://sites.nd.edu/patricia-blanchette/files/2019/09/Blanchette-12.pdf)
24. Copeland BJ. The Church-Turing thesis. *Stanford Encyclopedia of Philosophy*. [plato.stanford.edu](https://plato.stanford.edu/entries/church-turing/)
25. Angius N, Primiero G, Turner R. The philosophy of computer science. *Stanford Encyclopedia of Philosophy*. Section 2.2. [plato.stanford.edu](https://plato.stanford.edu/entries/computer-science/)
26. Tall D, Vinner S. Concept image and concept definition in mathematics with particular reference to limits and continuity. *Educ Stud Math*. 1981;12:151–169. [PDF](http://homepages.math.uic.edu/~bshipley/Tall_David.short.pdf)
27. Edwards BS, Ward MB. Surprises from mathematics education research: student (mis)use of mathematical definitions. *Am Math Mon*. 2004;111(5):411–424. [PDF](https://people.wou.edu/~wardm/FromMonthlyMay2004.pdf)
28. Johnson KR, Bulla AJ. Creating the components for teaching concepts. *Behav Anal Pract*. 2021. [PMC8458507](https://pmc.ncbi.nlm.nih.gov/articles/PMC8458507/)
29. de Villiers M. To teach definitions in geometry or teach to define? 1998. Quoting Freudenthal H. [PDF](http://academic.sun.ac.za/mathed/174/MichaelDefining.pdf)
30. memoWX_036_ChanTheoryOverview, section 012. [memoWX_036_ChanTheoryOverview.md](memoWX_036_ChanTheoryOverview.md)
31. Sweller J. Cognitive load theory. In: *Psychology of Learning and Motivation*. Vol 55. 2011. [PDF](https://www.emrahakman.com/wp-content/uploads/2024/10/Cognitive-Load-Sweller-2011.pdf)
32. Leung A. Variation and mathematics pedagogy, on Marton's theory of variation. [ERIC ED573288](https://files.eric.ed.gov/fulltext/ED573288.pdf)
33. Fyfe ER, McNeil NM, Son JY, Goldstone RL. Concreteness fading in mathematics and science instruction: a systematic review. *Educ Psychol Rev*. 2014. Abstract. [ERIC EJ1036777](https://eric.ed.gov/?id=EJ1036777)
