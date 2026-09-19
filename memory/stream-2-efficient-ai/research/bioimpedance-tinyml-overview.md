---
title: Bioimpedance + TinyML — the research space
type: memory
source: academia/elamien research/TinyML - Research Intro.md · ⚡ Where I Left Off.md
created: 2026-07-18
tags: [stream-2, research, bioimpedance, tinyml, elamien]
---

# Bioimpedance + TinyML — the research space

The durable knowledge layer for his research with **Prof. Mohamed Elamien**. (Live project state, next actions, and the "where I left off" log live in the project: [[projects/bioimpedance/README]].)

## The project in one paragraph
Bioimpedance sensing + **TinyML** (on-device, microcontroller-class ML) to detect **body-focused repetitive behaviors (BFRBs)** — ADHD-related stims like lip biting, lip picking, face touching. Target: a publishable IEEE paper. Core novelty vs. prior art: most BFRB work uses cameras or bulky gear; this uses **small impedance sensors, on-device** → private, low-power, wearable.

## How bioimpedance measurement works (4 steps)
1. Inject a small, safe AC current. 2. Measure the resulting voltage. 3. Compute complex impedance `Z(t) = R(t) + jX(t)`. 4. Extract waveform features over time. Deep dive: [[bioimpedance-basics]].

## Two hardware paths
- **Option 1 (recommended): dedicated AFE** — AD5940 / AD5933 / MAX30001. Generates excitation, measures response, some do the DFT internally, output R+jX over SPI/I2C. Cleanest research path. Chain: electrodes → AFE → MCU (ESP32 / nRF52 / STM32).
- **Option 2: DIY** DAC injection + ADC + digital demodulation. Painful/unstable for a first project — avoid unless the prof wants circuit-design novelty.

## Electrodes & signal
- **4-electrode (tetrapolar)** beats 2-electrode: injects with two, measures with two → reduces skin-electrode impedance and contact variability. Start here; cleaner data = better ML.
- Excitation typically 40–200 kHz; sampling 100–500 Hz for behavior, sliding windows 200–500 ms; **feature-first pipelines, not raw-waveform CNNs** (RMS, variance, peak count, slope, spectral centroid, dominant freq, rise time, AUC, derivative features).

## Why this matters
Highest-weight active goal (target early August, live stakes with Prof. Elamien). This note is the map; the four sibling notes go deeper. His embedded skills ([[embedded-systems-skills]]) already cover the MCU side.

Related: [[bioimpedance-basics]] · [[research-gaps-and-novelty]] · [[bfrb-adhd-stim-detection]] · [[tinyml-project-ideas]] · [[key-papers-annotated]] · [[projects/bioimpedance/README]]
