---
title: Social Analytics — connector research + manual fallback
type: application
status: active
created: 2026-07-18
tags: [streamline/system, applications, content, analytics, connector]
---

# Social Analytics

> [!ABSTRACT] TL;DR
> **The manual metrics log is the DEFAULT and ships from day one.** See [[metrics]] in `projects/streamlinesaf/`. Every content skill's learning loop runs off that file — no connector required, ever. A connector is an *optional upgrade*, never a dependency (Master Plan hardening #6).
>
> **Per-platform verdict (2026):** YouTube = feasible-now · Instagram = feasible-with-effort · TikTok = not-worth-it-now · Paid MCP/connectors = not-worth-it-now.
> **Recommended path: keep logging manually. Only automate one platform if/when it becomes his primary channel — and YouTube is the only one worth an afternoon of setup.**

---

## Why manual is the default (not a compromise)

The performance-learning loop the Content Engine needs is *directional*, not *precise*: "reels with a face-to-camera first frame outperform text-card opens for me," "posting Thu night beats Sun morning," "UKG-history hooks pull saves." A 30-second manual entry per post captures exactly the signals ([[metrics]]: views, likes, follows, format, hook, felt-authentic) that the loop learns from. A connector would remove ~20 seconds of typing per post at the cost of days of OAuth/app-review setup, 60-day token babysitting, and a Claude-only dependency that violates the model-agnostic floor. For a solo creator posting a handful of times a week, **the manual log wins on effort-vs-value for the foreseeable future.** Revisit only if posting volume makes manual logging the actual bottleneck.

---

## Platform-by-platform (researched 2026-07)

### Instagram — `feasible-with-effort`

- **What's accessible (own account):** account insights (reach, views, profile views, `follower_count`, `online_followers`), audience demographics (`audience_gender_age`, `audience_city`, `audience_country`), and per-media metrics (likes, comments, shares, saves, reach) — including Reels. This is the data that matters for a DJ/short-form creator.
- **Requirements:** the account must be a **Business or Creator** account (Sathvik's `@streamlinesaf` should be Creator already), connected to a Facebook Page, plus a Meta Developer app requesting the Instagram Graph API. The old Basic Display API was shut down Dec 4 2024 — Graph API is the only path.
- **The solo-creator hurdle — and the loophole:** full **App Review + Business Verification** (screencast, permission justifications, 1–4 wks per round, most first submissions rejected) is only required to serve *other people's* accounts. **To read your OWN linked account, an app in Development mode grants the developer's own account access without App Review.** So a solo user can pull their own insights with just: dev app + own account added as a user + OAuth. Ongoing cost: 60-day access-token refresh cycle, and Meta ships breaking changes ~quarterly.
- **Verdict:** doable for own-account automation, but the token-refresh maintenance and Meta's churn make it a "later, if IG becomes the bottleneck" project, not a day-one build.

### YouTube — `feasible-now` (the only genuinely easy one)

- **What's accessible (own channel):** the **YouTube Analytics API** returns exactly the private YouTube Studio metrics — views, watch time, average view duration, traffic sources, audience demographics, subscriber change, even estimated revenue — as time series. The **Data API v3** covers video/channel metadata.
- **Requirements:** a Google Cloud project (free), OAuth 2.0 as the channel owner. 10,000 quota units/day free (ample for one channel). An **unverified app works fine for the owner's own channel** (you click through a warning screen); verification only matters past ~100 external users.
- **Verdict:** genuinely a solo-doable afternoon. **BUT** — YouTube is not currently Sathvik's primary surface (he's short-form/IG-first). Build this only if/when he leans into YouTube (e.g. long-form set uploads, the "why do I press these buttons" series as YT content). If YT grows, this is the connector to build first.

### TikTok — `not-worth-it-now`

- **What the Display API gives:** profile basics (`display_name`, `avatar_url`, `bio`) and video metadata via `/v2/video/list/` and `/v2/video/query/` — per-video view/like/comment/share counts, but no rich watch-time / traffic-source analytics.
- **The deeper analytics** (follower growth over time, profile views, audience demographics, avg watch time, traffic sources) live behind the **Business-account API**, a heavier approval track.
- **Requirements:** register a TikTok developer app, each creator authenticates individually; a sandbox lets you test your own account before approval.
- **Verdict:** the Display API's thin data barely beats manual logging, and the Business API's setup cost is high for a solo user. **Skip.** Log TikTok manually like everything else.

### Paid MCP servers / Claude connectors — `not-worth-it-now`

Several products already wrap these APIs for Claude via MCP: **HypeAuditor** (220M+ creator DB, discovery/fraud), **Supermetrics** (IG→Claude, normalizes cross-platform engagement in chat), **Windsor.ai** (350+ sources, public IG data), **Virlo** (real-time TikTok/YT/IG in-chat), **Metricool** (competitor benchmarking MCP).
- **The catch:** most are **subscription-priced** and oriented toward **competitor/influencer discovery on public data** or agency-scale social management — not deep *own-account owned-metrics* for a single creator. They'd add monthly cost and a Claude-only dependency to replace a free 30-second log.
- **Verdict:** not justified at his scale. Re-evaluate only if he ever runs paid campaigns or manages multiple brand accounts where cross-platform normalization pays for itself. (Metricool is the one to look at *first* if that day comes — it already publishes an MCP and he may end up using its dashboard anyway.)

---

## Recommended path

1. **Now → default forever-until-it-hurts:** log every post in [[metrics]] (30 sec). All four content skills read it. No setup, model-agnostic, works when depleted.
2. **First upgrade trigger — only if a platform becomes the clear primary channel AND manual logging is the real bottleneck:** build the **YouTube** Analytics API pull (easiest, free, owner-OAuth) *if* YouTube is that channel; otherwise the **Instagram** Graph API own-account dev-mode pull.
3. **Never (at current scale):** TikTok API, paid MCP connectors.
4. **If built,** the connector writes into the same [[metrics]] schema so nothing downstream changes — it just pre-fills the table instead of Sathvik typing it. The manual path stays as the fallback.

---

## Sources (researched 2026-07-18)

- [Meta — Instagram Platform Insights docs](https://developers.facebook.com/docs/instagram-platform/insights/) · [Meta — Instagram App Review](https://developers.facebook.com/docs/instagram-platform/app-review/) · [Phyllo — IG API integration guide 2026](https://www.getphyllo.com/post/instagram-api-integration-101-for-developers-of-the-creator-economy)
- [TikTok — Display API overview](https://developers.tiktok.com/doc/display-api-overview) · [Phyllo — TikTok API guide](https://www.getphyllo.com/post/introduction-to-tiktok-api)
- [SocialCrawl — YouTube Data API 2026 quotas/limits](https://www.socialcrawl.dev/blog/youtube-data-api-2026) · [KeyAPI — YouTube Analytics API docs 2026](https://www.keyapi.ai/blog/youtube-analytics-api-documentation-2026)
- MCP/connectors: [HypeAuditor MCP](https://hypeagent.io/ai/) · [Supermetrics IG→Claude](https://supermetrics.com/connect/instagram-to-claude) · [Metricool MCP](https://metricool.com/metricool-mcp-competitor-analysis-claude/) · [Windsor.ai](https://windsor.ai/how-to-connect-instagram-public-data-to-claude/)
