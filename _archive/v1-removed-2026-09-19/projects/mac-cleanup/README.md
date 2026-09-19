---
title: Mac cleanup & archive — reclaiming disk space
type: project
status: active
created: 2026-08-02
tags: [project, maintenance, storage, archive]
---

# Mac cleanup & archive

**What it is:** an ongoing pass to organize and clear space on the MacBook after months of
accumulation. Not a one-shot — a sequence of bounded, one-domain-at-a-time sweeps.

**Method that works (established 2026-08-02):** for each domain —
1. Measure first (`du -sh`), don't guess where the weight is.
2. Separate **irreplaceable** from **regenerable**. Extract the irreplaceable into a small archive.
3. **Verify the archive** (checksums / test-restore) *before* deleting anything.
4. Delete the bulk. Write a `REBUILD.md` so the loss is reversible in principle.

This mirrors his own control-systems instinct: measure the error before actuating.

## Next action
**Downloads folder (~37 GB)** — the biggest remaining single target.

## Backlog (in size order)
- [ ] **Downloads — 37 GB.** Highest value/effort ratio. Expect installers, duplicates, and a
      minority of things worth keeping.
- [ ] **Music — 82 GB.** The largest single domain, but *careful*: DJ library, likely irreplaceable
      and tied to [[crate-philosophy]] / crates. Needs a different approach than "delete" — dedupe, external
      drive, and a crate-structure decision he has been putting off. Do **not** treat as cleanup;
      treat as library curation.
- [ ] **Movies — 61 GB.** Unreviewed. Likely includes vlog/content raw footage — check against
      @omnisaf / @streamlinesaf content needs before touching.
- [ ] Library — 59 GB. Mostly system/app data; low-yield and risky. Leave for last, if ever.

## Log

### 2026-08-02 — ESP32 / McRae embedded work · **~9 GB reclaimed** (54 → 63 GB free)
Cleared `~/esp` toolchains (ESP-IDF v5.3.3 + v5.4.2), `~/vscode_espidf` (the `aladin` project tree),
and `~/door_sensor_2`.

- Preserved everything authored by him into **`~/Documents/academics/mcrae-esp-archive/`** (155 MB): all
  project source, patches of his edits to Espressif's SDK, the full 14-commit git history as a
  verified bundle, and a `REBUILD.md`.
- Verified by checksum + a test-clone of the bundle **before** deleting.
- **Discovery:** the work had been pushed to `github.com/lumentra/aladin` (company repo), but he can
  no longer access it — so the local archive is now the **only surviving copy**. Deliberately kept
  local, not republished, since it is McRae/Lumentra proprietary work.
- Knowledge lifted into [[mcrae-circadian-lighting-project]] and [[experience-ledger]].
- Desktop cleared of the two finished `.c` files (`esp_zb_switch.c`, `esp_zb_switch-1.c`) — verified
  identical to the archive copies, then removed. `DRAFT_1.c` left in place (0 bytes, empty).
  `~/esp/esp-idf-lib` (14 MB) also left.
- **Gotcha:** the archive was moved from `~/Documents/` into `~/Documents/academics/` mid-session,
  which briefly looked like data loss. All path references were updated. If it moves again, grep the
  vault + auto-memory for `mcrae-esp-archive` and fix the paths.

**Note:** archive intentionally lives in `~/Documents`, **not** in this vault — 4,900 C source files
would bloat Obsidian's index for zero retrieval value. The vault holds the *knowledge*; the disk
holds the *artifacts*.
