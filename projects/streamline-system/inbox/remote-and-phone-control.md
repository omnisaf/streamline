---
title: Phone / remote control of STREAMLINE — options brief
type: project-capture
status: research-needed
created: 2026-08-12
tags: [project/streamline-system, mobile, remote, automation]
---

# Controlling the system from my phone

*From [[daily/2026-08-12|08-12]], and previously raised 07-21 and 07-24 (Slack/iMessage reachability). Third time it's surfaced — that's a signal, not a whim.*

## The use case he actually named

> "plan my day automation is run, but a certain morning i'm in a rush and can't check laptop before leaving, want to access daily note by either asking an agent to give it to me through slack to read, similarly i message it whenever i want something pushed."

Two directions, both needed:
- **Read out** — get today's Brief / note on the phone without a laptop
- **Write in** — message the system to capture or push something from anywhere

Plus a third, non-negotiable and currently unmet: **backup.** The vault exists on one Mac. That is the whole system's single point of failure.

## The options (unevaluated — this is the research brief)

| Option | Gives | Cost / risk |
|---|---|---|
| **Cloud-sync the vault** (iCloud/Dropbox/Obsidian Sync + git remote) | Read anywhere, real backup, works offline-ish | No agent. Solves backup + read, not control. Cheapest, highest floor. |
| **Claude Code remote access from phone** | Full control, same harness | Needs a reachable always-on machine; a closed MacBook serves nothing |
| **Agent ↔ Slack/iMessage** | Lowest-friction capture + proactive push | Needs an always-on runner + integrations; Slack MCP currently unauthorized |
| **Scheduled cloud agents** (`/schedule` routines) | Automations survive a closed laptop | Runs outside the local vault — needs the vault reachable remotely to be useful |

He asked for "whichever is most efficient, versatile, easiest, lowest friction, most functional and most powerful." Those pull against each other; this needs one comparison pass, not a guess.

## The dependency almost everything else is sitting on

**Automations and remote agents both require something that is awake when the MacBook isn't.** Local cron on a sleeping laptop does not fire. Any plan for automated `prepare-day` / `review-day` while travelling collides with this immediately.

So the ordering is forced:
1. **Sync + backup first** (independently valuable, removes the SPOF, unblocks every phone-read case)
2. **Then** pick a runner
3. **Then** automations and Slack/iMessage on top

Doing (3) before (1) builds on a machine that isn't there.

## The agent suite — his 08-14 expansion

Fourth surfacing, now with more shape. The vision has grown from "reach the system from my phone" to **a team of specialized agents he talks to through Slack**:

- **A suite of role-specific agents**, each owning one job. Some wired directly into STREAMLINE; others connect only when needed (so the always-on cost stays low).
- **Two directions per agent**, same split as the read/write above: some *push* to him unprompted (deliver a thing), others *wait* for his input.
- **Transport: Slack on his phone.**

His own scoping instinct is the useful part: even though none of this can *run* until he's home with an always-on PC, the **design** can happen now — how each agent gets activated, how they stay token-efficient, and which agents exist in the first place. That's the exact "design now, build on the PC" split already agreed for this project ([[§ Open Loops]]), so this expansion drops straight into the *design* half.

### Worked example — the nutritionist agent (folds in his 08-14 food-system dump)

He used a "nutritionist" as the concrete example of one suite agent, and separately dumped the food system it would run. Same thing, so they live together here:

- **Job:** own his food end-to-end during the school term, to cut grocery shopping time and effort out of his schedule entirely.
- **Recipe library:** a stored set of recipes chosen for nutrition and ease-to-make, that **rotate** so he isn't eating the same thing or re-deciding every week.
- **Auto-cart:** from the active rotation, it works out the groceries needed, shows him the list, and — if he approves — places the delivery order.
- **On-demand + editable:** he can pull up a recipe any time, give feedback, and have changes suggested and applied on the spot.
- **Open decision (his):** which grocery service, on price *and* fit for what he actually needs — is a **Walmart yearly membership for free deliveries** the best/cheapest option, or does another grocer win? This is a real research task, not a given.

**Boundary to keep straight:** this automated nutritionist is the *deferred* build (needs the PC + the delivery integration). It is **not** the same as the near-term **September meal-prep template** ([[§ Open Loops]] → "September cooking / nutrition system", already fired) — that's a cheap 2-week high-ROI plan he can do by hand before move-in. The template feeds the term; the agent automates it later. Don't let the shiny automated version block the cheap manual one.

⚠️ One agent that orders groceries with his money is the first suite member that can **spend without him in the loop** — its write-permissions (can it *place* an order, or only *prepare* one for a tap-to-confirm?) belong in the "what an agent may write without approval" question already open under [[§ Open Loops]] → *Automation architecture nuances*.

Related: [[streamline-scoping-and-access]] · [[agentic-harness-explained]] · [[projects/streamline-system/log]]
