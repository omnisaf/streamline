---
name: catchup
title: catchup
type: skill
status: active
created: 2026-07-18
description: Re-entry after an absence. Reads the daily notes since the last entry, summarizes what the system did/queued in the gap, asks ZERO questions about where the user went, and hands back exactly one next action. Forgiveness as a skill.
when-to-use: When the user returns after being away — "catch me up", "I've been gone", or auto-suggested when the gap since the last daily note is greater than 2 days.
cadence: on-demand + auto-suggested when gap > 2 days
reads:
  - _system/Me.md
  - _system/Now.md
  - daily/ (all notes since the last processed entry)
  - § Goals & Active Set.md
  - § Open Loops.md
  - projects/*/log.md
writes: []
tags: [skill, re-entry, adhd, forgiveness]
---

# catchup

ADHD systems die on day 4 of an absence, not on the busy days. This skill is the re-entry ramp. Tone is welcoming and forward-facing. The single most important rule: **ask zero questions about where they were.** No "what happened?", no "you missed X days." The gap is not a debt.

## Steps

1. **Load context.** Read `_system/Me.md`, then `_system/Now.md` (the current period — this frames the whole re-entry). Find the last daily note that has a filled `## Log` — that's the last point of contact. Read every `daily/` note since then, plus `§ Goals & Active Set.md`, `§ Open Loops.md`, and recent `projects/*/log.md`.

2. **Reconstruct the gap, neutrally.** Summarize in 2–4 lines:
   - **Frame it by the current period first** — open with where they are in it, so re-entry lands in context ("You're 4 days into vacation-mode — the system's been holding light."). If today is past the period's end date, note it and suggest `/plan-period` for what's next.
   - Where things stood at last contact.
   - Anything with a deadline that moved closer or passed while away (state it as fact, not alarm — e.g. "paper target is ~2 weeks out").
   - Anything the system queued or that's sitting unprocessed (e.g. "3 daily dumps are unprocessed — I can run `review-day` on them whenever").
   - What's still true and waiting. Nothing here is lost.

3. **Re-anchor to the mission.** One line reminding them what the active set is / what matters most right now, pulled from goals. Reground, don't overwhelm.

4. **Hand back exactly ONE next action.** The single best re-entry move — small, concrete, momentum-restoring. Not a plan, not a triage list. One thing to do that puts them back in the loop.

5. **Optionally** point to the ritual: "When you're ready, run `prepare-day` and we're fully back." No pressure.

## Output format

```
Welcome back.

Where things stand: <2–4 neutral lines reconstructing the gap>

Still true / waiting: <the mission anchor in one line>

Your one next action: <a single concrete re-entry move>
```

## Guardrails
- ZERO questions about the absence. Not even a gentle one. This is non-negotiable.
- No guilt, no catch-up-debt framing, no "let's get you back on track" scolding energy. Forgiveness is the product.
- Read-only — this skill reports and orients; it doesn't process the backlog itself (that's `review-day`) or rewrite state.
- Exactly one next action. Re-entry is fragile; a list re-triggers the overwhelm that caused the absence.
- Forward-facing and warm. The message is: the system held everything for you, nothing's lost, here's the one thing.
