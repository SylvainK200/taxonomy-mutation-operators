from result_231_BigCodeBench_436 import task_func
import unittest
import string
class TestCases(unittest.TestCase):
    def test_case_1(self):
        # Test with a simple sentence
        s = "This is a test string."
        expected_output = {
            letter: s.lower().count(letter) for letter in string.ascii_lowercase
        }
        result, ax = task_func(s)
        self.assertEqual(result, expected_output)
        self.assertEqual(ax.get_title(), "Letter Frequencies")
        self.assertEqual(ax.get_xlabel(), "Letters")
        self.assertEqual(ax.get_ylabel(), "Frequency")
    def test_case_2(self):
        # Test with a string having all alphabets
        s = "abcdefghijklmnopqrstuvwxyz"
        expected_output = {letter: 1 for letter in string.ascii_lowercase}
        result, ax = task_func(s)
        self.assertEqual(result, expected_output)
        self.assertEqual(ax.get_title(), "Letter Frequencies")
        self.assertEqual(ax.get_xlabel(), "Letters")
        self.assertEqual(ax.get_ylabel(), "Frequency")
    def test_case_3(self):
        # Test with a string having no alphabets
        s = "1234567890!@#$%^&*()"
        expected_output = {letter: 0 for letter in string.ascii_lowercase}
        result, ax = task_func(s)
        self.assertEqual(result, expected_output)
        self.assertEqual(ax.get_title(), "Letter Frequencies")
        self.assertEqual(ax.get_xlabel(), "Letters")
        self.assertEqual(ax.get_ylabel(), "Frequency")
    def test_case_4(self):
        # Test with an empty string
        s = ""
        expected_output = {letter: 0 for letter in string.ascii_lowercase}
        result, ax = task_func(s)
        self.assertEqual(result, expected_output)
        self.assertEqual(ax.get_title(), "Letter Frequencies")
        self.assertEqual(ax.get_xlabel(), "Letters")
        self.assertEqual(ax.get_ylabel(), "Frequency")
    def test_case_5(self):
        # Test error handling
        for invalid in [123, []]:
            with self.assertRaises(Exception):
                task_func(invalid)
    def tearDown(self):
        plt.close("all")