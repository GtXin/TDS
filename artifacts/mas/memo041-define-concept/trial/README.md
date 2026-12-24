# Agreement trial for memo 041, step 7 on text

- **Question:** do two reviewers who work apart give the same verdict on the same sentence.
- **Sample:** `sample40.csv`, 40 sentences drawn by lot (seed 404) from the author's sentences that contain 中枢, each with its neighbours. The split into author and reader is made by text markers and is approximate.
- **Frame:** the center at one level: what counts as one, its price range, and where it begins and ends.
- **Rule (memo 022, as stated in memo 041):** three consecutive completed segments overlap, one shared price included, taking the earliest three. The center ends once a segment leaves and the next one does not come back, where touching the edge counts as coming back.
- **Claims to be tested:** every movement ends (L17:29).
- **Verdicts:** the six of memo 041, tried from the top.
Reader sentences that slipped through the markers are given the label "question".

## Result (2026-12-23)

- `verdicts_A.csv` and `verdicts_B.csv`, two agents on the same model, working apart, with the wording of memo 041 as it stood before its round 5 rewrite.
- Same label on 36 of 40 rows (kappa 0.87). Ten rows were called "question" by both.
- On the other 30 rows: same verdict on 26 (kappa 0.81), and same answer to "does anything have to be done" on 28 (kappa 0.71).
- Differences: row 11 (L20:74) outside against conflicts; row 22 (L33:358) fits against conflicts; row 25 (L49:66) and row 32 (L68:107) outside against follows.

## Trial on completed (2026-12-23)

One agent took the answer of memo 023 ("a movement has ended once the first center of the next one has closed") through the questions of section 003 and gave verdicts on ten lines, with the wording of memo 041 as reviewed in round 5.

- Conflicts: L33:58, L38:152, L42:106; probable: L18:44, L51:236.
- Inherited from the grouping of memo 023: L19:515. Follows: L18:32, L45:24. Fits: L17:671.
- Undecidable as the memo then stood: L17:29, a listed claim read as a general sentence.
- One reader only, so no measure of agreement.

## Second agreement trial

Sample `sample40_second.csv`, seed 606, drawn by `draw_sample.py` without the sentences of the first sample. Same frame, rule and list of claims as above. Verdicts by the table and rules of step 7 as they stand in the memo. A sentence that is a reader's or an editor's is labelled "question".

Result: `verdicts2_A.csv` and `verdicts2_B.csv`, computed with `agreement.py`.

- Same label on 38 of 40 rows (kappa 0.93). Eight rows were called "question" by both.
- On the other 32 rows: same verdict on 30 (kappa 0.89), same answer to "does anything have to be done" on 31 (kappa 0.65).
- Flagged by both: row 34 (L79:151). Flagged by one: row 18 (L42:112), outside against conflicts. Harmless difference: row 28 (L56:66).
- No row was silent or swallowed in either trial.
- Limits: both agents run on the same model and had seen the result section of the first trial; one concept; the verdict table was changed slightly afterwards.
