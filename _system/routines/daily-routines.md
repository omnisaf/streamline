---
title: Daily routines — definitions
type: routines
status: active
created: 2026-07-18
tags: [system, routines, arms]
---

# Daily routines

Routine **definitions** (ARMS: Routines). These declare *what runs when*. Actual scheduling is wired later by the user in Cowork / Claude Code — this file is the source of truth those wirings point at. Run-times are adjustable in plain English (say it in the dump; `review-day` flags it, a session updates this file).

## Activation posture
Rituals activate **one at a time**. Start with `prepare-day` only. Add `review-day` once the morning brief is effortless. Everything else waits. An ADHD-durable system adds the next support only after the prior one runs without friction.

## Definitions

### prepare-day — 8:30am daily
- **Skill:** `_system/skills/prepare-day/SKILL.md`
- **Trigger:** scheduled each morning 8:30am; also on-demand ("prepare my day").
- **Does:** writes today's `## Brief` — 1–3 needle-movers + one philosophy card (+ optional read-only calendar, + light-day backburner suggestion).
- **Output:** `daily/<today>.md` (creates it from `_TEMPLATE.md` if absent).

### review-day — 10:00pm daily
- **Skill:** `_system/skills/review-day/SKILL.md`
- **Trigger:** scheduled each night 10:00pm; also on-demand ("review my day").
- **Does:** ingests today's `## Dump`, files literal + insight, routes to memory/projects/open-loops, writes `## Log` + `## Changelog`. Handles empty (rest day) and multi-day backlog. May end with one grill question; may propose a `Me.md` delta.
- **Output:** `daily/<date>.md` logs + new/updated notes across `memory/`, `projects/`, `§ Open Loops.md`.

### catchup — auto-suggested when gap > 2 days
- **Skill:** `_system/skills/catchup/SKILL.md`
- **Trigger:** auto-suggested when the most recent filled daily `## Log` is more than 2 days old; also on-demand ("catch me up").
- **Does:** reconstructs the gap neutrally, re-anchors to the mission, hands back exactly one next action. Asks zero questions about the absence.
- **Output:** none (read-only; orients the user, then `review-day` processes any backlog).

## On-demand (no schedule)
- `remind` — surface relevant frameworks for what the user is facing.
- `unblock` — smallest next physical action for a named block.
- `plan-period` — sets the current time period (vacation, exam season, term, break). Interviews briefly, writes a runway + period plan, and rewrites `_system/Now.md`. Run it at any real transition ("leaving for vacation in 3 days", "exams start...", "plan my winter break"). Every daily ritual above reads `Now.md` and conditions its output on the current period.

## Notes
- These are definitions, not the scheduler. Wiring (cron / Cowork tasks / Claude Code) is done by the user later.
- Weekly/monthly routines (`weekly-review`, `money-opportunity-search`, `tech-radar`, `monthly-health-check`) are defined by other agents; run-times are locked in `MASTER PLAN v1.md` Part 5.
