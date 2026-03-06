from result_178_BigCodeBench_333 import task_func
import unittest
import random
class TestCases(unittest.TestCase):
    
    def test_empty_list(self):
        random.seed(0)
        rand_list, least_k = task_func(0, 0)
        self.assertEqual(rand_list, [])
        self.assertEqual(least_k, [])
    def test_k_larger_than_list_length(self):
        random.seed(0)
        rand_list, least_k = task_func(5, 10)
        self.assertEqual(len(rand_list), 10)
        self.assertEqual(len(least_k), 5)
    def test_sorted_list(self):
        random.seed(0)
        rand_list, least_k = task_func(100, 3)
        self.assertEqual(least_k, sorted(rand_list)[:3])
    def test_least_k_sorted(self):
        random.seed(0)
        rand_list, least_k = task_func(100, 5, 100, 100)
        self.assertEqual(least_k, sorted(least_k)[:5])
    
    def test_least_k_sorted_first(self):
        random.seed(0)
        rand_list, least_k = task_func(100, 5)
        self.assertEqual(least_k[0], sorted(least_k)[0])