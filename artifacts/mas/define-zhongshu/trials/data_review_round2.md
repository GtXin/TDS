# Data review, round 2 (`candidates/final_round2.md`)

**Verdict.** The repair works. Rule and test agree on every list, all 19 cases come out as listed, and nothing formed, ended or ranged is taken back. Successive centers now never share a price or a piece, and the next one always lies on the side where the last was left; all three are proved below. No fault of logic was found. The wording still has three places to repair: when the center ends, the provisional last piece (English and Chinese), and the Chinese of clause 1.

Programs in `data_reviewer/`: `rule2.py`, `test2.py`, `api2.py`, `checks2.py`, output in `checks2_output.txt`. The files that were off limits were not opened. Pieces are numbered from 1 here and from 0 in `centers`.

## 1. Rule against test, and the cases

| Lists | Number | Beginnings compared | Differences | Taken back on a longer list |
|---|---|---|---|---|
| cases.csv | 19 | 135 | 0 | 0 |
| all lists of 1 to 7 pieces, prices 1-5, extremes at the end points | 17,958 | 134,186 | 0 | 0 |
| all lists of 1 to 4 pieces, prices 1-4, every inside extreme | 5,754 | 27,492 | 0 | 0 |
| the same 10,000 random lists as in round 1 | 10,000 | 223,513 | 0 | 0 |

- 19 of 19 cases as listed. Case 19 now gives 1-3 (13-16), 5-7 (18-22) and 8-12 (10-14, not ended).
- The repair changes 2,919 of the 10,000 random lists. They now hold 29,648 centers (27,994 before), 22,363 of them ended, 5,166 of these left by their own third piece.
- Upside down (31 - p) and stretched (3p + 2, p x p): 0 failures.

## 2. Pieces added one at a time

213,513 steps. Formed taken back 0, ended changed 0, range changed 0 (proof 7). The last member is taken back 17,197 times. Each time it was the last piece of the list, had run away from the range and ended outside it. Clause 3 now announces this with "provisionally".

## 3. What each half-clause does

Random lists, out of 10,000, whose answer changes when the words are left out.

| Clause | Left out | Lists changed |
|---|---|---|
| 1 | share a price | 3,222 |
| 1 | one shared price is enough (more than one asked for) | 1,234 |
| 2 | "first" (last such piece taken) | 6,923 |
| 2 | "later" (any piece of the list) | 7,246 |
| 2 | "runs towards" | 1,461 |
| 2 | "without reaching" | 9,040 |
| 3 | later pieces before the leaving piece belong | 7,140, members only |
| 3 | the third piece is both (taken as leaving piece only) | 3,521, members only |
| 3 | all later pieces belong while not ended | 5,880, members only |
| 4 | "earliest" (latest taken) | 9,297 |
| 4 | direction of piece 1 | 1,594 |
| 4 | direction of the return | 1,772 |
| 4 | **"begin with the last return or later"** (any start after the last center's first piece allowed) | **7,431** |
| - | "prices inside the piece included" | 3,628 |

- "Begin with the last return or later" now carries weight and must stay. The only equal wording found is "share no piece with the last center": 0 lists change (proof 6).
- No answer changes without "Clause 4 says which three", "The leaving piece connects it with what follows" and "provisionally". They explain. "It is both" already follows from "the three forming pieces belong", but it prevents a misreading.

## 4. Properties

Checked on the 10,000 random lists, 2,000 random walks of 300 pieces, all 51,650 plain lists of 3 to 8 pieces with prices 1-5, and all 72,258 lists of 3 or 4 pieces with prices 1-5 and every inside extreme. The walks are made up, not market data.

| Question | Answer | Counterexamples | Proof |
|---|---|---|---|
| Do ranges of successive centers share a price? | never | 0 of 106,143 pairs | 4 |
| Does the next center lie on the side where the last was left? | always | 0 of 106,143 | 4 |
| Do successive centers share a piece? | never | 0 of 106,143 | 6 |
| Can two triples in a row share no price? | never | 0 of 107,361 | 3 |
| Is there an unexplained triple that shares a price and starts in the right direction? | none | 0 of 1,099,817 sharing triples | 5 |

**Pieces between two centers** (random lists). If a later piece leaves: 1 in 13,780 of 15,201 pairs, otherwise 3, 5 or more. If the third forming piece leaves: 0 in 4,090 of 4,548 pairs, otherwise 2, 4 or more. So two centers may now follow each other without a gap.

**Where the triples that share a price stand** (random lists, 174,899): used 29,648; wholly inside a center 93,330; begin inside a center and run past its last member 31,615; begin with a leaving piece 16,286; between a return and the next center 2,221; before the first center 1,799. All in the last three groups start in the wrong direction.

### Proofs

**Conventions.** A piece covers all prices from its low to its high. Two neighbours meet at a joint, which both cover. The range runs from ZD, the highest low, to ZG, the lowest high. A triple is three consecutive pieces; it *fails* if they share no price. Each proof is given for one direction. Turn all prices upside down for the other.

**1. Three consecutive pieces share a price exactly when the first and the third do.**
If all three share a price, so do the first and the third. Conversely, let the first and third share a price. The first and second share their joint, the second and third theirs. So each low is at most each high, for every two of the three pieces. Then the highest low is at most the lowest high, and every price between these two lies in all three. ∎

**2. What a failed triple says.** *If pieces i, i+1, i+2 share no price and piece i falls, piece i+2 lies wholly above piece i. If piece i rises, wholly below.*
Let piece i fall and end at a. Piece i+1 rises from a to b, so b > a. Piece i+2 starts at b. By 1, pieces i and i+2 share no price, so one lies wholly above the other. Piece i+2 covers b, and b > a, where a is at least the low of piece i. So piece i+2 is not wholly below piece i. It lies wholly above it. ∎
*In words:* a failed triple is a straight run against the direction of its first piece. Price came back once and did not get back to where the piece before it had been.

**3. Two triples in a row never both fail.** *If pieces i, i+1, i+2 share no price and piece i+3 exists, then pieces i+1, i+2, i+3 share one.*
Let piece i fall and keep a and b from 2. Let c be the end of piece i+2, which falls from b, so c < b. By 2, all of piece i+2 lies above piece i, so c > a. So c lies between a and b, and piece i+1 covers it. Piece i+2 ends at c and piece i+3 starts there. All three cover c. ∎
*In words:* in a run the pushes always overlap; only the pullbacks do not. Without the direction in clause 4, every run would yield a center at its second triple. This is why the direction is needed.

**4. The next center lies wholly on the side where the last was left, and the two ranges share no price.**
Let the return r fall towards the range [ZD, ZG] without reaching it. It starts above ZG and shares no price with the range, so it lies wholly above ZG. By clause 4 the next center begins with the earliest triple that shares a price among those beginning with r, r+2, r+4 and so on, since only these pieces run in the direction of r. Let it begin with piece t.
If t = r, the new range is part of what piece r covers, so it lies above ZG.
If t > r, the triples beginning with r, r+2, ..., t-2 have all failed. By 2, piece r+2 lies wholly above piece r, piece r+4 wholly above piece r+2, and so on up to t. So piece t lies wholly above piece r, and the new range, part of piece t, lies above ZG and even above the high of the return.
In both cases every price of the new range is higher than every price of the old one. The proof uses only the return, so it also holds if the third forming piece was the leaving piece. ∎

**5. No triple is left unexplained.** *Every triple that shares a price is used, or begins inside a center, or starts in the wrong direction.*
The right direction is that of piece 1 before the first center, and that of the last return after it. Take a triple that shares a price and begins with piece i.
(a) Before the first center, or if there is none: if it started in the direction of piece 1, it would be earlier than the earliest. So it starts in the other direction.
(b) From the first piece of a center to its last member: it is the forming triple itself, or it begins inside the center.
(c) With the leaving piece, if that is not a member: neighbours alternate, so it runs against the return.
(d) From the return to before the next center, or to the end of the list if none follows: if it started in the direction of the return, it would be earlier than the earliest. So it starts in the other direction.
These are all the places a triple can begin. ∎
*Remark.* A triple in (b) may run past the last member. The one beginning two pieces before the return may even share a price with the return. In 18 12 16 13 19 14 22 18 pieces 5-7 share 18-19, above the range 13-16. It is passed over because piece 5 belongs to the old center.

**6. Successive centers share no piece.**
Let r be the return. By clause 3 the last member of the old center is piece r-2, or piece r-1 if this is the third forming piece. By clause 4 the first piece of the next center is r or later. ∎
*The converse.* Let the next center only be required to share no piece with the old one and to start in the direction of the return. In the first case it may begin with r-1 or later, and r-1 runs the wrong way, so with r or later. In the second case it may begin with r or later at once. So "share no piece with the last center" says the same as "begin with the last return or later".

**7. Nothing formed, ended or ranged is taken back.**
Whether a triple shares a price depends on its three pieces. Whether a piece is a return depends on that piece and the range. New pieces come only at the end of the list and change neither. The first center is the earliest suitable triple; a triple added later is not earlier. Its range depends on its three pieces and stays. Its return is the first suitable later piece; a piece added later is not earlier. So the return, the leaving piece and the members before it stay. The next center depends on that return and on being the earliest suitable triple from there on, so the same holds for it, and for each center after it in turn. ∎
*What can change.* A member is withdrawn only when it becomes the leaving piece, so only the last piece of the list can be. If the return falls from above the range, the piece before it rises and ends above the range. So only a last piece that runs away from the range and ends outside it can be withdrawn.

**8. Rule and test give the same answer.**
*Sharing.* A price lies in all three pieces exactly when it is at least every low and at most every high. So one exists exactly when ZD is at most ZG.
*Return.* Let piece k fall. If its low is above ZG, it starts above the range and shares no price with it, so it runs towards the range without reaching it. Conversely, if it starts above the range and shares no price with it, all of it lies above ZG, and so does its low. A falling piece cannot run towards the range from below. So the condition in step (c) is that of clause 2, and the first such k is the return.
*Which three.* The test starts at piece 1 and moves by 2, so it looks at exactly the triples that start in the direction of piece 1, in order, and stops at the first that shares a price. This is the first center of clause 4. After a return k it starts at k and again moves by 2, so it looks at exactly the triples that begin with the return or later in its direction. This is the next center of clause 4. Center by center the two agree. ∎

**9. Upside down and stretched.** The clauses only compare prices. A stretch that keeps the order of prices keeps every comparison. Turning upside down swaps up and down, high and low, above and below, and the clauses treat both sides alike. ∎

## 5. Cutting off the first pieces

Pieces after the cut until both lists have a center beginning with the same piece. From there on they agree, in every list. Cuts of 3 and 4 give alike figures.

| Lists | Cut | Old rule: median, 90%, longest | New rule: median, 90%, longest | Not met before the end, old / new |
|---|---|---|---|---|
| 10,000 random | 1 | 8, 17, 35 | 6, 15, 35 | 3,656 / 2,763 of 9,705 |
| 10,000 random | 2 | 5, 15, 34 | 4, 14, 34 | 2,906 / 2,451 of 9,457 |
| 2,000 walks | 1 | 9, 19, 62 | 6, 15, 58 | 0 / 0 |
| 2,000 walks | 2 | 7, 18, 63 | 6, 15, 45 | 0 / 0 |

- The answers agree sooner than before. The figures differ slightly from round 1, because lists that a cut leaves unchanged are now counted and the walks were drawn anew.
- **Safe cuts.** Cut just before the first piece of a center, or just before a return, and all later centers stay the same: 29,648 of 29,648 and 22,363 of 22,363. *Proof.* In the cut list, piece 1 is that piece x, so the first center is the earliest triple that shares a price from x on, in the direction of x. If x begins a center, this is that center. If x is a return, this is by clause 4 the next center. After that the clauses look only at later pieces. ∎ Under the old rule a cut before a return was not always safe.
- **No fixed limit.** *Proof.* Take prices 1 10 1 10 5 6 5 6 and so on. Pieces 1-3 share 1-10, and every later piece stays inside, so there is never a return. Cut off the first four pieces and the range is 5-6, again without a return. The answers never agree. ∎

## 6. `api2.py`

`centers(pieces)` returns the same format as `api.py`. In the state "undecided" the last member given is the provisional one of clause 3. A third forming piece belongs for good.

## 7. Wording

**To repair**

1. **When does the center end? (both languages)** Clause 2 now says only what *shows* the end. No clause says when it is, though the frame asks. Clause 3 then uses "while the center has not ended". In case 8 the last member is piece 5, but the end shows only with piece 7. Had it ended when piece 6 ran? Proposal: add to clause 2 "It ended with its last member." / "中枢止于它的最后一个成员段。", and in clause 3 write "As long as there is no return, ..." / "回抽段没有出现之前，……".
2. **The provisional piece, English.** "A last one that ends outside the range provisionally" can be read as "ends provisionally". Proposal: "As long as there is no return, all later pieces belong to it, the last of them only provisionally if it ends outside the range."
3. **The provisional piece, Chinese.** 其中终点在区间之外的最后一段 can be read as the last *among the pieces that end outside*, not the last piece of the list. In case 7 (18 12 16 13 19 14 22 16) that would be piece 6, which is settled. Proposal: "回抽段没有出现之前，其后各段都属于它；其中最后一段若终点在区间之外，则只是暂时算入。"
4. **Clause 1, Chinese.** 连续三段至少有一个共同价位，形成一个中枢 reads as "whenever three pieces share a price, they form a center". The English says what a center is formed by. This is the round 1 fault, repaired in English only. Proposal: "中枢由至少有一个共同价位的连续三段形成；三段共有的全部价位是它的区间。取哪三段见第 4 条。"

**Small, no effect on an answer**

5. "Provisionally" covers more than needed: a last piece that runs towards the range, reaches it inside and ends outside can never become the leaving piece (proof 7). Correct but cautious. The same holds for "not yet decided" in the test.
6. **Idea against clauses 1 and 3.** The idea says a center *is* a range; the clauses say it *has* a range and members. Proposal: "A center is formed by three consecutive pieces that share a range of prices, and it lasts until ...".
7. **Pieces that belong to no center.** From the return to the next center there may be 2, 4 or more pieces. Nothing says that they belong to none. "The leaving piece connects it with what follows" suggests there is only one. Optional: "Pieces between two centers belong to neither."
8. **"It is both"** needs its two nouns: "it is both a member and the leaving piece". The Chinese 兼有两种身份 has the same gap.
9. **Clause 4, English.** "Three ... that start in the direction of piece 1" means the first of the three. The Chinese says so (首段与全列第一段同向). "Begin with" and "start in" stand side by side for two different things. Proposal: "... whose first piece runs in the direction of piece 1".

**Where the languages differ**

| Place | English | Chinese |
|---|---|---|
| clause 1 | "is formed by" | a condition that suffices, see 4 |
| clause 2 | "first later piece": later than what is left open | 此后: after the three pieces; clearer |
| clause 3 | "a last one" | the last of those ending outside, see 3 |
| clause 4 | "the three start in the direction" | 首段 ... 同向; clearer |
| clause 4 | "the last return" | 上一个中枢的回抽段, the return of the center before; same meaning, clearer |
| opening line | list of consecutive, completed pieces, up and down in turn | missing: 段 and 全列 are not explained |
| idea and test | given | missing, and with them ZD, ZG, "not yet decided" |
| "price" | one word | 价位 and 价格 side by side |

**Round 1 faults.** Settled: clause 1 against 4 (English), the third piece as leaving piece, "such pieces". Half settled: the open center (sense right, sentence unclear), the end (1 above). Still so: "not yet decided" is explained only by the test.

## Not covered

No market data was used, and the match with the lessons beyond cases.csv was not judged.
