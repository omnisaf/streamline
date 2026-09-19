---
title: memory/ README — the PKB constitution
type: readme
status: living
created: 2026-07-18
tags: [memory, readme, pkb, constitution, design]
---

# memory/ — the PKB constitution

This is Sathvik's personal knowledge base: the **M in ARMS**, loaded on demand. Its job is to give any Claude session *hyper-specific, niche context on him* — a personal assistant, not a generic chatbot — while **reducing token cost** through layered retrieval. Plain markdown + `[[wikilinks]]`, Obsidian-readable, model-agnostic, human-browsable on low-focus days.

## The structure (shallow, layered)
```
memory/
├── README.md            ← this file (the constitution)
├── INDEX.md             ← the router: tiny, load after Me.md
├── stream-1-events-music-world/   ← DJ · MTNH · brand · scene   (INDEX.md + brand-and-content/ djing/ mactechnhouse-ukg/)
├── stream-2-efficient-ai/         ← research · control-systems · automation · embedded   (INDEX.md + research/ control-systems-to-life/ automation-systems/)
├── frameworks-and-philosophy/     ← the resurfacing card deck   (INDEX.md + 18 atomic cards)   ⚠️ load-bearing path
└── money-and-opportunities/       ← the money engine's pool     (INDEX.md + LEDGER + methods + pool)   ⚠️ load-bearing path
```
- **Two locked top-level streams** (`stream-1…`, `stream-2…`) — a user decision; the attention filter. Everything nests under one stream, frameworks, or money.
- **Two load-bearing paths** — `frameworks-and-philosophy/` and `money-and-opportunities/` are read by skills at their literal paths. **Never move or rename them.** You may add notes inside freely.

## The retrieval contract (why this saves tokens)
**`_system/Me.md` (always-loaded) → `memory/INDEX.md` (router) → one domain `INDEX.md` (MOC) → one leaf note.** Four layers, each small. A session should almost never load more than one domain branch to answer a question. Raw source material is *not* here — it's distilled; originals sit immutable in `_archive/` and `projects/*/refs/`. Context grows in **depth without growing in cost per interaction.**

## Design rationale (research-backed, 2025–2026)
Adopted from current best practice for AI-traversable markdown knowledge bases:
- **Karpathy's LLM-Wiki method** → a tiny router (`CLAUDE.md`/`Me.md`) + a content-catalog `INDEX.md` with one line per note; wikilinks form the navigable graph; **compile knowledge once, keep it current** rather than re-deriving per query. Simple indexing beats embeddings at this scale (~dozens–hundreds of notes).
- **Maps of Content (Nick Milo / LYT)** → each domain gets a curated **INDEX/MOC** (kept lean, ~≤25 items) that creates intentional pathways, not an exhaustive dump. We use *one MOC per domain* (covering its subfolders) instead of one per subfolder — fewer, richer indexes = better layered retrieval and less token overhead.
- **Progressive summarization (Forte)** → notes are distilled signal ("why this matters" on each), not raw transcripts. The dead drafts and duplicates stayed behind in `_archive/`.
- **Layered / hierarchical agent memory (2026 agentic-memory research)** → the always-loaded snapshot + on-demand tiers is the token-efficiency core; load only the needed branch.
- **Lint / health-check as a first-class operation (Karpathy)** → structure is *maintained*, not frozen: `/monthly-health-check` is our "lint" pass (orphan links, stale claims, contradictions, drift).

## The evolution rule (this PKB is dynamic)
Structure **may and should change** as his life does — but only through governed channels, never silent drift:
1. **Additive by default.** New leaf notes and new framework cards can be added any time by a skill within its declared write scope (frontmatter + `[[wikilinks]]` + "why this matters" required).
2. **Structural changes** (new subfolder, split/merge a domain, rename) are **proposed, not unilateral** — surfaced as a `/monthly-health-check` proposal or a `/review-day` profile-delta, and applied only after human approval. The two locked streams and the two load-bearing paths are fixed points.
3. **When you add a note, update its domain INDEX** (one line + link) in the same pass. When you add a domain, update `INDEX.md` + this README.
4. `_system/Vault-Map.md` and `Skills-Map.md` are **generated views** — the orchestrator regenerates them; don't hand-edit.

## Note conventions
Frontmatter (`title`, `type`, `source`, `created`, `tags`) · `[[wikilinks]]` to related notes · a one-line **"why this matters"** where it isn't obvious · his voice (direct, systems-literate, lowercase-energy, no fluff).

See also: [[INDEX]] · [[MASTER PLAN v1]] · `_system/sources/MIGRATION BRIEF.md` (the spec this migration executed & superseded).
