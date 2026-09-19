# Bioimpedance + TinyML Research — Where I Left Off

> **Last updated:** May 2026 | **Status:** On pause — ready to re-engage
> **Professor:** Mohamed Elamien | **Last contact:** March 24, 2025

---

## What This Project Is

A research project supervised by Prof. Elamien exploring **bioimpedance sensing + TinyML** for detecting body-focused repetitive behaviors (BFRBs) — specifically ADHD-related stims like lip biting, lip picking, and face touching. The goal is a publishable IEEE paper.

The core novelty: most BFRB research uses cameras or bulky gear. This approach uses **small impedance sensors on-device** (microcontroller, not cloud), making it private, low-power, and wearable.

---

## Where Things Stopped

1. You sent Prof. Elamien a written research proposal (see `papers/[MY PROPOSAL]`)
2. He reviewed it on **March 23, 2025** and gave this feedback:
   > *"The proposal reads as a feasibility study right now, which is fine, but for a top IEEE Transactions paper you'll want to sharpen the contribution."*
3. He attached **3 papers** (now in `papers/[Prof]`) and suggested three possible angles to develop:

### Prof's 3 Suggested Angles
- **Angle A** — Systematic comparison: bioimpedance vs. IMU/EMG for BFRB detection
- **Angle B** — Quantitative analysis: which model architectures survive quantization to MCU constraints while keeping clinical-grade accuracy
- **Angle C** — End-to-end wearable system demonstration



---

## The Papers He Sent (read these first when you re-engage)

| File | What it is | Why it matters |
|------|-----------|----------------|
| `[Prof] iFace - Hand-Over-Face Gesture Recognition via Impedance (ACM 2024)` | Shoulder-electrode impedance detecting hand-to-face gestures | **Most directly relevant** — closest existing work to your idea |
| `[Prof] iEat - Wearable Dietary Monitoring via Bioimpedance (Sci Reports 2024)` | Wrist bioimpedance for eating detection | Same AD5941 hardware, same sliding-window TinyML pipeline you'd use |
| `[Prof] BFRB Overview - Turkish Psychiatry` | Clinical overview of BFRBs (lip biting, picking, etc.) | Background on the behavior you're trying to detect |

---

## Your Notes (read in this order)

1. `TinyML - Research Intro.md` — the big picture of the space
2. `Bioimpedance - Basics & Blood Pressure.md` — how bioimpedance actually works
3. `Bioimpedance - New Directions & Research Gaps.md` — where the novelty lives
4. `BFRB + ADHD Stim Detection.md` — your specific project ideas including the ADHD stim detector concept
5. `TinyML - Project Ideas.md` — broader project brainstorm

---

## Immediate Next Steps (when you pick this back up)

- [ ] Read the 3 papers from Prof. Elamien (2–3 hours)
- [ ] Pick one of his 3 angles — **Angle B is most achievable with limited time**
- [ ] Draft a 1-paragraph "sharpened contribution" statement
- [ ] Email Prof. Elamien re-engaging — reference his feedback, say you've read the papers, propose Angle B or your chosen direction

---

## Hardware You Were Considering

- **AFE chip:** AD5940 or AD5933 (Analog Devices) — handles impedance measurement over SPI/I2C
- **MCU:** ESP32-H2, nRF52840, or Arduino Nano 33 BLE Sense
- **Electrodes:** Start with 4-electrode (tetrapolar) — cleaner signal than 2-electrode
- **Sensor location:** Shoulder (like iFace paper) or jaw-adjacent

---

## Key Open Question

The iFace paper (2024) already does hand-over-face gesture detection with impedance. Your differentiation needs to be one of:
1. **On-device inference** (they don't do TinyML — you would)
2. **BFRB-specific classes** (lip biting vs. lip picking vs. touching vs. idle — finer than their 6 gestures)
3. **Quantization study** — what accuracy survives going from a laptop model to 64–256 KB of RAM?

---

*Folder last organized: May 2026*
