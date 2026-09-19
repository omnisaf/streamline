---
title: Capstone idea bank
type: project-note
status: living
created: 2026-09-11
tags: [project/capstone, ideas, shortlist]
---

# Capstone idea bank

Ranked. Every idea is checked against two things: **what past teams already did**
([[projects/capstone/refs/past-projects-teardown|teardown]]) and **what Sathvik can already do that
almost nobody else in the room can** ([[experience-ledger]]).

His unfair advantages, in short:
Zigbee mesh + ESP32 firmware on a shipped product ([[mcrae-circadian-lighting-project]]) ·
TinyML on microcontrollers with a real research supervisor ([[bioimpedance-tinyml-overview]]) ·
control theory as a design language ([[control-systems-model-of-life]]) ·
a real venue, a real crew and real events to test in (MACD / DIALD / Cotton Factory) ·
photobiology — how light changes human biology.

---

## Tier 1 — his own ideas, and the lane is empty

### 1. Closed-loop AI stage lighting
**One line:** lights that run themselves during a set, and correct themselves when the room does not
match the plan.

His idea, already written down: [[ai-lighting-control-system]].

**The engineering, stated properly.** This is a control system, not a light show. You set a target
energy curve for the set. Sensors measure what the room is actually doing. The difference between
the two is the error signal. The controller drives DMX fixtures to close the gap. AI generates the
baseline pattern; the feedback loop handles the nuance. *DMX = the standard wire protocol stage
lights speak, sent over RS-485.*

**Why nobody has done it here:** zero live-event projects in three years. Not one.

**Why him:** he DJs, he runs events, he knows control theory, and he has a venue to test in.
Nobody else in the class has all four.

**Splits into 5 technical modules** *(renamed 2026-09-17 to fit the 4OI6 rule: no "hardware",
"GUI" or "software" modules)*: real-time audio feature extraction (beat, energy, spectrum) ·
crowd motion / energy detection · closed-loop lighting control (the controller + error metric) ·
AI pattern generation (the baseline) · DMX latency optimization (audio-to-light delay budget).

**Demo:** four fixtures on a table, a dark corner, one track. It reacts. Hard to beat at a showcase.

**Risk, and the fix:** a professor may call it art, not engineering. Fix it in the first sentence —
show the block diagram, name the plant, the sensor, the error and the controller, and report
settling time and steady-state error like any other control project.

---

### 2. ADHD stim awareness wearable
**One line:** a small wearable that notices unconscious stim behaviour — face touching, lip picking —
and buzzes, so the count trends down over time.

His idea, already written down: [[bfrb-adhd-stim-detection]].

**Why the lane is empty:** three years, no ADHD project. No behavioural-health project at all.
Existing ADHD wearables track focus, not the behaviour itself.

**Why him:** he has ADHD, so he is the user. He already has the sensing plan, the feature list and
the model sizes. He has a supervisor in this exact area.

**Splits into 5 technical modules** *(renamed 2026-09-17 to fit the 4OI6 rule)*: hand-to-face
motion detection · jaw micro-movement detection · on-device classification (TinyML) · power
management for all-day wear · behaviour trend analysis (is the count going down?).

**Demo:** touch your face, the band buzzes. Instantly legible.

**⚠️ The one real decision:** this overlaps his research paper with Prof. Elamien. Do not let that
kill it — split it. **Paper = the algorithm and the novelty. Capstone = the product** — enclosure,
battery life, app, onboarding, the long-term trend view. Agree that split with Elamien *before*
the group commits, and check the course rules on outside supervision.

---

### 3. Venue room-brain — retrofit mesh for old buildings
**One line:** a stick-on sensor mesh that gives an old warehouse live occupancy, capacity, heat and
door state, with no rewiring.

His idea, already written down: [[diy-automation-strmline]].

**Why it works:** "retrofit the old thing" is the framing that scored best in past years
(BlindZone Guardian). He has literally built this mesh before at McRae — coordinator, routers,
sleepy end devices, pressure pads, temperature, door sensors.

**Why the lane is empty:** nobody has used Zigbee mesh in three years, and nobody has aimed a
building system at *crowd safety* instead of home convenience.

**Splits into 5 technical modules** *(renamed 2026-09-17 to fit the 4OI6 rule)*: people counting ·
position / occupancy detection per zone · power management for battery sensor nodes ·
real-time capacity monitoring and alerting · mesh latency optimization. Older job list, kept for reference:
mesh firmware and commissioning · occupancy and people-counting sensors ·
the gateway and data layer · the live floor-plan dashboard · capacity alerting and safety logic.

**Risk:** it can sound like another smart-home project, and there are four of those already.
The venue and crowd-safety angle is what keeps it distinct. Lead with fire-code capacity, not comfort.

---

## Tier 2 — strong, needs sharpening before you pitch it

### 4. Joules per inference — a bench instrument for AI energy
**One line:** measure the real energy one AI prediction costs on a microcontroller, a laptop and a
GPU, then route the work to whichever is cheapest right now.

This is his stated thesis — *offset the environmental cost of AI using AI* — in hardware form.
The lane is empty: past energy projects all harvest energy, none measure compute.

**Risk:** the demo is a graph, not an object. Scope grows fast. Only pitch this if the group is
genuinely into measurement and instrumentation.

### 5. Pre-fall belt — catch the stumble, not the fall
**One line:** a waist sensor that spots the loss of balance in the second *before* a fall.

From his own scored bank ([[tinyml-project-ideas]], 3/5 feasible). Ties to his elder-care work.
Past teams detect events after they happen; predicting the moment before is an open lane.

**Risk:** collecting and labelling falls safely is the whole project. He already flagged this.

### 6. Bruxism band — teeth grinding without a microphone
**One line:** detect night grinding from jaw motion, so no microphone ever listens in a bedroom.

Also from his bank. The privacy angle is the selling point.

**Risk:** clenching makes no motion, so part of the problem is unsolvable with motion alone.
Also possibly too small a scope for five people.

---

## Tier 3 — crowded. Only with a real twist.

- **DJ / crate tooling** ([[projects/dj-automation/README|dj-automation]]) — 23-24 had `instrument.le`
  (FPGA instrument separation). Music tooling is not unprecedented, but *library and crate automation*
  has not been done. Medium novelty. Also: it is already a money project, so capstone may be the
  wrong home for it.
- **Study / lecture summarizer agent** — done twice already (StudyAI, MyInterview). Low novelty on
  its own. Useful as the software leg of something else, not as the headline.
- **Anything with a drone, a pill, plants, parking, or a chess board.** Five, four, three, two and
  three teams have been there. Skip.

---

## Questions for the group meeting

1. Does the group want **hardware you can point at**, or a software product? Ideas 1–3 are hardware.
2. Who already owns a skill nobody else has? Build around that, the way idea 1 builds around his.
3. Is there a **real customer or user** any of you can reach this month? Idea 1 has one. Idea 3 has one.
4. What can be demonstrated on a table in 60 seconds?

Related: [[projects/capstone/README|capstone]] · [[projects/capstone/refs/past-projects-teardown|teardown]] · [[OPPORTUNITY POOL]] · [[the-passion-gate]]
