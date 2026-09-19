---
name: rework-fap
title: rework-fap
type: skill
status: active
created: 2026-08-14
description: Rework the frameworks-and-philosophy card deck from a free-form suggestion — split conflated cards, rehome misfiled ones, deepen thin ones, fix the INDEX taxonomy. Index-first, edit-in-place, never reads the whole deck.
when-to-use: >-
  "/rework-fap" or "/rework_fap", or any suggestion aimed at the philosophy deck:
  "this card should be split", "X belongs under its own section", "here's more on
  Y", "this line doesn't belong here", "clean up the index", "reorganize the deck".
  Not for adding a brand-new idea with no bearing on existing cards — that's /ingest.
cadence: on-demand only
reads:
  - _system/Me.md
  - memory/frameworks-and-philosophy/INDEX.md
  - memory/frameworks-and-philosophy/
  - § Principles.md
writes:
  - memory/frameworks-and-philosophy/
  - memory/INDEX.md
  - § Open Loops.md
  - daily/<date>.md (## Ingested (agent) — receipt line only)
tags: [streamline/system, skill, memory, curation, on-demand]
---

# /rework-fap — reshape the deck, not the folder

`/ingest` files *new* material. This skill improves material that is **already
here**: the [[frameworks-and-philosophy/INDEX|card deck]] that `prepare-day`,
`remind` and `unblock` draw from.

Two facts about this folder decide almost every call you'll make in it:

1. **The unit is a moment, not a concept.** Cards are surfaced one to three at a
   time, at the instant they apply. A card's job is to be the right thing to hand
   over *right now*. Everything below — split, merge, rehome — is judged against
   that, never against conceptual tidiness.
2. **Cards inherited the shape of their source, not the shape of the idea.** Most
   were distilled from one text, one dump, one migration, so a card carries
   whatever else its source happened to contain. **Source-shape is the most common
   defect in this deck — expect it before you look for anything else.**

The folder is **flat and load-bearing**. Sections exist only as INDEX headings.
Three skills glob this path literally: never create a subfolder, never move or
rename the folder.

---

## Step 1 — Sort the suggestion before touching a file

His suggestions arrive as one paragraph containing up to three different things.
Separate them first; they have different destinations.

| | what it is | what you do |
|---|---|---|
| **Directive** | an explicit instruction — *"this should be under its own section"* | do exactly that. No reinterpreting. |
| **Material** | raw substance with no stated destination — a story, a realization, a correction | **yours to route.** Decide, don't ask. |
| **Signal** | a statement about the system, not the deck — *"X will be baked in soon"* | out of scope here → **Step 6**. |

Most paragraphs are mostly material. That's the point of this skill: he hands you
the substance, you decide whether it deepens a card, splits one, or becomes one.
**Decide and report the road not taken in one line** — one line is cheap to
overrule; a question costs him a turn.

## Step 2 — Cheap scan, then the smallest read that answers it

**Never read the deck to find out what's in the deck.** The INDEX carries a
one-line gist of every card; that plus a grep answers most requests.

**Targeted run** (the default — he named cards or concepts):
```bash
cd memory/frameworks-and-philosophy
grep -rli "<his distinctive noun>" *.md      # concept → file, ~20 tokens
```
Then read `INDEX.md` + **at most 3** cards. Reaching for a 4th means either the
request is broader than it looked, or you're browsing. Say which.

**Sweep run** (he asked for a broad pass). One block, the whole deck's *shape*,
~400 tokens instead of ~9,000:
```bash
cd memory/frameworks-and-philosophy
for f in *.md; do [ "$f" = INDEX.md ] && continue; s=${f%.md}
  printf '%-42s %3sL out:%-2s in:%-2s idx:%s\n' "$s" "$(grep -c '' $f)" \
    "$(grep -oc '\[\[' $f | head -1)" \
    "$(grep -l "\[\[$s\b" *.md | grep -v "^$f$\|^INDEX.md$" | wc -l | tr -d ' ')" \
    "$(grep -q "\[\[$s\]\]" INDEX.md && echo y || echo NO)"
done
```
Read it as: **outsized line count** → a card doing two jobs (split candidate) ·
**`in:0`** → nothing points here, so nothing will ever route to it · **`idx:NO`**
→ invisible to every skill that reads the INDEX. Propose a plan from this, then
open only the cards the plan touches. ([[token-efficient-execution]] rules 1, 2, 6.)

## Step 3 — Pick the operation

A closed verb set. Name the verb in your report; it makes the change legible.

- **DEEPEN** — append to an existing card. *The default.* A new card must earn
  itself against this one.
- **SPLIT** — one card holds two ideas. **The test is the moment, not the concept:**
  would these ever need to surface on *different days*? Yes → two cards. Would they
  always be handed over together? → they are one card, however distinct they look
  on paper.
- **EXTRACT** — a line belongs elsewhere. **Trace before you delete:** one grep
  tells you whether it's noise or a correctly-placed line that got copied here by a
  migration. If it lives correctly elsewhere, remove it and say where it lives. If
  it lives nowhere, it isn't noise — it's homeless, and it needs a home.
- **REHOME** — a card sits under the wrong INDEX heading. **Costs one moved line
  and zero file operations.** Cheap; do it freely.
- **NEW SECTION** — a heading the taxonomy is missing. Approved when he asks for
  it. Otherwise propose it in the report; a section he didn't ask for is a
  taxonomy he now has to maintain.
- **MERGE** — two cards compete for the same moment. Two cards for one moment
  means `remind` picks one and buries the other.
- **RENAME** — ⚠️ the only structurally dangerous op. **The filename is the
  address**; cards are wikilinked from daily notes, other cards, and other domains.
  Per `CLAUDE.md`: `grep -rn "<old-name>" --include="*.md" . | grep -v _archive`,
  update every hit **and** rename in the same pass, then `check_links.py`. Prefer
  sharpening the H1 and `title:` and leaving the filename alone — a stale-but-stable
  address beats a broken one. Confirm with him before renaming a card with inbound
  links.

## Step 4 — Write it his way

- **Edit the block, don't rewrite the file.** A rewrite pays for the file twice
  and quietly launders his phrasing into yours.
- **His words stay verbatim — this is the hard one.** ⚠️ The capture rule
  ([[streamline-ingestion-model]]). His thinking lives in a `>` block under
  **## In his words**; agent prose lives under **## When this applies** /
  **## Why this matters** and nowhere else. Allowed inside the quote: spelling ·
  lazy grammar · trimming with `[…]`. Cut, never compress. A paraphrase that
  replaces the original is how the deck stops being his ([[mutual-teaching-loop]]
  · [[model-collapse-recursive-training]]).
- **Backfill his words when you touch a card.** Most cards predate this rule and
  are paraphrase all the way down. When you open one and its `source:` still
  exists, pull the original sentences into an `## In his words` block. **Only for
  cards you were already editing** — this is opportunistic repair, never a sweep
  ([[system-voice-and-readability]]: rewrite opportunistically, never in one shot).
  Source gone? Add `voice: paraphrase-only` to the frontmatter so the next session
  knows it is reading a session, not him.
- **Provenance survives every operation.** A split gives *both* halves the parent's
  `source:`. New material from a conversation gets `source: conversation <date>`.
  Frontmatter contract: `title`, `type`, `status`, `source` (where known),
  `created`, `tags`.
- **The mantra cards are downstream of `§ Principles.md`.** Edit one, check the
  other, or they desync. You may reframe Principles in a card; you may never
  overwrite Principles itself — that's his writing and `review-day`'s lane.
- **The first paragraph is the card's public face.** `_system/dashboard/generate.py`
  renders it verbatim (truncated at 240 chars) as the philosophy card on the
  dashboard. Make the opening paragraph stand alone; never open with throat-clearing.
- **Every card ends with a `Related:` line.** Retrieval is graph traversal.

## Step 5 — Close the loop in the same pass

1. **INDEX line for every new card**, under the right heading, in his voice: one
   dash, the wikilink, an em dash, the gist.
2. **At least one inbound link** from a sibling card. A card only the INDEX points
   to is a card nothing will route to. `check_links.py` catches broken links, not
   orphans — this step is the only thing that does.
3. **Recompute the card count; never trust the one written down.** It's a cache and
   it desyncs ([[token-efficient-execution]] rule 4):
   ```bash
   ls -1 memory/frameworks-and-philosophy/*.md | grep -cv INDEX
   ```
   Fix the INDEX footer. If `memory/INDEX.md`'s one-liner for this domain also
   drifted, fix that line too — it's one line and it's the router. Anything wider
   (`_system/Vault-Map.md` is a generated view) → report, don't edit.
4. **Integrity, silently:** `python3 _system/check_links.py --quiet`. Exit 0 → say
   nothing. Problems → fix them now. Never `--update-lock` to clear a red report.

## Step 6 — Spillover: what you noticed that wasn't the job

Reworking the deck surfaces things about the *system*. Route by size, and route
it — a realization mentioned only in chat is a realization deleted at end of turn.

- **One edit, inside this folder** → just do it. Say you did.
- **A want / an intention with a trigger** — *"manifestation will be an operating
  principle soon"* → `§ Open Loops.md`, **with its trigger condition**.
- **A flaw or opportunity affecting another skill or domain** → one line in today's
  daily note under `## Ingested (agent)`, prefixed `rework-fap:`, so tonight's
  `review-day` picks it up with the rest. A pointer, never the knowledge itself.
- **A structural proposal** (new domain, changed contract, a skill needs rewriting)
  → report only. Structure changes by approval, never unilaterally
  (`memory/README.md`, evolution rule 2).

Never write `## Dump`, `## Log`, `## Changelog`, or `_system/Me.md`.

## Step 7 — Report as cards

```
Sorted: <n> directive · <n> material · <n> signal

- VERB [[<card>]] — what changed, in a clause
- VERB [[<card>]] — what changed, in a clause

Didn't do: <the road not taken, one line>
Spilled over: <where it went> (omit if nothing)
```

Lead with the verb. Close with what you deliberately left alone — that's the
evidence the deck is being curated and not just grown.

---

## Guardrails

- **Max 3 new cards per run.** More cards means each one surfaces less often;
  growth has to buy retrieval precision, not volume. Past 3, propose the rest.
- **No-op is a valid result.** If the deck already says it, say so and write
  nothing. Deck integrity beats visible activity.
- **Never delete a card outright** — merge it into its successor and leave the
  wikilink resolving, or the vault grows dead links pointing at a deletion nobody
  recorded.
- **Content edits first, renames last, `check_links.py` once at the end.**
- **Stay in the folder.** The four sanctioned exits are in Step 6 and that's all
  of them.

## Reusing this elsewhere

Steps 1, 2, 5, 6 and 7 are domain-neutral — they'd work on any `memory/` branch.
Step 3 is not: it's tuned to a deck whose unit is a *moment*. `stream-1`/`stream-2`
are reference branches where the criterion is coverage without duplication, so
SPLIT is rare and MERGE common. **`money-and-opportunities/` and `projects/*/log.md`
must never be reworked** — `LEDGER.md` is enforcement state and a log is
chronology; rewriting either falsifies a record. Generalize only when a second
domain has actually asked for it ([[systems-improve-through-experimentation]] —
v0 is the instrument for finding v1).

Related: [[_system/skills/ingest/SKILL|ingest]] · [[_system/skills/remind/SKILL|remind]] · [[_system/skills/healthcheck/SKILL|healthcheck]] · [[token-efficient-execution]] · [[mutual-teaching-loop]] · [[frameworks-and-philosophy/INDEX|the deck]]
