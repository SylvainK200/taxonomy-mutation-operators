from result_269_BigCodeBench_495 import task_func
import unittest
import pandas as pd
class TestCases(unittest.TestCase):
    report_columns = [
        "Groceries",
        "Entertainment",
        "Rent",
        "Utilities",
        "Miscellaneous",
    ]
    start_date = pd.to_datetime(["2023-01-01"]).day
    def _test_report_structure(self, report, days):
        self.assertIsInstance(report, pd.DataFrame)
        self.assertEqual(report.shape[0], days)
        self.assertEqual(report.shape[1], len(self.report_columns))
        self.assertEqual(list(report.columns), self.report_columns)
    def _test_report_data(self, report):
        self.assertFalse(report.isnull().values.any())
        self.assertTrue(pd.api.types.is_datetime64_ns_dtype(report.index))
        self.assertTrue(report.index.day.map(lambda d: d >= self.start_date).all())
        for col in report:
            self.assertTrue((report[col] >= 0).all() and (report[col] <= 100).all())
    def _test_report(self, report, days):
        self._test_report_structure(report, days)
        self._test_report_data(report)
    def test_case_1(self):
        # Test basic case with default parameters
        days = 7
        report = task_func(days)
        self._test_report(report, days)
    def test_case_2(self):
        # Test handling 0 days
        days = 0
        report = task_func(days)
        self._test_report(report, days)
    def test_case_3(self):
        # Test handling larger number of days
        days = 1000
        report = task_func(days)
        self._test_report(report, days)
    def test_case_4(self):
        # Test handling invalid inputs
        with self.assertRaises(ValueError):
            task_func(-1)
        with self.assertRaises(ValueError):
            task_func(None)
        with self.assertRaises(TypeError):
            task_func("-1")
    def test_case_5(self):
        # Test random seed reproducibility
        days = 100
        report1 = task_func(days, random_seed=42)
        report2 = task_func(days, random_seed=42)
        self.assertTrue(report1.equals(report2))
        self._test_report(report1, days)
        self._test_report(report2, days)
    def test_case_6(self):
        # Test random seed variation
        days = 100
        report1 = task_func(days, random_seed=24)
        report2 = task_func(days, random_seed=42)
        self.assertFalse(report1.equals(report2))
        self._test_report(report1, days)
        self._test_report(report2, days)