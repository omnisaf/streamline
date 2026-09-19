---
name: content-research
title: content-research
type: skill
status: active
created: 2026-07-18
description: On-demand trend + ROI research for his niche — what's working globally, in-niche, and for HIM — as ranked content opportunities with effort-vs-reach estimates.
when-to-use: He wants to know what to make next, what's trending in DJ/house/UKG/event or engineering-creator content, or whether an idea is worth the effort. On-demand.
cadence: on-demand
reads:
  - projects/streamlinesaf/metrics.md
  - projects/streamlinesaf/log.md
  - projects/streamlinesaf/refs/ (read-only — grand content plan, UKG scripts, brand/scene context)
  - memory/stream-1-events-music-world/ (read-only — distilled voice, clip bank, series status)
  - § Two Streams.md
writes:
  - projects/streamlinesaf/refs/ (dated research notes)
---

# content-research

Answer "what should I make and is it worth it?" with real signal across three layers: **global** (what's working in short-form broadly), **in-niche** (DJ / house / UKG / event content + the engineering-creator crossover), and **for HIM** (reading `metrics.md`). Output a ranked list of content opportunities with effort-vs-reach estimates so an ADHD founder can pick one and go.

## His niche (the search frame)
- **Stream 1 content:** DJ sets/clips, house + UK garage culture, b2b moments, event/behind-the-scenes at MacTechNHouse, Hamilton scene, bringing international artists to a university city, artist profiles/interviews, crate/library nerdery.
- **Crossover edge (his moat):** engineering-creator content — control-systems-metaphors-for-life, AI + lighting (DMX feedback), "music curators in the age of AI," the systems-thinker-who-DJs angle. This crossover is uniquely his and under-served — flag it whenever it fits.
- **Voice:** community-first, real, systems-brained. Not a tips-and-tricks DJ-tutorial account.

## Steps

1. **Scope the ask.** Confirm what he wants: a general "what's hot now" scan, or ROI on a specific idea. If specific, evaluate that idea directly in step 5.
2. **Global layer.** Do live research (use `last30days` skill or web search) on current short-form formats/trends that are broadly working *this month* — format mechanics (e.g. talking-head + b-roll, text-card story, POV, day-in-the-life), not fads he'd never do. Keep it to what's transferable to his niche.
3. **In-niche layer.** Research what's currently pulling in DJ / house / UKG / electronic-event content AND engineering/tech-creator content. Look for the overlap (his moat). Note specific creators/formats as reference where useful.
4. **HIM layer.** Read `metrics.md` + `log.md`. Extract his actual patterns: top formats, topics, hooks, times, what he marked `felt authentic = y`. If data is thin, say so and weight toward his `projects/streamlinesaf/refs/` plans + `memory/stream-1-events-music-world/` + passion-fit instead.
5. **Rank opportunities.** Produce a ranked table. Each row = a concrete content opportunity (not a vague theme), scored:
   - **Effort:** Low / Med / High (can he shoot it from clips he already has? — check his clip bank `memory/stream-1-events-music-world/brand-and-content/existing-clip-bank.md`. Reusing existing footage = Low.)
   - **Reach potential:** Low / Med / High (global + niche signal).
   - **Passion-fit:** does it feed Stream 1 or the crossover? (Passion-gate — flag anything that doesn't.)
   - **Why now:** one line of the trend/ROI reasoning.
6. **Lead with the top 1–3.** Bold the single best effort-to-reach bet. Note any that pair well with `content-hook` next.
7. **Save** a dated note to `projects/streamlinesaf/refs/` (e.g. `research-YYYY-MM-DD.md`) so findings compound and aren't re-derived each time.

## Output shape

```
Ask: <what he wanted>

GLOBAL now: <2–3 format/trend bullets, transferable>
IN-NICHE now: <2–3 bullets, incl. the crossover edge>
FOR YOU (from metrics): <his patterns, or "thin data — leaning passion-fit + plans">

RANKED OPPORTUNITIES
| # | Opportunity | Effort | Reach | Passion-fit | Why now |
|---|-------------|--------|-------|-------------|---------|
...

**Best bet: #_ — <one line. Uses clips you have / feeds Stream 1 / on trend>**
Pairs with: /content-hook on this idea next.
```

Keep it decision-ready. Effort-vs-reach is the whole point — an ADHD founder over-collects; your job is to make ONE clear pick easy.
