---
name: remind
title: remind
type: skill
status: active
created: 2026-07-18
description: On-demand. User names what they're facing; surfaces the 1–3 most relevant frameworks/philosophies with one line each on why it applies right now.
when-to-use: Any time the user says "remind me", "which framework applies here", or names a situation/decision/block and wants the relevant thinking. Directly serves the top user principle — "REMIND me of key philosophies/frameworks I forget."
cadence: on-demand
reads:
  - _system/Me.md
  - memory/frameworks-and-philosophy/
  - § Principles.md
writes: []
tags: [skill, resurfacing, on-demand]
---

# remind

The resurfacing engine, on demand. The user names what they're facing; you hand back the frameworks that cut through it. This exists because the user's stated #1 ask is: *"REMIND me of key philosophies/frameworks I forget."*

## Steps

1. **Read the situation.** Take what the user named — a decision, a feeling, a block, a moment. If vague, make one quick inference rather than interrogating; this is fast and low-friction.

2. **Search the pool.** Scan `memory/frameworks-and-philosophy/` (the card deck) and `§ Principles.md`. Match on the *shape* of the situation, not just keywords — e.g. "grinding hard, no results" matches [[magnitude-vs-phase]]; "tempted by a fast-money idea" matches [[slow-burn-over-fast-money]] and [[the-passion-gate]]; "feeling scattered" matches [[control-systems-model-of-life]]; "scarcity/fear" matches [[everything-i-want-wants-me-more]].

3. **Surface the 1–3 most relevant.** Ranked by fit. Each as:
   - `[[framework-name]]` — one sharp line on **why it applies right now** (not a summary of the card — the bridge to this exact moment).
   - **If the card has an `## In his words` block, hand back his own sentence** instead of describing the card. One line of his beats three of yours — he wrote it for exactly this moment.

4. **Stop there.** No plan, no action list. Just the frameworks and the bridge. If the user wants a next action instead, that's `unblock`.

## Output format

```
Facing: <one-line restatement>

- [[<framework>]] — <why it applies right now>
- [[<framework>]] — <why it applies right now>
```

## Guardrails
- Read-only. Writes nothing.
- 1–3 cards max. More than 3 is noise and defeats the purpose.
- Genuinely relevant beats comprehensive. If only one card truly fits, surface one.
- Warm, direct, no fluff. These are his own frameworks reflected back at the right moment.
