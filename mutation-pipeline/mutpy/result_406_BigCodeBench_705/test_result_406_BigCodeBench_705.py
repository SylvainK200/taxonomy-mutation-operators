from result_406_BigCodeBench_705 import task_func
import unittest
import pandas as pd
class TestCases(unittest.TestCase):
    def setUp(self):
        np.random.seed(0)
    def test_case_1(self):
        df = pd.DataFrame({'Value': np.random.normal(0, 1, 1000)})
        self.assertTrue(task_func(df, 'Value', 0.05))
    def test_case_2(self):
        df = pd.DataFrame({'Value': np.random.uniform(0, 1, 1000)})
        self.assertFalse(task_func(df, 'Value', 0.05))
    def test_case_3(self):
        df = pd.DataFrame({'Value': np.random.exponential(1, 1000)})
        self.assertFalse(task_func(df, 'Value', 0.05))
    def test_case_4(self):
        df = pd.DataFrame({'Value': np.random.lognormal(0, 1, 1000)})
        self.assertFalse(task_func(df, 'Value', 0.05))
    def test_case_5(self):
        df = pd.DataFrame({'Value': np.random.chisquare(1, 1000)})
        self.assertFalse(task_func(df, 'Value', 0.05))