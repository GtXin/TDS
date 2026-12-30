# Model Prediction from Past Features

## 000 — Scope

**[Claude Code](../../mas/tasks/20261230-memo052-model-prediction.md)** drafted this section for Sid. Status: proposal, section 000 only.

A model of past features would allow a forecast of the next price move to be made at the close of a bar and checked later without argument. TDS already computes strokes 笔, segments 线段 and centers 中枢 from price bars, but these describe the price up to now and give no probability of what follows. We propose to store the structure known at one bar as a fixed row of features, and to fit a model that turns the row into a probability. The Chan features are worth keeping only if the model does better with them than without them, on bars it has never seen.

### Past Features

The problem is that a finished chart shows more than was known at the time. A turning point is confirmed only by later bars, and a completed stroke can still be redrawn when new bars arrive. In the soybean meal data of memo 037, completed strokes were changed or lost 67 times over 10,060 bars [1, 2]. The same memo ran one set of trading rules on three data sets at stroke level, once bar by bar and once on the finished chart with entry right after each turning point. After costs the finished chart made 25%, 37% and 39%, and the bar by bar run made -0.1%, 7.4% and -38.6%.

We define a past feature as a value computed only from bars up to and including bar t, and stored as it stood at the close of bar t. If a later bar redraws the chart, the stored value does not change. A value that can't be rebuilt from those bars alone is not a past feature and is left out.

### What Is Predicted

The model predicts one event. Once a new stroke is completed, two prices are set at equal distances above and below the next open, and the model gives the probability that the upper one is reached first. If neither is reached within a fixed number of bars, the row is recorded as unresolved. The distance and the number of bars are fixed before any model is fitted.

Equal distances are needed to keep the starting position from passing for skill. In memo 037 more than six in ten signals of the third kind passed the old extreme before the price returned to the center, but the price already stood closer to the extreme, and a random price would have done as well [1]. With equal distances a price without drift reaches either side first about half the time.

Lesson 68 rejects forecasts by probability and asks only that the boundaries between cases be fixed in advance [3, L68:51, L68:61], where L68:51 means lesson 68, line 51 of our copy. The two prices are such boundaries. The probability is our addition and is not part of Chan theory.

### What Is Included

The features come from the merged bars, fractals, strokes, segments and centers of the shared code in `src/chanlab/algo/`. Plain measures of price and volume are the comparison. Divergence 背驰 and the buy and sell points 买卖点 are left out at first, since their definitions are still proposals [4, 5]. Trading rules, position size and costs are also left out. A good forecast can still lose money after costs, and that needs a test of its own.

The data are the two real price series in TDS. Soybean meal at 15 minutes has 471 completed strokes in the strong mode, and coking coal has 1,861 at 1 minute and 434 at 5 minutes [2]. The two coking coal sets are the same market over the same months, so they count as one piece of evidence. This is enough to build the method and find its errors, but not to show that a market can be predicted.

### Order of Work

The remaining sections are proposed as follows, and each is written once the one before it is agreed:

1. Section 001 lists the features and the bar at which each becomes known.
2. Section 002 fixes the two prices, the number of bars and the unresolved rows.
3. Section 003 chooses the model and the plain model it has to beat.
4. Section 004 splits the data by time and sets the test before it is run.
5. Section 005 reports the result, including a result of no effect.

## References

1. [Memo 037, 缠论三类买卖点回测](memoWX_037_ChanBacktest.md), sections 000, 004 and 005.
2. [Memo 037 backtest results](../../artifacts/mas/memo037-chan-backtest/results/results.json), primary stroke-level runs, fields `pieces`, `rewrites` and `hindsight`.
3. [Lesson 68, 走势预测的精确意义](../../references/chan_theory/068.md).
4. [Memo 048, Chan_beichi](memoWX_048_Chan_beichi.md).
5. [Memo 050, Chan_buysellpoint](memoWX_050_Chan_buysellpoint.md).
