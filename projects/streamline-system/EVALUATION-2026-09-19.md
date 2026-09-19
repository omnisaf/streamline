---
title: STREAMLINE — outside evaluation, 2026-09-19
type: project-note
status: living
created: 2026-09-19
tags: [project/streamline-system, evaluation, meta]
source: full read of vault + 38 Claude Code session logs, 2026-07-18 → 2026-09-19
---

# Evaluation — where STREAMLINE actually stands

Read of the whole vault plus every Claude Code session log on this machine.
This answers the three questions in `$ system concerns and considerations to give fable $.md`,
and it adds the part you did not ask for: **how you use it.**

---

## 1. The headline

**You built a very good workspace and a broken regulator, and you have been
grading them as one thing.**

The knowledge base is real. The project workspace is real and it is the best
thing here. The daily control loop — the part that was supposed to regulate you —
has run **once** in nine weeks.

That is not a motivation failure. It is a design failure, and the design flaw is
one line long:

> **Every single thing this system does, you have to start.**

You wrote the rule yourself: *"The system regulates me. I do not regulate the
system."* Then you built a system with **no heartbeat**. In control terms: you
built a controller with a great model of the plant, good gains, correct
setpoints — and **no clock**. It only computes when the plant pokes it. That is
not a controller. That is a calculator.

Everything below is downstream of that.

---

## 2. The evidence

**Vault:** 223 markdown files, ~154,000 words, 79 memory notes, 17 skills.

**Sessions:** ~38 Claude Code sessions, 2026-07-18 → 2026-09-19.

**Skills actually invoked, ever:**

| Skill | Runs |
|---|---|
| `/review-day` | 6 |
| `/last30days` (external plugin) | 9 |
| `/catchup` | 4 |
| `/onboard` | 2 |
| `/plan-period` | 1 |
| **`/prepare-day`** | **1** |
| `/unblock` · `/remind` · `/ingest` · `/dashboard` · `/healthcheck` | **0** |
| `/money-opportunity-search` | **0** |
| all 5 content skills | **0** |

**17 skills built. 5 ever used. 12 have never run once.**

**Daily notes:** 14 files across 63 days = **22% coverage**.
The human `## Dump` lane has real content on **7** of those 14 days.
In September you had **11 active session days** and **1** daily note.

**Read that last line again.** You did not stop using Claude. You used it hard —
capstone, the whole term pull, Groundworks, apartment hunting, Ableton lessons,
music2f03. You stopped using **the ritual**. The work went into ad-hoc sessions
and the vault became a place agents write to, not a place you go.

**Also:** the vault is not a git repo and has no backup. 154,000 words on one
laptop. You flagged this yourself in `§ Open Loops` ("single point of failure")
and it is still open.

---

## 3. What works — do not touch these

1. **`memory/` + the verbatim capture rule.** The `>` quote-block rule in
   `CLAUDE.md` is the single best design decision in this vault. Most AI note
   systems quietly paraphrase the user until the user's own voice is gone. Yours
   does not. [[model-collapse-recursive-training]] is correct and the guardrail
   works. Keep it exactly as is.

2. **The project workspace pattern.** `projects/fall-2026/` and
   `projects/event-content/campaigns/groundworks-sept5/` are the strongest work
   in the vault. Real files, real deadlines, real artifacts, dies when done.
   Your own note in the concerns file — *"I have all my projects within the
   system... when starting each project, the system has a number of tools and
   context it can use"* — is not a future idea. **You already built it. It is
   the thing that works.** See §6.

3. **The grill.** `/onboard` and the Sept 17 term grill produced the highest
   quality self-knowledge in the vault by a wide margin. One question at a time,
   written to disk immediately. `projects/fall-2026/approach.md` is genuinely
   excellent and traces every rule to something you said.

4. **`/catchup`.** Four runs. Forgiveness-by-design worked — you came back four
   times. That is the only ritual that survived contact with real life, and it
   survived *because it assumes you were gone.*

5. **`Tool-Registry.md`.** Capability that compounds across projects. Exactly right.

6. **`check_links.py` + `load-bearing` frontmatter.** Real engineering. After the
   Aug 2 incident you built a checker that keeps dependency lists honest in both
   directions. Most people would have written a warning comment.

---

## 4. What is broken, and why

### Cause 1 — No heartbeat

Nothing in this system runs unless you type. Both rituals sit at the two moments
of day when your executive function is at its worst: starting the morning, and
closing a bad night. You have to open a laptop, `cd` to a folder, start Claude,
and remember a command — **to be told what to do.** The tool that fixes "I don't
know where to start" requires you to already have started.

You diagnosed this yourself on 2026-09-17:

> a single message with today's one action. Nothing to open, nothing to run.

That is the fix. It is still in `§ Open Loops`.

### Cause 2 — You cannot see what you own

You named this on 2026-08-12 and called it right: *"there were things i
misunderstood about the system / didn't fully realize or understand were built
well."* The conclusion was **teach, then use.** Teaching never happened.
Twelve never-run skills is the receipt.

`Skills-Map.md` exists, but it is a file you have to go read. Same bug as the
rituals. There is no moment in your week where the system tells you what it can do.

### Cause 3 — The build outran the use, and then kept building

17 skills. 40+ open loops in a 26,000-word file. 30 philosophy cards. A money
engine that has never run and whose core decision was closed on 2026-08-17.
A 5-skill content engine with zero runs.

Your question — *"am I bloating the system, bloating myself?"* — the honest
answer:

- **Knowledge side: no.** `memory/` is dense and mostly earns its keep.
- **Machinery side: yes.** You built capacity for a life you were not living
  yet, and the unused capacity now costs you attention every time you look at it.
- **Collection side: yes, badly.** `§ Open Loops` at 26 KB is not a queue. It is
  a museum of intentions. You have "Cancel Premiere Pro — 66 days stale,
  recurring charge" sitting in the same file as your whole automation
  architecture. That file is a source of guilt, which is the one thing this
  system promised never to produce.

### Cause 4 — The daily dump asks for the wrong input at the wrong time

The `## Dump` lane is empty more often than not. Not because you have no
thoughts — the sessions are full of them — but because the dump asks you to
**re-type, at 11 pm, things you already said to Claude during the day.**

Meanwhile `## Ingested (agent)` is full. The agent lane works. The human lane
does not. That is the whole answer to your 2026-08-02 question about which lane
should exist.

---

## 5. The contradictions worth naming

**A. You want the system to counterweight you, but you built it in your own image.**
[[system-as-counterweight]] is your sharpest idea: *"perhaps my system needs to
counteract that instead of being the same way."* Then you gave it 17 skills, 40
open loops, 5 content sub-skills and a money council — a system that is
thought-rich, connection-rich and comprehensive. **Same shape as your brain.**
A counterweight is small and boring on purpose.

**B. You optimize the system instead of running it.**
`/prepare-day` ran once. In the same period you rewrote the output voice three
times, restructured skill scoping, built a link checker, and ran a term grill.
All of it is real work. None of it is the loop. Your own card
[[optimization-anxiety]] describes this exact move and it has not been applied
to the system itself.

**C. "Slow burn > fast money" is settled, but the money engine still runs on the
old question.** You closed the decision on 2026-08-17 with evidence. LEDGER has
said NONE since July 18. The money module is a fully built machine that is
waiting for a question you already answered.

**D. You ask for less fluff in a system whose main output is documents.**
Every skill writes files. Files are how the system thinks. But the thing you
actually want delivered is **one sentence a day.** Those are different products
and right now only the first one exists.

---

## 6. Direct answers to your three questions

**Q1 — Is one unified system for interlinked purposes right, or is it confusion
and bloat?**

Unified is right, but you have the unit wrong. The right unit is not "life OS
with modules." It is **workspace + projects**, which is the model you wrote in
your own concerns file and already built without noticing.

- **The workspace** (`_system/`, `memory/`, `Tool-Registry`) is permanent and
  shared. Context, frameworks, tools, who you are.
- **A project** is temporary, has a real deadline, and dies. It borrows from the
  workspace and pushes back anything reusable.

`groundworks-sept5` is the proof: born Aug 29, dead Sept 8, and it left behind
[[creator-recruitment-playbook]] and two Tool-Registry rows. That is the engine.

So: keep one vault, keep the shared knowledge, but **stop thinking in life
domains and start thinking in projects with end dates.** "Money" is not a
project. "Content engine" is not a project. "Ship the capstone proposal by Sep 24"
is.

**Q2 — How should Claude interact with the system differently?**

Three changes.

1. **Claude should start the conversation, not only answer it.** Right now 100%
   of activations are yours. Target: the one that matters most (the morning
   action) is the machine's job.
2. **Claude should write less to you and more for you.** Today a ritual produces
   a wall of changelog. You need one line in chat and everything else filed
   silently. The `## Ingested (agent)` receipt pattern is already the right
   shape — extend it to every skill.
3. **Claude should stop asking you where things go.** You asked whether you
   should hint at filing. **No.** The routing is the machine's job and it has
   been doing it correctly. Blind-dumping is the correct use. Do not add that
   decision back to your plate — it is exactly the overhead the system exists to
   remove.

**Q3 — How should you use it differently?**

This is the real answer and it is in §8. Short version: **you are using it as a
build target when you should be using it as a tool.** Your best sessions are the
ones where you had a real job (the term pull, Groundworks, capstone) and the
vault made it faster. Your worst are the ones where the vault itself was the
project.

---

## 7. The redesign — STREAMLINE v2

Not a rebuild. A **demotion of most of it**, plus one new thing.

### The core loop shrinks to three moving parts

| Part | What it is | Who starts it |
|---|---|---|
| **The ping** | One push message a day: today's one action + the done-line. | **The machine.** |
| **The Sunday 15** | 15 min, Sunday 7 pm. Read deadlines, place next week's starts, pick the 3 things. | Calendar event (already in the `.ics`). |
| **Project sessions** | Whenever you have real work. Claude + the vault + the tools. | You. This already works. |

That is the whole system. Everything else is a library you call when you need it.

### What gets demoted to "call it when you need it"

`/remind` · `/unblock` · `/ingest` · `/dashboard` · `/healthcheck` ·
`/money-opportunity-search` · all 5 content skills.

Do not delete them. Move them off the daily path and stop counting them as
things you owe. They cost nothing sitting still. They cost a lot sitting in a
list you feel behind on.

### What changes shape

- **`/prepare-day` → the ping.** Same logic, different delivery. It stops being
  a command and becomes a message. This is the single highest-value change.
- **`/review-day` → optional, and driven by voice.** Not a nightly duty. Fire it
  when the day had something in it. See §8.
- **`§ Open Loops` → split in two.** A live queue of at most 10 items with
  triggers, and `someday.md` for the other 30. The 26 KB file is a guilt engine.
- **Add a "done-line check"** to the ping: the one thing that, once done, means
  the day is closed. Per `approach.md` rule 2, this is the thing that protects
  tomorrow morning.

### What to add

**A weekly 60-second capability reminder.** Attached to the Sunday 15. One line:
"here is a thing this system can do that you have not used." That is the fix for
Cause 2, and it costs nothing.

---

## 8. How you should use it — the part you asked for

**1. Stop dumping at night. Dump in the moment, by voice.**
Your dumps are empty because you are asked to reproduce your day from memory
when you are already depleted. But you produce enormous amounts of thought
*during* the day, into Claude sessions. Fix: voice-to-text into a single note or
a phone shortcut, all day, zero structure. The nightly job then becomes "sweep
what is already there" — which is a machine job, not yours.

**2. Give the system real jobs, not maintenance.**
Your strongest sessions all started with a deadline attached to something real.
Your weakest started with "let me improve the system." New rule worth adopting:
**system work only happens inside a project that needs it.** The Tool-Registry
got built because Groundworks needed scraping. That is the correct order.

**3. Keep blind-dumping. Do not start hinting at filing.**
You asked. The answer is no. Routing is cheap for the machine and expensive for
you, and the routing has been accurate. Adding "where should this go?" back to
your side is re-importing exactly the overhead you built this to delete.

**4. Judge by one number: did you hit the done-line?**
Not notes captured, not skills run, not vault size. One binary per day. It maps
to the actual loop you are fighting — guilt from an unfinished day steals the
next morning.

**5. Accept that the vault is where answers are computed, not where you read them.**
You said it yourself on Sept 17. Stop expecting yourself to browse Obsidian. The
vault is the machine's memory. Your interface is a message.

**6. Run it before you rate it.** [[premature-write-off]] — your own card. The
dashboard got called trash without being used. `/unblock` and `/remind` have
never run once and they are two of the three skills best matched to your stated
failure mode.

---

## 9. The always-on PC — architecture

This is the right instinct and it is the unlock. But there is a staging order,
and skipping it is how this fails.

### Stage 0 — before anything else (do this regardless)

**Put the vault in git and push it somewhere.** 154,000 words, one laptop, no
backup. An always-on machine that also syncs the vault makes this worse, not
better, because now two machines can write. Git first, then automation.

### Stage 1 — one ping. Nothing else.

- **Runner:** the PC, awake, running a scheduled task at ~07:30.
- **Job:** read `Now.md`, `deadlines.md`, the calendar. Produce **one sentence**
  plus a done-line. Write it to the daily note. Send it.
- **Transport:** whatever reaches your phone with least friction. A Slack DM to
  yourself is the easiest to build and it is where the multi-agent version lives
  later. Push notification works too.
- **Success test:** after two weeks, did you read it most mornings? If yes,
  proceed. If no, nothing else in this section is worth building.

**Build nothing else until Stage 1 has run for two weeks.** This is the whole
lesson of the last nine weeks: capacity built ahead of use does not get used.

### Stage 2 — the return path

Reply to the ping. "done" closes the day. Anything else becomes a dump entry.
Now it is a loop and not a broadcast, and the dump problem in §8 solves itself —
you are answering a message, not opening a vault.

### Stage 3 — the nightly sweep

The PC runs `review-day` against whatever arrived, files it, proposes deltas.
You approve in the morning ping. This is the first time the system genuinely
runs without you.

### Stage 4 — the agent suite

Your Slack multi-agent vision (nutritionist agent and friends). This is correct
and it is **fourth**, not first. Two rules from your own notes carry over:

- **Write permissions are the real design question**, not the transport. The
  `## Ingested (agent)` lane is the precedent: agents get their own lane, and
  the human lane is never written by a machine.
- **One agent can spend money.** That one gets the LEDGER treatment — a hard
  cap and a refusal rule, not a policy note.

### Honest limits

- **Slack bot vs. scheduled push:** a bot is more work and mostly buys you the
  *reply* path. Start with push, add the bot at Stage 2.
- **An always-on agent is not the same as an autonomous one.** Overnight runs
  need a failure announcement — a run that dies silently at 3 am is worse than
  no run. Decide how a failed run tells you before you schedule the first one.
- **Sync conflicts are the likeliest thing to break this.** Laptop + PC + phone
  writing one vault. Git with a single writer at a time, or the PC owns writes
  and the laptop pulls.

---

## 10. This week

In order. Nothing here takes more than an hour.

1. **Git init + push the vault.** One hour. Removes the single largest risk in
   the system.
2. **Split `§ Open Loops`.** Ten live items with triggers, everything else to
   `someday.md`. Cancel Premiere Pro while you are in there — it is 66 days old
   and costing money.
3. **Capstone proposal, Sep 24.** The actual deadline. Everything above is
   secondary to it.
4. **When the PC is up: Stage 1 only.** One ping. Two weeks. Then reassess.

---

## Appendix — what I would not change

The voice rules, the verbatim capture, the forgiveness design, `catchup`, the
project pattern, `Tool-Registry`, `check_links.py`, and `approach.md`.

Those are the parts of this system that most people never get right. The problem
was never the quality of the build. It was that the build kept going after the
thing was good enough to start using.

Related: [[system-as-counterweight]] · [[premature-write-off]] ·
[[optimization-anxiety]] · [[rituals-need-live-stakes]] ·
[[projects/fall-2026/approach|approach]] · [[§ Open Loops]] · [[Now]]
