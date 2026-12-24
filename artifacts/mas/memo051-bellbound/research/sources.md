# WX051 source ledger

Checked on 24 December 2026. The source files were untracked in TDS at `854470191f92`. SHA-256 prefixes below identify the working copies. Anchors are one-based local lines. All paths start at the TDS root, with `B` standing for `artifacts/mas/bellbound/` and `F` for `artifacts/mas/market-workshop/`.

| Source and SHA-256 prefix | Reading scope and anchors |
|---|---|
| `docs/memo/memoWX_047_ChanVisualStyle.md` · `a664ae09f2c0` | Full text and captions. Lines 5–11 and 21–31 give the proposal and position rule, 47–57 and 111–117 the two visual approaches, 149 and 189–198 the limits. External game studies and underlying illustrations were outside the brief. |
| `F/README.md` · `031dcfbd5821` | Full text. Lines 5–19 and 37 cover the exercise, 43–48 the comparison, 56 the absence of a participant study and 60–72 the data and 91 historical snapshots. Fieldwork reports these results. No Fieldwork rerun. |
| `F/finance-charts-apple.csv` · `24c7604edfd5` | All 506 records parsed. Lines 2–51 supply Thimble Peaks. Lines 5–6, 9 and 10–11 give the two weekends and star. Lines 2–18 give the first section. |
| `B/README.md` · `d7677eba21e5` and `mas/tasks/20261224-bellbound.md` · `814a690e3b7a` | Full texts. Guide lines 5–34 cover controls, worlds, materials, rules and the absence of trade rewards. Lines 48–62 and task lines 12–15 give recorded checks and limits. |
| `B/build.py` · `33abd34dd910` and `B/index.html` · `aa1605a9d7c0` | Full packer, lines 10–30 and 44–51. Checked HTML shell, all data on line 26 and inclusion of the five matching scripts below. Other embedded modules were exercised in Chrome without separate source review. |
| `B/core.js` · `85fe2a35fc14` and `B/terrain.js` · `742d9b07a63b` | Full code. Core 29–40, 180–229 and 257–264 cover display precision, scaling, missing days, first maximum on ties and buttons. Terrain 1–77, 106–144 and 244–266 cover felt, stitching, direction marks, pennants, date labels and the bell. |
| `B/play.js` · `0a3ec6edaa95` and `B/boot.js` · `48e3e599bb34` | Full code. Play 42–78, 101–148, 204–217 and 330–349 cover start, recovery, jumping, collection and the finish condition. Boot 12–18, 29–38, 104–125 and 211–233 cover controls, pause and initial course. |
| `B/interface.js` · `bdbc00cf587c` | Full code. Lines 221–263 draw the price overlay, 404–498 the evenly spaced market map, units and volume, 507–584 the date selection. |
| `B/check_routes.cjs` · `61fff300b008` and `B/routes.json` · `719d347a8e5d` | Full code and three saved routes. Lines 13–74 implement rightward search and replay, 79–106 check placement against the embedded rows and 108–139 test the defaults and all combinations. |
| `B/test_browser.py` · `935ef0f9803e` | Full code. Lines 12–72 show fixed steps and real-time smoke checks, 92–185 the controls, three keyboard finishes and flags, 189–254 import checks and 257–293 emulated touch. |
| `B/gameplay.mp4` · `3be12f27e906` and `B/shot-*.jpg` | FFprobe reported 1,530 frames at 60 fps over 25.5 s. Inspected all six stills and sampled video at 2.75, 3.36, 3.40, 3.50 and 4.25 s. Frame 204 at 3.40 s includes both gaps. Still `shot-0-255.jpg` shows the star and second gap. No full video or audio review. |

## Provenance and checks

The Simple Candlestick with Pandas example on [Plotly’s page](https://plotly.com/python/candlestick-charts/) reads [the Apple CSV](https://raw.githubusercontent.com/plotly/datasets/master/finance-charts-apple.csv) and uses `AAPL.Close`. The online example and first sample rows were inspected. A separate byte comparison matched the entire 60,220-byte file to the preserved copy, SHA-256 `24c7604edfd5afe862ddb9f9535e2fd7351f43711bfc442bca52055e15e37bcd`. The game uses the supplied close and excludes `AAPL.Adjusted`. No independent corporate-action audit.

- Python 3.11.16 compared all 506 date and price and volume rows against the offline HTML. Recalculated weekday names, opening and closing differences, gap widths, three volume maxima and the 50-session range. The JavaScript course builder confirmed both 116-unit gaps, rises of 60.19 and 10.83 game units, and stars on 26 February, 20 March and 28 April. The units describe course geometry. Screen size varies.
- In `B`, `STRIDE=1 node check_routes.cjs --all` on Node 24.8.0 returned `SUMMARY 1371 9 []`. The check covered 22,850 placements across 457 windows. Running each window in all three worlds gave 1,371 successful replays. Nine searches needed more candidates. Those were planner retries. A separate replay validated the three saved routes.
- The bare project environment lacked Playwright. With the existing dependencies, `PYTHONPATH=/private/tmp/tds047deps .venv/bin/python -B artifacts/mas/bellbound/test_browser.py` passed in offline Chrome. All three default keyboard runs collected three stars each with no retries. Four simulated touch sizes passed. No page errors or external requests were reported.
