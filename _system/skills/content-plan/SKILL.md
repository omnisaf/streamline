---
name: content-plan
title: content-plan
type: skill
status: active
created: 2026-07-18
description: Brand-scale planning — produce/update a rolling content plan (series concepts, cadence, platform mix) driven by his existing thinking + metrics + memory.
when-to-use: He wants to zoom out from single posts to the brand — plan a series, set a sustainable cadence, decide platform mix, or refresh the rolling plan. Roughly monthly or on-demand.
cadence: monthly + on-demand
reads:
  - projects/streamlinesaf/refs/ (read-only — grand content plan, UKG "Day X" scripts + modular plan)
  - memory/stream-1-events-music-world/ (read-only — clip bank, origin hooks, series status, djing)
  - projects/streamlinesaf/metrics.md
  - projects/streamlinesaf/log.md
  - memory/stream-1-events-music-world/ (if present)
  - § Two Streams.md
  - § Principles.md
writes:
  - projects/streamlinesaf/PLAN.md
---

# content-plan

Zoom out from single posts to the **brand**. Maintain a rolling plan in `projects/streamlinesaf/PLAN.md`: series concepts, a sustainable cadence, and platform mix — grounded in his own content thinking (his `projects/streamlinesaf/refs/` scripts + `memory/stream-1-events-music-world/`), the data (`metrics.md`), and his identity (`memory/`, streams, principles). Data-driven AND knowledge-base-driven.

## Non-negotiables
- **His plans are the seed, not a blank page.** His `projects/streamlinesaf/refs/` (grand content plan + UKG "Day X" scripts & modular plan) and `memory/stream-1-events-music-world/` (origin hooks, djing, series status) already hold real series ideas: the "Day 1...2...3 of bringing international artists to our city" MacTechNHouse series (live status in [[ukg-content-series]]), artist-profile carousels, the "why do I press these buttons" origin series, "the art of going b2b," "Toronto is redlining, and this is why I'm staying in Hamilton," the control-systems/AI-lighting crossover. **Build the plan around HIS ideas — organize, sequence, and pressure-test them; don't substitute your own.** (READ ONLY — the full originals are archived under `_archive/academia/`.)
- **ADHD-durable cadence.** Presence must never go fully dark, but the plan must survive a low-motivation week. Set a *floor* (minimum viable presence) and a *stretch* (good week), not one brittle target. Lean on `content-autodraft` to cover flat weeks — reference it in the plan.
- **Passion-gate every series.** Each must feed Stream 1 or the engineering-creator crossover. Cut anything that doesn't.
- **Community-first.** The brand shows off his people and scene, not just him — keep that in the platform voice.

## Steps

1. **Load his thinking.** Read `projects/streamlinesaf/refs/` + `memory/stream-1-events-music-world/` + `§ Two Streams` + `§ Principles`. Inventory the series concepts he's already generated. Note which have existing footage (from his clip bank) vs need shooting.
2. **Load the data.** Read `metrics.md` + `log.md`. What formats/topics/platforms actually perform and feel authentic for him? Which of his existing series ideas does the data support or caution against?
3. **Load identity.** Pull relevant `memory/stream-1-events-music-world/` notes if present for brand voice/positioning.
4. **Synthesize the rolling plan** into `PLAN.md`:
   - **Series slate:** his concepts, sequenced, each with: format, platform(s), effort tier, which need new footage, status. Prioritize by data + passion-fit + what's shootable now.
   - **Cadence:** floor (e.g. "X posts/wk minimum, autodraft covers gaps") + stretch. Realistic for a final-year EE student with ADHD.
   - **Platform mix:** where each series lives (IG-first per current reality; note YouTube only if he's leaning in — see [[social-analytics]] for why). One line each on why.
   - **Next 2–4 weeks concrete:** a short shot-list of the immediate posts to make, tied to series.
5. **Update, don't clobber.** If `PLAN.md` exists, revise it — preserve what's still working, note what changed and why, keep a short changelog at the bottom. Bold what changed since last run.
6. **Hand off:** point to `content-hook` for sharpening individual posts and `content-research` for validating a new series direction.

## PLAN.md shape

```
---
title: streamlinesaf — Rolling Content Plan
type: content-plan
status: active
created: <first date>
updated: <this run>
tags: [streamline/content, streamlinesaf, plan]
---

# streamlinesaf — Rolling Content Plan

## North star
<one line: what the brand is doing, community-first, from his streams>

## Cadence
- Floor: <min presence, autodraft covers gaps>
- Stretch: <good week>

## Platform mix
<IG / TikTok / YouTube — where + why, current reality>

## Series slate
| Series | Format | Platform | Effort | Footage | Data/passion note | Status |
|--------|--------|----------|--------|---------|-------------------|--------|
...

## Next 2–4 weeks
- [ ] <concrete post> — series, format, shot note
...

## Changelog
- YYYY-MM-DD: <what changed & why>
```

Model-agnostic markdown, `[[wikilinks]]`, his voice. The plan is a living doc that compounds with the data — not a one-time deliverable.
