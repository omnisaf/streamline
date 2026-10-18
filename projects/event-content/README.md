---
title: event-content
type: project
status: active
created: 2026-09-15
tags: [project/event-content, stream-1, campaign, parent, standing]
---

# event-content — the standing home for every event promo campaign

**This project does not die.** Individual campaigns inside it do.

Before this existed, each campaign was a flat folder in `projects/` with its own death date. That
worked, but it meant the *next* campaign started by re-reading the last one's postmortem by hand,
and nobody could see at a glance whether the last one had even been scored. Two campaigns in, the
same three blockers were still open and nothing was holding them.

This folder is the thing that holds them.

## The rule that makes it work

> **A new campaign does not open until the previous one is scored.**

[[campaign-ledger]] is the gate. It has one row per campaign and a **Scored** column.
[[_system/skills/campaign-loop/SKILL|campaign-loop]] reads it first, every run, before any planning.
If the last row says `❌ not scored` and its event date has passed, the skill scores that campaign
**before** it plans the new one. No exceptions — a plan built on unscored evidence is a guess
wearing a suit.

## What lives where

| Thing | Lives in | Lifespan |
|---|---|---|
| The gate + cross-campaign scoreboard | [[campaign-ledger]] | forever |
| Account followers + median plays, dated | [[ecosystem-baselines]] | forever, appended each pull |
| One campaign's plan, predictions, metrics, postmortem | `campaigns/<name>/` | dies after scoring |
| **Durable learning — what actually works** | `memory/stream-1-events-music-world/brand-and-content/` | forever |

**The split that matters:** campaigns are disposable, the *calibration* is not. A campaign folder
holds what happened. A memory file holds what it taught. A postmortem that changes no memory file
has not closed the loop.

## The campaigns

| Campaign | Event | Status |
|---|---|---|
| [[campaigns/groundworks-sept5/README\|groundworks-sept5]] | 2026-09-05 | ✅ scored 09-07 — 58,900 peak, 17.8x median |
| [[campaigns/macd-attack-sept12/README\|macd-attack-sept12]] | 2026-09-12 | ✅ scored 09-15 — 31,165 peak, 9.4x median |
| [[campaigns/resonnce-chippy-hoco/README\|resonnce-chippy-hoco]] | 2026-09-19 | scores 09-21 |
| [[campaigns/hyperres-sept26/README\|hyperres-sept26]] | 2026-09-26 | open — caption ready |

Full rows, predictions and verdicts: [[campaign-ledger]].

## The clients

`@macdentertainment` · `@dialdentertainment` · `@omnisaf`
Shared ecosystem: `@itsresonnce` · `@mactechnhouse` · `@dropspotvtg` · `@groundworksfestival`

**The standing brief:** reach **McMaster students**, and Hamilton people who are into arts, dance
music, or events worth leaving the house for. Cracking McMaster is the hard part and the main one.

**The line nobody crosses:** no idea that requires him to become someone he is not. Underground,
community-first, systems-brained, no hype voice — [[brand-voice-and-scene]].

## How to run it

```
/campaign-loop
```

The skill decides the mode from the ledger. Open a new campaign, score a finished one, or sharpen
ideas mid-flight — it reads the state and picks. Full contract:
[[_system/skills/campaign-loop/SKILL|campaign-loop]].

## Opening a new campaign

1. `mkdir -p projects/event-content/campaigns/<name>/{inbox,refs,metrics}`
2. Put his raw video ideas in `inbox/` — **verbatim, his words**.
3. Add the row to [[campaign-ledger]].
4. Run `/campaign-loop`. It will score the previous campaign first if that is still open.

## Related
[[campaign-ledger]] · [[ecosystem-baselines]] · [[_system/skills/campaign-loop/SKILL|campaign-loop]] ·
[[content-feedback-loop]] · [[campus-reach-mechanics]] · [[spoken-hook-formula]] ·
[[calendar-handoff-hook]] · [[genre-fluid-transition-clip]] · [[brand-voice-and-scene]] ·
[[creator-recruitment-playbook]] · [[entertain-educate-sell]] · [[Tool-Registry]] ·
[[_system/content-watchlist]] · [[§ Next]]
