---
title: capstone — log
type: project-log
status: living
created: 2026-09-11
tags: [project/capstone, log]
---

# capstone — log

## 2026-09-11 — project opened, idea bank built
Read three past-project lists (2021, 2022, 2023-24 — ~129 projects total), copied into `refs/`.
Wrote [[projects/capstone/refs/past-projects-teardown|the teardown]]: eleven crowded lanes,
five empty ones. Cross-matched the empty lanes against his own skills and idea notes and produced
[[projects/capstone/idea-bank|idea-bank]] — nine candidates in three tiers.

Headline finding: **live-event / stage / lighting technology appears zero times in three years**,
and it is the one lane where he holds every advantage at once — control theory, embedded, a venue,
a crew and a paying contact. His own note for it already existed: [[ai-lighting-control-system]].

Second finding: **no ADHD or behavioural-health project in three years either**, which is exactly
where [[bfrb-adhd-stim-detection]] sits.

**Next action:** take the top three to the group meeting.

## 2026-09-17 — course rules pulled from Avenue
Downloaded the 4OI6A outlines (now in [[projects/fall-2026/4OI6A-design/README|4OI6A-design]]).
Three facts change this project:
1. **You are in Group 2, 5 members.** Groups locked Sep 18.
2. **Proposal due Sun Sep 27** (15%) + presentation Sep 28–Oct 8 (5%). Fall term is 45% of the year.
3. **Module rule:** each member owns one *technical* module. "Hardware", "software", "GUI",
   "front-end", "back-end", "testing", "integration" are banned as module names. The idea-bank
   splits for ideas 1–3 were renamed to fit.

What the group actually picked on Sep 11 is not recorded here yet.

**Next action:** write down the group's chosen idea, then draft the 5 modules and who owns each.

## 2026-09-17 — he owns the idea and the lead (from the term grill)
His words: *"the idea is primarily mine so i need to lock in the hardest and do some deep work with claude fleshing the idea out and planning out how to lead the team through it for the entire year."*
- **Self-set deadline: proposal done by Thu Sep 24** (official: Sun Sep 27). Keeps Sat Sep 26 free for the Resonnce hyperpop night.
- Needs one deep-work session with Claude: flesh out the idea + a year-long plan for leading the team.

**Which idea (2026-09-17):** lighting, but not exactly the version in the idea bank —
> lighting type project is probably what we'll go with, but my idea is slightly different than what you suggested, need to sit and work with claude on that

So the idea bank's idea 1 is the *neighbourhood*, not the spec. Next session: get his actual version out of his head first, in his words, before any module planning.


## 2026-09-20 — decision record moved to GitHub
Wayfinder installed and wired to a **separate private repo**: `omnisaf/capstone-4oi6a`
(`~/Documents/academics/capstone-4oi6a`). The map and every decision ticket live as GitHub
issues so the group can read them without any tooling. Labels created:
`wayfinder:map` · `research` · `prototype` · `grilling` · `task`.

The vault repo was deliberately **not** used — it holds his whole personal life and
groupmates would get all of it.

**Next action:** run `/wayfinder` from `~/Documents/academics/capstone-4oi6a` and give it the
lighting idea in his own words. Get the idea out of his head first; module planning comes after.

## 2026-09-24 — map charted on GitHub
Ran `/wayfinder` on [[projects/capstone/Proposing Idea|Proposing Idea]]. The map is live at
`github.com/omnisaf/capstone-4oi6a/issues/1` (pinned). His idea is pinned verbatim as issue #2 so the
group can read the full scope — the Sep 24 draft proposal only covers mic → FFT → LED strip.

- **Destination:** a spec the group agrees on — baseline vs stretch, five modules + owners + data
  between them, who it helps, a dated plan to Apr 7. The proposal is written *from* it.
- **10 tickets.** 4 research tickets sent to agents. Critical path: baseline → modules → group
  sign-off (Fri lab 2:30) → Gantt (Mo) → write.
- Sketch moved from vault root to `refs/idea-sketch-2026-09-23.pdf`.
- **Not merged into `fall-2026/4OI6A-design`.** The capstone runs to April; `fall-2026` closes Dec 23.
  The course folder keeps the rules; this folder keeps the project. Both already link to each other.

All 4 research tickets answered and closed the same day (existing products, DMX path, DJ-gear data,
citation bank). Rig fixture is almost certainly a Betopper LPC1818 — mode photo added to the rig ticket.

**Next action:** in `~/Documents/academics/capstone-4oi6a`, run `/wayfinder` on "What must work by April (baseline), and what is stretch?" (issue #8).

## 2026-09-26 — baseline ticket closed
Worked "What must work by April (baseline), and what is stretch?" (issue #8) with Sathvik. Closed.

- **Baseline:** mic-only beat show inside a plug-in platform, plus DJ controls over MIDI as one layer on top. His word for it: **superposition**. Dec 10 = simple UI + DMX at Resonnce + baseline + first MIDI layer test. Expo = live mini rig + Resonnce video.
- **Stretch** is a set, not a list. The open nuances went to the map's fog.
- Draft five-module proposal posted on issue #10 (modules 3–5: rhythm/tempo, superposition engine, ML). Not decided yet.

**Next action:** read the module draft on github.com/omnisaf/capstone-4oi6a/issues/10, then send it to the group for the Sep 27 report.

## 2026-09-27 — report sections, module 4, figures
- Reviewed the intro (II.2–3). Framing is right; part 3 misses the superposition gap. Abstract still pitches genre → colour via ML.
- Wrote II.(5)+(6) merged, II.(7), and his module *Superposition of Inputs and Latency Optimization*, with lettered sources [a]–[y]. → [[drafts/proposal-sections-2026-09-27]]
- 7 figures (SVG + PNG) in `drafts/figures/`. Rebuild with `python3 make_figs.py && ./render.sh`.
- Non-baseline features are now called **add-ons** (not "stretch").
- ESP preset box idea parked → [[idea-esp-preset-box]]. Laptop is the host.

**Next action:** paste the two blocks into the report, drop in Figure 1, and send the review notes to the group.
- (later) v2 of the sections file: II.(1) added, module 4 cut to ~630 words with general math, plain walkthrough added, all sources re-lettered [a]–[w] in reading order. Motivation slide (2-min script in speaker notes): https://claude.ai/artifact/1wPCkxMuJVKh4bKyAMpUFr

## 2026-10-08 — Oct 30 prototype day backlogged
- Halloween event Oct 30 (he runs the 2nd secret stage) = mini prototype day: 2 Resonnce heads (or 2 rented), laptop → DMX, line-in from the mixer, song-to-colour presets. → [[idea-oct30-prototype-day]]
- To do, not started: revisit tickets and Wayfinder, map the full-year plan, find a clearer way to explain it to the group. Added to [[§ Next]] loop 10, item 5.
