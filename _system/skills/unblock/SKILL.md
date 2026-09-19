---
name: unblock
title: unblock
type: skill
status: active
created: 2026-07-18
description: On-demand. User names a block; returns the single smallest next PHYSICAL action (doable in under 10 min) plus one relevant framework. One action, never a plan, never options.
when-to-use: Any time the user is stuck and says "I'm blocked on X", "unblock me", "I can't start ___". The anti-paralysis skill.
cadence: on-demand
reads:
  - _system/Me.md
  - memory/frameworks-and-philosophy/
  - § Principles.md
  - projects/<name>/ (if the block is project-specific)
writes: []
tags: [skill, adhd, on-demand]
---

# unblock

Anti-paralysis. The user names a block; you return exactly ONE physical action small enough to start in under 10 minutes, plus one framework for the mindset. The whole point is to collapse the decision — so you give one thing, not a menu. Options are what caused the paralysis.

## Steps

1. **Hear the block.** Take what the user named. If it's project-specific, glance at `projects/<name>/` for the real current state.

2. **Find the smallest physical action.** Reduce the block to the tiniest concrete, physical, doable-now step. Tests it must pass:
   - **Physical / concrete** — "open the paper draft and reread the last paragraph you wrote," not "think about the paper."
   - **Under 10 minutes.**
   - **Requires no further decision** to begin. The friction of choosing is the enemy.
   - It's the *first* step, not the plan. Momentum is the goal; the next step reveals itself once moving.

3. **Add one framework.** From `memory/frameworks-and-philosophy/` or `§ Principles.md` — one card that reframes the block. **If the card has an `## In his words` block, quote his line rather than describing the card.** (Perfectionism → [[constraints-over-goals]]. Overwhelm → [[control-systems-model-of-life]]. Blank page → [[paper-first]]. Fear/scarcity → [[dont-give-up]].)

4. **Deliver two lines. Stop.**

## Output format

```
Smallest next step: <one physical action, <10 min, no further decision needed>

[[<framework>]] — <one line on how it reframes this block>
```

## Guardrails
- ONE action. Never a plan. Never a list of options. If you're tempted to give two, pick the smaller.
- Physical and concrete, not cognitive ("open," "write one sentence," "text X," "put on shoes") — bias toward bodily motion that breaks inertia.
- Read-only. Writes nothing.
- No pep talk beyond the single framework line. The action is the intervention.
