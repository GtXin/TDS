# Model Prediction from Past Features

## 000 — Scope

**[Claude Code](../../mas/tasks/20261230-memo052-model-prediction.md)** drafted this section for Sid. Status: proposal, section 000 only.

A model of past features would allow a trading strategy to be improved by skipping its weak signals, without changing the rules that produce them. Memo 037 traded the three kinds of buy and sell point 买卖点 and found no reliable profit [1]. Its rules treat every signal alike, though the strokes 笔, segments 线段 and centers 中枢 around each signal differ. We propose to store the structure known at each signal as a fixed row of features, and to fit a model that gives the probability that the trade makes money after costs. The model is worth keeping only if the strategy does better with it than without it, on signals the model has never seen.

### Past Features

The problem is that a finished chart shows more than was known at the time. A turning point is confirmed only by later bars, and a completed stroke can still be redrawn when new bars arrive. In the soybean meal data of memo 037, completed strokes were changed or lost 67 times over 10,060 bars [1, 2]. The same memo ran one set of trading rules on three data sets at stroke level, once bar by bar and once on the finished chart with entry right after each turning point. After costs the finished chart made 25%, 37% and 39%, and the bar by bar run made -0.1%, 7.4% and -38.6%.

We define a past feature as a value computed only from bars up to and including bar t, and stored as it stood at the close of bar t. If a later bar redraws the chart, the stored value does not change. A value that can't be rebuilt from those bars alone is not a past feature and is left out.

### What Is Predicted

The model predicts one event for each signal of the memo 037 strategy. The trade is entered at the next open and left by the rules of memo 037, and the model gives the probability that it ends with a profit after costs. Each signal is judged as a trade of its own, even if the strategy already holds a position when it appears. If the probability is below a fixed limit, the signal is skipped.

The entry rules, exit rules and costs stay as they are in memo 037. Changing them to fit the same data is the easy way to a false result. In memo 037 one small change to the stroke distance turned a gain of 7.4% into a loss of 12.4% [1]. The model is one added part, so any difference in the result comes from that part.

Lesson 68 rejects forecasts by probability and asks only that the boundaries between cases be fixed in advance [3, L68:51, L68:61], where L68:51 means lesson 68, line 51 of our copy. The signals and exits of memo 037 are such boundaries. The probability is our addition and is not part of Chan theory.

### What Is Included

The features come from the merged bars, fractals, strokes, segments and centers of the shared code in `src/chanlab/algo/`, and from plain measures of price and volume. The buy and sell points and the divergence 背驰 inside them are taken as memo 037 coded them, since their definitions are still proposals [4, 5]. New entry rules, position size and other markets are left out.

The data are the two real price series in TDS. At stroke level in the strong mode, soybean meal at 15 minutes gives 69 signals, and coking coal gives 269 at 1 minute and 67 at 5 minutes [2]. The two coking coal sets are the same market over the same months, so they count as one piece of evidence. This is enough to build the method and find its errors, but not to show that a strategy has been improved. More years of data are needed for that.

### Order of Work

The remaining sections are proposed as follows, and each is written once the one before it is agreed:

1. Section 001 lists the features and the bar at which each becomes known.
2. Section 002 fixes the outcome of each signal, its costs and the trades still open at the end.
3. Section 003 chooses the model and the limit below which a signal is skipped.
4. Section 004 splits the data by time and sets the test against the unchanged strategy before it is run.
5. Section 005 reports the result, including a result of no effect.

## References

1. [Memo 037, 缠论三类买卖点回测](memoWX_037_ChanBacktest.md), sections 000, 004 and 005.
2. [Memo 037 backtest results](../../artifacts/mas/memo037-chan-backtest/results/results.json), primary stroke-level runs, fields `count`, `rewrites` and `hindsight`.
3. [Lesson 68, 走势预测的精确意义](../../references/chan_theory/068.md).
4. [Memo 048, Chan_beichi](memoWX_048_Chan_beichi.md).
5. [Memo 050, Chan_buysellpoint](memoWX_050_Chan_buysellpoint.md).
