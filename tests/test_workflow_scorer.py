import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import workflow_scorer as ws  # noqa: E402

HEADER = ",".join(ws.REQUIRED_COLUMNS) + "\n"


def make(**overrides):
    base = dict(
        name="Test",
        owner_role="Role",
        frequency_per_week=10,
        minutes_per_run=30,
        people_involved=2,
        rule_based=5,
        data_ready=5,
        risk_if_wrong=1,
        human_review=False,
    )
    base.update(overrides)
    return ws.Workflow(**base)


class ScoringTests(unittest.TestCase):
    def test_annual_hours(self):
        # 10 runs x 30 min = 5 hours/week x 2 people x 48 weeks = 480
        self.assertAlmostEqual(ws.annual_hours(make()), 480)

    def test_fit_score_best_case_is_100(self):
        self.assertAlmostEqual(ws.fit_score(make()), 100)

    def test_fit_score_worst_case(self):
        worst = make(rule_based=1, data_ready=1, risk_if_wrong=5)
        self.assertAlmostEqual(ws.fit_score(worst), 3 / 15 * 100)

    def test_review_lowers_recoverable_hours(self):
        auto = ws.recoverable_hours(make(human_review=False))
        reviewed = ws.recoverable_hours(make(human_review=True))
        self.assertGreater(auto, reviewed)
        self.assertAlmostEqual(auto, 480 * 0.85)
        self.assertAlmostEqual(reviewed, 480 * 0.60)

    def test_results_sorted_by_recoverable_hours(self):
        small = make(name="small", frequency_per_week=1)
        big = make(name="big", frequency_per_week=20)
        results = ws.score_all([small, big], weeks=48, hourly_cost=50)
        self.assertEqual([r.workflow.name for r in results], ["big", "small"])


class InputTests(unittest.TestCase):
    def _load(self, text):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as handle:
            handle.write(text)
            path = handle.name
        try:
            return ws.load_workflows(path)
        finally:
            os.remove(path)

    def test_valid_row_loads(self):
        rows = self._load(HEADER + "A,Ops,5,10,1,3,3,3,yes\n")
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0].human_review)

    def test_missing_column_raises(self):
        with self.assertRaises(ws.InputError):
            self._load("workflow,owner_role\nA,Ops\n")

    def test_out_of_range_scale_raises(self):
        with self.assertRaises(ws.InputError):
            self._load(HEADER + "A,Ops,5,10,1,9,3,3,yes\n")

    def test_bad_review_value_raises(self):
        with self.assertRaises(ws.InputError):
            self._load(HEADER + "A,Ops,5,10,1,3,3,3,maybe\n")

    def test_negative_number_raises(self):
        with self.assertRaises(ws.InputError):
            self._load(HEADER + "A,Ops,-5,10,1,3,3,3,yes\n")

    def test_empty_file_raises(self):
        with self.assertRaises(ws.InputError):
            self._load(HEADER)

    def test_sample_file_loads(self):
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "examples", "workflows.csv")
        self.assertGreaterEqual(len(ws.load_workflows(path)), 5)


if __name__ == "__main__":
    unittest.main()
