---
title: Token-efficient execution — the operating doctrine
type: framework
status: living
created: 2026-08-12
tags: [framework, efficiency, tokens, execution, system-doctrine, load-bearing]
---

# Token-efficient execution

*The home for how the system should **behave** to stay cheap. Distinct from [[claude-code-context-economics]], which is what things **cost** — that file is the physics, this one is the doctrine. Grows by case study: every time a real inefficiency is caught, it gets logged at the bottom with the rule it produced.*

> A feature being good is not the same as a feature being **implemented** well. Almost every efficiency failure in this vault so far has been a good behaviour built the expensive way — never a behaviour that shouldn't exist.

---

## The rules

### 1. Cheap scan before expensive read
Never load a set of things to find the few that matter. Ask a **local tool** which ones matter, then load only those. `grep`, `awk`, `ls`, `find` cost nothing to run — you pay only for what they *print*.

### 2. Only the answer enters context
The distinction that makes rule 1 work: **execution is local and free; transmission is what costs.** A script can read a hundred files, examine every line, and if it prints two filenames, you paid for two filenames. The files never entered the conversation.

### 3. Cost is paid per turn, not once
The API is stateless — the whole transcript re-uploads every turn ([[claude-code-context-economics]]). So a wasteful read isn't a one-time charge; it rides along for the rest of the session. **A 8k-token read on turn 3 of a 40-turn session costs 8k × 38.** This is why rule 1 matters far more than it first appears.

### 4. Derive, don't mark
When state is already observable in the data, **observe it — don't write a marker recording it.** A marker is a cache, and a cache introduces a second source of truth that can desync from the first.
*Caching is correct when derivation is expensive.* When derivation costs ~50 tokens, a cache buys nothing and adds a failure mode. **Derive when cheap, cache when expensive, never both.**

### 5. Scan the span you need, not the folder that contains it
Growth is the thing to design against. Any pattern that touches "all of `daily/`" or "all of `memory/`" is fine at 6 files and broken at 150. **If a cost scales with vault age, it is already a bug** — it just hasn't presented yet.

### 6. Prefer a smaller question
Often the cheapest fix isn't a better search — it's noticing the question was too broad. "Which notes are unprocessed?" is cheap. "What's in all my notes?" is not, and is rarely what was actually needed.

---

## Case log

### 2026-08-12 — `review-day` was reading every daily note to find the unprocessed ones
**Caught by:** Sathvik, unprompted — *"is it reading through the entire daily dumps section every time? (token heavy?)"*

**The feature was right.** Ingesting a backlog with zero questions asked, no guilt, no "you missed 4 days" — that's a load-bearing forgiveness property and it must stay. **The implementation was naive:** to find notes with an empty `## Log`, the skill had no method, so an agent would simply read all of `daily/` and look.

**The measured cost:** ~1–2k tokens per note × 6 notes ≈ **~8,000 tokens**, re-sent every subsequent turn (rule 3), and growing linearly forever — ~150 notes by December.

**The fix — one local scan, ~50 tokens:**
```bash
for f in daily/20*.md; do
  awk '/^## Log/{inlog=1;next} inlog&&/^## /{inlog=0}
       inlog && $0 !~ /^[ \t]*$/ && $0 !~ /^\*.*\*$/ && $0 !~ /^<!--/ {found=1}
       END{if(!found) print "UNPROCESSED: " FILENAME}' "$f"
done
```
It opens every file and inspects every line — locally, for free. It prints only the filenames whose `## Log` section holds nothing but whitespace, italic placeholders, or HTML comments. On 2026-08-12 it printed **two lines**. Those two notes were then read in full; the other four never entered context at all.

**Why not a marker in the filename or frontmatter** (the intuitive fix — mark processed files with a symbol): that instinct is the *cache* instinct, and it's right when derivation is expensive. Here it isn't. Worse, the marker can drift from reality — a note marked processed that later gets edited, or a marker written when the routing halfway failed — and then there are two truths and no way to tell which lies. **The non-empty `## Log` section already IS the marker.** It can't desync, because it's the actual thing being asked about. → produced **rule 4**.

**The deeper lesson, in his words:** *"the philosophy and mindset that comes with instead a cheaper search being done first is something that needs to be engrained into the operation of the system more deeply over time."* Correct — and the way it gets engrained is not vigilance but **defaults**: skills specify the scan inline in their step 1, so no agent has to think of it. A rule an agent must remember is a rule that fails; a rule written into the step is a rule that holds. (Same reasoning as the `/ingest` lane in [[streamline-ingestion-model]].)

### 2026-08-02 — 13 skills symlinked globally, taxing every session machine-wide
~750–1,000 always-on tokens in unrelated sessions. Fixed by project-scoping. → an early instance of **rule 5**: a cost attached to the wrong scope grows with things that have nothing to do with it. Detail: [[streamline-scoping-and-access]].

---

Related: [[claude-code-context-economics]] · [[agentic-harness-explained]] · [[streamline-ingestion-model]] · [[mutual-teaching-loop]] · [[constraints-over-goals]]
