# ics-to-csv

Convert iCalendar (`.ics`) events to CSV — title, start, end, location,
description, UID — so a calendar export opens cleanly in a spreadsheet.
Folded lines, escaped commas/semicolons/newlines, all-day dates, and
UTC timestamps are handled. Zero dependencies.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/ics-to-csv
cd ics-to-csv
python3 ics_to_csv.py examples/calendar.ics
python3 ics_to_csv.py my-calendar.ics -o events.csv
```

## Tests

```bash
python3 -m unittest -v
```
