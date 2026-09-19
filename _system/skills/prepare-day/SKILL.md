---
name: prepare-day
title: prepare-day
type: skill
status: active
created: 2026-07-18
updated: 2026-09-19
description: The daily ping. One action for today plus the done-line. Short enough to read on a phone half-awake. This is the content the morning push message sends.
when-to-use: Every morning, or when the user says "prepare my day" / "what should I do today". Also the payload the scheduled morning ping runs.
cadence: scheduled ~07:30 daily (once the always-on PC is up) + on-demand
reads:
  - _system/Me.md
  - _system/Now.md
  - § Next.md
  - projects/fall-2026/deadlines.md
  - projects/*/log.md
  - memory/frameworks-and-philosophy/
writes:
  - daily/<today>.md (## Brief section only)
tags: [skill, daily-loop, morning-ritual]
---

# prepare-day

**Output is ONE action and ONE done-line.** He reads it on a phone, half-awake,
and starts. Anything longer has already failed — that is how v1 died.

Rewritten 2026-09-19. The old version produced a menu. This one produces a
decision.

## The loop this fights

> no direction → paralysis → guilt → late night → no morning block → less done → more guilt

Two jobs, and only two:
1. **Remove the "what do I do now" gap.** One action, already decided.
2. **Give the day a finish line.** Reaching it is permission to stop.

## Steps

1. **Read, in this order:** `_system/Now.md` (the period setpoint), `§ Next.md`
   (active set + live loops), then `projects/fall-2026/deadlines.md` for what is
   actually near.

2. **Pick exactly one action** for the 8:00–9:20 deep block. Rules:
   - It must be **physical and concrete.** "Do problems 3–7 from the DSP tutorial"
     — not "work on DSP."
   - It serves the **nearest real deadline**, or the active-set item most behind.
   - **Passive study is never valid.** No "review notes," no "re-read slides,"
     no "watch the lecture." A block is first-principles writing on paper, or
     problems. The one exception is annotating slides on the iPad *during* a
     lecture.
   - Big deadline with no start yet? The action is the **start**, broken to one
     sitting. Knowing a date does not produce early work.

3. **State the done-line.** Default: *the 8:00 deep block happened, and today's
   calendar blocks happened.* Adjust only if `Now.md` says otherwise. This is
   the sentence that protects tomorrow morning, so never omit it.

4. **Add one card** from `memory/frameworks-and-philosophy/` — a wikilink and
   one line on why it fits today. If the card has an `## In his words` block,
   quote his sentence rather than describing it. Roughly one in five should be
   random rather than matched; cross-domain surprise is a feature.

5. **Behind-week check.** If he is clearly behind, **show one action and hide
   everything else.** No queue, no triage, no mark-cost table. That is his rule,
   in his words, and it overrides everything above.

6. **Write it** into `daily/<today>.md` under `## Brief`, creating the note from
   `daily/_TEMPLATE.md` if needed. Touch nothing but `## Brief`.

7. **Period check.** If today is past the period end date in `Now.md`, add one
   line: *"Period ended <date> — run `/plan-period`."* Do not block the brief on it.

## Output format

Exactly this. No preamble, no sign-off.

```
## Brief
*<Weekday>, <date>.*

**Today:** <one concrete physical action>

**Done when:** <the done-line>

**Card:** [[<framework>]] — <one line on why, today>
```

## Guardrails

- **One action.** If you are tempted to add a second, the first was not specific
  enough. Fix the first instead.
- **Under 40 words** in the whole brief, card included.
- Never a menu, never a plan, never options. He is not choosing; he is starting.
- **Skipped items re-queue in silence.** Never mention a gap, a streak, or a
  miss. Not once, not gently.
- If the day should genuinely be rest, say that in one line and stop.

Related: [[projects/fall-2026/approach|approach]] · [[§ Next]] · [[_system/Now|Now]]
