---
title: STREAMLINE — System Spec v1 (for Fable 5)
type: build-spec
status: ready-for-fable-review
created: 2026-07-12
tags: [streamline/system, spec, fable, build-brief]
---

# STREAMLINE — Agentic Life-OS · System Spec v1

> [!ABSTRACT] For Fable 5 — what to do with this document
> This is a build brief for a personal agentic OS built as a **local Obsidian (markdown) vault**. Your job, in order:
> 1. **Review & harden** this spec — flag gaps, risks, better patterns.
> 2. **Produce the executive master-plan** for the **Phase 1 core OS** and orchestrate **sub-agents** to build it.
> 3. **Produce the master-plan for the Phase 3 money module** (both candidate methods below) *now, while available*, incl. an LLM-Council review — even though it's built later.
> Build execution can be delegated to sub-agents / later Claude sessions; **your scarce value is the planning + orchestration.** Everything must stay plain markdown + portable `SKILL.md` folders so any skill-capable model can run it — not just Claude.

Home base vault: `Documents/obsidian/streamline/`. Constraint: work only within `/obsidian` and `/claude`.

---

## 1. Who this is for (context)

Sathvik — 3rd-yr Electrical Engineering, McMaster (Hamilton, ON). DJ (**@streamlinesaf**), founder (**STRMLINE**), researcher (bioimpedance/TinyML). Systems thinker who maps **control theory onto life** (error/integral/derivative; magnitude vs phase; self-reinforcing exponentials). **Superpower:** transferring frameworks across domains (DJing ↔ control theory ↔ business). **Failure mode:** elite capture, weak downstream — over-collects, under-executes; shiny-object overwhelm. ADHD; needs an *external executive function*, not another inbox. Two passion streams are the attention filter:
- **Stream 1** — in-person events, music, community, world-building (MacTechNHouse/UKG, DJ brand, STRMLINE).
- **Stream 2** — efficient, responsible AI; control/feedback systems; research acceleration. Thesis: *"offset the environmental cost of AI using AI."*

---

## 2. Design principles (non-negotiable)

1. **External executive function.** The system catches decisions and runs them; user executes, does not administer.
2. **ADHD-durable** (research-backed): usable when depleted · external cues not willpower · **built-in forgiveness** — skipped items re-queue, never guilt. Build ONE support at a time where follow-through fails; add the next only once the prior runs effortlessly.
3. **Passion-gated.** Nothing enters the active set unless it feeds Stream 1 or 2. 24-hour hold on algorithm-induced enthusiasm.
4. **Live stakes or it dies.** Rituals anchor to real, in-flight projects (proven by the `mcrae` logs).
5. **Multipotentialite ecosystem, not "finish one thing."** Streams feed each other; the weekly review is an *ecosystem-balance* check — no stream starves.
6. **Model-agnostic / File-Over-AI.** Plain markdown + portable skills. Any model can point at the vault and work. Automation wiring (connectors, scheduled tasks) is Cowork-side; knowledge + skills stay portable.
7. **Layered context = token efficiency.** Always-load a tiny `Me.md` snapshot; pull deep `memory/` files only on demand. Context grows in depth, not cost-per-call.
8. **The September test.** Every feature must justify itself at ~15 min/day under a full final-year course load.
9. **Compounding loop.** Nightly writes back; weekly distills; monthly consolidates. The system knows more each week.

---

## 3. ARMS architecture + folder structure

Backbone = **ARMS**: **A**pplications · **R**outines · **M**emory · **S**kills ("the graph is only 30%" — routines/memory/skills/apps are what operate it). Maps 1:1 to Nate Herk's Four Cs.

```
streamline/
  00–06 …            # the Spine (constitution, today, goals, streams, principles, context, open-loops) — keep
  daily/             # free-form daily dump + nightly log  [human-facing]
  inbox/             # capture, processed nightly
  projects/          # one folder per live project [human-facing]
    bioimpedance/  streamlinesaf/  mactechnhouse/  strmline/  dropshipping/  dj-automation/
    <each>: README.md · log.md · inbox/ · refs/ · CLAUDE.md
  memory/            # ARMS: MEMORY — the knowledge base (see §4)
  _system/
    Me.md            # always-loaded identity/state snapshot (layered-context core)
    Vault-Map.md     # what lives where (for any model)
    Skills-Map.md    # what skills exist + when to use them
    applications/    # ARMS: APPLICATIONS — connector config (Outlook, socials, etc.)
    routines/        # ARMS: ROUTINES — scheduled-task definitions + run-times
    skills/          # ARMS: SKILLS — the portable SKILL.md suite (§5)
    sources/         # preserved originals: Blueprint, PromptToGiveClaude, thought-dump, video notes, this spec
    onboarding/      # Phase-2 mission-onboarding state files (resumable)
  _archive/          # old vaults imported untouched (academia, musiclifevisions, mcrae ref)
```

---

## 4. Memory layer — the knowledge base (Option A)

Top level mirrors the attention filter so cross-domain notes stay one graph-hop apart:

```
memory/
  stream-1-events-music-world/   djing/ · mactechnhouse-ukg/ · brand-and-content/
  stream-2-efficient-ai/         control-systems-to-life/ · research/ · automation-systems/
  frameworks-and-philosophy/     # the resurfacing pool: Naval, Cal Newport, affirmations, ADHD design, manifestation
  money-and-opportunities/       # the pool the money engine reads/writes (incl. Phase-3 research)
```
Shallow folders; heavy `[[wikilinks]]` + a few Map-of-Content notes. Graph/visual = **deferred polish** (user likes it, doesn't need it to function).

**Seed = migration (first-class build step, not afterthought).** The KB starts *full*. One pass lifts *signal* (frameworks, recurring people, decisions, ideas) from the old vaults into `memory/`, leaving originals untouched in `_archive/`. Content Plan (Claude project) migrates into `projects/`. Source material: `academia` (DJ ideas, EE/systems, elamien research, business/tech systems incl. dropshipping+warehouse automation, mactechnhouse, writing, grand content plan), `musiclifevisions` (crates, constraints, DJ AI tools), `mcrae` (kept as the "rituals stick with live stakes" exemplar).

---

## 5. Skills & Routines (the operating suite)

Author in `_system/skills/`. Reconfigurable in plain English (say it in the dump; an agent rewrites the config/skill — no manual edits).

| Skill | Does | Cadence |
|---|---|---|
| `/prepare-day` | Morning brief: 1–3 needle-movers from goals + project next-actions + recent dumps + known deadlines + Outlook (read-only) soft time-blocks; **+ one contextual philosophy card** (§7). Load-aware: on light days suggests a long-wanted backburner task; if skipped it re-queues. | scheduled AM + on-demand |
| `/review-day` | Nightly: ingest free-form dump → auto-create/update notes (literal + bigger-picture insight) → append log → **changelog recap as file cards**. | scheduled PM + on-demand |
| `/remind` | Pull frameworks/philosophies relevant to what you're facing right now. | on-demand |
| `/money-opportunity-search` | Weekly scheduled scan → ranked shortlist (max 3) scored vs your assets + passion-fit, each with the smallest first test. Aggressive/deep variant on-demand. | weekly + on-demand |
| `/content …` (suite) | Content Engine (§8): `/hook`, trend/ROI research, brand-scale planning, low-motivation auto-draft. | on-demand + low-motivation auto |
| `/tech-radar` | Self-update: weekly digest of AI/tool/model developments relevant to the system + user's interests. Low-noise. | weekly + on-demand |
| `/unblock` | Short-term roadblock help: name the block → smallest next physical action + relevant framework. | on-demand |
| `/weekly-review` | Ecosystem-balance check across streams + re-rank active set. | weekly |
| `/monthly-health-check` | Consolidate memory, merge dupes, prune stale, verify links (self-maintenance loop). | monthly |
| `/onboard` | Phase-2 mission onboarding, checkpointed & resumable (§10). | Phase 2 |

Default autonomy posture (set by the money-engine decision, inherited by tech-radar & content): **runs automatically, surfaces only when genuinely matched — low noise; hard cap of one live money bet at a time.**

---

## 6. The daily loop (bidirectional)

- **OUT (Claude→you):** today's 1–3 tasks + contextual philosophy card (+ occasional random resurfacing).
- **IN (you→Claude):** free-form brain dump — how frameworks landed, thoughts, new ideas/add-ons. Phone: text-yourself → sweep into the dump EOD (Obsidian Sync/iCloud on the daily note). Optional structured prompts, never forced.
- **PROCESS:** auto-file into `memory/`, `projects/`, `06 — Open Loops`; capture literal note + extracted insight.
- **RECAP:** changelog of every change, as file cards.
Quick-capture note: Microsoft Lists/To-Do are **not** cleanly connectable; Outlook calendar **is** (Microsoft 365 connector, read/search). Todoist available if a real connected inbox is ever wanted.

---

## 7. Reminder / Resurfacing engine

Woven into `/prepare-day` + on-demand `/remind`. **Contextual** card matched to the day's mission + occasional **spaced/random** resurfacing from `memory/frameworks-and-philosophy/`. Rides the existing ritual (low-noise), genuinely relevant, with serendipity. This directly serves the user's stated top principle: *"REMIND me of key philosophies/frameworks I forget."* Both engine and user intuition improve as the KB grows.

---

## 8. Content Engine (social suite)

A *suite*, not one tool. Source real skills from an existing social-media skills repo during build; adapt to the KB.
- **`/hook` (on-demand):** drop an authentic talking-point idea → instant data-backed **spoken + visual hook** so the user optimizes fast without overthinking, staying authentic. User keeps practicing unscripted delivery; tool sharpens framing (human + AI intuition, both compounding).
- **Performance-learning loop:** ingest what's working globally, in-niche, and **specifically for the user** (engagement, new followers) → suggestions get more "you" over time. *Needs a social-analytics connector — Fable to check availability (IG/TikTok/YouTube); degrade gracefully to manual metrics if none.*
- **Trend/ROI research** + **brand-scale planning** (data-driven + guru-driven + KB-driven), plugging into the existing Content Plan work.
- **Low-motivation autonomous mode:** on flat weeks, auto-draft low-effort posts from trending formats + ideas already vaulted from daily dumps, so presence never goes dark. Drafts only — **never auto-posts**; authenticity is the product.

---

## 9. Money module (Phase 3) — master-plan brief for Fable

> [!IMPORTANT] Fable: master-plan this NOW (both methods), build in Phase 3.
> Target: a **steady** ~$1.5–3k/mo side income, **as autonomous as possible** (user will give input but more-autonomous is better), token-efficient, ≤ $100–200 startup budget, **must pass the passion-gate**, and **no in-content digital-product-pushing** for now. Use the **LLM Council** to pressure-test autonomy + kinks before any spend. Hard cap: one live bet at a time.

**Reality baseline (industry ranges, not guarantees, not financial advice):** no method is passive from day one; expect 2–6 months active work before semi-hands-off; month-12 income ≈ month-2 × 10.

**Method 1 — AI-agent / niche micro-tool (FIRST priority).** Build one tool/agent solving a specific pain, monthly subscription/license. Most autonomous (90%+ margin after build), most durable, token-efficient once live, **overlaps Stream 2 + the "build EE softwares" goal → passes the passion-gate.** Fable-ideal. Master-plan must include: vertical/pain selection, MVP scope, pricing, distribution, and the smallest validation test.

**Method 2 — Google-Ads dropshipping (SECOND, gated on "only if heavily autonomous").** Fastest cash; reliable high-intent channel (Shopping/PMax). But not passive early (ads, support, product testing), lowest passion-fit. Master-plan must prove how far it can be automated (AutoDS-style + AI creative) before recommending; if it can't clear a high autonomy bar, shelve it.

Council deliverable: ranked recommendation vs the parameters above → user approves before spend.

---

## 10. Build plan (3 phases) + Fable orchestration

**Phase 1 — Build the vehicle (core OS).** Scaffold ARMS structure + 3 maps; migrate/seed KB from old vaults; write the skill suite; wire Outlook read-only; stand up scheduled routines. **Activate rituals ONE at a time**, starting with `/prepare-day`. *Fable: master-plan + orchestrate sub-agents; execution delegable.*

**Phase 2 — Load the destination ("mission onboarding").** *After* the OS exists, grill the user on each ambition (DJ growth, EE-software builds, research, income, life-upkeep) to populate the **control mission** — the setpoint the weekly review regulates toward. **Must be checkpointed & resumable:** each ambition writes its own `_system/onboarding/<ambition>.md` the moment it's done; if the user steps away and returns days later, `/onboard` reads state and continues exactly where it left off. Nothing collapses mid-stream.

**Phase 3 — Money module.** Build the Fable-designed money method (§9). Reads from the populated KB + mission data.

> [!TIP] Because Fable time is scarce: front-load Fable's *planning*. Have it master-plan Phase 1 **and** the Phase 3 money module (both methods) in this window; sub-agents/later sessions execute. Mission onboarding (Phase 2) can begin with the money-module plan as its first step if desired.

---

## 11. Token cost + plan recommendation

Consumer plans (verify current gating; some sources list Cowork/Claude Code as Max-tier): **Pro $20/mo · Max 5× $100 · Max 20× $200.** On subscriptions the binding constraint is the **weekly usage limit**, not $/token; Cowork's agentic multi-step loops + Claude-Code building burn allowance fast.
- **Daily rituals** (`/prepare-day` + `/review-day`) with layered context ≈ tens of thousands of tokens/day — light.
- **Weekly spikes** (`/weekly-review`, `/money-opportunity-search`, `/tech-radar`) + any **Claude-Code build sessions** are the real draw.
- **Recommendation:** start on **Pro** for the spine + morning ritual; once nightly auto-filing + money/tech engines + Code building are live, expect to need **Max 5× ($100)**. A money module netting even $1.5k/mo covers Max ~15×.

---

## 12. Decisions locked (v1)

Unified single vault · ARMS backbone · Memory = two-streams (Option A) · dropshipping = time-boxed creative experiment, Phase 3, gated on autonomy · build scope = scaffold+migrate in one pass, rituals one at a time · daily loop = bidirectional free-form auto-file + recap · tasks = vault-internal + Outlook read-only + load-aware backlog · capture = text-self→dump · operating surface = Cowork runtime + Claude Code workshop · reminder = brief-woven + `/remind` · content = full suite with learning loop, drafts-only · money = AI-agent first + dropshipping-if-autonomous, LLM-Council review · model-agnostic markdown · onboarding = resumable/checkpointed.

**Open for Fable to decide/close:** exact routine run-times; social-analytics connector availability; vertical/pain for the AI-agent; final plan tier after real usage; graph/visual polish (later).

---

## 13. Sources (preserved)

**Videos analysed:** Nick Milo *AI OS / File-Over-AI* (jbHB-rzKBAs) · JB Russell *Stop Learning Obsidian / kepano skills* (40GPEEj3ijg) · Systems Made Better *Karpathy KB + health-check* (ib74sLgjIBM) · Austin Marchese *Karpathy 3-layer method* (7zZy1QTvokM) · Nate Herk *Four Cs* (8QQ_INxAhRs) · **Jay E / RoboNuggets *ARMS* (VoKiKvgpk78)** · Romas Ecom *AI dropshipping* (pLiG1TGymoc) · Mark Tilbury *dropshipping RAW* (rhuYy9LP72M).
**User source notes:** `Life-OS Blueprint`, `systems thought dump`, `to life`, `04 — Principles`, `Transcripts for YT videos`, `PromptToGiveClaude` (built the `obsidian-power-user` skill). See `SYSTEM REDESIGN — Session 1 (resume here).md` for full decision history.
**Research folded in:** ADHD externalization (usable-when-depleted / external cues / forgiveness) · multipotentialite ecosystem model · contextual+spaced resurfacing · 2026 autonomous-income method ranges · Claude plan pricing.
