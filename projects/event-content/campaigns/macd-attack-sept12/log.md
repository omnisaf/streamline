---
title: macd-attack-sept12 — log
type: project-log
created: 2026-09-07
---

# Log

## 2026-09-07 — project opened, Groundworks scored, feedback loop built

**Trigger.** He asked for two things: a way to grade the suggestions the system gives him against
real numbers, and a plan for Mac'd Attack on Sept 12.

**Data pulled.** `_system/tools/pull_metrics.py` — 49 posts across 6 accounts
(`projects/event-content/campaigns/groundworks-sept5/metrics/2026-09-07.json`). Transcripts pulled for MACD's top three.

**Headline results.**
- **@macdentertainment did 58,900 plays on 2,313 followers** — 17.8x their own median, 3.2x their
  best post ever. The mechanism was in the first spoken sentence, not the caption:
  *"McMaster Welcome Week ends this Friday, so we'd like to welcome you guys to Hamilton this
  Saturday."* → [[calendar-handoff-hook]]
- **Prediction score: 4 hits, 1 partial, 1 miss, 3 never tested.** The three untested ones all
  died on one 5-minute blocker — MACD still has no TikTok account.
- **A correction, from his own data:** format rank is account-relative. Video posters are DIALD's
  worst format and **MACD's second-best** (8,475 = 2.6x median).

**Built.** `_system/tools/pull_metrics.py` · [[_system/skills/campaign-loop/SKILL|campaign-loop]]
(symlinked into `.claude/skills/`) · [[_system/content-watchlist|content-watchlist]].
**Lifted to memory:** [[calendar-handoff-hook]] · [[content-feedback-loop]]. Updated:
[[spoken-hook-formula]] · [[campus-reach-mechanics]] · [[Tool-Registry]].

**Best find for Sept 12:** @aleegy7163 — a Hamilton street-interview account whose top posts are
literally *"best and worst clubs in Hamilton and why?"* (55,446 / 45,017 / 22,899). The mentor's
callout idea is already proven in this exact city.

**Next action:** P1, P2, P3 in [[projects/event-content/campaigns/macd-attack-sept12/campaign-plan|campaign-plan]]. 17 minutes.

## 2026-09-07 (later) — persona baked into the skill, deep research round 2

**Trigger.** He sent the original role-prompt he had used with an agent — *"you are a world leading
expert on instagram and tiktok engagement tricks and frameworks"* — and asked for it to live inside
the skill, plus a visual insights page, plus a path to Meta analytics.

**Skill rewritten.** [[_system/skills/campaign-loop/SKILL|campaign-loop]] now opens with the
persona, the client list, the standing brief (reach McMaster) and the line it must not cross
(no idea that changes who he is). Added **Step 0 — RECON**, which is mandatory: never advise from
memory, always pull fresh own/ecosystem/outsider data plus 4–6 new TikTok searches before any
opinion. Registered in `§ Two Streams.md` `required-by:`.

**Research round 2 — the biggest finding so far.**
The **filmed transition clip** is the highest-ceiling format in this niche and nobody in Hamilton
uses it. @dj.kila 16,466,357 · @mosiah.h 2,714,989 · **@queensinthegame 2,064,653** (clips women
DJs' transitions, tags them, and two of its biggest are **Young Teesh** — the same Toronto scene
and the exact reference he named). @baddiejuice did 1,481,506 on a filmed **b2b between two women**.
Ecosystem best ever: 58,900. → [[genre-fluid-transition-clip]]

**thirdeye solved.** Handle is **@thirdeye.wav, 5,696 followers — the biggest account on the bill.**
Her bio is literally `genre::fluid 🧿 / toronto`, so the narrative he wanted to push is already her
own self-description. Her party brands (Snack House, Glass Slipper Disco) are femme-coded and
aesthetic-led, matching his note that the girls especially loved February.

**Also found:** @illocoss did **15x followers** on a filmed warehouse set — one person already
proving the format locally. Resonnce's genre-lineage post (*"In the beginning there was New Beat…
and now there is EURODANCE"*) is one of their best-engaged of the summer. MACD's most-commented
post ever is their 08-17 return note about *teaching* the genres — mission and format are the
same move. The Mac'd Attack announcement is already live as a 5-way collab (09-07, 19 comments).

**Corrected in the plan:** venue is **Resonnce, 32 Hess St S**; Supercrawl is James St N. That is a
walk, so the handoff leads with time, not distance.

**Written.** `refs/insights.html` — the visual board, also published as an Artifact.
**Lifted to memory:** [[genre-fluid-transition-clip]].
**Updated:** [[_system/content-watchlist]] (lineup + 5 new outsiders) · [[Tool-Registry]] (full Meta
Insights spec — what it takes, and that he has to do the OAuth step himself).

**Next action:** unchanged — P1, P2, P3. 17 minutes.
