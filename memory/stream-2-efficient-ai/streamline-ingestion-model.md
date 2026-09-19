---
title: The three ingestion lanes (and why Dump stays human-only)
type: framework
status: living
created: 2026-08-12
tags: [streamline/system, ingestion, architecture, token-efficiency]
---

# The three ingestion lanes

*Written 2026-08-12, answering his own question from [[daily/2026-08-02|2026-08-02]]: "when asking for a session's insights to be injected, do we want Claude to write into daily notes only, straight to the PKB, or a combo?"*

Information enters STREAMLINE three ways. They are **not** the same job, and collapsing them is what made the 08-02 session write in a shape nobody had specified.

## Lane 1 — the nightly sweep (`/review-day`)

The **integral term**. Human dump → parsed into items → each item captured twice (literal + extracted insight) → routed → logged → receipted.

Its value is *not* ingestion. Ingestion is the cheap part. Its value is the four things nothing else does:
- **cadence** — it accumulates error over time instead of sampling it
- **the receipt** — `## Changelog` shows exactly what the system did with his brain
- **period-tagging** — the log reads back in temporal context ([[_system/Now|Now.md]])
- **the drift mirror** — noticing when lived days diverge from the stated period

Sole writer of `## Log`. Sole proposer of `Me.md` deltas. Sole collector of config requests.

## Lane 2 — ad-hoc ingest (`/ingest` — to be built)

"Take what we just worked out and file it." Session-driven, not cadence-driven. Same routing rules as Lane 1, but deliberately *less*: no `## Log` write, no drift check, no profile delta, no onboarding question.

Correct behaviour: **write the durable value straight to `memory/` and `projects/` — do not make it wait for nightfall** — then append one receipt line to today's `## Ingested (agent)` so the nightly sweep can see it happened and reconcile.

## Lane 3 — implicit ingestion (no skill, any agent)

Happens whether or not it's sanctioned — this is what produced the 08-02 note. The fix is **not** to forbid it. The fix is to make Lane 2 so cheap and so obvious that agents fall into it by default. A rule an agent has to remember is a rule that fails; a skill it can invoke is a rule that holds.

## The load-bearing convention

> **`## Dump` is human-written only. Agents write to `## Ingested (agent)`.**

Not tidiness — a stability requirement. `review-day`'s contract is fidelity to his own words. If agent prose lands in `## Dump`, the next sweep cannot distinguish what he actually said from what a previous session inferred, and it will extract insights *from its own output*.

That is a positive-gain feedback loop in his own idiom — a [[self-reinforcing-exponentials|self-reinforcing exponential]] pointed the wrong way. A knowledge base that compounds on its own inferences drifts away from its owner, confidently and invisibly. Keeping the human lane clean is what keeps the loop stable.

## Corollary — batching is lossless for content, lossy for staleness

Processing a 15-day backlog files every item correctly *by topic* — dates only ever affected which `## Log` an entry lands in. What batching genuinely loses is the **"is this still true?"** signal: something written on 07-28 may have been resolved by 08-12 (it was — the daily-template question answered itself two paragraphs later in the same note).

So a backlog sweep carries one extra obligation a same-night sweep does not: **reconcile across notes before filing.** Read the whole span first, then file — otherwise resolved items get created as fresh open loops.

## The capture rule — his words ARE the note (hardened 2026-08-19)

Set by him 2026-08-14, hardened by him 2026-08-19. It overrides every "write it
up nicely" instinct in every lane above.

> "injestions of ideas or frameworks of any sort need to stop being rewritten in AI language immediately; doing so is killing the original human source and when other sessions pull these frameworks and ideas to use; they are exponentially degrading since AI is using AI written things."
>
> "the AI / the system needs to instead just focus on intelligently sorting and storing the framework or idea or concept in the right spot (creating a new file and storing it or editing / adding onto / updating an existing file), and writing simple and highly effective scaffolding around quotables, either untouched or very mildly edited if the written thought is too long, or has spelling or grammar mistakes when it was written lazily."
>
> — 2026-08-19 *(spelling corrected — the only edit this rule allows, applied to itself)*

### The agent has two jobs. Neither of them is writing.

1. **Sort and store.** Find the right home for the thing — a new file, or an
   append to a file that already exists. Getting the address right *is* the work.
2. **Scaffold.** Around his words, add the minimum that makes them findable and
   usable later: a title, frontmatter with `source:` and date, one plain line on
   when it applies, a `Related:` line. Short. Simple.

**The quote is the artifact. The scaffolding is the shelf.** A session that
produces a beautiful summary and no quote has destroyed the input.

### Which things are verbatim, which are free to rewrite

- **Verbatim — ideas, frameworks, concepts, mental models, opinions, principles,
  takes, realizations.** Anything where *how he said it* is part of what it means.
  → `memory/`
- **Rewrite freely — tasks, status, next actions, requested edits, project
  logistics.** Nothing is lost by cleaning these up.
  → `projects/`, `§ Open Loops.md`, `## Log`, `## Changelog`

When it is not obvious which one you are holding, **treat it as an idea.**
Over-quoting costs a few tokens. Over-writing costs the source, permanently.

### The only edits allowed inside a quote

1. Spelling.
2. Grammar, where it was written lazily and the fix changes no meaning.
3. Length — cut with `[…]`. **Cut, never compress.**

Never: swap his word for a smarter one, restructure his sentence, add a metaphor
he didn't use, "make it flow", or merge two of his lines into one of yours.

### The shape every idea-note uses

```markdown
## In his words
> <his text, verbatim>
> — *daily/2026-08-19 dump*

## When this applies
<one or two plain lines. Agent-written. Kept outside the quote block.>
```

Agent prose never goes inside the `>` block. That line is what lets a later
session tell *his thinking* from *a previous session's inference* — the same
reason `## Dump` is human-only, applied one level down.

### Why: the degradation is exponential, not linear

He named the mechanism himself. A card is written as a paraphrase. Next month a
session reads that card — not the original — and writes something downstream of
it. Now the paraphrase is the source. Each pass reads well and means slightly
less, and nothing in the vault ever flags it, because a fluent note looks
identical to a faithful one. That is [[model-collapse-recursive-training]]
running inside his own vault, with a compounding rate instead of a fixed loss.

Quoting stops it cold: every pull goes back to the same human sentence, so no
matter how many sessions touch a card, generation *n* still reads generation
*zero*.

Related: [[claude-code-context-economics]] · [[streamline-scoping-and-access]] · [[store-info-where-work-happens]] · [[self-reinforcing-exponentials]] · [[system-voice-and-readability]]
