# Memo037 — Backtest of the three kinds of buy and sell point

## Task
- **ID:** 20261216-memo037-chan-backtest
- **Goal:** Chinese backtest report built on memo036, with existing data, careful checks and review, without touching the code base.
- **Inputs:** memoWX_036; `src/chanlab` (read only); soybean meal 15m and coking coal 1m data.
- **Allowed changes:** new memo037, its PDF and sibling folder; the memo index; `CodexMemory.md`; `logXW.md`; this task; outputs under `artifacts/mas/memo037-chan-backtest/`.
- **Acceptance checks:** no future data; own strokes equal the production ones; separate implementation agrees; every number in the report checked; `src/`, `tests/` and data unchanged.
- **Assignment:** Claude Code, with two separate review agents.
- **Status:** done

## Result and handoff
- **Outputs:** `docs/memo/memoWX_037_ChanBacktest.md`, `.pdf` (7 pages), sibling folder with 4 figures and `memoWX_037_windows.pdf` (86 pages, 249 trades).
- **Result:** no evidence of stable profit in the five main cases.
- **Evidence:** `artifacts/mas/memo037-chan-backtest/` (`plan.md`, `code/checks.py`, `results/`, `first_run/`, `reviews/`). All findings of both reviews repaired; a last text check was done by the author only.
- **Limits:** little data; contract changes and price limits inferred; merged bars, fractals and segments shared by both implementations; no-future check not run on coking coal 5m segments.
- **Next action:** obtain longer data for several products with contract codes, then rerun unchanged.
