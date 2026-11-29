import unittest

from unseen_ids.calibration import Thresholds
from unseen_ids.evaluation import EvaluationScore, evaluate_pair


class EvaluationTests(unittest.TestCase):
    def test_strict_unknown_and_any_alert_have_different_counts(self):
        rows = [
            EvaluationScore("benign", 1, True),
            EvaluationScore("benign", 2),
            EvaluationScore("held-out", 2, True),
            EvaluationScore("held-out", 4),
            EvaluationScore("known", 4),
        ]
        result = evaluate_pair(iter(rows), Thresholds(1, 2, {}), unknown_family="held-out")
        self.assertEqual(result["pooled"].false_positive_rate, 1)
        self.assertEqual(result["worst_group"].false_positive_rate, 0.5)
        self.assertEqual(result["worst_group"].strict_unknown_recall, 0.5)
        self.assertEqual(result["worst_group"].unknown_any_alerts, 2)

    def test_missing_denominator_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "both benign"):
            evaluate_pair([], Thresholds(1, 2, {}), unknown_family="held-out")
