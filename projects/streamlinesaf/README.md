---
title: streamlinesaf — Content Engine (project charter)
type: project-readme
status: active
created: 2026-07-18
tags: [streamline/content, streamlinesaf, project, charter]
---

# streamlinesaf — Content Engine

The content-growth project for **@streamlinesaf** — Sathvik's DJ brand (house / UK garage, MacTechNHouse events, Hamilton ON) and the STRMLINE world. Feeds **Stream 1** (in-person events, music, community, world-building) and its crossover with **Stream 2** (the engineering-creator / control-systems-meets-DJing edge).

## The one belief this project is built on
**Authenticity is the product.** The system sharpens framing — hooks, structure, timing, what-to-make-next — it **never replaces his voice or invents takes he doesn't hold.** He keeps practicing unscripted, spoken delivery; the tools optimize the first 3 seconds and the effort-vs-reach call. Human intuition and AI intuition compound together.

## The four skills
- [[SKILL|content-hook]] (`_system/skills/content-hook/`) — drop an authentic talking-point → 2–3 spoken + 2–3 visual hook options, each with why it works. Reframes his idea. Logs every request to [[projects/streamlinesaf/log]] so it learns his patterns.
- [[SKILL|content-research]] (`_system/skills/content-research/`) — on-demand trend/ROI research for his niche: what's working globally, in-niche, and for HIM (reads [[metrics]]) → ranked opportunities with effort-vs-reach.
- [[SKILL|content-plan]] (`_system/skills/content-plan/`) — brand-scale rolling plan (series, cadence, platform mix) built from his own `academia/` content thinking + data + memory. Writes `PLAN.md`.
- [[SKILL|content-autodraft]] (`_system/skills/content-autodraft/`) — low-motivation mode: drafts 2–3 low-effort posts from already-captured ideas + trending formats so presence never goes dark. **DRAFTS ONLY** (see rule below).

## The metrics loop (runs from day one)
[[metrics]] is a 30-second-per-post manual log (date, platform, format, hook, views, likes, follows, felt-authentic). **The performance-learning loop runs entirely off this file** — no connector required. `content-research`, `content-plan`, and `content-autodraft` all read it to get more "him" over time; `content-hook` reads it to weight what already works and writes outcomes back via [[projects/streamlinesaf/log]].

A programmatic connector (IG Graph / YouTube Analytics / TikTok) is an **optional upgrade, never a dependency** — see [[social-analytics]] for the per-platform verdict (short version: keep logging manually; only YouTube is worth automating, and only if it becomes his primary channel).

## The drafts-only rule (non-negotiable)
**No skill in this project ever posts, schedules, or touches any social platform.** `content-autodraft` writes markdown into `inbox/drafts/` and stops. Sathvik reviews, films in his own voice, and ships everything himself. This is what keeps authenticity intact.

## Layout
```
projects/streamlinesaf/
  README.md      # this charter
  PLAN.md        # rolling content plan (created by content-plan)
  metrics.md     # 30-sec-per-post manual log → the learning loop
  log.md         # running project log + content-hook / autodraft history
  inbox/         # captured content ideas (source for autodraft)
    drafts/      # autodraft output — DRAFTS ONLY, never posted
  refs/          # dated research notes (from content-research)
```
