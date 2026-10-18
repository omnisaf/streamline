---
title: event-content — log
type: project-log
created: 2026-09-15
---

# Log

## 2026-09-15 — parent project created, two campaigns folded in, the gate built

**Trigger.** His ask: turn the engagement-strategist role into a reusable skill, and put
Groundworks and MAC'D ATTACK under one `event-content` parent with shared context and past
campaign data, so that every new campaign starts by checking the last one's results.

**What was already there.** [[_system/skills/campaign-loop/SKILL|campaign-loop]] existed
(created 09-07) and already held the role, Mode A (plan) and Mode B (score). The role capture was
done. **What was missing was the structure and the gate.**

**Structural change — done under the CLAUDE.md protocol.**
1. Grepped the blast radius: ~25 path-style wikilinks across 16 files, no hardcoded paths in `.py`,
   nothing in `vault-lock.json`.
2. Moved `projects/groundworks-sept5` and `projects/macd-attack-sept12` →
   `projects/event-content/campaigns/`, and rewrote every reference in the same pass.
3. `check_links.py` clean → `--update-lock`.

*(One note: `daily/2026-08-29.md` had two path-style links to the old location. The append-only
rule and the structural rule collide there; the structural rule is the more specific instruction
for a move, so the links were repaired. No logged content was touched.)*

**Built.**
- [[projects/event-content/README]] — the hub: clients, standing brief, where things live, how to open a campaign.
- [[campaign-ledger]] — **the gate.** One row per campaign with a Scored column, the
  cross-campaign prediction scoreboard, and the four blockers that have survived every postmortem.
- [[ecosystem-baselines]] — followers + median plays per account, dated, append-only. Two blocks
  so far (09-01, 09-07). Shows MACD **+261 followers (+12.7%)** across the Groundworks campaign.

**Skill upgraded.** New **Step −1 — THE GATE**: read the ledger before anything else, and if the
newest campaign is unscored and its event has passed, score it *before* planning the new one.
Paths repointed to the new structure. Mode A now writes a ledger row on open; Mode B now closes
the row, appends fresh baselines, and re-dates any blocker that survived.

**Surfaced, not fixed:** [[campaigns/macd-attack-sept12/README|macd-attack-sept12]] is
**unscored and overdue** — its `metrics/` folder is empty and
[[campaigns/macd-attack-sept12/predictions|predictions.md]] says `scored-on: 2026-09-14`. Eleven
predictions (7 content, 4 workflow) are sitting unfilled. The gate now blocks the next campaign
until this is done.

**Next action:** run `/campaign-loop` to score MAC'D ATTACK.

## 2026-09-15 — campaign 2 scored, campaign 3 opened

**Gate.** [[campaign-ledger]] had macd-attack-sept12 sitting `❌ not scored` with its event passed.
Scored it first, then opened the new one, in one run.

**Campaign 2 result.** Peak **31,165 = 9.4x** MACD's median. 1 hit · 2 partial · 0 miss ·
**4 never tested**. Workflow predictions **4 for 4** for the second campaign running.
The winner has **no spoken words in it** — frames pulled, it is raw packed-floor footage plus a
text line opening *"McMaster…"*. That reverses a corollary in [[spoken-hook-formula]].
Full read: [[campaigns/macd-attack-sept12/postmortem|postmortem]].

**Campaign 3 opened.** [[campaigns/resonnce-chippy-hoco/README|resonnce-chippy-hoco]] — Chippy
Nonstop at Resonnce, hoco night, 30 tickets sold against a 200 target, 4 days out.
Biggest findings: **the date is wrong on his own accounts** (18th vs 19th), **@youngteesh is on the
bill and is named nowhere in the promo**, and **@chippyxnonstop has 101,847 followers** whose own
best-performing format is someone else's footage of her set.

**Memory tuned:** [[spoken-hook-formula]] · [[calendar-handoff-hook]] · [[campus-reach-mechanics]] ·
[[content-feedback-loop]] · [[genre-fluid-transition-clip]].
**Ledger:** campaign 2 closed, campaign 3 row added, all four blockers re-dated, B1/B2 escalated to
a named call-out at three campaigns. **Baselines:** 2026-09-15 block appended.

## 2026-09-20 — campaign 4 opened: HyperRes

Hyperpop night at Resonnce, **Saturday 2026-09-26**, $10 door. @omnisaf · Kezselo · DJ Snowfake.
Folder, his brief (verbatim), poster, IG caption and hyperpop-wording research are in
[[campaigns/hyperres-sept26/README|hyperres-sept26]]. Ledger row 4 added.
