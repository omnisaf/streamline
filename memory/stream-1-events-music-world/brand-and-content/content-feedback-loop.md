---
title: The content feedback loop — how a suggestion gets graded
type: memory
status: living
created: 2026-09-07
source: Designed 2026-09-07 after the groundworks-sept5 postmortem showed that four days of research had produced predictions nobody had ever scored.
tags: [memory, stream-1, brand-and-content, system, method, reusable]
---

# The content feedback loop

**The problem, named on 2026-09-07:** the vault could research a campaign and write a plan. It
could not tell whether the plan had been right. Four days of research, nine predictions, and
until this file existed **nothing had ever pulled the numbers back in.** A recommendation engine
with no return path is a guessing engine with good manners.

This is the return path. It is a control loop, which is his own language for it
([[control-systems-model-of-life]]) — plan is the setpoint, the play counts are the sensor, the
memory files are the thing being tuned.

---

## The five steps

| Step | Who does it | Artifact |
|---|---|---|
| **1. Predict** | a planning session | `predictions.md` — every recommendation gets an expected tier **before** anything is posted |
| **2. Post** | him | the posts |
| **3. Pull** | `_system/tools/pull_metrics.py` | `metrics/<date>.json` — dated snapshot, own accounts + watchlist |
| **4. Score** | `/campaign-loop` | `postmortem.md` — hit / partial / miss / never-tested, per prediction |
| **5. Tune** | `/campaign-loop` | edits to *these* memory files, plus new ones |

Step 5 is the only step that matters long-term. **A postmortem that does not change a memory file
has not closed the loop.**

---

## The three rules that make the scoring honest

**1. Score against that account's own median, never against absolute plays.**
MACD's 8,475 is a success (2.6x their median). DIALD's 8,475 would be a failure. Ranking formats
globally produced a wrong call in the first campaign — posters were written off as DIALD's worst
format and then did 2.6x on MACD.

**2. "Never tested" is its own verdict, and it must be counted.**
In the first scored campaign, **3 of 9 predictions were never tested** because a five-minute
prerequisite was never done. Reporting those as misses hides a workflow problem behind a content
problem. They are different diseases.

**3. Likes are not data.** The API returns `like_count: 3` on reels where likes are hidden.
**Plays, comments and shares only.** Shares are the best signal that exists for event content —
a share is one person proposing the night to another.

---

## The watchlist is the control group

Own-account numbers alone cannot tell a good post from a good week. Every pull also grabs a fixed
set of outside accounts, so every result has something to sit against. Kept in
`_system/content-watchlist.md`. Rules: partners (DIALD), the ecosystem (Resonnce, Dropspot,
Jason), and **at least two proven outsiders whose format is being copied** — that is where the
next idea comes from, and it is the "external sources and specialists" input.

## What good looks like
- Anything above **3x that account's median** is a hit. Re-cut and re-post it within 48 hours.
  ([[diald-groundworks-teardown]]: same offer, 5 posts, 10 days, the last was the biggest.)
- Anything below **0.5x median** gets one retry with a different hook, then the format is retired
  for that account.
- One campaign is an anecdote. **A pattern needs the same call to survive two campaigns**, on two
  different accounts, before it gets written into a memory file as a rule.

## The metric this loop still does not measure — 2026-09-15

**Plays are the input. Tickets are the output. This loop only scores the input.**

His own read after campaign 2, unprompted: *"the number of views and followers the event promo got
did not quite translate 100% into sales conversion."* He is right, and the loop cannot tell him why,
because there is nothing between the post and the door.

Two campaigns: **+261 then +248 followers**, ~108,000 plays, and no way to reach a single one of
those ~509 people except by posting again. That is **B2** in [[projects/event-content/campaign-ledger|campaign-ledger]],
open since 2026-08-29.

**The receipt that it is solvable, from this week's pull:** @techtonik.co, a Toronto warehouse-party
account — **536,636 plays / 5,145 shares**, and the caption is
*"TEXT 'TECH' TO (201)502-6128 FOR MONTHLY EVENT UPDATES"*. Same niche, same scale of city, capture
built into the highest-performing post.

**Until an owned channel exists, every campaign starts from zero and this file scores reach it
cannot convert.** Add ticket count at open and at close to every campaign row — one number, typed
by hand, is enough to start.


## Related
[[campus-reach-mechanics]] · [[spoken-hook-formula]] · [[calendar-handoff-hook]] ·
[[control-systems-model-of-life]] · [[systems-improve-through-experimentation]] ·
[[Tool-Registry]] · [[derivative-thinking]]
