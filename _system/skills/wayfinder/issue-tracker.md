# Issue tracker for this vault — local markdown, inside the project

Wayfinder ships expecting a repo with an issue tracker. This vault has no
tracker and does not want one — a second place to look is exactly the bloat v2
removed. So the map lives **inside the project it belongs to**.

Written 2026-09-20 for STREAMLINE v2. This file replaces the upstream
`issue-tracker-local.md`. Same operations, different paths.

## Where things live

An "effort" is a project in `projects/`. The map lives with it.

```
projects/<project>/wayfinder/
  map.md                     the map: Destination · Notes · Decisions so far · Fog
  issues/01-<slug>.md        one decision ticket per file, numbered from 01
  issues/02-<slug>.md
```

**Not `.scratch/`.** Everything about a project stays in that project's folder —
[[store-info-where-work-happens]]. When the project closes, the map closes with it.

## Ticket file shape

```markdown
# <ticket title>

Type: research | prototype | grilling | task
Status: open | claimed | resolved
Blocked by: 01, 03        ← omit the line if nothing blocks it

<the question this ticket exists to answer>

## Answer
<written when resolved>

## Comments
<appended conversation>
```

## Operations

- **Frontier** — scan `projects/<project>/wayfinder/issues/` for files that are
  open, unblocked and unclaimed. Lowest number wins.
- **Blocked** — a ticket is unblocked when every ticket in its `Blocked by:`
  line is `Status: resolved`.
- **Claim** — set `Status: claimed`, save, *then* start work.
- **Resolve** — append the answer under `## Answer`, set `Status: resolved`,
  then add a one-line gist plus link to `## Decisions so far` in `map.md`.

## Vault rules that still apply

These override anything upstream:

1. **His words stay verbatim.** A decision that came out of his mouth goes into
   the ticket in a `>` quote block, unedited. Scaffolding goes around it.
   → `CLAUDE.md`, capture voice.
2. **One question at a time** when grilling. Never a form, never a list of five.
3. **The project log is still the source of truth for "where I left off."**
   When the map moves, update `projects/<project>/log.md` with a
   `Next action:` line. That is what `prepare-day` reads in the morning.
4. **Closing the project closes the map.** Run `/wrap` — durable knowledge goes
   to `memory/`, proven tools to `Tool-Registry`. The map itself is working
   material and dies with the project.

Related: [[_system/skills/project/SKILL|project]] · [[_system/Tool-Registry|Tool-Registry]]
