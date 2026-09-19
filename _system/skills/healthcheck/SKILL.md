---
name: healthcheck
title: healthcheck
type: skill
status: active
created: 2026-08-02
description: Verifies the vault's internal wiring — that every file a skill depends on still exists, every [[wikilink]] resolves, and no load-bearing file has been moved. Catches silent structural breakage.
when-to-use: >-
  ALWAYS after moving, renaming, archiving or deleting anything in the vault root,
  _system/, or memory/ — including changes the user asked for. Also on demand
  ("check the vault", "/healthcheck", "did I break anything?"), and automatically
  at the end of /review-day.
cadence: after every structural change + nightly via /review-day
reads:
  - _system/check_links.py
  - _system/vault-lock.json
writes:
  - _system/vault-lock.json
tags: [streamline/system, skill, integrity, maintenance]
---

# /healthcheck — does the vault still hold together?

> **The failure this exists to prevent.** On 2026-08-02 the spine files (`02`, `03`,
> `04`, `06`) were moved into `_archive/` as "old build". They were not old — 12 of
> 13 skills read them by bare filename, including `prepare-day` and `review-day`.
> Skills skip `_archive/`, so every one of those skills was silently broken. Nothing
> errored. Nothing warned. It was found by accident, weeks later.
>
> Markdown has no compiler. This script is the compiler.

## Run it

```bash
python3 _system/check_links.py           # full report
python3 _system/check_links.py --quiet   # problems only
```

Exit code `0` = clean, `1` = problems. Takes well under a second.

## What it checks

| # | Check | Catches |
|---|---|---|
| 1 | **Skill deps** — every `reads:`/`writes:` path in every `SKILL.md` | a skill pointing at a file that isn't there |
| 2 | **Wikilinks** — every `[[link]]` in every note | broken links from renames |
| 3 | **Code paths** — every `".md"` literal in `_system/**/*.py` | `generate.py` hardcodes `§ Open Loops.md` |
| 4 | **Back-refs** — `required-by:` on load-bearing files, both directions | documentation drifting out of sync with reality |
| 5 | **Lock drift** — anything in `vault-lock.json` that vanished | **the move/rename/archive accident** |

Check 5 is the important one. Checks 1–4 cannot tell "this file was never created
yet" from "this file was just deleted" — both are simply absent. The lockfile
records the known-good state, so a dependency that *used to* exist and now doesn't
is unambiguous drift. It also reports where the file went.

## The contract

1. **Run it after any structural change.** Moving, renaming, archiving, deleting —
   in the vault root, `_system/`, or `memory/`. This applies to changes the user
   asked for: "move X to Y" is exactly how the original breakage happened.
2. **Fix what it reports before you finish the turn.** A `LOCK DRIFT` line names
   the file and where it went — either move it back, or update every reference
   (grep for the old name, including `.py` files) and then re-bless.
3. **Re-bless only after verifying.** Once the new structure is correct *and the
   checker is clean apart from the intentional change*:
   ```bash
   python3 _system/check_links.py --update-lock
   ```
   Never run `--update-lock` to make a red report go away. That silences the alarm
   instead of fixing the fault — it is the one genuinely dangerous move here.
4. **Report to the user in one line.** `"Vault integrity OK (26 deps, 537 links)"`
   or the specific breakage. Don't paste the whole report unless something failed.

## Renaming a load-bearing file — the safe sequence

Skills reference files by **bare filename**, so a rename must be atomic:

1. `grep -rn "old name" --include="*.md" --include="*.py" .` — see the true blast radius (exclude `_archive/`).
2. Update every reference **first**, then rename the file.
3. Update `required-by:` in the renamed file's frontmatter if the skill set changed.
4. Run the checker. Expect it to be clean except `LOCK DRIFT` for the intentional rename.
5. `--update-lock` to bless.

`_archive/` is deliberately excluded — it is a frozen snapshot of the old build and
its stale references are correct as history.

## Notes
- **Teaching page:** `_system/docs/how-streamline-works.html` explains the whole incident and this
  system's design from scratch, for someone who has never seen the vault. Point people there
  rather than re-explaining.
- Stdlib only, no dependencies — same constraint as `_system/dashboard/generate.py`.
- "Pending" lines (`ℹ️`) are informational: files a skill will create on first run
  (`CONTROL MISSION.md`, `projects/streamlinesaf/PLAN.md`). They do not fail the check.
- Load-bearing files carry `load-bearing: true` + `required-by:` in frontmatter, so
  opening one tells you what depends on it. The checker keeps that list honest.
