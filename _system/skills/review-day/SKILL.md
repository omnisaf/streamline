---
name: review-day
title: review-day
type: skill
status: active
created: 2026-07-18
updated: 2026-09-19
description: Nightly close. Answers one question — did the done-line get hit — then files whatever the day produced and stops. Optional by design; a skipped night costs nothing.
when-to-use: End of day, when there is something to close. "review my day" / "close the day". Never required, never nagged about.
cadence: nightly if wanted + on-demand. Skipping is free.
reads:
  - _system/Me.md
  - _system/Now.md
  - § Next.md
  - _system/session-log.jsonl
  - daily/<today>.md
writes:
  - daily/<today>.md (## Log, ## Ingested lanes)
  - _system/Me.md (## Profile deltas block only)
  - § Next.md
tags: [skill, daily-loop, night-ritual]
---

# review-day

Rewritten 2026-09-19. The old version wrote a wall of changelog and demanded a
filled `## Dump`. It ran six times in nine weeks because it asked him to
re-type, at 11 pm, things he had already said to Claude during the day.

**This version assumes the dump is empty and works anyway.**

## The one question

**Did the done-line get hit?** That is the whole measure. Not notes captured,
not skills run, not vault size. One binary.

If yes: say so in one line and close. That is the point — closure is what
protects tomorrow morning.
If no: say nothing about it. Move on. Guilt is what steals the next day.

## Steps

1. **Read** `daily/<today>.md` — the `## Brief` (what was asked) and `## Dump`
   (whatever he pasted, if anything). Then `_system/session-log.jsonl` for any
   unprocessed sessions today.

2. **Close the day.** Write 2–4 lines under `## Log`: what moved, what got
   decided. Plain sentences. If the day was rest, log it as rest — that is a
   complete and correct entry, not a failure.

3. **File what is durable.** Run the `/wrap` logic over the dump and any queued
   sessions: knowledge to `memory/`, project state to `projects/*/log.md`,
   proven tools to `Tool-Registry`, receipts to `## Ingested (agent)`.
   **His ideas go in verbatim, in a `>` quote block.** Never paraphrase him.

4. **Propose a profile delta — only if one is real.** Something durable he
   revealed about how he works goes as a dated line under
   `## Profile deltas (pending approval)` in `_system/Me.md`. He approves;
   nothing self-modifies. Most nights there is no delta and that is normal.

5. **Touch `§ Next.md`** only if a loop actually opened or closed. Keep the caps:
   3 active, 10 loops. An eleventh loop pushes the weakest to `§ Someday.md`.

6. **Set tomorrow's one thing.** One line at the end of `## Log`:
   *"Tomorrow's block: <course or project>."* Decided tonight, so there is
   nothing to figure out at 8 am. This is the highest-value line in the skill.

## Output to him

Four lines maximum.

```
<done-line hit? one line, or skip this line entirely if not>
Filed: <the one thing worth naming, as a wikilink>
Tomorrow's block: <the one thing>
<profile delta needs your yes — only if there is one>
```

## Guardrails

- **Never mention a gap, a streak, or a miss.** Not once, not gently, not as
  encouragement. Forgiveness is structural.
- **Never ask him to fill the dump.** If it is empty, work from the sessions.
- **Never write in `## Dump`.** That lane is his.
- **Never edit `Me.md` outside the deltas block.**
- No changelog wall. One named thing, not a manifest.
- If nothing happened, "Rest day. Tomorrow's block: X." is the complete output.

Related: [[_system/skills/wrap/SKILL|wrap]] · [[_system/skills/prepare-day/SKILL|prepare-day]] · [[§ Next]]
