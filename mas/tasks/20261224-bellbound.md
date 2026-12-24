# Bellbound
## Task
- **ID:** 20261224-bellbound
- **Goal:** Turn real stock data into a playable side-scrolling platform game with original handmade scenery, a controllable character and tactile platforming.
- **Inputs:** User's clarification, WX047, market-workshop/finance-charts-apple.csv under artifacts/mas.
- **Allowed changes:** artifacts/mas/bellbound/, this record, project memory and event log. Leave memos, app, algorithm, original data and earlier experiment untouched.
- **Acceptance checks:** Play locally offline with keyboard and touch. Check mapping to the source, course traversal, fail/retry, checkpoints, finish, audio controls, chart view, responsive layout, and render representative frames.
- **Assignment:** Codex
- **Status:** done

## Result and handoff
- **Outcome:** Original offline stock platformer with three handmade worlds, 50-session courses and a local CSV option. Includes a video captured from the gameplay engine. No changes to WX047, shared algorithms, web app, raw prices or earlier workshop.
- **Evidence:** [Play](../../artifacts/mas/bellbound/index.html), [video](../../artifacts/mas/bellbound/gameplay.mp4), [guide](../../artifacts/mas/bellbound/README.md), [routes](../../artifacts/mas/bellbound/routes.json). Ran build.py twice with identical HTML. Node check_routes.cjs --save --all verified 22,850 placements and all 1,371 sample routes. Chrome test_browser.py passed the offline boot, real-time controls, three full fixed-step keyboard runs, two flags per route, nine stars, falls and resets, two-finger controls at four sizes, chart, audio, CSV validation and replay beyond the sample length. No external requests or page errors. JavaScript syntax and Python Ruff checks passed. FFprobe reports 1,530 frames, 60 fps and 25.5 seconds of audio and video, with full FFmpeg decode successful. Reviewed title, menu, map, phone and gameplay samples. File-size guard had zero blockers and one older unrelated warning.
- **Blockers:** None for the playable prototype. Device emulation only for touch. Traversability of arbitrary imports and difficulty for human players are unmeasured.
- **Next action:** Try the first weekend jump in Thimble Peaks, then compare the moving price overlay with the paused map. No production integration selected.
