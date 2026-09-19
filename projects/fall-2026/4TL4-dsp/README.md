---
title: COMPENG 4TL4 — Digital Signal Processing
type: course
status: active
created: 2026-09-17
tags: [project/fall-2026, course, stream-2]
---

# 4TL4 — Digital Signal Processing

**Prof:** Dr. R. Tharmarasa · thamas@mcmaster.ca · ITB-A211 · office hours Wed 11:00–12:15
**TAs:** office hours most weekdays 1:30–2:30 and 5:30–6:30 in ITB 157 or Teams (weekly roster in `_avenue-meta/4TL4-dsp.json`).
**Lectures:** Wed 12:30–2:20 · Fri 9:30–10:20 · **Tutorial** Fri 10:30–11:20 · in person, attendance expected
**Labs:** every other week, 2:30–5:20, from Sep 21. MATLAB + TMS320 DSP board. Lab 1 alone, Labs 2–5 in pairs.
**Text:** Oppenheim & Schafer, *Discrete-Time Signal Processing* (3rd or 2nd ed.)
**Top Hat:** used in class — join with McMaster email.

## How the grade works
| Part | Weight | The catch |
|---|---|---|
| 5 labs | 25% | Cannot move to the final. **−50% per day late.** You must finish every lab to pass. |
| Quizzes (best 7 of 11) | 10% | Moves to the final if the final is better. No make-ups. |
| Midterm | 30% | Moves to the final if the final is better. No make-ups. |
| Final | 35% → up to 75% | Must get 30% on it to pass. |
| Bonus quizzes | +2% | Free marks. |

**What that means:** the labs are the only part with no safety net. Everything else collapses
onto the final. So: never miss a lab deadline, and treat the final as the real exam from day one.

## Your study engine is already here
**14 past midterms with solutions** (2003–2024) in `materials/Past Midterms/`. Plus a suggested
textbook-problem list per topic (in the Avenue "Suggested Homework Exercises" page, copied into
`_avenue-meta/4TL4-dsp.json`).

## Schedule of topics
1–2 intro, discrete-time signals · 3 LTI systems · 4 DTFT · 5 z-transform · 6–7 DFT and its
computation · 8 filter theory · 9 FIR design · 10 IIR design · 11–12 random signals.
Labs: 1 digital signals in MATLAB · 2 resampling + convolution · 3 Fourier analysis + filtering ·
4 DFT application · 5 FIR/IIR design.

## Why you should care (Stream 2)
This is the feature-extraction half of TinyML. Every bioimpedance or IMU model starts with a filter
and an FFT. It is also how audio beat and energy detection works — capstone idea 1.

## Files
`materials/` (Avenue mirror) · text copies in `../_extracted/4TL4-dsp/` · Lab 1 due Oct 3.

Related: [[projects/fall-2026/README|fall-2026]] · [[projects/fall-2026/deadlines|deadlines]] · [[bioimpedance-tinyml-overview]]
