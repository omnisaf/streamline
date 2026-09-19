---
title: Research gaps & where the novelty lives
type: memory
source: academia/elamien research/Bioimpedance - New Directions & Research Gaps.md
created: 2026-07-18
tags: [stream-2, research, bioimpedance, tinyml, novelty]
---

# Where the novelty lives

Most bioimpedance work falls into a few narrow buckets — the gaps between them are the publishable openings.

## The gaps
1. **Lab-grade, not wearable.** Most "successful" papers use bench-top gear, high-res ADCs, precise electrode placement, minimal motion. Few run on real MCUs under power/memory/compute limits in daily-life conditions → huge gap between "works in a paper" and "works as a wearable."
2. **ML-heavy, system-light.** Papers chase model accuracy with big nets and ignore latency/RAM/flash/battery. TinyML constraints *force* better feature design — there's novelty in showing **simple, interpretable models beat large ones** when paired with the right sensing/preprocessing (fits his analysis mindset).
3. **Personalization unsolved.** Per-user calibration still required; models don't generalize; high inter-subject variability. Open: few-shot personalization, on-device adaptation over time, separating physiology-dependent features from placement artifacts.

## The real novelty opportunities
1. **TinyML-first bioimpedance:** "what's the best estimation on a 64–256 kB MCU?" — feature-first pipelines, hybrid physics+ML, ultra-light regressors/small MLPs, fixed-point inference. Benchmark accuracy vs. compute / power / sampling rate. *Publishable on its own.*
2. **Signal-quality + placement-aware ML:** models that estimate signal confidence, placement-invariant features, multi-frequency impedance as input space, learning **when *not* to output** (abstention). Underexplored.
3. **Beyond the "BP number":** reframe as **change detection / risk scoring / early-warning biomarkers** (arterial stiffness, pulse-wave velocity, trend, variability) → reduces calibration burden, increases real-world value.
4. **Biofeedback + intervention:** detect state → real-time feedback → close the loop (BP spike → breathing guidance; nocturnal hypertension → posture feedback). Ties directly to his BFRB/bruxism biofeedback angle. Much less explored than pure sensing.

## Why this matters
This is the "sharpened contribution" menu. Prof. Elamien's feedback was that the proposal read as a feasibility study; these are the angles that turn it into a top-IEEE contribution. His achievable pick given time was **the quantization/TinyML angle** (see [[projects/bioimpedance/README]]).

Related: [[bioimpedance-tinyml-overview]] · [[bfrb-adhd-stim-detection]] · [[key-papers-annotated]]
