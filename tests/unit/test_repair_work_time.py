"""Contratos de HH por intervalo, independiente de Odoo."""

from datetime import datetime, timedelta
from unittest import TestCase

from repair_work_time_values import effective_hours, effective_seconds, overlaps


class TestRepairWorkTimeValues(TestCase):
    """Comprueba la duración efectiva de los tramos y los ajustes."""

    def test_observed_traces_keep_seconds_without_counting_pause(self):
        first_start = datetime(2026, 11, 30, 14, 12, 42)
        paused = datetime(2026, 11, 30, 14, 13, 15)
        resumed = datetime(2026, 11, 30, 14, 13, 23)
        finished = datetime(2026, 11, 30, 14, 13, 43)
        running = [(first_start, paused), (resumed, None)]
        closed = [(first_start, paused), (resumed, finished)]
        self.assertEqual(effective_seconds(running), 33)
        self.assertEqual(effective_seconds(running, at=finished), 53)
        self.assertEqual(effective_seconds(closed), 53)
        self.assertEqual(round(effective_hours(closed), 2), 0.01)

    def test_two_people_contribute_separately_and_adjustment_replaces_one_segment(self):
        start = datetime(2026, 11, 27, 8)
        end = start + timedelta(minutes=100)
        adjusted = start + timedelta(minutes=75)
        intervals = [(start, adjusted), (start, start + timedelta(hours=1))]
        self.assertEqual(effective_hours(intervals), 2.25)
        self.assertEqual(effective_hours([(start, end)]), 100 / 60)

    def test_no_overlap_at_adjacent_boundaries(self):
        start = datetime(2026, 11, 27, 8)
        end = start + timedelta(hours=1)
        self.assertFalse(overlaps(start, end, end, end + timedelta(hours=1)))
        self.assertTrue(overlaps(start, end, end - timedelta(minutes=1), end))
        self.assertTrue(overlaps(start, None, end, end + timedelta(hours=1)))
