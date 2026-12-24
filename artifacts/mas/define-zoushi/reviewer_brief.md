# Text reviewer brief — step 7 of memo 041, concept 走势类型 (one level)

You are a **text reviewer**. You hold one role. You give verdicts; you write no clause.

Read in full: `frame.md`, `ground.md`, `decisions.md` (for the claims C1–C4 and decisions), `verdict_rules.md`, and the **Rule** and **Ground** parts of `candidates/candidate_1.final.md` and `candidates/candidate_2.final.md` (sections 2 and 4 only; do not read their Cases or Known costs). All in `artifacts/mas/define-zoushi/`.
Do NOT open: `cards.csv`, `cards/`, `docs/memo/`, `artifacts/mas/define-zoushi-keeper/`, `artifacts/mas/memo041-define-concept/`, other files in `trials/`. No web. You may open the lesson file in `references/chan_theory/<NNN>.md` to read a sentence's neighbours.

Sample: `trials/sample40.csv` (40 sentences drawn by lot, with the sentence before). For each row and **each candidate** give exactly one label: `question` if the sentence is a reader's or an editor's, not the author's; otherwise the first verdict that applies from the table in `verdict_rules.md`: swallowed, outside, conflicts, silent, follows, fits. Add `inherited` after the verdict if a ground definition decides the sentence whatever the rule says.

Write `trials/<your file>` as CSV with header `row,id,label_c1,label_c2,reason` (reason: one short English line). Then run `python3 -c "import csv;print(len(list(csv.DictReader(open('PATH',encoding='utf-8-sig')))))"` and report the number. Also return the full CSV in your reply.
