from result_112_BigCodeBench_201 import task_func
import unittest
import pandas as pd
class TestCases(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({'A': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]})
    def test_valid_input(self):
        greater_avg, num_greater, ax = task_func(self.df, 'A', 5)
        self.assertTrue(len(greater_avg) > 0)
        self.assertTrue(num_greater >= 0)
    def test_invalid_column(self):
        with self.assertRaises(ValueError):
            task_func(self.df, 'B', 5)
    def test_invalid_value_type(self):
        with self.assertRaises(ValueError):
            task_func(self.df, 'A', 'five')
    def test_empty_dataframe(self):
        empty_df = pd.DataFrame()
        with self.assertRaises(ValueError):
            task_func(empty_df, 'A', 5)
    def test_no_values_greater_than_average(self):
        constant_df = pd.DataFrame({'A': [1, 1, 1, 1, 1]})
        greater_avg, num_greater, ax = task_func(constant_df, 'A', 5)
        self.assertEqual(len(greater_avg), 0)
        self.assertEqual(num_greater, 0)
    
    def test_norma_value(self):
        greater_avg, num_greater, ax = task_func(self.df, 'A', 5)
        
        self.assertEqual([6, 7, 8, 9, 10], list(greater_avg), "list contents should match the expected output")
        self.assertEqual(num_greater, 5, "value should match the expected output")