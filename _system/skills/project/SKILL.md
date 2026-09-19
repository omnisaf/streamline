---
name: project
title: project
type: skill
status: active
created: 2026-09-19
description: Open a new project, or re-enter one that has gone quiet. Sets up the folder, pulls in the context and tools the workspace already has, and writes the first next-action. The core move of the workspace-and-projects model.
when-to-use: "start a project for X" / "new project" / "pick up <project> again" / "what's the state of <project>". Any time real work with a real end starts.
cadence: on-demand
reads:
  - _system/Me.md
  - _system/Now.md
  - _system/Tool-Registry.md
  - § Compass.md
  - § Next.md
  - memory/INDEX.md
  - projects/<name>/
writes:
  - projects/<name>/README.md
  - projects/<name>/log.md
  - § Next.md (only if it joins the active set)
tags: [skill, projects, workspace]
---

# project

**The system's shape is workspace + projects.** The workspace is permanent and
shared: who he is, what he knows, what tools are proven. A project is temporary,
has a real end, and dies when it is done. A project *borrows* from the workspace
and *pushes back* anything reusable.

This skill runs that borrow-and-return cycle.

## What counts as a project

Three tests. All three, or it is not a project.

1. **A real deliverable**, not a topic. "Capstone proposal submitted" is a
   project. "Capstone" is not. "Money" is not.
2. **An end date or an end condition.** It must be possible to finish.
3. **It feeds Stream 1 or Stream 2** ([[§ Compass]]). If not, it waits 24 hours
   before it can be started — the passion gate.

Anything failing these goes to `§ Someday.md` as one line.

## Steps — opening a project

1. **Name the deliverable and the end date.** Ask him only if you genuinely
   cannot infer them. One question, not a form.

2. **Borrow from the workspace.** Before building anything, check what already
   exists and say what you found in one line each:
   - `memory/INDEX.md` — relevant knowledge. Past projects usually left some.
   - `_system/Tool-Registry.md` — tools already proven. Do not re-solve a solved
     tooling problem.
   - `_system/Me.md` + `_system/onboarding/` — how he works, so the plan fits him.
   - Other `projects/` — a sibling project may hold half the answer.

3. **Make the folder.**
   ```
   projects/<name>/
     README.md     what this is, the deliverable, the end date, what it borrowed
     log.md        append-only; every entry ends with a Next action: line
     inbox/        raw material, unsorted
     refs/         source files, PDFs, data
   ```

4. **Write the first next action.** Concrete, physical, one sitting. It goes at
   the top of `log.md` and it is what `prepare-day` will read tomorrow.

5. **Join the active set — or do not.** If it belongs in [[§ Next]], it displaces
   something. The cap is 3. Say which one it displaces; never quietly make it 4.

## Steps — re-entering a quiet project

1. Read `README.md` then the **last three entries** of `log.md`. Nothing else.
2. Say where it stands in **two lines**.
3. Give **one** next action.
4. **Ask nothing about the gap.** Not why, not how long. Forgiveness is
   structural. → [[premature-write-off]]

## When a project is big and fuzzy

If the end state genuinely cannot be decided yet — capstone-shaped work — use
**Wayfinder** rather than guessing at a plan. It maps what can be decided now
and leaves the rest explicitly as fog, instead of burying it in defaults. See
[[_system/Tool-Registry|Tool-Registry]].

## Closing a project

1. **Push back to the workspace** — run `/wrap` with the whole project in view:
   knowledge to `memory/`, proven tools to `Tool-Registry`, the reason behind
   each real decision.
2. Set `status: done` in `README.md` with the date.
3. Move it to `projects/_parked/` if it might wake up, `_archive/` if it will not.
4. Remove it from `§ Next.md`.

**The push-back step is the whole point.** `groundworks-sept5` lived ten days and
left behind a playbook and two tool recipes. That is the engine — a project that
dies without pushing anything back was just work.

## Guardrails

- Never scaffold more than the four items above. Empty folders are noise.
- Never open a project without a next action in `log.md`.
- Never carry more than 3 in the active set.
- A project with no end date is not a project. Push back on it once, plainly.

Related: [[§ Next]] · [[§ Compass]] · [[_system/Tool-Registry|Tool-Registry]] · [[store-info-where-work-happens]]
