---
name: prepare-day
title: prepare-day
type: skill
status: active
created: 2026-07-18
description: Morning brief. Picks 1–3 needle-movers for today and pairs them with one contextual philosophy card, written into today's daily note under "## Brief".
when-to-use: Every morning, or any time the user says "prepare my day" / "prepare-day" / "what should I do today". First ritual of the day.
cadence: scheduled 8:30am daily + on-demand
reads:
  - _system/Me.md
  - _system/Now.md
  - § Goals & Active Set.md
  - § Open Loops.md
  - projects/*/log.md
  - projects/*/README.md
  - daily/ (last 1–3 notes)
  - memory/frameworks-and-philosophy/
  - _system/applications/ (optional Outlook/calendar connector, read-only)
writes:
  - daily/<today>.md (## Brief section only)
tags: [skill, daily-loop, morning-ritual]
---

# prepare-day

The morning ritual. Output is short, decisive, and depletion-proof: the user should be able to read it half-awake and just *execute*. **You pick. They execute.** Never hand back a menu of options.

## Steps

1. **Load context.** Read `_system/Me.md` first (identity/state), then `_system/Now.md` (the current time period — this conditions everything below). Then read `§ Goals & Active Set.md` for current goals + active set, and `§ Open Loops.md` for deadlines and backburner items.
   - **Period-end check:** if today's date is past the `Current period` end date in `Now.md` (and it isn't an open-ended estimate), open the brief with one line — "This period ended <date> — run `/plan-period` to set what's next." — then continue with the day as normal. Don't block the brief on it.

2. **Gather candidate next-actions** from:
   - Goals in `§ Goals & Active Set.md` (especially whichever goal is most behind).
   - `projects/*/log.md` — the most recent "next action" line in each active project's log. If a project folder is empty or has no `log.md`, skip it silently (folders are scaffolded before they're filled — never error, never mention it).
   - The last 1–3 notes in `daily/` — unresolved threads, things the user said they'd do, momentum from yesterday.
   - Deadlines in `§ Open Loops.md` and goal target dates (e.g. paper ~early August). Weight anything with a near date.

3. **Pick 1–3 needle-movers.** Ruthless prioritization, **sized and filtered by the current period in `Now.md`:**
   - **The period's priorities and daily commitments come first** — a needle-mover that serves a `Now.md` priority beats a generic one. Respect the period's constraints (e.g. "no laptop" → no screen-work items; "exams — protect mornings" → nothing that eats the protected block).
   - **Size to the mode:** `vacation`/off-grid → one small, optional, invitation-framed item (or none — rest is the default); `exam-season` → drop to maintenance, one needle-mover or none, protect study; `term` → the ~15 min/day floor; `productive-break`/`pre-vacation` → normal 1–3.
   - Favor the goal that is most behind and has live stakes (people watching).
   - Each item must feed Stream 1 or Stream 2 (passion-gate). If nothing qualifies, that's fine — fewer items.
   - Phrase each as a concrete physical action, not a topic. "Draft the methods section intro (1 paragraph)" not "work on paper."
   - Default to fewer. One real needle-mover beats three vague ones. Depleted-day floor: one item.

4. **Load-awareness:**
   - **Light day** (few deadlines, thin active set, calendar clear): add ONE long-wanted backburner item from `§ Open Loops.md` — pick something whose trigger is now plausibly met, framed as an invitation not an obligation ("Bandwidth today? You've wanted to ___ for a while.").
   - **Heavy day:** hold backburner items; keep the brief to the single most important thing.
   - **Previously skipped items re-queue silently.** If a needle-mover from a prior brief wasn't done, surface it again with zero comment on the miss. No guilt, ever.

5. **Add ONE philosophy card.** From `memory/frameworks-and-philosophy/`:
   - **Usually contextual** — match the card to the day's mission. Research-heavy day → [[control-systems-model-of-life]] or [[derivative-thinking]]. Money/decision tension → [[slow-burn-over-fast-money]] or [[the-passion-gate]]. Content/posting → [[magnitude-vs-phase]]. Depleted/hard day → [[dont-give-up]] or [[everything-i-want-wants-me-more]].
   - **Occasionally (~1 in 5) serendipitous** — pick a random or spaced-repetition card regardless of fit, for cross-domain surprise. This is a feature, not noise.
   - Surface it as a `[[wikilink]]` + one line on *why it applies today*. Never paste the whole card. **If the card has an `## In his words` block, use his sentence as that line** — it lands harder than a summary of it.

6. **Calendar (optional, read-only).** If an Outlook/Google connector is declared in `_system/applications/` and available, pull today's events for soft time-blocks and note them in one line. **If no connector, degrade silently** — do not mention calendar at all, do not error.

7. **Write the brief** into today's note (`daily/<today>.md`, e.g. `daily/2026-07-18.md`) under the `## Brief` heading. Create today's note from `daily/_TEMPLATE.md` if it doesn't exist yet. Replace/fill the `## Brief` section only — never touch `## Dump`, `## Log`, or `## Changelog`.

## Brief output format

```
## Brief
*Prepared <weekday>, <date>.*

**Move the needle today:**
1. <concrete action> — <one clause on why / which goal>
2. <concrete action>   (omit 2–3 on depleted days)

**Card:** [[<framework>]] — <one line on why it applies today>

**Backburner (light day only):** <invitation-framed item>   ← omit on heavy days
**Calendar:** <soft blocks>   ← omit entirely if no connector
```

## Guardrails
- Total read time for the user: under 60 seconds.
- Never a plan, never a menu. The system decided; they execute.
- Match the voice of the spine files: direct, systems-literate, warm but not fluffy.
- If the whole day genuinely looks like it should be rest, say so in one line and stop. Empty days are rest, not guilt.
