---
title: How to actually use this system
type: guide
status: active
created: 2026-07-18
tags: [streamline/system, guide, interfaces]
---

# How to actually use this system

Three surfaces, one hub. The vault is the **hub, not the universe** — not everything you do with AI happens inside it, but everything that matters flows back through it.

## The three surfaces

| Surface                                          | What it's for                                                                                                                                                      | How                                                                                                                      |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| **Terminal (Claude Code, opened in this vault)** | The rituals + all skills: `/prepare-day`, `/review-day`, `/catchup`, `/onboard`, `/plan-period`, `/content-hook`, `/remind`, `/unblock`, money scans, `/dashboard` | `cd ~/Documents/obsidian/streamline && claude` — the vault's `CLAUDE.md` boots the model with your context automatically |
| **Obsidian (desktop + phone)**                   | Reading the brief, pasting the dump, browsing the PKB on low-focus days                                                                                            | Open the vault; live in today's daily note                                                                               |
| **dashboard.html**                               | Seeing everything: connections, project states, streak, ledger, onboarding progress                                                                                | Regenerate with `/dashboard`, open in browser                                                                            |

Note on Cowork: skills live in `_system/skills/` as plain `SKILL.md` files — point any Cowork/Claude session at the vault and say "run prepare-day" (it reads the skill file as instructions). The `~/.claude/skills/` symlinks make them native slash commands in terminal Claude Code, which is the primary surface.

## In-system vs. outside — the rule of thumb

**Do it in-system when context about YOU is the value.** Vacation packing, planning a period, deciding between projects, drafting content, anything ADHD-regulation shaped, anything you'd want remembered. The assistant knows your gear, your patterns, your goals — that's the entire point. It's the difference between "make me a packing list" and "you're going to X for 10 days, here's your list, and here are the 3 vacation dailies we agreed on."

**Do it outside when it's deep work on a codebase or course.** School problem sets, project repos (dj-automation code, bioimpedance analysis), long research sessions — use Claude Desktop or a separate Claude Code session in that project's own folder. The system doesn't need to host the work.

**The bridge is the dump.** Whatever happened outside — a breakthrough in the lab, a decision made in a school session, a skill you saw online — one line in tonight's `## Dump` and `/review-day` files it into the PKB and project logs. That's how the hub stays current without hosting everything.

## The meta-role: the system keeps you good at AI

This is `/tech-radar`'s job (authoring pending — see [[MASTER PLAN v1]]): a weekly low-noise digest of models/tools/skills relevant to *your* stack, including "install this skill, here's why it fits you." Until it's authored, say "tech radar" in any session and the model runs the concept manually. When you find a skill online you want, drop the link in the dump — review-day queues it for installation.

## Example flows

- **"Leaving for vacation in 3 days"** → in-system: `/plan-period`. It grills you briefly (dates, constraints, what you want from the trip), plans the 3-day runway honestly, sets small forgiving vacation dailies, rewrites `_system/Now.md`. Every `/prepare-day` until you're back regulates against it. Packing list: same conversation — it has your context.
- **School term, mid-October, drowning** → `/prepare-day` each morning (Now.md is in term-mode, so briefs shrink and protect deadlines), deep work in Claude Desktop per course, one-line dumps at night, `/unblock` when frozen, `/weekly-review` on Sundays keeps streams from starving.
- **Flat week, no content going out** → `/content-autodraft` pulls ideas you already dumped and drafts 2–3 posts. You approve and post; it never posts.
