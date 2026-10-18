---
title: Ecosystem baselines — followers and median plays, by date
type: project-ref
status: living
created: 2026-09-15
tags: [project/event-content, stream-1, campaign, metrics, baselines]
---

# Ecosystem baselines

**Why this file exists:** every score in this system is *"x times that account's own median"*, never
absolute plays. MACD's 8,475 is a win. DIALD's 8,475 is a failure. That comparison needs a median,
and the median needs to be the one from *before* the campaign — otherwise the campaign's own
winner drags the baseline up and hides the result.

**Append a new block every time `pull_metrics.py` runs. Never overwrite an old one.** The history
is how account growth gets measured.

**Hit = >3x that account's median. Fail = <0.5x.**

---

## 2026-10-15 — DIALD format check (Sep 24 → Oct 15)

| Account | Platform | Followers | Median plays | Best ever |
|---|---|---|---|---|
| @dialdentertainment | IG | **8,089** | **7,524** (12 reels) · **5,463** (7 reels in window) | 147,603 |
| @dialdtiktok | TikTok | 3,946 | — | no posts since 2026-07-09 |

Raw: `shared/diald-metrics-2026-10-15.json`.

## 2026-09-15 — after macd-attack-sept12 / before resonnce-chippy-hoco

Medians over each account's 12 most recent reels, pulled 2026-09-15.

| Account | Platform | Followers | Median plays | Best ever |
|---|---|---|---|---|
| @macdentertainment | IG | **2,561** | **4,081** | 60,518 |
| @macdentertainment | TikTok | — | — | **account still does not exist (3rd campaign)** |
| @omnisaf | IG | **736** | **2,386** | 7,880 |
| @itsresonnce | IG | **3,524** | **2,085** | 3,563 |
| @dialdentertainment | IG | **7,940** | **8,991** | 147,603 |
| @dropspotvtg | IG | **40,895** | **11,898** | 139,122 |
| @dialdtiktok | TikTok | 3,960 | — | (0 videos returned) |

**On the bill for campaign 3** — pulled the same day, for scale:

| Account | Followers | Median plays | Note |
|---|---|---|---|
| **@chippyxnonstop** | **101,847** | ~19,001 | bio: `PARTY GIRL MUSIC / @intersessions / @itspeprally`. Top 2 ever (65,979 · 45,938) are **filmed set clips shot by someone else** |
| @youngteesh | 12,773 | — | on Saturday's bill — the benchmark night he keeps naming |
| @_godemperor_ | 874 | — | bio already carries `9/19 @itsresonnce` |

## 2026-09-07 — before macd-attack-sept12

| Account | Platform | Followers | Median plays | Best ever |
|---|---|---|---|---|
| @macdentertainment | IG | 2,313 | **3,313** | 58,900 *(set in campaign 1)* |
| @macdentertainment | TikTok | — | — | **account does not exist** |
| @omnisaf | IG | 714 | **2,376** | 7,514 |

## 2026-09-01 — before groundworks-sept5

| Account | Platform | Followers | Median plays | Best ever |
|---|---|---|---|---|
| @macdentertainment | IG | 2,052 | 3,313 | 18,001 |
| @omnisaf | IG | 694 | 2,376 | 4,473 |
| @dialdentertainment | IG | 7,723 | — | 146,958 *(location reveal, final)* |
| @groundworksfestival | IG | 820 | — | — |
| @dialdtiktok | TikTok | 3,951 | — | 6,522 |
| @dialdrecords | TikTok | 505 | — | 19,624 |

---

## Growth, campaign to campaign

| Account | 09-01 | 09-07 | Change |
|---|---|---|---|
| @macdentertainment | 2,052 | 2,313 | **+261 (+12.7%)** in 6 days |
| @omnisaf | 694 | 714 | +20 (+2.9%) |
| **@macdentertainment** | **2,313 (09-07)** | **2,561 (09-15)** | **+248 (+10.7%)** in 8 days |
| **@omnisaf** | **714 (09-07)** | **736 (09-15)** | **+22 (+3.1%)** |

**Two campaigns, ~509 new MACD followers, and still no owned channel.** Every one of them can only
be reached by posting again — **B2** in [[campaign-ledger]], open since 2026-08-29, third campaign.

MACD gained 261 followers across the Groundworks campaign. That is the 58,900 post doing work
after the event — and it is the argument for the owned channel (**B2** in [[campaign-ledger]]):
261 people arrived and there was no way to reach any of them again except by posting.

---

## How to refresh

```
python3 _system/tools/pull_metrics.py \
  --ig macdentertainment,omnisaf,dialdentertainment,itsresonnce,dropspotvtg \
  --tt dialdtiktok \
  --out projects/event-content/campaigns/<campaign>/metrics/<today>.json
```

Then add a dated block above, newest first. Median is over that account's own recent posts,
**excluding the campaign being scored.**

## Related
[[memory/README]] · [[campaign-ledger]] · [[_system/skills/campaign-loop/SKILL|campaign-loop]] ·
[[content-feedback-loop]] · [[Tool-Registry]]
