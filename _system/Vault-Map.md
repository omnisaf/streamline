---
title: Vault-Map — what lives where
type: map
status: living
created: 2026-07-18
tags: [system, map]
---

# Vault-Map

Orientation for any model landing cold. Boot via `CLAUDE.md`: load `_system/Me.md`, consult this map + `_system/Skills-Map.md`, follow write conventions. One line per location.

## The Spine (vault root) — the constitution, human-facing
⚠️ **Load-bearing. Do not move these out of the vault root.** Skills declare them by bare filename and skip `_archive/` entirely, so relocating one silently breaks every skill that reads it. (This happened once — they were archived as "old build" and restored 2026-08-02.)
- `§ Goals & Active Set.md` — summer goals + this week's active set (3 max) + the open passion-vs-money decision. **Read by 5 skills** (prepare-day, catchup, plan-period, money-opportunity-search, onboard).
- `§ Two Streams.md` — the two passion streams that filter all attention. **Read by 5 skills** (content-hook/-plan/-research, money-opportunity-search, onboard).
- `§ Principles.md` — his own writing: control-theory-onto-life, mantras, affirmations, operating rules. Source for the philosophy deck. **Read by 5 skills** (remind, unblock, content-hook/-plan, onboard).
- `§ Open Loops.md` — everything parked with a trigger condition. The brain-empty backlog. **Read by 4 skills and WRITTEN by review-day** — the only spine file that is a write target.

### Retired spine files — now in `_archive/`, correctly (0 skills read them)
- `00 — Blueprint.md` — original design doc; superseded by `CLAUDE.md` + `_system/sources/Life-OS Blueprint.md`.
- `01 — Today.md` — legacy today-pointer; daily work lives in `daily/`.
- `05 — Context.md` — legacy working-memory file; distilled into `_system/Me.md`.

## daily/ — the ritual surface, human-facing, append-only
- `_TEMPLATE.md` — the daily note skeleton (Brief / Dump / Log / Changelog).
- `<date>.md` — one note per day. `prepare-day` fills Brief; user fills Dump; `review-day` fills Log + Changelog.

## projects/ — one folder per live project, human-facing
- Each: `README.md` (what it is + next action) · `log.md` (dated progress + next actions) · `inbox/` (project-specific captures) · `refs/` (papers, links, files).
- Cal Newport rule: info lands *in* the project folder, not a generic inbox. Folders may be scaffolded-but-empty until active.
- **Exception — `event-content/` is a standing parent with subprojects.** Every event promo campaign lives at `event-content/campaigns/<name>/` and dies after scoring; the parent does not. `campaign-ledger.md` is the gate that [[_system/skills/campaign-loop/SKILL|campaign-loop]] reads first — a new campaign does not open until the previous one is scored. Shared cross-campaign data sits in `event-content/shared/`. See [[projects/event-content/README|event-content]].

## memory/ — the PKB (ARMS: Memory), loaded on demand
- **Retrieval contract: `INDEX.md` first** (the router — one line per branch), then only the needed domain's `INDEX.md`, then leaf notes. `README.md` is the PKB constitution (design rationale + evolution rule).
- `stream-1-events-music-world/` — djing, mactechnhouse-ukg, brand-and-content (seeded from migration).
- `stream-2-efficient-ai/` — control-systems-to-life, research (bioimpedance/TinyML), automation-systems.
- `frameworks-and-philosophy/` — the 18-card resurfacing deck `prepare-day`/`remind`/`unblock` draw from.
- `money-and-opportunities/` — the pool the money engine reads/writes; `LEDGER.md` caps one live bet; `OPPORTUNITY POOL.md` holds migrated business ideas.
- `experience-ledger.md` *(domain root, cross-cutting)* — living record of roles, skills and flagship evidence across all streams. Load for résumé/application/interview/"can he do X?" questions; **append to it whenever a project ships.**

## Root guides
- `MASTER PLAN v1.md` — the build plan + next steps. `QUICKSTART.md` — the three daily moves. `INTERFACES.md` — how/where to use the system. `dashboard.html` — generated visual front end (regenerate via `/dashboard`).

## _system/ — the operating layer (ARMS)
- `Me.md` — always-loaded identity/state snapshot. Changes only via approved profile deltas.
- `Now.md` — tiny always-read temporal snapshot (current period/mode/priorities). Rewritten by `/plan-period`; read by every daily ritual.
- `Vault-Map.md` — this file.
- `Tool-Registry.md` — ⭐ **what this vault can actually do, and how to run it.** Verified capabilities only (IG/TikTok scraping, video-to-frames, browsing), with the exact recipe and known gotchas — plus an explicit *known gaps* list. Added 2026-08-29 to close the "a tool installed for one project is invisible to the next" gap. Any session that installs or proves a capability adds a row.
- `Skills-Map.md` — generated view of all skills (rebuilt from skill frontmatter; not hand-edited).
- `skills/<name>/SKILL.md` — the portable 15-skill suite (daily: prepare-day/review-day/catchup · support: remind/unblock/**ingest** · content-hook/-research/-plan/-autodraft · money-opportunity-search · onboard · plan-period · dashboard · healthcheck).
- `check_links.py` — ⚠️ **the vault's compiler.** Verifies every skill dependency, wikilink, code path and load-bearing back-reference still resolves. Run after ANY structural change: `python3 _system/check_links.py`. See [[_system/skills/healthcheck/SKILL|healthcheck]].
- `vault-lock.json` — the known-good dependency set. Drift from it is how a moved/renamed/archived file gets caught. Re-bless with `--update-lock` **only** after verifying an intentional change.
- `dashboard/` — `generate.py` (stdlib-only) builds `dashboard.html` from the live vault. **Hardcodes spine paths** — update it when renaming a spine file.
- `docs/how-streamline-works.html` — **start here if you're new to this vault, or explaining it to someone else.** Self-contained interactive teaching page: the architecture, the dependency graph, the 2026-08-02 silent-breakage incident, and the integrity system built in response. Open in any browser; no internet needed.
- `routines/` — scheduled-task definitions + run-times (see `daily-routines.md`).
- `applications/` — optional connector config (Outlook/calendar, social analytics). Enhancements, never dependencies.
- `onboarding/` — resumable mission-onboarding state files.
- `sources/` — preserved originals (Blueprint, spec, thought-dumps, video notes).

## inbox/ — generic capture, processed nightly
- Loose captures and transcripts awaiting routing by `review-day`.

## _archive/ — originals preserved untouched, migrated 2026-07-18
- `academia/`, `musiclifevisions/`, `mcrae/` (the live-stakes exemplar) + loose root files. Signal lifted into `memory/`; full sources remain here. Skills and the dashboard skip this folder.
