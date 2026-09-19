---
title: Music production learning — external workspace pointer
type: memory
source: teach-me skill workspace at ~/Music/Learning/ (set up 2026-08-02)
created: 2026-08-02
tags: [stream-1, music, production, learning, ableton, pointer, external]
---

# Music production learning — where it lives

**The workspace is outside the vault: `~/Music/Learning/`**

Deliberate. The lessons are self-contained HTML, which Obsidian can't render as notes — they'd be inert attachments polluting the graph. The vault holds the router; the workspace holds the material. Same split as `_archive/` (full sources) → `memory/` (lifted signal).

Read the workspace directly when a session needs it. Nothing is mirrored in — one copy, no drift.

## What's in there

Produced by the **`/teach-me`** skill (installed at `~/.claude/skills/teach-me/`; it's [mattpocock's `/teach`](https://github.com/mattpocock/skills/tree/main/skills/productivity/teach), renamed).

- `MISSION.md` — *why* he's learning this. Grounds every lesson. Read this first.
- `learning-records/NNNN-*.md` — **the progress record.** What he's actually absorbed, insight by insight. Load these to answer "where is he at?" or to pitch the next thing at the right level (zone of proximal development).
- `lessons/*.html` — interactive lessons, one tightly-scoped thing each.
- `reference/*.html` — cheat sheets, built to print well.
- `RESOURCES.md` — vetted external sources the teaching is grounded in.
- `NOTES.md` — working notes + preferences.

## One workspace, all music learning

Ableton, Serum, mixing, sound design — **all of it shares this one directory**, on purpose. The learning-records are how the skill calculates what to teach next; separate directories per tool would make each new masterclass start amnesiac, unaware of what the last one covered. Shared `MISSION.md`, compounding records.

## The mission, in short

Years of FL Studio fluency (trap, soul sampling, layered drums, EQ/space, sound selection) that **hasn't transferred to Ableton**. The gap is workflow friction, not musical knowledge. Current work: UKG / speed garage / electro **dubs and edits** — drag in a track, stem-separate, add own drums, bassline, details, melodies.

Known pain points as of 2026-08-02:
- Drawing/designing MIDI is frustrating — **can't audition notes** (clicking a note makes no sound; only hears things by drawing then pressing play). This is the load-bearing blocker.
- Swapping drum sounds *after* audio patterns are laid out on the timeline (not in MIDI).
- Dubs of clean modern tracks (e.g. tempo-shifting a melodic techno track up to 4x4 UKG, making added drums/bass mesh with the original).
- Dubs of **old soul records** — off-grid drums, unknown original BPM: warp settings, following the original structure, building around it while pulling it into time.
- Wants: Ableton's automatic/smart features (MIDI extraction from audio, groove extraction, key detection + scale locking), built-in effects and automation.

## Gear + library on disk (grounds any lesson)

`~/Music/Ableton/`
- **`UKG Attitude` by Killsam & Bee Marie** (User Library) — the UKG palette. Kick/snare/clap/hat/rimshot one-shots, drum + top loops, fills, bass synth loops *and* one-shots, chopped vocals, hooks, phrases, risers, sweeps, glitches.
- **`Armaku ElektroPunk`** (Aydan Packs) — bass loops labelled BPM *and* key (140 F#min, 130 C# Hungarian min, 120 Ebmin, 150 C#min…), plus Drums / FX / Melodic.
- **`Hardgroove-Techno`**, **`garage`** (Aydan Packs) · **`Hard Groove Techno by Blackwarp`**
- Factory Packs: Beat Tools, Build and Drop, Drive and Glow, Drum Essentials, Glitch and Wash, Skitter and Step, Inspired by Nature
- Loose amen breaks: 140 D min, 148 F min
- `User Library/Grooves` is **empty** — relevant, since extracted grooves land there.
- Max 9 present (`~/Documents/Max 9`)

Serum presets/packs exist and are the likely subject of a future masterclass.

## Open question (his, 2026-08-14) — isolator vs EQ mode on the channel EQs

> "need to sit and think about / debate and do a little research on isolator vs eq mode when mixing knob EQs, there's some nuance to this discussion i think, but given i do different styles of unique mixing, could be useful for me to understand more"

Seed of the technical distinction so a future session (or the DJ grill below) starts warm, not cold:

- **EQ mode** — turning a band down *attenuates* it (a limited cut, often around −26 dB max). The frequency thins but never fully disappears. Good for gentle blends where both tracks share the low end for a while.
- **Isolator mode** — turning a band down *kills* it completely (full −∞, a true 3-band kill). Fully clockwise can also boost. Good for hard, clean swaps — yank all the bass out of track A the instant track B's bassline drops.

Why it's a real question for *him specifically*: he mixes in several distinct styles, and the two modes suit different ones — isolator for dramatic bassline swaps and cut-driven UKG/techno moves, EQ for smoother melodic blends. On many mixers (e.g. Pioneer DJM) this is a **utility/setup toggle**, so it's a per-set choice, not a fixed fact — which is exactly the nuance he's sensing.

**Where it goes:** no separate open loop — this is a natural question for the DJ deep-work grill ([[projects/dj-automation/inbox/dj-deep-work-plan|dj-deep-work-plan]], step 3 of the money sequence), or a 15-minute wifi read on its own. It touches his crate/mixing philosophy, so surfacing it inside that conversation compounds better than answering it in isolation.

## Related

[[music-history-ukg-essay]] (the UKG deep well) · [[crate-philosophy]] · [[track-selection-intuition]] · [[mactechnhouse-overview]] · [[ukg-content-series]] · [[INDEX]]
