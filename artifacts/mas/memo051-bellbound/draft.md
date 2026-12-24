# Bellbound

![Eyegorithm](memoWX_051_Bellbound/Eyegorithm_logo_crop.png)

## 000 — Background

In Bellbound the player guides Purl, a fox courier, from Friday’s closing price to Monday’s in one jump. WX047 proposed keeping Chan chart marks fixed while borrowing miHoYo’s use of colour and LittleBigPlanet’s stitched felt [1]. In Fieldwork the player checks which prices three moves share as each new day appears [2]. Bellbound makes the chart itself the course [3].

[Play Bellbound](../../artifacts/mas/bellbound/index.html) · [Watch the run](../../artifacts/mas/bellbound/gameplay.mp4)

### 000-a — Reading the Course

Prices set the rise and missing dates set the gap. We compare two weekends in 001 and check the routes in 002.

![Two weekend jumps lead to a check of which courses Purl can finish.](memoWX_051_Bellbound/route.png)

## 001 — Two Weekends

### 001-a — The First Jump

Thimble Peaks has 50 dated platforms, one for each day Apple stock traded. The closing price sets each platform’s height on a common scale [3]. Each missing calendar day widens the gap equally and adds a pennant, up to three [4].

The player opens `index.html` offline and holds the right arrow to run. Apple closed at $129.50 on Friday 20 February 2015. Holding Space at the edge takes Purl across two pennants to Monday 23 February at $133.00, a rise of $3.50 [3][5].

![Purl jumps over two pennants. A star hangs over 26 February, ahead of the next gap.](memoWX_051_Bellbound/first-jump.jpg)

### 001-b — The Second Jump

Purl collects the star over 26 February by touching it. That day had the highest volume in days 1–17, with 91,287,500 shares traded [5]. To place the star the game needs all 17 days. The same rule applies to days 18–34 and 35–50, with the earliest tied day winning [4].

The next gap is just as wide. Apple closed at $128.46 on Friday 27 February. On Monday 2 March it opened at $129.25 and closed at $129.09 [5]. The close is $0.63 above Friday’s close but $0.16 below Monday’s open, so the higher platform is coral. A close above the open gives mint and a tie gives slate [3].

![Day 8 has the highest volume of the first 17 days. The 2 March close is above Friday’s close and below Monday’s open.](memoWX_051_Bellbound/readings.png)

Pressing C pauses the run for price checks with the arrow keys. The bell past day 50 ends the run with or without stars [3].

## 002 — Route Check

The 506 Apple trading days give 457 overlapping runs of 50 days [5]. A program held right and searched for jump times for every start in all three worlds [6]. All 1,371 replays reached the bell [7].

The test measures neither difficulty for players nor how well they learn to read charts. Bellbound places no orders, gives no trading signals and leaves Chan rules unchanged [3].

## References

1. [WX047, Chan Charts in Game Styles](memoWX_047_ChanVisualStyle.md)
2. [Fieldwork, Making a Market Chart Playable](../../artifacts/mas/market-workshop/README.md)
3. [Bellbound, controls and course guide](../../artifacts/mas/bellbound/README.md)
4. [Bellbound, course construction](../../artifacts/mas/bellbound/core.js) and [pennants](../../artifacts/mas/bellbound/terrain.js)
5. [Plotly, Apple daily prices and volume](../../artifacts/mas/market-workshop/finance-charts-apple.csv)
6. [Bellbound, route search and replay](../../artifacts/mas/bellbound/check_routes.cjs)
7. [Route check, 24 December 2026](../../artifacts/mas/memo051-bellbound/build/routes.log)
