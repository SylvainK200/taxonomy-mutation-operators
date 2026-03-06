from result_85_BigCodeBench_163 import task_func
import unittest
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
class TestCases(unittest.TestCase):
    def tearDown(self):
        # Cleanup any opened figures in matplotlib
        plt.close('all')
    def test_case_1(self):
        ax = task_func(5, 5)
        self.assertEqual(len(ax.patches), 25)  # 5 bars with 5 segments each, each segment represents a stacked part
    def test_case_2(self):
        ax = task_func(7, 3)
        self.assertEqual(len(ax.patches), 21)  # 7 bars with 3 segments each
    def test_case_3(self):
        ax = task_func(10, 2)
        self.assertEqual(len(ax.patches), 20)  # 10 bars with 2 segments each
    def test_case_4(self):
        with self.assertRaises(ValueError):  # Testing for more columns than categories
            ax = task_func(5, 6)
    def test_case_5(self):
        ax = task_func(3, 1)
        self.assertEqual(len(ax.patches), 3)  # 3 bars with 1 segment each