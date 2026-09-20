#!/usr/bin/env python3
"""split-calendar.py — split the term calendar so it does not fight Outlook.

McMaster's own timetable sync now puts classes, tutorials and labs into Outlook.
Importing our full .ics on top of that would duplicate every class.

So this splits the generated calendar in two:

  fall-2026-deadlines.ics  DUE dates, midterms, demos, targets  (import this)
  fall-2026-blocks.ics     deep blocks, home blocks, Sunday plan, quiz nights
                           — the STREAMLINE work structure, which McMaster
                           does not know about  (import this too, or skip it
                           if you would rather keep the calendar bare)

Classes, tutorials and labs are dropped: Outlook already has them, with rooms.

Usage:
    python3 _system/tools/split-calendar.py
"""

import pathlib
import re
import sys

VAULT = pathlib.Path(__file__).resolve().parents[2]
SRC = VAULT / "projects" / "fall-2026" / "fall-2026-school.ics"
OUT_DIR = SRC.parent

# A SUMMARY matching any of these is a deadline.
DEADLINE = re.compile(r"\b(DUE|MIDTERM|EXAM|DEMO DAY|TARGET|PROPOSAL)\b", re.I)

# A SUMMARY matching any of these is one of our own work blocks.
BLOCK = re.compile(r"(Deep block|Home block|weekly plan|crib sheet|quiz \+ add)", re.I)


def unfold(text: str) -> str:
    return re.sub(r"\r?\n[ \t]", "", text)


def summary_of(block: str) -> str:
    m = re.search(r"^SUMMARY:(.*)$", block, re.M)
    return m.group(1).strip() if m else ""


def main() -> int:
    if not SRC.exists():
        print(f"missing: {SRC}")
        return 1

    raw = SRC.read_text(encoding="utf-8", errors="replace")
    flat = unfold(raw)

    header = flat.split("BEGIN:VEVENT")[0].rstrip()
    events = re.findall(r"(BEGIN:VEVENT.*?END:VEVENT)", flat, re.S)

    buckets = {"deadlines": [], "blocks": [], "dropped": []}
    for ev in events:
        s = summary_of(ev)
        if DEADLINE.search(s):
            buckets["deadlines"].append(ev)
        elif BLOCK.search(s):
            buckets["blocks"].append(ev)
        else:
            buckets["dropped"].append(ev)

    for name, calname in (
        ("deadlines", "Fall 2026 - deadlines"),
        ("blocks", "Fall 2026 - work blocks"),
    ):
        head = re.sub(r"^X-WR-CALNAME:.*$", f"X-WR-CALNAME:{calname}", header, flags=re.M)
        body = "\n".join(buckets[name])
        out = OUT_DIR / f"fall-2026-{name}.ics"
        out.write_text(f"{head}\n{body}\nEND:VCALENDAR\n", encoding="utf-8")
        print(f"{out.name:<28} {len(buckets[name]):>3} events")

    print(f"{'(classes dropped)':<28} {len(buckets['dropped']):>3} events — Outlook already has these")
    return 0


if __name__ == "__main__":
    sys.exit(main())
