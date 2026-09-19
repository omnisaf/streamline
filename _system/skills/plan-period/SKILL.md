---
name: plan-period
title: plan-period
type: skill
status: active
created: 2026-07-18
description: Period planner. Sets up a new time period (vacation, exam season, term, break) — a short interview, an optional day-by-day runway to the transition, a mode-sized daily plan, and a rewrite of _system/Now.md so every daily ritual conditions on the current period.
when-to-use: Any time the user signals a life-mode shift — "leaving for vacation in N days", "exams start...", "plan my winter break", "new term starts", "I'll be off-grid", or when prepare-day flags that today is past the current period's end date. On-demand.
cadence: on-demand (at every real transition — vacations, exam seasons, term starts, breaks)
reads:
  - _system/Me.md
  - _system/Now.md
  - § Goals & Active Set.md
  - § Open Loops.md
  - daily/periods/ (prior period plans)
writes:
  - _system/Now.md (full rewrite to the new period)
  - daily/periods/<period-name>.md (the period plan; creates the folder)
tags: [skill, temporal, planning, adhd]
---

# plan-period

Time-period awareness. Life isn't one steady state — pre-vacation urgency, off-grid vacation, exam-season lockdown, and productive-break modes each want a *different* system. This skill sets the current mode once, writes it to `_system/Now.md`, and the daily rituals read that and adapt. **The period is a regulation setpoint, not a contract.** Sized for the mode, forgiving by construction.

## Steps

1. **Load context.** Read `_system/Me.md`, the current `_system/Now.md`, `§ Goals & Active Set.md`, and `§ Open Loops.md`. Note the current period so this reads as a transition, not a cold start.

2. **Interview — briefly, one question at a time.** Max ~5 questions, and skip any the user already answered in their trigger message. Cover only:
   - **Dates** — when does the period start and end? (A vacation has both; a term may be open-ended — that's fine, leave the end as an estimate.)
   - **Lead-up** — is there a runway before it starts (e.g. "leaving in 3 days")? How many days?
   - **Hard constraints** — anything the system must respect: "no laptop", "off-grid", "exams — protect mornings", "travelling, low energy".
   - **What he wants from the period** — the 1–3 things that would make it a win (rest? one project? maintenance only?).
   - **Daily rhythm** — is there something he wants to do *every day* during it? (Keep it small.)
   One question per turn. Stop asking as soon as you have enough; don't run the full five out of habit.

3. **Build the runway plan (only if there's a lead-up).** For the N days before the transition, lay out a **day-by-day** sequence:
   - Pull pre-transition priorities from `§ Goals & Active Set.md`, `§ Open Loops.md`, and current `Now.md`.
   - Sequence them **honestly against the days available** — if there are 3 days and 6 priorities, say so and cut to what actually fits. Never pretend everything lands.
   - Front-load anything that *must* happen before he leaves (the "can't do this from a beach" items).
   - This is a plan, not a promise — missed runway items re-queue into the next day silently.

4. **Build the period plan itself.** Size the dailies to the **mode**:
   - **Vacation / off-grid:** dailies must be **SMALL and forgiving** — one tiny thing, optional, framed as an invitation ("if you feel like it: 20 min on ___"). No stacks. Missed vacation dailies **re-queue silently, never accumulate as debt.** Rest is the default, not the exception.
   - **Exam season:** the system drops to **maintenance**. Dailies protect study and sleep; needle-movers shrink to one or none; content/money engines pause. Protect whatever the constraint named (e.g. mornings).
   - **Productive break (e.g. winter break):** a real but humane build cadence — 1–2 needle-movers, the daily commitments kept.
   - **Term (final year):** the **~15 min/day floor** — the September test. Only what survives a full course load.
   For each mode, set: the **period priorities (max 3)**, the **daily commitments** (what recurs), and the **constraints**.

5. **Write the period plan** to `daily/periods/<period-name>.md` (create the `daily/periods/` folder if absent). Use a slug like `vacation-2026-07` or `fall-term-2026`. Frontmatter: title / type: period-plan / status / created / start / end / mode / tags. Body: the runway (if any), the period priorities, the daily rhythm, and the constraints. Link it from `Now.md`.

6. **Rewrite `_system/Now.md`** to the new period — the whole file, kept to its tiny shape (~15 lines, all sections present): current period + mode + dates, priorities (max 3), daily commitments, constraints, next-period one-liner, last-updated = today, and a wikilink to the `daily/periods/<period-name>.md` plan. `Now.md` is the always-read snapshot; the period file is the detail pulled on demand.

7. **Recap.** Show the user, in a few lines: the runway (if any), the period shape, and confirm `Now.md` is now set. If any dates were left as placeholders, say which — he can re-run to fill them.

## Guardrails
- **Forgiveness is structural.** Period plans never generate guilt. Missed dailies re-queue silently; an all-rest vacation day is a success, not a lapse.
- **Honesty over optimism.** If the runway can't hold the priorities, cut them out loud rather than pretend. Under-commit before a transition.
- **Match the modes to reality.** Don't hand a vacation an exam-season stack, or an exam season a build cadence. The whole point is that the mode changes the system.
- **Tiny `Now.md`.** It's loaded every ritual — token budget matters. Detail goes in the period file; `Now.md` stays a snapshot.
- **Passion-gate still applies.** Period priorities feed Stream 1 or Stream 2, or they're rest.
- Match the voice of the spine files: direct, systems-literate, warm but not fluffy.
