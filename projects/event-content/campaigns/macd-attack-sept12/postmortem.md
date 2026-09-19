---
title: MAC'D ATTACK (Sept 12) — postmortem
type: postmortem
status: closed
created: 2026-09-15
scored-on: 2026-09-15
tags: [project/macd-attack-sept12, stream-1, campaign, calibration]
---

# Postmortem — MAC'D ATTACK, 2026-09-12

Scored 2026-09-15 (T+3, one day late — the gate in [[projects/event-content/campaign-ledger|campaign-ledger]]
caught it). Data: `metrics/2026-09-15.json`, 60 posts across 6 accounts, ScrapeCreators.

**Baseline used: the 2026-09-07 block** — @macdentertainment median **3,313**, @omnisaf median
**2,376**. Hit = >3x (9,939). Fail = <0.5x (1,657).

---

## Scoreboard

| Date | Post | Plays | vs. MACD median | Comments |
|---|---|---|---|---|
| 09-07 | Video poster (erin) | 3,709 | 1.12x | 19 |
| 09-08 | **thirdeye February proof** | **31,165** | **9.4x** ⭐ | 9 |
| 09-09 | Groundworks → Mac'd bridge | 3,585 | 1.08x | 2 |
| 09-11 | Supercrawl handoff (spoken) | 7,829 | 2.36x | 4 |
| 09-12 | Day-of skate clip | 2,960 | 0.89x | 5 |

**Campaign total: 49,248 plays across 5 posts. Followers 2,313 → 2,561 = +248 (+10.7%) in 8 days.**
Second consecutive campaign with double-digit follower growth and no owned channel to catch it.

**His own verdict, and it is the right one:** *"the number of views and followers the event promo
got did not quite translate 100% into sales conversion."*

---

## The winner, looked at properly

**`DdCKPfQx_kI` — 31,165 plays, 9.4x median, second-best MACD post ever.**

Transcript pulled. **There are no spoken words in it.** The full transcript is `"Oh oh oh, oh, oh,
oh, oh, oh."` — that is the music.

Frames pulled (`yt-dlp` + `ffmpeg`, 17.0s, 9 frames). What it actually is:

| Time | What is on screen |
|---|---|
| 0–3s | Raw phone footage of a **packed, dark, red-lit room**, hands up, CDJs glowing. White text: *"McMaster… this is what happened last time we threw a party with our girl Sara (DJ Thirdeye) btw…"* |
| ~8s | Same footage running. *"Saturday Sept 12th MAC'D ATTACK @ Resonnce, 32 Hess St S"* |
| ~16s | *"She's back after an unreal summer in Toronto (playing like 1000 gigs)…"* + *"LOCK IN FOR SUPERCRAWL NIGHT 😮‍💨"* |

No cuts. No colour. No face. No voice. **Footage that already existed, plus text.**

### What this corrects

[[spoken-hook-formula]] says *"a person talking beats text-on-clip, on this ecosystem, every time."*
**That is now wrong for MACD.** Measured, same account, four days apart:

| | Post | Opens with | Shows | Result |
|---|---|---|---|---|
| Campaign 1 winner | spoken, 60,518 | *"McMaster Welcome Week ends this Friday…"* | a packed room | **18.3x** |
| Campaign 2 winner | **text only**, 31,165 | *"McMaster… this is what happened last time…"* | a packed room | **9.4x** |
| Campaign 2 handoff | spoken, 7,829 | *"Oh, hey McMaster, you're going to Supercrawl…"* | the **empty** venue, *"a little bit messy right now"* | 2.36x |

All three open by addressing McMaster. **Speech is not the variable.** Two things separate the
9x posts from the 2.4x post:

1. **The room is full on screen.** The 2.36x post shows an empty venue and apologises for the mess.
2. **The thing being borrowed belongs to the viewer.** Welcome Week is theirs. A night they heard
   about is theirs. **Supercrawl is not a McMaster calendar** — it is a city arts festival.

---

## Prediction table

| # | Post | Predicted | Actual | Verdict |
|---|---|---|---|---|
| 0 | Transition clip | >3x, outside chance of 100k+ | never shot — no footage, nobody filming | ⬜ **NEVER TESTED** (blocker B4) |
| 1 | Supercrawl handoff | >3x (>10,000) | **7,829 = 2.36x** | ⚠️ **PARTIAL MISS** — see below |
| 2 | Campus TikTok | >20,000 or the thesis is wrong | never posted — **no TikTok account** | ⬜ **NEVER TESTED** (blocker B1, 3rd campaign) |
| 3 | thirdeye story, on @omnisaf | 1–3x omnisaf (2,400–7,000) | posted on **MACD** instead: **31,165 = 9.4x** | ⚠️ **PARTIAL** — prediction wrong, call was right |
| 4 | Club callout, street version | >3x or dead; >40 comments | never shot | ⬜ **NEVER SHOT** |
| 5 | Re-cut of the winner in 48h | 50–90% of original | never done | ⬜ **NEVER TESTED** (3rd campaign) |
| 6 | Video poster | 1–3x (3,300–10,000) | **3,709 = 1.12x** | ✅ **HIT** — in band, low end |

**1 hit · 2 partial · 0 miss · 4 never tested.** Four of seven predictions could not be scored
because the post was never made. That is the same ratio as campaign 1.

### Workflow predictions — 4 for 4, second campaign running

| # | Prediction | Verdict |
|---|---|---|
| W1 | P1 (TikTok) will not get done | ✅ **CORRECT** — still no account |
| W2 | Lowest-friction ships, highest-effort dies | ✅ **CORRECT** — all 3 dead posts needed a new account, a shoot, or a script |
| W3 | The re-cut rule will be skipped | ✅ **CORRECT** |
| W4 | Nobody will film unless one named person is given the job | ✅ **CORRECT** — *but* the 09-12 post is credited *"video by the goat @hilly.tse"*. **A filmer exists.** He has simply never been assigned. |

---

## Lessons, ranked by what they change

**L1 — Show the room full.** Both 9x+ posts on this account show a packed, dark, red-lit floor.
The 2.36x post shows an empty venue. This costs nothing and is now the first check on any promo
edit. → [[spoken-hook-formula]]

**L2 — The handoff has to borrow a *campus* calendar, not a city one.** Welcome Week → 17.8x.
Supercrawl → 2.36x. Same account, same speaker, same venue, eight days apart. The mechanism is
not "borrow a crowd", it is **"borrow a date your target already owns."** → [[calendar-handoff-hook]]

**L3 — Proof of a past night is a format, not a caption.** Old footage + a text line naming a real
person and a real night did 9.4x with zero new shooting. The cheapest high-performing asset
available, and there is a backlog of it sitting on phones. → [[spoken-hook-formula]]

**L4 — @omnisaf is a dormant asset.** It posted nothing between 09-04 and 09-15 while MACD ran a
full campaign. 736 followers, median 2,386. Every prediction written for it goes untested by
default.

**L5 — Views are not the product and he said so first.** +248 followers, 49,248 plays, and his own
read is that tickets under-converted. The gap between reach and sale is **B2** — no owned channel,
no capture, no way to reach the 248. Proven in-niche receipt from this week's pull:
**@techtonik.co, 536,636 plays / 5,145 shares**, caption reads *"TEXT 'TECH' TO (201)502-6128 FOR
MONTHLY EVENT UPDATES"*. A Toronto warehouse-party account is doing the exact thing that is open
in this ledger.

---

## Still open across campaigns

All four blockers survived. **B1 and B2 are now in their third campaign.** Re-dated in
[[projects/event-content/campaign-ledger|campaign-ledger]]. B4 gains a name: **@hilly.tse**.

## Memory files changed by this postmortem
[[spoken-hook-formula]] · [[calendar-handoff-hook]] · [[campus-reach-mechanics]] ·
[[content-feedback-loop]]

## Related
[[projects/event-content/campaigns/macd-attack-sept12/predictions|predictions]] ·
[[projects/event-content/campaigns/resonnce-chippy-hoco/README|next campaign]] ·
[[projects/event-content/shared/ecosystem-baselines|ecosystem-baselines]]
