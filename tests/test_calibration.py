from fractions import Fraction
import unittest

from unseen_ids.calibration import BenignScore, calibrate


class CalibrationTests(unittest.TestCase):
    def test_pair_accounts_for_fixed_alert_and_ties(self):
        rows = [
            BenignScore("a", 10, True), BenignScore("a", 8),
            BenignScore("a", 8), BenignScore("a", 7),
            BenignScore("b", 4), BenignScore("b", 3),
            BenignScore("b", 2), BenignScore("b", 1),
        ]
        result = calibrate(rows, budget=Fraction(1, 4), min_group_size=4, min_groups=2)
        self.assertEqual(result.pooled, 8)
        self.assertEqual(result.group_thresholds, {"a": 8, "b": 3})
        self.assertEqual(result.worst_group, 8)
        self.assertEqual(sum(r.known_alert or r.novelty > result.worst_group
                             for r in rows if r.group == "a"), 1)

    def test_group_can_require_stricter_threshold(self):
        rows = [BenignScore("a", x) for x in (9, 8, 7, 6)]
        rows += [BenignScore("b", x) for x in (4, 3, 2, 1)]
        result = calibrate(rows, budget=Fraction(1, 4), min_group_size=4, min_groups=2)
        self.assertEqual((result.pooled, result.worst_group), (7, 8))

    def test_checks_support_and_impossible_gate(self):
        rows = [BenignScore("a", 1, True)]
        with self.assertRaisesRegex(ValueError, "support"):
            calibrate(rows)
        with self.assertRaisesRegex(ValueError, "exceeds"):
            calibrate(rows, min_group_size=1, min_groups=1)
