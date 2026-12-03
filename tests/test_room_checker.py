import copy
import unittest
from datetime import datetime

from src.room_checker import check_availability, BOOKINGS

NOW = datetime(2030, 1, 1, 8, 0)
DAY = datetime(2030, 1, 10, 11, 0)


class TestRoomChecker(unittest.TestCase):
    def test_ac1_past_start_rejected(self):
        ok, msg = check_availability("A101", datetime(2029, 12, 31, 9, 0), 60, now=NOW)
        self.assertFalse(ok)
        self.assertIn("future", msg)

    def test_ac2_zero_duration_rejected(self):
        ok, _ = check_availability("A101", DAY, 0, now=NOW)
        self.assertFalse(ok)

    def test_ac2_120_minutes_accepted(self):
        ok, _ = check_availability("A101", DAY, 120, now=NOW)
        self.assertTrue(ok)

    def test_ac6_121_minutes_rejected_with_clear_message(self):
        """Regression test for Issue #2 (feedback text from Issue #1)."""
        ok, msg = check_availability("A101", DAY, 121, now=NOW)
        self.assertFalse(ok)
        self.assertIn("121 minutes exceeds the maximum of 120 minutes", msg)

    def test_ac6_zero_duration_message(self):
        _, msg = check_availability("A101", DAY, 0, now=NOW)
        self.assertEqual(msg, "Duration must be greater than 0 minutes.")

    def test_ac3_overlap_unavailable(self):
        ok, msg = check_availability("A101", datetime(2030, 1, 10, 9, 30), 60, now=NOW)
        self.assertFalse(ok)
        self.assertIn("already booked", msg)

    def test_ac3_adjacent_interval_available(self):
        ok, _ = check_availability("A101", datetime(2030, 1, 10, 10, 0), 60, now=NOW)
        self.assertTrue(ok)

    def test_ac4_blocked_room_unavailable(self):
        ok, msg = check_availability("C303", DAY, 60, now=NOW)
        self.assertFalse(ok)
        self.assertIn("blocked", msg)

    def test_ac5_bookings_unchanged(self):
        before = copy.deepcopy(BOOKINGS)
        check_availability("A101", DAY, 60, now=NOW)
        check_availability("A101", DAY, 121, now=NOW)
        self.assertEqual(BOOKINGS, before)


if __name__ == "__main__":
    unittest.main()
