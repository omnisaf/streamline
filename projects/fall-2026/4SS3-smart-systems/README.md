---
title: MECHENG 4SS3 — Smart Systems
type: course
status: active
created: 2026-09-17
tags: [project/fall-2026, course, stream-2, control]
---

# 4SS3 — Smart Systems

**Prof:** Yuandi (Eddy) Wu · wuy187@mcmaster.ca · office hours 1 h after each lecture, JHE A104A or Teams
**TAs:** Alex McCafferty-Leroux (mccaffea@) · Kalle Stewart (stewak35@)
**Classes (schedule R03, updated Sep 10):** Mon 12:30 ABB 162 · Tue 1:30 ETB 227 · Thu 12:30 online.
The outline says Monday is virtual — the newer schedule wins. Thursday room was unconfirmed.
**Tools:** MATLAB or Python, plus Arduino C++ for the project.

## How the grade works
| Part | Weight | The catch |
|---|---|---|
| 4 assignments | 25% (6.25% each) | Individual. Oct 1 · Oct 29 · **Nov 19 (two at once)**. Handwritten photos are fine. |
| Résumé workshop + assignment | 5% | Dec 1 workshop, due Dec 10. |
| 2 midterms | 30% | Oct 20 · Nov 24 |
| Group project | 40% | Ball-and-beam: PID + Kalman filter on Arduino. Demo Dec 8, report Dec 10. **You are in Group 4 (5 people).** Return the kit. |

**What that means:** **no final exam.** This course is won by steady work across the term, and
40% rides on one group build. Nov 19 → Nov 24 → Dec 8 → Dec 10 is the crunch stretch.

## Midterm 1 — Mon Oct 20 (format, from the slide he shared 2026-10-17)
- 1 hour. Class average is usually 80–85%.
- **Q1:** short answers, 3–4 min each. Should be straightforward.
- **Q2 (like A1):** system modelling (gear systems), frequency domain, state-space conversion, discretization.
- **Q3:** PID short answers. "Hole placements" on the slide (likely *pole* placement). First part of L11: how to discretize a PID (numerical estimation).
- Prep: `math-review/math-review-4SL4-4SS3.pdf` covers state space, Laplace, Euler. Not yet covered: gears, frequency domain, PID, pole placement. L10 and L11 are not in the vault yet.

## Schedule of topics
Modelling (Lagrangian, state space) → model programming → control theory → PID tuning →
signal conditioning → estimation, Bayesian filters → **Kalman filter** → ML as function
approximators, residual modelling → reinforcement learning. Project sessions woven in.

## Why you should care (Stream 2)
This is your control-systems-onto-life frame, as a graded course. PID is literally
error / integral / derivative. The Kalman filter is "blend a noisy measurement with a model you
trust." The ball-and-beam is the closest thing this term to capstone idea 1.

## Files
`materials/` (outline, schedule, 5 lectures, A1, project overview, Nise ch. 2–3 + solutions, Matrix Cookbook).

Related: [[projects/fall-2026/README|fall-2026]] · [[projects/fall-2026/deadlines|deadlines]] · [[control-systems-model-of-life]]
