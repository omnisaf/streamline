---
title: streamline-system — log
type: project-log
created: 2026-08-12
---

# Log

**Next action:** decide the ingestion convention (`## Ingested (agent)` lane + a thin `/ingest` skill) — it's the cheapest item on the list and every other build writes through it.

---

- **2026-08-12 — Project created.** System-build work had no home; it was scattered across daily notes and [[§ Open Loops]]. Now tracked here. Three specs captured from the 08-12 dump:
  - [[projects/streamline-system/inbox/dashboard-v2-spec|dashboard v2]] — v1 declared a graph toy, respec not iterate. Load-bearing requirement is *zero friction from seeing → acting* (links that open the `.md`, the URL, or a terminal with the skill pre-loaded). Key unlock found while speccing: **the nightly `## Changelog` can serve as the update feed**, so the dashboard never re-parses the vault — that solves his "token-intelligent refresh" constraint.
  - [[projects/streamline-system/inbox/remote-and-phone-control|phone/remote control]] — third time raised (07-21, 07-24, 08-12). Surfaced a forced ordering: **sync+backup → runner → automations.** Automations on a sleeping MacBook do not fire, so the automation plan depends on this, not the other way round.
  - [[projects/streamline-system/inbox/media-backlog-ingestion|media + Lists backlog]] — split into live-capture (compounds) vs backlog (a chore that ends). Design: AI triages, human keeps/kills, batch-capped.
- **2026-08-12 — Ingestion model settled** and written up as [[streamline-ingestion-model]], answering the open question from the 08-02 note. Three lanes; `## Dump` stays human-only; agents get their own section. Reason is stability, not tidiness — agent prose in the human lane makes the next sweep extract insights from its own output.
- **2026-08-12 — `review-day` backlog detection made cheap.** It was implicitly reading every file in `daily/` to find unprocessed notes (~8k tokens today, linear growth — ~150 notes by December). Replaced with a single `grep`-based scan. See changelog in [[daily/2026-08-12]].
- **2026-08-12 — `healthcheck` skill was not invocable.** It exists at `_system/skills/healthcheck/` but was missing from the 13 project-scoped symlinks in `.claude/skills/`, so `/healthcheck` silently did not exist. Symlinked. (`check_links.py` itself was fine and reports clean — it was only the skill entry point that was missing.)
- **2026-08-12 — "SaaS skills folder" question resolved** (from 07-28): nothing named `saas` exists anywhere under `~/.claude`. It was almost certainly the 13 global vault symlinks he saw before the 08-02 cleanup moved them to project scope. Nothing to delete. One global skill remains loading into every session machine-wide: `teach-me` — his call whether it earns its place.
