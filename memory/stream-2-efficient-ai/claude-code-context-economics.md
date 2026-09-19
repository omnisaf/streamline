---
title: Claude Code context economics — data, tokens, and what STREAMLINE actually costs
type: memory
source: session 2026-08-02 (terminal, from ~/ while travelling in India on mobile data)
created: 2026-08-02
tags: [stream-2, claude-code, context-engineering, tokens, efficiency, streamline-meta]
---

# Claude Code context economics

How the harness actually spends bandwidth and tokens, and what that means for running STREAMLINE. Written while on limited mobile data in India — the constraint is what forced the measurement, but the mechanics hold everywhere.

## The core mechanic: the API is stateless

Execution is local; **results are uploaded, and the whole transcript is re-uploaded every turn.** The server remembers nothing between messages, so each turn ships the entire conversation again.

The consequence that matters: *the cost of a thing is not paid once, it is paid on every turn that follows it.*

| Action | Real cost |
|---|---|
| Running a bash command | Free to execute — you pay for its **output** |
| Writing a file | Small (generated text), then re-sent each turn |
| Reading a large file | Its full size, up — **and again every turn until cleared** |
| Screenshot / image | ~1–2MB each, re-sent every turn. Worst offender by far |
| WebSearch / WebFetch | Pulls whole pages into context, which then ride along |
| Plain conversation | Genuinely trivial |

Scale: ~30k tokens of context ≈ **~120KB per turn**. Fifty turns ≈ 6MB. Fine. What actually blows up is one big read or one screenshot that then rides all fifty turns.

Prompt caching cuts **cost and latency, not bandwidth** — the full request still goes over the wire.

## Levers, in order of leverage

1. **`/clear` between unrelated tasks.** Resets the baseline being re-uploaded. Highest-leverage habit by a wide margin. `/compact` is the softer version when continuity matters.
2. Prefer `grep`/`head` over reading whole files.
3. Avoid screenshots and browser automation on metered connections.
4. Avoid subagents — each runs its own full context, in parallel.
5. Env vars in `~/.claude/settings.json` to kill background chatter: `DISABLE_AUTOUPDATER`, `DISABLE_TELEMETRY`, `DISABLE_ERROR_REPORTING`, `DISABLE_NON_ESSENTIAL_MODEL_CALLS`. *(Offered 2026-08-02, not yet applied.)*

## What STREAMLINE costs — measured, not guessed

- Vault boot (`CLAUDE.md` 1.4KB + `Me.md` 4.2KB) ≈ **~1,400 tokens**. Cheap, and only inside the vault.
- Naive alternative (load all ~49 memory notes) would be **30k+ tokens**. The Karpathy-router pattern — small index, pull leaves on demand — is doing exactly the job it was designed for. See [[INDEX]].
- **The leak found 2026-08-02:** all 13 skills were symlinked into `~/.claude/skills/`, so their descriptions loaded into *every* session on the machine — ~750–1,000 tokens of always-on tax, re-sent every turn, even doing unrelated C++ work. Fixed by moving them to project-scoped `<vault>/.claude/skills/`. See [[streamline-scoping-and-access]].

## The honest verdict

The architecture is sound; the compounding is **back-loaded**. A knowledge base only earns its overhead once it holds things the model could not otherwise know. As of 2026-08-02 the vault is thin — `/onboard` unstarted, few daily dumps — so the overhead is being paid without the payoff. The fix is usage, not redesign.

Related: [[diy-automation-strmline]] (same efficiency instinct applied to others' ops) · [[rituals-need-live-stakes]] (why thin usage is the real risk here).
