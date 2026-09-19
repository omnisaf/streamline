---
name: money-opportunity-search
description: Weekly (and on-demand deep) scan for side-income opportunities scored against Sathvik's actual assets and passion-streams. Surfaces a low-noise ranked shortlist (max 3), each with the smallest zero-dollar first test. Enforces the one-live-bet cap via LEDGER.
when-to-use: Scheduled weekly (Mon). On-demand for a deeper/aggressive variant when the user asks to hunt opportunities, or when a live bet's kill-criteria fire and a next move is needed.
cadence: weekly (Mon) + on-demand deep variant
reads:
  - memory/money-and-opportunities/LEDGER.md   # FIRST, always
  - memory/money-and-opportunities/            # existing plans, prior scans
  - _system/Me.md                              # identity/state snapshot
  - "§ Goals & Active Set.md"
  - "§ Two Streams.md"
  - daily/                                       # recent dumps (last ~7 days) for fresh signals
writes:
  - memory/money-and-opportunities/            # scan logs + shortlist notes ONLY
status: active
created: 2026-07-18
tags: [streamline/skill, money, opportunity-search]
---

# money-opportunity-search

Weekly external-executive scan for income opportunities. It does **not** decide and does **not** spend. It surfaces a small, honest, passion-fit shortlist and logs every scan. The user (and only the user) approves any move; the permission system, not this skill, authorizes spend.

## Rule 0 — read LEDGER first, always

Before anything else, read `memory/money-and-opportunities/LEDGER.md`.

- **If a live bet is active:** DO NOT propose a new bet. One live bet at a time is a hard cap. Instead: report on the live bet's kill-criteria (date/spend/metric), flag if any are near/breached, and offer only to help the *current* bet. If asked to start a second bet, decline and point to LEDGER.
- **Report it only when it matters (his rule, 2026-08-19).** Reading LEDGER is silent work. Mention its state **only** if the cap blocked something or real money moved. "Live bet NONE, budget untouched" is not a finding — it has been true since 2026-07-18. Keep logging it in LEDGER; keep it out of his output.
- **If live bet is NONE:** you may run a scan and produce a shortlist — but a shortlist is candidates to *validate*, never a committed bet. Filling the live-bet slot always requires an explicit user decision logged in LEDGER.

## Reads (layered context)

1. `LEDGER.md` (Rule 0).
2. `memory/money-and-opportunities/` — existing master plans ([[METHOD 1 — AI micro-tool master plan]], [[METHOD 2 — dropshipping autonomy audit]]) and prior scan logs, so you don't repeat or contradict.
3. `_system/Me.md`, `§ Goals & Active Set.md`, `§ Two Streams.md` — his assets, current goals, the passion-streams filter.
4. `daily/` recent dumps — fresh signals (a new pain he hit, a scene opportunity, an idea he voiced).

## Method — the weekly scan

1. **Gather signals** from recent dumps + goals + streams + (for the deep variant) light web research on what's selling / channels / pricing.
2. **Generate candidates** rooted in HIS actual assets: DJ/music-scene, event-organizing, EE/engineering-student, research-workflow, Stream-1 community, Stream-2 efficient-AI. Reject generic "trending" ideas that don't touch his assets.
3. **Score each** on: passion-fit (must feed Stream 1 or Stream 2 — else reject), asset-fit (does he already own the pain/distribution?), autonomy ceiling (fits ≤15 min/day post-ramp?), who-pays / willingness-to-pay, and validation speed/cost.
4. **Rank and cut to MAX 3.** Low-noise is the contract — surface only *genuine* matches. If nothing clears the bar this week, say so and surface nothing. An empty shortlist is a valid, good result.
5. **For each survivor, attach the smallest first test:** a zero-dollar, <1-week validation that could prove or kill demand *before* any build or spend (landing page + waitlist, direct asks to N real buyers, concierge/manual prototype). Always define its kill-line (metric + date).
6. **Passion-hold:** any candidate born from algorithmic/FOMO enthusiasm gets the 24-hour hold noted (per `§ Two Streams`).

## Deep / on-demand variant

Same pipeline, but: do real web research (pricing norms, distribution channels, failure rates, 2026 tooling state), run a short LLM-Council pressure test (Optimist / Skeptic / Operator) on the top candidate, and compute an honest autonomy hours-floor. Use when the user explicitly asks to hunt, or when a live bet dies and a next move is needed.

## Writes

- Only into `memory/money-and-opportunities/`. Scan log entries + shortlist notes. Never writes outside this folder. Never edits another skill's files. Never auto-modifies `Me.md` (delta-proposals go through the human-approved path).
- **Append a scan log every run** (even empty ones) so the compounding loop can see cadence and history.

## Refusals (hard)

- Refuse to propose or start a second live bet while LEDGER shows one active.
- Refuse to spend, open accounts, or execute — this skill plans and surfaces; the user approves and the permission system authorizes.
- Refuse to surface noise — if it doesn't feed a stream and touch his assets, it doesn't make the list.

## Scan log

| Date | Variant | Live bet at scan | Shortlist (max 3) | Notes |
|---|---|---|---|---|
| 2026-07-18 | (bootstrap) | NONE | Method-1 candidates seeded: DJ tooling · event-organizer · research-workflow | Master plans authored; see [[DECISION BRIEF]]. Method 2 (dropshipping) shelved. Awaiting user approval; no live bet opened. |
