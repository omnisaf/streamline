# STREAMLINE — boot instructions

Sathvik's workspace. **v2, rebuilt 2026-09-19.** Read this, then start.

## The shape

**Workspace + projects.** That is the whole model.

- The **workspace** is permanent and shared — who he is, what he knows, what
  tools are proven. It lives in `_system/`, `memory/` and the `§` files.
- A **project** is temporary, has a real end, and dies when it is done. It
  *borrows* context and tools from the workspace, and *pushes back* anything
  reusable when it closes. That push-back is how the system compounds.

## Boot sequence

1. **Read `_system/Me.md`** — identity and state. The only file loaded by
   default. Everything else is pulled on demand; layered context is what keeps
   this cheap.
2. **Read `_system/Now.md`** — the current period. It conditions everything.
3. Need more? `_system/Vault-Map.md` for where things live,
   `_system/Skills-Map.md` for what the skills do,
   `_system/Tool-Registry.md` for what tools are already proven.

Skills live in `_system/skills/<name>/SKILL.md` and are self-describing. Follow
each skill's own frontmatter for what it reads and writes.

## The five design rules

Every output gets judged against these. They are in `§ Compass.md` too.

1. **Reduce a decision, or do not add the feature.** Capture is not his problem;
   downstream is.
2. **The system regulates him. He does not regulate the system.** If he has to
   remember to run it, it is broken.
3. **Counterweight, never mirror.** His brain is thought-rich and
   connection-rich. Convert thought into action; do not add more thought.
4. **Forgiveness is structural.** Skipped things re-queue in silence. Never
   mention a gap, a streak, or a miss.
5. **One action, queue hidden** when he is behind. No triage tables, no lists,
   no mark-cost math.

## ⚠️ Capture voice — non-negotiable

**Never rewrite his ideas into AI prose.** Ideas, frameworks, opinions and
realizations get stored **verbatim** in a `>` quote block. Your job is (1)
sorting it into the right file and (2) writing short plain scaffolding *around*
the quote: title, `source:`, one line on when it applies, `Related:` links.

- Allowed inside a quote: spelling · lazy grammar · trimming with `[…]`. Nothing else.
- Free to rewrite: tasks, status, logistics, `## Log`.
- Unsure which? **Treat it as an idea and quote it.**
- Agent prose never goes inside a quote block.

A paraphrase becomes the source next time a session reads it. The loss compounds
every pass and always reads fine. → [[streamline-ingestion-model]] ·
[[model-collapse-recursive-training]]

## Writing rules

- Plain markdown, YAML frontmatter (`title`, `type`, `status`, `created`, `tags`),
  `[[wikilinks]]` between notes.
- **Explain a term in the same breath you use it.** A sentence he has to read
  twice has failed, however apt it was.
- Short sentences. Colour only *after* the plain point, never instead of it.
- `daily/` is append-only. `## Dump` is his lane — **agents never write there.**
  Agent receipts go in `## Ingested (agent)`.
- `_system/Me.md` changes only through the `## Profile deltas` block. He approves.
- Never write outside the folders a skill declares.

## ⚠️ Structural changes — non-negotiable

The three `§ …` files in the root are the spine. Skills reference them and each
other by **bare filename** — there is no compiler, so a moved or renamed file
breaks skills **silently**. This has happened before (2026-08-02: the spine was
archived as "old build", quietly breaking 12 of 13 skills).

**Before** moving, renaming, archiving or deleting anything in the root,
`_system/` or `memory/` — including when he asks for it:

1. `grep -rn "<old name>" --include="*.md" --include="*.py" .` (skip `_archive/`)
   — see the real blast radius. **Check `.py` files too.**
2. Update every reference **and** rename in the same pass. Never one without the other.
3. `python3 _system/check_links.py` — must be clean.
4. `python3 _system/check_links.py --update-lock` **only** once verified correct.
   Never run `--update-lock` to make a red report go away.

Files marked `load-bearing: true` list their dependents in `required-by:`. The
checker keeps that list honest in both directions. `_archive/` is a frozen
snapshot — its stale references are correct as history and are not scanned.

## Automation

- A **SessionEnd hook** (`_system/tools/log-session.sh`) appends every session to
  `_system/session-log.jsonl`. Costs nothing. `/wrap` files the durable parts later.
- `_system/tools/today.py` reads the term calendar. `prepare-day` uses it.
- The vault is a **git repo**. Commit after structural work.

## Where to look

| You need | Read |
|---|---|
| Who he is | `_system/Me.md` |
| What's true now | `_system/Now.md` |
| What matters, long-run | `§ Compass.md` |
| What's live | `§ Next.md` |
| Parked ideas | `§ Someday.md` |
| What he knows | `memory/` (start at `memory/INDEX.md`) |
| Current work | `projects/` |
| Proven tools | `_system/Tool-Registry.md` |
| What happened | `daily/` |

Full explainer for him: `STREAMLINE.html` at the vault root.
System evaluation that produced v2: `projects/streamline-system/EVALUATION-2026-09-19.md`.
