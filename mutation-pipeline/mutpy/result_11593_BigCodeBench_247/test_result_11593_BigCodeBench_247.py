from result_11593_BigCodeBench_247 import task_func
import unittest
import pandas as pd
import random
class TestCases(unittest.TestCase):
    def test_default_parameters(self):
        random.seed(0)
        df = task_func()
        self.assertIsInstance(df, pd.DataFrame, "Return type should be a DataFrame.")
        self.assertEqual(len(df), 5000, "Default number of data points should be 5000.")
        self.assertAlmostEqual(df['Normalized Value'].mean(), 0, delta=0.1, msg="Mean should be close to 0.")
        self.assertAlmostEqual(df['Normalized Value'].std(), 1, delta=0.1, msg="Standard deviation should be close to 1.")
    def test_custom_parameters(self):
        random.seed(0)
        df = task_func(1000, 1.0, 5.0)
        self.assertEqual(len(df), 1000, "Number of data points should match the specified value.")
        self.assertTrue(df['Normalized Value'].min() >= -3, "Normalized values should be within a reasonable range.")
        self.assertTrue(df['Normalized Value'].max() <= 3, "Normalized values should be within a reasonable range.")
    def test_edge_case_empty(self):
        random.seed(0)
        with self.assertRaises(ValueError):
            task_func(0)
    def test_negative_data_points(self):
        random.seed(0)
        with self.assertRaises(ValueError):
            task_func(-100)
    def test_invalid_range(self):
        random.seed(0)
        with self.assertRaises(ValueError):
            task_func(1000, 5.0, 1.0)