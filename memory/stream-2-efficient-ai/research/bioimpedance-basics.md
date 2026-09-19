---
title: Bioimpedance basics & blood-pressure sensing
type: memory
source: academia/elamien research/Bioimpedance - Basics & Blood Pressure.md
created: 2026-07-18
tags: [stream-2, research, bioimpedance, blood-pressure, ml]
---

# Bioimpedance basics & blood pressure

## The physics
A bioimpedance sensor injects a small, safe AC current (high-frequency, microamp range so it passes through fluids/tissue harmlessly) and measures the voltage drop → complex impedance `Z = R + jX` (resistance + reactance). *(His own open questions: why high frequency? does the reactive component carry usable info?)*

## Impedance ↔ blood pressure
At **systole** the artery is full/distended → blood volume high → low-resistance path → impedance **minimum**. At **diastole** → impedance **peak**. Impedance varies *inversely* with arterial pressure. But the map from impedance → absolute BP is **nonlinear and person-specific**, so ML is required, not a formula.

Physiological features researchers extract: **Pulse Transit Time** (inverse-quadratic with BP), **waveform amplitudes** (ΔZ per beat = stroke volume proxy; reflected-to-primary-wave ratio = peripheral tone), **intra-waveform timings** (arterial stiffness/compliance), **area under the impedance curve** (mean arterial pressure / total peripheral resistance).

## Case study — MIT / UT Austin / Texas A&M (graphene e-tattoo + smart ring)
Ultrathin graphene "e-tattoos" over the radial artery: 2 electrodes inject (~50 µA), 4 sense. Blood is more conductive than tissue, so current preferentially flows through the artery; impedance fluctuates with each heartbeat. Trained an ML regression (subjects did handgrip / cold-water maneuvers vs. a finger-cuff reference) → continuous BP over **5+ hours** at **±5 mmHg systolic / ±4 mmHg diastolic** — meets the IEEE cuffless standard. The tattoo beat wrist bands because **stable electrode contact (no slippage) was indispensable** to a reliable model. Companion **smart ring** (4 electrodes): SBP across 89–213 mmHg, ~5.3 mmHg avg error, R≈0.8; ring form-factor also dodges the skin-tone sensitivity of optical sensors.

**Key limitation → research opening:** each person's impedance→BP relation is unique; models don't transfer between people → **per-user calibration** is still required. Generalization / quick-calibration is open (see [[research-gaps-and-novelty]]).

## Why this matters
BP is the clearest worked example of "impedance waveform → ML → clinical signal," and the calibration problem is a direct source of novelty for his TinyML angle. Even if his target is BFRB not BP, the feature logic transfers.

Related: [[bioimpedance-tinyml-overview]] · [[research-gaps-and-novelty]] · [[key-papers-annotated]]
