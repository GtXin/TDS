# Memo037 backtest plan, fixed before any result was seen

Written 2026-12-16 by Claude Code. Later changes are listed at the end, with the reason.

## Question
Do the three kinds of buy and sell point, as defined in memo036 and computed with the existing TDS code, earn money on the data in this repository when nothing from the future is used?

## Isolation
- All new files stay in `artifacts/mas/memo037-chan-backtest/`. `src/`, `tests/`, `references/`, `samples/` and other memos are only read. Checksums before and after.
- Reused from `src/chanlab`: merged bars, fractals, stroke selection (`BiSeries`, used as reference), segment selection (`recognize`), center scan (`scan_zhongshus`).

## Data
| Set | Source | Bars |
|---|---|---|
| m15 | soybean meal main contract, 15 min, 2024-10-28 to 2026-08-19 | 10,060 |
| jm1 | coking coal main contract, 1 min, 2026-04-27 to 2026-11-09 | 44,375 |
| jm5 | jm1 joined to 5-minute bars inside each session | about 8,900 |

Contract changes: the series jumps when the main contract changes. These jumps are not earnable and are removed by scaling later prices, so that the opening gap is zero. Flagged bars (Shanghai time), one for each expected change window of a 1/5/9 contract: m 2024-11-14 21:00, 2025-04-07 09:00, 2025-08-08 21:00, 2025-12-03 21:00, 2026-04-08 21:00, 2026-08-10 21:00; jm 2026-08-18 21:00. The files hold no contract code, so this is an inference. Result with unadjusted prices is reported too.

## No future data
At every bar the structure is rebuilt from bars up to that bar only. A signal counts at the first bar where it can be seen, and only if its last piece is the newest completed piece. The order is filled at the next bar's open. A signal that later disappears stays in the record.

## Structure
- Pieces: (a) strokes, (b) segments. (b) is the lowest level of the lessons. (a) is one step below it, and gives more cases; it is a common practice and not the author's lowest level.
- A stroke is complete when the next stroke exists. A segment is complete when `recognize` confirms it.
- Primary modes: strong strokes (old stroke distance) and strong segments. Weak modes are a robustness check.
- Centers: `scan_zhongshus`, memo022. Touching the edge counts as inside.

## Signals (buy side; sell side mirrored)
1. **Third kind.** The newest center closes upward and the confirming return is the newest completed piece. Invalid below ZG.
2. **First kind.** The last two centers both closed downward; the swing range [DD, GG] of the later one lies entirely below that of the earlier one (members without the leaving piece); no center after them; c = leaving piece to newest piece, at least 3 pieces, newest piece down and at a new low; b = pieces between the centers, not more pieces than c; negative MACD(12,26,9) area of c smaller than that of b (memoKWX012: bars after the start, up to the end). Invalid below the low.
3. **Second kind.** The structure two pieces ago gave a first kind, and the newest down piece ends above that low. Invalid below the first-kind low.

## Trading
- One unit of constant notional, long or short, no leverage, no compounding.
- Enter on a signal, next open. Leave on an opposite signal (and reverse) or when a close passes the invalid level; next open. Same-side signals while in position are ignored. Open position at the end is closed at the last open.
- Cost per side: one tick plus 1 bp (tick: m 1, jm 0.5). Two sides again when a position is held over a contract change. Also reported: no cost, two ticks plus 1 bp. These are assumptions, not the user's account terms.

## Measures
- Net and gross sum of returns, number of trades, win rate, mean per trade, largest drawdown, share of time in the market.
- Forward returns after each signal at fixed horizons of about 1/3 day, 1 day, 2 days and 5 days.
- Test against chance: the whole position path (or the signal times) is shifted around the data in a circle. p = share of shifts that do at least as well.
- Two claims of the theory. Third kind: does price pass the extreme of the leaving piece before it touches the center again (lesson 20)? First kind: does price reach DD of the last center before it passes the point (lesson 29)? Compared with a driftless random walk, for which the chance is distance to failure divided by the total distance.
- Hindsight check: the same rules on the final structure, entered at the turning point itself. The gap between this and the real-time result shows what looking ahead would add. Also the share of real-time signals that the final structure still holds, and the delay.

## Primary result
Net result with base cost, strong modes, adjusted prices, all three kinds together: m15 strokes, m15 segments, jm5 strokes, jm5 segments, jm1 strokes. jm1 segments are left out because one full calculation takes about eight minutes and thousands are needed. jm1 and jm5 are the same market and the same months, so they are not independent evidence.

## Checks of the code
1. Own incremental strokes against `BiSeries` on many cut-off points. 2. Signals unchanged when all later data is replaced by noise. 3. Worked example of memo036 gives 64, 52, 57, 76. 4. Profit computed in two separate ways. 5. Random-walk prices give about zero before cost. 6. A separate agent writes its own version from this plan and compares.

## Changes after the first run
Made 2026-12-16 after the first results and the independent review. The first results are kept in `first_run/`.
1. **Price limits.** Coking coal stood at one price, the upper limit, for the whole day session of 2026-05-25, and the first run bought there. A run of one unchanged price for 30 minutes or more is now treated as a limit: no buying at the upper, no selling at the lower; the order waits for the next bar that is not locked. Found three times: jm 2026-05-25 (up), jm 2026-06-09 (down), m 2026-03-09 (up).
2. **Opposite signal past its own level.** The first run ignored it. Now it closes the position, as the plan says, without opening a new one.
3. **Race test.** For the first and second kind, reaching DD is now a touch, and failure means passing the point, as the plan says. The random-walk chance now counts the extra tick that passing needs.
4. **Rewrites** now count every change or loss of a completed piece, the newest included.
5. Added variant, not in the plan: "open stroke", where the newest stroke is used before the next one exists.
Signal rules, costs and periods were not changed.
6. Second review: an entry blocked by a price limit is dropped if price passes its invalid level while waiting. This changed no result; the case does not occur in these data.
