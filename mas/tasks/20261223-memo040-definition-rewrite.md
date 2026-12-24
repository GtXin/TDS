# memo040 rewrite of memo039

## Task

- **ID:** 20261223-memo040-definition-rewrite
- **Goal:** Rewrite memo039 as a new memo040 with the tech-writing workflow and the Nakamoto voice.
- **Inputs:** `docs/memo/memoWX_039_definitionAboutDefinition.md`; `references/chan_theory/`; memos WX 015, 019, 022–025, 029, 030, 036, 038 and KWX 010, 013, 022; `src/chanlab/algo/_zhongshu_scan.py`.
- **Allowed changes:** new memo040 with its folder and PDF; memo index row; `artifacts/mas/memo040-definition/`; this record; `logXW.md`; `CodexMemory.md`. Other memos, code and references unchanged.
- **Acceptance checks:** cited lesson lines opened; center examples run through the scanner; two logic reviews and one teaching review satisfied; PDF pages viewed.
- **Assignment:** Claude Code (macOS), with fresh review subagents in each round.
- **Status:** blocked

## Result and handoff

- **Outcome:** memo040 and PDF written. Not ready: one acceptance check is unmet, since logic review A was not satisfied in round 3.
- **Review rounds (blocking / major):**
  - Round 1: logic A 1/2, logic B 0/6, teaching 0/7.
  - Round 2: logic A 0/4, logic B 0/5, teaching 0/2.
  - Round 3: logic A 0/1, logic B 0/0, teaching 0/0.
- **Last finding:** the memo said two falling movements can follow each other. The lessons do not allow it (L43:22, L19:515); it happens only under the provisional grouping of memo023. The second open question in section 005 was rewritten with L18:64. This repair and the minor fixes made with it were not reviewed again.
- **Deviations from the tech-writing workflow:** research and drafting were done by the main session, since memo039 already held the research; TDS folder rules replaced the skill's `src/` and `temp/` layout; no Eyegorithm logo, as in memo039.
- **Evidence:** `artifacts/mas/memo040-definition/` (brief, figure script with scanner checks, PDF builder, check script).
- **Not checked:** general sources 14–31 and 33–35 were carried over from memo039 and not reread; round 3 logic B spot-checked four of them online.
- **Chinese edition:** `docs/memo/memoWX_040_definitionAboutDefinition_CN.md` with PDF and Chinese figures (`make_figures_cn.py`), translated at the user's request with the cn-sellside-writer profile, macro-argument setting. Citations, headings, tables and lists match the English by count; pages viewed; no independent review.
- **Blockers:** the user's decision to accept the last repair or ask for one more review.
- **Next action:** user review; then the five open questions on 升级, starting with 走势 “完成”; correct memo038 G5 if the user agrees.
