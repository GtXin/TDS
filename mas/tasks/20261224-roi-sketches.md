# Strategy and ROI sketches

## Task
- **ID:** 20261224-roi-sketches
- **Goal:** Brainstorm alternative ways to play a strategy, compare net ROI and see the effect of a feature on a historical stock replay.
- **Inputs:** WX047, WX051, KWX027 §005.c, research caveats in WX037 and WX050, the preserved Plotly Apple sample and existing TDS merged bar and fractal implementations.
- **Allowed changes:** This record, artifacts/mas/roi-sketches/, the exploration entry in CodexMemory.md and logXW.md. Preserve the game, memos, shared code and data.
- **Acceptance checks:** Working visual alternatives, identical dates and starting capital for paired runs, costs and timing explicit, visible losses and a no-change case, independent numerical checks, inspect mobile and desktop, and distinguish examples from validated trading results.
- **Assignment:** Codex, exploratory conversation.
- **Status:** done

## Result and handoff
- **Outcome:** Three working conversation sketches. Blind jump asks a player to choose on a disagreement. Ghost race changes one entry filter or compares two rules with the same filter. World map covers eight consecutive AAPL periods. WX047, WX051, Bellbound and the TDS algorithms are unchanged. These are historical illustrations only.
- **Evidence:** [Component source and conversation fragment](../../artifacts/mas/roi-sketches/), [checks](../../artifacts/mas/roi-sketches/checks.txt), [preserved data and provenance](../../artifacts/mas/market-workshop/README.md). A repeat build was byte-identical. Independent calculations matched all 19,032 account marks, 648 paired races, 2,004 split intervals and 3,282 jump paths. Checked drawdown thresholds at 3%, 5% and 10%. Volume raised Trend's net ROI by 6.64 percentage points in L3 and lowered it by 1.79 in L5. In L8 the Dip rule had no entries.
- **Blockers:** The in-app browser host was unavailable. Offline DOM, carousel, state, input and animation tests passed. Inspected light and dark canvas renders at 320 and 736 component widths, including the no-change case. Full host layout and human play remain unverified.
- **Next action:** Before adopting a design, watch whether a player can explain why L3 crossed its 5% tide while above starting capital.

### Replay assumptions

- Use 506 rows of Plotly AAPL daily OHLCV as supplied. Only evidence available by the previous close affects the next open. Each level starts with $100 and covers 60 open-to-open intervals, with full liquidation at the last open. Use a fractional long position or non-interest-bearing cash. Charge 0, 10 (default) or 25 basis points per side. Exclude dividends, tax, leverage and additional slippage. Sample drawdown after each opening trade relative to the running peak including starting capital. The tide has no effect on orders.
- Trend holds above the 10-close mean. Dip enters at least 2% below that mean and leaves on recovery to the mean. Breakout enters above the previous 10 highs and leaves below the previous five lows. Entry filters test volume above the prior ten-day average, close above the 20-close mean, or a provisional bottom in the latest visible WX019 fractal from WX015 merged bars. Rebuild the series for each prefix. The fractal can change later.
- Blind jump uses only entry conditions and fixes the exit five opening intervals later. Take the earliest available disagreement after each exit, holding cash between forks. Compound choices in groups of at most five and reset between groups. Open on the first full group starting in L3 if available. Other views use full strategy exits. All period comparisons are descriptive. No signed-off signal, live trading or forecast.

### Reproduction

From the repository root, run `PYTHONPATH=src .venv/bin/python -B artifacts/mas/roi-sketches/data.py`, `python3 artifacts/mas/roi-sketches/build.py` and `PYTHONPATH=src .venv/bin/python -B artifacts/mas/roi-sketches/verify.py`. The fragment uses the conversation host's variant picker. For the offline controls check, run `node artifacts/mas/roi-sketches/ui-check.cjs` with jsdom 26.1.0 and @napi-rs/canvas 0.1.80 on NODE_PATH. VISUALIZE_KIT can point to the host's assets/visualize.html for the picker test.
