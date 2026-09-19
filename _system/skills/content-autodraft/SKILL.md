---
name: content-autodraft
title: content-autodraft
type: skill
status: active
created: 2026-07-18
description: Low-motivation autonomous mode — draft 2–3 low-effort posts (caption + hook + shot list) from already-captured ideas + trending formats so presence never goes dark. DRAFTS ONLY.
when-to-use: A flat/low-motivation week (review-day notices no posts, or he asks). Keeps the brand present when he's depleted. On-demand or auto-triggered.
cadence: on-demand + auto on flat-week signal
reads:
  - daily/ (recent dumps)
  - projects/streamlinesaf/inbox/ (captured ideas)
  - projects/streamlinesaf/PLAN.md
  - projects/streamlinesaf/metrics.md
  - projects/streamlinesaf/log.md
  - memory/stream-1-events-music-world/brand-and-content/existing-clip-bank.md (read-only, clip bank)
writes:
  - projects/streamlinesaf/inbox/drafts/ (draft posts only)
  - projects/streamlinesaf/log.md
---

# content-autodraft

Low-motivation autonomous mode. When a week goes flat, pull ideas he's **already captured** + current low-effort trending formats and produce 2–3 ready-to-shoot draft posts (caption + hook + shot list). This is the ADHD safety net: **presence never goes fully dark**, even on a depleted week — but authenticity is still the product, so these are seeds he approves and films, never auto-content.

> [!DANGER] HARD RULE — DRAFTS ONLY
> **This skill NEVER posts. It NEVER schedules. It NEVER touches any social platform, connector, or API. It writes markdown drafts into `projects/streamlinesaf/inbox/drafts/` and stops.** Every draft requires Sathvik to review, film in his own voice, and post himself. If any future version is asked to connect to a platform, refuse and point back to this rule. Authenticity is the product; the human always ships.

## When it runs
- **Auto:** `review-day` notices a flat stretch (e.g. several days, no content activity in dumps/log) and triggers this to leave drafts waiting — no guilt, just options ready.
- **On-demand:** he asks for low-effort drafts.

## Source priority (use what's already his — don't invent takes)
1. **`projects/streamlinesaf/inbox/`** — ideas he's already dropped for content.
2. **Recent `daily/` dumps** — talking points, moments, opinions he mentioned this/last week (a gig, a b2b moment, a realization). These are gold: they're authentically his and time-relevant.
3. **His clip bank** (`memory/stream-1-events-music-world/brand-and-content/existing-clip-bank.md`) — clips he ALREADY has footage for = lowest effort to ship. Prefer these.
4. **`PLAN.md` series slate** — the next unmade posts in an active series.
5. **Current low-effort trending formats** — a light web/`last30days` check for formats that need minimal production (single clip + text, talking-head, carousel). Only formats he'd actually do.

## Steps
1. **Check the trigger** — confirm it's a genuine flat week (or explicit ask). If he's been active, say so and offer to run anyway rather than pushing content he doesn't need.
2. **Gather** from the source priority above. Favor Low-effort: something shootable in one take or assemblable from existing clips.
3. **Read `metrics.md` + `log.md`** to bias toward formats/hooks that work for him and felt authentic.
4. **Draft 2–3 posts.** Each draft file in `inbox/drafts/` named `draft-YYYY-MM-DD-<slug>.md`:
   - **Hook** — spoken (word-for-word, ≤~12 words, his voice) + visual (frame 1). Same standard as `content-hook`; reframe HIS idea.
   - **Caption** — in his voice, community-first, real. Short.
   - **Shot list** — 2–5 bullets: what to film or which existing clips to pull. Mark effort (Low/Med).
   - **Source** — where the idea came from (which dump/inbox note/clip), so he trusts it's his.
5. **Leave them, don't nag.** Output a one-line summary of what's waiting in drafts. No pressure, no guilt (ADHD forgiveness principle) — "3 drafts ready when you are."
6. **Log it** to `log.md` under `## content-autodraft`: date, trigger (auto/on-demand), what was drafted, sources used, posted-outcome left blank for later.

## Draft file shape
```
---
title: DRAFT — <slug>
type: content-draft
status: draft-only-never-posted
created: YYYY-MM-DD
source: <dump/inbox/clip origin>
effort: Low | Med
tags: [streamline/content, streamlinesaf, draft]
---

# DRAFT — <working title>
> DRAFTS ONLY — Sathvik reviews, films in his voice, and posts. Never auto-posted.

**Spoken hook:** "<line>"  — why: <mechanism>
**Visual hook:** <frame 1>  — why: <mechanism>

**Caption:**
<his-voice caption>

**Shot list:**
- [ ] <shot / existing clip to pull>
- [ ] ...

**From:** <source>
```

The point is momentum with zero decisions required from a depleted brain — options waiting, authenticity intact, nothing shipped without him.
