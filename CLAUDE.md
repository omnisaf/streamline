# STREAMLINE vault — boot instructions (any model, any session)

This vault is Sathvik's agentic life-OS. Before doing anything else:

1. **Load `_system/Me.md`** — the always-loaded identity/state snapshot. It is the only file you load by default; pull `memory/` files on demand only (layered context = token efficiency).
2. **Consult `_system/Vault-Map.md`** for what lives where, and `_system/Skills-Map.md` for available skills and when to use them.
3. **Skills live in `_system/skills/<name>/SKILL.md`** — portable, self-describing. Follow a skill's own frontmatter contract for what it reads/writes.

## Write conventions
- Plain markdown, YAML frontmatter (`title`, `type`, `status`, `created`, `tags`), `[[wikilinks]]` between notes.
- `daily/` is append-only. `_system/Me.md` changes only via human-approved profile deltas. Never write outside the folders a skill declares.
- Built-in forgiveness: skipped items re-queue without comment; empty days are logged as rest, never guilt.
- Content drafts are never auto-posted. Money skills read `memory/money-and-opportunities/LEDGER.md` first; hard cap one live bet. **Reading it is silent work — never report LEDGER state to him unless it blocked something or real money moved.**
- Reconfiguration is conversational: user states a change in the daily dump; a session rewrites the relevant skill/config.

## ⚠️ Capture voice — non-negotiable

**Never rewrite his ideas into AI prose.** Ideas, frameworks, concepts, opinions,
realizations get stored **verbatim** in a `>` quote block. Your job is (1) sorting
it into the right file — new or existing — and (2) writing short, plain scaffolding
*around* the quote: title, `source:`, one line on when it applies, `Related:` links.

- Allowed edits inside a quote: spelling · lazy grammar · trimming with `[…]`. Nothing else.
- Free to rewrite: tasks, status, project logistics, `## Log`, `## Changelog`.
- Unsure which? Treat it as an idea and quote it.
- Agent prose never goes inside the quote block.

Paraphrase becomes the source the next time a session reads it, so the loss compounds
every pass and always reads fine. Full rule + note shape: [[streamline-ingestion-model]]
· [[model-collapse-recursive-training]].

## ⚠️ Structural changes — non-negotiable

The four `§ …` files in the vault root are the **spine**. Skills reference them, and each
other's inputs, by **bare filename** — there is no compiler, so a moved or renamed file
breaks skills *silently*. This has already happened once (2026-08-02: the spine was archived
as "old build", quietly breaking 12 of 13 skills, including both daily rituals).

**Before** moving, renaming, archiving or deleting anything in the vault root, `_system/`, or
`memory/` — including when the user asks for it:

1. `grep -rn "<old name>" --include="*.md" --include="*.py" .` (exclude `_archive/`) — see the real blast radius. **Check `.py` files too**: `_system/dashboard/generate.py` hardcodes spine paths.
2. Update every reference **and** rename in the same pass. Never one without the other.
3. `python3 _system/check_links.py` — must be clean. See [[_system/skills/healthcheck/SKILL|healthcheck]].
4. `python3 _system/check_links.py --update-lock` **only** once verified correct.
   Never run `--update-lock` to make a red report go away.

Files marked `load-bearing: true` in frontmatter list what depends on them in `required-by:`.
The checker keeps that list honest in both directions. `_archive/` is a frozen snapshot — its
stale references are correct as history and are deliberately not scanned.

Source of truth for the build: `MASTER PLAN v1.md` · original brief: `SYSTEM SPEC v1 — for Fable 5.md`.
