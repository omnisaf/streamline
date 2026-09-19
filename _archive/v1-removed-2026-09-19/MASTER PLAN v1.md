---
title: STREAMLINE — Master Plan v1 (hardened)
type: master-plan
status: executing
created: 2026-07-18
author: Fable 5 (orchestrator)
tags: [streamline/system, master-plan, fable]
---

# STREAMLINE — Master Plan v1 (hardened)

> [!ABSTRACT] What this is
> Fable 5's hardened build plan for the STREAMLINE agentic life-OS, derived from [[SYSTEM SPEC v1 — for Fable 5]]. This is the source of truth for **next steps**, the **onboarding process**, and the **modularity contract**. Built 2026-07-18 by 4 Opus sub-agents under Fable orchestration.

## Part 1 — Spec review: what holds, what changed

The spec's core patterns are correct and locked: ARMS backbone, layered context, passion-gate, one-ritual-at-a-time activation, model-agnostic markdown. Seven hardening changes were applied:

1. **`/catchup` — re-entry protocol.** ADHD systems die on day 4 of an absence, not on busy days. `/catchup` reads the gap since the last dump, summarizes what the system did on its own, asks zero questions about where you were, and hands you one next action. Forgiveness as a *skill*, not a principle.
2. **Skills-Map is generated, never hand-edited.** Every skill folder carries frontmatter (`name`, `when-to-use`, `cadence`, `reads`, `writes`). `_system/Skills-Map.md` is rebuilt from those by `/monthly-health-check`. This is the modularity keystone.
3. **Onboarding is continuous, not a phase.** The deep grill (Phase 2) stays, but every `/review-day` may end with one optional grill question and can propose **profile deltas** to `Me.md`. You approve deltas; nothing self-modifies silently. The system's model of you compounds weekly, forever.
4. **Money module gets an enforcement file.** `memory/money-and-opportunities/LEDGER.md`: current live bet (max 1), spend vs. $200 cap, kill-criteria with dates, decision log. Every money skill reads it first and refuses to propose a second live bet.
5. **Vault-root `CLAUDE.md`.** Any model/session pointed at this vault boots correctly: load `Me.md`, consult the maps, follow write conventions. This *is* the layered-context entry point.
6. **Content metrics degrade gracefully from day one.** `projects/streamlinesaf/metrics.md` takes 30-second manual entries; the learning loop runs on that. A connector, if available, is an upgrade — never a dependency.
7. **Daily dump survives the worst-case phone path.** Text yourself → paste anything unformatted into today's note → `/review-day` sorts it. The skill handles empty days (log "rest day", no guilt), multi-day backlogs, half-sentences. **Zero required structure is the contract.**

## Part 2 — Modularity contract

- **A module = a folder.** Skills: `_system/skills/<name>/SKILL.md` (portable, any skill-capable model). Projects: `projects/<name>/` with `README/log/inbox/refs`. Memory domains: `memory/<domain>/`.
- **Self-description over central registry.** Each module's frontmatter declares what it is, when it runs, what it reads/writes. Maps are *views*, regenerated — never the source of truth.
- **Disjoint write ownership.** No two skills write the same file, except `daily/` logs (append-only) and `Me.md` (delta-proposals only, human-approved).
- **Plain-English reconfiguration.** Say it in the dump ("make the morning brief shorter") → `/review-day` flags it → next session rewrites the skill. Config *is* markdown.
- **Model-agnostic floor.** Nothing depends on Claude-only features. Connectors (Outlook, analytics) are declared in `_system/applications/` as optional enhancements with documented manual fallbacks.

## Part 3 — What was built (4 Opus sub-agents, disjoint ownership)

| Agent | Owns | Delivers |
|---|---|---|
| **1 · Daily Loop** | `_system/skills/{prepare-day,review-day,remind,unblock,catchup}/`, `daily/`, `_system/Me.md`, `_system/Vault-Map.md`, `memory/frameworks-and-philosophy/` seed, `QUICKSTART.md` | The tomorrow-ready ritual: morning brief + nightly dump processing + philosophy cards + re-entry |
| **2 · Content Engine** | `_system/skills/content-*/`, `projects/streamlinesaf/`, `_system/applications/social-analytics.md` | `/content-hook`, `/content-research`, `/content-plan`, `/content-autodraft` (drafts-only, never auto-posts), analytics-connector research + manual fallback |
| **3 · Money Module** | `memory/money-and-opportunities/`, `_system/skills/money-opportunity-search/` | Both master plans (AI micro-tool first; dropshipping autonomy-audit), LLM-Council pressure test, LEDGER.md, decision brief for your approval |
| **4 · Onboarding** | `_system/skills/onboard/`, `_system/onboarding/` | Checkpointed resumable grill across 5 tracks: ambitions · ADHD profile · learning preferences · work style · communication preferences; + the continuous one-question-per-night drip |

Orchestrator (Fable): scaffold, this plan, `CLAUDE.md`, verification, `Skills-Map.md` generation, `~/.claude/skills` wiring.

## Part 4 — Next steps

1. **Tomorrow:** run `/prepare-day` cold. Dump at night (text-yourself → paste). Run `/review-day`. That's the whole ask. One ritual. See [[QUICKSTART]].
2. **This week (pre-vacation):** start `/onboard` — even 2 sessions. It's checkpointed; stopping mid-track costs nothing. Read `memory/money-and-opportunities/DECISION BRIEF.md`; approve/reject a direction (no spend yet).
3. **Migration/KB seed — deliberately deferred.** High-volume, low-judgment work; must not compete with ritual formation. A future session executes [[_system/sources/MIGRATION BRIEF]] to lift signal from `academia`/`musiclifevisions` into `memory/`, originals to `_archive/`. `mcrae` stays put as the live-stakes exemplar.
4. **Week 2+:** activate `/weekly-review` only after ~5 successful `/prepare-day` runs. Then Phase-3 money build per the approved brief.
5. **September test checkpoint:** before term, run `/monthly-health-check`; cut anything that hasn't earned its 15 min/day.

## Part 5 — Decisions closed (spec §12 open items)

- **Routine run-times:** `/prepare-day` 8:30am · `/review-day` 10:00pm · `/weekly-review` Sun 11am · `/money-opportunity-search` Mon · `/tech-radar` Fri · `/monthly-health-check` 1st of month. Adjustable in plain English.
- **Social-analytics connector:** researched by Agent 2 → `_system/applications/social-analytics.md`; manual fallback ships regardless.
- **AI-agent vertical:** Agent 3 proposes 3 candidates from your actual assets; **you pick** — passion-gate calls are never delegated.
- **Plan tier:** stay Pro until nightly auto-filing + engines are live and the weekly cap pinches; then Max 5×. Revisit after 2 real weeks.
- **Graph/visual polish:** still deferred.
