from result_366_BigCodeBench_648 import task_func
import unittest
from datetime import datetime
class TestCases(unittest.TestCase):
    
    def test_case_1(self):
        result = task_func('2022-10-22')
        self.assertEqual(result, datetime(2022, 10, 24, 0, 0))
    
    def test_case_2(self):
        result = task_func('2022-10-28')
        self.assertEqual(result, datetime(2022, 10, 31, 0, 0))
    
    def test_case_3(self):
        result = task_func('2022-10-30')
        self.assertEqual(result, datetime(2022, 10, 31, 0, 0))
    
    def test_case_4(self):
        result = task_func('2022-10-31')
        self.assertEqual(result, datetime(2022, 11, 1, 0, 0))
    
    def test_case_5(self):
        result = task_func('2022-11-02')
        self.assertEqual(result, datetime(2022, 11, 3, 0, 0))