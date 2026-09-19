---
title: BFRB / ADHD stim detection — the core project idea
type: memory
source: academia/elamien research/BFRB + ADHD Stim Detection.md · TinyML - Project Ideas.md
created: 2026-07-18
tags: [stream-2, research, bfrb, adhd, tinyml, biofeedback]
---

# BFRB / ADHD stim detection

His flagship project concept — and personally motivated (he has ADHD; the stims are his own).

## The problem
Many ADHD stims are **unconscious** — face touching, lip picking, lip biting, nail picking — and spike under high stress or deep focus/flow. Goal: **awareness → behavior reduction** (biofeedback: give detection/awareness to unconscious behavior to help prevent it). Also track whether stim count **trends down** over time → continuous positive reinforcement.

## Publishing feasibility (why it's novel)
- No existing low-cost wearable stim-awareness system.
- Most ADHD wearables track *focus*, not behavioral stims.
- Novel application of TinyML + IMU/impedance + on-device classification; addresses a mental-health accessibility gap; **avoids cameras (privacy)**; lightweight.

## Sensing approach
- **Face touching (hand→face):** wrist IMU + proximity (IR / low-power ToF); features = orientation, upward-arm movement, speed/trajectory, near-face range.
- **Lip picking / biting:** small accelerometer near jaw (glasses/ear/mask strap) or bone-conduction vibration (cheap MEMS mic as pickup). Lip bites → repeatable jaw micro-movements; lip picking → rapid fingertip-to-lip impulses.
- **Impedance version** (the elamien direction): contact/posture create alternative current paths (cf. [[key-papers-annotated]] iFace/iEat).

## Pipeline
Classes: hand→face · lip picking · lip biting · other stims · normal motion (filter false positives). Window 200–500 ms. Features: RMS, variance, spectral centroid, entropy, peak count, zero-crossing rate. Model: tiny MLP (1–2 layers), 1D-CNN (10–20 KB), or Microsoft **EdgeML ProtoNN** (1–5 KB!). On detection → smartwatch vibration / subtle LED / phone notification / local log; visualize triggers (time of day, stress).

## Bruxism sibling idea
Non-audio jaw-motion detection (accelerometer/bone-conduction near jaw) for grinding/chewing/talking/resting — novel because most devices use privacy-invading mics. Note: grinding is detectable via motion; **clenching is hard (no motion)** → maybe larger windows. See the PDF refs in [[projects/bioimpedance/refs]].

## Why this matters
The most personally-aligned, most differentiated angle — and it closes the loop with his own ADHD operating system. Strong candidate for the paper's application layer.

Related: [[bioimpedance-tinyml-overview]] · [[research-gaps-and-novelty]] · [[tinyml-project-ideas]] · [[key-papers-annotated]]
