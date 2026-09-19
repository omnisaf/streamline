---
title: Saved-media + Microsoft Lists backlog — ingestion problem
type: project-capture
status: design-needed
created: 2026-08-12
tags: [project/streamline-system, ingestion, backlog]
---

# The backlog-ingestion problem

*Raised 07-28 and again 08-12. Two flavours of the same problem: a lot of his thinking is stranded outside the vault.*

## Two backlogs

**1. Saved reels / videos** — IG saves, DMs from one account to the other, iMessages to self. Large, unknown size, mixed value. His own honest read: *"some of them probably have valuable info / ideas still, some of them are probably noise or were relevant at time of saving but no longer are relevant."*

**2. Microsoft Lists** — *"a massive load of tasks and ideas and thoughts."* Structured, exportable, almost certainly the easier win.

## Two capabilities, and only one is a backlog job

He asked for both in the same breath — worth separating, because they're different builds:

- **Live capture:** absorb a reel/video *in the moment* one comes up. Small, recurring, high daily value.
- **Backlog processing:** the accumulated pile. One-time, large, uncertain yield.

Live capture is the one that compounds. The backlog is a chore that ends.

## The design question he asked, and the answer

> "decide whether i get AI to go through them or I go through them myself but systematically alongside AI."

The dump answers itself two lines later — *"quick capture / thought from each video, go through, and then expand on each idea after, decide which to apply and follow through with and which to discard."* That's the human-in-the-loop shape, and it's the right one, for a reason worth naming:

**The value in a saved reel is not the reel's content — it's why *he* saved it.** Fully-automated processing captures the transcript and loses the intent, which is the only part that isn't already on the internet. Full manual processing doesn't scale past ~20 items.

So: **AI does the triage pass, he does the keep/kill pass.** AI reduces each item to a one-line "what this is + likely why you saved it"; he swipes through the list; only survivors get expanded. This also naturally handles his own stale-relevance concern — his 2026 self is the only thing that can judge whether a 2025 save still matters.

⚠️ **Known ADHD failure mode: this is textbook over-collect / under-execute.** The backlog is an inbox of inboxes. Cap it — a fixed-size first batch (20–30 items), not "process everything" — or it becomes the thing that eats the system instead of feeding it. See [[idea-to-execution-kill-resistance]].

## Practical notes

- Both are **data-hungry / wifi jobs** — deferred repeatedly for that reason (07-28, 08-02).
- Lists likely exports to CSV → a single import pass, not a pipeline. Do this one first; it's hours-not-days and clears the bigger volume.
- The $140 Fable credits are a plausible fit for the bulk media pass — it's exactly the kind of large, parallel, low-stakes job worth spending a fixed credit pool on rather than the main budget.

Related: [[streamline-ingestion-model]] · [[§ Open Loops]] · [[idea-to-execution-kill-resistance]]
