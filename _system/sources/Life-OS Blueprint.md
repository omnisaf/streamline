# Life-OS Blueprint — Sathvik

*Design document, drafted 22 May 2026. This is both the plan for your modular, ADHD-optimized life operating system and the seed file of the system itself. When we build the home-base vault, this file moves in as `00 — Blueprint`.*

---

## 1. Context Snapshot v0

This is a first-pass model of you, built from your intake answers and a read of your existing vaults (`academia`, `musiclifevisions`, `mcrae`, `Content Plan`). It is deliberately provisional — the system's job is to make it sharper every week.

### Who you are
Third-year Electrical Engineering student at McMaster (Hamilton, ON). Genre-fluid DJ. Early-stage founder (STRMLINE). Researcher. Creative director. Deeply embedded in Hamilton's creative scene. Significant ADHD, medicated (Vyvanse). Ambitious to the point of overflow — more goals than bandwidth, by your own description.

### The core diagnosis
**Your bottleneck is not capture. It is everything downstream of capture.**

You are an elite capturer. Your vaults are full of idea seeds — `CRAZY IDEA`, `Music Ideas`, `career ideas slash business ideas`, dozens of fragments. What is almost entirely missing is the next stage: triage, decision, and follow-through. Ideas enter the system and stop.

Two files prove this better than any analysis could:

- `The giant claude life streamlife system.md` — your own note about building this exact system — is an unfinished 15-line fragment.
- `the only issue with this obsidian vault capturing ideas.md` — a note where you correctly diagnose your own problem — has a one-line body and was then abandoned.

You can see the problem clearly. You can even name the fix. Then the fix joins the pile. **That is not a discipline failure — it is textbook ADHD: low follow-through on self-directed, long-horizon, low-novelty tasks.** The cure is not "try harder." It is an external executive function — a system that catches the decision and runs it *for* you. That is the entire design goal.

### Your strengths (the raw material)
- **Systems thinking that actually transfers.** Your note `to life.md` maps EE control theory — error/integral/derivative controllers, phase vs. magnitude, exponential self-reinforcing systems — onto life optimization. That is a rare, genuinely powerful way to think. We are going to build the OS *in your own language* (see §5).
- **You sustain rituals when stakes are real.** The `mcrae` vault daily logs are detailed, technical, and consistent across months — because that work had external stakeholders. When a log is tied to a live project people are watching, you keep it. Design implication: anchor the daily ritual to live, real-stakes projects.
- **You already absorbed the right principles.** You have Cal Newport's systemizing rule written down: *store project info where the work will be done.* The architecture below is built on exactly that.

### Frameworks you already run on
- **Constraints > goals.** You have a vault note titled this. It is correct, and it is the antidote to your "1,000 goals" problem. The system enforces it.
- **Control-systems model of life.** Desired output is your input; the gap is error; you correct with proportional / integral / derivative responses.
- **Magnitude vs. phase.** Effort alone (magnitude) cancels out if mistimed (phase). Timing and alignment matter as much as volume.
- **Cal Newport systemizing.** Books, projects, and inspiration stored at the point of use.

### Terminology decoded (confirm / correct anything wrong)
- **elamien** — your research supervisor / lab; the biomedical bioimpedance + TinyML paper.
- **mcrae** — your embedded-systems work (co-op or lab): Zigbee / ESP32 development.
- **MacTechNHouse / MTNH** — your McMaster student club; a tech + house-music collective. **UKG** = the UK Garage content/event series under it.
- **STRMLINE** — your early-stage startup / founder project.
- **Resonance** — an event or brand in your DJ/MTNH orbit.
- **People:** troy (creative collaborator), venkat / david (research/engineering), sara / nino / kibe / cait / mark (DJ + music community).

### Friction map (what we design around)
- Too-complex setups get abandoned — the hard constraint on every design choice.
- Analysis paralysis: 1,000 goals, no mechanism to pick the bottleneck. *(Heaviest pressure, your call.)*
- Several money ideas, can't choose one — same disease as above, applied to income.
- Digital bloat (storage full, 10k+ photos, messy files) — you rated this *background guilt*, not a real blocker. So it is **not** a first-sprint priority. We handle it later with one contained pass plus anti-bloat capture habits.
- Input overload from outside: Instagram philosophies + saved posts, YouTube system-building videos. You are constantly fed *other people's* systems. The OS's job is to make you run **one** — yours.

---

## 2. The three architecture options

All three use **Obsidian as the local home base** (your lean: local, plugin-capable, Claude can program a dashboard inside it) with a fresh vault, pulling signal from your old messy vaults rather than fighting them.

The three tiers are **nested, not rival**: Tier 1 ⊂ Tier 2 ⊂ Tier 3. You build the Tier 1 spine first no matter what. The only real question is how far you commit to scaffolding now.

### Tier 1 — The Spine *(minimal)*
One fresh vault, ~5 plain markdown files, no plugins, no automation.

- Files: `Today.md` (the only file you open daily), `Goals — Summer 2026.md`, `Ideas Inbox.md`, `Context — About Me.md`, `Philosophy.md`.
- Rituals: 5-min morning (Claude reads the vault, writes `Today.md`), 5-min nightly (Claude appends to context).
- Toolstack: Obsidian + Claude. Nothing else.
- First 3 actions: (1) create the vault + 5 files; (2) one brain-dump session to fill Goals + Ideas Inbox; (3) run the first morning ritual tomorrow.
- Tradeoff: impossible to abandon, zero overhead — but no dashboard, no phone view, no project subsystems, no voice pipeline. You drive it manually.

### Tier 2 — The Cockpit *(recommended)*
A structured vault with a live dashboard, the knowledge base, a capture pipeline, and room for all 7 pillars.

- Structure: `00 Dashboard/` · `PKB/` (personal knowledge base) · `Philosophy/` · `Projects/` (one folder per project, Newport-style) · `Inbox/` · `Daily/` · `memory/` (the context engine).
- Claude Code builds a live `Dashboard.md` (Dataview-driven: today's focus, goal progress, recent captures, a surfaced philosophy card).
- Morning + nightly rituals. A capture pipeline: Microsoft Lists / iOS → one `Inbox` file, processed each night.
- A **layered context engine**: a small always-loaded `CONTEXT.md` snapshot + deeper `memory/` files loaded only on demand. This is the self-improving, token-efficient core.
- A lightweight phone "today" view (one synced note, or a single Notion mirror page) so you can capture and glance on the go.
- A reusable **Project Subsystem template** — bring a project, get a folder scaffold.
- Toolstack: Obsidian (+ Dataview, optionally Templater) + Claude Cowork/Code + iOS Shortcuts for capture + optional one-page Notion mirror.
- First 3 actions: (1) Claude scaffolds the vault and migrates signal from your old vaults; (2) build the Daily Driver (Today dashboard + morning/nightly rituals); (3) wire one capture path (Lists → Inbox).
- Tradeoff: modular, compounding, scales to everything — costs one plugin install and a few build sessions.

### Tier 3 — The Operating System *(maximal)*
Everything in Tier 2, plus full automation. **This is a destination, not a starting point.**

- Adds: voice-note pipeline (phone → Mac → Claude → PKB or nightly review); scheduled tasks for an auto morning brief and nightly digest; a live HTML dashboard artifact; a two-way Notion mirror; the Subsystem Builder as a reusable skill/plugin; monthly context-consolidation passes; a PKB "opportunity surfacing" engine that proposes money moves from skills you already have.
- Toolstack: all of Tier 2 + scheduled tasks + Cowork artifacts + a custom skill/plugin + a voice-transcription pipeline + the Notion connector.
- First 3 actions: identical start to Tier 2 — you cannot skip the spine — then layer automation only after the habit is proven.
- Tradeoff: the full vision, nearly hands-off — but the highest abandonment risk if built cold. Grow into it.

---

## 3. Recommendation

**Commit to Tier 2 as the destination. Build it in Tier 1 order.**

Build the spine first. Run it for ~2 weeks until the morning and nightly rituals are automatic. Then layer Cockpit features one at a time. Tier 3 is simply where the system arrives by September — grown, not forced. This sequencing is the whole ADHD-safety mechanism: every layer is added only after the one beneath it has proven it will survive contact with a real week.

You cannot pick wrong here, because **the first build is identical for all three tiers.** That first build is the First Sprint below.

---

## 4. First Sprint — The Daily Driver

The single highest-ROI thing to build first. Not the PKB, not the cleanup, not automation — the daily loop.

### What we build
1. A fresh Obsidian home-base vault with a clean skeleton.
2. `Today.md` — a one-screen dashboard: your 1–3 priorities for the day, the three summer goals with a progress line each, anything captured yesterday.
3. The **Morning "Prepare My Day" ritual** — you open Claude, say "prepare my day," Claude reads the vault and writes `Today.md`. ~3 minutes.
4. The **Nightly Review ritual** — "review my day," Claude asks 3 quick questions, logs the day, updates context. ~5 minutes.
5. Seeded by one **brain-dump-and-decide session** (below).

### Why this first
- It directly kills your #1 friction — analysis paralysis. Every morning the system hands you 1–3 things. You stop choosing; you start doing.
- It is the spine every other pillar plugs into. PKB, projects, philosophy-surfacing all feed `Today.md`.
- It fits your constraints exactly: 10–15 min/day upkeep, buildable inside the first session.
- It creates daily pressure without overwhelm for all three summer goals at once.
- It produces a fast win — tomorrow morning you have a working ritual. The dopamine of a visible win is what keeps an ADHD system alive long enough to compound.

### The brain-dump-and-decide session
A one-time exercise, run with Claude. You empty every goal, idea, and money concept out of your head. Claude sorts them, then forces ranking against your real constraints (time, summer deadlines, energy). Output: a short, ranked **active set** — and critically, **one chosen summer money bet** out of your several ideas. This is what resolves the "can't pick" paralysis. Everything not chosen goes to a `Someday` parking lot, visible but silent.

### Definition of done
You have run the morning ritual on three consecutive days without being reminded, and `Today.md` felt useful each time.

---

## 5. How the system compounds

Built in your own control-systems language, because that is how you think:

- **Morning ritual = proportional control.** Responds to the current gap between where you are and where you want to be. Corrects today.
- **Nightly review = integral control.** Accumulates context over time — every night appends a few lines, so the system's memory of you grows.
- **Weekly review = derivative control.** Responds to rate of change — trends, drift, what is speeding up or stalling.

### Context accumulation
Each night, the review appends 3–5 lines to a running log. Weekly, Claude distills that log into the `CONTEXT.md` snapshot. Monthly, a consolidation pass merges duplicates and prunes the stale. Raw logs get **summarized, never hoarded** — the system gets smarter without getting heavier.

### Token efficiency — the layered context model
The system never loads the whole vault. It loads a tiny always-on snapshot (who you are, current goals, active projects — a few hundred tokens) and pulls deep `memory/` files only when a task needs them. Context grows in *depth* without growing in *cost per interaction*. This is the answer to your token-bloat concern.

### Adding subsystems
Each new project — MacTechNHouse, the research paper, the DJ brand, STRMLINE, a course — drops into `Projects/` using one standard folder skeleton. It slots into the whole without bloating the core. That is the "subsystem builder" pillar: a template, not a new app each time.

### The maintenance rhythm
Daily: morning + nightly rituals (10–15 min total). Weekly: one 15-min review. Monthly: one consolidation pass. That is the entire upkeep cost, forever.

### The September test
The real success metric is not this summer. It is whether the system survives your final-year full course load. Everything is sized so that the daily cost stays at 10–15 minutes when you are busiest. If a feature can't justify itself under September load, it does not get built.

---

## 6. Decisions pending

- **Tier choice** — confirm Tier 2 as destination (recommended), or start narrower / wider.
- **Vault name** — the home base needs a name. `STREAMLINE` ties it to your brand; or keep it plain.
- **Phone "today" view** — a synced Obsidian note vs. a single Notion mirror page. Decided when we build that layer.
- **Old vaults** — confirm `academia`, `musiclifevisions`, `mcrae` can be read from and selectively migrated (not deleted).

---

*Next step: pick a tier, then we build the Daily Driver in the first session.*
