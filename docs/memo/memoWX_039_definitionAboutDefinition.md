# A Definition about the Definition

## 000 — Scope

A standard for definitions would allow every definition in this project to be judged without arguing from taste. TDS has definitions for bars, strokes, segments, centers and movement types, and each was argued on its own terms. When two of us disagree about a center 中枢, we have no agreed way to tell whether the definition is wrong, unfinished, or sound but not to our liking. We propose a standard that a definition either meets or fails, and a method for reaching it.

The standard starts from the definitions that already work in section 001. Section 002 scans Chan theory 缠论 for the kinds of things it defines. Section 003 compares how philosophy, mathematics, semantics and algorithms treat a definition, and builds one framework from them. Section 004 states what a good definition is, and section 005 gives the method and runs it once on the center.

The subject is the definition itself. The center and its upgrade 升级 are the test case, and no earlier memo is changed by this one. What sections 003 to 005 propose is not yet a decision.

## 001 — The Ideal We Already Have

The first terms of the theory are close to ideal. Merged bars 合并, strokes 笔 and segments 线段 can be explained to a person in a few minutes, and a program that follows the same words gets the same drawing. The distance between the definition and the algorithm is small, so a dispute can be settled by looking at the bars.

| Term | What the rule looks at | What ends the search | What still had to be chosen |
|---|---|---|---|
| Merged bar [1] | two neighbouring bars and the direction before them | no neighbour contains another | the direction at the very start of a chart |
| Fractal 分型 [2] | three neighbouring merged bars | the third bar | nothing |
| Stroke [3] | a top fractal, a bottom fractal and the bars between them | six conditions hold | the minimum distance, strong or weak |
| Segment [4] | at least three strokes and the segment after them | the next segment breaks this one | the end price condition, strong or weak |

Four properties make them work. The rule looks at a finite number of neighbours, uses only terms from the rows above it, and says when to stop. Each open choice is named and given a switch, so two people who disagree can say which switch they disagree about.

The terms still fall short in one place. The six conditions decide whether one stroke is legal, but a chart usually has many legal chains of strokes. The program picks one of them, taking the earliest start, then the latest end, then the most strokes [3]. For segments it takes the most confirmed segments, then the latest end [4]. The lessons claim that both divisions are unique [5, L77:59] [5, L77:99], while our own memos do not claim that the selected chain is the author's.

A stroke is defined in section 001 of its memo, but the strokes of a chart are defined only in the algorithm. A selection rule changes what the words refer to, so it belongs in the definition.

## 002 — A Scan of Chan Theory

### The Frame

Chan theory is a theory of classification. Its author holds that price cannot be predicted, but that the possible structures can be sorted into classes with clear borders, and the trader lets the market choose among them [5, L45:28]. A class is nothing more than its border, so a theory of this kind stands or falls with its definitions.

Five commitments in the lessons carry the rest.

1. The geometry comes first. Strokes, segments, centers and movement types 走势类型 need no assumption about the market, while anything that compares strength does [5, L72:39] [5, L72:47].
2. The objects are built by recursion. Center and movement type depend on each other, the author says himself that this would be a circular definition, and he breaks the circle with the level 级别 [5, L35:14].
3. The recursion has a replaceable start. One function builds the lowest level, another function repeats above it, and any start will do as long as it divides the chart in one way only [5, L84:63] [5, L84:65].
4. The objects are there to be found. The author compares the chart period to a microscope, with the center as the thing seen through it, existing on its own [5, L63:21]. He also calls the level a classification that grows out of his rules [5, L84:71].
5. Several readings 多义性 are not vagueness 含糊性. A good decomposition must still give one answer under its own rule [5, L38:20].

The fourth commitment looks like a contradiction and is not one. The rules are chosen, but once they are chosen, whether a given chart contains a center is a fact that no one gets to choose. The fifth is the author's own standard for a good definition, and section 004 takes it over.

### The Kinds

The lessons use the word "definition" for things of different kinds. They need to be sorted before they are judged, since a principle is not a bad definition but no definition at all.

| Kind | What it does | In the lessons |
|---|---|---|
| Primitive | is taken as given | price, time, bar K线 |
| Object | says what counts as one of these | merged bar, fractal, stroke, segment, center, movement type |
| Index | says which step of the construction | level |
| Relation or event | says how objects stand or change | inclusion 包含, extension 延伸, new center 新生, expansion 扩展, upgrade 升级 |
| Principle | claims something about all objects | every movement type must end 走势终完美 [5, L17:29] |
| Measure | assigns a size | strength 力度 |
| Judgement | compares measures inside a structure | divergence 背驰 |
| Derived point | names a place given all of the above | the three kinds of buy and sell point 买卖点 [5, L101:22] |

### The State of the Terms

| Term | Built from | State on 2026-12-23 |
|---|---|---|
| Merged bar to segment | the row before each | defined and implemented |
| Center, one level | segments | version one defined and implemented [6]; differences from the lessons listed in memo 038 [7] |
| Movement type, one level | centers | version zero settled; which segments make the outer range, and when a movement is completed 完成, are open [8] |
| Center, higher levels | completed movement types | not defined in TDS |
| Expansion | two centers whose outer ranges touch | provisional [8] |
| Upgrade | a center extended to nine pieces | not in the definition of the center [7] |
| Divergence | movement type, strength | version zero proposed; the measure is provisional [9] |
| Buy and sell points | center, divergence | defined in KWX 013 [10]; WX 025 is still empty [11] |

The trouble is not spread evenly. The terms near the bars are settled, most terms from the center upward are not, and three words account for most of it.

The first word is completed 完成. The recursion feeds on completed pieces. For a segment the lessons define the end exactly [5, L67:30] [5, L67:34], but for a movement type lesson 18 says only that completion is obvious on the lower chart [5, L18:24]. A reader who doesn't find it obvious has nothing to check.

The second word is strength 力度, and every divergence rests on it. Lesson 24 offers MACD as a convenient aid that is not absolutely exact [5, L24:14], and a reply says that an exact definition exists and needs measure theory, without giving it [5, L29:331].

The third word is upgrade 升级. Lesson 20 says that extension can never make a larger center [5, L20:50], and lesson 33 says that nine pieces do [5, L33:16]. A reply in lesson 32 reconciles them for a price that doesn't move at all [5, L32:128], but it does not say whether the rule is part of what a center is.

## 003 — Four Accounts of a Definition

### Philosophy

Although the oldest account of a definition, that it states what a thing is, is easy to give, it is much less easy to apply. Aristotle calls a definition an account that signifies the essence, given by the genus to which a thing belongs and the difference that sets it apart [12]. He also lists the ways in which it may go wrong: it may fail to apply to everything the term covers, put the thing in the wrong genus, cover other things as well, miss the essence, or be badly expressed, either through obscurity or through superfluous matter [13]. It must, moreover, be given through terms that are prior and more intelligible, and it fails if the term itself is used [14].

The difficulty, of course, is that there appears to be no agreed way of checking an ‘essence’. Later writers therefore divided the question, so that a real definition tries to say what the thing is while a nominal one says only what the word is to mean [15]. Pascal allows geometry only the second kind, which is free, but binds it with two rules, that no obscure term should be left undefined and that only terms perfectly known or already explained should be used in defining others [16]. He adds that the regress must stop somewhere, at words so clear that nothing clearer could explain them [17].

While a free definition undoubtedly cannot be false, it can still be useless. Carnap's answer is explication, in which an inexact concept already in use is replaced by an exact one that must stay similar to the old, be exact, be fruitful and be as simple as the other requirements allow [18]. Such a replacement respects some central uses of a term and stipulates the others [15]. It seems reasonable to regard the definitions in TDS as being of this kind, since the lessons already use the word ‘center’, so that we are not free, but their usage has gaps, so that some choice cannot be avoided.

Some words, however, resist any single condition. Wittgenstein finds no feature common to everything called a game, only a network of similarities, but remarks that a boundary can be drawn even though none has been drawn so far [19]. Since the drawing of such a boundary is an act with a purpose, it is argued here that a definition should say what it was drawn for.

### Mathematics

Mathematics shows how definitions can hold up a whole system, although it took several repairs to reach that position. The first concerned the start. Euclid opens with "a point is that which has no part", whereas Hilbert leaves point, line and plane undefined and lets the axioms say how they stand to one another [20]. Since a system has primitives whether or not it lists them, it seems better that they should be listed.

The next two repairs replaced a picture by a condition. Cauchy described a limit in words, as values that approach a fixed value, but worked with it in inequalities. Lagrange had already used such inequalities in proofs about the derivative, and Cauchy defined the derivative precisely so as to satisfy them [21], so that the use came before the definition rather than after it. In much the same way, although everyone could see that a line has no holes, Dedekind stated continuity by cuts of the rational numbers in order that proofs should not lean on what was only seen [22].

The fourth and fifth repairs concern definitions that refer back to themselves, and are probably those that matter most here. Dedekind also gave a justification of definition by recursion [22]. An equation such as f(x) = f(x) has the look of a definition but determines nothing, whereas a base case together with a step from smaller to larger values determines exactly one function [23]. Naive set theory allowed any property to define a set, and was broken by Russell's set of all sets that are not members of themselves; the repair was to build sets in stages, each from the sets of earlier stages [24]. Although each word in Russell's condition was clear, the condition as a whole defined nothing, since it reached for a totality that included the thing being defined. Lesson 35 appears to make the same repair for Chan theory, in that its levels serve as stages [5, L35:14].

The last repair is one in which the proofs correct the words. Lakatos follows the word ‘polyhedron’ through a series of counterexamples, each of which forces a change either in the definition or in the claim [25]. The case of the prime number is perhaps more instructive. In school a prime is a number divided only by 1 and itself, while in algebra the property that matters is that a prime dividing a product must divide one of its factors, and the most significant facts about primes turn out to depend upon the latter [26]. Although both conditions pick out the same whole numbers, the second does more work.

### Semantics

A word has the things to which it applies, and it also has the way in which it picks them out, which Frege calls its sense, and in which the mode of presentation is contained [27]. Two rules may therefore pick out the same cases by different routes, and two rules that have agreed on every chart so far may still part on the next one. Agreement on drawings is not agreement on meaning.

A definition can be held to three grades of fit, agreeing with usage in all actual cases, in all possible cases, or in sense as well [15]. Testing on data can reach only the first of these, while the second needs either an argument or a constructed counterexample, which is why memo 038 built price paths that no data set had supplied [7].

Two faults that are easily confused need to be kept apart. An ambiguous word has several meanings, and is repaired by naming one of them, whereas a vague word has borderline cases that no inquiry can settle [28]. The ‘several readings’ of a chart appear to be an instance of the first fault, or of no fault at all once the level and the grouping have been named, while ‘obvious on the lower chart’ is an instance of the second. Frege asks that a definition "unambiguously determine, as regards any object, whether or not it falls under the concept" [29], although for present purposes it is probably enough to ask this over the domain in question. A center need not be defined for a piece of music, but it must be defined for a return that stops exactly on the edge.

The logic of definitions adds two further conditions, that it should be possible to remove the term again by putting its definition in its place, and that the definition should prove nothing new about the old terms [15]. The second is easily violated, since if ‘price returns to the center’ were written into the definition of divergence, the claim would become true by wording and no chart could ever test it. Memo 024 keeps this result out of its definition for the same reason [9].

### Algorithms

While a definition answers what, an algorithm answers how, being a finite list of exact instructions that can be carried out without insight or ingenuity [30]. In computing the two are tied by correctness: a specification says what counts as right, and a program is judged against it rather than the other way round [31]. If the only statement of a rule is the program itself, the program cannot be wrong, since nothing is left with which to compare it.

It cannot be assumed that a sharp condition is also a computable one: that a given program eventually stops is a sharp condition, but no procedure decides it for every program. A definition may thus be perfect for mathematics and yet be of no use at a screen, where the bars after today are missing. For our purposes a condition must either be decidable from the bars that exist, or say that it is not decided yet.

The best known definition in computing also shows where proof ends. Turing and others replaced the informal idea of effective calculation by exact machines, and although all the exact versions proposed turned out to pick out the same functions, Post still warned that to call the identification a definition hides the need for its continual verification [30]. Later work proves it from postulates about algorithms [32], but this moves the question to whether the postulates are right rather than removing it. It seems, then, that the step from an idea to an exact rule can be tested but cannot be proved.

### Teaching

Teaching does not offer a fifth account of what a definition is, but it does show what reaches the reader, and a definition that is right on paper may still fail there. Tall and Vinner separate the concept definition, a form of words, from the concept image, that is, everything the word calls up in a person's mind [33]. Edwards and Ward found students who could state a definition and explain it, and who then reasoned from the image instead [34]. It might therefore be expected that a person who knows 缠论 well will have the strongest image, and that it will have been formed by examples other than ours. Two people could then agree on every word of the center and still see different boxes.

What appears to correct the image is contrast, since examples alone leave the border unclear, and each condition needs a non-example that lacks only that condition [35]. The definition should carry these cases with it.

### The Framework

Although the four accounts might appear to be rivals, it is argued here that they do not compete, since each looks at a different part of the same thing. What each asks for, and what each must leave to the others, is set out below.

| Account | What it asks for | What it counts as failure | What it cannot settle |
|---|---|---|---|
| Philosophy | the thing, its kind and the reason to name it | the wrong kind, no purpose | whether a given case is in or out |
| Mathematics | terms that rest on earlier terms | a circle, an empty term | whether the term is the one we meant |
| Semantics | one meaning and a sharp border | ambiguity, vagueness, hidden claims | whether anyone can carry out the test |
| Algorithms | a finite test with one result | no end, no answer, a wrong answer | whether the rule was worth testing |

It is therefore proposed that every definition should be written in three forms that stand on one ground. The **idea** says what the term is for, in one or two sentences, with cases that are clearly in and cases that are clearly out. The **rule** is the condition that decides which things in the domain fall under the term, and the **test** is a finite procedure that applies the rule to the bars that exist. The **ground** is the list of terms used by the rule, each of them primitive or defined before.

![The idea, the rule and the test, joined by faithfulness and correctness, on the ground of earlier terms](memoWX_039_definitionAboutDefinition/f1-framework.png)

**Figure 1.** One definition in three forms. The left joint is tested by cases. The right joint can be proved.

Note that the two joints are different in nature. Between the rule and the test stands correctness, which can be proved, or at least checked against an independent program. Between the idea and the rule stands faithfulness, which a single case can refute but no proof can establish. Most of our arguments about the center appear to have been about the left joint, while most of our work went into the right one.

The framework also seems to account for what was found in section 001. For a merged bar the idea, the rule and the test are nearly the same sentence, so that neither joint has room to slip, whereas for the center the three are much further apart. In the case of divergence the rule contains a word, strength, that as yet has no ground.

## 004 — What a Good Definition Is

> **Definition.** A definition is a rule that fixes the use of one new term over a stated domain, using only terms that are primitive or already defined.
>
> **Good definition.** A definition is good if it is grounded, sharp, conservative, faithful and testable.

Each of the five conditions either holds or fails, and none can be traded for another.

| Condition | It holds if | One way to fail it | Account |
|---|---|---|---|
| Grounded | every term in the rule is primitive or defined earlier, and every recursion goes down to a base | a center explained by the larger center it will become | mathematics |
| Sharp | every case in the domain gets exactly one answer, ties and degenerate cases included | no rule for a return that touches the edge | semantics |
| Conservative | the rule only names, and every claim about the thing is stated and tested elsewhere | "divergence is where price turns back" | semantics |
| Faithful | every case on the written list, in or out, comes out as listed | a rule for the center under which no chart ever has a trend | philosophy |
| Testable | a finite procedure on the bars that exist answers yes, no or not yet | "completed" with no sign by which to know it | algorithms |

Without a written list, faithful would be a matter of taste, so we make it hold or fail by fixing the cases before the rule. If a new case appears that the list did not foresee, the list is extended by a decision and the definition is judged again.

"Not yet" is an answer. A center is often still open at the last bar, and a definition that says so is sharp as long as it also says what would close the center.

If several definitions of one term meet all five conditions, we take the more fruitful one, on which more of the later terms and claims can rest, and between equals the simpler one. These two are compared by degree, and neither can save a definition that fails a condition. A simple definition that is vague is only a short one.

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

A standard that failed its own conditions would be of little use. This one is grounded in a few words taken as primitive, which are term, rule, domain, case and procedure. It is sharp once the case list is written, and not before. It is conservative, since it makes no claim that a good definition makes money or that a bad one loses it. It is faithful to the cases we started from, since the fractal passes and a movement type whose completion is only obvious fails. It is testable by the checklist in section 005, but a person still has to write the list of cases.

## 005 — How to Get a Good Definition

### The Method

1. State the purpose in one sentence that says what could not be done without the term.
2. Collect the cases before the rule. Write down some that are clearly in, some that are clearly out, and the disputed ones, each with its source.
3. Name the kind from section 002 and the domain. If it turns out to be a claim or an event, stop and move it.
4. List every term the idea uses and trace each one down to the primitives. Define a missing term first.
5. Write the rule, including ties, degenerate cases, the start of the chart, the last bar, and the choice among several legal answers.
6. Take each condition away in turn and look for a case that changes. If none can be found or built, the condition is superfluous.
7. Write the test from the rule, have a second person or program apply the rule without seeing the first result, and compare. A difference is a fault in the rule or in one of the two, and it must be traced.
8. Run the case list. Record the version, each choice made, and what each choice rejects.

The order matters most in steps 2 and 3. Once a rule exists, the cases it handles well come to mind first. Most definitions are not preconceived, but are the finishing touch of an activity of organizing [36], so the work will return from step 7 to step 5 several times.

### The Center as a Test Case

The purpose of a center is to fix the price range the market keeps coming back to, so that leaving it can be recognized. It is an object, and memo 022 defines it at one level, from completed segments, with the core fixed by the first three [6].

Three cases that differ only in the last price show the border.

![Three price paths that differ only in the last price, 14, 10 and 8](memoWX_039_definitionAboutDefinition/f2-cases.png)

**Figure 2.** One condition, varied alone. Left, the three segments share 10 to 14, a center. Middle, they share only the price 10, and memo 022 decides that this counts. Right, they share nothing.

| Condition | Memo 022, one level | Why |
|---|---|---|
| Grounded | holds | it uses segments, prices and time |
| Sharp | holds | touching counts as a return, zero height is allowed, the earliest three segments are taken |
| Conservative | holds | it makes no claim about what follows |
| Faithful | open | memo 038 lists the cases where it and the lessons differ, and the list of cases it must meet has not been agreed |
| Testable | holds | implemented, with open centers reported as open |

The table is our reading of memo 022, not a new test of it. What is needed is a case list, not a general repair, and the list is a decision for Sid and KWX.

### The Upgrade

The harder problem is whether growing into a larger center is part of what a center is. The standard gives an answer.

If the definition of a center at level n includes what it becomes at level n+1, it uses a term from above. That term in turn includes what it becomes at level n+2, and the chain never reaches a base. A recursion that goes down stops at the segments, but one that goes up has nowhere to stop. Such a definition is not grounded, and no choice of the number nine repairs it.

![Definitions that look down reach the segments; a definition that looks up never ends](memoWX_039_definitionAboutDefinition/f3-levels.png)

**Figure 3.** The direction of a definition. Left, each term rests on the one below. Right, the upgrade written into the center.

The upgrade itself is sound once it is put where it belongs. We propose this order.

1. **Unit of level 0.** A completed segment.
2. **Center of level n, for n of 1 or more.** The price range shared by three consecutive completed units of level n−1, with the choice of the three and the end of the center given by a rule such as that of memo 022.
3. **Unit of level n.** A movement type whose largest centers are of level n [5, L35:20]. It serves the next level once it is completed.
4. **Upgrade.** The event in which the units of one center of level n, regrouped by a stated rule, form a center of level n+1.

Lines 2 and 3 take turns, and each turn uses only what the turn before it has built. The upgrade comes last, as a relation between two things that are already defined, so it adds no new kind of center.

The nesting is also finite on any chart. A center of level n contains at least $3^n$ segments, since each level needs three separate units of the level below. A chart of N segments has no center above level $\log_3 N$. The sample in memo 036 has 53 segments under the strong settings [37], and $3^3 = 27$ fits while $3^4 = 81$ does not, so level 3 is the ceiling there. The definition has no top level, but every chart has one.

Three things remain open, and the standard says where each one sits.

Line 3 needs the word completed, and memo 023 has not settled it. Without it nothing above level 1 is grounded, so it should be defined before the upgrade is discussed again.

Line 4 needs one grouping. Lesson 54 gives two legal groupings of one chart with different edges [5, L54:61] [5, L54:65]. Until one of them is chosen, the upgrade is not sharp.

A center could be required to have fewer than nine units. This limit looks only at the center's own units, so it is grounded, and it is a real choice between the reading of lesson 33 and the same-level decomposition of lesson 38, which needs no extension at all [5, L38:24]. Memo 022 sets no limit, and Sid has decided to leave it so for now.

### Explaining It to a Person

The rule is written for the last reader, the one who checks, but the first reader needs another order.

1. Say what the term is for.
2. Show one worked example with numbers. Beginners learn more from a studied solution than from solving, since fewer things must be held in mind at once [38].
3. Give the rule, one condition at a time. Material whose parts all depend on each other is easier when the parts are first met separately [38].
4. Show a non-example for each condition, changed in that condition only, as in Figure 2. There is no discernment without variation [39].
5. Move from the drawn chart to the symbols, not the other way. A review of teaching studies argues for starting concrete and fading to the abstract over using either alone [40].
6. Ask the reader to judge a new case and to say which condition decided it.

The sixth step tests the definition as much as the reader. If a careful person gives the wrong answer and can point to the sentence that led there, the sentence is at fault. One person's clear mental image is another person's intimidation [41]. When an expert says a thing is obvious, a condition is missing.

### What the Standard Leaves Out

The present standard is obviously limited by the way in which it was reached. It was drawn largely from terms near the bars, which are the easiest to define, and it has so far been applied in full only to the one-level center, and there by reading memo 022 rather than by testing it again. Whether the same five conditions will serve equally well for divergence, where the difficulty lies in a measure rather than in a border, remains to be seen.

There is little doubt that the check of faithfulness is the weakest part of the account. A list of cases can be agreed by two people who share the same mistaken image, and in that event the definition would pass while the idea was missed. Fixing the list before the rule, and taking each case from a named source, might be expected to reduce this risk, although it is difficult to see how any standard could remove it. It should also be remembered that a good definition is not necessarily a useful one in trading, which only the later claims and their tests can show.

It may be that further conditions will be needed as the higher levels are defined. The most informative next step would probably be to agree the case list for the center, and then to attempt a definition of a completed movement type, since it is there that the standard seems most likely to be found wanting.

### The Checklist

A definition is ready once each line can be answered yes.

1. The purpose, the kind and the domain are written down.
2. Every term used is primitive or defined earlier, and every recursion goes down to a base.
3. Ties, degenerate cases, the first bar and the last bar have an answer.
4. A choice among several legal answers is stated in the definition.
5. No sentence claims what will happen next.
6. The case list was agreed before the rule, and every case comes out as listed.
7. A second person or program got the same result from the words alone.
8. Each condition has a case that would change without it.

We have proposed a standard for definitions that rests on five conditions. We started from the terms that already work, where the idea, the rule and the test are nearly one sentence, and followed what is lost as they move apart. A good definition rests on earlier terms, gives one answer in every case, claims nothing, agrees with the cases it was made for, and can be decided from the bars that exist. The step from the rule to the test can be proved, but the step from the idea to the rule can only be tested, so the cases must be written down before the rule. By this standard the upgrade is not part of the center. It is an event between two centers that can be defined once a completed movement type is.

## References

The philosophical classics were read in translation, and several through the encyclopedia entries and papers named here. All web sources were accessed on December 23, 2026. `L35:14` means lesson 35, line 14 of the local copy.

1. memoWX_015_Chan_mergedkline. [memoWX_015_Chan_mergedkline.md](memoWX_015_Chan_mergedkline.md)
2. memoWX_019_Chan_fenxing. [memoWX_019_Chan_fenxing.md](memoWX_019_Chan_fenxing.md)
3. memoWX_029_Chan_bi. [memoWX_029_Chan_bi.md](memoWX_029_Chan_bi.md)
4. memoWX_030_Chan_xianduan. [memoWX_030_Chan_xianduan.md](memoWX_030_Chan_xianduan.md)
5. 缠中说禅. 《教你炒股票》, lessons 1–108, local copy with editor's notes. [references/chan_theory/](../../references/chan_theory/)
6. memoWX_022_Chan_zhongshu. [memoWX_022_Chan_zhongshu.md](memoWX_022_Chan_zhongshu.md)
7. memoWX_038_zhongshuGapAnalysis. [memoWX_038_zhongshuGapAnalysis.md](memoWX_038_zhongshuGapAnalysis.md)
8. memoWX_023_Chan_zoushi. [memoWX_023_Chan_zoushi.md](memoWX_023_Chan_zoushi.md)
9. memoWX_024_Chan_beichi. [memoWX_024_Chan_beichi.md](memoWX_024_Chan_beichi.md)
10. memoKWX_013_Chan_buysellpoint. [memoKWX_013_Chan_buysellpoint.md](memoKWX_013_Chan_buysellpoint.md)
11. memoWX_025_Chan_buysellpoint. [memoWX_025_Chan_buysellpoint.md](memoWX_025_Chan_buysellpoint.md)
12. Aristotle. Texts on definition: *Topics* I.5 and VI.4, *Posterior Analytics* II.3 and II.7. Selected by Cohen SM, University of Washington. [DefinitionTexts.pdf](https://staff.washington.edu/smcohen/433/DefinitionTexts.pdf)
13. Aristotle. *Topics*, Book VI, Part 1. [logoslibrary.org](https://logoslibrary.org/aristotle/topics/601.html)
14. Aristotle. *Topics*, Book VI, Parts 1–4. [hellenicaworld.com](https://www.hellenicaworld.com/Greece/Literature/Aristotelis/en/Topics6.html)
15. Gupta A, Mackereth S. Definitions. *Stanford Encyclopedia of Philosophy*. Sections 1 and 2. [plato.stanford.edu](https://plato.stanford.edu/entries/definitions/)
16. Pascal B. *The Art of Persuasion*. Harvard Classics, 1909–14. [dhspriory.org](https://dhspriory.org/kenny/PhilTexts/Pascal/minorworks/7.html)
17. Pascal B. *Of the Geometrical Spirit*. Harvard Classics, 1909–14. [dhspriory.org](https://dhspriory.org/kenny/PhilTexts/Pascal/minorworks/9.html)
18. Leitgeb H, Carus A. Rudolf Carnap, supplement on methodology. *Stanford Encyclopedia of Philosophy*. [plato.stanford.edu](https://plato.stanford.edu/entries/carnap/methodology.html)
19. Wittgenstein L. *Philosophical Investigations*, §§66–68, as quoted in Family resemblance. *Wikipedia*. [en.wikipedia.org](https://en.wikipedia.org/wiki/Family_resemblance)
20. Mazur B. Introduction to Axiomatic Reasoning. Harvard University. [PDF](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/a/189/files/2023/01/INTRODUCTION-TO-AXIOMATIC-REASONING.pdf)
21. Grabiner JV. Who gave you the epsilon? Cauchy and the origins of rigorous calculus. *Am Math Mon*. 1983;90(3):185–194. [PDF](https://www.matharticles.com/ma/ma002.pdf)
22. Reck E. Dedekind's contributions to the foundations of mathematics. *Stanford Encyclopedia of Philosophy*. [plato.stanford.edu](https://plato.stanford.edu/entries/dedekind-foundations/)
23. Dean W, Naibo A. Recursive functions. *Stanford Encyclopedia of Philosophy*. [plato.stanford.edu](https://plato.stanford.edu/entries/recursive-functions/)
24. Holmes MR. Alternative axiomatic set theories. *Stanford Encyclopedia of Philosophy*. Sections 2 and 4. [plato.stanford.edu](https://plato.stanford.edu/entries/settheory-alternative/)
25. Musgrave A, Pigden C. Imre Lakatos. *Stanford Encyclopedia of Philosophy*. Section on *Proofs and Refutations*. [plato.stanford.edu](https://plato.stanford.edu/entries/lakatos/)
26. Tappenden J. Mathematical concepts and definitions. In: Mancosu P, ed. *The Philosophy of Mathematical Practice*. Oxford University Press; 2008. [PDF](https://public.websites.umich.edu/~tappen/mathematical_concepts_and_defs.pdf)
27. Speaks J. Frege's theory of sense. Lecture notes, with quotations from *On Sense and Reference*. [academicweb.nd.edu](https://academicweb.nd.edu/~jspeaks/courses/mcgill/415/frege-sense.html)
28. Sorensen R. Vagueness. *Stanford Encyclopedia of Philosophy*. [plato.stanford.edu](https://plato.stanford.edu/entries/vagueness/)
29. Frege G. *Grundgesetze der Arithmetik* II, §56, as quoted and discussed by Blanchette P. [PDF](https://sites.nd.edu/patricia-blanchette/files/2019/09/Blanchette-12.pdf)
30. Copeland BJ. The Church-Turing thesis. *Stanford Encyclopedia of Philosophy*. [plato.stanford.edu](https://plato.stanford.edu/entries/church-turing/)
31. Angius N, Primiero G, Turner R. The philosophy of computer science. *Stanford Encyclopedia of Philosophy*. Section 2.2. [plato.stanford.edu](https://plato.stanford.edu/entries/computer-science/)
32. Dershowitz N, Gurevich Y. A natural axiomatization of computability and proof of Church's thesis. *Bull Symb Log*. 2008;14(3). [PDF](https://web.eecs.umich.edu/~gurevich/Opera/188.pdf)
33. Tall D, Vinner S. Concept image and concept definition in mathematics with particular reference to limits and continuity. *Educ Stud Math*. 1981;12:151–169. [PDF](http://homepages.math.uic.edu/~bshipley/Tall_David.short.pdf)
34. Edwards BS, Ward MB. Surprises from mathematics education research: student (mis)use of mathematical definitions. *Am Math Mon*. 2004;111(5):411–424. [PDF](https://people.wou.edu/~wardm/FromMonthlyMay2004.pdf)
35. Johnson KR, Bulla AJ. Creating the components for teaching concepts. *Behav Anal Pract*. 2021. [PMC8458507](https://pmc.ncbi.nlm.nih.gov/articles/PMC8458507/)
36. de Villiers M. To teach definitions in geometry or teach to define? 1998. Quoting Freudenthal H. [PDF](http://academic.sun.ac.za/mathed/174/MichaelDefining.pdf)
37. memoWX_036_ChanTheoryOverview, section 012. [memoWX_036_ChanTheoryOverview.md](memoWX_036_ChanTheoryOverview.md)
38. Sweller J. Cognitive load theory. In: *Psychology of Learning and Motivation*. Vol 55. 2011. [PDF](https://www.emrahakman.com/wp-content/uploads/2024/10/Cognitive-Load-Sweller-2011.pdf)
39. Leung A. Variation and mathematics pedagogy, on Marton's theory of variation. [ERIC ED573288](https://files.eric.ed.gov/fulltext/ED573288.pdf)
40. Fyfe ER, McNeil NM, Son JY, Goldstone RL. Concreteness fading in mathematics and science instruction: a systematic review. *Educ Psychol Rev*. 2014. Abstract. [ERIC EJ1036777](https://eric.ed.gov/?id=EJ1036777)
41. Thurston WP. On proof and progress in mathematics. *Bull Am Math Soc*. 1994. [arXiv:math/9404236](https://arxiv.org/abs/math/9404236)
