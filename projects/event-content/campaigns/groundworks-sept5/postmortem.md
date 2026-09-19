---
title: groundworks-sept5 — postmortem (predicted vs actual)
type: project-postmortem
status: complete
created: 2026-09-07
tags: [project/groundworks-sept5, stream-1, campaign, calibration]
---

# Postmortem — what I predicted, what actually happened

**Data pulled 2026-09-07** with `_system/tools/pull_metrics.py` →
`projects/event-content/campaigns/groundworks-sept5/metrics/2026-09-07.json` (49 posts, 6 accounts).
Source of the predictions: [[video-ideas-review]] (written 2026-09-01, 4 days out).

> ⚠️ **Data caveat.** ScrapeCreators returns `like_count: 3` on several reels where likes are
> hidden. **Plays and comments are trustworthy. Likes are not.** Do not score on likes.

---

## The scoreboard

| Account | Baseline (median plays) | Campaign best | Multiple |
|---|---|---|---|
| **@macdentertainment** (2,313 followers) | 3,313 *(8 posts, June)* | **58,900** | **17.8x median · 3.2x best-ever · 25x followers** |
| **@omnisaf** (714 followers) | 2,376 *(10 posts, Jun–Aug)* | **7,514** | 3.2x median · 10.5x followers |

Every campaign post, in order:

| Date | Account | Plays | Comments | What it was |
|---|---|---|---|---|
| 09-02 | MACD | 3,497 | 29 | Giveaway — Ali to camera, tag-a-friend |
| 09-02 | MACD | **8,475** | 9 | Video poster, "WELCOME WEEK ENDS ON FRIDAY…" |
| 09-02 | @omnisaf | **7,514** | 16 | "3x the power next Saturday" — gear/CDJ post |
| 09-03 | MACD | **58,900** | 34 | ⭐ Talking video at the Cotton Factory |
| 09-04 | @omnisaf | 1,743 | 2 | 40hz sound system, night-before |
| 09-07 | MACD | 1,670 | 14 | Erin injury / poster-artist post |

For scale, the partner's own location reveal — the thing the whole plan was reverse-engineered
from — finished at **146,958** (was 95,762 on 09-01, so it kept climbing another 54%).

---

## The winner, transcribed

Pulled the real transcript of the 58,900 reel (`Dc0_l9OBfMl`):

> "**McMaster Welcome week ends this Friday, so we'd like to welcome you guys to Hamilton this
> Saturday.** We'll be hosting Groundworks Festival at this historic industrial location,
> transforming it into the Disco Desert and you won't recognize it when it's full of decor,
> three different stages, live art installations, and food vendors. […] This is a culmination of
> all the shows you guys have been showing up to for the last couple of years, and **honestly
> Hamilton deserves it.** […] What is my dad calling?"

**Four things are doing the work, and all four are checkable:**

1. **The school name is the first word, and it is attached to a calendar fact.** Not "come to our
   party" — "your week ends Friday, ours starts Saturday." Move 1 of [[spoken-hook-formula]],
   with the timing finding from [[campus-reach-mechanics]] welded onto it.
2. **A real person, at the real location, on a phone.** Confirmed again, 3rd time.
3. **"Honestly Hamilton deserves it"** — a claim that costs the speaker something (move 2), and
   it is city-defence, which this ecosystem rewards every single time.
4. **It ends badly.** The take runs on past the point and she says *"what is my dad calling?"*
   Nobody cut it. That is the polish finding, proven from the inside now, not borrowed.

---

## Prediction scoring

| # | What I predicted | Verdict | Evidence |
|---|---|---|---|
| 1 | **Welcome Week ends Sept 4, the day before the event — free leverage nobody has used** | ✅ **HIT, and it was the whole campaign** | The single line built on it produced 58,900. He named it back unprompted as one of the two things that mattered. |
| 2 | **DIALD's best video is just someone talking at the location** | ✅ **HIT** | The MACD winner is the same format, on a different account, at 17.8x their own median. He named this as the other thing that mattered. |
| 3 | **Polish is not the variable** | ✅ **HIT** | The winner is one unbroken phone take with a blown ending. |
| 4 | **City-defence is an engagement engine here** | ✅ HIT | "Hamilton deserves it" sits inside the winner. |
| 5 | **MVP 1 — TikTok, crowd clip + one text line + campus hashtag stack** | ⬜ **NEVER TESTED** | **@macdentertainment still has no TikTok account.** 0 videos, no profile. The 5-minute blocker flagged on 09-01 is still open on 09-07. |
| 6 | **MVP 2 — @omnisaf "4 years at Mac, never lived in Hamilton"** | ⬜ **NEVER SHOT** | @omnisaf's campaign post was a gear video instead. It still did 3.2x his median, so the account was warm — the story just was not told. |
| 7 | **Text-on-clip / moving posters are DIALD's worst format** | ⚠️ **PARTIAL MISS** | The MACD video poster did **8,475** — 2.6x their own median, and their #2 post of the campaign. On MACD's smaller account the poster format is not dead. |
| 8 | **Repetition is free; post 3+ variants** | ⚠️ Untested at volume | 4 posts in 6 days, no repeats of the winning format. **The winner was never run again.** |
| 9 | **Put an owned channel — number, link, Close Friends — on every caption** | ❌ **MISS, still open** | No SMS number, no link on any of the 4 posts. Third campaign in a row this has been flagged. Reach still dies with the event. |

**Score: 4 clean hits, 1 partial miss, 1 clean miss, 3 never tested.**

---

## The five lessons, ranked by what they change next time

**1. The hook is a handoff, not an invitation — and it generalises.**
"Your thing ends Friday, our thing is Saturday" borrows a crowd that is already assembled and
already has the date in their head. It works on any calendar the audience already lives by.
**Supercrawl is the next one, and it is bigger than Welcome Week.** → [[calendar-handoff-hook]]

**2. Format rank is account-relative, not absolute.**
On DIALD (7,821 followers) posters are the worst thing they make. On MACD (2,313) the poster did
2.6x median. Small accounts have not exhausted their own audience yet, so cheap formats still
have somewhere to go. **Stop ranking formats globally. Rank them against that account's median.**
This is a correction to [[spoken-hook-formula]], not a contradiction of it.

**3. The winner was posted once.**
Dropspot's evidence — same offer 5 times in 10 days, the last one biggest — was in the plan and
was not used. A 58,900 format that ran once is the largest single piece of money left on the
table in this campaign. **Rule: anything above 3x median gets re-cut and re-posted within 48h.**

**4. Two of the three plans died on one 5-minute blocker.**
No TikTok account → MVP 1 impossible → the entire campus-hashtag thesis is still a hypothesis.
The plan buried a hard prerequisite inside a recommendation. **Prerequisites now go on their own
line at the top of a plan, with an owner and a deadline, before any idea is described.**

**5. What gets shot is what is easiest to shoot, not what is best.**
The three things that shipped all needed one person, one phone, no script. The two that did not
ship needed a new account or a written script. That is not laziness, it is the honest constraint.
**Plans must be sorted by friction, not by predicted reach** — [[idea-to-execution-kill-resistance]].

---

## Still open after two campaigns
- **No owned channel.** No SMS list, no link-in-bio capture, no Close Friends ask. (Flagged 08-29, 09-01, 09-07.)
- **No MACD TikTok.** 5 minutes. Blocks the only proven campus-reach mechanic.
- **No @omnisaf origin-story video.** The script is written and sitting in [[video-ideas-review]] Part 5.

## Related
[[video-ideas-review]] · [[campus-reach-mechanics]] · [[spoken-hook-formula]] ·
[[calendar-handoff-hook]] · [[diald-groundworks-teardown]] · [[content-feedback-loop]] ·
[[projects/event-content/campaigns/macd-attack-sept12/README|macd-attack-sept12]]
