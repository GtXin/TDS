# Brief — memoWX_036 Chan theory overview

Date: 2026-12-16. State: research.

## Objective
Write one self-contained memo that explains Chan theory (缠论) as a whole, built mainly from the original book: the 108 lessons 《教你炒股票》 by 缠中说禅. A reader who finishes it should know what the objects are, how each is built from the one before, how they lead to the three kinds of buy and sell point, what the author claims and on what grounds, what stays ambiguous, and which parts TDS has already turned into code.

## Reader
College engineering level. Assumed: basic algebra, inequalities, intervals, recursion, reading a price chart with open/high/low/close bars. Not assumed: Chan theory, Chinese market vocabulary, MACD, trading experience. The memo is in English. Every Chan term appears as English name plus Chinese at first use in each section, e.g. "center (中枢)".

## Outputs
- Memo: /Users/coder/Public/EngineGit/TDS/docs/memo/memoWX_036_ChanTheoryOverview.md
- PDF: /Users/coder/Public/EngineGit/TDS/docs/memo/memoWX_036_ChanTheoryOverview.pdf
- Figures and their editable sources: /Users/coder/Public/EngineGit/TDS/docs/memo/memoWX_036_ChanTheoryOverview/
- Run folder (notes, calculations, reviews, build): /Users/coder/Public/EngineGit/TDS/artifacts/mas/memo036-chan-overview/

The main coordinator is the only writer of the memo, the index, CodexMemory.md and logXW.md.

## Sources
- Book originals (read only): /Users/coder/Public/EngineGit/TDS/references/chan_theory/NNN.md, images in the folder NNN/.
- Reading copy with ORIGINAL line numbers: <run folder>/corpus/body/NNN.txt (lesson text) and <run folder>/corpus/replies/NNN.txt (daily commentary and reader questions with the author's answers). Index: <run folder>/corpus/index.tsv. From about lesson 84 the replies are often not split off, so a body file may contain commentary and answers.
- Existing TDS concept memos (secondary, they quote the book): docs/memo/memoWX_015, 019, 021, 022, 023, 024, 025, 029, 030, memoKWX_009, 010, 012, 013, 014. Repository state: memoWX_035.
- Text marked 娇注 is an editor's note, not the author's. Answers to readers are the author's but weaker evidence than lesson text. Later lessons correct earlier ones; record which wins.

## Citation form
Lesson and original line: [L17:29] means references/chan_theory/017.md line 29. Quote the Chinese exactly, then give a plain English rendering. Never cite a line you did not open.

## Shared terms (fixed)
| English | Chinese | Symbol |
|---|---|---|
| bar / merged bar | K线 / 包含处理后的K线 | high h, low l |
| inclusion | 包含关系 | |
| fractal (top, bottom) | 分型（顶、底） | |
| stroke | 笔 | |
| segment | 线段 | |
| feature sequence | 特征序列 | |
| center | 中枢 | interval [ZD, ZG]; fluctuation range [DD, GG] |
| movement type (trend, consolidation) | 走势类型（趋势、盘整） | |
| level, sub-level | 级别、次级别 | |
| divergence | 背驰 | a+A+b+B+c |
| consolidation divergence | 盘整背驰 | |
| buy/sell point, first/second/third kind | 第一／二／三类买卖点 | |
| interval nesting | 区间套 | |

## Rules
- Separate three things in wording: what the author defines, what the author claims, and what TDS or this memo concludes.
- The book makes strong claims (absolute certainty, completeness). Report them as the author's claims. The memo gives no trading advice and claims no profitability.
- Leave out the author's politics, stock tips, insults and sexual metaphors except one neutral line on tone if needed.
- TDS memo format: `## 000 — Title` sections, plain unnumbered subheadings or bullets, numbered references [1] at the end, figures as relative Markdown images from the memo's sibling folder.
- No edits to references/, src/, tests/ or existing memos. No commit, push or publication.

## Update after research (2026-12-16)
- Notes: notes/part1_001-045.md, part1_issues.md, part2_046-083.md, part2_issues.md, part3_084-108.md, part3_issues.md, part4_missing_lessons.md, whole_book_map.md. Part 4 corrects part 3 (its section 14) and wins over it.
- The lesson texts missing locally (86, 88, 90, 91, 93, 98, 99, 102–108) were recovered from the author's own Sina blog. Cite them as `W`, for example [2, W91]. Say in the memo that the local copy lacks them.
- Outline, notation and the checked worked example: outline.md. Example script: scripts/example_check.py.
- State: drafting.
