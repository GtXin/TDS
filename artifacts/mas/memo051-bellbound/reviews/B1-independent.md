# Independent adversarial review B1 · satisfied

Initial review before receiving A1. Fresh tech-math-reviewer, adapted Markdown audit of a9eb9784d1ade3904cd7dfb2ea86e2acf8c1e42a2cf56b06a9ea801a4cf2014f. Report recorded by the coordinator. Inspected both rendered pages, all eight references, game sources, Apple sample, illustration scripts and test logs. No file changes by the reviewer.

## Claims and dependencies

| Lines | Claim and source | Judgment |
|---|---|---|
| 7–17 | WX047 lines 7, 11, 47, 113, 149. Fieldwork README lines 5, 13–15, 70. Bellbound README lines 5, 26–34. | Supported as a visual proposal with fixed positions, an exercise in finding common prices and a game mapping prices and dates onto a course. No Chan confirmation or investment inference. |
| 23–27 | core.js 180–216, terrain.js 106–119, CSV 5–6, first_landing.py 8–29, jump.py 15–33, first-landing.log 1–9. | Supported for the first 50 dates and a running launch with the specified timing. |
| 31–35 | core.js 206–207 and 224–229, CSV 2–51, figures.py 168–256. | Supported for number of subsequent days, tie rule, volume slices, both price comparisons, signs and zero-based to one-based translation. |
| 37 | boot.js 12–18, 104–125, 215–225, interface.js 407–430, play.js 129–147, 330–349, map.log 1–8. | Pausing, contact and finishing without a star supported. |
| 41–43 | check_routes.cjs 13–75, 107–139, routes.log 82, Bellbound README 34, 48, 60–62. | Successful simulated route per sample window and world. No inference to human learning, arbitrary imports or trading. |

## Counterexample attempts

1. The closest label might be confused with ground contact. Replayed core.js, play.js and the input synchronizer with display and audio stubs from the starting state. Holding right and jumping on ticks 121–159 landed Monday after 87 ticks. Tick 143 is 0.92 units from Friday’s centre. Tick 160 reached Tuesday. Releasing after six ticks near the centre caused a fall. Tick 148 was airborne at 200 with the recorded positions and grounded on Monday at 236. Substituting 148 into the saved first route still finished with three stars and no retries. Holding the key near the middle matters.
2. Tested indexing, ties, precision and screen orientation. Matched 506 CSV records and five scripts to the embedded build and the pinned digest. First window extremes 121.629997 and 134.539993. Dividing 222 by the range gives a positive factor. Two rises of 60.1859 and 10.8333 game units. Each opening spans 116 units with two pennants. Six missing dates still gave 174 units. Flat prices and tied volumes gave slate, ordinate 549 and winners 1, 18 and 35. Actual winners 8, 24, 50. The first day with the largest volume has 91,287,500 versus 88,528,500 on day 15. Nine later observations enter the first comparison. No actual group ties for the maximum. Changes of +0.629989 and −0.160004 dollars retain their signs at display precision. The volume bars start at zero and the arrows meet on one dollar scale.
3. A search result might lack a continuous replay or require stars. Starts 0 through 456 span the 506 inputs. Quotient and remainder on division by three give every pair once for 0 through 1,370. Validation restarts, replays inputs, rejects defeat and retries, requires the bell and checks checkpoints and collectible consistency. STRIDE=1 node check_routes.cjs --all 0 reproduced routes.log byte for byte. Nine wider searches, no failures. The three showcase routes are separate. One zero-star finish reached checkpoint index 33 and rang the bell at tick 2,627 with no retries. Hold right and hold Space for 36 ticks from each of 143, 234, 289, 564, 744, 943, 988, 1210, 1259, 1464, 1632, 1860, 2124, 2208, 2260, 2416.

## Recommendations and scope

S4 optional at line 11. Change “Watch the run” to “Watch gameplay” since the clip cuts between three courses and the first saved jump at tick 120 differs from the illustrated tick 148. S4 optional at line 37. Name the left and right arrows. No contradicted claims or open blocking or major findings. No external theorem, regularity assumption, probability claim or borrowed proof applies. No repeated browser capture, video frame inspection, participant study, vendor adjustment audit or general import test. No TeX lint, formal certification or comparison with A1 in this initial report.
