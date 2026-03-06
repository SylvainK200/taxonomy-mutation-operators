from result_94_BigCodeBench_176 import task_func
import unittest
class TestCases(unittest.TestCase):
    def test_case_1(self):
        result = task_func(['8.8.8.8', '8.8.4.4'])
        expected = {'8.8.8.8': 'dns.google', '8.8.4.4': 'dns.google'}
        self.assertDictEqual(result, expected)
    def test_case_2(self):
        result = task_func(['8.8.4.4'])
        expected = {'8.8.4.4': 'dns.google'}
        self.assertDictEqual(result, expected)
    def test_case_3(self):
        result = task_func(['256.256.256.256'])
        expected = {'256.256.256.256': None}
        self.assertDictEqual(result, expected)
    def test_case_4(self):
        result = task_func([])
        expected = {}
        self.assertDictEqual(result, expected)
    def test_case_5(self):
        result = task_func(['1.1.1.1', '2.2.2.2'])
        expected_keys = ['1.1.1.1', '2.2.2.2']
        self.assertListEqual(list(result.keys()), expected_keys)