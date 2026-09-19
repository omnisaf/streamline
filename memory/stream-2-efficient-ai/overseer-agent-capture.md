---
title: The overseer agent — capture while the work happens
type: concept
status: seed
source: daily/2026-08-17 dump
created: 2026-08-19
tags: [stream-2, ai, agents, ingestion, architecture, business-seed]
---

# The overseer agent — capture while the work happens

## In his words

> "texted myself a cool video about creating businesses on the future of AI agents that will be looking for data online"

> "maybe collecting data here in this system should be like doing tasks with streamline open, then dumping the context into here, and then allowing for fable to review that and use it later"

> "imagine an agent in parallel when building stuff, during information collection period that strategically captures and stores info and insights during the process. for example i'm working with claude to research and discover the most popular businesses in hamilton right now to brainstorm and apply to a business idea where we gather valuable data in a specific niche and make it agent-fualable. while one agent researches and does work, another reviews, 3rd acts as an overseer, a manager, and is the one that pulls key insights and stores valuable data -> info on the hamilton business scene we researched, plus lets say the AI interviews me about unique connections i have in the city that provides me an advantage. the overseer agent is what stores that info."
>
> — *daily/2026-08-17 dump, verbatim*

## When this applies
Any time a session is doing long research or build work. It is the answer to "who files this?"
— not him afterwards, and not a nightly sweep, but a third agent running alongside the work.

## What it connects to

**This is Lane 3, given a design.** [[streamline-ingestion-model]] named implicit ingestion as the
lane that "happens whether or not it's sanctioned" and deliberately left it unstructured —
the fix at the time was to make `/ingest` cheap enough that agents fall into it. He is proposing
the next version: a **role**, not a rule. Worker · reviewer · overseer, with the overseer owning
capture. Worth holding against Lane 3 when the ingestion model is next revised.

Two parts sit in different places and should not be merged:
- **The vault version** — an overseer that files context into `memory/` while work is happening.
  This is harness design ([[agentic-harness-explained]]) and it is cheap to test on one real task.
- **The business version** — "agent-fuelable" niche data, sold to agents that will be shopping for
  it. That is a money seed, and it lives in [[OPPORTUNITY POOL]] under the one-live-bet cap.

**The interview move is the interesting half.** In his example the overseer does not only capture
what was *researched* — it interviews him about the connections he already has in the city, and
stores that. That is capture of the thing no scrape can reach, and it is the same edge named in
[[Me]]: *knowledge that is uniquely mine compounds*.

⚠️ Open cost question: a third agent per task is a real token bill ([[claude-code-context-economics]]).
Test on one task before it becomes an architecture.

Related: [[streamline-ingestion-model]] · [[agentic-harness-explained]] · [[claude-code-context-economics]] · [[OPPORTUNITY POOL]] · [[pkb-as-context-not-clone]] · [[model-collapse-recursive-training]]
