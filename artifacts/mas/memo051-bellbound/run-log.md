# WX051 · Execution record

## Setup

Read TDS project rules, memory, MAS workflow, contract, memo 004, memo 006, index and filenames. WX050 was in progress elsewhere. WX051 was free. Checked the Claude tech-writing coordinator, its five project roles and memo026 sections 002–003 in ../obisidianCodex2MD. Read TDS Nakamoto Writer and its full profile, identical to the Claude copy, and the PDF skill. Ran the scoped doctor in the adjacent repository (build/doctor.txt). No new installation or setting. This run uses Codex agents with the corresponding Claude role files, one assignment at a time, with fresh contexts for independent passes. The coordinator routes the second review and owns final edits. TDS memo storage, logo links and output locations follow memo 006 and WX049.

## Research and outline

The fresh tech-researcher assignment returned research/preview.md, sources.md and learning-graph.csv. Verified 11 concepts, 15 dependencies and all 506 unadjusted AAPL records against the game. Checked the Plotly public example, local SHA-256 and remote file. The standard venv alone lacked Playwright. With the existing /tmp/tds047deps the agent ran the offline Chrome suite successfully, including the three saved routes and four touch sizes. Its own Node run passed all 1,371 replays, nine after a wider search. No new Fieldwork study, participant test or game result was inferred. I reviewed the source ledger and wrote outline.md from the two consecutive weekends. The 3.40 s video sample in build/landing.png shows both gaps and the first star.

## Draft and example checks

The sequential tech-drafter assignment used the full Nakamoto profile and the specified subject references. It returned draft.md and figure-brief.md, checked the 506 rows and five scripts against the embedded game, compared three volume maxima and verified its seven references and ten non-image links. It read the existing replay result. The coordinator prepared the staged Markdown and added a separate reference to the jump trial. Authorship and review notes stay outside the memo.

I ran STRIDE=1 node artifacts/mas/bellbound/check_routes.cjs --all for build/routes.log. It rechecked 22,850 placements and returned SUMMARY 1371 9 []. src/course.py compared the first 50 sessions including the 116-unit first gap, 60.185921-unit rise and second Monday colour, and replayed a full route with 3 stars, 69 buttons and no retries. Four temporary candidate stills were compared before selecting the final frame. src/jump.py produced the selected wider, airborne jump in build/jump.jpg. The initial frame after 204 ticks in the stored route was already grounded. A controlled jump near Friday's centre gave both gaps in one view at tick 200 and landed on Monday. The game code did not change. I visually checked the selected still. src/check_map.py verified C and arrows, the 91.3M display and the second Monday quote. I inspected build/march2-map.png. src/first_landing.py with a held jump reproduced seven Monday landings from the middle of Friday and two Tuesday landings from near the edge. This changed the timing instruction in the draft. The three scripts use the saved game harness and Chrome and were run with PYTHONPATH=/tmp/tds047deps .venv/bin/python -B.

The base Pandoc/Typst renderer follows the WX049 series. A fixture checked links, escaped dollar signs and figure embedding. Bundled Poppler 26.11.0 is available off PATH. Added src/verify.py. The first Ruff pass reported four style issues in the example and verifier and they were fixed. Existing work files are saved before changes under backups/.

## Illustrations

The tech-visuals assignment read the draft, wrote the concept map first and exported two measured diagrams with editable sources in src/. The script uses the scoped runtime. build/figures/checks.json, geometry.log, views.md and the export checks record the bounds, data and print inspection. After correction of one connector and shortening of the reading labels, the tree contains all six headings exactly. Minimum text size is 9.5 pt. The price arrows use a common closing value, and all 17 volume bar heights trace back to the supplied CSV.

| ID | Concept | Placement and picture | What to read or why to use prose |
|---:|:---|:---|:---|
| 1 | Daily prices and share volume | 001-b · readings | Left, shares traded per session. Right, the two closes and the second open in US dollars. |
| 2 | Calendar and trading days | 000-a · route, 001-a · first-jump | The dated platforms skip Saturday and Sunday. Trading days on the left of readings are numbered consecutively. |
| 3 | Height from closing price | 000-a · route, 001-a · first-jump, 001-b · readings | Compare the two edges of either gap, then check Friday and Monday on one dollar scale. |
| 4 | Gaps from missing days | 000-a · route, 001-a · first-jump | Both gaps carry two pennants. The cap of three stays in the sentence because neither weekend reaches it. |
| 5 | Colour from open and close | 001-a · first-jump, 001-b · readings | March 2 is a higher, coral landing. A downward arrow from its own open gives the colour test. Other colours need only the rule in prose. |
| 6 | Two weekend jumps | 000-a · route, 001-a · first-jump, 001-b · readings | Use the actual airborne frame to compare the jumps and a price scale to explain the second. |
| 7 | Stars from section volume peaks | 000-a · route, 001-a · first-jump, 001-b · readings | The first star over 26 February identifies the tallest of 17 bars. Other sections and ties use the same rule and stay in prose. |
| 8 | Optional stars and closing bell | 000-a · route, 001-b · text | The bell is the finish. The one sentence on optional stars needs no further diagram. |
| 9 | Chart styles and replay | 000 · linked examples, 001-a · first-jump | The game frame shows felt, pennants and stitching. WX047 and Fieldwork have their own illustrations. |
| 10 | Map and price line | 001-b · text only | C and the arrows are direct controls. Another screenshot would repeat the prices. |
| 11 | Scope of route tests | 000-a · route, 002 · text | The sample course result leads to the replay count. A table would repeat one result. Human difficulty and learning have no measurements. |

The reading tree is a guide to the headings. Its branches and handoffs carry no distance or time scale. The actual game frame `stage/memoWX_051_Bellbound/first-jump.jpg` is independent of the plots. At tick 200 it shows both gaps and the star. The chart in 001-b explains that star and the next landing using the first 17 rows of the local Plotly Apple CSV. Its bar tops start from zero and use actual volume. The star is a locator above the winning bar. Prices are supplied open and close rounded to cents for the chart, with a single shared vertical US dollar scale. Horizontal spacing between price marks identifies the comparison, never elapsed time.

## Staged checks

I compared the actual course with the closing price scale. Node src/rules.cjs evaluated the copy of core.js embedded verbatim in the game. Both two-pennant gaps were 116 game units wide, with rises of about 60.19 and 10.83 units. Synthetic checks covered a six-date gap capped at three, a flat close, both directions, and ties at the volume group boundaries. Output in build/rules.log.

The tree changed between layouts r01 and r02. I inspected the original and both Poppler pages of r03, which show the updated tree and the single airborne capture on page 1 and the volume and price figure on page 2. The placement, margins, arrows, prices, labels and page break are clear. The drawing uses only the closing price to compare platform heights. The separate arrow for colour measures the change since the open.

The staged r03 text digest is a9eb9784d1ade3904cd7dfb2ea86e2acf8c1e42a2cf56b06a9ea801a4cf2014f. Three Pandoc readers, gfm, commonmark_x and markdown, kept all eight dollar amounts as text with no inline math and produced four pictures. The profile scan of prose found no listed formal transitions, direct address, semicolons, questions, dashes or explanatory colons. Fixing the document date to 24 December produced byte-identical PDFs on two builds, SHA-256 e1736c49a88da6aed67ba9dd25d203e3313f763355b9741c7d62ea37b395459e. Both Poppler and MuPDF produced exactly the same page images as r03 before the metadata change. The checker found 27 matching text blocks, eleven local links and eight references in order. No publication decision follows from these checks.

## Independent reviews

- Fresh constructive reviewer A1 checked the complete candidate and returned satisfied. The full Node rerun matched the route log byte for byte. See reviews/A1.md.
- Fresh adversarial reviewer B1 was given the argument, brief and primary evidence without A1 or the author’s assessment. Its independent response in reviews/B1-independent.md (SHA-256 422d9e725b3b7a6f46734bbffa66cf3732262c790d3ee60fc2f39ae06f791cff) was recorded before the reviewer was asked to compare A1. It reported satisfied before and after reconciliation. See reviews/B1-reconciliation.md. The two reviewers independently compared all 506 input rows and tried different synthetic gap lengths.
- I repeated the proposed zero-star route via offline Chrome keyboard events in src/optional_stars.py, separate from the Node model. build/optional-stars.log records the bell and finish state. The verifier now compares every PDF image pixel with the source including transparency, the JPEG stream byte for byte and the staged figures with the current exports. The temporary difference recorded in build/figures/geometry.log preceded the staging of the shortened labels. Subsequent checks and the PDF both use the final tree.
- The fresh teaching reviewer retold each part, inspected both pages and confirmed the picture mapping. Satisfied. See reviews/P1.md. All three reviewers were satisfied on the first round. There were zero major revisions and four listed minor edits, preserved in reviews/minor-edits.diff against reviews/round1.md. These identify the clip as gameplay, name the left and right keys, link the rules in play.js and explain the second weekend on its own.

## Delivery · ready

The final two-page PDF and Markdown are in docs/memo/ under memoWX_051_Bellbound. The index backup is docs/memo/backups/README__20261224_070336_337376.md. The final print build is in build/final/. I opened both Poppler pages at reading size after the minor changes and verified the type, price arrows, volume labels, logo, frame, breaks and references. Rebuilding from the installed Markdown reproduced the delivered PDF byte for byte. Every line of body text and every source image matched. All 12 local links, eight citations, heading order and index entry passed. See build/final/verified.log. I removed the disposable print fixture, unused stills and duplicate test builds, retaining the working sources, reviews, evidence and final renders. The game, data, earlier memos and Chan implementation were unchanged.

Run src/build_pdf.py with a fresh build name and --source docs/memo/memoWX_051_Bellbound.md using the scoped Python specified in src/figures.py. Run src/verify.py without arguments to verify the installed files. node src/rules.cjs checks boundary examples. The program source and the underlying data are still in their original directories.

This is a summary of a standalone experiment. Automated traversal and model reviews establish no benefit to human learning or performance on arbitrary data. No outstanding writing action. A later human trial could measure jump difficulty and transfer to an unfamiliar chart.
