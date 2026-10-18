---
title: Migration Brief — KB seed from old vaults
type: build-brief
status: superseded — executed 2026-07-18
created: 2026-07-18
executed: 2026-07-18
tags: [streamline/system, migration, build-brief, superseded]
---

> [!SUCCESS] SUPERSEDED — executed 2026-07-18
> This brief has been **executed and superseded** by the PKB migration (Agent 5). The spec below is preserved for provenance; the living rules now live in [[memory/README|memory/README.md]] (the PKB constitution) and the router is [[INDEX|memory/INDEX.md]].
> **What was done:** 25 new `memory/` notes created across all four domains (6 framework cards incl. the `mcrae` live-stakes meta-lesson; 7 stream-2 research/control/automation/embedded notes; 9 stream-1 brand/djing/mactechnhouse notes; 1 money opportunity-pool); router `INDEX.md` + 4 domain `INDEX.md` + `README.md` wired; `projects/bioimpedance` seeded with "where I left off" state + 3 PDFs + pointer notes; `projects/dj-automation/inbox` + `projects/mactechnhouse/inbox` seeded; Content-Plan signal copied into `projects/streamlinesaf/refs/`; four `content-*` skills repointed off `academia/`; `academia/`, `musiclifevisions/`, `mcrae/` + loose root files moved to `_archive/`; legacy `pkb/` removed. Full changelog: `daily/2026-07-18.md`.
> **Deviations from the spec below:** DJ tooling ideas were routed to `projects/dj-automation/inbox/` (per this table); the empty `CRATES.md`/`CONSTRAINTS > GOALS.md` in `musiclifevisions` held no content — the real crate philosophy came from the root "been debating… crates" note. Business/automation ideas landed in both `automation-systems/` (technical) and `money-and-opportunities/OPPORTUNITY POOL.md` (governed by LEDGER). PDFs were *moved* to `projects/bioimpedance/refs/` (not linked in place) per the updated Agent-5 brief. `Vault-Map.md` was NOT hand-edited (orchestrator regenerates it).

# Migration Brief — seeding `memory/` from the old vaults

> [!INFO] Original spec (for provenance)
> Deferred work per [[MASTER PLAN v1]] Part 4 — now complete. Left verbatim below.

## The job
One pass. Lift **signal** — frameworks, recurring people, decisions, durable ideas — from the old vaults into `memory/`, as individual notes with frontmatter + `[[wikilinks]]`. Leave every original untouched; copy whole old vaults into `_archive/` when done. Never delete anything.

## Sources → destinations

| Source | What to lift | Destination |
|---|---|---|
| `../academia/DJ content/`, `Music Ideas.md`, IG content notes | DJ/content ideas still alive | `memory/stream-1-events-music-world/` (+ anything actionable → `projects/streamlinesaf/inbox/`) |
| `../academia/mactechnhouse/` | event/community ideas | `memory/stream-1-events-music-world/mactechnhouse-ukg/` |
| `../academia/elamien research/` | research state, ideas, gaps | `memory/stream-2-efficient-ai/research/` (+ live next-actions → `projects/bioimpedance/`) |
| `../academia/EE Fundentals…`, `to life.md` | control-theory-onto-life mappings | `memory/stream-2-efficient-ai/control-systems-to-life/` |
| `../academia/Technology Systems For Me + Career/` | business/automation ideas (diald/dropspot, cloud, lighting/AV) | `memory/money-and-opportunities/` + `memory/stream-2-efficient-ai/automation-systems/` |
| `../academia/writing/`, philosophy notes (`FEELINGS…SHIVA`, etc.) | frameworks, affirmations, writing | `memory/frameworks-and-philosophy/` |
| `../academia/grand content plan.md` + Content Plan (Claude project) | content strategy | `projects/streamlinesaf/refs/` |
| `../musiclifevisions/` (CRATES, CONSTRAINTS > GOALS, DJ AI tools) | crate philosophy, DJ tooling ideas | `memory/stream-1-events-music-world/djing/` + tooling → `projects/dj-automation/inbox/` |
| `../mcrae/` | **do not migrate** — stays in place as the live-stakes exemplar; add one pointer note in `memory/frameworks-and-philosophy/` |
| Loose files in `../` root (`Hand to fable.md`, crate-structure note, PDFs) | triage: link PDFs in place, lift notes | case by case |

## Rules
- Signal only. A note earns migration if it would change a future decision or feed a skill. Skip drafts, duplicates, dead ideas — they stay in `_archive/` anyway.
- Every migrated note: frontmatter (`title`, `type: memory`, `source: <original path>`, `created`, `tags`), links to related notes, one-line "why this matters" if not obvious.
- Update `_system/Vault-Map.md` counts when done; run `/monthly-health-check` afterward to verify links.
- Recap the whole migration as a changelog entry in that day's daily note.
