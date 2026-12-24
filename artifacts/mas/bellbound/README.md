# Bellbound

[Play offline](index.html) · [Watch 25 seconds of gameplay](gameplay.mp4) · [See the night course](shot-2-411.jpg)

Purl, a little fox courier, has 50 trading days to cross before ringing the closing bell. Hold **→** to set off. At the first weekend, hold **Space** for a high jump. Release it and press it again in midair for a second leap.

![Purl in flight over the felt price platforms](shot-0-255.jpg)

| Action | Keyboard |
|---|---|
| Run | Left and right arrows or A and D |
| Jump, then jump again in the air | Space, W or ↑ |
| Pause, switch courses, change music or reduce motion | Esc or P |
| Restart at the last flag | R |
| Inspect a daily candle | C, then ← or →, or move across the chart |
| Show the price line on the course | L |
| Toggle sound or full screen | M or F |
| Select and activate a menu item | Tab and Enter |

On touchscreens hold a direction with one finger and tap the up arrow with another. Land on the wind-up bugs to bounce. Gold spools launch Purl to the suspended walkways. The final course also has updrafts. Two flags save progress within the current run. Falling keeps the buttons and stars. Ringing the bell completes a course even if you missed a star.

## What the terrain means

| World | AAPL dates in 2015 | Route |
|---|---|---|
| Thimble Peaks | February 17 – April 28 | Mountain village, brass buttons and spring spools |
| Lantern Sound | April 29 – July 9 | Lanterns, blossom trees and moving walkways |
| Starlace Pass | July 10 – September 18 | Moonlight, wind vents and mechanical stars |

- **Height** follows the actual daily close, linearly mapped using the lowest low and highest high of the chosen 50 sessions. Scaling is local to each course. Flat windows are centered. The unlabeled runway at each end is scenery.
- **Color** compares close with open. Mint means up, coral down, slate unchanged. The small sewn marks repeat that information with arrows or a dash.
- **Distance** includes a gap for missing calendar days. Each platform spans 156 world units. Each missing day adds 58, capped at three days for playability. Missing rows in an imported file can produce the same gaps as weekends or holidays. The paused chart gives every session equal space.
- **The three stars** mark the highest-volume session within days 1–17, 18–34 and 35–50, with the first winning ties. Their height is a jump challenge. Volume bars on the market map show the actual relative amounts.
- **Other objects** are game design. Buttons, bugs, springs, flags and the closing bell carry no trading signals. This is a historical platformer. There are no simulated orders, return forecasts or trading rewards. The artwork, animation, music and controls were created for this experiment.

## Play a different stock

Choose **C → New dates → Open my CSV**. Use a comma-separated file up to 8 MiB with one symbol and at least 50 unique daily observations. Include this header, with dates such as `2015-02-17`.

~~~csv
Date,Open,High,Low,Close,Volume
~~~

A single symbol prefix such as `AAPL.Open` is supported across the five numeric columns. Use positive prices, nonnegative volume and no currency symbols. Imported rows are sorted by date. The most recent 50 sessions are selected initially. Use the arrow buttons to change that selection. Prices retain their source units. Data stays in browser memory. If local storage is available the game saves audio and motion preferences and best results for built-in routes. Imported prices and filenames are never stored there.

## Provenance and verification

The [preserved Apple CSV](../market-workshop/finance-charts-apple.csv) came from [Plotly’s candlestick example](https://plotly.com/python/candlestick-charts/) via its [sample repository](https://raw.githubusercontent.com/plotly/datasets/master/finance-charts-apple.csv). The source contains 506 sessions from February 17, 2015 through February 16, 2017. The packer verifies the SHA-256 digest and uses Open, High, Low, Close and Volume as supplied. No adjustment column or Chan signal is used. [WX047](../../../docs/memo/memoWX_047_ChanVisualStyle.md) and [the earlier workshop](../market-workshop/README.md) remain separate experiments.

Open `index.html` directly. That single file includes the data and all the game code. No server, setup or network is required to play. The scripts below are for developers rebuilding or verifying from this folder, with Python 3.11+, Node, Playwright, Chrome, FFmpeg and FFprobe available.

~~~sh
python3 build.py
node check_routes.cjs --save --all
python3 test_browser.py
python3 capture.py
ffprobe -v error -show_format -show_streams gameplay.mp4
~~~

The Node check compares 22,850 session placements across all 457 windows with the input and searches for a route through each window in each world. All 1,371 combinations passed. Nine needed a wider search. The routes use rightward movement and jump timing, with no immunity or position overrides. Browser tests replayed [the three main routes](routes.json) through keyboard events at fixed simulation steps. They collected 69/77, 62/73 and 68/79 buttons and all nine stars without a retry. The [preview](gameplay.mp4) cuts between those runs at normal speed.

Separate Chrome tests exercised the offline file with a real-time clock, restart after a fall, input, checkpoint recovery, preferences, local CSV validation, replay of a long import and simulated two-finger controls at four sizes. These checks establish a traversable route on the supplied sample. They cannot guarantee every possible imported price series or substitute for human playtesting on physical phones.
