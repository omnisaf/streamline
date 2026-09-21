---
name: course-sync
title: course-sync
type: skill
status: active
created: 2026-09-21
description: Check Avenue for new course files, save them to the vault, then put them in OneNote (as printouts, one page per file) and in the matching NotebookLM notebook. Silent when nothing is new.
when-to-use: When the user says "sync my courses", "check avenue", "anything new on avenue", or after an Avenue Pulse ping about new content. Needs Chrome open and signed in to Avenue, OneNote web and NotebookLM.
cadence: on-demand (can be scheduled once the always-on PC is up)
reads:
  - projects/fall-2026/_avenue-meta/sync-state.json
  - projects/fall-2026/_avenue-meta/toc-latest.json
  - projects/fall-2026/notebooklm/chat-instructions.md
writes:
  - projects/fall-2026/<course>/materials/
  - projects/fall-2026/_avenue-meta/ (toc-latest, news-latest, sync-state)
  - projects/fall-2026/log.md (## entry only)
tools:
  - _system/tools/avenue_receiver.py
  - _system/tools/avenue_pull.js
  - _system/tools/course_sync.py
tags: [skill, school, avenue, onenote, notebooklm]
---

# course-sync

Avenue → vault → OneNote + NotebookLM. **Report only what changed.** If nothing is new, say
"Nothing new on Avenue." and stop.

All browser work is **Claude in Chrome**. Never type a password. Never click "Delete" on anything
you did not create in this run.

## 1 · Pull from Avenue (about 1 minute)

1. Start the receiver (background): `python3 _system/tools/avenue_receiver.py`
   It listens on `127.0.0.1:8765` and only writes inside `projects/fall-2026/`.
2. Open a tab on `https://avenue.cllmcmaster.ca/d2l/home` (the session is already signed in).
3. Run the whole of `_system/tools/avenue_pull.js` in that tab with `javascript_tool`.
   It returns `files · new/changed · saved` plus a list. It saves `toc-latest.json` and `news-latest.json`.
4. `python3 _system/tools/course_sync.py plan` → JSON with `onenote_pages` and `notebooklm_uploads`.
   The routing rules live in that script (Ethics → no OneNote; textbook chapters, code, zips,
   old project archives, other lab sections → skipped; question + solution → one page).
5. Read new announcements in `news-latest.json` (dates after the last log entry). Mention only
   ones with a date, a deadline change, or a file.

## 2 · OneNote (FALL 2026 notebook)

The editor is a cross-origin iframe, so it cannot be scripted from the SharePoint page. Fix:

1. Open the notebook (onenote.com/notebooks → FALL 2026). In that SharePoint tab run:
   `const f=document.querySelector('form[target=WebApplicationFrame]'); f.target='_self'; f.submit();`
   The tab becomes `cac-onenote.officeapps.live.com/...` — now same-origin and scriptable.
2. Install the file-picker intercept once per page load (stops the native Finder dialog):
   ```js
   const oc=HTMLInputElement.prototype.click; HTMLInputElement.prototype.click=function(){
     if(this.type==='file'){ if(!this.isConnected) document.body.appendChild(this); return; } return oc.call(this); };
   window.__pp=()=>{document.querySelectorAll('input[type=file]').forEach(i=>i.remove());
     const m=[...document.querySelectorAll('[role=menuitem]')].find(e=>e.textContent.includes('Insert File Printout'));
     return m?(m.click(),'clicked'):'nomenu'};
   ```
3. Per page: click the section → click the **last page** in the list (new pages go after the
   selected one) → `+ Add page` → type the title → `Return` (moves into the body) → click the
   **Insert** tab → click **File ▾** → wait 2 s → `javascript_tool: __pp()` → `find "file input"`
   → `file_upload` with the file. For a Q + Sol page, wait ~7 s, then repeat Insert → File → `__pp()`
   → upload the solution. It lands under the first file.
4. Check a page: `[...new Set([...document.querySelectorAll('img[alt]')].map(e=>e.alt))]` lists the
   printed files.

**Gotchas (all hit on 2026-09-21):**
- Clicking the page body flips the ribbon back to **Home**. Always click **Insert** again before File.
- Clicking the menu item by coordinates often does nothing. Use `__pp()` (JS click) instead.
- Sometimes a section drops to **Viewing / Read-Only** right after "Add page". Fix: click another
  section, click back. The new page is there, untitled — click its title and type.
- **Never press Cmd+Z.** OneNote web undo is global and will undo uploads on other pages.
  If text lands in the wrong place, triple-click that line and press Delete.
- Big PDFs (3–5 MB) need 15–20 s before the next action.
- Page order: drag the page in the page list. Drops land after the row under the pointer.

## 3 · NotebookLM (notebook.google.com — "Gemini Notebook")

One notebook per course. URLs are in `course_sync.py` (`COURSES`).

1. Open the notebook URL. Install the same `HTMLInputElement.prototype.click` intercept.
2. `find "Add source"` → click → `find "Upload files"` → click → `find "file input"` →
   `file_upload` with **all** new files for that course in one call (keep each call under 10 MB).
   PDF, DOCX, PPTX, MD and TXT all work.
3. A new course notebook also needs: rename (triple-click the title, Cmd+A, type
   `<CODE> - <name>`, Return) and chat setup (sliders icon → **Custom** → paste
   `projects/fall-2026/notebooklm/chat-instructions.md` → Save). Not needed for Capstone or Ethics.
- On the home page the first click on "Create new" is often ignored. Click again after 5 s.

## 4 · Close

1. `python3 _system/tools/course_sync.py mark <topic ids that went through>`
2. Append to `projects/fall-2026/log.md`: date, files added per course, anything that failed.
3. Stop the receiver. Close the tabs you opened.
4. Tell him, short: what is new per course, and the one announcement that matters (if any).

## Trigger options

- **Now:** he says "sync my courses".
- **Scheduled:** a daily desktop scheduled task running this skill. Works only while the PC is on
  and Chrome is signed in. Nothing new = silent.
- **Push (Avenue Pulse):** Pulse has no public API or webhook for students. The workable hook is
  Avenue **Notifications → Email → "Content – new/updated"**, then a mail rule, then this skill.
  Brightspace's Valence API is what `avenue_pull.js` already uses; polling it is cheap.
