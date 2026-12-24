#!/usr/bin/env python3
"""Convert iCalendar (.ics) events to CSV.

Calendar exports are hard to eyeball in a spreadsheet. This reads every
VEVENT, unfolds wrapped lines, unescapes text, and writes clean CSV.
Standard library only.
"""
import argparse, csv, re, sys

def unfold(text):
    lines = []
    for raw in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if raw[:1] in (" ", "\t") and lines:
            lines[-1] += raw[1:]
        elif raw.strip():
            lines.append(raw)
    return lines

def unescape(value):
    return (value.replace("\\n", "\n").replace("\\N", "\n")
            .replace("\\,", ",").replace("\\;", ";").replace("\\\\", "\\"))

def iso(value):
    m = re.match(r"^(\d{4})(\d{2})(\d{2})(?:T(\d{2})(\d{2})(\d{2})(Z)?)?$", value.strip())
    if not m:
        return value.strip()
    y, mo, d, h, mi, s, z = m.groups()
    if h is None:
        return f"{y}-{mo}-{d}"
    return f"{y}-{mo}-{d}T{h}:{mi}:{s}{'Z' if z else ''}"

def parse_events(text):
    events, current = [], None
    for line in unfold(text):
        if line == "BEGIN:VEVENT":
            current = {}
        elif line == "END:VEVENT" and current is not None:
            events.append(current); current = None
        elif current is not None and ":" in line:
            name, _, value = line.partition(":")
            current[name.split(";")[0].upper()] = value
    return [{
        "title": unescape(e.get("SUMMARY", "")),
        "start": iso(e.get("DTSTART", "")),
        "end": iso(e.get("DTEND", "")),
        "location": unescape(e.get("LOCATION", "")),
        "description": unescape(e.get("DESCRIPTION", "")),
        "uid": e.get("UID", ""),
    } for e in events]

def main(argv=None):
    p = argparse.ArgumentParser(description="Convert .ics events to CSV.")
    p.add_argument("file", help=".ics file (or - for stdin)")
    p.add_argument("-o", "--output", help="write CSV here (default: stdout)")
    a = p.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    rows = parse_events(text)
    out = open(a.output, "w", encoding="utf-8", newline="") if a.output else sys.stdout
    w = csv.DictWriter(out, fieldnames=["title","start","end","location","description","uid"])
    w.writeheader(); w.writerows(rows)
    if a.output: out.close()
    print(f"{len(rows)} events", file=sys.stderr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
