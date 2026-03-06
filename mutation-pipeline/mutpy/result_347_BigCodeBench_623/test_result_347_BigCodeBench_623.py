from result_347_BigCodeBench_623 import task_func
import unittest
import matplotlib.pyplot as plt
class TestCases(unittest.TestCase):
    def test_case_1(self):
        ax = task_func([[1, 2, 3], [50, 60, 70], [100, 110, 120]])
        self.assertIsInstance(ax, plt.Axes)
    def test_case_2(self):
        ax = task_func([[1, 5], [2, 6], [3, 7]])
        self.assertIsInstance(ax, plt.Axes)
    def test_case_3(self):
        ax = task_func([[10, 20, 30, 40], [15, 25, 35, 45]])
        self.assertIsInstance(ax, plt.Axes)
    def test_case_4(self):
        ax = task_func([[1000, 2000], [3000, 4000], [5000, 6000]])
        self.assertIsInstance(ax, plt.Axes)
    def test_case_5(self):
        ax = task_func([[-1, -2, -3], [-50, -60, -70], [-100, -110, -120]])
        self.assertIsInstance(ax, plt.Axes)