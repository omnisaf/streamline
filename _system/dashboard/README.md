# STREAMLINE dashboard — how it works

`generate.py` walks the vault, parses the markdown, and emits one self-contained
`dashboard.html` at the vault root. No dependencies, no network, no build step.

```
python3 _system/dashboard/generate.py   # run from the vault root
open dashboard.html
```

- **Python 3 standard library only.** No pip, no external YAML parser (there is a
  small tolerant frontmatter parser in the script). macOS ships `python3`.
- **Output is fully offline.** All CSS and JS are inlined; the file opens over
  `file://` in any modern browser with zero network calls.
- **Read-only.** The generator writes exactly one file — `dashboard.html`. It never
  touches vault content.

## Ownership

This tool owns only: `_system/dashboard/` (this folder), `_system/skills/dashboard/`,
and the generated `dashboard.html`. It must not edit any other file.

## Architecture (one file, top to bottom)

1. **Vault location** — the script finds the vault as its own `../../` and walks it
   with `os.walk`, skipping `.obsidian`, `_archive`, `.git`, `.trash`,
   `node_modules`.
2. **Parsing** — `parse_frontmatter` (tolerant: scalars, inline `[lists]`, block
   lists, block scalars `>-`/`|`), `extract_wikilinks` (handles `[[t]]`,
   `[[t|alias]]`, `[[path/to/t|alias]]`, escaped `\|` in tables, `#heading` /
   `^block` suffixes), `count_tasks` (checkboxes).
3. **Areas** — `area_of(rel)` maps each path to one of ten areas
   (spine / daily / stream1 / stream2 / philosophy / money / memory / projects /
   system / misc). Each area has a light + dark hex from a CVD-checked categorical
   palette. This is the graph's color coding and the legend.
4. **Graph** — `build_graph` resolves every wikilink to a target note
   (Obsidian-style: full-path match first, then basename, disambiguated by same
   folder → shortest path) and produces `nodes` + `links` for the interactive
   canvas.
5. **Well-known-file extractors** — one function per panel data source
   (`get_now`, `get_daily`, `get_ledger`, `get_decision`, `get_onboarding`,
   `get_open_loops`, `get_philosophy`, `get_skills`, `get_routines`,
   `get_applications`, `get_projects`). Each is wrapped in `safe()` so a failure or
   a missing file degrades to an empty panel instead of crashing the run.
6. **HTML/CSS/JS assembly** — `build_html` renders the panels server-side (so the
   page has real, grep-able markup and works even with JS disabled, except the
   graph), then embeds three JSON blobs (`graph-data`, `area-data`, `philo-data`)
   consumed by the inline vanilla-JS force-directed graph.

## Graceful-degradation contract

The vault evolves (another agent is migrating a knowledge base into `memory/`).
The generator must never hard-code note names and must survive missing/renamed
files:

- **Structure is discovered, never assumed.** New folders, projects, skills, and
  memory domains appear automatically on the next run — they are found by walking
  the tree, not from a hard-coded list.
- **Well-known FILES are referenced by name but optional.** `_system/Now.md`,
  `daily/`, `LEDGER.md`, `DECISION BRIEF.md`, `_STATE.md`, `§ Open Loops.md`,
  `daily-routines.md` are looked up by path. If any is missing or its shape
  changed, its extractor returns `None`/empty and the panel renders a neutral
  "not found" / empty state. Nothing errors, nothing is fabricated.
- **The graph is always valid.** Unresolved wikilinks are simply dropped as edges;
  they never crash the build.
- **Rendering cap.** Above 500 nodes the graph shows an on-canvas hint to filter by
  area (the force sim is O(n²) per tick — comfortable well past the current vault,
  but the area-filter chips let you thin it out on very large graphs).

## Extending a panel

1. Write a `get_<thing>()` extractor near the others. Read files defensively
   (`if not p.exists(): return None`), parse with the existing helpers, return a
   plain dict/list.
2. Add it to the `ctx` dict in `main()` wrapped in `safe(...)`.
3. Render it in `build_html` as an HTML string, and drop it into the layout
   (reuse the `.panel`, `.kv`, `.meter`, `.pill`, `.arms-card` classes already in
   `build_css`).
4. Re-run the generator and reload `dashboard.html`.

To add a **new area color**, extend the `AREAS` dict (label + light + dark hex) and
the `area_of` mapping — the legend, node colors, and side-panel dots update
automatically.

## The interactive graph (client side)

Vanilla JS on a 2D canvas — no library. A cooling force simulation (all-pairs
repulsion + link springs + centering gravity) lays the nodes out; the render loop
draws links then nodes, colored by area. Interactions: scroll to zoom (to cursor),
drag the background to pan, drag a node to reposition (pins it while held), click a
node to open the side panel (frontmatter + inbound/outbound links + an
`obsidian://open` deep link), area-filter chips, and a search box that highlights
matches. A theme toggle (dark ⇄ light, persisted in `localStorage`) recolors
everything live.
