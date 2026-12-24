# Stylized / game-art visualization of financial time series and Chan theory (缠论) structures

Scope note: researched 2026-12-23 with ~20 search/fetch calls. Items marked **[unverified]** come from secondary pages or search snippets that were not opened in full. miHoYo and LittleBigPlanet art-direction specifics are outside this note (other researchers); this note covers finance/Chan visualization, perception rules, precedents, rendering tech, and regulation.

## 1. How existing Chan tools draw merged K-lines, 分型, 笔, 线段, 中枢, 背驰, 买卖点 and nested levels

### Takeaway
The open-source reference tools use a thin, mostly categorical-colour vocabulary on a standard candlestick base: chan.py (matplotlib) draws 笔 black, 线段 thick green, 中枢 orange outlined boxes, buy points red / sell points green arrows, MACD in a separate lower panel, and each element sits behind its own toggle. Commercial TradingView scripts add a convention a skin should keep: solid lines mean confirmed structure, dashed lines mean structure that can still change.

### Cited Findings
**chan.py (Vespa314)**: https://github.com/Vespa314/chan.py
- Two drivers: `CPlotDriver` for static charts and `CAnimateDriver` for step-by-step replay (used with `trigger_step`). Default engine is matplotlib. The README says the element data can be extracted and drawn with any engine, for example bokeh — [chan.py README](https://github.com/Vespa314/chan.py)
- `plot_config` switches (all default False): `plot_kline`, `plot_kline_combine` (merged K-lines), `plot_bi` (笔), `plot_seg` (线段), `plot_eigen` (特征序列, debugging), `plot_zs` (中枢), `plot_segseg` / `plot_segeigen` / `plot_segzs` / `plot_segbsp` (next nested level: segment-of-segments and its pivots and buy/sell points), `plot_bsp` (theoretical buy/sell points), `plot_cbsp` (strategy buy/sell points), `plot_macd` (separate panel below), plus `plot_boll`, `plot_mean`, `plot_channel`, `plot_tradeinfo`, `plot_demark`, `plot_rsi`, `plot_kdj`, `plot_marker`. Switches can be set per level (multi-level 区间套 views) — [chan.py README](https://github.com/Vespa314/chan.py)
- Default `plot_para` styling: `bi.color='black'` (with `show_num`, `disp_end`, `sub_lv_cnt`); `seg.color='g'`, `width=5`, optional `plot_trendline` with `trendline_color='r'`; `zs.color='orange'`, `linewidth=2`; `bsp.buy_color='r'`, `sell_color='g'`, drawn as solid arrows; `cbsp` uses the same colours as dashed markers, with `plot_cover` and `show_profit`; `kl.rugd=True` (red up / green down); `eigen.color_top='r'`, `color_bottom='b'`; `boll` mid black, upper blue, lower purple; `figure.w=20`, `h=10`, window controls `x_range`, `x_bi_cnt`, `x_seg_cnt`, `x_begin_date`, `x_end_date`, `grid` — [chan.py README](https://github.com/Vespa314/chan.py)
- README images (relative to `https://github.com/Vespa314/chan.py/blob/main/`): `Image/chan.py_image_5.png` (static demo), `Image/chan.py_image_6.gif` (animated replay), `Image/chan_trendline.png`, `Image/plot_cbsp.png`, `Image/marker.png`, `Image/demark.png` — [chan.py README](https://github.com/Vespa314/chan.py)

**czsc (zengbin93, repo now under `waditu/czsc`)**: https://github.com/waditu/czsc
- The README says visualization uses **plotly + lightweight-charts** with HTML output: `czsc.utils.plotting.kline` returns a plotly Figure with Chan structures; `czsc.utils.plotting.lightweight` produces self-contained lightweight-charts HTML with multi-period views and signal overlays; entry points are `plot_czsc`, `plot_czsc_trader`, `plot_czsc_signals` (e.g. `plot_czsc(chart, output="html", path="czsc.html")`) — [czsc README](https://github.com/waditu/czsc)
- The README covers 分型, 笔, 线段 and 中枢. It does not specify MACD or 买卖点 rendering or colours — [czsc README](https://github.com/waditu/czsc)
- Demo GIF: `https://github.com/waditu/czsc/raw/master/docs/images/czsc-demo.gif` (Chan structures on simulated data) — [czsc README](https://github.com/waditu/czsc)
- Version 1.0.x moved to a Rust core and is not compatible with 0.9.x. The repo shows ~6.7k stars — [czsc README](https://github.com/waditu/czsc)

**TradingView Chan scripts**
- "ChanLun [Zizai] Pro, Pivot Divergence BuySell Points" claims the full hierarchy: fractals → strokes → segments → pivots → trend types, plus divergence and the three classes of buy/sell points. It draws **solid lines for confirmed structure and dashed lines for active structure that may still change**, and describes the pivot box as "the natural target and the natural stop". Type 1/2 signals show only on the chosen level. It claims not to redraw except for the newest strokes **[vendor claim, unverified]** — [TradingView script Tk4aMdCC](https://in.tradingview.com/script/Tk4aMdCC/)
- "ChanLun Pro" is invite-only, with little rendering detail — [TradingView ChanLun Pro](https://cn.tradingview.com/script/4V66pXJ9-ChanLun-Pro)
- Chinese TradingView usage notes mention user-defined colour schemes and a "fixed colour per level" display mode, and stroke variants (老笔: at least 5 normalized K-lines; 新笔; 4K笔). There is also an "A0 起推" base-period setting (default 1-minute; a larger A0 is needed on daily charts because of compute cost) — [TradingView 缠论指标使用说明](https://cn.tradingview.com/chart/SPX/gXzI4kSF/); [BTCUSDT idea](https://cn.tradingview.com/chart/BTCUSDT.P/X3UCaoMO/)

**通达信 (TDX) plugins**
- CSDN posts describe TDX plugins that support 严格笔, 缺口成笔, 线段, 笔中枢 and 线段中枢, called up with formula codes such as `FB` / `FD` / `ZSLX` to draw 笔, 线段 and 中枢/走势类型 **[2020 blog claim, unverified]** — [CSDN blog qhgary](https://blog.csdn.net/qhgary)

### Inferences
- A skin should keep the existing *semantic* layering (K-line < merged K-line < 笔 < 线段 < 中枢 < 买卖点, with MACD in a separate pane) and make each layer a toggle, as chan.py does. Line weight should grow with level (chan.py: 笔 thin, 线段 width 5). This matches how users already read these charts.
- Confirmed and provisional structure should look clearly different (solid vs dashed, or in a game skin "inked" vs "pencil/ghost"). This is the one honesty convention a skin must keep, because the last 笔 or 线段 can still change.
- chan.py's colours (buy red, sell green, `rugd=True`) follow the Chinese convention. A skin for Western users needs a convention switch (see §2).

### Gaps
- No primary documentation was found for 同花顺 or Futu (富途) Chan plugins, or for official TDX colour defaults. Futu/同花顺 rendering is unknown.
- czsc's exact colours and MACD-area (背驰 area) rendering were not stated in the README. The source code (`czsc/utils/plotting/*`) would need reading.
- How each tool shades MACD histogram areas for 背驰 comparison was not confirmed for any of them.

## 2. Perception and integrity rules a stylized skin must not break

### Takeaway
Position on a common scale is the most accurate channel, so candle OHLC positions, 中枢 box top and bottom (ZG/ZD) and stroke endpoints must stay geometrically exact. Embellishment can improve long-term memorability without hurting accuracy *if it does not distort the data marks*, but sketchy rendering measurably degrades area judgements. Up/down colour meaning flips between mainland China and the West.

### Cited Findings
- Cleveland & McGill, "Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods," JASA 79(387), 1984. The commonly cited ranking runs from position on a common scale (most accurate) to position on non-aligned scales, length, angle/slope, area, volume and colour/shading. Some course material presents it as a *hypothesized* ordering. The paper tested position-length (bars) and position-angle (bar vs pie). Heer & Bostock (2010) replicated it with crowdsourcing — [PKU course PDF of the paper](https://vis.pku.edu.cn/course/visclass_f25/material/Graphical_perception.pdf); [Heer & Bostock crowdsourcing paper](https://homes.cs.washington.edu/~jheer/files/jheer-crowdflower.pdf); [UW CSE442 lecture](https://courses.cs.washington.edu/courses/cse442/25au/lectures/CSE442-Perception.pdf)
- Tufte's "chartjunk" and data-ink ratio (The Visual Display of Quantitative Information, 1983): non-data ink should be minimized — [Wikipedia: Chartjunk](https://Www.wikipedia.org/wiki/Chartjunk); see also the EU data-vis guide on minimal vs rich design — [data.europa.eu guide](https://data.europa.eu/apps/data-visualisation-guide/chart-junk-and-data-ink-minimalistic-vs-rich-design)
- Bateman, Mandryk, Gutwin, Genest, McDine, Brooks, "Useful Junk? The Effects of Visual Embellishment on Comprehension and Memorability of Charts," CHI 2010, pp. 2573–2582. They compared Nigel Holmes embellished charts with plain equivalents. Interpretation accuracy did not differ significantly, and long-term recall (2–3 weeks) was better for embellished charts. The authors explicitly do *not* recommend embellishment in general — [paper PDF (MIT)](https://vis.csail.mit.edu/classes/6.859/readings/pdfs/Bateman-UsefulJunk.pdf); critique by Stephen Few (2011) — [Few11 PDF](https://webspace.science.uu.nl/~telea001/uploads/VACourse/Few11.pdf)
- Borkin, Vo, Bylinskii, Isola, Sunkavalli, Oliva, Pfister, "What Makes a Visualization Memorable?" IEEE InfoVis 2013. Recognizable pictograms/human-recognizable objects and unusual chart types increased memorability; common chart types were less memorable; titles are what people recall most. The authors warn that memorable is not the same as good — [Harvard VCG page](https://vcg.seas.harvard.edu/publications/20130101-what-makes-a-visualization-memorable); [Harvard SEAS news](https://seas.harvard.edu/news/making-visualizations-more-memorable)
- Wood, Isenberg, Isenberg, Dykes, Boukhelifa, Slingsby, "Sketchy Rendering for Information Visualization," IEEE TVCG 18(12):2749–2758, 2012 (InfoVis 2012, doi 10.1109/TVCG.2012.262). Sketchy rendering of primitives (Handy library for Processing, with a JS version). **Relative area judgement is compromised by sketchiness, and the effect depends on shape.** Where sketchiness is obvious, engagement and willingness to annotate rise. Rationale: precise rendering signals authority/finality, sketchy rendering signals provisional, human input — [City Research Online PDF](https://openaccess.city.ac.uk/id/eprint/1274/1/wood_sketchy_2012.pdf); [Isenberg project page](https://tobias.isenberg.cc/p/Wood2012SRI)
- Colour convention: mainland China uses red = up and green = down (reverse of the US), usually explained by red's lucky connotation. Japan (TSE) also uses red for advances. **Hong Kong is reported to use the Western scheme** — [Benzinga explainer](https://www.benzinga.com/general/education/21/10/23258001/did-you-know-you-dont-want-to-be-in-the-green-if-youre-trading-in-china-japan-or-taiwan); [Fortune 2015](https://fortune.com/2015/09/02/heres-what-you-may-not-know-about-the-chinese-stock-market). A 2014 PLoS ONE study found red-colour effects reverse for Chinese stockbrokers versus students, so the meaning is learned — [DOAJ record](https://doaj.org/article/625ec8a2bf2744b9a91eda8112faec65)
- Spiral/radial time-series: Weber, Alexa, Müller, "Visualizing Time-Series on Spirals," InfoVis 2001 (doi 10.1109/INFVIS.2001.963273). Spirals support finding *periodic* structure in large datasets, and there is a 3D extension — [paper PDF](https://vis.pku.edu.cn/course/datavis_f23/material/Visualizing_Time-Series_on_Spirals.pdf)

### Inferences
- **Non-negotiables for the skin:** (a) OHLC, 笔 and 线段 endpoints and 中枢 ZG/ZD edges are positional data and must be drawn exactly on a linear (or explicitly labelled log) price axis. Wobble, bowing and perspective must not move them. (b) Do not encode 背驰 MACD *area* comparisons with sketchy or textured fills, because Wood et al. found sketchiness hurts area judgement. Give the numeric area ratio or use aligned bars. (c) Textures and backgrounds belong behind the data. Bateman's chart images were embellished *around* the data, not distorting it.
- Sketchy rendering's "provisional" connotation (Wood et al.) maps naturally onto Chan's unconfirmed last stroke/segment: hand-drawn/pencil for provisional, crisp ink for confirmed. This gives a game style a semantic job instead of a decorative one.
- Radial/"tiny planet" or 3D/2.5D layouts turn the price axis into angle/radius or depth, which ranks lower in Cleveland & McGill and distorts equal price moves at different radii. Keep them for overview or "map" screens, not for analysis panes. Spirals suit periodicity, but Chan structure is not periodic.
- Up/down colour must be a user setting, not baked into the art. Red/green alone also fails for red-green colour-vision deficiency, so pair hue with shape (hollow vs filled body) or luminance.

### Gaps
- No primary source was fetched for colour-blind-safe palettes (e.g. Okabe–Ito, ColorBrewer) or for prevalence figures. Add them from primary sources before citing.
- Tufte's original book was not consulted directly. The data-ink claim is cited via secondary pages.
- No study was found that measures candlestick-reading accuracy under stylized or 3D rendering specifically.

## 3. Precedents of gamified or illustrated finance and data UIs

### Takeaway
The best-documented precedent is negative: Robinhood's confetti and game-like features drew a Massachusetts enforcement action and SEC scrutiny, and celebratory imagery was removed or banned. The humanistic, hand-drawn data tradition (Lupi, Dear Data) is the positive precedent for an illustrated style that stays honest about data.

### Cited Findings
- Robinhood scrapped its first-trade confetti on 2021-03-31 after scrutiny from politicians and regulators and replaced it with "more sedate" shapes and colours. Confetti had also marked other "firsts" (first deposit, premium upgrade) — [CNBC](https://www.cnbc.com/2021/03/31/robinhood-gets-rid-of-confetti-feature-amid-scrutiny-over-gamification.html); [Bloomberg](https://www.bloomberg.com/news/articles/2021-03-31/robinhood-ditches-its-confetti-animation-following-criticism)
- Giorgia Lupi's "Data Humanism" manifesto (2017) pairs 13 big-data principles with humanistic counterparts and treats data as human experience, including imperfection and context. Dear Data (Lupi and Stefanie Posavec): a year of weekly hand-drawn data postcards, published as a book in 2016, and the originals entered MoMA's collection — [Lupi manifesto](https://giorgialupi.com/data-humanism-my-manifesto-for-a-new-data-wold); [Pentagram: Dear Data](https://www.pentagram.com/work/dear-data); [Wikipedia: Giorgia Lupi](https://en.wikipedia.org/wiki/Giorgia_Lupi)
- Nigel Holmes-style illustrated charts are the stimulus set behind "Useful Junk?" — [Bateman et al. 2010](https://vis.csail.mit.edu/classes/6.859/readings/pdfs/Bateman-UsefulJunk.pdf)

### Inferences
- For a trading-related product, the game style should sit in *structure explanation* (teaching 中枢 and 买卖点, replay as in chan.py's `CAnimateDriver`) rather than in trade-execution reward loops. Rewarding trades with celebration is exactly what regulators targeted.

### Gaps
- Primary sources were not gathered for Bloomberg terminal vs consumer-app design, Duolingo-style progress mechanics, Nintendo-like UIs, data comics (e.g. Bach et al.), or game HUDs used as dashboards. These remain open.

## 4. Technical options to render such skins on the web

### Takeaway
The proven pattern is a fast 2D candle base (Canvas 2D such as lightweight-charts, ECharts, or WebGL) with a stylized overlay for Chan structures (rough.js/SVG for hand-drawn, three.js toon materials for an anime/cel look). Keep candles on the fast path and limit the expensive styling to a few hundred structure objects.

### Cited Findings
- TradingView lightweight-charts renders with Canvas 2D (not WebGL). A GitHub discussion reports ~40k bars as the smooth limit on an M1 in Chrome, and a maintainer notes visible bars are bounded by pixel width — [lightweight-charts discussion #1192](https://github.com/tradingview/lightweight-charts/discussions/1192)
- One unofficial benchmark (Apple M5, headless Chromium) measured initial render: 1,000 candles lightweight-charts 33.2 ms vs ECharts 33.8 ms; 5,000 candles 16.2 ms vs 8.5 ms; a WebGL renderer 0.6–1.4 ms **[single unofficial run]** — [chart-benchmark](https://github.com/will-march/chart-benchmark)
- rough.js: <9 kB, MIT, Canvas and SVG; primitives line/curve/arc/polygon/circle/ellipse/SVG path; options `roughness`, `bowing`, `fill`, `fillStyle` (hachure default, solid, zigzag, cross-hatch, dots, dashed, zigzag-line), `fillWeight`, `hachureAngle`, `hachureGap`, `stroke`, `strokeWidth` — [rough.js repo](https://github.com/rough-stuff/rough). The repo page did not show a seed option. Deterministic redraw (no jitter on pan or zoom) needs checking in the wiki **[unverified]**.
- Handy (Wood et al.) provides sketchy rendering for Processing with a JS version — [Isenberg project page](https://tobias.isenberg.cc/p/Wood2012SRI)
- three.js `MeshToonMaterial` gives cel shading, and `gradientMap` (a small texture with nearest filtering) sets the stepped bands — [three.js MeshToonMaterial docs](https://threejs.org/docs/pages/MeshToonMaterial.html). `OutlineEffect` (`three/addons/effects/OutlineEffect.js`) draws toon outlines and works with WebGLRenderer only — [three.js OutlineEffect](https://threejs.org/docs/pages/OutlineEffect.html). For WebGPURenderer, `ToonOutlinePassNode` outlines meshes using MeshToonMaterial/MeshToonNodeMaterial — [three.js ToonOutlinePassNode](https://threejs.org/docs/pages/ToonOutlinePassNode.html)
- czsc already exports lightweight-charts HTML with multi-period views, which is a working base for overlays — [czsc README](https://github.com/waditu/czsc)

### Inferences
- Architecture suggestion: candles and MACD go in a lightweight-charts or ECharts canvas. 笔, 线段 and 中枢 go in an overlay layer (SVG + rough.js or Canvas) using the same price↔pixel transform, so positions stay exact. Sketchiness should affect only stroke texture and fill, never the anchor coordinates. Use a fixed per-object seed so shapes don't "boil" on redraw.
- A toon-shaded 3D (three.js) view of 中枢 as layered "platforms" by level suits a LittleBigPlanet/miHoYo "level map" overview. Its perspective distortion means it should not replace the 2D analysis pane.
- Paper/felt textures via SVG filters (`feTurbulence` + `feDisplacementMap`/lighting) are standard but cost a lot when applied per element. Apply them once to a background layer.

### Gaps
- Not verified this pass: ECharts candlestick `large`/`largeThreshold`/`progressive` options and defaults (the options page did not render for the fetcher), PixiJS performance, Lottie/dotLottie for animated markers, SVG filter performance numbers, three.js `OutlinePass` (postprocessing) docs.

## 5. Ethics and regulation of gamified trading

### Takeaway
Regulators have treated game-like trading features, especially celebratory animation tied to trades, as harmful engagement practices. Massachusetts won a $7.5M settlement in 2024 that bans celebratory imagery for MA accounts. The SEC's federal rulemaking on the topic was withdrawn in June 2025, so the risk now sits mainly with state regulators and in reputation.

### Cited Findings
- SEC Request for Comment on "digital engagement practices" (behavioral prompts, differential marketing, game-like features, analytics), issued 2021-08-27, with a 30-day comment period after Federal Register publication (file S7-10-21) — [Fortune](https://fortune.com/2021/08/27/robinhood-sec-inquiry-gamification-trading/); [Bloomberg](https://www.bloomberg.com/news/articles/2021-08-27/sec-seeks-comment-on-game-like-features-used-by-online-brokers); comment letters e.g. [S7-10-21 letter](https://sec.gov/comments/s7-10-21/s71021-9315815-260050.pdf)
- Massachusetts Securities Division complaint (December 2020, Docket E-2020-0047) alleged Robinhood sought "continuous and repeated engagement" via push notifications, "most popular" lists, confetti and similar features, and that users could tap a fake credit card up to 1,000 times a day to move up a waitlist — [Fortune](https://fortune.com/2021/08/27/robinhood-sec-inquiry-gamification-trading/); [Better Markets comment letter (S7-10-21)](https://www.sec.gov/comments/s7-10-21/s71021-9316165-260078.pdf)
- Settlement 2024-01-18: $7.5M fine. Robinhood must cease celebratory imagery for Massachusetts accounts and hire an independent compliance consultant to review its remaining digital engagement practices. Robinhood did not admit the allegations ("We reject the premise that any part of our app… is 'gamified'") — [MA consent order](https://www.sec.state.ma.us/divisions/securities/download/RH-Consent-Order.pdf); [InvestmentNews](https://www.investmentnews.com/regulation-legal-compliance/robinhood-to-pay-75m-to-settle-massachusetts-charges/248214); [Vinson & Elkins](https://velaw.com/insights/game-over-robinhood-pays-7-5-million-to-resolve-gamification-securities-violations)
- The SEC's 2023 "predictive data analytics" conflicts proposal (successor to the DEP inquiry) was among 14 proposals withdrawn on 2025-06-12 (effective 2025-06-17) — [Sullivan & Cromwell via CLS Blue Sky](https://clsbluesky.law.columbia.edu/2025/06/23/sullivan-cromwell-discusses-sec-withdrawal-of-14-proposed-rules/); [Paul Hastings](https://www.paulhastings.com/thought-leadership/sec-withdraws-14-pending-rule-proposals)

### Inferences
- Design guardrails for a game-styled Chan chart: no celebration, sound or reward tied to placing trades or to "buy point hit"; label 买卖点 as analytical classifications, not recommendations; show provisional status. Engagement mechanics (streaks, points) are safer on learning content than on trading actions.

### Gaps
- Not checked: China (CSRC) or Hong Kong (SFC) rules on gamified trading apps, EU/ESMA or UK FCA statements on gamification, and any 2026 developments after the June 2025 withdrawal.
