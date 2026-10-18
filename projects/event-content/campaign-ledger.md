---
title: Campaign ledger — every campaign, its result, and whether it was scored
type: ledger
status: living
created: 2026-09-15
tags: [project/event-content, stream-1, campaign, calibration, gate]
---

# Campaign ledger

**This file is a gate, not a record.** [[_system/skills/campaign-loop/SKILL|campaign-loop]] reads
it before anything else, every run.

> **If the newest row says `❌ not scored` and its event date has passed, score that campaign
> before planning the next one.**

A plan built on unscored evidence is a guess. The whole point of this system is that each campaign
starts from measured results instead of borrowed ones.

*(Not to be confused with `memory/money-and-opportunities/LEDGER.md`, which caps money bets. Different file, different job.)*

---

## The campaigns

| # | Campaign | Event | Scored | Peak post | vs. own median | Postmortem |
|---|---|---|---|---|---|---|
| 1 | [[campaigns/groundworks-sept5/README\|groundworks-sept5]] | 2026-09-05 | ✅ 2026-09-07 | **58,900** (MACD) | **17.8x** | [[campaigns/groundworks-sept5/postmortem\|postmortem]] |
| 2 | [[campaigns/macd-attack-sept12/README\|macd-attack-sept12]] | 2026-09-12 | ✅ 2026-09-15 | **31,165** (MACD) | **9.4x** | [[campaigns/macd-attack-sept12/postmortem\|postmortem]] |
| 3 | [[campaigns/resonnce-chippy-hoco/README\|resonnce-chippy-hoco]] | **2026-09-19** ⚠️ *accounts disagree — PR1* | ❌ **not scored — due 09-21** | — | — | — |
| 4 | [[campaigns/hyperres-sept26/README\|hyperres-sept26]] | **2026-09-26** | ❌ not scored | — | — | — |

**Next action:** campaign 3 scores **2026-09-21**. Campaign 4 (HyperRes) opened 2026-09-20 — its
caption is ready: [[campaigns/hyperres-sept26/ig-caption|ig-caption]].

---

## Cross-campaign scoreboard

Every prediction that has been scored, and what it changed.

| Claim | Campaign | Verdict | Now lives in |
|---|---|---|---|
| Calendar handoff — "your week ends Friday, ours is Saturday" | 1 | ✅ **HIT — the whole campaign** | [[calendar-handoff-hook]] |
| A person talking at the real location beats everything | 1 | ✅ HIT (3rd confirmation) | [[spoken-hook-formula]] |
| Polish is not the variable | 1 | ✅ HIT — winner has a blown ending, uncut | [[spoken-hook-formula]] |
| City-defence drives engagement here | 1 | ✅ HIT — "Hamilton deserves it" | [[spoken-hook-formula]] |
| Text-on-clip / posters are the worst format | 1 | ⚠️ **PARTIAL MISS** — 8,475 = 2.6x MACD median | corrected → format rank is **account-relative** |
| Campus TikTok: crowd clip + text + hashtag stack | 1 | ⬜ **NEVER TESTED** — no TikTok account | [[campus-reach-mechanics]] (still a hypothesis) |
| @omnisaf origin-story video | 1 | ⬜ **NEVER SHOT** | script still sitting in [[campaigns/groundworks-sept5/video-ideas-review\|video-ideas-review]] Part 5 |
| Repetition is free — post 3+ variants | 1 | ⚠️ Untested at volume — winner ran **once** | biggest money left on the table |
| Owned channel on every caption | 1 | ❌ **MISS** — flagged 3 campaigns running | still open ↓ |
| **A person talking beats text-on-clip** | 2 | ❌ **MISS — reversed.** The 9.4x winner has **no speech at all** | corrected → [[spoken-hook-formula]] |
| **Show the room full** *(new)* | 2 | ✅ HIT — both 9x posts show a packed floor, the 2.36x post shows the empty venue | [[spoken-hook-formula]] |
| Calendar handoff replicates on any big nearby event | 2 | ⚠️ **PARTIAL MISS** — Supercrawl 2.36x vs Welcome Week 17.8x | narrowed → **campus calendars only**, [[calendar-handoff-hook]] |
| Proof-of-a-past-night, old footage + text | 2 | ✅ **HIT — 31,165 = 9.4x, zero new shooting** | [[spoken-hook-formula]] |
| Video poster does 1–3x on MACD | 2 | ✅ HIT — 3,709 = 1.12x | format rank stays account-relative |
| Campus TikTok: crowd clip + text + hashtag stack | 2 | ⬜ **NEVER TESTED (2nd time)** — still no account | [[campus-reach-mechanics]] |
| Repetition is free — re-cut within 48h | 2 | ⬜ **NEVER TESTED (2nd time)** | still the biggest money left on the table |
| Street-interview club callout | 2 | ⬜ **NEVER SHOT (2nd time)** | script still unused |
| Transition clip | 2 | ⬜ **NEVER SHOT (2nd time)** | [[genre-fluid-transition-clip]] |
| **Workflow predictions W1–W4** | 2 | ✅✅✅✅ **4 for 4, second campaign running** | the design problem, see below |

---

## Still open across all campaigns

These have survived every postmortem so far. They are listed here because a campaign folder dies
and these do not.

| # | Blocker | Cost | Flagged since | Owner |
|---|---|---|---|---|
| **B1** | **No MACD TikTok account.** 0 videos, no profile. Re-checked 2026-09-15. | Blocks the only proven campus-reach mechanic, in the week #mcmaster is hottest (839,742–1,380,555 plays) and hoco is live in the cluster. 5 minutes to fix. | 2026-09-01 · **3rd campaign** | Saf |
| **B2** | **No owned channel.** No SMS number, no link capture, no Close Friends ask. | **~509 followers gained across two campaigns and no way to reach one of them.** His own words this run: *"views… did not quite translate 100% into sales conversion."* In-niche receipt: @techtonik.co, 536,636 plays, caption = *"TEXT 'TECH' TO (201)502-6128"*. | 2026-08-29 · **3rd campaign** | Saf |
| **B3** | **No @omnisaf origin-story video.** Script is written. | The one personal-brand asset that keeps getting skipped. **@omnisaf posted nothing 09-04 → 09-15** while MACD ran a full campaign. | 2026-09-01 · **3rd campaign** | Saf |
| **B4** | **Nobody is assigned to film on the night.** **A filmer exists: @hilly.tse** — he shot the 09-12 post and has never been asked. | The transition-clip ceiling stays untouched — [[genre-fluid-transition-clip]]. Now also blocks the Chippy trade: her own two best posts ever are someone else's footage of her set. | 2026-09-07 · **2nd campaign** | Saf |

> **The pattern worth naming.** Every blocker here is cheap. None is a content problem. Two
> campaigns running, what shipped was whatever needed one person and a phone, and what died needed
> a new account or a written script. That is not laziness — it is the real constraint, and plans
> get sorted by friction because of it — [[idea-to-execution-kill-resistance]].

> ### 🔴 Said out loud, not buried: B1 and B2 have survived three campaigns.
> The rule in [[_system/skills/campaign-loop/SKILL|campaign-loop]] is that a blocker surviving
> three campaigns gets said to him directly, not left in a table. **This is that.** B1 is five
> minutes. B2 is one number in a bio. Between them they have cost the campus mechanic two
> untested campaigns, and ~509 followers who arrived with no way to reach them.
> **Campaign 3 opens with both still open, four days before a night that needs 170 more tickets.**
> If campaign 3's workflow predictions come back 5/5 correct again, the honest conclusion is that
> content strategy is not the bottleneck, and this skill should stop producing plans until the
> setup work is done.

---

## How to add a row

When a campaign opens, add it with `❌ not scored` and the event date. Fill the rest at scoring
time. **Never delete a row** — the ledger is the calibration history, and a campaign that was
never scored is itself a finding worth keeping visible.

## Related
[[projects/event-content/README]] · [[ecosystem-baselines]] · [[_system/skills/campaign-loop/SKILL|campaign-loop]] ·
[[content-feedback-loop]] · [[campus-reach-mechanics]] · [[spoken-hook-formula]] ·
[[calendar-handoff-hook]] · [[genre-fluid-transition-clip]]
