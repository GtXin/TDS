# A Definition about the Definition

## 000 — Scope

A document that says what a good definition is would let us judge every other definition in this project by one standard. TDS has definitions for bars, strokes, segments, centers and movement types, and each was argued on its own terms. When two of us disagree about a center 中枢, we have no agreed way to tell whether the definition is wrong, unfinished, or fine but not to our taste. We propose a standard that a definition either meets or fails, and a method for reaching it.

The memo takes six steps. This section sets the scope. Section 001 looks at the definitions that already work. Section 002 scans the whole of Chan theory 缠论 for the kinds of things it defines. Section 003 compares how philosophy, mathematics, semantics and algorithms treat a definition, and builds one framework from them. Section 004 states what a good definition is. Section 005 gives the method and runs it once on the center.

The subject is the definition itself. The center and its upgrade 升级 appear as the test case, and no earlier memo is changed by this one. Everything in sections 003 to 005 that begins with "we propose" is a proposal, not a decision.

## 001 — The Ideal We Already Have

The first terms of the theory are close to ideal. Merged bars 合并, strokes 笔 and segments 线段 can be explained to a person in a few minutes, and a program that follows the same words gets the same drawing. The distance between the definition and the algorithm is small, so a dispute can be settled by looking at the bars.

| Term | What the rule looks at | What ends the search | What still had to be chosen |
|---|---|---|---|
| Merged bar [1] | two neighbouring bars and the direction before them | no neighbour contains another | the direction at the very start of a chart |
| Fractal 分型 [2] | three neighbouring merged bars | the third bar | nothing |
| Stroke [3] | a top fractal, a bottom fractal and the bars between them | six conditions hold | the minimum distance, strong or weak |
| Segment [4] | at least three strokes and the segment after them | the next segment breaks this one | the end price condition, strong or weak |

Four properties make them work. The rule looks at a finite number of neighbours. It uses only terms from the rows above it. It says when to stop. Each open choice is named and given a switch, so two people who disagree can say which switch they disagree about.

The terms are close to ideal, but not all the way there. The six conditions decide whether one stroke is legal, and a chart usually has many legal chains of strokes. The program picks one, taking the earliest start, then the latest end, then the most strokes [3]. For segments it takes the most confirmed segments, then the latest end [4]. The lessons claim that both divisions are unique [5, L77:59] [5, L77:99], while our own memos do not claim that the selected chain is the author's. "A stroke" is defined in section 001 of its memo, but "the strokes of this chart" is defined only in the algorithm. A selection rule changes what the words refer to, so it belongs in the definition.

## 002 — A Scan of Chan Theory

### The Frame

Chan theory is a theory of classification. The author holds that price cannot be predicted, but that the possible structures can be sorted into classes with clear borders, and the trader lets the market choose among them [5, L45:28]. A theory of this kind stands or falls with its definitions, since a class is nothing more than its border.

The scan of the lessons gives five commitments that carry the rest.

1. The geometry comes first. Strokes, segments, centers and movement types 走势类型 need no assumption about the market, while anything that compares strength does [5, L72:39] [5, L72:47].
2. The objects are built by recursion. Center and movement type depend on each other, the author says himself that this would be a circular definition, and he breaks the circle with the level 级别 [5, L35:14].
3. The recursion has a replaceable start. One function builds the lowest level, another function repeats above it, and any start will do as long as it divides the chart in one way only [5, L84:63] [5, L84:65].
4. The objects are there to be found. The author compares the chart period to a microscope, with the center as the thing seen through it, existing on its own [5, L63:21]. He also calls the level a classification that grows out of his rules [5, L84:71].
5. Several readings 多义性 are not vagueness 含糊性. A good decomposition must still give one answer under its own rule [5, L38:20].

The fourth commitment looks like a contradiction and is not one. The rules are chosen. Once they are chosen, whether a given chart contains a center is a fact that no one gets to choose. The fifth is a standard for good definitions stated by the author, and section 004 takes it over.

### The Kinds

The lessons use the word "definition" for things of different kinds. Sorting them comes before judging them, since a principle is not a bad definition, it is not a definition at all.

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

The scan finds that the trouble is not spread evenly. The terms near the bars are settled and most terms from the center upward are not, and three words account for most of it.

- **Completed 完成.** The recursion feeds on completed pieces. For a segment the lessons define the end exactly [5, L67:30] [5, L67:34]. For a movement type, lesson 18 says that completion is obvious on the lower chart [5, L18:24]. That is not a definition.
- **Strength 力度.** Every divergence rests on it. Lesson 24 offers MACD as a convenient aid that is not absolutely exact [5, L24:14], and a reply says that an exact definition exists and needs measure theory, without giving it [5, L29:331].
- **Upgrade 升级.** Lesson 20 says that extension can never make a larger center [5, L20:50]. Lesson 33 says that nine pieces do [5, L33:16]. A reply in lesson 32 reconciles them for a price that doesn't move at all [5, L32:128], but it does not say whether the rule is part of what a center is.

## 003 — Four Accounts of a Definition

### Philosophy

The oldest account says that a definition states what a thing is. Aristotle calls it an account that signifies the essence, given by the genus a thing belongs to and the difference that sets it apart [12]. He also lists how it goes wrong. It fails to apply to everything the term covers, it puts the thing in the wrong genus, it covers other things too, it misses the essence, or it is badly expressed, by being obscure or by carrying superfluous matter [13]. A definition must also be given through terms that are prior and more intelligible, and it fails if the term itself is used [14].

The trouble with essence is that nobody can check it. Later writers split the question. A real definition tries to say what the thing is, and a nominal one says what the word is to mean [15]. Pascal allows geometry only the second kind, which is free, and binds it with two rules. Leave no obscure term undefined, and use in a definition only terms that are perfectly known or already explained [16]. He adds that the regress must stop somewhere, at words so clear that nothing clearer could explain them [17].

A free definition cannot be false, but it can be useless. Carnap closes this gap with explication, which replaces an inexact concept in use by an exact one. The new concept must stay similar to the old, be exact, be fruitful and be as simple as the rest allows [18]. An explication respects some central uses of a term and stipulates the others [15]. This is the kind of definition TDS writes. The lessons already use the word "center", so we are not free, and their usage has gaps, so we have to choose.

Some words resist. Wittgenstein finds no feature common to everything called a game, only a network of similarities, and remarks that a boundary can be drawn though none has been drawn so far [19]. Drawing it is an act with a purpose. A definition of ours should say what it was drawn for.

### Mathematics

Mathematics shows how definitions hold up a whole system, and that it took several repairs to get there.

1. **Start somewhere.** Euclid opens with "a point is that which has no part". Hilbert leaves point, line and plane undefined and lets the axioms say how they stand to one another [20]. A system has primitives whether it lists them or not, so it should list them.
2. **Turn the picture into a condition.** Cauchy described a limit in words, as values that approach a fixed value, and then worked with it in inequalities. Lagrange had already used such inequalities in proofs about the derivative, and Cauchy defined the derivative precisely to satisfy them [21]. The definition came after the use.
3. **Replace what is only seen.** Everyone could see that a line has no holes. Dedekind stated continuity by cuts of the rational numbers, so that proofs would not lean on the picture [22].
4. **Earn the recursion.** Dedekind also gave a justification of definition by recursion [22]. An equation such as f(x) = f(x) looks like a definition and determines nothing, while a base case and a step from smaller to larger values determine exactly one function [23].
5. **Build from below.** Naive set theory let any property define a set, and Russell's set of all sets that are not members of themselves broke it. The repair builds sets in stages, each from the sets of earlier stages [24]. Each word in Russell's condition was clear. The condition still defined nothing, since it reached for a totality that included the thing being defined.
6. **Let the proofs correct the words.** Lakatos follows the word "polyhedron" through a series of counterexamples, each forcing a repair in the definition or in the claim [25]. In school a prime is a number divided only by 1 and itself. In algebra the property that matters is that a prime dividing a product must divide one of its factors, and the most significant facts about primes turn out to depend on it [26]. Both pick out the same numbers. The second one works harder.

The fifth repair is the one Chan theory needs, and lesson 35 already makes it. Levels are stages.

### Semantics

A word has the things it applies to, and it has the way it picks them out. Frege calls the second its sense, in which the mode of presentation is contained [27]. Two rules can pick out the same cases by different routes, and two rules that agree on every chart so far can part on the next one. Agreement on drawings is not agreement on meaning.

A definition is held to three grades of fit. It can agree with usage in all actual cases, in all possible cases, or in sense as well [15]. Testing on data reaches the first grade only. The second needs an argument or a constructed counterexample, which is why memo 038 built price paths that no data set had supplied.

Two faults must be kept apart. An ambiguous word has several meanings, and naming one repairs it. A vague word has borderline cases that no inquiry can settle [28]. "Several readings" of a chart is the first fault, or no fault at all once the level and the grouping are named. "Obvious on the lower chart" is the second. Frege asks that a definition "unambiguously determine, as regards any object, whether or not it falls under the concept" [29]. It is enough to ask this over the domain in question. A center need not be defined for a piece of music, but it must be defined for a return that stops exactly on the edge.

The logic of definitions adds two conditions. A definition should let us remove the term again, by putting its definition in its place, and it should not prove anything new about the old terms [15]. The second is easy to violate. If "price returns to the center" were written into the definition of divergence, the claim would become true by wording, and no chart could ever test it. Memo 024 keeps this result out of the definition for the same reason [9].

### Algorithms

An algorithm is a finite list of exact instructions that can be carried out without insight or ingenuity [30]. It answers how, and a definition answers what. In computing the two are tied by correctness. A specification says what counts as right, and a program is judged against it, never the other way round [31]. Once the only statement of a rule is the program, the program can't be wrong, since nothing is left to compare it with.

Sharp and computable are not the same. "This program eventually stops" is a sharp condition, and no procedure decides it for every program. A definition can be perfect for mathematics and no use at a screen, where the bars after today are missing. For us a condition must be decidable from the bars that exist, or say that it is not decided yet.

The best known definition in computing shows where proof ends. Turing and others replaced the informal idea of effective calculation with exact machines. All the exact versions proposed turned out to pick the same functions, and Post still warned that calling the identification a definition hides the need for its continual verification [30]. Later work proves it from postulates about algorithms [32], which moves the question to whether the postulates are right. The step from an idea to an exact rule can be tested. It cannot be proved.

### Teaching

Teaching is not a fifth account of what a definition is. It shows what reaches the reader, and a definition that is right on paper can still fail there. Tall and Vinner separate the concept definition, a form of words, from the concept image, everything the word calls up in a person's mind [33]. Edwards and Ward found students who could state a definition, explain it, and then reason from the image instead [34]. The person who knows 缠论 well has the strongest image, and it was made by other examples than ours. Two people can agree on every word of the center and still see different boxes.

What sets the image right is contrast. Examples alone leave the border unclear, and each condition needs a non-example that is missing only that condition [35]. The definition should carry these cases with it.

### The Framework

The four accounts do not compete. Each one looks at a different part of the same thing.

| Account | What it asks for | What it counts as failure | What it cannot settle |
|---|---|---|---|
| Philosophy | the thing, its kind and the reason to name it | the wrong kind, no purpose | whether a given case is in or out |
| Mathematics | terms that rest on earlier terms | a circle, an empty term | whether the term is the one we meant |
| Semantics | one meaning and a sharp border | ambiguity, vagueness, hidden claims | whether anyone can carry out the test |
| Algorithms | a finite test with one result | no end, no answer, a wrong answer | whether the rule was worth testing |

We propose to write every definition in three forms that stand on one ground.

- **The idea.** What the term is for, in one or two sentences, with cases that are clearly in and clearly out.
- **The rule.** The condition that decides which things in the domain fall under the term.
- **The test.** A finite procedure that applies the rule to the bars that exist.
- **The ground.** The list of terms the rule uses, each one primitive or defined before.

![The idea, the rule and the test, joined by faithfulness and correctness, on the ground of earlier terms](memoWX_039_definitionAboutDefinition/f1-framework.png)

**Figure 1.** One definition in three forms. The left joint is tested by cases. The right joint can be proved.

The two joints are different in nature. Between the rule and the test stands correctness, which can be proved, or checked against an independent program. Between the idea and the rule stands faithfulness, which one case can refute and no proof can establish. Most of our arguments about the center were about the left joint, while most of our work went into the right one.

The framework explains section 001. For a merged bar the idea, the rule and the test are nearly the same sentence, so neither joint has room to slip. For the center the three are far apart. For divergence the rule contains a word, strength, that has no ground.

## 004 — What a Good Definition Is

> **Definition.** A definition is a rule that fixes the use of one new term over a stated domain, using only terms that are primitive or already defined.
>
> **Good definition.** A definition is good if it is grounded, sharp, conservative, faithful and testable.

The five conditions either hold or fail. None can be traded for another.

| Condition | It holds if | One way to fail it | Account |
|---|---|---|---|
| Grounded | every term in the rule is primitive or defined earlier, and every recursion goes down to a base | a center explained by the larger center it will become | mathematics |
| Sharp | every case in the domain gets exactly one answer, ties and degenerate cases included | no rule for a return that touches the edge | semantics |
| Conservative | the rule only names, and every claim about the thing is stated and tested elsewhere | "divergence is where price turns back" | semantics |
| Faithful | every case on the written list, in or out, comes out as listed | a rule for the center under which no chart ever has a trend | philosophy |
| Testable | a finite procedure on the bars that exist answers yes, no or not yet | "completed" with no sign by which to know it | algorithms |

Faithful would be a matter of taste if the list were not written down. We make it hold or fail by fixing the cases before the rule. When a new case appears that the list did not foresee, the list is extended by a decision, and the definition is judged again.

"Not yet" is an answer. A center is often still open at the last bar. A definition that says so is sharp, as long as it also says what would close the center.

Several definitions of one term can meet all five conditions. We then take the more fruitful one, the one on which more of the later terms and claims can rest, and between equals the simpler one. These two are compared by degree. Neither one can save a definition that fails a condition. A simple definition that is vague is only a short one.

### What a Definition Is Not

Four things are often written into a definition and belong elsewhere.

| What gets written in | Where it belongs |
|---|---|
| what always happens to the thing | a claim, to be proved or tested |
| what the thing turns into | an event, defined after both ends of the change |
| how the program finds it | the test |
| what to do about it | a trading rule |

A choice among several legal answers is different. It changes what the term refers to, so it stays in.

### The Definition Applied to Itself

A standard that failed its own conditions would be of little use. It is grounded in a few words taken as primitive here, which are term, rule, domain, case and procedure. It is sharp once the case list is written, and not before. It is conservative, since it does not claim that a good definition makes money, or that a bad one loses it. It is faithful to the cases we started from, since the fractal passes and a movement type that is "obviously" completed fails. It is testable by the checklist in section 005, but the check of faithfulness needs a person to write the list. No standard removes that step.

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

The order matters most in steps 2 and 3. Once a rule exists, the cases it handles well come to mind first. Freudenthal observes that most definitions are not preconceived, but are the finishing touch of an activity of organizing [36]. Expect to go back from step 7 to step 5 several times.

### The Center as a Test Case

The purpose of a center is to fix the price range the market keeps coming back to, so that leaving it can be recognized. It is an object. Memo 022 defines it at one level, from completed segments, with the core fixed by the first three [6].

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

This is our reading of memo 022, not a new test of it. The definition does not need repair in general. It needs a case list, and that is a decision for Sid and KWX.

### The Upgrade

The upgrade is the harder question, whether growing into a larger center is part of what a center is. The standard gives an answer.

If the definition of a center at level n includes what it becomes at level n+1, it uses a term from above. That term includes what it becomes at level n+2, and the chain never reaches a base. A recursion that goes down stops at the segments. One that goes up has nowhere to stop. Such a definition is not grounded, and no choice of the number nine repairs it.

![Definitions that look down reach the segments; a definition that looks up never ends](memoWX_039_definitionAboutDefinition/f3-levels.png)

**Figure 3.** The direction of a definition. Left, each term rests on the one below. Right, the upgrade written into the center.

The upgrade itself is sound once it is put where it belongs. We propose this order.

1. **Unit of level 0.** A completed segment.
2. **Center of level n, for n of 1 or more.** The price range shared by three consecutive completed units of level n−1, with the choice of the three and the end of the center given by a rule such as that of memo 022.
3. **Unit of level n.** A movement type whose largest centers are of level n [5, L35:20]. It serves the next level once it is completed.
4. **Upgrade.** The event in which the units of one center of level n, regrouped by a stated rule, form a center of level n+1.

Lines 2 and 3 take turns, and each turn uses only what the turn before it has built. The upgrade comes last. It is a relation between two things that are already defined, so it adds no new kind of center.

The nesting is also finite on any chart. A center of level n contains at least $3^n$ segments, since each level needs three separate units of the level below. A chart of N segments has no center above level $\log_3 N$. The sample in memo 036 has 53 segments under the strong settings [37], and $3^3 = 27$ fits while $3^4 = 81$ does not, so level 3 is the ceiling there. The definition has no top level, but every chart has one.

Three things remain open, and the standard says where each one sits.

- **Completed.** Line 3 needs it, and memo 023 has not settled it. Without it nothing above level 1 is grounded. It should be defined before the upgrade is discussed again.
- **The grouping.** Lesson 54 gives two legal groupings of one chart with different edges [5, L54:61] [5, L54:65]. Until one grouping is chosen, the upgrade is not sharp.
- **The limit of nine.** A center could be required to have fewer than nine units. This looks at its own units only, so it is grounded, and it is a real choice between the reading of lesson 33 and the same-level decomposition of lesson 38, which needs no extension at all [5, L38:24]. Memo 022 sets no limit, and Sid has decided to leave it so for now.

### Explaining It to a Person

The rule is written for the last reader, the one who checks. The first reader needs another order.

1. Say what the term is for.
2. Show one worked example with numbers. Beginners learn more from a studied solution than from solving, since fewer things must be held in mind at once [38].
3. Give the rule, one condition at a time. Material whose parts all depend on each other is easier when the parts are first met separately [38].
4. Show a non-example for each condition, changed in that condition only, as in Figure 2. There is no discernment without variation [39].
5. Move from the drawn chart to the symbols, not the other way. A review of teaching studies argues for starting concrete and fading to the abstract over using either alone [40].
6. Ask the reader to judge a new case and to say which condition decided it.

The sixth step tests the definition as much as the reader. If a careful person gives the wrong answer and can point to the sentence that led there, the sentence is at fault. Thurston warns that one person's clear mental image is another person's intimidation [41]. An expert's advice that a thing is obvious should be read as a sign that a condition is missing.

### The Checklist

A definition is ready when each line can be answered yes.

1. The purpose, the kind and the domain are written down.
2. Every term used is primitive or defined earlier, and every recursion goes down to a base.
3. Ties, degenerate cases, the first bar and the last bar have an answer.
4. A choice among several legal answers is stated in the definition.
5. No sentence claims what will happen next.
6. The case list was agreed before the rule, and every case comes out as listed.
7. A second person or program got the same result from the words alone.
8. Each condition has a case that would change without it.

We have proposed a standard for definitions that rests on five conditions. We started from the terms that already work, where the idea, the rule and the test are nearly one sentence, and asked what is lost as they move apart. A definition must rest on earlier terms, give one answer in every case, claim nothing, agree with the cases it was made for, and be decidable from the bars that exist. The step from the rule to the test can be proved. The step from the idea to the rule can only be tested, so the cases must be written down before the rule. By this standard the upgrade is not part of the center. It is an event between two centers, and it can be defined once a completed movement is.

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
