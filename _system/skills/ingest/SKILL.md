---
name: ingest
title: ingest
type: skill
status: active
created: 2026-08-13
description: Ad-hoc ingestion (Lane 2). Files durable value from a conversation, a file, or a pasted blob straight into memory/ and projects/ right now, instead of waiting for the nightly sweep. Leaves a one-line receipt in today's note. Never touches the human ## Dump.
when-to-use: >-
  "/ingest", "file this", "save what we just worked out", "process this file",
  "ingest this transcript / .txt / link / screenshot". Any time information needs
  a home and it is not the nightly review. Also the correct skill for clearing a
  single stale item out of inbox/ without running a whole review-day.
cadence: on-demand only — never scheduled
reads:
  - _system/Me.md
  - _system/Now.md
  - memory/INDEX.md
  - § Open Loops.md
  - memory/stream-2-efficient-ai/streamline-ingestion-model.md
  - daily/<today>.md
  - <the source being ingested>
writes:
  - memory/<domain>/
  - projects/<name>/inbox/
  - projects/<name>/log.md
  - § Open Loops.md
  - daily/<date>.md (## Ingested (agent) — receipt line only)
tags: [streamline/system, skill, ingestion, on-demand]
---

# /ingest — file it now, don't wait for tonight

This is **Lane 2** of the three ingestion lanes ([[streamline-ingestion-model]]).
`review-day` is the nightly sweep and owns cadence. This skill owns *right now*.

Same routing rules as `review-day`, deliberately less machinery:

| | review-day | ingest |
|---|---|---|
| trigger | 10pm + on-demand | on-demand only |
| source | today's `## Dump` (human) | a conversation, a file, a paste |
| writes `## Log` | yes — sole writer | **no** |
| writes `## Changelog` | yes | **no** — one receipt line instead |
| proposes `Me.md` deltas | yes — sole proposer | **no** |
| period-drift check | yes | **no** |
| grill question | maybe | **no** |
| routes to `memory/` + `projects/` | yes | **yes** |

If a thing genuinely belongs to the nightly rhythm, say so and stop — don't
half-do review-day's job.

## The one rule that cannot bend

> **`## Dump` is human-written only. This skill writes to `## Ingested (agent)`.**

Not tidiness. If agent prose lands in the human lane, tonight's sweep can't tell
what Sathvik actually said from what a previous session inferred, and it will
extract insights from its own output. That's a feedback loop pointed the wrong
way — the knowledge base drifts away from its owner, confidently and invisibly.
Full reasoning: [[streamline-ingestion-model]] · [[model-collapse-recursive-training]].

## Steps

1. **Name the source out loud, in one line.** Three shapes:
   - **conversation** — "file what we just worked out." The source is this session.
   - **file / path** — something in `inbox/`, a `.txt`, a transcript, a screenshot.
   - **paste / link** — raw text or a URL handed over in the message.

   For a file, get its real dates before reading it — they decide how much of
   step 3 applies:
   ```bash
   stat -f '%N | created: %SB | modified: %Sm | size: %z' <path>
   ```

2. **Search before you write — always, and cheaply.** Most of what arrives here
   is already in the vault in some form. Finding its existing home is the job;
   creating a fifth note about the same idea is the failure.

   Route through the index, never the whole tree: `memory/INDEX.md` → the ONE
   domain `INDEX.md` → the leaf. Then one grep for the distinctive nouns:
   ```bash
   grep -rniI "<distinctive phrase>" --include="*.md" . | grep -v "^./_archive/"
   ```
   Reading `memory/` to find out what's in `memory/` costs thousands of tokens
   and grows forever. The grep costs about fifty. This is a default, not a
   virtue you have to remember — see [[token-efficient-execution]].

   **Append beats create.** A new note has to earn itself: it exists only if no
   current note is its home.

3. **Reconcile staleness before filing anything old.** Batching is lossless for
   content but lossy for staleness. Anything written more than a few days ago may
   already have been answered — sometimes by the vault itself, sometimes inside
   the source. Filing it blind turns a resolved question into a fresh open loop,
   which is the exact over-collection failure this vault is built against.

   For each item from a dated source, decide: **already true in the vault** (skip,
   or add one provenance line) · **superseded** (note what replaced it) · **still
   live** (file it).

4. **Store his words, then scaffold around them.** ⚠️ The capture rule
   ([[streamline-ingestion-model]]) — this is the step where it lives or dies.

   An **idea, framework, concept, opinion or realization** goes in **verbatim**,
   in a `>` block. You are not writing it up. You are shelving it:

   ```markdown
   ## In his words
   > <his text, verbatim>
   > — *<source>, <date>*

   ## When this applies
   <one or two plain lines. Agent-written. Outside the quote block.>
   ```

   - Allowed inside the quote: spelling · lazy grammar · trimming with `[…]`.
     Nothing else — cut, never compress.
   - **Insight is still welcome, but it goes beside the quote, never on top of it.**
     Name the pattern in a line under `## When this applies` or as a `[[link]]`.
     If your extraction and his sentence disagree, his sentence wins and stays.
   - **Tasks, status, project logistics** — rewrite those freely. Clean is better
     there and nothing is lost.
   - Not sure which you're holding? Treat it as an idea and quote it.

5. **Route it.** Same map as `review-day`:
   - Knowledge, frameworks, recurring people, settled decisions → `memory/<domain>/`
   - Project-specific material → `projects/<name>/inbox/`, or a dated line in
     `projects/<name>/log.md` (Cal Newport: info lives where the work happens)
   - Wants, ideas, someday → `§ Open Loops.md`, **each with a trigger condition**
   - Outside both streams → a 24-hour hold note, not an active-set slot ([[the-passion-gate]])

6. **Stamp provenance on every write.** Frontmatter gets `source:` naming where
   it came from and that it arrived via `/ingest`; appends to an existing note get
   a dated sub-heading. Knowing *who wrote a thing and when* is what keeps the
   loop stable — it is not bookkeeping.

7. **Leave one receipt line** in today's note under `## Ingested (agent)`:

   ```markdown
   - **<date> — <what was ingested>** from <source>. <One clause on what changed.> → [[<note-a>]] · [[<note-b>]]
   ```

   A pointer, never a copy of the knowledge. Tonight's `review-day` reads this to
   see the work already happened. If today's note doesn't exist, create it from
   `daily/_TEMPLATE.md` and leave `## Brief` untouched so `prepare-day` can still
   fill it.

8. **Check integrity, silently.** This skill wrote files:
   ```bash
   python3 _system/check_links.py --quiet
   ```
   Exit 0 → say nothing. Problems → fix them now, before the turn ends. Never run
   `--update-lock` to clear a red report.

9. **Report back as cards.** In the conversation, list each file created or
   changed as a `[[wikilink]]` with 3–6 words on what changed, then say what you
   deliberately *didn't* ingest and why. The skip list is the more useful half —
   it's the evidence the vault isn't just accumulating.

## Guardrails

- **Never paraphrase an idea into a note.** No quote block = the source is gone,
  and every later session reads your paraphrase as if it were him. Non-negotiable
  ([[streamline-ingestion-model]] · [[model-collapse-recursive-training]]).
- **Never write `## Dump`, `## Log`, `## Changelog`, or `Me.md`.** Those belong to
  the human and to `review-day`. If something deserves a profile delta, say so in
  your report and let tonight's sweep propose it.
- **Batch cap: 30 items.** Past that, ingest the top 30 by value, then **say what
  you dropped and where it still lives.** A silent cap reads as "covered
  everything" when it wasn't. For a genuinely large backlog, this skill is the
  wrong tool — see [[projects/streamline-system/inbox/media-backlog-ingestion|media-backlog-ingestion]].
- **Never delete the source.** Not unless he asks in the same breath, and then only
  after showing him what was extracted. Deleting is his call, made with the
  extraction in front of him.
- **Money items read [[LEDGER]] first — silently.** One live bet, always. Never report its state back to him unless the cap blocked something or real money moved. This skill can file
  an opportunity; it cannot open a bet.
- **Content drafts are never posted.** Filing an idea is not publishing it.
- **Nothing is ingested twice.** If the receipt line for it already exists in a
  recent daily note, it's done.

## Why this exists at all

Lane 3 — implicit ingestion — happens whether or not anyone sanctions it. Any
session that learns something useful will try to write it somewhere, and on
2026-08-02 one did exactly that, in a shape nobody had specified. The fix was
never to forbid it. **A rule an agent has to remember is a rule that fails; a
skill it can invoke is a rule that holds.** So this lane is deliberately cheap
and obvious, and agents fall into it by default.

Related: [[streamline-ingestion-model]] · [[_system/skills/review-day/SKILL|review-day]] · [[token-efficient-execution]] · [[model-collapse-recursive-training]] · [[store-info-where-work-happens]]
