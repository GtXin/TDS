# Data review of candidate 2 after the cut (step 7)

**Verdict.** The four clauses and the test give the same answer everywhere I looked, every case comes out as listed, and nothing once formed or ended is taken back. There is no fault in the logic. There are six faults of wording. Two can change an answer: the clauses do not say which pieces belong to a center that has not ended (fault 1), and a leaving piece that is also a forming piece can be misread (fault 4). Two properties need a decision: a center left by its own third piece may be followed by one that overlaps it or lies on the other side, and the answer depends on where the list starts.

Programs, in `data_reviewer/`: `rule.py` (clauses, as conditions on a finished list), `test.py` (the test), `api.py` (`centers`), `checks.py` (all checks, seed 7), `checks_output.txt` (its output). The other program was not opened. Pieces are numbered from 1 here, from 0 in `centers`.

## 1. Rule against test: no difference

| Lists | Number | Beginnings compared | Differences | Taken back on a longer list |
|---|---|---|---|---|
| cases.csv | 19 | 135 | 0 | 0 |
| all lists of 1 to 7 pieces, prices 1-5, extremes at the end points | 17,958 | 134,186 | 0 | 0 |
| extra: all lists of 1 to 4 pieces, prices 1-4, every possible inside extreme | 5,754 | 27,492 | 0 | 0 |
| random, 3 to 40 pieces, prices 1-30 | 10,000 | 223,513 | 0 | 0 |

- Rule and test were compared on every beginning of every list. Each "formed" and "ended" of the test was then looked up in the rule's answer on every longer beginning (3,219,350 pairs for the random lists).
- The random lists hold 27,994 centers, 20,968 of them ended, 4,566 of these left by their own third piece. Half of the lists were drawn with inside extremes; 4,924 really have one. Half have free swings, half have swings of at most 9.
- Why they agree: a piece that does not reach the range lies wholly on one side of it. So "falls, low above ZG" is the same as "starts above, falls, does not reach", and likewise from below.

## 2. Cases: 19 of 19 as listed

- Where the list accepts two answers, the rule gives: case 1, pieces 1-3, range 20-25, piece 5 leaves, piece 6 returns; case 2, 20-25, ended, shown by piece 4; case 12, pieces 1-3, 15-20, ended, piece 3 leaves, piece 4 returns; case 16, pieces 3-5, 12-14, ended by piece 6.
- Case 5: the second center (9-11, range 28-30) is not yet decided, as the list ends at 32. The case does not say.

## 3. Both ways are open in every undecided state

Found by search with whole prices 1-30. The mirror image of each row was also found.

| State | Example | Range | Ends with | Goes on with |
|---|---|---|---|---|
| not decided, third piece ran out | 14 16 14 18 | 14-16 | 17 | 14 |
| not decided, later piece ran out | 18 11 21 6 23 | 11-18 | 19 | 11 |
| not decided, last piece came back, reached the range inside, ended outside | 8 23 18 30 24, piece 1 covers 2-29, piece 4 covers 20-30 | 18-23 | 25, 24 | 25, 18 |
| not ended, last price inside, last piece up | 12 23 10 14, piece 1 covers 10-26, piece 3 covers 8-20 | 10-20 | 1, 2 | 10 |
| not ended, last price on the upper edge | 15 24 18 24 | 18-24 | 1, 2 | 18 |
| not ended, one-price range | 8 1 10 8 | 8-8 | 10, 9 | 9, 8 |

- When the last piece ran away from the range, one more piece can decide. In the other states the next piece cannot be a return, so an end takes at least two.
- The third row is called "not yet decided", though it needs two pieces just like "not ended". This is 2,660 of 87,476 undecided beginnings. The two names therefore do not separate "the next piece may end it" from "it may not".

## 4. Adding pieces one at a time

213,513 steps. Formed taken back: 0. Ended changed: 0. Range changed: 0. This follows from the wording: every clause asks for the first or earliest piece, and whether a piece qualifies depends only on pieces up to it.

One thing **is** taken back: the last member, 16,402 times, always from the state "not yet decided". See fault 1.

## 5. What each half-clause does

Random lists, out of 10,000, whose answer changes when the words are left out.

| Clause | Left out | Lists changed |
|---|---|---|
| 1 | the three must share a price | 3,001 |
| 1 | one shared price is enough (more than one asked for) | 1,137 |
| 2 | "first" (last such piece taken) | 6,898 |
| 2 | "later" (any piece of the list) | 7,108 |
| 2 | "runs towards" | 1,405 |
| 2 | "without reaching" | 8,944 |
| 3 | the three forming pieces belong | 3,521 (2,919 beyond the members) |
| 3 | the later pieces belong | 9,167 (members only) |
| 4 | "earliest" (latest taken) | 9,297 |
| 4 | same way as piece 1 | 1,594 |
| 4 | same way as the last return | 3,551 |
| 4 | "starting with that return or later" | **0** |
| 4 | "at least one piece between" | 2,919 |
| - | "prices inside the piece included" | 3,554 |

- **"starting with that return or later" can go**, if "next" means later than the last center. Members run up to the piece before the leaving piece. With one piece between, the next center can start at the return at the earliest. If the third piece leaves, it can start one piece after the return, and the direction then moves it to the second piece after. All plain lists up to 7 pieces also show 0 changes.
- It cannot go together with "at least one piece between": without both, 7,675 lists change.
- Not counted: "its range is all the prices they share" and the names *return* and *leaving piece*. Without them there is no answer to compare.

## 6. Upside down and stretched: no failure

All 10,000 lists, prices turned to 31 - p, and stretched by 3p + 2, p x p and p / 100. The centers stay the same, and the ranges turn and stretch with the prices.

## 7. `centers(pieces)`

Returns (first, last member, leaving piece, return, ZD, ZG, state), counted from 0. Two choices matter when it is compared with the other program:

- While there is no leaving piece, all later pieces count as members, also in the state "undecided". A difference in the last member of an undecided center is fault 1, not a program error.
- The clauses know only ended and not ended. "going on" and "undecided" are told apart as in step 6 of the test.

## 8. Properties

"Third piece leaves" means that the return is the first piece after the three forming ones.

| Next center | Third piece leaves (3,571 pairs) | A later piece leaves (14,524 pairs) |
|---|---|---|
| on the side where the old one was left, no shared price | 2,481 | 14,524 |
| shares a price with the old range | 975 | 0 |
| on the other side, no shared price | 115 | 0 |

- **Sharing a price** happens only if the third piece leaves. Example 30 20 25 15 19 9 28 21 26: first center 1-3, range 20-25, left below; next center 6-8, range 21-26.
- **Other side**, also only then. Example 30 20 25 15 19 9 40 33 38: first range 20-25, left below; next center 33-38, above.
- **Proof for a later piece.** Say the return falls and stays above ZG. If it starts the next center, the new range lies inside the return, so above ZG. If not, the return and the piece two after it share no price, because neighbours always meet and three pieces that meet pairwise have a common price. The later piece starts above the end of the return, so it lies wholly above the return. Repeat until a center forms. Rising is the mirror image. If the third piece leaves, the search starts two pieces after the return, and nothing holds that piece on the same side.
- **Sharing a piece**: never, by "at least one piece between". Usually exactly one piece lies between if a later piece leaves (13,162 of 14,524) and two if the third leaves (3,388 of 3,571); more are possible.
- **Cutting off the first pieces changes later centers.** Once both lists have a center starting at the same piece, they agree from there on; this held in every list. Pieces after the cut until that happens:

| Lists | Cut | Median | 90% | Longest | Not met before the list ends |
|---|---|---|---|---|---|
| 10,000 random | 1 | 8 | 17 | 35 | 3,656 of 9,705 |
| 10,000 random | 2 | 7 | 17 | 34 | 2,894 of 9,457 |
| 2,000 random walks of 300 pieces | 1 | 9 | 19 | 64 | 0 |
| 2,000 random walks of 300 pieces | 2 | 8 | 20 | 63 | 0 |

- The figures for cuts of 3 and 4 are alike. The random walks are made up (steps 1 to 20), not market data.
- **There is no fixed limit.** For 1 10 1 10 5 6 5 6 ... the center has range 1-10 for ever; with the first four pieces cut off it is 5-6 for ever.
- **A safe cut exists**: just before the first piece of a center. All later centers then stay the same (27,994 of 27,994, and by clause 4).

## Faults of the wording

1. **Clause 3, center not ended.** "All later pieces before the leaving piece" says nothing when there is no leaving piece. Either all later pieces belong, and then the last one can be taken back (case 9: piece 6 belongs, until piece 7 turns it into the leaving piece); or the last piece stays open while the end is undecided. Proposal: add "While the center has not ended, all later pieces belong to it, the last one provisionally if the end is not yet decided."
2. **Clause 2, where the end is.** "The center ends with the first later piece that..." can be read as: the return is its last piece, or the return shows the end. Clause 3 puts the last member two pieces earlier. The frame asks where the center ends. Proposal: "The first later piece that ... shows that the center has ended", and say that it ends with its last member.
3. **Clause 1 against clause 4.** Clause 1 says any three consecutive pieces that share a price form a center. So pieces 2-4 would form one beside 1-3. Clause 4 then takes most of them away. Proposal: "A center is formed by three consecutive pieces that share at least one price; clause 4 says which."
4. **"Leaving piece" when it is the third forming piece.** It belongs to the center and leaves it. Clause 3 settles this only by not mentioning it. A reader who takes the leaving piece to be outside also takes it as the "piece between" and lets the next center start with the return; 2,919 of 10,000 lists then change. Proposal: say "also when the third of them is the leaving piece".
5. **"Not yet decided" stands only in the test.** The clauses give ended or not ended. Either define it in the text or let the test say only "not ended". As it stands it also covers the state in row three of check 3.
6. **"Such pieces" and "whose first" in clause 4.** "Such" points back over two clauses to clause 1, and "first" means the first of the three while "first center" stands in the same sentence. Proposal: "three consecutive pieces that share a price, the first of which runs ...".

Smaller points, no effect on any answer:

- "Falling from above" can mean the start price or the highest price of the piece. Both give the same return, since a return lies wholly on one side.
- The leaving piece need not start in the range (case 18: it runs from 17 to 21, range 13-16). The name and the idea "having left the range" suggest that it does.
- "Later piece" in clause 2 means later than the three forming ones. No forming piece could be a return anyway, but earlier pieces of the list could, so the word is needed.

## Not covered

No market data was used, and whether the rule matches the lessons beyond cases.csv was not judged. Equality of rule and test is proved in outline and checked on the lists above.
