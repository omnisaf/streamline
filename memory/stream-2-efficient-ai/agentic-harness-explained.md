---
title: What an agentic harness actually is
type: knowledge
status: living
created: 2026-08-12
source: asked in daily/2026-07-28 dump
tags: [streamline/system, ai, agents, fundamentals]
---

# What an agentic harness actually is

*Asked on [[daily/2026-07-28|07-28]]: "want to learn more about what an agentic harness actually is."*

## The short version

The **model** is a function: text in, text out. It has no memory, no hands, no loop. A **harness** is everything wrapped around that function to turn it into something that gets work done.

Claude Code is a harness. So is STREAMLINE, one layer up.

## What the wrapper actually supplies

| Piece | What it does | Where he's already seen it |
|---|---|---|
| **The loop** | Call model → it requests a tool → run the tool → feed the result back → repeat until done | every multi-step session in the terminal |
| **Tools** | Read, Write, Bash, web fetch — the model's hands. It can only affect what the harness exposes | how the vault gets edited at all |
| **Context assembly** | Deciding what text goes into each call — system prompt, files, prior turns | `CLAUDE.md` + `Me.md` loading every boot |
| **Permissions** | What runs freely vs. what needs a human yes | the approval prompts |
| **Persistence** | Anything that survives the session ending | `memory/`, `daily/`, the vault itself |

Strip the harness and the same model can only talk. The harness is what converts a text predictor into an agent.

## Why this is the right frame for STREAMLINE

**The model is fixed. The harness is the design surface.** Opus 5 is identical for him and for anyone else — the leverage is entirely in what gets loaded, what tools exist, and what gets written back.

Which reframes the whole vault: he is not "using AI," he is **building a harness.** The skills are tools. The router pattern is context assembly. The one-live-bet cap in [[LEDGER]] is a permission rule. `review-day` is persistence.

Two direct consequences:

1. **Context assembly is the whole ballgame.** The [[claude-code-context-economics|stateless-API tax]] means every token in context is re-paid every turn. Harness quality ≈ how little you can load while still answering well. The layered `Me.md` → `Vault-Map` → on-demand-`memory/` design is exactly this, and it is why global skill symlinks were a real leak, not a cosmetic one.
2. **This is transferable, and it is the actual asset.** Every monetizable "autonomous AI pipeline" in [[OPPORTUNITY POOL]] is a harness-design problem — loop, tools, context, persistence. He has been building one by hand for a month. That's the rep, and it is why "the pipeline doesn't have to be a passion" ([[DECISION BRIEF]]) has real substance: *harness-building is the skill; the domain is the excuse to practise it.*

## Update 2026-08-19 — his own version of the frame

He arrived at the same picture from the use side, and his framing is sharper than the one above
because it names what compounds:

> "I have all my projects within the system, i work on them and store progress and ideas and resources for each project there. when starting each project, the system has a number of tools (plugins, skills, ect) and context (me, my connections and experience, my frameworks and philosophies) it can use to help me work on a given project; if when working on that project we need to install tools or provide context or information that can be useful for other projects in the future (for example we learn some stuff about social media that can be used for other marketing projects, we install a sick instagram scraping tool), that is also added to the system."
>
> "currently streamline does partly function like this, i wonder to what extent though"
>
> — *daily/2026-08-19 dump, verbatim*

**The honest answer to his question, in one line each:**

- **Projects hold their own work** — ✅ built. `projects/*/inbox/` + `log.md`, per [[store-info-where-work-happens]].
- **Shared context available to every project** — ✅ built. `Me.md` → `memory/` router → the card deck.
- **Skills as reusable capability** — ✅ built, 16 of them, self-describing.
- **A tool acquired during project A becoming available to project B** — ❌ **not built.** There is no
  registry of installed tools/plugins/MCP servers, so an Instagram scraper installed for MACD is
  invisible to the next marketing project. This is the one real gap in his model, and it is the
  same shape as [[curated-toolkit-resurfacing]] — store the tool, resurface it on cue — applied to
  *tooling* rather than to frameworks.

Full question parked with a trigger in [[§ Open Loops]].

Related: [[claude-code-context-economics]] · [[streamline-ingestion-model]] · [[streamline-scoping-and-access]] · [[control-systems-model-of-life]]
