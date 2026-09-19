---
title: Vault Map
type: system-map
status: living
created: 2026-07-18
updated: 2026-09-19
tags: [system, map]
---

# Vault Map

Where everything lives. Rebuilt 2026-09-19 for v2.

## The mental model

**Workspace + projects.**

- The **workspace** is permanent and shared. Who he is, what he knows, what
  tools work.
- A **project** is temporary, has a real end, and dies when done. It borrows
  from the workspace and pushes back anything reusable.

Seven places, and that is the whole vault:

| Question | Where |
|---|---|
| Who am I? | `_system/Me.md` · `§ Compass.md` |
| What is true right now? | `_system/Now.md` |
| What am I working on? | `projects/` |
| What do I know? | `memory/` |
| What might I do later? | `§ Someday.md` |
| What happened? | `daily/` |
| Raw stuff, not sorted yet | `inbox/` |

---

## Root

| File | What it is | Changes |
|---|---|---|
| `CLAUDE.md` | Boot instructions for any AI session. | Rarely |
| `STREAMLINE.html` | The human explainer. Open it in a browser. | On redesign |
| `§ Compass.md` | Who he is, the two streams, the principles, the five design rules. | Rarely |
| `§ Next.md` | **The live file.** Active set (max 3) + open loops (max 10). | Weekly |
| `§ Someday.md` | Everything parked. One line each. Nothing owed. | Whenever |

**The caps are the feature.** A queue you can read in thirty seconds is a queue
you will read. `§ Open Loops.md` reached 26 KB and became a guilt engine.

## `_system/` — the machinery

| Path | What |
|---|---|
| `Me.md` | Identity snapshot. **Always loaded.** Changes only through the profile-deltas block, which he approves. |
| `Now.md` | The current period. Tiny on purpose. Rewritten only by `/plan-period`. |
| `Vault-Map.md` | This file. |
| `Skills-Map.md` | The ten skills and what each does. |
| `Tool-Registry.md` | Capabilities proven to work, with the exact commands. **This is how tooling compounds across projects.** |
| `skills/<name>/SKILL.md` | The skills themselves. Self-describing frontmatter. |
| `onboarding/` | The grill answers — how he actually works. This is the file set that keeps growing. |
| `tools/today.py` | Reads the term calendar. Used by `prepare-day`. |
| `tools/log-session.sh` | SessionEnd hook. Appends to `session-log.jsonl`. |
| `session-log.jsonl` | The capture queue. Every session leaves a marker; `/wrap` files the durable parts later. |
| `check_links.py` | Verifies nothing is silently broken. |
| `vault-lock.json` | The known-good dependency snapshot. |

## `memory/` — what he knows

Four-layer retrieval so a session loads a few hundred tokens, not thirty thousand:

```
Me.md  →  memory/INDEX.md  →  <domain>/INDEX.md  →  the leaf note
```

| Domain | Holds |
|---|---|
| `frameworks-and-philosophy/` | His own mental models. ~30 cards. The deck `remind` and `unblock` draw from. |
| `stream-1-events-music-world/` | DJing, the scene, brand, event content. |
| `stream-2-efficient-ai/` | Control systems, research, the system itself, AI tooling. |

**The capture rule:** his ideas are stored **verbatim** in a `>` quote block.
Agents write plain scaffolding around it, never inside it.

## `projects/` — the work

One folder per project: `README.md` · `log.md` · `inbox/` · `refs/`.
`log.md` always ends with a **`Next action:`** line — that is what `prepare-day` reads.

- **Active:** `fall-2026` · `capstone` · `event-content` · `streamline-system` · `streamlinesaf` · `bioimpedance`
- **Parked:** `projects/_parked/` — real ambitions, no current trigger.

## `daily/` — what happened

Append-only. One note per day, from `_TEMPLATE.md`.

| Lane | Who writes it |
|---|---|
| `## Brief` | `prepare-day`. One action + done-line. |
| `## Dump` | **Him, only.** Agents never write here. |
| `## Ingested (agent)` | `wrap` / `review-day`. Receipts, not content. |
| `## Log` | `review-day`. What moved, and tomorrow's block. |

`daily/periods/` holds period plans written by `/plan-period`.

## `inbox/` — unsorted

Anything with no home yet. `/wrap` empties it.

## `_archive/` — frozen

Never scanned by the link checker. Stale references in here are correct as
history. `_archive/v1-removed-2026-09-19/` holds everything v2 removed:
8 skills, the money module, the old spine, dead projects. Nothing was deleted —
it is all here and in git history.

Related: [[_system/Skills-Map|Skills-Map]] · [[_system/Tool-Registry|Tool-Registry]] · [[CLAUDE|CLAUDE.md]] · [[§ Compass]] · [[§ Next]]
