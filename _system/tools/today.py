#!/usr/bin/env python3
"""today.py — what does today actually look like?

Reads the term calendar (.ics) and prints today's events plus anything due
soon. `prepare-day` calls this so the morning ping knows the real shape of the
day instead of guessing.

No dependencies. Handles the plain VEVENTs and the weekly RRULEs that the
McMaster timetable export produces.

Usage:
    python3 _system/tools/today.py              # today
    python3 _system/tools/today.py 2026-09-24   # a specific date
    python3 _system/tools/today.py --week       # the next 7 days
"""

import datetime
import pathlib
import re
import sys

VAULT = pathlib.Path(__file__).resolve().parents[2]
ICS = VAULT / "projects" / "fall-2026" / "fall-2026-school.ics"
DEADLINES = VAULT / "projects" / "fall-2026" / "deadlines.md"

DAYMAP = {"MO": 0, "TU": 1, "WE": 2, "TH": 3, "FR": 4, "SA": 5, "SU": 6}


def unfold(text: str) -> str:
    """ICS wraps long lines with a leading space. Join them back."""
    return re.sub(r"\r?\n[ \t]", "", text)


def parse_dt(value: str):
    """Return (datetime, is_all_day) from an ICS date or date-time value."""
    v = value.strip().split(":")[-1]
    v = v.rstrip("Z")
    try:
        if "T" in v:
            return datetime.datetime.strptime(v, "%Y%m%dT%H%M%S"), False
        return datetime.datetime.strptime(v, "%Y%m%d"), True
    except ValueError:
        return None, False


def parse_events(path: pathlib.Path):
    if not path.exists():
        return []
    raw = unfold(path.read_text(encoding="utf-8", errors="replace"))
    events = []
    for block in re.findall(r"BEGIN:VEVENT(.*?)END:VEVENT", raw, re.S):
        fields = {}
        for line in block.strip().splitlines():
            if ":" not in line:
                continue
            key = line.split(":", 1)[0].split(";", 1)[0].upper()
            fields.setdefault(key, line)
        if "DTSTART" not in fields:
            continue
        start, all_day = parse_dt(fields["DTSTART"])
        if start is None:
            continue
        end, _ = parse_dt(fields.get("DTEND", fields["DTSTART"]))
        summary = fields.get("SUMMARY", "SUMMARY:").split(":", 1)[-1].strip()
        location = fields.get("LOCATION", "LOCATION:").split(":", 1)[-1].strip()
        rrule = fields.get("RRULE", "")
        events.append(
            {
                "start": start,
                "end": end,
                "all_day": all_day,
                "summary": summary,
                "location": location,
                "rrule": rrule,
            }
        )
    return events


def occurs_on(ev, day: datetime.date) -> bool:
    """Does this event happen on `day`? Handles weekly RRULEs with UNTIL."""
    start = ev["start"]
    if start.date() == day:
        return True

    rrule = ev["rrule"]
    if not rrule or "FREQ=WEEKLY" not in rrule.upper():
        return False
    if day < start.date():
        return False

    until = re.search(r"UNTIL=(\d{8})", rrule)
    if until:
        end_date = datetime.datetime.strptime(until.group(1), "%Y%m%d").date()
        if day > end_date:
            return False

    byday = re.search(r"BYDAY=([^;]+)", rrule)
    days = (
        {DAYMAP[d[-2:]] for d in byday.group(1).split(",") if d[-2:] in DAYMAP}
        if byday
        else {start.weekday()}
    )
    if day.weekday() not in days:
        return False

    interval = int((re.search(r"INTERVAL=(\d+)", rrule) or [0, "1"])[1])
    weeks = ((day - start.date()).days) // 7
    return weeks % interval == 0


def for_day(events, day: datetime.date):
    hits = [e for e in events if occurs_on(e, day)]
    return sorted(hits, key=lambda e: (e["all_day"], e["start"].time()))


def fmt(ev) -> str:
    if ev["all_day"]:
        when = "all day"
    else:
        when = ev["start"].strftime("%H:%M")
        if ev["end"] and ev["end"] > ev["start"]:
            when += "–" + ev["end"].strftime("%H:%M")
    line = f"  {when:<13} {ev['summary']}"
    if ev["location"]:
        line += f"  ({ev['location']})"
    return line


def upcoming_deadlines(day: datetime.date, horizon: int = 10):
    """Pull dated lines out of deadlines.md that fall inside the horizon."""
    if not DEADLINES.exists():
        return []
    out = []
    text = DEADLINES.read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines():
        for m in re.finditer(r"(20\d{2}-\d{2}-\d{2})", line):
            try:
                d = datetime.date.fromisoformat(m.group(1))
            except ValueError:
                continue
            delta = (d - day).days
            if 0 <= delta <= horizon:
                clean = re.sub(r"^[\s\-\*\|#]+", "", line).strip()
                clean = re.sub(r"\s*\|\s*", " · ", clean)
                out.append((delta, d, clean[:110]))
            break
    out.sort()
    seen, result = set(), []
    for delta, d, clean in out:
        if clean in seen:
            continue
        seen.add(clean)
        result.append((delta, d, clean))
    return result[:8]


def main():
    args = [a for a in sys.argv[1:]]
    week = "--week" in args
    args = [a for a in args if not a.startswith("--")]
    day = datetime.date.fromisoformat(args[0]) if args else datetime.date.today()

    events = parse_events(ICS)
    if not events:
        print(f"No calendar found at {ICS.relative_to(VAULT)}")
        return

    days = [day + datetime.timedelta(days=i) for i in range(7 if week else 1)]
    for d in days:
        todays = for_day(events, d)
        print(f"\n{d.strftime('%A %Y-%m-%d')}")
        if not todays:
            print("  (nothing scheduled)")
        for ev in todays:
            print(fmt(ev))

    due = upcoming_deadlines(day)
    if due:
        print("\nDue soon:")
        for delta, d, text in due:
            when = "TODAY" if delta == 0 else f"{delta}d"
            print(f"  {when:<6} {text}")


if __name__ == "__main__":
    main()
