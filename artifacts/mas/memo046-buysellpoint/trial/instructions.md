# memo046 step-7 verdict trial (third-kind point)

You are a text reviewer under memo041 step 7. Work alone. Do not open any memo other than
`docs/memo/memoWX_041_howToDefineAConcept.md` lines 105–128 (the verdict table and the five
rules for doubtful sentences), and do not open any file under `artifacts/mas/memo046-buysellpoint/`
except `trial/sample.json` and this file. You may open the lesson files in
`references/chan_theory/NNN.md` to read a sentence with its neighbours and charts.

## Frame
Given a fixed snapshot of completed segments (memo030) and the centers built on them (memo022),
judge whether the low (high) of a given segment is a third-kind buy (sell) point of a given
center. The answer is yes, no, or not yet (the segment has not ended). Advice on what to do at
the point is outside the frame. What happens after the point is a claim, not part of the rule.

## Ground (given, not judged here)
Center Z (memo022 version one): the earliest three consecutive completed segments whose price
ranges share a non-empty part; core [ZD,ZG] with ZD=max of lows, ZG=min of highs, fixed;
one shared price counts. The center ends at the first leaving segment e (from the third member
on) that touches the core and ends beyond it, while the next completed segment does not return;
touching the edge counts as returning. Segments play the part of 次级别走势类型 at the lowest level.

## Candidate A
1. Z is a center with fixed core [ZD,ZG].
2. A leaving segment e touches the core and ends above ZG (below ZD), in its own direction.
3. The retest segment q is the segment right after e, and it is completed.
4. Up: if the lowest price of q is strictly above ZG, the low of q is a third-kind buy point of Z.
   Down: if the highest price of q is strictly below ZD, the high of q is a third-kind sell point.
5. Only the first retest after each leave counts. A retest that reaches the core gives no point,
   and Z goes on as memo022 says.
6. The point has the level of Z.

## Candidate B
The same, except clause 4 uses "at or above ZG" and "at or below ZD" (touching the edge allowed).

## Claims on the list (to be tested, not decided by wording)
C1 a third-kind point is followed by profit / is 100% safe; C2 after a third-kind buy point comes
either a new center above (an up trend) or a larger center; C3 second and third kinds can coincide;
C4 a small-level reversal turning into a large one needs a third-kind point of the last
subordinate center; C5 every buy/sell point reduces to a first-kind point of some level.

## Task
For each of the 12 sentences in `trial/sample.json`, read it with its neighbours in the lesson,
mark its voice (body, reply, question, editor), and give one verdict for A and one for B from the
memo041 table (swallowed, outside, conflicts, silent, follows, fits; first that applies from the
top). Questions and editor's notes get no verdict (write "no card"). Give a one-line reason each.
Write JSON to the path you are given: a list of {n, id, voice, A, B, reason}. Then report in under
150 words: which sentences need something done, and anything unclear in the rules.
