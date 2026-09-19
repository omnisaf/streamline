---
title: Fall 2026 — the approach (how school actually gets done)
type: project-note
status: living
created: 2026-09-17
tags: [project/fall-2026, adhd, study-system, approach]
source: term grill 2026-09-17 — answers filed in _system/onboarding/
---

# The approach

Built from what he said on 2026-09-17, not from generic study advice. Every rule below traces to
one of his answers. Source answers: [[_system/onboarding/adhd-profile|adhd-profile]] ·
[[_system/onboarding/learning-preferences|learning-preferences]] ·
[[_system/onboarding/work-style|work-style]] · [[_system/onboarding/ambitions|ambitions]].

## The loop we are actually fighting
He named it himself:

> distraction, confusion, feeling lost without direction or system or feeling behind or paralyzed,
> guilty from not doing enough earlier in the day

That is a loop, in his own language: **no direction → paralysis → guilt → late night → no morning
block → less done → more guilt.** It feeds itself. Note what is *not* in it: laziness, or not
knowing the deadlines. The loop starts at *no direction* and it is fed by *no finish line*.

So the system has exactly two jobs:
1. **Remove the "what do I do now" gap.** One action, decided before he needs it.
2. **Give the day a finish line he can actually reach.** Reaching it means he is allowed to stop.

Everything else here serves those two.

## The eight rules

**1. One ping, not a file.** The daily surface is a single push message with today's one action.
His words: *"a single message with today's one action. Nothing to open, nothing to run."* Anything
that needs him to open Obsidian and type a command has already failed — that is how the old morning
brief died, and he said so.

**2. Every day has a done-line.** Small, pre-decided, hittable on a bad day. Default done-line:
**the 8:00 deep block happened, and today's calendar blocks happened.** Nothing else is owed.
Hitting it is permission to close the laptop with no guilt — which is what protects the morning.

**3. His study method is the method.** Do not replace it:
> lock in hard on fundamentals of what's actually tested, write out from first principles, than practice exam questions.

Three steps: **find what is tested → rebuild it from first principles on paper → then practice
questions.** Step 1 is the part the system does *for* him (see the per-course "testable core" below).
Step 2 is paper. Step 3 is past papers and problem sets.

**4. Only active counts.** He ruled re-reading slides, watching lectures, pretty notes and
planning-to-study all fake. The one exception, in his words:
> watching lectures while following along with slides on ipad, annotating, visualizing concepts, adding notes, and solving problems alongside lectures is def studying.

Two consequences: **slide PDFs go on the iPad before the lecture**, and **"review my notes" is never
a valid block.** A block is either first-principles writing or problems.

**5. Big deadlines get a start date.** Knowing a date does not produce early work —
*"even if it feels real to me in advance sometimes i still procrastinate it."* So the Sunday plan
places the **start**, in a real time slot, not just the due date.

**6. Behind-week rule: one action, queue hidden.** When he's behind, no triage table, no list, no
mark-cost math. One physical next action, everything else out of sight, until he is moving again.

**7. Sunday, 15 minutes, is the anchor.** He named weekly planning himself as the thing that
matters. Sunday 7:00 pm: read [[projects/fall-2026/deadlines|deadlines]], place next week's starts.

**8. Three work zones, in order of strength.**
| Zone | When | Use it for |
|---|---|---|
| **Deep block** | 8:00–9:20, weekdays | The hardest thing. One course only, chosen the night before. |
| **Campus gaps** | between classes, and Fri 2:30–5:20 | Group work, tutorials' problems, lab prep. |
| **Home block** | 6:30–8:30 pm Tue/Wed/Thu | Second pass, assignments. **Gated on making the desk comfortable — that is a one-time physical job, not willpower.** |

Monday nights belong to 4A03. Friday and Saturday nights belong to the scene.

## The term setpoint
He put the target *between* "strong in the Stream-2 courses" and "pass cleanly, life first":
DSP, ML, Smart Systems and capstone should **land well**. 4A03 gets the minimum that earns a
decent mark. Marks are not the point of the year; not being dragged down by school is.

**Why this is not a compromise:** three of five courses *are* Stream 2.
DSP is the feature-extraction half of TinyML. ML is the model half. Smart Systems is PID and Kalman —
his control-theory frame, graded. Capstone is where all three get built into one thing.
School this term is not competing with the streams. It is the streams, with deadlines attached.

## Per-course: the testable core and the weekly dose
| Course | What is actually tested | Minimum weekly dose | The exam engine |
|---|---|---|---|
| **4TL4 DSP** | The final is 35–75% of the course. Labs cannot be recovered. | Friday tutorial + that topic's suggested textbook problems. Lab report the week it is due. | **14 past midterms with solutions**, 2003–2024, in `4TL4-dsp/materials/Past Midterms/`. Do one cold, un-timed, in week 1 of midterm prep. |
| **4SL4 ML** | Final 45% and you must pass it. Two midterms are the early warning. | Lecture active on iPad + Thursday tutorial. Lab every other Monday. | `4SL4-ml/materials/Practice Problems/` — has solutions. Start Midterm-1 prep **Oct 1**. |
| **4SS3 Smart Systems** | **No final.** 40% is one group build; 25% is four assignments. | Keep the project moving — the Friday and Monday class blocks are project sessions. | Nise ch. 2–3 + solutions are in `materials/Resources/`. Assignment questions follow lecture code directly. |
| **4A03 Ethics** | Final 56%, with a crib sheet, and the questions are the quizzes. | **One quiz per week, and every answer goes onto the crib sheet.** 40 min, Monday night after the lecture. | The crib sheet *is* the studying. Do it with AI help — his call, and it is the right call here. |
| **4OI6A Capstone** | Individual marks. Proposal 20%, progress 20%, attendance 5%. | The Friday 2:30 block as the group's standing meeting. **Never miss an instructor meeting: −3% each.** | Report template is in `4OI6A-design/materials/Report Templates/`. |

## The three crunch windows
1. **Sep 20 → Oct 8.** Safety quizzes, Lab 1, **proposal Sep 27**, presentation, 4SS3 A1, two lab reports Oct 3, 4SL4 Midterm 1 Oct 8. The hardest stretch of the term. Reading week is right after.
2. **Oct 20.** 4SS3 Midterm 1, and the 4TL4 midterm lands somewhere mid-Oct to early Nov.
3. **Nov 9 → Dec 10.** 4SL4 Midterm 2, A3+A4 on one day, 4SS3 Midterm 2, demo day, then two big reports on Dec 10. **Start A3/A4 on Nov 9** and have the project software working by the Nov 9 class check.

## What is deliberately not built yet
- **The morning ping needs a scheduled task.** Needs his machine awake at that hour. Not built — see [[§ Open Loops]].
- **Rest-of-life structure** — his words: *"that will be done after this but in harmony with this system too."* Next session, not this one.
- **A dashboard.** He cannot say what it would show yet, so building it now would repeat the v1 mistake ([[premature-write-off]]).
- **Outlook sync.** The McMaster export tool is glitched. Stopgap: `fall-2026-school.ics`, imported by hand.

Related: [[projects/fall-2026/README|fall-2026]] · [[projects/fall-2026/deadlines|deadlines]] · [[Now]] · [[system-as-counterweight]]
