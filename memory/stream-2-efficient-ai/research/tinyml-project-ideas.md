---
title: TinyML project-idea bank
type: memory
source: academia/elamien research/TinyML - Project Ideas.md
created: 2026-07-18
tags: [stream-2, research, tinyml, ideas, imu]
---

# TinyML project-idea bank

Broader brainstorm of TinyML wearable projects (mostly IMU/EMG), each scored for feasibility. Kept as an option bank — the primary pick is [[bfrb-adhd-stim-detection]].

| Idea | Sensor / placement | Detects | Novelty | Feasibility |
|---|---|---|---|---|
| **Sleep-position detection** | single IMU, chest | supine/prone/left/right | most research uses phones, not on-device MCUs; positional therapy matters for apnea | 5/5 |
| **Muscle-fatigue detection** | EMG electrodes | fresh / normal / high fatigue (RMS, MAV, median-freq drop) | almost no TinyML EMG fatigue detectors on small MCUs | 4/5 (EMG needs clean amplification) |
| **Pre-fall micro-instability** | waist IMU | balance loss, stumbles, lateral sway, imminent fall (jerk, sway variance) | existing systems detect *actual* falls; micro-instability nearly unstudied; ties to his elder-care co-op | 3/5 (data collection/labeling) |
| **Bruxism / jaw-motion** | accel / bone-conduction near jaw | grinding, chewing, talking, resting | non-audio method → privacy-safe vs. mic-based | 4/5 |
| **ADHD stim detection** | wrist + jaw IMU / impedance | face touch, lip pick, lip bite, rest | no existing on-device ADHD stim wearable — see dedicated note | primary pick |

Common ML stack: TensorFlow / Edge Impulse / MATLAB; models are tiny MLPs, 1D-CNNs, decision trees / random forests (decision tree often chosen over RF to avoid overfitting at tiny footprint). Report accuracy, precision, recall, F1, confusion matrices, **and** flash/RAM/inference-time/power benchmarks.

## Why this matters
A ready fallback/expansion menu if the BFRB angle stalls or the prof steers elsewhere; several share the exact same hardware and pipeline, so pivoting is cheap.

Related: [[bfrb-adhd-stim-detection]] · [[bioimpedance-tinyml-overview]] · [[key-papers-annotated]] · [[embedded-systems-skills]]
