# A Definition about the Definition

## 000 — Scope

A standard for definitions would allow every definition in this project to be judged without arguing from taste. TDS defines bars, strokes, segments, centers and movement types, and each was argued on its own terms, so two people who disagree have no agreed way to tell a wrong definition from an unfinished one. We propose a standard of five conditions that a definition either meets or fails, and a method for meeting them. This memo rewrites memo 039, which is left as it was. The standard is a proposal, not yet a decision.

### One Chart, Two Readings

A price goes from 10 up to 18, down to 4, and back up to 10. Each of the three moves is a completed segment 线段, and the three have exactly one price in common, 10. One reader says this is a center 中枢, the price range that three consecutive segments share. The other says a single price is not a range, and sees no center.

![The same three segments, read as a center at 10 and as no center](memoWX_040_definitionAboutDefinition/f1-two-readings.png)

**Figure 1.** One chart and two readings of it.

Looking harder at the chart won't settle this, since both readers see the same three lines. The lessons don't settle it either. They define the center as the part that overlaps [1, L18:24], but they do not say whether one price counts as an overlap [2]. What is missing is a sentence in the definition. Memo 022 supplies it for TDS, where one shared price counts [3]. We need a way to find such missing sentences before the argument starts.

### Preview

```text
How can a definition be judged without arguing from taste
├─ 001  The definitions that already work
│       four properties they share, and one hole
│       hands on: what to look for
├─ 002  What Chan theory defines, and where it breaks
│       kinds of terms, state of each, three words that cause the trouble
│       hands on: the faults a standard must catch
├─ 003  What four fields ask of a definition
│       philosophy, mathematics, semantics, algorithms, then teaching
│       hands on: one definition in three forms
├─ 004  What a good definition is
│       five conditions, and the standard applied to itself
│       hands on: conditions to run on a real term
└─ 005  How to get one
        the method, the center, the upgrade, the reader, the checklist
```

The memo assumes a reader who knows price bars and has seen a Chan theory chart. A reader in a hurry can take Figure 1, section 004 and the checklist at the end.

## 001 — The Ideal We Already Have

The first terms of the theory are close to ideal. They can be explained to a person in a few minutes, and a program that follows the same words gets the same drawing.

| Term | What the rule looks at | What ends the search | What still had to be chosen |
|---|---|---|---|
| Merged bar 合并 [4] | two neighbouring bars and the direction before them | no neighbour contains another | the direction at the very start of a chart |
| Fractal 分型 [5] | three neighbouring merged bars | the third bar | nothing |
| Stroke 笔 [6] | a top fractal, a bottom fractal and the bars between them | six conditions hold | the minimum distance, strong or weak |
| Segment 线段 [7] | at least three strokes and the segment after them | the next segment breaks this one | the end price condition, strong or weak |

Four properties make them work. The rule looks at a limited part of the chart, uses only terms from the rows above it, and says when to stop. Each open choice is named and given a switch, so two people who disagree can say which switch they disagree about.

There is still one hole. The six conditions decide whether one stroke is legal, but a chart can have several legal chains of strokes through the same turning points.

![The same five turning points joined by four strokes and by two](memoWX_040_definitionAboutDefinition/f2-two-chains.png)

**Figure 2.** Two chains through the same turning points, drawn as a schematic.

To get one drawing, the program has to pick a chain. For strokes it takes the earliest start, then the latest end, then the most strokes [6]. For segments it takes the most confirmed segments, then the latest end [7]. The lessons claim that both divisions are unique [1, L77:59] [1, L77:99], but our memos do not claim that the chain we pick is the author's. One stroke is defined in section 001 of its memo, while the strokes of a chart are defined only in the algorithm. A selection rule changes what the words refer to, so it belongs in the definition.

## 002 — A Scan of Chan Theory

### A Theory of Classes

Chan theory 缠论 sorts price movements into classes. Its author holds that price cannot be predicted, but that the possible structures can be sorted with clear borders, and the trader lets the market choose among them [1, L45:28]. A class is nothing more than its border, so the theory stands or falls with its definitions.

The construction starts from geometry, which the author says needs no assumption about the market, while anything that compares strength does [1, L72:39] [1, L72:47]. A center is built from movement types 走势类型, and a movement type is sorted by its centers. The author says himself that this would be a circular definition, and breaks the circle with the level 级别 [1, L35:14]. Each level is built from the one below, and the bottom level can be replaced by any other start as long as it divides the chart in one way only [1, L84:63] [1, L84:65].

Two remarks in the lessons bear on every definition here. The author calls the level a classification that grows out of his rules [1, L84:71], and he also says that centers exist on their own, like things seen through a microscope [1, L63:21]. Both can be true. The rules are chosen, but once they are chosen, nobody gets to choose whether a given chart contains a center. He also says that having several readings 多义性 is not vagueness 含糊性, since a good decomposition gives one answer under its own rule [1, L38:20]. Section 004 takes this over as a condition.

### The Kinds

The lessons define things of different kinds, and they have to be sorted before they are judged. A principle is not a bad definition. It is no definition at all.

| Kind | What it does | In the lessons |
|---|---|---|
| Primitive | is taken as given | price, time, bar K线 |
| Object | says what counts as one of these | merged bar, fractal, stroke, segment, center, movement type |
| Index | says which step of the construction | level |
| Relation or event | says how objects stand or change | inclusion 包含, extension 延伸, new center 新生, expansion 扩展, upgrade 升级 |
| Principle | claims something about all objects | every movement type must end 走势终完美 [1, L17:29] |
| Measure | assigns a size | strength 力度 |
| Judgement | compares measures inside a structure | divergence 背驰 |
| Derived point | names a place given all of the above | the three kinds of buy and sell point 买卖点 [1, L101:22] |

### The State of the Terms

The trouble is not spread evenly. The terms near the bars are settled, and most terms from the movement type upward are not.

![Five groups of terms from the bars upward, with the state of each](memoWX_040_definitionAboutDefinition/f3-terms.png)

**Figure 3.** The state of the terms in TDS on December 23, 2026.

The center at one level is defined and implemented [3], and memo 038 lists where it differs from the lessons [2]. For the movement type, memo 023 leaves open which segments make the outer range, and its rule for a completed movement is a choice still to be confirmed [8]. Divergence has a proposed definition with a provisional measure [9]. Buy and sell points are defined in KWX 013 [10], and WX 025 is still empty [11].

Three words account for most of the trouble.

The first word is completed 完成. Higher levels are built from completed pieces, so nothing above the first level can start without it. For a segment the lessons say exactly where it ends [1, L67:30] [1, L67:34]. For a movement type, lesson 18 says only that completion is obvious on the lower chart [1, L18:24]. A reader who doesn't find it obvious has nothing to check.

The second word is strength 力度. Divergence compares the strength of two moves, and lesson 24 offers MACD for this as a convenient method that is not absolutely exact [1, L24:14]. In a reply the author says that divergence has an exact definition which needs measure theory, and does not give it [1, L29:331].

The third word is upgrade 升级. Lesson 20 says that extension can never make a larger center [1, L20:50], and lesson 33 says that nine pieces do [1, L33:16]. A reply in lesson 32 says that the limit follows from the definition, and that a price without movement is an exception [1, L32:128]. If the limit follows from the definition, it is a result about centers and not a part of what a center is. Section 005 comes back to this.

## 003 — Four Accounts of a Definition

A center that depends on who is looking, a movement that is obvious to one reader only, and a word that is never explained are different faults. Four fields have each found one way that a definition goes wrong, and each has a repair.

### Philosophy

The oldest account says that a definition states what a thing is, by naming its kind and the difference that sets it apart [12]. The problem is that nobody can check an essence. Later writers split the question, so that a real definition says what the thing is and a nominal one says only how the word will be used [13]. Pascal allows geometry only the second kind. It is free, but it carries two rules, that no obscure term is left undefined and that only known or explained terms are used to define others [14].

A free definition can't be false, but it can be useless. Carnap repairs this with explication, which replaces an inexact concept already in use by an exact one that stays similar to it, is fruitful, and is as simple as the rest allows [15]. This is the case in TDS. The lessons already use the word center, so we are not free, but their usage has gaps, so we have to choose.

Some words have no single condition behind them. Wittgenstein finds nothing common to everything called a game, but a border can still be drawn for a purpose [16]. Philosophy leaves us with the kind of the thing and the reason to name it, but no way to decide a given case.

### Mathematics

Mathematics needs every term to rest on earlier ones. Pascal saw that the chain has to stop somewhere, at words that nothing clearer could explain [17]. These are the primitives, and a system has them whether or not it lists them.

A definition can fail here with every word clear. The equation f(x) = f(x) looks like a definition and determines nothing, while a base case together with a step from smaller to larger values determines exactly one function [18]. Russell's set of all sets that are not members of themselves broke naive set theory in the same way, and the repair was to build sets in stages, each from the stages before it [19]. Lesson 35 makes this repair for Chan theory, with levels as the stages [1, L35:14].

Mathematics also shows that the best condition need not be the first one found. A prime is taught as a number divided only by 1 and itself, but the property that does most of the work is that a prime dividing a product must divide one of its factors [20]. Both conditions pick out the same whole numbers. Mathematics gives us terms that stand on a base, but it cannot say whether the term is the one we meant.

### Semantics

A word has the things it applies to, and it has a way of picking them out, which Frege calls its sense [21]. Two rules can agree on every chart so far and part on the next one, so agreement on drawings is not agreement on meaning. A new case that separates them can be built by hand, which is why memo 038 uses price paths that no data set supplied [2].

Two faults look alike and need different repairs. An ambiguous word has several meanings, and is repaired by naming one of them. A vague word has borderline cases that no inquiry can settle [22]. The several readings of a chart are the first fault, and disappear once the level and the grouping are named. The words "obvious on the lower chart" are the second. Frege asks that a definition decide for any object whether it falls under the concept [23]. For our purposes a stated domain is enough. We don't care whether a piece of music has a center, but we do care about a return that stops exactly on the edge.

A definition should also prove nothing new about the old terms [13]. If "price returns to the center" were written into the definition of divergence, the claim would be true by wording and no chart could ever test it. Memo 024 keeps it out for this reason [9]. Semantics gives us one meaning and a sharp border, but it does not say whether anyone can carry out the test.

### Algorithms

An algorithm is a finite list of exact instructions that can be carried out without insight [24]. A specification says what counts as right, and the program is judged against it, not the other way round [25]. If the only statement of a rule is the program itself, the program cannot be wrong, since nothing is left to compare it with.

A sharp condition is still not always one that can be computed. Whether a given program ever stops is a sharp question, and no procedure answers it for every program [24]. A trader has the same problem in a simpler form, since the bars after today are missing. For our purposes a condition has to be decided from the bars that exist, or say that it is not decided yet.

The step from an idea to an exact rule can never be closed by proof alone. Turing and others replaced the informal idea of calculation by exact machines, and every exact version picked out the same functions, but Post still warned that calling this a definition hides the need to keep checking it [24]. Algorithms give us a finite test with one result, but not whether the rule was worth testing.

### Teaching

A definition that is right on paper can still fail in the reader. Tall and Vinner separate the definition, a form of words, from the image, everything the word calls up in a person's mind [26]. Edwards and Ward found students who could state a definition, explain it, and then reason from the image instead [27]. Two people can agree on every word of the center and still see different boxes.

Contrast repairs the image. Each condition needs a case that lacks only that condition [28], and the definition should carry these cases with it.

### The Framework

The four accounts do not compete, since each looks at a different part of the same thing.

| Account | What it asks for | What it counts as failure | What it cannot settle |
|---|---|---|---|
| Philosophy | the thing, its kind and the reason to name it | the wrong kind, no purpose | whether a given case is in or out |
| Mathematics | terms that rest on earlier terms | a circle, an empty term | whether the term is the one we meant |
| Semantics | one meaning and a sharp border | ambiguity, vagueness, hidden claims | whether anyone can carry out the test |
| Algorithms | a finite test with one result | no end, no answer, a wrong answer | whether the rule was worth testing |

We propose to write every definition in three forms on one ground. The idea says what the term is for, with cases that are clearly in and clearly out. The rule is the condition that decides what falls under the term. The test is a finite procedure that applies the rule to the bars that exist. The ground is the list of terms the rule uses, each of them primitive or defined before.

![The idea, the rule and the test, joined by faithfulness and correctness, on the ground of earlier terms](memoWX_040_definitionAboutDefinition/f4-framework.png)

**Figure 4.** One definition in three forms, with two joints between them.

The two joints are of different kinds. The test is correct if it always agrees with the rule, which can be proved, or checked against a second program. The rule is faithful if it agrees with the idea, which one case can refute and no proof can establish.

This explains why the first terms work. For a merged bar the idea, the rule and the test are nearly the same sentence, so neither joint has room to slip. The two readers of Figure 1 disagree at the left joint. No amount of work on the program would have helped them.

## 004 — What a Good Definition Is

> **Definition.** A definition is a rule that fixes the use of one new term over a stated domain, using only terms that are primitive or already defined.
>
> **Good definition.** A definition is good if it is grounded, sharp, conservative, faithful and testable.

Each condition either holds or fails, and none can be traded for another.

| Condition | It holds if | One way to fail it | Account |
|---|---|---|---|
| Grounded | every term in the rule is primitive or defined earlier, and every recursion goes down to a base | a center explained by the larger center it will become | mathematics |
| Sharp | the rule gives every case in the domain exactly one answer, ties and degenerate cases included | no rule for three segments that share one price | semantics |
| Conservative | the rule only names, and every claim about the thing is stated and tested elsewhere | "divergence is where price turns back" | semantics |
| Faithful | every case on a written list, in or out, comes out as listed | a rule for the center under which no chart ever has a trend | philosophy |
| Testable | a finite procedure on the bars that exist answers yes, no or not yet | "completed" with no sign by which to know it | algorithms |

Faithful would be a matter of taste without the written list, so the cases are fixed before the rule. If a case appears that the list did not foresee, the list is extended by a decision and the definition is judged again.

"Not yet" is an answer. A price runs 18, 12, 16, 13, 19, 14, 22, and its first three segments share 13 to 16. It has left that range upward, but the next segment may still come back, so whether the center has ended is not decided. Once the next segment falls to 18 and stops above 16, the center has ended [3]. A definition that leaves a question open is still sharp as long as it says what would close it.

![A center still open at the last bar, and the same center closed by one more segment](memoWX_040_definitionAboutDefinition/f5-not-yet.png)

**Figure 5.** The same center before and after the segment that decides it.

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

A standard that failed its own conditions would be of little use. This one rests on a few words taken as primitive, which are term, rule, domain, case and procedure. It is sharp once the case list is written, and not before. It claims nothing about whether a good definition makes money. It agrees with the cases we started from, since the fractal passes and a movement type whose completion is only obvious fails. It can be tested with the checklist in section 005, but a person still has to write the list of cases.

## 005 — How to Get a Good Definition

### The Method

The steps to reach a definition are as follows:

1. State the purpose in one sentence that says what could not be done without the term.
2. Collect the cases before the rule. Write down some that are clearly in, some that are clearly out, and the disputed ones, each with its source.
3. Name the kind from section 002 and the domain. If it turns out to be a claim, move it out. If it is an event, define both ends of the change first.
4. List every term the idea uses and trace each one down to the primitives. Define a missing term first.
5. Write the rule, including ties, degenerate cases, the start of the chart, the last bar, and the choice among several legal answers.
6. Take each condition away in turn and look for a case that changes. If none can be found or built, try to show that the others imply it, and then drop it.
7. Write the test from the rule. Have a second person or program apply the rule without seeing the first result, and compare. A difference is a fault in the rule or in one of the two, and it must be traced.
8. Run the case list. Record the version, each choice made, and what each choice rejects.

The order matters most in steps 2 and 3. Once a rule exists, the cases it handles well come to mind first. The work will still go back from step 7 to step 5 several times, since most definitions are the finishing touch of organizing a subject and not its beginning [29].

### The Center as a Test Case

A center fixes the price range the market keeps coming back to, so that leaving it can be recognized. Memo 022 defines it at one level, from completed segments, and the first three fix its range [3]. Three charts that differ only in the last price show the border.

![Three price paths that differ only in the last price, 14, 10 and 8](memoWX_040_definitionAboutDefinition/f6-cases.png)

**Figure 6.** One condition, varied alone. The last price is 14, then 10, then 8.

With 14 the segments share 10 to 14, a center. With 8 they share nothing. With 10 they share one price, and this is the chart our two readers disagreed about. Memo 022 counts it.

| Condition | Memo 022, one level | Why |
|---|---|---|
| Grounded | holds | it uses segments, prices and time |
| Sharp | holds | one shared price counts, touching the edge counts as a return, and the earliest three segments are taken |
| Conservative | holds | it makes no claim about what follows |
| Faithful | open | the list of cases it must meet has not been agreed |
| Testable | holds | implemented, with open centers reported as open |

This is our reading of memo 022, not a new test of it. One thing sits beside the table. A center can exist while the left or right edge of its box cannot be located, and memo 022 records this as an exception and draws no box, which happened once in its real data [3]. What is needed is a case list, not a general repair. The differences in memo 038 are the place to start, and the list is a decision for Sid and KWX.

### The Upgrade

A center can keep going. Price leaves, comes back, leaves again, and after nine pieces lesson 33 calls it a larger center [1, L33:16]. The question for the standard is whether this growth is part of what a center is.

Suppose it were. The definition of a center at level 1 would then use the center at level 2, which it becomes. A center at level 2 is built from pieces that contain centers at level 1. Each of the two waits for the other, and neither can be decided first. Such a definition is not grounded, and choosing a number other than nine does not repair it.

![Terms that rest on pieces below reach the segments; a center that includes its upgrade makes a circle](memoWX_040_definitionAboutDefinition/f7-circle.png)

**Figure 7.** Arrows point from a term to what its definition uses.

The upgrade itself is sound once it is put after both centers. We propose this order:

1. **Unit of level 0.** A completed segment.
2. **Center of level n, for n of 1 or more.** The price range shared by three consecutive completed units of level n−1, with the choice of the three and the end of the center given by a rule such as that of memo 022.
3. **Unit of level n, for n of 1 or more.** A movement type whose largest centers are of level n [1, L35:20]. It serves the next level once it is completed.
4. **Upgrade.** The event in which the units of one center of level n, regrouped by a stated rule, form a center of level n+1.

Lines 2 and 3 take turns, and each uses only what was built before it. The upgrade comes last, as a relation between two things already defined, so it adds no new kind of center.

The levels also run out on any chart. A center of level n needs three separate units of the level below, and each of those contains a center of its own level, so it takes at least $3^n$ segments. A chart of N segments has no center above level $\log_3 N$. One sample in TDS has 53 segments under the strong settings [30]. Since $3^3 = 27$ fits and $3^4 = 81$ does not, no center there can be above level 3.

![27 segments grouped by threes into nine, three and one](memoWX_040_definitionAboutDefinition/f8-nesting.png)

**Figure 8.** The fewest segments that a center of level 3 can have.

Three things remain open, and the standard says where each one sits.

Line 3 needs the word completed. Memo 023 calls a movement completed when the first center of the next movement has closed, and marks this as a choice to be confirmed [8]. Nothing above level 1 is grounded until it is, so it should be settled before the upgrade is discussed again.

Line 4 needs one grouping. Lesson 54 divides one chart in two legal ways and gets two centers with different edges [1, L54:61] [1, L54:65]. The upgrade is not sharp until one grouping is chosen.

A center could also be limited to fewer than nine pieces. This looks only at the center's own pieces, so it is grounded, and it is a real choice. Lesson 33 uses such a limit, while the same-level decomposition of lesson 38 needs no extension at all [1, L38:24]. Memo 022 sets no limit, and Sid has decided to leave it so for now.

### Explaining It to a Person

The rule is written for the reader who checks. A reader who meets the term for the first time needs another order:

1. Say what the term is for.
2. Show one worked example with numbers. Beginners learn more from a studied solution than from solving, since they have fewer things to hold in mind at once [31].
3. Give the rule, one condition at a time.
4. Show a case that fails each condition and only that condition, as in Figure 6. What never varies is not noticed [32].
5. Move from the drawn chart to the symbols, not the other way [33].
6. Ask the reader to judge a new case and to say which condition decided it.

The sixth step tests the definition as much as the reader. If a careful person gets it wrong and can point to the sentence that led there, the sentence is at fault. When an expert says a thing is obvious, a condition is missing.

### What the Standard Leaves Out

The check of faithfulness is the weakest part. Two people who share the same mistaken idea can agree on a list of cases, and the definition will pass while the idea is missed. Fixing the list before the rule and taking each case from a named source reduces the risk and does not remove it.

The standard has been applied in full to one term, the one-level center, and there only by reading. It has not been tried on divergence, where the difficulty is a measure and not a border. A good definition is still not always a useful one in trading. Only the later claims and their tests can show that.

### The Checklist

A definition is ready once each line can be answered yes:

1. The purpose, the kind and the domain are written down.
2. Every term used is primitive or defined earlier, and every recursion goes down to a base.
3. Ties, degenerate cases, the first bar and the last bar have an answer.
4. A choice among several legal answers is stated in the definition.
5. No sentence claims what will happen next.
6. The case list was agreed before the rule, and every case comes out as listed.
7. A second person or program got the same result from the words alone.
8. Each condition has a case that would change without it.

We have proposed a standard for definitions that rests on five conditions. We started with the terms that already work, where the idea, the rule and the test are nearly one sentence, and looked at what is lost as they move apart. A good definition rests on earlier terms, gives one answer in every case, claims nothing, agrees with the cases it was made for, and can be decided from the bars that exist. The step from the rule to the test can be proved, but the step from the idea to the rule can only be tested, so the cases are written down before the rule. By this standard the upgrade is not part of the center. It is an event between two centers, and it can be defined once a completed movement type is.

## References

`L35:14` means lesson 35, line 14 of the local copy. The lesson lines were read again for this memo. References 12 to 29 and 31 to 33 are carried over from memo 039, where several classics were read through the encyclopedia entries and papers named here, accessed on December 23, 2026.

1. 缠中说禅. 《教你炒股票》, lessons 1–108, local copy with editor's notes. [references/chan_theory/](../../references/chan_theory/)
2. memoWX_038_zhongshuGapAnalysis. [memoWX_038_zhongshuGapAnalysis.md](memoWX_038_zhongshuGapAnalysis.md)
3. memoWX_022_Chan_zhongshu. [memoWX_022_Chan_zhongshu.md](memoWX_022_Chan_zhongshu.md)
4. memoWX_015_Chan_mergedkline. [memoWX_015_Chan_mergedkline.md](memoWX_015_Chan_mergedkline.md)
5. memoWX_019_Chan_fenxing. [memoWX_019_Chan_fenxing.md](memoWX_019_Chan_fenxing.md)
6. memoWX_029_Chan_bi. [memoWX_029_Chan_bi.md](memoWX_029_Chan_bi.md)
7. memoWX_030_Chan_xianduan. [memoWX_030_Chan_xianduan.md](memoWX_030_Chan_xianduan.md)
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
