---
title: Set-edit pipeline — St Patty's + the Tunnels, multi-angle
type: project-inbox
status: open
source: daily/2026-08-13 dump
created: 2026-08-14
tags: [streamlinesaf, editing, davinci, premiere, djing, vacation-goal]
---

# Set-edit pipeline — full-set edits, multi-angle

His stated vacation goal, 2026-08-13:

> "one thing i wanted to get done on this vacation was to get 2 sets of mine edited and posted in full; st pattys, and the tunnels."

This is priority 3 of [[india-build-2026-08]] ("ship one creative thing"). Two sets, but **St Patty's is the one with a known asset list** — do that one first and let the Tunnels inherit whatever process works.

## Assets — St Patty's

| Source | What it is |
|---|---|
| Set recording | the audio. This is the spine everything else syncs to. |
| DJI angle 1 | full-length footage |
| DJI angle 2 | full-length footage |
| Videographer clips | short clips from ~3 different people, not continuous |

Two continuous angles plus scattered handheld coverage, over one continuous audio track.

**Assets for the Tunnels are unlisted.** Worth writing down before starting — the shape of that edit depends entirely on whether there are two continuous angles or just clips.

## The editor question — Premiere is out

> "i have premiere pro until sept 25th but my premiere pro is broken, i tried reinstalling once but yeah when i try opening it it just says the program is damaged. either way it would be nice to get used to davinci resolve and never have to deal with adobe again"

So: paid until Sept 25, doesn't launch, one reinstall already failed, and he doesn't want to go back to Adobe regardless. Treat Premiere as **gone**, not as a fallback.

**This changes the Premiere-cancellation sequencing in [[§ Open Loops]].** That item said: export the clip bank as individual reels *first*, then cancel, because cancelling first turns a five-minute export into a re-subscribe. That reasoning assumed Premiere still opens. It doesn't — so the export has to happen in Resolve either way, and **the cancellation is no longer blocked by anything except confirming it's still billing.** See [[existing-clip-bank]].

## What he's asking Claude to do

> "if claude is able to just build somewhat of a structure of alligning all the clips with the audio onto the timeline, i could then go through it and just choose which clip i want on screen throughout based on my preference at any given moment in the set."

The instinct is right and the division of labour is exactly right: **machine does assembly, he does taste.** Picking which angle is on screen at minute 34 is the part only he can do and the part he'll enjoy; syncing forty clips to a board recording is the part that kills the project before it starts.

## The honest answer: Resolve already does this, free

Before writing any automation — **DaVinci Resolve's Media Pool has "Create Multicam Clip Using… Sound"**, which syncs multiple angles by matching audio waveforms, and it's in the free version. That is precisely the described job. You point it at the two DJI angles, the videographer clips and the board recording; it lays them onto one multicam clip aligned in time; you then scrub the set and cut between angles live, on the fly, with a single keystroke per switch.

So the realistic first session is **learn one Resolve feature**, not build a tool.

Two caveats worth knowing before the install finishes:

- **Waveform sync needs audio on every clip.** The DJI files and videographer phone clips will have room audio, which is enough to match against the board recording even though it sounds nothing like it. Any clip recorded silent won't auto-sync and has to be dropped in by hand.
- **The board recording will not be the same length as the footage.** Cameras start and stop; the recorder ran through. Expect gaps, and expect at least one clip that sync gets wrong and needs nudging.

**Where scripting genuinely helps, if it's still wanted after that:** Resolve exposes a Python API, so a script can do the boring prep — inventory the files, rename them by source and timestamp, import and bin them, or lay a rough timeline. That's a real option, but it's downstream of finding out whether the built-in sync already solved the problem. Building it first is [[optimization-anxiety]] with a camera pointed at it.

## Suggested first session (bounded)

1. Download the Resolve installer **on real wifi** — it's several GB, and mobile data is a stated constraint.
2. Gather all St Patty's media into one folder. Confirm what actually exists and that nothing's corrupted.
3. Import → select everything → **Create Multicam Clip Using Sound**.
4. Look at it. Does it line up? That's the whole first session — stop there.

Cutting the set is session two. The point of stopping at step 4 is that it answers whether this project takes two hours or twenty, and the period plan already flags this as **the item most likely to eat eight hours and produce nothing postable**.

## Cheaper thing that ships first

A full set edit is a big rock. The clip bank ([[existing-clip-bank]]) is already a list of short, individually postable moments — including the St Patty's fuck-up clip and the Dropspot clip. Exporting those in Resolve is the same install, a fraction of the work, and it's what actually feeds daily posting. Do it as part of session one while learning the interface.

Related: [[existing-clip-bank]] · [[india-build-2026-08]] · [[§ Open Loops]] · [[entertain-educate-sell]]
