# WX041–051 agent credits

## Task

- **ID:** 20261224-memo041-051-agent-credits
- **Goal:** Identify the lead agent and the work done by specialist agents for each memo from WX041 through WX051. Credit the original work in section 000 of each memo.
- **Inputs:** Published memos, original MAS tasks, source and run records below, the event log and project-specific file creation records.
- **Allowed changes:** Section 000 of the eleven memos, the seven corresponding PDFs, missing index entries for those editions, backups, this task, verification artifacts, project memory and the event log. Preserve the original trials, writing records, review findings, source material and code.
- **Acceptance checks:** Attribute every memo from evidence, distinguish drafting from review and human decisions, verify backups and all eleven index rows, check scope-only changes, compare each PDF to the original and inspect its layout.
- **Assignment:** Codex, attribution review and publication.
- **Status:** done

## Authorship evidence

| Memo | Lead agent | Record of the work |
|---|---|---|
| WX041 | Claude Code | [Procedure and review rounds](20261223-memo041-define-concept.md) and [reviewer agreement trials](../../artifacts/mas/memo041-define-concept/trial/README.md) |
| WX042 | Claude Code | [Memo source](../../artifacts/mas/define-zhongshu/memo042_source.md), [generator](../../artifacts/mas/define-zhongshu/build_memo.py), [trial frame](../../artifacts/mas/define-zhongshu/frame.md) and [checks](../../artifacts/mas/define-zhongshu/trials/) |
| WX043 | Codex | [Initial solo draft](20261223-memo043-zhongshu-proposal.md) and [replacement with the ten-lesson trial](20261223-memo043-redo.md). The credit describes the published replacement. |
| WX044 | Claude Code | [Task](20261223-memo044-zoushi-define.md) and [trial roles](../../artifacts/mas/define-zoushi/run_record.md) |
| WX045 | Claude Code | [Solo proposal and checks](20261223-memo045-beichi-proposal.md) |
| WX046 | Claude Code | [Task](20261223-memo046-buysellpoint-proposal.md) and [trial and manuscript reviewers](../../artifacts/mas/memo046-buysellpoint/run-log.md) |
| WX047 | Claude Code | [Study and figure production](20261223-memo047-visual-style.md). The [later Codex review](20261224-market-workshop.md) was a separate project. |
| WX048 | Codex | [Trial roles](20261224-memo048-beichi.md) and [writing and visual checks](../../artifacts/mas/define-beichi-048/writing/run-log.md) |
| WX049 | Codex | [Trial roles and follow-up](20261224-memo049-zoushi.md) and [writing and review](../../artifacts/mas/define-zoushi-049/writing/run-log.md) |
| WX050 | Codex | [Trial roles](20261224-buysellpoint-rehearsal.md) and [writing, visuals and review](../../artifacts/mas/define-buysellpoint/writing/run-log.md) |
| WX051 | Codex | [Game](20261224-bellbound.md), [memo](20261224-memo051-bellbound.md) and [specialist assignments](../../artifacts/mas/memo051-bellbound/run-log.md) |

### WX042

No original MAS task was indexed for WX042. The Claude Code file creation records of 23 December 2026 at 23:07:56 and 23:08:09 Pacific time match the stored source and generator byte for byte. Their SHA-256 prefixes are `402503452db9` and `06bd19ce2a28`. Section 004 records the two proposals, program comparison and independent readings. The nearby Codex trial is WX043.

### How the credits were assigned

The linked name identifies the agent responsible for the published memo. The accompanying sentence distinguishes its work from that of the other agents. WX045 was a solo draft. For WX048–051, Codex ran the technical writing roles from a workflow designed for Claude. The workflow name and the Nakamoto writing style do not identify the author. Editorial review left the existing signature and approval status of each proposal intact.

## Result and handoff

- **Outcome:** Added one linked byline immediately under section 000 of each of the eleven Markdown memos, retaining each language and heading. Rebuilt the seven existing PDFs. Restored the missing WX042 row and WX044 PDF link in the [index](../../docs/memo/README.md).
- **Evidence:** The [verification manifest](../../artifacts/mas/memo041-051-agent-credits/checks.tsv) records all 19 original backups, old and new hashes and check counts. Rebuilding the original WX042 from its source reproduced the pre-edit memo exactly. Removing each byline reproduced the full original Markdown. All 367 local path occurrences resolved. The PDFs retained 66 pages, all original text on its original pages, the same outlines, 37 raster image placements and every original link. Each gained one task link. All seven opening pages were visually inspected. All 59 subsequent pages rendered pixel-identically at 1.2× in PyMuPDF.
- **Layout:** Used isolated copies of the original Pandoc and Typst builders. To keep the first table in WX044 and first figure in WX047 on page one, set the level-one heading's space above to 0.93em and 0.25em respectively. Historical builds and review inputs are unchanged.
- **Blockers:** None. Git interprets the Typst PDFs as text and flags PDF cross-reference padding. The whitespace check passed on text files. PDF structure, navigation and rendering were verified separately.
- **Next action:** None.
