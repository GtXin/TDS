# Bellbound

![Eyegorithm](memoWX_051_Bellbound/Eyegorithm_logo_crop.png)

## 000 — Background

**[Codex](../../mas/tasks/20261224-memo051-bellbound.md)** built Bellbound. Its agents checked the data and wrote, illustrated and reviewed this memo.

In Bellbound the player guides Purl, a fox courier, from Friday’s closing price to Monday’s in one jump [1].

WX047 proposed borrowing miHoYo’s colour coding and LittleBigPlanet’s stitched felt without moving the marks on a Chan chart [2]. In Fieldwork the player checks which prices three moves share as each day is added [3]. In Bellbound the chart is the course.

[Play Bellbound](../../artifacts/mas/bellbound/index.html) · [Watch gameplay](../../artifacts/mas/bellbound/gameplay.mp4)

### 000-a — Reading the Course

We start with two weekends in 001. Dates set the gaps and closing prices set the heights. In 002 the test finds a way through each sample course.

![From the first two weekend jumps to a test of whether Purl can reach the bell.](memoWX_051_Bellbound/route.png)

## 001 — Two Weekends

### 001-a — The First Jump

In Thimble Peaks the first 50 trading days in the Apple sample each have a platform. The closes set their heights on one scale [1]. Each missing calendar day widens the gap by the same amount and adds a pennant, up to three days [4].

Apple closed at $129.50 on Friday 20 February 2015. The player holds the right arrow to run and holds Space near the middle of Friday’s platform. Purl lands on Monday 23 February at $133.00, a rise of $3.50 [5][6].

![Purl jumps from 20 to 23 February. Two pennants span each weekend. A star hangs over 26 February.](memoWX_051_Bellbound/first-jump.jpg)

### 001-b — The Second Jump

The first star hangs over 26 February, day eight. The 91,287,500 shares traded that day were the most in the first 17 days [5]. The comparison includes nine later days. The game also marks the day of highest volume in days 18 to 34 and 35 to 50. Ties go to the earliest day [4].

Saturday and Sunday again leave a gap of two days. Apple closed at $128.46 on Friday 27 February. On Monday 2 March it opened at $129.25 and closed at $129.09 [5]. The gain of $0.63 from Friday’s close raises the platform. The loss of $0.16 from Monday’s open makes it coral. A gain from the open gives mint and no change gives slate [1].

![The star marks the eighth day. Monday’s close is above Friday’s close and below Monday’s open.](memoWX_051_Bellbound/readings.png)

C pauses play and the left and right arrows select a day’s prices. Purl collects stars by touching them. The bell after day 50 ends the run with or without stars [1].

## 002 — Route Check

Each start needs 49 more trading days, leaving 457 starts out of 506 [5]. A program varied the jump times for each start in three worlds [7]. All 1,371 replays reached the bell [8].

The test measures neither difficulty for players nor improvement in chart reading. Bellbound gives no trading signals and takes no orders [1].

## References

1. [Bellbound, controls and course guide](../../artifacts/mas/bellbound/README.md) and [rules for collecting stars and finishing](../../artifacts/mas/bellbound/play.js)
2. [WX047, Chan Charts in Game Styles](memoWX_047_ChanVisualStyle.md)
3. [Fieldwork, Making a Market Chart Playable](../../artifacts/mas/market-workshop/README.md)
4. [Bellbound, course construction](../../artifacts/mas/bellbound/core.js) and [pennants](../../artifacts/mas/bellbound/terrain.js)
5. [Plotly, Apple daily prices and volume](../../artifacts/mas/market-workshop/finance-charts-apple.csv)
6. [First jump, recorded landings](../../artifacts/mas/memo051-bellbound/build/first-landing.log)
7. [Bellbound, route search and replay](../../artifacts/mas/bellbound/check_routes.cjs)
8. [Route check, 24 December 2026](../../artifacts/mas/memo051-bellbound/build/routes.log)
