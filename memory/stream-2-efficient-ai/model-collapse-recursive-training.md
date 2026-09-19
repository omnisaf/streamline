---
title: Model collapse — what happens when AI trains on AI output
type: knowledge
status: seed
created: 2026-08-12
source: raised by a friend; connected to the STREAMLINE ingestion rule on 2026-08-12
tags: [stream-2, ai, research-interest, data-quality]
---

# Model collapse

*Raised by a friend, and it landed because it's the same failure the vault's ingestion rule was written to prevent — he spotted the isomorphism himself.*

## The concept

Train a model on data, generate output, publish it, and train the next model on a corpus that now contains that output. Repeat. Each generation learns from a slightly compressed picture of the last.

The characteristic damage is at the **edges of the distribution first**: rare phrasings, minority viewpoints, unusual constructions get sampled less, so they appear less in the next corpus, so they're sampled even less. The mean survives; the tails erode. Output stays fluent and gets blander — which is what makes it dangerous, because degradation doesn't look like breakage.

That's a positive-feedback loop with the sign pointed the wrong way — the same object as [[self-reinforcing-exponentials]], just running toward homogeneity instead of growth.

*Status: this is the informal version. Treat as a seed to verify, not settled fact — the effect is well-documented in controlled setups; how much it bites real frontier training pipelines (which curate, filter, and mix in human data deliberately) is a genuinely open and contested question. That gap is the interesting part.*

## Why it's already in his system

The rule set on 2026-08-12 — **`## Dump` stays human-only, agents write to `## Ingested (agent)`** — is the same defence at vault scale ([[streamline-ingestion-model]]). If agent prose lands in the human lane, the next nightly sweep extracts insights from a previous session's inferences, and the knowledge base starts compounding on itself instead of on him.

The failure mode is identical, including the part that makes it hard to catch: **it degrades toward the average while still reading well.** A vault confidently full of plausible notes that no longer sound like him.

**What this establishes:** provenance is a first-class property. Knowing *who wrote a thing* is not bookkeeping — it's what keeps the loop stable. Any future ingestion path (Lists import, reels backlog, web scraping) inherits this requirement: **mark the source lane on arrival**, not later.

## Why it's worth him looking into properly

He said he wants to *"look into and maybe look to solve in the future."* It sits cleanly in Stream 2 — data quality, feedback loops, responsible AI — and it's close to the thesis frame in [[Me]]. His control-systems background is genuinely the right lens: this is a stability problem, and stability problems have a mature toolkit (loop gain, damping, filtering the feedback path, injecting a reference signal). Most people writing about model collapse do not have that vocabulary.

Concrete angle if it graduates from curiosity: **provenance-preserving ingestion** — systems that keep human-origin and model-origin data separable end-to-end, so the feedback path can be filtered rather than hoped about. He'd be building the small version of that in this vault regardless, which makes it a rare case where the curiosity and the daily work are the same work.

⚠️ Filed as a **seed, not a project.** No trigger, no active-set slot — the passion-gate applies and the active set is already full.

Related: [[streamline-ingestion-model]] · [[self-reinforcing-exponentials]] · [[agentic-harness-explained]] · [[§ Open Loops]]
