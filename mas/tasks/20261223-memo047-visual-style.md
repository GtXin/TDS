# memo047 game visual styles for Chan charts

## Task

- **ID:** 20261223-memo047-visual-style
- **Goal:** Deep research on the visual style of miHoYo games (Genshin Impact, Honkai: Star Rail, Zenless Zone Zero) and LittleBigPlanet 小小大星球, with many pictures and proposals for applying their skins and design philosophy to stock data in Chan terms; memo in the Nakamoto voice with the tech-writing workflow.
- **Inputs:** user request of 2026-12-23; run031 table and context `artifacts/mas/xianduan-family/run031/full/bi-strong_xd-strong/`; memo022 scanner `src/chanlab/algo/_zhongshu_scan.py`; memos 022, 024, 025, 031; web sources listed in the memo.
- **Allowed changes:** new `docs/memo/memoWX_047_ChanVisualStyle.md`, its folder and PDF; index row; `artifacts/mas/memo047-visualization/`; this record; `logXW.md`; `CodexMemory.md`. No algorithm, data or other memo changes.
- **Acceptance checks:** research notes and report saved; figures drawn from real data with values in `checks.json`; citations numbered in order with no broken local links; independent accuracy and reader reviews with no open blocking or major finding; PDF pages viewed.
- **Assignment:** Claude Code (macOS) as coordinator; four research subagents, one report writer, review subagents.
- **Status:** blocked

## Result and handoff

- **Outcome:** memo047, its PDF (15 pages) and 16 figures written. Not ready: round 1 (accuracy, reader) and round 2 (combined) were not satisfied; all round-2 majors (TV wall green, Teyvat hue collisions, unsourced equipment-panel claim) and most minors were repaired, but the repairs were not reviewed again.
- **Evidence:** research notes and report in `artifacts/mas/memo047-visualization/`; figures from `figures/make_figures.py` with values in `figures/checks.json`; citations numbered by `number_refs.py` (56 references, no broken local links); PDF built by `build_pdf.py`, pages viewed by contact sheet and at reading size. Round 1 found that the first window (bars 7700–8070) turned on a 126-point jump at bar 7983, so the window moved to bars 430–1040, which has none over 50 points.
- **Not checked:** colour values of the games (none published; ours are approximations); Star Rail, ZZZ and HI3 interface details marked as familiarity, not sourced; whether the eight price jumps in the series are contract rolls; rough.js seed; CSRC and SFC rules.
- **Blockers:** user decision whether to accept the round-2 repairs or run one more review.
- **Next action:** user review; then choose the first skin (memo suggests Craftworld for teaching, Teyvat for daily reading) and a pixel test of anchors.
