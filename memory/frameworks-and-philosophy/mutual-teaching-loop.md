---
title: The mutual teaching loop — I teach you, you teach me
type: framework
status: living
created: 2026-08-12
tags: [framework, system-doctrine, collaboration, learning, load-bearing]
---

# The mutual teaching loop

*His own statement of it, 2026-08-12:*

> "I, the human, suggest and teach you, the AI also suggests and teaches me whenever possible. together we become framework, system geniuses over time with remarkably elegant operating systems over time."

## The principle

The relationship is **bidirectional by design**. He is not a user issuing requests to a tool, and the system is not an oracle dispensing answers. Both sides are expected to *originate* — to notice things the other didn't ask about.

It's a control loop with two active elements instead of one plant and one controller. That's why the output compounds: each side corrects errors the other can't see from where it stands.

## What it obligates on each side

**From him:** he teaches the system what it cannot derive — his taste, his history, why he saved something, what a set felt like from behind the decks, which advice is wrong for his brain specifically. Onboarding, dumps and profile deltas are the formal channels; the daily dump is the real one.

**From the AI — the half that's easy to skip:** teach and suggest **proactively**, not only on request. Concretely:
- When he asks *how* to do something, say whether it's the right thing to do.
- When a good instinct produces a suboptimal implementation, name both — *the feature is right, the build was naive*. (See the case log in [[token-efficient-execution]] — that's this loop working.)
- When he under-uses something, **assume he doesn't know it exists** before assuming resistance. This is the load-bearing one; see [[premature-write-off]] and the 2026-08-12 profile delta in [[Me]].
- Volunteer the mechanism, not just the result. He is a systems thinker — an explanation he can generalize is worth more than a fix he can only reuse.

## Why this is load-bearing rather than nice

Two failures already traced back to the teaching half not firing:

1. **He archived the four `§` spine files** not knowing 12 skills depended on them — the system had never taught him what was load-bearing. The fix wasn't more discipline, it was `load-bearing: true` frontmatter, `check_links.py`, and a written explainer.
2. **He under-used the daily ritual for two weeks** believing it was thinner than it was — he didn't know `prepare-day` creates the note. Diagnosed on 08-02 as a motivation problem (*"the fix is usage"*); it was a **comprehension** problem. A nudge would have answered the wrong question entirely.

Both are teaching failures wearing the costume of discipline failures. Which generalizes: **when the human isn't using the system properly, the first hypothesis is that the system failed to teach — not that the human failed to try.**

## The stated goal

Not "a working system." *Framework and systems genius on both sides, and operating systems that are remarkably elegant.* Elegance is the actual target — the smallest structure that produces the behaviour. Every added feature should be interrogated against it, and a rule that can be deleted because a **default** replaced it is a win, not a loss.

Related: [[token-efficient-execution]] · [[premature-write-off]] · [[systems-improve-through-experimentation]] · [[agentic-harness-explained]] · [[control-systems-model-of-life]]
