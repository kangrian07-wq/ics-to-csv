import unittest
from ics_to_csv import parse_events, iso

ICS = """BEGIN:VCALENDAR
BEGIN:VEVENT
UID:1@example
SUMMARY:Team\\, weekly sync
DTSTART:20261224T090000Z
DTEND:20261224T100000Z
LOCATION:Room A\\; Building 2
DESCRIPTION:Line one\\nLine two
  continued
END:VEVENT
BEGIN:VEVENT
UID:2@example
SUMMARY:Holiday
DTSTART;VALUE=DATE:20261225
END:VEVENT
END:VCALENDAR
"""
class TestIcs(unittest.TestCase):
    def test_events_parsed(self):
        rows = parse_events(ICS)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["title"], "Team, weekly sync")
        self.assertEqual(rows[0]["start"], "2026-12-24T09:00:00Z")
        self.assertEqual(rows[0]["location"], "Room A; Building 2")
    def test_folded_and_escaped(self):
        self.assertEqual(parse_events(ICS)[0]["description"], "Line one\nLine two continued")
    def test_all_day_date(self):
        self.assertEqual(parse_events(ICS)[1]["start"], "2026-12-25")
        self.assertEqual(iso("20260101"), "2026-01-01")

if __name__ == "__main__":
    unittest.main()
