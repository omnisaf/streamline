#!/usr/bin/env python3
"""
STREAMLINE dashboard generator.

Walks the vault, parses markdown (tolerant YAML frontmatter, [[wikilinks]],
headings, task checkboxes), and emits ONE self-contained `dashboard.html` at the
vault root: all CSS/JS inline, no CDN, no network, works offline via file://.

Design contract (see _system/dashboard/README.md):
  - Python 3 standard library ONLY. No pip, no external YAML lib.
  - Structure is DISCOVERED dynamically (walk the tree). Well-known FILES may be
    referenced by name but every one degrades gracefully if missing/changed.
  - This script owns only: _system/dashboard/, dashboard.html (output).

Run from the vault root:   python3 _system/dashboard/generate.py
Then:                      open dashboard.html
"""

import os
import re
import sys
import json
import html
import datetime
from pathlib import Path

# ---------------------------------------------------------------------------
# Locate the vault root. This file lives at <vault>/_system/dashboard/generate.py
# ---------------------------------------------------------------------------
SCRIPT = Path(__file__).resolve()
VAULT = SCRIPT.parent.parent.parent            # <vault>/
OUT = VAULT / "dashboard.html"

SKIP_DIRS = {".obsidian", "_archive", ".git", ".trash", "node_modules"}

# Area taxonomy -> (label, light-hex, dark-hex). Colors are a validated
# categorical palette (dataviz skill reference palette; CVD-checked ordering).
AREAS = {
    "spine":      ("Spine",          "#2a78d6", "#3987e5"),
    "daily":      ("Daily",          "#1baf7a", "#199e70"),
    "stream1":    ("Music / Events", "#e87ba4", "#d55181"),
    "stream2":    ("Efficient AI",   "#4a3aa7", "#9085e9"),
    "philosophy": ("Philosophy",     "#eda100", "#e0b53a"),
    "money":      ("Money",          "#0a8a0a", "#22a822"),
    "projects":   ("Projects",       "#eb6834", "#f0824f"),
    "system":     ("System",         "#e34948", "#e66767"),
    "memory":     ("Memory",         "#6da7ec", "#6da7ec"),
    "misc":       ("Misc",           "#8f8d86", "#a4a29a"),
}


# ---------------------------------------------------------------------------
# Tolerant markdown / frontmatter parsing
# ---------------------------------------------------------------------------
def read_text(path):
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""


def _strip_quotes(s):
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ("'", '"'):
        return s[1:-1]
    return s


def parse_frontmatter(text):
    """Return (dict, body). Tolerant: handles scalars, inline [lists], block
    (indented) lists, and block scalars (>-, |). No external YAML lib."""
    if not text.startswith("---"):
        return {}, text
    lines = text.split("\n")
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, text
    fm = lines[1:end]
    body = "\n".join(lines[end + 1:])
    data = {}
    key = None
    i = 0
    while i < len(fm):
        line = fm[i]
        if not line.strip():
            i += 1
            continue
        # list item belonging to the current key
        m = re.match(r"^\s*-\s+(.*)$", line)
        if m and key is not None and isinstance(data.get(key), list):
            data[key].append(_strip_quotes(m.group(1)))
            i += 1
            continue
        km = re.match(r"^([A-Za-z0-9_\- ]+):\s*(.*)$", line)
        if km:
            key = km.group(1).strip()
            val = km.group(2).strip()
            if val in (">-", ">", "|", "|-", ">+", "|+"):
                block = []
                j = i + 1
                while j < len(fm) and (fm[j].startswith("  ") or fm[j].strip() == ""):
                    block.append(fm[j].strip())
                    j += 1
                data[key] = " ".join(x for x in block if x)
                i = j
                continue
            if val == "":
                data[key] = []          # tentative; list items may follow
            elif val.startswith("[") and val.endswith("]"):
                inner = val[1:-1].strip()
                data[key] = [_strip_quotes(x) for x in inner.split(",") if x.strip()]
            else:
                data[key] = _strip_quotes(val)
            i += 1
            continue
        i += 1
    # collapse tentative-empty lists that never got items -> ""
    for k, v in list(data.items()):
        if v == []:
            data[k] = ""
    return data, body


WIKILINK_RE = re.compile(r"\[\[([^\[\]]+?)\]\]")


def extract_wikilinks(text):
    """Return list of raw link targets (alias + heading/block stripped)."""
    out = []
    for inner in WIKILINK_RE.findall(text):
        inner = inner.replace("\\|", "|")          # escaped pipe in tables
        target = inner.split("|", 1)[0].strip()    # drop alias
        target = target.split("#", 1)[0]           # drop heading
        target = target.split("^", 1)[0]           # drop block ref
        target = target.strip()
        if target:
            out.append(target)
    return out


def count_tasks(text):
    done = len(re.findall(r"^\s*[-*]\s+\[[xX]\]", text, re.M))
    open_ = len(re.findall(r"^\s*[-*]\s+\[ \]", text, re.M))
    return open_, done


# ---------------------------------------------------------------------------
# Area classification (by path)
# ---------------------------------------------------------------------------
def area_of(rel):
    parts = rel.replace("\\", "/").split("/")
    top = parts[0]
    if top == "daily":
        return "daily"
    if top == "projects":
        return "projects"
    if top == "_system":
        return "system"
    if top == "memory":
        d = parts[1] if len(parts) > 1 else ""
        if d.startswith("stream-1"):
            return "stream1"
        if d.startswith("stream-2"):
            return "stream2"
        if d.startswith("frameworks"):
            return "philosophy"
        if d.startswith("money"):
            return "money"
        return "memory"
    if top in ("inbox", "pkb"):
        return "misc"
    if len(parts) == 1:
        return "spine"
    return "misc"


# ---------------------------------------------------------------------------
# Walk the vault -> notes[]
# ---------------------------------------------------------------------------
def walk_notes():
    notes = []
    for root, dirs, files in os.walk(VAULT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            if not fn.endswith(".md"):
                continue
            p = Path(root) / fn
            rel = str(p.relative_to(VAULT)).replace("\\", "/")
            text = read_text(p)
            fm, body = parse_frontmatter(text)
            notes.append({
                "rel": rel,
                "name": Path(rel).stem,                 # basename w/o ext
                "fm": fm,
                "body": body,
                "text": text,
                "links": extract_wikilinks(text),
                "area": area_of(rel),
            })
    return notes


def build_graph(notes):
    """Resolve wikilinks -> node/link lists for the interactive graph."""
    by_rel = {n["rel"]: n for n in notes}
    # basename index (Obsidian-style name resolution)
    by_name = {}
    for n in notes:
        by_name.setdefault(n["name"].lower(), []).append(n["rel"])
    # relpath-without-ext index
    by_relnoext = {n["rel"][:-3].lower(): n["rel"] for n in notes}

    def resolve(target, src_rel):
        t = target.replace("\\", "/").strip()
        tl = t.lower()
        if tl.endswith(".md"):
            tl = tl[:-3]
        if "/" in t:
            if tl in by_relnoext:
                return by_relnoext[tl]
            for rel_noext, rel in by_relnoext.items():
                if rel_noext.endswith("/" + tl):
                    return rel
            # fall through to basename of the path
            tl = tl.rsplit("/", 1)[-1]
        cands = by_name.get(tl)
        if not cands:
            return None
        if len(cands) == 1:
            return cands[0]
        # disambiguate: prefer same folder as source, else shortest path
        src_dir = src_rel.rsplit("/", 1)[0] if "/" in src_rel else ""
        same = [c for c in cands if (c.rsplit("/", 1)[0] if "/" in c else "") == src_dir]
        if same:
            return same[0]
        return sorted(cands, key=lambda c: (c.count("/"), len(c)))[0]

    idx = {n["rel"]: i for i, n in enumerate(notes)}
    out_sets = [set() for _ in notes]
    in_sets = [set() for _ in notes]
    edge_set = set()
    for n in notes:
        si = idx[n["rel"]]
        for tgt in n["links"]:
            dest = resolve(tgt, n["rel"])
            if dest is None or dest == n["rel"]:
                continue
            di = idx[dest]
            out_sets[si].add(di)
            in_sets[di].add(si)
            edge_set.add((si, di) if si < di else (di, si))

    nodes = []
    for i, n in enumerate(notes):
        fm = n["fm"]
        nodes.append({
            "i": i,
            "id": n["rel"],
            "label": fm.get("title") or n["name"],
            "area": n["area"],
            "deg": len(out_sets[i]) + len(in_sets[i]),
            "out": sorted(out_sets[i]),
            "in": sorted(in_sets[i]),
            "fm": {k: fm.get(k) for k in ("type", "status", "created", "cadence")
                   if fm.get(k)},
        })
    links = [{"s": a, "t": b} for (a, b) in sorted(edge_set)]
    return nodes, links


# ---------------------------------------------------------------------------
# Well-known-file extractors (each degrades gracefully)
# ---------------------------------------------------------------------------
def first_line_after(pattern, text, flags=re.M):
    m = re.search(pattern, text, flags)
    return m.group(1).strip() if m else ""


def get_now():
    p = VAULT / "_system" / "Now.md"
    if not p.exists():
        return None
    t = read_text(p)
    period = first_line_after(r"\*\*Current period:\*\*\s*(.+)", t)
    priorities = first_line_after(r"\*\*Priorities[^:]*:\*\*\s*(.+)", t)
    updated = first_line_after(r"\*\*Last updated:\*\*\s*(.+)", t)
    # strip wikilink/markdown noise lightly for display
    period = re.sub(r"[`*]", "", period)
    return {"period": period, "priorities": priorities, "updated": updated}


def get_daily():
    d = VAULT / "daily"
    info = {"count": 0, "streak": 0, "today": None, "latest": None,
            "brief": False, "dump": False, "notes": []}
    if not d.exists():
        return info
    dates = []
    for p in d.glob("*.md"):
        if p.stem.startswith("_"):
            continue
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", p.stem)
        if not m:
            continue
        try:
            dt = datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            continue
        dates.append((dt, p))
    dates.sort()
    info["count"] = len(dates)
    info["notes"] = [dt.isoformat() for dt, _ in dates]
    if not dates:
        return info
    info["latest"] = dates[-1][0].isoformat()
    # consecutive streak ending at the latest note
    have = {dt for dt, _ in dates}
    cur = dates[-1][0]
    streak = 0
    while cur in have:
        streak += 1
        cur = cur - datetime.timedelta(days=1)
    info["streak"] = streak
    # today's (or latest) note section presence
    today = datetime.date.today()
    target = None
    for dt, p in dates:
        if dt == today:
            target = p
    show = target if target else dates[-1][1]
    info["shown"] = show.stem
    info["is_today"] = target is not None
    t = read_text(show)

    def section_filled(name):
        m = re.search(r"^##\s+" + re.escape(name) + r"\s*$(.*?)(?=^##\s|\Z)",
                      t, re.M | re.S)
        if not m:
            return False
        for ln in m.group(1).split("\n"):
            s = ln.strip()
            if not s or s == "-" or s.startswith("*") or s.startswith("<!--"):
                continue
            return True
        return False

    info["brief"] = section_filled("Brief")
    info["dump"] = section_filled("Dump")
    return info


def get_ledger():
    p = VAULT / "memory" / "money-and-opportunities" / "LEDGER.md"
    if not p.exists():
        return None
    t = read_text(p)

    def money(field):
        m = re.search(r"\*\*" + field + r":\*\*\s*\$?([\d,]+)", t)
        return int(m.group(1).replace(",", "")) if m else None

    cap = money("Cap") or 200
    spent = money("Spent")
    spent = 0 if spent is None else spent
    # live bet: look at the "Current live bet" section
    sec = re.search(r"##\s*Current live bet(.*?)(?=^##\s|\Z)", t, re.M | re.S)
    live = None
    if sec and re.search(r"\bNONE\b", sec.group(1)):
        live = None
    elif sec:
        m = re.search(r"Bet name\s*\|\s*([^|\n]+)", sec.group(1))
        if m and m.group(1).strip() not in ("—", "-", ""):
            live = m.group(1).strip()
    return {"cap": cap, "spent": spent, "live": live}


def get_decision():
    p = VAULT / "memory" / "money-and-opportunities" / "DECISION BRIEF.md"
    if not p.exists():
        return None
    t = read_text(p)
    fm, body = parse_frontmatter(t)
    status = fm.get("status", "")
    rec = first_line_after(r"##\s*The recommendation\s*\n+\**(.+)", t)
    rec = re.sub(r"[`*\[\]]", "", rec)
    return {"status": status,
            "awaiting": "awaiting" in status.lower(),
            "recommendation": rec}


def get_onboarding():
    p = VAULT / "_system" / "onboarding" / "_STATE.md"
    if not p.exists():
        return None
    t = read_text(p)
    overall = first_line_after(r"\*\*Overall status:\*\*\s*`?([^`\n]+)`?", t)
    tracks = []
    for line in t.split("\n"):
        m = re.match(r"^\|\s*\[\[([^\]|]+?)(?:\|[^\]]+)?\]\]\s*\|\s*([^|]+?)\s*\|"
                     r"\s*(\d+)\s*\|\s*(\d+)\s*\|", line)
        if m:
            name = m.group(1).strip()
            status = m.group(2).strip()
            nextq = int(m.group(3))
            total = int(m.group(4))
            done = max(0, nextq - 1)
            if status == "done":
                done = total
            tracks.append({"name": name, "status": status,
                           "done": done, "total": total})
    return {"overall": overall.strip(), "tracks": tracks}


def get_open_loops():
    p = VAULT / "§ Open Loops.md"
    if not p.exists():
        return None
    t = read_text(p)
    deferred = len(re.findall(r"^###\s+", t, re.M))
    someday = 0
    sec = re.search(r"##\s*Someday.*?\n(.*?)(?=^##\s|\Z)", t, re.M | re.S)
    if sec:
        someday = len(re.findall(r"^\s*-\s+\S", sec.group(1), re.M))
    return {"deferred": deferred, "someday": someday, "total": deferred + someday}


def get_philosophy():
    d = VAULT / "memory" / "frameworks-and-philosophy"
    cards = []
    if not d.exists():
        return cards
    for p in sorted(d.glob("*.md")):
        t = read_text(p)
        fm, body = parse_frontmatter(t)
        # first real paragraph of the body
        para = ""
        for chunk in re.split(r"\n\s*\n", body):
            c = chunk.strip()
            c = re.sub(r"^#+\s*.*$", "", c, flags=re.M).strip()
            # cards open with an "## In his words" block: unwrap the quote so the
            # dashboard shows his sentence, not the markdown markers
            c = re.sub(r"^>\s?", "", c, flags=re.M).strip()
            # drop the trailing "— *source, date*" attribution line
            c = re.sub(r"\n\s*—\s.*$", "", c).strip()
            if c and not c.startswith("Related:"):
                para = c
                break
        para = re.sub(r"\s+", " ", para)
        para = re.sub(r"[*`]", "", para)
        if len(para) > 240:
            para = para[:237].rstrip() + "…"
        cards.append({"title": fm.get("title") or p.stem,
                      "rel": str(p.relative_to(VAULT)).replace("\\", "/"),
                      "text": para})
    return cards


def get_skills():
    d = VAULT / "_system" / "skills"
    skills = []
    if not d.exists():
        return skills
    for sub in sorted(d.iterdir()):
        f = sub / "SKILL.md"
        if not f.exists():
            continue
        fm, _ = parse_frontmatter(read_text(f))
        skills.append({
            "name": fm.get("name") or sub.name,
            "status": fm.get("status", "active"),
            "cadence": fm.get("cadence", ""),
            "when": fm.get("when-to-use", ""),
            "desc": fm.get("description", ""),
            "rel": str(f.relative_to(VAULT)).replace("\\", "/"),
        })
    return skills


def get_routines():
    p = VAULT / "_system" / "routines" / "daily-routines.md"
    routines = []
    if not p.exists():
        return routines
    t = read_text(p)
    for m in re.finditer(r"^###\s+([^\n—-]+?)\s*[—-]\s*(.+)$", t, re.M):
        routines.append({"name": m.group(1).strip(), "when": m.group(2).strip()})
    return routines


def get_applications():
    d = VAULT / "_system" / "applications"
    apps = []
    if not d.exists():
        return apps
    for p in sorted(d.glob("*.md")):
        fm, _ = parse_frontmatter(read_text(p))
        apps.append({"name": fm.get("title") or p.stem,
                     "status": fm.get("status", "")})
    return apps


def get_projects():
    d = VAULT / "projects"
    projects = []
    if not d.exists():
        return projects
    for sub in sorted(d.iterdir()):
        if not sub.is_dir() or sub.name in SKIP_DIRS:
            continue
        readme = sub / "README.md"
        if not readme.exists():
            continue
        fm, body = parse_frontmatter(read_text(readme))
        # one-line summary = first real paragraph of the README body
        summary = ""
        for chunk in re.split(r"\n\s*\n", body):
            c = chunk.strip()
            c = re.sub(r"^#+.*$", "", c, flags=re.M).strip()
            if c:
                summary = re.sub(r"\s+", " ", re.sub(r"[*`\[\]]", "", c))
                break
        if len(summary) > 200:
            summary = summary[:197].rstrip() + "…"
        # last log line
        last_log = ""
        log = sub / "log.md"
        if log.exists():
            lt = read_text(log)
            m = re.search(r"^\s*[-*]\s+\**\s*(\d{4}-\d{2}-\d{2}.*)$", lt, re.M)
            if m:
                last_log = re.sub(r"[*`]", "", m.group(1)).strip()
                if len(last_log) > 180:
                    last_log = last_log[:177].rstrip() + "…"
        projects.append({
            "name": sub.name,
            "title": fm.get("title") or sub.name,
            "status": fm.get("status", ""),
            "summary": summary,
            "last_log": last_log,
        })
    return projects


# ---------------------------------------------------------------------------
# HTML assembly
# ---------------------------------------------------------------------------
def esc(s):
    return html.escape(str(s if s is not None else ""))


STATUS_TONE = {
    "active": "good", "executing": "good", "done": "good", "complete": "good",
    "in-progress": "warn", "seeded": "warn", "living": "info",
    "not-started": "muted", "awaiting-user-approval": "warn",
    "shelved": "bad", "seed": "muted",
}


def status_pill(status):
    tone = STATUS_TONE.get(str(status).lower(), "info")
    return f'<span class="pill pill-{tone}">{esc(status or "—")}</span>'


def obs_link(rel):
    from urllib.parse import quote
    return f"obsidian://open?vault=streamline&file={quote(rel)}"


def build_html(ctx):
    nodes = ctx["nodes"]
    links = ctx["links"]
    now = ctx["now"]
    daily = ctx["daily"]
    ledger = ctx["ledger"]
    decision = ctx["decision"]
    onb = ctx["onboarding"]
    loops = ctx["loops"]
    cards = ctx["philosophy"]
    skills = ctx["skills"]
    routines = ctx["routines"]
    apps = ctx["applications"]
    projects = ctx["projects"]
    gen_at = ctx["generated_at"]

    memory_count = sum(1 for n in nodes if n["area"] in
                       ("stream1", "stream2", "philosophy", "money", "memory"))
    active_skills = sum(1 for s in skills if s["status"] == "active")

    # ---- header ----
    period = now["period"] if now else "period not set — run /plan-period"
    streak = daily["count"]
    consec = daily.get("streak", 0)

    # ---- ARMS row ----
    next_routine = routines[0]["name"] + " · " + routines[0]["when"] if routines else "—"
    arms = f"""
    <div class="arms">
      <div class="arms-card" style="--c:var(--a-system)">
        <div class="arms-k">Applications</div>
        <div class="arms-v">{len(apps)}</div>
        <div class="arms-s">connectors declared · manual fallback ships regardless</div>
      </div>
      <div class="arms-card" style="--c:var(--a-daily)">
        <div class="arms-k">Routines</div>
        <div class="arms-v">{len(routines)}</div>
        <div class="arms-s">next: {esc(next_routine)}</div>
      </div>
      <div class="arms-card" style="--c:var(--a-memory)">
        <div class="arms-k">Memory</div>
        <div class="arms-v">{memory_count}</div>
        <div class="arms-s">notes across {len(set(n['area'] for n in nodes if n['area'] in ('stream1','stream2','philosophy','money','memory')))} domains</div>
      </div>
      <div class="arms-card" style="--c:var(--a-projects)">
        <div class="arms-k">Skills</div>
        <div class="arms-v">{active_skills}</div>
        <div class="arms-s">{len(skills)} total · all self-describing</div>
      </div>
    </div>"""

    # ---- Today ----
    if daily.get("shown"):
        which = "Today" if daily.get("is_today") else "Latest daily"
        brief = ('<span class="pill pill-good">filled</span>' if daily["brief"]
                 else '<span class="pill pill-muted">awaiting prepare-day</span>')
        dump = ('<span class="pill pill-good">filled</span>' if daily["dump"]
                else '<span class="pill pill-muted">awaiting your dump</span>')
        ran = daily["brief"] or daily["dump"]
        ritual = ('<span class="pill pill-good">ritual has run</span>' if ran
                  else '<span class="pill pill-warn">ritual not run yet</span>')
        today_html = f"""
        <div class="row"><span class="muted">{which}</span>
          <b>{esc(daily['shown'])}</b> {ritual}</div>
        <div class="kv"><span>Brief</span>{brief}</div>
        <div class="kv"><span>Dump</span>{dump}</div>
        <div class="muted small">Streak: {consec} consecutive · {streak} days active total</div>
        """
    else:
        today_html = '<div class="muted">No daily notes yet. Say "prepare my day" to start.</div>'

    # ---- Money ----
    if ledger:
        pct = min(100, round(100 * ledger["spent"] / ledger["cap"])) if ledger["cap"] else 0
        live = ledger["live"] or "NONE"
        live_tone = "good" if ledger["live"] else "muted"
        await_flag = ""
        if decision and decision["awaiting"]:
            await_flag = ('<div class="kv"><span>Decision brief</span>'
                          '<span class="pill pill-warn">awaiting your approval</span></div>')
            if decision["recommendation"]:
                await_flag += f'<div class="muted small">Rec: {esc(decision["recommendation"])}</div>'
        money_html = f"""
        <div class="kv"><span>Live bet (cap 1)</span><span class="pill pill-{live_tone}">{esc(live)}</span></div>
        {await_flag}
        <div class="meter"><div class="meter-fill" style="width:{pct}%"></div></div>
        <div class="kv"><span>Budget</span><b>${ledger['spent']} / ${ledger['cap']}</b></div>
        """
    else:
        money_html = '<div class="muted">No LEDGER found.</div>'

    # ---- Onboarding ----
    if onb and onb["tracks"]:
        rows = ""
        for tr in onb["tracks"]:
            pct = round(100 * tr["done"] / tr["total"]) if tr["total"] else 0
            rows += f"""<div class="ob-row">
              <div class="ob-label">{esc(tr['name'])}<span class="muted small"> {tr['done']}/{tr['total']}</span></div>
              <div class="meter sm"><div class="meter-fill" style="width:{pct}%"></div></div>
            </div>"""
        onb_html = f'<div class="muted small">Overall: {esc(onb["overall"])}</div>{rows}'
    else:
        onb_html = '<div class="muted">No onboarding state found.</div>'

    # ---- Projects ----
    proj_cards = ""
    for pr in projects:
        proj_cards += f"""
        <a class="proj" href="{esc(obs_link('projects/' + pr['name'] + '/README.md'))}">
          <div class="proj-top"><b>{esc(pr['title'])}</b>{status_pill(pr['status'])}</div>
          <div class="proj-sum">{esc(pr['summary'])}</div>
          <div class="proj-log muted small">{esc(pr['last_log']) or 'no log entries yet'}</div>
        </a>"""
    if not proj_cards:
        proj_cards = '<div class="muted">No projects found.</div>'

    # ---- Philosophy card of the day ----
    if cards:
        idx = datetime.date.today().toordinal() % len(cards)
    philo_json = json.dumps(cards).replace("</", "<\\/")

    # ---- Open loops ----
    loops_html = (f'<div class="big">{loops["total"]}</div>'
                  f'<div class="muted small">{loops["deferred"]} deferred · {loops["someday"]} someday</div>'
                  if loops else '<div class="muted">No open-loops file.</div>')

    # ---- graph payload ----
    graph_json = json.dumps({"nodes": nodes, "links": links}).replace("</", "<\\/")
    area_json = json.dumps({k: {"label": v[0], "light": v[1], "dark": v[2]}
                            for k, v in AREAS.items()})

    css = build_css()
    js = build_js()

    # legend chips
    legend = "".join(
        f'<label class="chip"><input type="checkbox" checked data-area="{k}">'
        f'<span class="swatch" style="background:{v[2]}"></span>{esc(v[0])}</label>'
        for k, v in AREAS.items())

    return f"""<style>{css}</style>
<div class="wrap">
  <header class="top">
    <div class="brand">
      <div class="logo">◇</div>
      <div>
        <div class="title">STREAMLINE</div>
        <div class="subtitle">agentic life-OS · {esc(period)}</div>
      </div>
    </div>
    <div class="top-right">
      <div class="streak" title="consecutive days with a daily note">
        <span class="flame">▲</span> {consec}<span class="muted small"> day streak</span>
      </div>
      <button id="theme" class="btn" title="toggle theme">◐</button>
      <div class="genat muted small">generated {esc(gen_at)}</div>
    </div>
  </header>

  <section class="panel"><h2>ARMS status</h2>{arms}</section>

  <div class="grid3">
    <section class="panel"><h2>Today</h2>{today_html}</section>
    <section class="panel"><h2>Money</h2>{money_html}</section>
    <section class="panel"><h2>Onboarding</h2>{onb_html}</section>
  </div>

  <section class="panel graphpanel">
    <div class="panel-head">
      <h2>Connection graph <span class="muted small">{len(nodes)} notes · {len(links)} links</span></h2>
      <div class="graph-tools">
        <input id="search" class="search" placeholder="search notes…" autocomplete="off">
        <button id="recenter" class="btn">recenter</button>
      </div>
    </div>
    <div class="legend">{legend}</div>
    <div class="graph-stage">
      <canvas id="graph"></canvas>
      <aside id="side" class="side"><div class="side-empty muted">Click a node to inspect its links.</div></aside>
    </div>
  </section>

  <div class="grid2">
    <section class="panel"><h2>Projects</h2><div class="projs">{proj_cards}</div></section>
    <section class="panel philopanel">
      <h2>Open loops &amp; philosophy</h2>
      <div class="loops">{loops_html}</div>
      <div id="philo" class="philo"></div>
      <button id="draw" class="btn small">draw another card</button>
    </section>
  </div>

  <footer class="foot muted small">
    STREAMLINE dashboard · self-contained · offline · regenerate with
    <code>python3 _system/dashboard/generate.py</code>
  </footer>
</div>

<script type="application/json" id="graph-data">{graph_json}</script>
<script type="application/json" id="area-data">{area_json}</script>
<script type="application/json" id="philo-data">{philo_json}</script>
<script>{js}</script>
"""


def build_css():
    return """
:root{
  --bg:#0d0d0f; --plane:#151518; --panel:#1a1a1e; --panel2:#202026;
  --ink:#f2f2ee; --ink2:#b8b7b0; --muted:#8a8983; --line:rgba(255,255,255,.09);
  --accent:#3987e5; --good:#22a822; --warn:#e0b53a; --bad:#e05a5a; --info:#6da7ec;
  --a-spine:#3987e5; --a-daily:#199e70; --a-stream1:#d55181; --a-stream2:#9085e9;
  --a-philosophy:#e0b53a; --a-money:#22a822; --a-projects:#f0824f;
  --a-system:#e66767; --a-memory:#6da7ec; --a-misc:#a4a29a;
}
:root[data-theme=light]{
  --bg:#f4f3ef; --plane:#eceae4; --panel:#ffffff; --panel2:#f7f6f2;
  --ink:#141414; --ink2:#3f3e3b; --muted:#77756f; --line:rgba(0,0,0,.10);
  --a-spine:#2a78d6; --a-daily:#1baf7a; --a-stream1:#e87ba4; --a-stream2:#4a3aa7;
  --a-philosophy:#eda100; --a-money:#0a8a0a; --a-projects:#eb6834;
  --a-system:#e34948; --a-memory:#6da7ec; --a-misc:#8f8d86;
}
@media (prefers-color-scheme: light){
  :root:not([data-theme]){
    --bg:#f4f3ef; --plane:#eceae4; --panel:#ffffff; --panel2:#f7f6f2;
    --ink:#141414; --ink2:#3f3e3b; --muted:#77756f; --line:rgba(0,0,0,.10);
    --a-spine:#2a78d6; --a-daily:#1baf7a; --a-stream1:#e87ba4; --a-stream2:#4a3aa7;
    --a-philosophy:#eda100; --a-money:#0a8a0a; --a-projects:#eb6834;
    --a-system:#e34948; --a-memory:#6da7ec; --a-misc:#8f8d86;
  }
}
*{box-sizing:border-box}
body{margin:0}
.wrap{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--bg);
  color:var(--ink);min-height:100vh;padding:22px;max-width:1320px;margin:0 auto;
  line-height:1.5;-webkit-font-smoothing:antialiased}
h2{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink2);
  margin:0 0 12px;font-weight:600}
.muted{color:var(--muted)}
.small{font-size:12px}
.big{font-size:34px;font-weight:700;line-height:1}
b{font-weight:600}
code{background:var(--panel2);padding:1px 6px;border-radius:5px;font-size:12px}

.top{display:flex;justify-content:space-between;align-items:center;gap:16px;
  margin-bottom:20px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:14px}
.logo{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;
  font-size:22px;color:#fff;background:linear-gradient(135deg,#3987e5,#9085e9)}
.title{font-size:22px;font-weight:700;letter-spacing:.14em}
.subtitle{font-size:13px;color:var(--muted)}
.top-right{display:flex;align-items:center;gap:14px}
.streak{font-size:22px;font-weight:700;display:flex;align-items:baseline;gap:6px}
.flame{color:var(--a-projects);font-size:18px}
.btn{background:var(--panel2);color:var(--ink);border:1px solid var(--line);
  border-radius:8px;padding:6px 10px;cursor:pointer;font-size:13px}
.btn:hover{border-color:var(--accent)}
.btn.small{padding:4px 9px;font-size:12px;margin-top:10px}

.panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;
  padding:16px 18px;margin-bottom:16px}
.panel-head{display:flex;justify-content:space-between;align-items:center;gap:12px;
  flex-wrap:wrap}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media(max-width:860px){.grid3,.grid2{grid-template-columns:1fr}}

.arms{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
@media(max-width:860px){.arms{grid-template-columns:repeat(2,1fr)}}
.arms-card{background:var(--panel2);border-radius:12px;padding:14px;
  border-left:3px solid var(--c)}
.arms-k{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.arms-v{font-size:30px;font-weight:700;line-height:1.1;color:var(--c)}
.arms-s{font-size:11.5px;color:var(--muted);margin-top:2px}

.row{display:flex;align-items:center;gap:8px;margin-bottom:8px;flex-wrap:wrap}
.kv{display:flex;justify-content:space-between;align-items:center;gap:8px;
  padding:5px 0;border-bottom:1px solid var(--line)}
.kv:last-child{border-bottom:none}
.pill{font-size:11px;padding:2px 9px;border-radius:20px;white-space:nowrap;font-weight:500}
.pill-good{background:rgba(34,168,34,.16);color:var(--good)}
.pill-warn{background:rgba(224,181,58,.16);color:var(--warn)}
.pill-bad{background:rgba(224,90,90,.16);color:var(--bad)}
.pill-info{background:rgba(109,167,236,.16);color:var(--info)}
.pill-muted{background:var(--panel2);color:var(--muted)}

.meter{height:9px;background:var(--panel2);border-radius:20px;overflow:hidden;margin:8px 0}
.meter.sm{height:7px;margin:3px 0}
.meter-fill{height:100%;background:linear-gradient(90deg,var(--accent),#9085e9);border-radius:20px}
.ob-row{margin-bottom:9px}
.ob-label{font-size:13px;display:flex;justify-content:space-between}

.projs{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:640px){.projs{grid-template-columns:1fr}}
.proj{display:block;background:var(--panel2);border-radius:10px;padding:11px 12px;
  text-decoration:none;color:inherit;border:1px solid transparent}
.proj:hover{border-color:var(--accent)}
.proj-top{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:4px}
.proj-sum{font-size:12.5px;color:var(--ink2)}
.proj-log{margin-top:6px}

.loops{margin-bottom:12px}
.philo{background:linear-gradient(135deg,rgba(224,181,58,.10),rgba(144,133,233,.10));
  border:1px solid var(--line);border-radius:12px;padding:14px 16px;position:relative}
.philo .ptitle{font-weight:700;font-size:15px;margin-bottom:6px}
.philo .ptext{font-size:13px;color:var(--ink2)}
.philo .pquote{position:absolute;top:6px;right:12px;font-size:40px;opacity:.15;line-height:1}

.graphpanel .legend{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 12px}
.chip{display:inline-flex;align-items:center;gap:6px;font-size:12px;color:var(--ink2);
  background:var(--panel2);border-radius:20px;padding:3px 10px 3px 6px;cursor:pointer;user-select:none}
.chip input{display:none}
.chip .swatch{width:11px;height:11px;border-radius:50%}
.chip:has(input:not(:checked)){opacity:.4}
.search{background:var(--panel2);border:1px solid var(--line);color:var(--ink);
  border-radius:8px;padding:6px 10px;font-size:13px;width:180px}
.graph-tools{display:flex;gap:8px;align-items:center}
.graph-stage{position:relative;display:flex;gap:0;border:1px solid var(--line);
  border-radius:12px;overflow:hidden;background:var(--plane)}
#graph{flex:1;display:block;height:560px;width:100%;cursor:grab;touch-action:none}
#graph:active{cursor:grabbing}
.side{width:300px;flex:0 0 300px;background:var(--panel);border-left:1px solid var(--line);
  padding:14px;overflow-y:auto;max-height:560px;font-size:13px}
@media(max-width:760px){.side{position:absolute;right:0;top:0;bottom:0;box-shadow:-8px 0 24px rgba(0,0,0,.3)}}
.side-empty{padding-top:40px;text-align:center}
.side h3{margin:0 0 4px;font-size:15px;word-break:break-word}
.side .path{font-size:11px;color:var(--muted);word-break:break-all;margin-bottom:10px}
.side .fmrow{display:flex;justify-content:space-between;gap:8px;padding:3px 0;border-bottom:1px solid var(--line)}
.side .lbl{font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);margin:12px 0 4px}
.side .lnk{display:block;padding:3px 0;color:var(--ink2);text-decoration:none;cursor:pointer;
  border-bottom:1px solid var(--line);word-break:break-word}
.side .lnk:hover{color:var(--accent)}
.side .obtn{display:inline-block;margin-top:12px;background:var(--accent);color:#fff;
  text-decoration:none;padding:6px 12px;border-radius:8px;font-size:12px}
.side .dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;vertical-align:middle}
.foot{text-align:center;margin-top:8px;padding:10px}
"""


def build_js():
    return r"""
(function(){
  var root=document.documentElement;
  // theme toggle
  var saved=null; try{saved=localStorage.getItem('sl-theme');}catch(e){}
  if(saved) root.setAttribute('data-theme',saved);
  document.getElementById('theme').onclick=function(){
    var cur=root.getAttribute('data-theme');
    if(!cur){cur=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';}
    var next=cur==='dark'?'light':'dark';
    root.setAttribute('data-theme',next);
    try{localStorage.setItem('sl-theme',next);}catch(e){}
    draw();
  };
  function isDark(){
    var t=root.getAttribute('data-theme');
    if(t) return t==='dark';
    return !matchMedia('(prefers-color-scheme: light)').matches;
  }

  // ---- philosophy card ----
  var cards=JSON.parse(document.getElementById('philo-data').textContent);
  var philoEl=document.getElementById('philo');
  function showCard(i){
    if(!cards.length){philoEl.innerHTML='<div class="muted">No philosophy cards yet.</div>';return;}
    var c=cards[i%cards.length];
    philoEl.innerHTML='<div class="pquote">“</div><div class="ptitle">'+esc(c.title)+
      '</div><div class="ptext">'+esc(c.text)+'</div>';
  }
  var pidx=cards.length?(dayOrd()%cards.length):0;
  showCard(pidx);
  var drawBtn=document.getElementById('draw');
  if(drawBtn) drawBtn.onclick=function(){pidx=(pidx+1+Math.floor(Math.random()*Math.max(1,cards.length-1)))%Math.max(1,cards.length);showCard(pidx);};
  function dayOrd(){var d=new Date();return Math.floor(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/86400000);}
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(m){return({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[m];});}

  // ---- graph ----
  var G=JSON.parse(document.getElementById('graph-data').textContent);
  var AREAS=JSON.parse(document.getElementById('area-data').textContent);
  var nodes=G.nodes, links=G.links;
  var byId={}; nodes.forEach(function(n){byId[n.id]=n;});
  var canvas=document.getElementById('graph');
  var ctx2d=canvas.getContext('2d');
  var W=0,H=0,DPR=Math.min(2,window.devicePixelRatio||1);
  var view={x:0,y:0,k:1};
  var hidden={};
  var MAX=500;
  var capped=nodes.length>MAX;

  // init positions on a circle + jitter
  nodes.forEach(function(n,i){
    var a=i/nodes.length*Math.PI*2;
    n.x=Math.cos(a)*220+(Math.random()-.5)*40;
    n.y=Math.sin(a)*220+(Math.random()-.5)*40;
    n.vx=0; n.vy=0; n.r=4+Math.min(12,Math.sqrt(n.deg)*2.2);
  });

  function resize(){
    var rect=canvas.getBoundingClientRect();
    W=rect.width; H=rect.height;
    canvas.width=W*DPR; canvas.height=H*DPR;
  }
  resize(); window.addEventListener('resize',function(){resize();draw();});

  // force sim
  var alpha=1, K=Math.max(40, Math.sqrt((W*H||480000)/Math.max(1,nodes.length))*0.9);
  function step(){
    if(alpha<0.005) return;
    var i,j,n,m,dx,dy,d,f;
    // repulsion (O(n^2) — fine for <=500 nodes)
    for(i=0;i<nodes.length;i++){
      n=nodes[i];
      for(j=i+1;j<nodes.length;j++){
        m=nodes[j];
        dx=n.x-m.x; dy=n.y-m.y; d=Math.sqrt(dx*dx+dy*dy)||0.01;
        if(d>600) continue;
        f=(K*K)/(d*d)*alpha*0.9;
        var ux=dx/d, uy=dy/d;
        n.vx+=ux*f; n.vy+=uy*f; m.vx-=ux*f; m.vy-=uy*f;
      }
    }
    // spring on links
    for(i=0;i<links.length;i++){
      n=nodes[links[i].s]; m=nodes[links[i].t];
      dx=m.x-n.x; dy=m.y-n.y; d=Math.sqrt(dx*dx+dy*dy)||0.01;
      f=(d-K)/d*alpha*0.06;
      n.vx+=dx*f; n.vy+=dy*f; m.vx-=dx*f; m.vy-=dy*f;
    }
    // gravity to center + integrate
    for(i=0;i<nodes.length;i++){
      n=nodes[i];
      if(n===dragNode) continue;
      n.vx-=n.x*0.002*alpha; n.vy-=n.y*0.002*alpha;
      n.vx*=0.86; n.vy*=0.86;
      n.x+=n.vx; n.y+=n.vy;
    }
    alpha*=0.985;
  }

  function color(n){
    var a=AREAS[n.area]||AREAS.misc;
    return isDark()?a.dark:a.light;
  }
  function tx(x){return (x*view.k)+view.x+W/2;}
  function ty(y){return (y*view.k)+view.y+H/2;}

  var sel=null, hoverNode=null, searchTerm='';
  function draw(){
    ctx2d.setTransform(DPR,0,0,DPR,0,0);
    ctx2d.clearRect(0,0,W,H);
    // links
    ctx2d.lineWidth=1;
    for(var i=0;i<links.length;i++){
      var a=nodes[links[i].s], b=nodes[links[i].t];
      if(hidden[a.area]||hidden[b.area]) continue;
      var hot=sel&&(a===sel||b===sel);
      ctx2d.strokeStyle=hot?color(a===sel?b:a):(isDark()?'rgba(255,255,255,.10)':'rgba(0,0,0,.10)');
      ctx2d.globalAlpha=hot?0.9:0.5;
      ctx2d.beginPath();
      ctx2d.moveTo(tx(a.x),ty(a.y)); ctx2d.lineTo(tx(b.x),ty(b.y)); ctx2d.stroke();
    }
    ctx2d.globalAlpha=1;
    // nodes
    for(i=0;i<nodes.length;i++){
      var n=nodes[i];
      if(hidden[n.area]) continue;
      var x=tx(n.x), y=ty(n.y), r=n.r*Math.max(.6,Math.min(1.6,view.k));
      var match=searchTerm&&n.label.toLowerCase().indexOf(searchTerm)>=0;
      var dim=(sel&&sel!==n&&!isNeighbor(n,sel))||(searchTerm&&!match);
      ctx2d.globalAlpha=dim?0.25:1;
      ctx2d.beginPath(); ctx2d.arc(x,y,r,0,6.2832);
      ctx2d.fillStyle=color(n); ctx2d.fill();
      if(n===sel||n===hoverNode||match){
        ctx2d.lineWidth=2; ctx2d.strokeStyle=isDark()?'#fff':'#141414'; ctx2d.stroke();
      }
      // labels for hubs / selection / hover / zoomed-in
      if(!dim && (n===sel||n===hoverNode||n.deg>=5||view.k>1.4)){
        ctx2d.globalAlpha=dim?0.25:0.92;
        ctx2d.fillStyle=isDark()?'#e9e9e3':'#222';
        ctx2d.font='11px system-ui,sans-serif';
        var lbl=n.label.length>26?n.label.slice(0,25)+'…':n.label;
        ctx2d.fillText(lbl,x+r+3,y+3);
      }
    }
    ctx2d.globalAlpha=1;
    if(capped){
      ctx2d.fillStyle=isDark()?'#e0b53a':'#8a6d00';
      ctx2d.font='12px system-ui'; ctx2d.fillText('>500 nodes — filter by area to reduce load',12,H-12);
    }
  }
  function isNeighbor(n,s){return s.out.indexOf(n.i)>=0||s.in.indexOf(n.i)>=0;}

  function loop(){step();draw();requestAnimationFrame(loop);}
  loop();

  // ---- interaction: pan / zoom / drag / pick ----
  var dragNode=null, panning=false, last={x:0,y:0}, moved=false;
  function pick(px,py){
    var best=null,bd=16;
    for(var i=nodes.length-1;i>=0;i--){
      var n=nodes[i]; if(hidden[n.area]) continue;
      var dx=tx(n.x)-px, dy=ty(n.y)-py, d=Math.sqrt(dx*dx+dy*dy);
      if(d<Math.max(bd,n.r*view.k+4)&&d<bd+n.r){best=n;bd=d;}
    }
    return best;
  }
  function pos(e){var r=canvas.getBoundingClientRect();var t=e.touches?e.touches[0]:e;return{x:t.clientX-r.left,y:t.clientY-r.top};}
  function down(e){
    var p=pos(e); moved=false; last=p;
    var n=pick(p.x,p.y);
    if(n){dragNode=n;} else {panning=true;}
  }
  function move(e){
    var p=pos(e);
    if(dragNode){
      moved=true; alpha=Math.max(alpha,0.3);
      dragNode.x=(p.x-view.x-W/2)/view.k; dragNode.y=(p.y-view.y-H/2)/view.k;
      dragNode.vx=0; dragNode.vy=0;
    } else if(panning){
      moved=true; view.x+=p.x-last.x; view.y+=p.y-last.y; last=p;
    } else {
      var h=pick(p.x,p.y);
      if(h!==hoverNode){hoverNode=h; canvas.style.cursor=h?'pointer':'grab';}
    }
  }
  function up(e){
    if(dragNode&&!moved){select(dragNode);}
    else if(panning&&!moved){select(null);}
    dragNode=null; panning=false;
  }
  canvas.addEventListener('mousedown',down);
  window.addEventListener('mousemove',move);
  window.addEventListener('mouseup',up);
  canvas.addEventListener('touchstart',function(e){down(e);e.preventDefault();},{passive:false});
  canvas.addEventListener('touchmove',function(e){move(e);e.preventDefault();},{passive:false});
  canvas.addEventListener('touchend',up);
  canvas.addEventListener('wheel',function(e){
    e.preventDefault();
    var p=pos(e); var wx=(p.x-view.x-W/2)/view.k, wy=(p.y-view.y-H/2)/view.k;
    var f=e.deltaY<0?1.1:0.9; view.k=Math.max(0.2,Math.min(4,view.k*f));
    view.x=p.x-W/2-wx*view.k; view.y=p.y-H/2-wy*view.k;
  },{passive:false});

  document.getElementById('recenter').onclick=function(){view={x:0,y:0,k:1};alpha=Math.max(alpha,0.4);};
  var sb=document.getElementById('search');
  sb.oninput=function(){searchTerm=sb.value.trim().toLowerCase();};

  // area filters
  document.querySelectorAll('.chip input').forEach(function(cb){
    cb.onchange=function(){hidden[cb.getAttribute('data-area')]=!cb.checked;};
  });

  // ---- side panel ----
  var side=document.getElementById('side');
  function select(n){
    sel=n;
    if(!n){side.innerHTML='<div class="side-empty muted">Click a node to inspect its links.</div>';return;}
    var a=AREAS[n.area]||AREAS.misc;
    var h='<h3><span class="dot" style="background:'+(isDark()?a.dark:a.light)+'"></span>'+esc(n.label)+'</h3>';
    h+='<div class="path">'+esc(n.id)+'</div>';
    h+='<div class="fmrow"><span class="muted">area</span><b>'+esc(a.label)+'</b></div>';
    for(var k in n.fm){h+='<div class="fmrow"><span class="muted">'+esc(k)+'</span><b>'+esc(n.fm[k])+'</b></div>';}
    h+='<div class="fmrow"><span class="muted">connections</span><b>'+n.deg+'</b></div>';
    if(n.out.length){h+='<div class="lbl">Outbound → ('+n.out.length+')</div>';
      n.out.forEach(function(j){h+=linkRow(nodes[j]);});}
    if(n.in.length){h+='<div class="lbl">Inbound ← ('+n.in.length+')</div>';
      n.in.forEach(function(j){h+=linkRow(nodes[j]);});}
    h+='<a class="obtn" href="obsidian://open?vault=streamline&file='+encodeURIComponent(n.id)+'">Open in Obsidian</a>';
    side.innerHTML=h;
    side.querySelectorAll('.lnk').forEach(function(el){
      el.onclick=function(){var t=byId[el.getAttribute('data-id')];if(t){select(t);centerOn(t);}};
    });
  }
  function linkRow(m){var a=AREAS[m.area]||AREAS.misc;
    return '<a class="lnk" data-id="'+esc(m.id)+'"><span class="dot" style="background:'+
      (isDark()?a.dark:a.light)+'"></span>'+esc(m.label)+'</a>';}
  function centerOn(n){view.x=-n.x*view.k;view.y=-n.y*view.k;alpha=Math.max(alpha,0.2);}
})();
"""


def main():
    notes = walk_notes()
    nodes, links = build_graph(notes)
    ctx = {
        "nodes": nodes,
        "links": links,
        "now": safe(get_now),
        "daily": safe(get_daily) or {"count": 0, "streak": 0},
        "ledger": safe(get_ledger),
        "decision": safe(get_decision),
        "onboarding": safe(get_onboarding),
        "loops": safe(get_open_loops),
        "philosophy": safe(get_philosophy) or [],
        "skills": safe(get_skills) or [],
        "routines": safe(get_routines) or [],
        "applications": safe(get_applications) or [],
        "projects": safe(get_projects) or [],
        "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    body = build_html(ctx)
    doc = ("<!doctype html><html><head><meta charset='utf-8'>"
           "<meta name='viewport' content='width=device-width,initial-scale=1'>"
           "<title>STREAMLINE Dashboard</title></head><body>" + body +
           "</body></html>")
    OUT.write_text(doc, encoding="utf-8")
    print("Wrote %s" % OUT)
    print("Nodes: %d  Links: %d  Notes scanned: %d" % (len(nodes), len(links), len(notes)))
    print("Skills: %d  Projects: %d  Philosophy cards: %d" %
          (len(ctx["skills"]), len(ctx["projects"]), len(ctx["philosophy"])))


def safe(fn):
    try:
        return fn()
    except Exception as e:
        sys.stderr.write("warn: %s failed: %s\n" % (fn.__name__, e))
        return None


if __name__ == "__main__":
    main()
