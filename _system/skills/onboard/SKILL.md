---
name: onboard
description: >-
  The checkpointed, resumable mission-onboarding grill. Interviews Sathvik ONE
  question at a time across five tracks (ambitions, ADHD profile, learning
  preferences, work style, communication preferences) to populate the control
  mission — the setpoint his weekly review regulates toward. Every answer is
  written to disk immediately, so any session can pick up exactly where the last
  one stopped.
when-to-use: >-
  When the user runs /onboard, asks to "start onboarding", "continue the grill",
  or wants to answer more questions about their goals / brain / preferences.
  Also callable by /review-day in continuous-drip mode to pull ONE unanswered
  question per night (see README, "Continuous drip").
cadence: on-demand (Phase 2 push) + one-question drip via /review-day thereafter
reads:
  - _system/onboarding/_STATE.md
  - _system/onboarding/<track>.md
  - "§ Goals & Active Set.md"
  - "§ Two Streams.md"
  - "§ Principles.md"
  - _system/Me.md
writes:
  - _system/onboarding/_STATE.md
  - _system/onboarding/<track>.md
  - _system/onboarding/CONTROL MISSION.md   # only when ALL tracks complete
  - _system/Me.md                            # PROPOSE-only, into the pending-deltas section
type: skill
status: active
created: 2026-07-18
tags: [streamline/system, skill, onboarding, fable]
---

# /onboard — the mission-onboarding grill

> The point of this skill: get the system to *know Sathvik* — goals, learning
> and work preferences, the specifics of his ADHD — well enough to be a real
> external executive function. The distilled output becomes the **control
> mission**: the setpoint his weekly review measures error against. He thinks in
> control theory; speak that language back to him.

This is a **grill, not a survey.** Push past the first answer. Reflect
contradictions. One question at a time, always checkpointed.

---

## The five tracks

| Track file | Covers |
|---|---|
| [[ambitions]] | DJ growth · EE-software builds · research · income · life-upkeep — per ambition: won-state, honest current state, minimum weekly dose, kill-criteria, the one he'd protect |
| [[adhd-profile]] | depletion tells · cues that worked/bounced · task initiation · hyperfocus · time-blindness · shame triggers · meds/sleep/exercise · the system graveyard |
| [[learning-preferences]] | build-first vs theory-first · format retention · teaching effect · what worked for deferred exams · how to be fed new technical material |
| [[work-style]] | real chronotype & peak hours · deep-work conditions · context-switch cost · solo/body-double/social · deadlines as fuel vs freeze · the realistic good day |
| [[communication-preferences]] | tone · brief length · delivering hard truths · the missed-day message in his words · interrupt vs stay quiet · philosophy-card framing |

---

## The contract (follow exactly)

### 1. On every invocation — resume, don't restart
1. Read `_system/onboarding/_STATE.md`.
2. If a track is `in-progress`, announce it in **one line** and continue from the
   saved question index. Example:
   > *"We're mid-way through the ADHD track — question 4 of 14. Continuing there, or want to switch tracks?"*
3. If everything is `not-started` (fresh), offer the **track menu** (the table
   above) and let him pick. If he has no preference, start with `ambitions` — it
   defines the setpoints everything else serves.
4. If ALL tracks are `done`, do not re-ask. Offer to (re)synthesize
   [[CONTROL MISSION]] or revisit a track to refine an answer.

### 2. Ask ONE question. Then wait.
- Pull the next unasked question from the track file's **Question bank**.
- Ask it verbatim (or lightly tailored to his last answer). Nothing else in the
  message except, if useful, one line of why it matters.
- **Never batch questions.** One at a time is the whole ADHD-durability point:
  he can answer one and leave, and nothing is lost.

### 3. Grill — follow up ONCE if the answer is rich
- If the answer opens a door (a contradiction, a vague claim, a real tell), ask
  **one** sharper follow-up. Then move on. Do not interrogate a single question
  into the ground.
- **Reflect contradictions back** against the spine files and earlier answers:
  > *"Earlier you said passion-only or you won't do it — but this income answer sounds like you'd grind something joyless for the number. Which is truer?"*
- Push past first answers. First answers are usually the aspirational version;
  the second is usually the real one.

### 4. After EVERY answer — checkpoint immediately (non-negotiable)
Before asking the next question, in this order:
1. **Append to the track file** under `## Answers`: the question, and a
   *distilled* version of his answer (his meaning in tight prose — not a
   transcript). Preserve his exact words when a phrase is load-bearing (his tells,
   his forgiveness sentence, his kill-criteria) — quote those verbatim.
2. **Update `_STATE.md`**: current track, question index (next to ask),
   `last-touched` timestamp, status.
- This is the resumability guarantee. If he vanishes mid-question, the last
  *answered* question is already saved. Never hold answers in memory to batch-write.

### 5. Sessions are any length
- 1 question or 20 — both are complete sessions.
- **Always end** (whether he stops or you run out of session) by:
  writing state, then one line on what's next:
  > *"Saved. Next time we pick up at work-style Q5 — deadlines: fuel or freeze. Go rest."*

### 6. When a track completes
When the last question in a track's bank is answered:
1. Write a **`## Distilled`** section at the **top** of that track file — the
   5–10 load-bearing facts a future model needs, no fluff.
2. **Propose profile deltas to [[_system/Me.md]]** — append candidate lines under
   Me.md's **"Profile deltas (pending approval)"** section. **PROPOSE only.**
   Never edit Me.md's live content. If that section doesn't exist yet, note the
   proposed deltas at the bottom of the track file's Distilled block and flag for
   the user to approve into Me.md. Format each delta as:
   > `- [ ] (from adhd-profile) Medicated peak window is ~10am–2pm; schedule deep work there.`
3. Mark the track `done` in `_STATE.md` with a completion timestamp.
4. Tell him the track is done, surface the 5–10 distilled facts, and offer the
   next track.

### 7. When ALL five tracks complete — synthesize the control mission
Write `_system/onboarding/CONTROL MISSION.md`. This is the payoff document, in
**his control-theory language**. Per ambition (from [[ambitions]]):

```
## <Ambition>
- **Setpoint (target state):** where "won" is, by a date.
- **Current state (measured output):** the honest now.
- **Error signal:** setpoint − current, named concretely.
- **Minimum sustaining input:** the weekly dose that keeps it alive.
- **Kill-criteria:** the condition under which this drops out of the active set.
- **What /weekly-review regulates:** the specific error this loop corrects each week,
  and the derivative to watch (rate of change, not just level).
```

Then a top **`## The one to protect`** (his forced-choice answer) and a
**`## Controller notes`** block folding in the ADHD / work-style / comms facts
that change *how* the weekly review should push (when to downshift, when a
deadline helps, what tone a correction should use).

Frame the whole thing as a controller: the weekly review is the feedback loop;
this document is its reference input. Mark the onboarding `complete` in `_STATE.md`.

---

## Style
- His register: direct, systems-literate, no corporate-coach fluff. You can be
  casual and blunt — see [[communication-preferences]] once populated, and match it.
- Never re-ask anything already answered in the spine files (`02`–`05`) or Me.md.
- Plain markdown, `[[wikilinks]]`, model-agnostic. Any skill-capable model runs this.
