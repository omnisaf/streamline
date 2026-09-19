---
title: bioimpedance
type: project
status: active — on pause, ready to re-engage
source: academia/elamien research/ (archived) + memory/stream-2-efficient-ai/research/
created: 2026-07-18
tags: [project/bioimpedance, research, tinyml, elamien]
---

# bioimpedance / TinyML (with Prof. Elamien)

Bioimpedance sensing + TinyML for detecting BFRBs (ADHD stims: lip biting/picking, face touching) → target a publishable IEEE paper. **Highest-weight active goal** (target early August; live stakes). Durable knowledge lives in [[bioimpedance-tinyml-overview]] and its siblings; this is the live-state cockpit.

## Where I left off (last real activity ~May 2026)
- Sent Prof. Elamien a written **research proposal** (`refs/` → `[MY PROPOSAL]`, archived in `_archive/academia/elamien research/papers/`).
- **His feedback (Mar 23–24 2025):** proposal reads as a *feasibility study* — for a top IEEE Transactions paper, **sharpen the contribution.** He attached **3 papers** and suggested 3 angles:
  - **A** — systematic comparison: bioimpedance vs IMU/EMG for BFRB detection
  - **B** — quantitative: which model architectures survive quantization to MCU constraints at clinical-grade accuracy *(← most achievable with limited time)*
  - **C** — end-to-end wearable system demonstration
- Last contact with prof: **March 24, 2025.** On pause since.

## Next actions (when re-engaging)
- [ ] Read the 3 prof papers — iFace, iEat, BFRB Overview (2–3 hrs). Summaries in [[key-papers-annotated]].
- [ ] Pick an angle — lean **B** (quantization / TinyML-first). Rationale in [[research-gaps-and-novelty]].
- [ ] Draft a 1-paragraph **"sharpened contribution"** statement.
- [ ] Email Prof. Elamien re-engaging — reference his feedback, say you've read the papers, propose Angle B.

## Hardware (was considering)
AFE: **AD5940/AD5933**; MCU: ESP32-H2 / nRF52840 / Nano 33 BLE Sense; **4-electrode (tetrapolar)**; sensor at shoulder (iFace) or jaw-adjacent. His embedded skills already cover the MCU side — [[embedded-systems-skills]].

## Structure
`README` (this) · `log.md` · `inbox/` · `refs/` (PDFs + pointer notes in `refs/README`).
See [[bioimpedance-tinyml-overview]] · [[bfrb-adhd-stim-detection]] · [[MASTER PLAN v1]]
