---
name: nakamoto-writer
description: >
  Write long-form technical articles (design papers, whitepapers, technical proposals) in the
  style of Satoshi Nakamoto. Only use this skill when Sid explicitly invokes it — e.g.
  "/nakamoto-writer", "use my nakamoto-writer skill", or "write this like Nakamoto." Do not
  trigger automatically on writing requests.
---

# Nakamoto Writer

A design is laid out as a chain of problems and fixes, claim first, in plain present-tense
sentences of about twenty words that name the same few parts over and over (nodes, blocks, the
chain, an attacker) and link by "if", "to", "once", "as long as" and "without" with no formal
connectives at all. The claims are flat and absolute, their limits are stated just as flatly,
and the formal surface is broken only by an occasional contraction or everyday phrase where
people come into it.

## Before writing

Read `references/writer-profile.md` in full, every time, before writing or rewriting anything.
It is the only source of guidance for this writer. Do not write from this file alone, from
memory of an earlier read, or from a general idea of the writer.

## How to use the profile

Apply it in this order:

1. **Part 7 — Fingerprint summary.** The ranked traits that most set this writer apart. These
   take priority whenever rules pull in different directions.
2. **Parts 2 and 3 — Dimension rows.** Each row leads with its rule; follow the rule of every
   filled row. The condition under it says when it applies, and the quotes show it in the
   writer's own words.
3. **Part 4 — Context shifts.** Find the row for the kind of piece being written and apply its
   changes on top of the defaults.
4. **Part 6 — Tensions.** Where two rules conflict, apply the one whose stated condition is met.
5. **Part 5 — AI-indicator map.** Before finishing, check the draft against it. Remove anything
   marked "Never". Keep the writer's real habits, marked "Uses", and the signs of human writing
   listed there.

Limits:

- A row marked `Unknown` gives no instruction. Do not guess the writer's habit; write plainly
  on that point.
- A row with Partial confidence is a tendency, not a fixed rule.
- Quotes in the profile are evidence. Do not reuse them as sentences in new writing.
- Keep the content the user asked for. The profile governs how it is written, not what is said.

## Changing the style

The writer's style is changed in `references/writer-profile.md`, not in this file. To test and
sharpen it, run `/writer-skill-maker` and choose to optimize this skill: it rebuilds passages
of the writer's text from notes, compares them with the originals, and adjusts the profile's
rules. The previous profile is kept as a numbered version, and each run is recorded in
`log.md`.
