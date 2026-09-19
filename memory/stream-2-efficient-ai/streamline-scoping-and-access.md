---
title: STREAMLINE scoping and access — how the vault loads, and where
type: memory
source: session 2026-08-02 (terminal, from ~/)
created: 2026-08-02
tags: [stream-2, streamline-meta, claude-code, config, architecture]
---

# STREAMLINE scoping and access

What loads where, after the 2026-08-02 scoping pass. Written because the answer was previously "partly global, partly not," and that ambiguity was costing tokens.

## The three mechanisms (they are separate — don't conflate them)

**1. Vault brain — folder-scoped.** There is **no global `CLAUDE.md`** on the machine (neither `~/.claude/CLAUDE.md` nor `~/CLAUDE.md` exists). Boot instructions live at the vault root and load **only when the working directory is inside the vault**. So `Me.md`, `Now.md`, and the `memory/INDEX.md` router are absent from an ordinary terminal session at `~/`. This is correct and intended.

**2. Skills — now project-scoped (changed 2026-08-02).** Previously all 13 were symlinked into `~/.claude/skills/`, making their descriptions load in *every* session machine-wide. Now symlinked into `<vault>/.claude/skills/` instead, pointing at the real folders in `_system/skills/`. They appear in the picker inside the vault and nowhere else. Real skill folders never moved — only symlinks changed.

**3. Claude Code auto-memory — separate system, not STREAMLINE.** Lives at `~/.claude/projects/-Users-sathvikchandrasekaran/memory/` and is keyed to the **home directory as the "project."** This is why a plain terminal session at `~/` still knows about Lab 6 and the vault's existence. ~370 bytes; negligible. Worth knowing it exists so it isn't mistaken for the vault working globally.

## Access

`~/streamline` → symlink to `~/Documents/obsidian/streamline`.

**Symlinked, not moved** — deliberately, so Obsidian's vault path stays intact. Claude Code still opens at `~/` by default with none of the vault loaded; `cd ~/streamline` enters the system. One command in, zero overhead out.

## Terminal vs. the desktop app — his question, 2026-08-13

> "i run streamline with claude code in the terminal sometimes and sometimes in the claude code desktop app; just randomly based on feel, both are cool to use. i know theoretically it should make no difference, right"

**Right. Switch freely.** They're the same Claude Code with two front ends. The thing that decides what loads is the **working directory**, not which window it's in — so a desktop-app session opened on the vault folder and a terminal session after `cd ~/streamline` boot identically: same `CLAUDE.md`, same `Me.md` and `Now.md`, same project-scoped skills from `<vault>/.claude/skills/`.

One thing that could have broken this and doesn't: the `~/streamline` symlink resolves to the real path before anything is keyed off it. Checked 2026-08-14 — `~/.claude/projects/` holds one vault entry (`-Users-...-Documents-obsidian-streamline`) and no separate symlink-path entry, so both routes in land in the same session history and the same auto-memory. Nothing is silently forked in two.

What *does* differ is only the surface: the desktop app remembers which folder it opened and manages sessions visually; a terminal starts wherever you are, which at `~/` means **none of the vault is loaded** — the failure mode described above. If a session seems to have forgotten the whole system, that's the cause, and `pwd` shows it in one command.

## The design principle this encodes

The vault is a **hub, not a universe** (per `INTERFACES.md`). Default sessions should be clean; the knowledge base is opted *into*, not carried everywhere. Any future global symlink, hook, or root `CLAUDE.md` re-breaks this — the tax is invisible at the time and paid on every turn forever after.

Cost mechanics behind that reasoning: [[claude-code-context-economics]].
