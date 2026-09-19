---
title: Onboarding — README (for any model)
type: onboarding-readme
status: active
created: 2026-07-18
tags: [streamline/system, onboarding, readme]
---

# Onboarding — how this works (any model, any session)

The onboarding is the **mission grill**: a checkpointed, resumable interview that
teaches the system who Sathvik is — his ambitions, his ADHD specifics, and his
learning / work / communication preferences — so it can act as a real external
executive function. Its output is the **[[CONTROL MISSION]]**: the *setpoint* his
weekly review regulates toward. He thinks in control theory (setpoint, error,
feedback) — the whole system speaks that language back to him.

Run it with the **[[SKILL|/onboard]]** skill (`_system/skills/onboard/SKILL.md`).
That file is the precise contract; this README is the map.

## The pieces

| File | Role |
|---|---|
| `_system/skills/onboard/SKILL.md` | The interviewer contract — how to grill, checkpoint, distill, synthesize. |
| [[_STATE]] (`_STATE.md`) | The checkpoint. Where the grill left off. Read first, always. |
| [[ambitions]] · [[adhd-profile]] · [[learning-preferences]] · [[work-style]] · [[communication-preferences]] | The five tracks — each holds a question bank + appended answers + (on completion) a `## Distilled` block. |
| [[CONTROL MISSION]] | Synthesized only when all five tracks are `done`. The setpoint document. |

## The resumability guarantee

Onboarding must never collapse mid-stream — that's the ADHD-durability
requirement. The mechanism:

1. `/onboard` **reads `_STATE.md` first** and resumes at the saved question index.
2. Questions are asked **one at a time**; the skill waits for each answer.
3. **After every answer**, before the next question: the Q + distilled answer is
   appended to the track file AND `_STATE.md` is updated (track, index, timestamp).
4. So if Sathvik answers one question and disappears for a week, the next session
   opens exactly where he stopped. The last *answered* question is always on disk.
   Nothing is ever held in memory to batch-write.

A session is any length — 1 question or 20. Both are complete. The skill always
ends by writing state and one line on what's next.

## The continuous-drip contract (for /review-day)

Onboarding is **continuous, not a one-time phase** (Master Plan, Part 1 item 3).
After the initial push, the system keeps learning:

- On a night when there's spare attention, **`/review-day` may pull ONE unanswered
  question** from the next incomplete track and ask it as the single optional
  end-of-review question. One question, never more.
- To do this: read `_STATE.md`, find the first track that isn't `done`, take its
  next-index question from the bank, ask it, then **checkpoint exactly as
  `/onboard` would** (append the answer, bump the index, update `_STATE.md`).
- If he skips it, nothing changes — it re-queues silently (built-in forgiveness).
- This is how the system's model of him **compounds weekly, forever**, without
  ever forcing a heavy onboarding sit-down.

## How profile deltas flow into Me.md

The onboarding never edits `_system/Me.md` directly — Me.md changes **only via
human-approved profile deltas** (vault write convention).

1. When a track completes, `/onboard` writes its `## Distilled` block (5–10
   load-bearing facts).
2. It then **proposes** those as deltas into Me.md's **"Profile deltas (pending
   approval)"** section — as unchecked `- [ ]` items tagged with their source
   track. If that section doesn't exist yet, the deltas are parked at the bottom
   of the track's Distilled block and flagged for the user.
3. **Sathvik approves** each delta; only then does it become live Me.md content.
   Nothing self-modifies silently. The hand-off is logged in `_STATE.md`'s
   profile-delta log so nothing is proposed twice.

## Where the output goes

When all tracks are `done`, `/onboard` synthesizes [[CONTROL MISSION]] — per
ambition: a target state (setpoint), current state (measured output), error
signal, minimum sustaining input, kill-criteria, and what `/weekly-review` should
regulate. That document is what the weekly ecosystem-balance review measures error
against. Onboarding is then marked `complete`, but the continuous drip keeps
refining the tracks indefinitely.
