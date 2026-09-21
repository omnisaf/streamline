---
title: Tool-Registry — what this vault can actually do, and how to run it
type: registry
status: living
created: 2026-08-29
tags: [system, registry, tooling]
---

# Tool-Registry

**The problem this solves, in his words (2026-08-19):**

> "if when working on that project we need to install tools or provide context or information that can be useful for other projects in the future (for example we learn some stuff about social media that can be used for other marketing projects, we install a sick instagram scraping tool), that is also added to the system.
>
> currently streamline does partly function like this, i wonder to what extent though"

Answer at the time: three parts of four were built. The missing one was **tooling** — a scraper
installed for MACD was invisible to the next marketing project. This file is that missing part.

**Rule:** when a session installs, configures, or *proves* a capability, it adds a row here before the
project ends. One line per capability: what it does, how to run it, and what is known to break.
Verified capabilities only — "should work" does not go in this file.

Related: [[agentic-harness-explained]] (the four-part model) · [[curated-toolkit-resurfacing]] (same
problem, for frameworks instead of tools) · [[§ Next]].

---

## Social media research

### Instagram — profile reels, captions, play counts
- **Status:** ✅ verified working 2026-08-29
- **Via:** `last30days` plugin v3.15.0 + a ScrapeCreators API key
- **Key location:** `~/.config/last30days/.env` (`SCRAPECREATORS_API_KEY`). Global, not per-project.
- **Engine:** `~/.claude/plugins/cache/last30days-skill/last30days/3.15.0/skills/last30days/scripts/`
- **Direct call** (cheaper than running the whole skill, which has a strict output contract):
  `from lib import instagram as ig` → `ig._user_reels(handle, token)` → `ig._parse_items(...)`
- **⚠️ Known gotcha:** `_user_reels` returns items wrapped in a `media` key. `_parse_items` expects a
  flat shape and silently returns zeros. **Read `item["media"]` directly** for `taken_at`, `caption.text`,
  `play_count`, `like_count`, `comment_count`, `code`, `video_versions`.
- **Returns ~12 recent reels per handle.** Not the full history.
- **Whole-skill flags if you want them:** `--ig-creators handle1,handle2`

### Instagram — profile lookup, non-reel posts, reel search
- **Status:** ✅ verified working 2026-08-29 (creator search for [[projects/event-content/campaigns/groundworks-sept5/README|groundworks-sept5]])
- **Profile:** `GET /v1/instagram/profile?handle=` — **two response shapes.** Read `follower_count` /
  `media_count`, and fall back to `edge_followed_by.count` / `edge_owner_to_timeline_media.count`.
  Reading only the first shape silently returns `None` for every second account.
- **Non-reel posts:** `GET /v2/instagram/user/posts?handle=` (the `v1` path returns 0). Needed for
  photo-only accounts, which `user/reels` reports as empty.
- **⚠️ Reel search is weak.** `GET /v2/instagram/reels/search?query=` wraps Google: **10 results max,
  no play counts**, and a different item shape (`owner`, `shortcode`, ISO `taken_at`). Fine for a
  sanity check, useless for discovery. In the 2026-08-29 run, **every** student creator found came
  from TikTok, none from this endpoint.
- **Follower-graph crawl is the discovery method that works:** pull `_user_reels` for known scene
  accounts, then read `media.usertags.in[].user.username`, `media.coauthor_producers[]`, and
  `@mentions` in the caption. Tally across accounts to rank people by how embedded they are.

### TikTok — hashtag search + keyword search + profile
- **Status:** ✅ verified working 2026-08-29
- **Hashtag:** `lib/tiktok.py` → `_hashtag_search(tag, token)`. Returns ~17–20 items, `aweme_list`.
- **Keyword:** `GET /v1/tiktok/search/keyword?query=&sort_by=relevance` → `search_item_list`,
  each entry nested under `aweme_info`. Returns ~30. Better recall than hashtags.
- **Profile:** `GET /v1/tiktok/profile?handle=` → `user` + `stats.followerCount`.
- **Profile videos:** `GET /v3/tiktok/profile/videos?handle=&sort_by=latest` → `aweme_list`, with
  `create_time` (unix), `statistics.play_count`, `aweme_id`. Post URL is
  `tiktok.com/@<handle>/video/<aweme_id>`.
- **Flags on the whole skill:** `--tiktok-hashtags`, `--tiktok-creators`

### Reddit · YouTube · Hacker News · GitHub · Polymarket · web grounding
- **Status:** ✅ active (8 sources reported by `python3 last30days.py --diagnose`)
- **Not configured:** GitHub token, OpenAI / Perplexity / xAI / OpenRouter keys, X/Twitter auth

### Health check
`python3 last30days.py --diagnose` — prints live source list and which credentials are present.
(The flag is `--diagnose`. There is no `--doctor` on the Python CLI.)

## Own-post metrics (the feedback loop)

### `_system/tools/pull_metrics.py` — dated performance snapshots
- **Status:** ✅ built and verified 2026-09-07 (49 posts, 6 accounts, one call)
- **Run:** `python3 _system/tools/pull_metrics.py --ig h1,h2 --tt h3 --out projects/<x>/metrics/<date>.json`
- **Returns per post:** date, url, caption, **plays, comments, shares**, and account followers.
- **⚠️ Likes are not trustworthy.** The API returns `like_count: 3` on reels where likes are
  hidden. Score on plays / comments / shares only.
- **Handles come from** [[_system/content-watchlist|content-watchlist]]. Scoring is
  [[_system/skills/campaign-loop/SKILL|campaign-loop]]; method is [[content-feedback-loop]].
- **This closes the "Analytics on his own accounts" gap below** for public metrics. Instagram
  *Insights* (reach, follows-from-post, saves) still needs a Meta connector and is still missing.

### Instagram — spoken transcript of any reel
- **Status:** ✅ verified 2026-09-07
- `GET /v2/instagram/media/transcript?url=https://instagram.com/reel/<code>` → `transcripts[0].text`
- **Why it matters:** the 58,900-play winner's mechanism was only visible in the transcript. The
  caption said nothing about Welcome Week; the first spoken line was the whole campaign.

## Watching video (not just reading captions)

- **Status:** ✅ verified working 2026-08-29 — a reel was downloaded, split to frames, and read
- **Tools:** `yt-dlp` and `ffmpeg`, both at `/opt/homebrew/bin/`
- **Recipe:**
  1. Get the direct CDN URL from the reel's `media.video_versions[0].url` — **no login needed**
  2. `curl -sL -o reel.mp4 "<url>"`
  3. `ffmpeg -i reel.mp4 -vf "fps=1/3,scale=480:-1" -frames:v 6 frame_%02d.jpg`
  4. Read the frames with the Read tool
- **Why it matters:** captions tell you what a post *said*; frames tell you what it *looked like*.
  The 2026-08-29 finding that cheap phone video beat cinematic 3.5x was only visible in the frames.
- **Spoken audio → text:** `lib/instagram.py` `fetch_captions()` pulls reel transcripts.

## Browsing

- **In-app browser** (`mcp__Claude_Browser__*`) — default. Already loaded, no login.
- **Claude in Chrome** (`mcp__claude-in-chrome__*`) — his real Chrome with logged-in sessions.
  Use only when the task needs a logged-in account. Requires the extension connected.

---

## School — Avenue to Learn (McMaster D2L Brightspace)

### Avenue to Learn — pull every course file + grades + announcements
- **Status:** ✅ verified working 2026-09-17 (5 courses, 85 files, 64.6 MB, zero failures)
- **Via:** Claude in Chrome, on his real Chrome (already signed in through Office 365 SSO — never type a password).
- **Login:** open `https://avenue.mcmaster.ca/` → click the "Login" link → lands on `https://avenue.cllmcmaster.ca/d2l/home`. That odd-looking `cllmcmaster` host **is** the real Avenue.
- **API versions:** `GET /d2l/api/versions/` → `lp` 1.63, `le` 1.97 as of Sep 2026.
- **Recipe (all `fetch` inside the Avenue tab, same-origin, so the session cookie rides along):**
  1. Courses: `/d2l/api/lp/1.63/enrollments/myenrollments/?orgUnitTypeId=3` → filter codes ending in the term (`2269` = Fall 2026).
  2. Per course `ou`: `/d2l/api/le/1.97/{ou}/content/toc` (walk `Modules` → `Topics`, `TypeIdentifier == "File"`).
  3. File bytes: `/d2l/api/le/1.97/{ou}/content/topics/{topicId}/file?stream=true`.
  4. Metadata: `/news/`, `/dropbox/folders/`, `/quizzes/`, `/grades/`, `/calendar/events/myEvents/?startDateTime=…&endDateTime=…`.
  5. Your groups: `/d2l/api/lp/1.63/users/whoami` → match `Identifier` inside `/d2l/api/lp/1.63/{ou}/groupcategories/{id}/groups/` `Enrollments`.
  6. Pack everything into one STORE zip in-page (hand-rolled CRC32 writer, no library), inject a visible link, **click it with the computer tool**.
- **⚠️ Gotchas:**
  - The new "Lessons" view has **no Download-all button**. Use the API.
  - A script-triggered `a.click()` download is silently blocked. It needs a real click.
  - His Chrome has **"Ask where to save each file" on** — a native Save dialog opens that the agent cannot see or click. Tell him to hit Save.
  - `javascript_tool` output truncates at ~1000 chars and blocks anything that looks like a URL with a query string. Return counts or filenames, not raw URLs.
  - Students get 403 on `/sections/` and quiz `/attempts/` — lab section and "did I finish the quiz" are not readable. Ask him.
  - `/overview` returns 404 on every course.
- **Output lives in:** `projects/fall-2026/` — `<course>/materials/`, `_avenue-meta/`, `_extracted/` (text via `pypdf` in a scratch venv; `.docx`/`.pptx` via unzip + XML strip).

### Avenue → OneNote + NotebookLM — incremental course sync
- **Status:** ✅ verified working 2026-09-21 (17 new files pulled; ~45 OneNote printouts; 5 NotebookLM notebooks, 67 sources)
- **Skill:** [[_system/skills/course-sync/SKILL|course-sync]] holds the full procedure.
- **No Save dialog any more:** `_system/tools/avenue_receiver.py` (localhost:8765) takes file bytes
  POSTed from the Avenue tab. `avenue_pull.js` diffs against `_avenue-meta/sync-state.json` by topic id + last-modified.
- **OneNote web:** resubmit the WOPI form with `target=_self` so the editor is top-level and scriptable,
  intercept `HTMLInputElement.prototype.click` so the file picker never opens, then `file_upload`.
  Menu items need a JS `.click()`. Never Cmd+Z (global undo).
- **NotebookLM** (now branded "Gemini Notebook", notebook.google.com): same picker intercept; one
  `file_upload` call takes many files (keep under 10 MB). Custom chat prompt up to 10,000 chars.
- **Blocked:** Mac OneNote app (computer-use access declined); Graph token via SharePoint (not allowed).

## Known gaps — things asked for that do NOT exist yet

- **Instagram / Meta ads tooling.** His `inbox/macd prompt.md` names a *"specialized claude ads tool"*
  to push content at McMaster students. **No such plugin is installed.** Meta has an Ads API but
  nothing is wired up. Paid targeting is currently a manual job in Ads Manager.
- **Instagram/TikTok creator *discovery* by school or city.** ScrapeCreators searches topics, hashtags
  and known handles. There is **no "find creators who attend McMaster" endpoint** — discovery has to
  come from hashtags, location tags, and follower-graph crawling, then verified by hand.
- **Meta / Instagram *Insights* — the private numbers.** `pull_metrics.py` gets the public side
  (plays, comments, shares). It cannot see the four things that actually decide a campaign:
  **reach split follower vs non-follower · follows-from-post · saves · audience age/gender/city.**
  *What it takes (his 2026-09-07 ask, "plug you directly into the meta analytics"):*
  1. IG account set to **Professional** and linked to a Facebook Page (likely already true for MACD).
  2. A Meta developer app with the **Instagram Graph API** product added.
  3. Permissions `instagram_basic` + `instagram_manage_insights` + `pages_read_engagement`.
  4. A **long-lived page token** (60 days, refreshable) stored beside the scraper key in
     `~/.config/last30days/.env` as `META_IG_TOKEN` + `META_IG_USER_ID`.
  5. Then `GET /{ig-user-id}/media?fields=insights.metric(reach,saved,shares,total_interactions)`.
  **Needs him logged in — an agent cannot complete the OAuth step.** Roughly 30 minutes of his
  time, once. Until then every score in [[content-feedback-loop]] uses public proxies and says so.
- **Vault backup / sync.** Still none ([[§ Next]]).

## Connectors needing authorization (unusable until he authorizes, in an interactive session)
Slack · Notion · Linear · Asana · Atlassian · ClickUp · Monday · GitHub · Datadog · PagerDuty

---

## System tooling (added 2026-09-19, v2 rebuild)

### Calendar — what does today actually look like
- **Status:** ✅ verified working 2026-09-19
- **Run:** `python3 _system/tools/today.py` · `python3 _system/tools/today.py 2026-09-24` · `--week`
- **Does:** parses `projects/fall-2026/fall-2026-school.ics` (plain events **and** weekly RRULEs),
  prints the day's blocks, then scans `projects/fall-2026/deadlines.md` for anything due in 10 days.
- **No dependencies.** Pure stdlib, so it runs anywhere including the future always-on PC.
- **Used by:** `prepare-day`, so the morning ping knows the real shape of the day.
- **⚠️ Limit:** reads the `.ics` file, not the live Outlook or Apple calendar. If his timetable
  changes, the `.ics` must be regenerated. Upstream Outlook sync is still broken → [[§ Next]].

### Session logging — automatic capture queue
- **Status:** ✅ verified working 2026-09-19
- **What:** a `SessionEnd` hook in `.claude/settings.json` runs `_system/tools/log-session.sh`,
  which appends one JSON line to `_system/session-log.jsonl` whenever a session in the vault ends.
- **Costs zero tokens.** It records *that* a session happened and where the transcript is. Nothing
  is read or summarised until `/wrap` runs.
- **Why:** insights used to die in transcripts. Now every session leaves a marker, and `wrap` or
  `review-day` files the durable parts later, in batch.
- **Fields:** `ts`, `session_id`, `transcript`, `cwd`, `reason`, `processed`.
- **⚠️ Fires only for sessions started inside the vault directory.** Work done elsewhere is not queued.

### Backup — git + iCloud bundle
- **Status:** ✅ local verified 2026-09-19 · ⏳ remote not yet pushed
- **Local:** the vault is a git repo. `git add -A && git commit` after structural work.
- **Off-machine:** `git bundle create ~/Library/Mobile\ Documents/com~apple~CloudDocs/streamline-backups/streamline-$(date +%F).bundle --all`
- **Restore from a bundle:** `git clone <bundle-path> streamline-restored`
- **⚠️ Remote is the gap.** `gh` is installed but not authenticated. One command from him:
  `gh auth login`, then `gh repo create streamline --private --source=. --push`.

### Wayfinder — planning when the end state is fuzzy
- **Status:** ⏳ not installed yet → [[§ Next]] loop 6
- **What:** Matt Pocock's Claude Code planning skill. Treats what cannot be decided yet as **fog on
  a shared map** instead of burying it under reasonable defaults. It finds the frontier of what is
  decidable now, dispatches child sessions for exploration, and synthesises back into one spec.
- **Best fit here:** **capstone** — a large project where the end state genuinely is not settled.
  Also migration-shaped or greenfield work.
- **Why it matters for him:** it is a counterweight tool. It converts "too many possibilities" into
  "here is what can be decided today," which is exactly design rule 3 in [[§ Compass]].
- **Install:** from `github.com/mattpocock/skills`, path `skills/engineering/wayfinder`.
- **Pairs with:** the `project` skill — `project` opens the folder, Wayfinder plans the fog.

### Calendar splitting — avoid duplicating Outlook
- **Status:** ✅ verified working 2026-09-20
- **Run:** `python3 _system/tools/split-calendar.py`
- **Why:** McMaster's timetable→Outlook sync started working 2026-09-20, so Outlook now owns
  classes, tutorials and labs with rooms. Importing the full generated `.ics` on top would
  **duplicate every class**. This splits it so the two calendars never overlap.
- **Produces:** `fall-2026-deadlines.ics` (13 events — DUE dates, midterms, demo day, his own
  targets) and `fall-2026-blocks.ics` (112 — deep blocks, home blocks, Sunday plan, quiz nights).
  189 class events are dropped because Outlook already has them.
- **Re-run it** whenever `deadlines.md` changes, then re-import.
- **⚠️ Import is manual and one-way.** Outlook does not subscribe to a local file. A changed
  deadline means regenerate, delete the old imported calendar, re-import.

### Writing to Outlook calendar — NOT currently possible
- **Status:** ❌ checked 2026-09-20, no clean path
- The official **Microsoft 365 connector** is read-only for calendar: `outlook_calendar_search`
  and `find_meeting_availability`. There is **no create_event**. Claude cannot add events with it.
- Community Outlook/Graph MCP servers exist but need an **Azure app registration** on McMaster's
  tenant, which a student account usually cannot consent to alone.
- **Working alternative:** the `.ics` route above. Zero auth, works today.

### Wayfinder — planning when the end state is fuzzy
- **Status:** ✅ installed and wired 2026-09-20
- **What:** Matt Pocock's planning skill. Treats what cannot be decided yet as **fog on a shared
  map** instead of guessing at defaults. One ticket per open decision, worked one at a time.
- **Where:** `_system/skills/wayfinder/` (symlinked into `.claude/skills/` in both repos).
- **How it picks a tracker:** it reads `wayfinder-tracker.md` at the root of whatever repo you
  run it in. No file there → falls back to `_system/skills/wayfinder/issue-tracker.md`, the
  vault default (local markdown, map inside `projects/<project>/wayfinder/`).
- **Capstone runs on GitHub:** `github.com/omnisaf/capstone-4oi6a`, local clone at
  `~/Documents/academics/capstone-4oi6a`. Map and tickets are GitHub issues so groupmates can
  read the decision record with no tooling. Labels already created.
- **⚠️ Run it from the right directory.** `gh` infers the repo from `git remote -v`. Running
  `/wayfinder` inside the vault would target `omnisaf/streamline` — his private life. Capstone
  work happens in `~/Documents/academics/capstone-4oi6a`.
- **Pairs with:** the `project` skill — `project` opens the folder, Wayfinder clears the fog.
