from result_188_BigCodeBench_194 import task_func
import unittest
import numpy as np
class TestCases(unittest.TestCase):
    def test_case_1(self):
        data, color = task_func(100)
        self.assertEqual(len(data), 100)
        self.assertTrue(color in ['blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black'])
    def test_case_2(self):
        data, color = task_func(50)
        self.assertEqual(len(data), 50)
        self.assertTrue(color in ['blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black'])
    def test_case_3(self):
        data, color = task_func(150)
        self.assertEqual(len(data), 150)
        self.assertTrue(color in ['blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black'])
    def test_case_4(self):
        data, color = task_func(200)
        self.assertEqual(len(data), 200)
        self.assertTrue(color in ['blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black'])
    def test_case_5(self):
        data, color = task_func(250)
        self.assertEqual(len(data), 250)
        self.assertTrue(color in ['blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black'])