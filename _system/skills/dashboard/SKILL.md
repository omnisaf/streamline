---
name: dashboard
title: dashboard
type: skill
status: active
created: 2026-07-18
description: Generate the STREAMLINE visual dashboard — one self-contained, offline HTML page that shows the whole system at a glance (ARMS status, today's ritual, an interactive wikilink connection graph, projects, money/LEDGER state, onboarding progress, open loops, and a philosophy card). Read-only over the vault; parses markdown and emits dashboard.html at the vault root.
when-to-use: When the user says "build/open/refresh the dashboard", "show me the system", "regenerate the dashboard", or wants a visual overview of what's connected to what and system status. Good after /review-day and on review/health-check days, or any time structure changed (new notes, projects, or skills migrated in).
cadence: on-demand + after review-day / on review days (regenerate to reflect the latest vault state)
reads:
  - "** (walks the whole vault, skipping .obsidian / _archive)"
  - _system/Now.md
  - _system/Me.md
  - _system/routines/daily-routines.md
  - _system/applications/
  - _system/onboarding/_STATE.md
  - _system/skills/*/SKILL.md
  - daily/
  - projects/*/README.md
  - projects/*/log.md
  - memory/money-and-opportunities/LEDGER.md
  - memory/money-and-opportunities/DECISION BRIEF.md
  - memory/frameworks-and-philosophy/
  - § Open Loops.md
writes:
  - dashboard.html   # vault root — the generated output (this is the ONLY file written)
tags: [skill, system, dashboard, visualization]
---

# dashboard

The visual front end for STREAMLINE. It turns the vault into one glanceable web
page: system health by ARMS layer, whether today's ritual has run, an interactive
graph of how every note connects, project status, the money LEDGER, onboarding
progress, open-loop count, and a philosophy card of the day.

It is a **read-only view**. The generator never modifies the vault — it walks the
markdown, parses it, and writes a single self-contained `dashboard.html` (all
CSS/JS inline, no network, works offline via `file://`).

## How to run

From the **vault root**:

```
python3 _system/dashboard/generate.py
open dashboard.html
```

That's it. Python 3 standard library only (macOS ships `python3`) — no pip, no
installs, no connectors. The script prints the node/link counts it found.

## When to regenerate

- On demand — "refresh the dashboard".
- After `/review-day`, or on a review/health-check day, so it reflects the newest
  daily notes, logs, and changelog.
- After structure changes — new projects, new skills, or a batch of notes migrated
  into `memory/`. The generator discovers structure dynamically, so it always
  picks up what's currently there; you just need to re-run it.

## What it shows (panels)

1. **Header** — STREAMLINE identity, current period (from `_system/Now.md`),
   generated-at timestamp, day-streak.
2. **ARMS row** — Applications / Routines / Memory / Skills, counts + one-line
   health each.
3. **Today** — today's (or latest) daily note: has the Brief been prepared, has the
   Dump been filled, has the ritual run.
4. **Connection graph** — every note is a node, every `[[wikilink]]` an edge,
   colored by area, draggable/zoomable. Click a node for its frontmatter, inbound
   and outbound links, and an "Open in Obsidian" deep link.
5. **Projects** — one card per `projects/*` folder: status + last log line.
6. **Money** — LEDGER live-bet, budget bar, and the awaiting-approval flag from the
   DECISION BRIEF.
7. **Onboarding** — per-track progress bars from `_system/onboarding/_STATE.md`.
8. **Open loops + philosophy** — parked-item count and a philosophy card of the day
   (draw another for a cross-domain surprise).

## Notes

- The output `dashboard.html` is safe to delete anytime; re-running regenerates it.
- Everything degrades gracefully: if a well-known file is missing or renamed, that
  panel shows an empty/"not found" state instead of erroring. See
  `_system/dashboard/README.md` for the full degradation contract and how to extend
  a panel.
- Ownership: this skill and `_system/dashboard/` own `dashboard.html` and nothing
  else. It never writes into the vault's content folders.
