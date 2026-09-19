---
title: Key papers — annotated bibliography
type: memory
source: academia/elamien research/ (papers/ + BFRB notes) · PDFs → projects/bioimpedance/refs
created: 2026-07-18
tags: [stream-2, research, bibliography, bioimpedance, tinyml, references]
---

# Key papers — annotated bib

The reading list for the bioimpedance/TinyML paper. PDFs of the prof's three + his own note-exports live in [[projects/bioimpedance/refs]] (and the originals in `_archive/academia/elamien research/papers/`).

## Prof. Elamien's three (read first when re-engaging)
- **iFace — Hand-Over-Face Gesture Recognition via Impedance (ACM AHs 2024).** *Most directly relevant.* Two shoulder electrodes measure shoulder-to-shoulder impedance; hands contacting the face create new current paths. AD5941 + nRF52840 + SPI/BLE, wet Ag/AgCl, 20 Hz. Lightweight 1D-CNN, user-dependent. Macro-F1 82.6% over 6 gestures. Shoulder placement = "invisible" wearability. The closest analogue to his face-touch/stim idea.
- **iEat — Wearable Dietary Monitoring via Bioimpedance (Sci Reports 2024).** Reframes motion "artifacts" as signal: wrist-to-wrist impedance from hand/utensil/mouth/food interactions. Same AD5941 + nRF52840, 60 kHz stimulus, 20 Hz. TinyHAR strong; sliding windows on magnitude+phase. Macro-F1 86.4% (4 intake activities). Same hardware + sliding-window TinyML pipeline he'd use.
- **BFRB Overview — Turkish Psychiatry.** Clinical background on the BFRBs (lip biting, picking) he's detecting.

## Other relevant work (from his notes)
- **Bruxism: Teeth-Grinding Time-Series Detection via Wearable Sensors (IEEE 10782961).** Front-centre jaw = furthest from instantaneous centre of rotation → highest acceleration. 27 features/window (12 time + 15 freq); "8th root of variance" as classifier; fine decision tree (MATLAB). Grinding detectable; **clenching hard (no motion).** Rolling-over vs. grinding confusable.
- **Apnea/Hypopnea via chest bioZ + deep learning (Van Steenkiste, IEEE JBHI 2020).** Tetrapolar, 160 kHz, 1024 Hz; two-phase LSTM; offline inference. Clearest IEEE example of bioimpedance + DL in a wearable.
- **BIAM hand-anatomy gesture recognition (Chen, IEEE TIM 2021).** 5 electrodes, 40 kHz, 200 Hz; SVM-RBF; 98.7% — shows **electrode placement is a first-order design variable**, high accuracy with few electrodes.
- **Wearable EIT bracelet (Yao, IEEE JBHI 2019/20).** 8-electrode EIT; ~95% (3 gestures); electrode material matters. Path if the prof pushes spatially-richer sensing.
- **EIM + ML for SMA (Srivastava Neurology 2012; Cobb 2024; Pandeya M&N 2022/23).** Precedents for **multi-frequency features + lightweight classical ML** beating single-frequency heuristics (RF AUC 0.94 vs 0.52 for 50 kHz phase), and **multimodal fusion** (impedance + EMG) when single-modality separability is weak — directly relevant if lip-bite vs lip-touch is subtle.
- **Distal-carpal kinematics / dual-IMU fall detection (TinyML).** IMU sampling-rate and dual-vs-single trade-offs; related-work + architecture sections cited as insightful.

## Design takeaways he pulled out
Electrode placement is first-order · multi-frequency + small classical ML often wins · multimodal fusion rescues subtle classes · benchmark flash/RAM/latency/power, not just accuracy · start tetrapolar.

## Why this matters
This is the literature scaffolding for the "sharpened contribution." iFace + iEat are the templates; the EIM papers justify the multi-frequency/lightweight-ML thesis that makes his TinyML angle novel.

Related: [[bioimpedance-tinyml-overview]] · [[research-gaps-and-novelty]] · [[bfrb-adhd-stim-detection]] · [[projects/bioimpedance/refs]]
