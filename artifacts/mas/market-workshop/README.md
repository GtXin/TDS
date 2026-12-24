# Fieldwork · Making a market chart playable

[Open the offline exercise](index.html) · [Apple before](apple-1280.png) · [Apple after](revision-1280.png) · [Memo047 on a phone](z3-390.png)

**Design recommendation for TDS, 24 December 2026.** Give the player a small job that makes the chart easier to question. Start with three strokes, ask which prices all three share, then reveal a new session. Keep a trace of yesterday’s answer so the player can see why it changed. The reward is being able to reconstruct a chart and explain it to another person.

This is an independent exploration of [Claude’s WX047](../../../docs/memo/memoWX_047_ChanVisualStyle.md). The original memo and its review status are unchanged. The exercise runs locally, with no order entry, account, score, telemetry or game assets.

## Play these three cases

| Case | Action | What to look for |
|---|---|---|
| **An endpoint moves** | On Apple, solve the two questions or show Overlap. Choose Next day and inspect the dotted trace. | On July 10 the selected decline ends June 29 at $124.48. On July 13 it ends July 9 at $119.22. Those lows already existed by July 10. The selected interpretation changed. |
| **The box and its evidence** | Switch to Memo047. Select A, B and C in turn. Find the two edges and follow the return beyond the box. | The lowest candle in the three strokes is 2549. The floor of their common band is 2555. A different question asks when the center ends. |
| **No band** | On Apple drag the slider fully right. Solve, then open Remix and choose the preceding group. | The last three have a highest low of $119.22 and a lowest high of $116.89. No price satisfies both. Moving one stroke earlier restores an overlap. A valid answer can be “none.” |

![Revision of the last stroke on July 13](revision-1280.png)

**The opening surprise.** The last endpoint falls $5.26, but the common floor falls only $1.12. The other two strokes share a low of $123.36. That becomes the limiting low once C reaches $119.22. The ceiling remains $132.97. The faint violet dot is yesterday’s interpretation rendered on today’s axes. It does not depict a trade.

## What the games teach

### miHoYo · Make the same place readable at different depths

1. **Genshin Impact.** In the [developers’ discussion of layered maps](https://www.hoyolab.com/article/19475214), underground spaces created a concrete navigation problem. Different spaces could occupy the same map position. For TDS, an identical date can be part of a candle, a stroke, a segment and a center. Let a selected date persist through layer changes. Keep the same price axis and a quiet outline of the parent. Show the level in words such as 笔 or 线段. WX047’s stars risk suggesting quality or confidence. A thicker enclosing line can distinguish the parent without ranking it as a better opportunity.
2. **Genshin’s rendering.** [Famitsu’s account of Cai Haoyu’s GDC talk](https://www.famitsu.com/news/202107/23228135.html) describes the floor on tree shading. The transferable idea is controlled contrast. In the exercise a dark backing separates the gold path from the candles. A layer switch lets the reader recover any concealed wick. For a production view test the smallest wick, the crossing of two lines and the doji before adding texture.
3. **Honkai: Star Rail.** WX047 leaves the third principle unanswered. The [GDC 2025 slides, page 7](https://media.gdcvault.com/gdc2025/Slides/An_ChengNan_Honkai%2BStar%2BRail.pdf#page=7) list immersive, simple and expandable. [Chinese coverage](https://www.10100.com/article/1270291) distinguishes these principles from the three experience goals. Give the reader a role, one decision per step, and new cases that reuse the same controls. A battle queue has a known order. An unobserved market has no such queue. Show a history of observed revisions, with alternative conditions for what could happen next left unordered.
4. **Zenless Zone Zero.** The [official version 1.4 announcement](https://blog.playstation.com/2024/12/06/zenless-zone-zero-launches-version-1-4-december-18/) describes replacing the TV presentation in the prologue through Chapter 3. That scope matters. It is evidence of a redesign, not a controlled test of grids. Use a storyboard for a voluntary recap. In the main view let one click advance the data without making the reader traverse a map. For side-by-side comparisons lock both axes or draw the previous path directly on the current scale.

### LittleBigPlanet · Give the learner the author’s tools

1. **Materials have jobs.** [Kareem Ettouney’s Develop talk coverage](https://www.gamedeveloper.com/game-platforms/develop-2009-i-littlebigplanet-i-s-cohesive-chaos) connects the handmade art direction to creative authorship. A stitched strip here is an object the reader can select. The same letter appears on its stroke. A future drag gesture should snap a copy into a comparison tray. The market observations stay fixed.
2. **Levels as construction kits.** [PlayStation’s gallery-level description](https://blog.playstation.com/2010/03/29/littlebigplanet-this-week-in-dlc-6/) describes playing a level and acquiring its building materials. The [Vita demonstration](https://blog.playstation.com/?p=57407) shows a small playable maze made rapidly through direct manipulation. The equivalent in TDS is Remix. Choose a session and three adjacent strokes, then give another reader the recipe. A future export should include the dataset digest, cutoff, rule version, selected anchors and a question. The recipient should solve before seeing the author’s interpretation.
3. **Logic needs inspection.** [Media Molecule’s own debugging anecdote](https://www.mediamolecule.com/blog/article/emails_from_the_molecule_help) describes the problem of nested logic chips. Expand one dependency at a time. For the floor show three lows, highlight the largest, then link back to its raw candle. Keep editable observations distinct from scanner output. A wire from hand-picked MACD windows to a buy badge would falsely imply a tested rule.
4. **Version the level.** [Media Molecule’s backward-compatibility notes](https://www.mediamolecule.com/blog/article/littlebigplanet_backwards_compatibility) describe earlier levels behaving differently under revised physics and cameras. The TDS equivalent is a changed algorithm selecting different endpoints. Preserve the original answer and let readers explicitly compare versions. A silently updated answer key makes yesterday’s lesson impossible to audit.

**How they fit together.** The map answers “where am I?” The workshop answers “what is this made of?” The replay answers “when did I know it?” Give all three the same selected time and price. The prototype implements the workshop, layer switches and replay. A linked multi-level atlas, exported puzzles and persistent notes are future ideas.

## What I checked in WX047

| Check | Observation | Design consequence |
|---|---|---|
| Original market | The 611-bar illustration is continuous DCE soybean-meal futures, 15 minutes. | Test actual equity sessions separately. A gap across sessions is visible in the daily OHLC. A uniform session axis compresses non-trading days. |
| Four complete boxes | Re-running the memo helper and shared scanner reproduces 2778–2798, 2647–2682, 2555–2586 and 2615–2634. Terminal bars are 592, 821, 910 and 1007. Following evidence strokes end at 603, 831, 921 and 1025. | Store geometry separately from evidence. The next box starts at 1007 and extends beyond the window, so four means fully contained. |
| Z3 | A runs 2620 to 2555, B runs 2555 to 2586, C runs 2586 to 2549. The departure reaches 2659 at 910. The return ends at 2608 at 921, above 2586. | 910 is the terminal location. 921 is the return endpoint in the reconstruction. Neither establishes the first live detection time. |
| Confirmation | [Bi](../../../src/chanlab/algo/bi.py) requires unconfirmed status and no confirmation time. The [memo adapter](../memo047-visualization/figures/chandata.py) supplies endpoint times as confirmation times to the [center scanner](../../../src/chanlab/algo/_zhongshu_scan.py). | Keep all snapshot strokes dashed. A replay made by cropping the finished chart would leak future structure. The Apple example recomputes each prefix. |
| Divergence | The same helper reproduces negative histogram sums of 105.6015 and 37.0998, ratio 0.3513. Window choice is manual. | Retain as an arithmetic exercise only. Hide buy badges until their rules and evidence times can be tested. |
| Figure 15 | Original PNG border midlines at rows 429/543, 428.5/542.5 and 429/543. All separations are 114 px. The [drawing code](../memo047-visualization/figures/make_figures.py) keeps only wholly contained strokes in the two styled panels. The baseline also shows 795→810 and 921→948 clipped to the frame. | Border placement passes this narrow check. Visible stroke coverage differs. Clip intersecting lines at the viewport and do not create new endpoints at the crop. No blanket certification of all figures. |

## What to measure before shipping

[Kim, Reinecke and Hullman](https://idl.uw.edu/papers/explaining-the-gap) found recall and comprehension benefits from eliciting predictions and self-explanation with feedback. That motivates a learning experiment. It provides no evidence of trading profitability. The [UK FCA experiment](https://www.fca.org.uk/publications/fca-research/research-note-digital-engagement-practices-trading-apps-experiment) tested four digital engagement features with over 9,000 consumers. The [Ontario Securities Commission simulation, p. 44](https://www.osc.ca/sites/default/files/2022-11/inv_research_20221117_gamification-of-retail-investing_EN.pdf#page=44) found 39% more trades in its points group than in the control group. These experiments do not estimate the effect of this particular exercise. They give a practical reason to exclude order points, urgency prompts, profit rankings and daily streaks.

WX047 §004.c draws too broad a conclusion from the [SEC withdrawal](https://www.sec.gov/rules-regulations/2025/06/s7-12-23). Withdrawal of one proposal does not establish that federal concerns disappeared. For example, [Regulation Best Interest](https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/regulation-best-interest) addresses covered broker-dealer recommendations to retail customers. This exploration makes no jurisdictional compliance determination.

**Proposed reading test.** Compare a plain labeled chart, the same chart with styled marks, and the styled interactive exercise. Give each participant different but matched examples in counterbalanced order. Include a disjoint triple and a retroactively revised endpoint. Match study time and test everyone afterward on unseen plain charts. Record exact band accuracy, mistaken claims that a terminal bar was knowable then, time to locate a wick, and explanations of the limiting stroke. Repeat on unseen charts one week later. Separate novice and experienced readers. Keep the interactive version only if it improves transfer without harming price reading or increasing false certainty. No participant study was conducted.

## Reproduce and audit

The [raw CSV](finance-charts-apple.csv) was retrieved 2026-12-24 from [Plotly’s repository](https://raw.githubusercontent.com/plotly/datasets/master/finance-charts-apple.csv) as used in its [candlestick example](https://plotly.com/python/candlestick-charts/). SHA-256 is 24c7604edfd5afe862ddb9f9535e2fd7351f43711bfc442bca52055e15e37bcd. Only the first 150 sessions are embedded. Dates are labels stored at UTC midnight, not exchange execution times. Input uses OHLC and volume as supplied, excluding Adjusted and vendor bands. This historical teaching sample has no independent corporate-action audit.

Run from the TDS root with the project dependencies, Pillow, Playwright and Chrome available.

~~~sh
PYTHONPATH=src .venv/bin/python artifacts/mas/market-workshop/build.py
.venv/bin/python artifacts/mas/market-workshop/pixels.py
.venv/bin/python artifacts/mas/market-workshop/verify.py
~~~

The builder uses merged K-line initialization UP, rule 015, fractals 019 and strong strokes 029 on prefixes of 60 through 150 sessions. It calls the existing WX047 loader for the separate retrospective example. The stock band is the intersection of selected ranges, an exercise in the scanner’s three-input seed condition. It does not implement sequential center selection or confirm a signal. All history is embedded for offline use, so this is a practice tool, not a sealed test.

Pixel checks count rows containing at least 25 exact border-color pixels in the original 1849 × 695 PNG. Browser checks compare SVG geometry against a separate coordinate calculation at 1280 and 390 CSS pixels. Each width passed 21,443 coordinate comparisons across 91 default stock snapshots plus Z3, with maximum discrepancy below 0.001 CSS px. These checks cover wicks, stroke bounds and available band rectangles. They do not measure perceptual accuracy or guarantee identical rasterization on other devices.
