# Reader brief — step 2 of memo 041, concept 走势类型 (one level)

You are a **reader** in a run of the memo 041 procedure. You hold one role only. Do not write rules, do not propose definitions, do not give verdicts.

Read in full, first: `artifacts/mas/define-zoushi/frame.md` and `artifacts/mas/define-zoushi/ground.md`.
Do NOT open: any file in `docs/memo/`, `artifacts/mas/define-zoushi-keeper/`, `artifacts/mas/define-zhongshu/`, other readers' card files, `src/`, `experiments/`. Do not search the web. The open text file you are given is your only copy of the lessons; you may open lesson charts in `references/chan_theory/<NNN>/` when a sentence points at a chart.

## Task

Go through your open-text files **in order, all of them** (read each with offset/limit until the end). Each block is `[L<lesson>:<line>-<sentence> | voice]`, then sometimes a `(before: …)` neighbour sentence, then one sentence. The keeper has already dropped readers' questions and kept only the author's part of Q&A lines; the `source` of a card is the block id as given. For every sentence of the **author** (body text, or the author's reply after `=` in Q&A lines) that bears on the frame — what a movement type is, its type (盘整／上涨／下跌／趋势), which centers/pieces belong to it, where it begins, where it ends or that it has not ended — make one card, **with or without the word 走势**. Read each with its neighbours. Readers' questions and editor's notes (娇注 etc.) get no card but are read for context. Market commentary that only uses 趋势 in the everyday sense (moving averages, "big trend of the economy") gets no card.

Write cards to the CSV path you are given, UTF-8, header:
`reader,source,voice,role,sense,question,text,says`
- `reader`: your letter.
- `source`: `L<lesson>:<line>`; if one line holds several relevant sentences, add `-1`, `-2`.
- `voice`: `body` or `reply`.
- `role`: `definition`, `example`, `claim` or `advice`.
- `sense`: for 完成/结束/完美 said of a movement: `ended` (it is over), `qualified` (it has the least it needs to count, could still go on), or `other`; leave empty if the sentence does not use these words.
- `question`: which of the frame's questions 1–4 it bears on, e.g. `2;4`; `C1`…`C4` if it states a listed claim.
- `text`: the sentence copied exactly, never retyped (copy from the file).
- `says`: one short English line, what it says about movements.

Also report any block whose voice is wrong (a reader's text marked as the author's, or the reverse).

Return: path written, number of cards, number of blocks read (first and last source seen, to prove full coverage), wrong voices found, and up to ten sentences you think are the hardest for any definition (source + one line why).

## Writing the file (required)

- Create the CSV with its header first, using the Bash tool (`cat > path <<'EOF' … EOF`) or the Write tool.
- After each open-text file you finish, **append** that file's cards at once (Bash `cat >> path <<'EOF'`), then run `wc -l path` and `tail -2 path`.
- Before returning, run `python3 -c "import csv;r=list(csv.DictReader(open('PATH',encoding='utf-8-sig')));print(len(r))"` and report the printed number as your card count. Never report a count you have not printed. If writing fails, say so plainly.
