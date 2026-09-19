---
title: Morning ping — Stage 1 build spec
type: project-note
status: ready-to-build
created: 2026-09-19
tags: [project/streamline-system, automation, ping]
---

# Morning ping — Stage 1

**The one automation that matters this term.** His words, 2026-09-17:

> a single message with today's one action. Nothing to open, nothing to run.

**Trigger to build:** the always-on PC is up and stays awake. ~2 weeks from 2026-09-19.

---

## Why this is the whole thing

v1 had no heartbeat. Every action required him to start it, and both rituals sat
at the two moments of day when his executive function is worst. `prepare-day` ran
**once in nine weeks** — not from lack of motivation, but because the tool that
fixes *"I don't know where to start"* required him to already have started.

Stage 1 gives the system a clock. Nothing else in the automation stack matters
until this one works.

## Scope — deliberately tiny

**Build this and nothing else.** Run it for two weeks before adding anything.

| In | Out (Stage 2+) |
|---|---|
| One scheduled run, ~07:30 | Replying to the ping |
| One message to his phone | A Slack bot |
| Content from `prepare-day` | The nightly sweep |
| Written into the daily note | The agent suite |

**The success test:** after two weeks, did he read it most mornings?
If yes, build Stage 2. If no, nothing else here is worth building — and that is
useful information, not a failure.

## How it runs

```
07:30  scheduler on the PC fires
   ↓
   claude -p "run prepare-day" inside the vault
   ↓
   prepare-day reads:  Now.md · § Next.md · deadlines.md
                       + python3 _system/tools/today.py   (today's real blocks)
   ↓
   writes  ## Brief  into daily/<today>.md
   ↓
   sends the same text to his phone
```

### The message

Exactly this shape. Under 40 words, readable on a lock screen.

```
Today: <one concrete physical action>
Done when: <the done-line>
[[<card>]] — <one line>
```

### Transport — start with the simplest thing that reaches him

Decided 2026-09-19: **simple push first, Slack later.** The value is the ping,
not the channel. Options, cheapest first:

1. **ntfy.sh** — a topic URL, one `curl`, an app on his phone. No account, no
   bot, works in ten minutes. **Recommended for Stage 1.**
2. **Pushover** — one-off paid app, slightly nicer notifications, same shape.
3. **Slack DM to himself** — an incoming webhook. Worth it only when Stage 2
   arrives, since Slack's real value is the *reply* path.

### Scheduling

- **Windows PC:** Task Scheduler, daily 07:30, wake the machine to run.
- **Linux/WSL:** `cron` plus `systemd-inhibit`, or a `systemd` timer with
  `WakeSystem=true`.
- The machine must be **awake or wakeable**. A sleeping box means no ping, which
  means no system.

## Failure handling — decide this before the first run

A run that dies silently at 7 am is worse than no run, because he will trust it
and get nothing.

- **If the run fails, send a message anyway:** *"Ping failed — open the vault."*
  Silence must never be ambiguous.
- Log every run's exit status to `_system/ping-log.jsonl`.
- **If the ping has failed three days running, that is the signal to fix it** —
  not a reason to go back to typing the command.

## The vault sync problem

Laptop and PC both writing one vault is the likeliest way this breaks.

**Rule for Stage 1: the PC only reads and appends.** It writes one section of
one daily note. Nothing else. Real two-way sync waits until the ping has proven
itself.

Sync options when it is time: git pull/push on a timer (simplest, visible
conflicts), or a shared folder (easier, silent conflicts). **Git is the right
answer** — a conflict you can see beats one you cannot.

## Checklist

- [ ] PC awake at 07:30, verified across a full week
- [ ] Vault reachable on the PC (git clone, pulling daily)
- [ ] `claude -p` runs headless in the vault and produces a brief
- [ ] Push transport delivers to his phone (test at a random hour first)
- [ ] Failure path sends a message
- [ ] Two weeks of running before **anything** is added

Related: [[§ Next]] · [[_system/skills/prepare-day/SKILL|prepare-day]] · [[_system/Tool-Registry|Tool-Registry]] · [[projects/streamline-system/EVALUATION-2026-09-19|evaluation]]
