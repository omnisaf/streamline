---
name: wrap
title: wrap
type: skill
status: active
created: 2026-09-19
description: Close a work session. Pulls the durable value out of what just happened, files it where it belongs, updates the project log, and leaves a one-line receipt. Replaces the old `ingest` skill.
when-to-use: End of any real work session. Say "wrap" / "wrap this up" / "file this". Also auto-suggested when the session-end hook has queued unprocessed sessions.
cadence: end of every work session + on-demand
reads:
  - _system/Me.md
  - _system/session-log.jsonl
  - memory/INDEX.md
  - projects/<active>/log.md
writes:
  - memory/**/ (new or updated notes)
  - projects/<name>/log.md
  - _system/Tool-Registry.md (when a new tool was proven)
  - daily/<today>.md (## Ingested lane only)
  - § Next.md (only when a loop opened or closed)
tags: [skill, capture, session-close]
---

# wrap

**The compounding engine.** Every work session produces things worth keeping —
a technique that worked, a tool that got proven, a decision and its reason, an
idea he said out loud. Without this skill they die in a transcript.

Replaces `ingest` (2026-09-19), which he said was written too complicatedly.

## The one rule that matters

**His ideas get stored verbatim, in a `>` quote block.** You write short plain
scaffolding *around* the quote — a title, a `source:` line, one line on when it
applies, `Related:` links. You never paraphrase him.

Allowed inside a quote: spelling, lazy grammar, trimming with `[…]`. Nothing
else. Free to rewrite: tasks, logistics, status, logs.

Unsure whether something is an idea or a task? **Treat it as an idea and quote it.**

Why: a paraphrase becomes the source next time a session reads it. The loss
compounds every pass and always reads fine. → [[model-collapse-recursive-training]]

## The four buckets

Sort everything from the session into exactly these. Anything that fits none is
not durable — drop it silently.

| Bucket | Goes to | Test |
|---|---|---|
| **Knowledge** | `memory/<stream>/` | Would this be useful on a *different* project in six months? |
| **Project state** | `projects/<name>/log.md` | Is this "where I left off" for one specific piece of work? |
| **Capability** | `_system/Tool-Registry.md` | Did we prove a tool, command, or recipe works? |
| **About him** | `_system/Me.md` profile deltas | Did he reveal something durable about how he works? |

## Steps

1. **Check the queue.** Read `_system/session-log.jsonl` for entries with
   `"processed": false`. Those are sessions the hook recorded but nobody has
   filed yet. Process them alongside the current session, oldest first.

2. **Pull the durable value.** Go through what actually happened and sort into
   the four buckets. Be strict — most of a session is not durable.

3. **File it.**
   - **Knowledge** → a leaf note in the right `memory/` domain. Check
     `memory/INDEX.md` first: prefer updating an existing note over making a new
     one. Add the new leaf to its domain `INDEX.md`.
   - **Project state** → append to `projects/<name>/log.md`. Always end the log
     with a **`Next action:`** line — that is what `prepare-day` reads tomorrow.
   - **Capability** → a row in `_system/Tool-Registry.md`: what it does, the
     exact command, and what it cannot do.
   - **About him** → a dated line under `## Profile deltas (pending approval)`
     in `_system/Me.md`. **Never edit the body of `Me.md` directly.** He approves.

4. **Connect it.** Every new note gets at least one `[[wikilink]]` to something
   that already exists. A link to a note that does not exist yet is fine — it
   marks something worth writing. An orphan note is a note that will never be
   read again.

5. **Update `§ Next.md`** only if a loop genuinely opened or closed. Respect the
   cap: 10 loops. If an eleventh arrives, move the weakest to `§ Someday.md`.

6. **Leave a receipt** in `daily/<today>.md` under `## Ingested (agent)` — one
   line per filed item, with wikilinks. Create today's note from the template if
   needed. **Never write in `## Dump`.** That lane is his.

7. **Mark the queue processed.** Set `"processed": true` on the entries you
   handled.

## Output to him

Three lines maximum. He is finishing a session, not starting a reading task.

```
Filed: <n> things.
<the single most valuable one, as a wikilink + 4 words>
Next on <project>: <the next-action line you wrote>
```

## Guardrails

- **Never write to `## Dump`.** Agent lane and human lane stay separate.
- **Never edit `_system/Me.md` outside the deltas block.**
- Do not file for the sake of filing. A session with nothing durable gets
  "Nothing worth filing" and that is a correct, good answer.
- Do not summarise the session back to him. He was there.
- If a decision was made, store **the reason**, not just the decision. The
  reason is what is reusable.

Related: [[streamline-ingestion-model]] · [[model-collapse-recursive-training]] · [[_system/Tool-Registry|Tool-Registry]]
