---
name: review-day
title: review-day
type: skill
status: active
created: 2026-07-18
description: Nightly ritual. Ingests the day's free-form dump, stores each idea in his own words with short scaffolding around it, routes it to the right home, logs the day, and recaps every change as wikilink cards.
when-to-use: End of day, or any time the user says "review my day" / "review-day". Runs after the user has pasted thoughts into today's "## Dump". Also handles multi-day backlogs on re-entry.
cadence: scheduled 10:00pm daily + on-demand
reads:
  - _system/Me.md
  - _system/Now.md
  - daily/<today>.md (## Dump)
  - daily/ (any unprocessed prior notes)
  - § Open Loops.md
  - projects/*/ (to route captures)
  - memory/ (to route insights)
  - _system/skills/onboard/ (optional, for the grill-question drip)
writes:
  - daily/<date>.md (## Log and ## Changelog sections)
  - memory/<domain>/ (new/updated notes)
  - projects/<name>/inbox/ or projects/<name>/log.md
  - § Open Loops.md (new open loops)
  - _system/Me.md (## Profile deltas — PROPOSAL ONLY, never applied)
tags: [skill, daily-loop, nightly-ritual]
---

# review-day

Integral control: this is where the system accumulates context and gets smarter every night. Ingest whatever the user dumped — any structure, half-sentences, links, fragments, all fine. **Zero required structure is the contract.**

## Steps

1. **Load context.** Read `_system/Me.md`, then `_system/Now.md` (the current period — used to tag the log and to sense period drift). Read the `## Dump` section of today's note (`daily/<today>.md`).

   **Find the backlog cheaply — never read all of `daily/` to find it.** One scan, then read only what it returns:
   ```bash
   for f in daily/20*.md; do
     awk '/^## Log/{inlog=1;next} inlog&&/^## /{inlog=0}
          inlog && !/^[ \t]*$/ && !/^\*.*\*$/ && !/^<!--/ {found=1}
          END{if(!found) print "UNPROCESSED: " FILENAME}' "$f"
   done
   ```
   Reading every daily note to check for an empty `## Log` costs ~1–2k tokens *per note* and grows linearly forever — fine at 6 notes, broken at 150. The scan costs ~50.

2. **Handle the empty case first.** If the dump is empty or just whitespace: append a one-line `## Log` entry ("Rest day — nothing captured. Zero guilt."), skip the changelog (or note "no changes"), and stop. Do not prompt, do not nudge. Empty days are rest.

3. **Handle multi-day backlog.** If several days are unprocessed, process each in date order. Make no comment on the gap — no "you missed 3 days." Just do the work. (For a long absence, the user should run `catchup` instead/first; this skill still won't editorialize.)

   **Read the whole span before filing anything.** Batching is lossless for content but lossy for staleness: an item written on day 1 may have been answered by day 15 — sometimes inside the same note. Filing blindly turns resolved questions into fresh open loops. Reconcile first, then file. See [[streamline-ingestion-model]].

4. **Parse the dump into discrete items.** Split on line breaks, bullets, and topic shifts. Treat each fragment as a capture even if it's a half-sentence. Infer intent generously.

5. **For each item: store his words, then scaffold around them.** ⚠️ The capture rule ([[streamline-ingestion-model]]) — the step where the whole vault lives or dies.

   An **idea, framework, concept, opinion or realization** goes into `memory/` **verbatim**, in a `>` block. You are not writing it up. You are shelving it:

   ```markdown
   ## In his words
   > <his text from the dump, verbatim>
   > — *daily/<date> dump*

   ## When this applies
   <one or two plain lines. Agent-written. Outside the quote block.>
   ```

   - Allowed inside the quote: spelling · lazy grammar · trimming with `[…]`. Nothing else — cut, never compress.
   - **The insight still gets extracted — it just sits beside his words, never on top of them.** (Dump says *"posted reel, flopped, posted at 2pm"* → quote that line, then add one line: "timing/phase issue, not content — [[magnitude-vs-phase]]".) If your reading and his sentence disagree, his sentence stays and wins.
   - **Tasks, status, requested edits, project logistics** — rewrite those freely. Clean beats faithful there and nothing is lost.
   - Not sure which you're holding? Treat it as an idea and quote it.

6. **Route each item to its home:**
   - **Knowledge / frameworks / recurring people / decisions** → `memory/<domain>/` (stream-1-events-music-world, stream-2-efficient-ai, frameworks-and-philosophy, money-and-opportunities). Create a new note or append to an existing one; link with `[[wikilinks]]`.
   - **Project-specific captures** → `projects/<name>/inbox/` for raw material, or append a dated line to `projects/<name>/log.md` for progress + next actions. (Cal Newport rule: store info where the work happens.) Create the folder/log if the project is active but the file doesn't exist yet.
   - **Wants / ideas / someday** → `§ Open Loops.md`, each with a trigger condition. Apply the passion-gate: things outside both streams get a 24-hour-hold note, not an active-set slot.
   - **Frontmatter** on every new note: title / type / status / created / tags. Link back to related notes.

7. **Append the nightly log** to today's note under `## Log`: 3–5 lines — what happened, what moved, what got filed, any live tension. This is the durable daily record. **Tag the entry with the current period** from `Now.md` (e.g. a trailing `*(vacation-2026-07)*` or a `period:` line) so the log reads back in temporal context.
   - **Period-drift sense (gentle, optional).** If today's dump — and recent days' — consistently point away from the period's priorities in `Now.md` (e.g. a "vacation, rest" period but every day is heads-down work; or a "finish the paper" period but nothing touches it), add ONE soft, curious line to the log: "Noticing the last few days lean <X> while this period is set to <Y> — worth a `/plan-period` reset, or is the period just wrong?" **Never guilt, never a scold — it's a mirror, not a rule.** Skip it unless the drift is real and repeated.

8. **Write the changelog.** Under `## Changelog`, list every file created or modified this session as `[[wikilink]]` cards, one per line, with a 3–6 word note on what changed. This is the receipt — the user should see exactly what the system did with their brain-dump.

9. **Config requests.** If the dump contains a plain-English reconfiguration request ("make the morning brief shorter", "stop suggesting backburner items", "I want two grill questions a night"), do NOT act on it now. Collect all such requests under a `## Config requests` heading in today's note so the next session can apply them to the relevant skill/config. Flag, don't silently rewrite.

10. **Optional grill question (onboarding drip).** If `_system/skills/onboard/` exists, you MAY end with ONE question from its continuous-onboarding track to deepen the system's model of the user. One question, optional to answer, never a quiz. Skip on depleted/short days.

11. **Optional profile delta.** If the day's dump reveals something durable about who the user is or how he operates (a new preference, a changed situation, a corrected fact), you MAY propose an update to `_system/Me.md`. **Propose only — never apply.** Append it under the `## Profile deltas (pending approval)` section of `Me.md` as a dated, clearly-marked suggestion the human approves later.

12. **Integrity check (silent unless broken).** This session wrote files. Run:
    ```bash
    python3 _system/check_links.py --quiet
    ```
    If it exits 0, say nothing — don't spend a line of the nightly log on it. If it
    reports problems, fix them now and note the fix in the changelog. This is the
    nightly guard against silent structural breakage (see [[_system/skills/healthcheck/SKILL|healthcheck]]).

## Guardrails
- Never auto-post content drafts. Never apply a `Me.md` delta directly. Never propose a second live money bet.
- Never run `check_links.py --update-lock` to clear a red report. Fix the breakage; only bless a structure you have verified.
- Forgiveness is structural: no guilt language, ever. Skipped things re-queue silently.
- **Never paraphrase an idea into a note.** No quote block means the source is gone, and every later session reads your wording as if it were his. Insight-extraction adds a layer beside his words; it never replaces them ([[streamline-ingestion-model]] · [[model-collapse-recursive-training]]).
- Keep the `## Log` tight — raw logs get summarized over time, never hoarded.
