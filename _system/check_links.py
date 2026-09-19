#!/usr/bin/env python3
"""
check_links.py — vault reference-integrity checker. Stdlib only.

WHY THIS EXISTS
---------------
Skills declare their inputs by bare filename ("§ Goals & Active Set.md"). Nothing
enforces that those files exist. On 2026-08-02 four spine files were moved into
_archive/ as "old build" — silently breaking 12 of 13 skills, including both daily
rituals, with no error anywhere. This script turns that class of failure loud.

WHAT IT CHECKS
--------------
  1. SKILL DEPS   — every `reads:`/`writes:` path in every SKILL.md frontmatter exists.
  2. WIKILINKS    — every [[link]] resolves to a real note.
  3. CODE PATHS   — every "....md" string literal in _system/**.py exists.
  4. BACK-REFS    — `required-by:` on load-bearing files matches reality, in BOTH
                    directions (listed skill must actually read it; and any skill
                    that reads it must be listed).

USAGE
-----
  python3 _system/check_links.py           # human-readable report
  python3 _system/check_links.py --quiet   # only problems
Exit code 0 = clean, 1 = problems found (so it can gate a commit or a routine).
"""

import json
import pathlib
import re
import sys

VAULT = pathlib.Path(__file__).resolve().parent.parent
LOCK = VAULT / "_system" / "vault-lock.json"

# _archive/ is a frozen snapshot of the previous build. Its internal references
# describe files as they were then and are intentionally stale. Skills skip it,
# so we skip it when *scanning* — but archived files still count as valid link
# TARGETS, because linking to an archived note is legitimate.
SKIP_SCAN = {"_archive", ".obsidian", ".git", "node_modules", "__pycache__"}

# Frontmatter entries containing these are dynamic (a date, a track name, a glob)
# and cannot be resolved statically.
PLACEHOLDER = re.compile(r"[<>*]")

WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")
MD_LITERAL = re.compile(r"""["']([^"']*\.md)["']""")


def clean_entry(entry: str) -> str:
    """Strip the human commentary skills attach to their declared paths.

    Real examples from the vault:
        'daily/ (all notes since the last processed entry)'
        '§ Open Loops.md (new open loops)'
        'projects/streamlinesaf/refs/ (read-only — grand content plan)'
    The path is always the part before the first ' ('  or ' —'.
    """
    for sep in (" (", " —", " #"):
        entry = entry.split(sep)[0]
    return entry.strip().strip("\"'").rstrip()


def scannable(p: pathlib.Path) -> bool:
    return not any(part in SKIP_SCAN for part in p.relative_to(VAULT).parts)


def all_notes():
    """Every .md in the vault, including _archive (valid link targets)."""
    return [p for p in VAULT.rglob("*.md")
            if not any(part in {".obsidian", ".git", "__pycache__"}
                       for part in p.relative_to(VAULT).parts)]


def frontmatter(text: str) -> dict:
    """Minimal YAML-ish frontmatter parser: scalars + `- ` lists. No deps."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    out, key = {}, None
    for raw in text[3:end].splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith((" ", "\t")) and raw.lstrip().startswith("- ") and key:
            item = raw.lstrip()[2:].strip()
            item = item.split(" #")[0].strip().strip("\"'")
            out.setdefault(key, []).append(item)
        elif ":" in raw and not raw.startswith((" ", "\t")):
            k, v = raw.split(":", 1)
            key = k.strip()
            v = v.strip()
            if v.startswith("[") and v.endswith("]"):
                out[key] = [x.strip().strip("\"'") for x in v[1:-1].split(",") if x.strip()]
            elif v:
                out[key] = v.strip("\"'")
            else:
                out[key] = []
    return out


def build_index(notes):
    """Obsidian-style resolution: by filename stem, and by vault-relative path."""
    by_stem, by_path = {}, {}
    for p in notes:
        rel = p.relative_to(VAULT)
        by_stem.setdefault(p.stem.lower(), []).append(rel)
        by_path[str(rel.with_suffix("")).lower()] = rel
    return by_stem, by_path


def main() -> int:
    quiet = "--quiet" in sys.argv
    notes = all_notes()
    by_stem, by_path = build_index(notes)
    problems = []          # (category, location, detail)
    pending = []           # links to files a skill will create on first run
    planned_writes = set() # stems of every declared `writes:` target
    checked = {"deps": 0, "wikilinks": 0, "code": 0, "backrefs": 0, "lock": 0}

    skill_files = sorted(VAULT.glob("_system/skills/*/SKILL.md"))
    skill_fm = {sk: frontmatter(sk.read_text(encoding="utf-8")) for sk in skill_files}

    # PASS 0 — every file any skill declares it will create. Must be gathered
    # BEFORE validating reads: skill A may legitimately read a file that skill B
    # creates, and skills are validated in alphabetical order (content-autodraft
    # reads projects/streamlinesaf/PLAN.md, which content-plan writes).
    for fm in skill_fm.values():
        for raw_entry in fm.get("writes", []) or []:
            e = clean_entry(raw_entry)
            if e and not PLACEHOLDER.search(e):
                planned_writes.add(pathlib.Path(e).stem.lower())

    # ---- 1. skill declared dependencies -------------------------------------
    skill_reads = {}       # skill name -> set of declared paths
    for sk in skill_files:
        fm = skill_fm[sk]
        name = fm.get("name") or sk.parent.name
        declared = set()
        for field in ("reads", "writes"):
            for raw_entry in fm.get(field, []) or []:
                entry = clean_entry(raw_entry)
                if not entry or PLACEHOLDER.search(entry):
                    continue
                declared.add(entry)
                checked["deps"] += 1
                if (VAULT / entry).exists():
                    continue
                # A `writes:` target may legitimately not exist yet — the skill
                # creates it on first run. What must exist is its parent folder.
                if field == "writes":
                    parent = (VAULT / entry).parent
                    if parent.exists():
                        continue
                    detail = f"writes: '{entry}' — parent folder is missing"
                elif pathlib.Path(entry).stem.lower() in planned_writes:
                    pending.append((f"_system/skills/{sk.parent.name}/SKILL.md",
                                    f"reads: '{entry}' — created by another skill on first run"))
                    continue
                else:
                    detail = f"reads: '{entry}' does not exist"
                problems.append((
                    "SKILL DEP",
                    f"_system/skills/{sk.parent.name}/SKILL.md",
                    detail,
                ))
        skill_reads[name] = declared

    # ---- 2. wikilinks --------------------------------------------------------
    for p in notes:
        if not scannable(p):
            continue
        rel = p.relative_to(VAULT)
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            # `[[wikilinks]]` inside backticks is documentation ABOUT the syntax
            # (CLAUDE.md, memory/README.md), not an actual link.
            scrubbed = re.sub(r"`[^`]*`", "", line)
            for m in WIKILINK.finditer(scrubbed):
                target = m.group(1)
                # aliases: [[x|y]] and, inside markdown tables, the escaped [[x\|y]]
                target = target.split("\\|")[0].split("|")[0].split("#")[0]
                target = target.strip().rstrip("\\").strip()
                # `[[wikilink]]` / `[[<framework>]]` in prose are syntax
                # placeholders describing the format, not actual links.
                if not target or PLACEHOLDER.search(target):
                    continue
                if target.lower() in {"wikilink", "wikilinks"}:
                    continue
                checked["wikilinks"] += 1
                key = target.lower()
                if key in by_stem or key in by_path:
                    continue
                # vault-root-relative, e.g. [[_system/Now]]
                if (VAULT / (target + ".md")).exists() or (VAULT / target).exists():
                    continue
                # folder-relative, e.g. memory/INDEX.md -> [[stream-2-efficient-ai/INDEX]]
                here = p.parent
                if (here / (target + ".md")).exists() or (here / target).exists():
                    continue
                # Obsidian resolves a partial path by its final segment too,
                # e.g. [[brand-and-content/brand-voice-and-scene]] -> the note
                # anywhere in the vault whose stem matches.
                if "/" in target and target.rsplit("/", 1)[-1].lower() in by_stem:
                    continue
                if target.rsplit("/", 1)[-1].lower() in planned_writes:
                    pending.append((f"{rel}:{i}",
                                    f"[[{target}]] — not created yet (a skill writes it)"))
                    continue
                problems.append(("WIKILINK", f"{rel}:{i}", f"[[{target}]] unresolved"))

    # ---- 3. hard-coded .md paths in python ----------------------------------
    for p in VAULT.rglob("_system/**/*.py"):
        if not scannable(p) or p.name == "check_links.py":
            continue
        rel = p.relative_to(VAULT)
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for m in MD_LITERAL.finditer(line):
                cand = m.group(1)
                # Skip bare suffixes (".md") and format templates — not real paths.
                if PLACEHOLDER.search(cand) or "{" in cand or cand.startswith((".", "/")):
                    continue
                checked["code"] += 1
                if (VAULT / cand).exists():
                    continue
                if any(n.name == cand for n in notes):
                    continue
                problems.append(("CODE PATH", f"{rel}:{i}", f'"{cand}" not found in vault'))

    # ---- 4. required-by back-reference consistency ---------------------------
    for p in notes:
        if not scannable(p):
            continue
        fm = frontmatter(p.read_text(encoding="utf-8"))
        if not fm.get("load-bearing"):
            continue
        rel = p.relative_to(VAULT)
        listed = set(fm.get("required-by", []) or [])
        actual = {s for s, decl in skill_reads.items()
                  if any(pathlib.Path(d).name == p.name for d in decl)}
        checked["backrefs"] += 1
        for missing in sorted(actual - listed):
            problems.append(("BACK-REF", str(rel),
                             f"'{missing}' reads this file but is not in required-by:"))
        for stale in sorted(listed - actual):
            problems.append(("BACK-REF", str(rel),
                             f"required-by lists '{stale}' but it no longer reads this file"))

    # ---- 5. lockfile drift (the check that actually catches a move) ----------
    # Static analysis cannot distinguish "this file was never created yet" from
    # "this file just got deleted or moved" — both are simply absent. So we
    # record the known-good set of dependencies in _system/vault-lock.json.
    # Anything that existed when the vault was last blessed and is now gone is
    # unambiguously drift. This is what catches the 2026-08-02 spine incident.
    live_deps = sorted({d for decl in skill_reads.values() for d in decl})
    if "--update-lock" in sys.argv:
        LOCK.write_text(json.dumps({
            "_comment": "Known-good vault dependencies. Regenerate with: "
                        "python3 _system/check_links.py --update-lock  — do this ONLY after "
                        "an intentional structural change that you have verified.",
            "required": [d for d in live_deps if (VAULT / d).exists()],
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"🔒 lockfile updated: {len(([d for d in live_deps if (VAULT / d).exists()]))} "
              f"dependencies recorded in _system/vault-lock.json\n")
    elif LOCK.exists():
        try:
            locked = json.loads(LOCK.read_text(encoding="utf-8")).get("required", [])
        except json.JSONDecodeError as e:
            problems.append(("LOCK", "_system/vault-lock.json", f"unreadable: {e}"))
            locked = []
        for dep in locked:
            checked["lock"] += 1
            if not (VAULT / dep).exists():
                found = [str(q.relative_to(VAULT)) for q in VAULT.rglob(pathlib.Path(dep).name)]
                hint = f" — now at: {found[0]}" if found else " — not found anywhere in the vault"
                problems.append((
                    "LOCK DRIFT", dep,
                    f"was a verified dependency, now MISSING{hint}",
                ))
    else:
        pending.append(("_system/vault-lock.json",
                        "no lockfile yet — run: python3 _system/check_links.py --update-lock"))

    # ---- report --------------------------------------------------------------
    if not quiet:
        print(f"vault: {VAULT}")
        print(f"checked: {checked['deps']} skill deps · {checked['wikilinks']} wikilinks · "
              f"{checked['code']} code paths · {checked['backrefs']} load-bearing files · "
              f"{checked['lock']} locked deps\n")

    if pending and not quiet:
        print(f"ℹ️  {len(pending)} pending (declared but not yet created — normal):")
        for loc, detail in pending:
            print(f"   {loc}  {detail}")
        print()

    if not problems:
        print("✅ All references resolve. Vault integrity OK.")
        return 0

    print(f"❌ {len(problems)} problem(s) found:\n")
    for cat in ("LOCK DRIFT", "LOCK", "SKILL DEP", "CODE PATH", "BACK-REF", "WIKILINK"):
        rows = [p for p in problems if p[0] == cat]
        if not rows:
            continue
        print(f"── {cat} ({len(rows)})")
        for _, loc, detail in rows:
            print(f"   {loc}\n      {detail}")
        print()
    return 1


if __name__ == "__main__":
    sys.exit(main())
