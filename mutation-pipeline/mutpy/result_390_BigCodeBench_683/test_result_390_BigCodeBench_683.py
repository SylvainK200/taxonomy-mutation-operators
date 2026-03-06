from result_390_BigCodeBench_683 import task_func
import unittest
import os
import yaml, math
class TestCases(unittest.TestCase):
    def base(self, yaml_path, key, contents, expected):
        # Create YAML file
        with open(yaml_path, 'w') as file:
            yaml.safe_dump(contents, file)
        # Run function
        data = task_func(yaml_path, key)
        # Check data
        self.assertEqual(data, expected)
        # Remove YAML file
        os.remove(yaml_path)
    def test_case_1(self):
        self.base('./data.yaml', 'ele', {'ele': 1, 'ale': 2, 'ile': 3}, {'ele': math.cos(1), 'ale': 2, 'ile': 3})
    def test_case_2(self):
        self.base('./y.yaml', 'zzz', {'zzz': 1, 'yyy': 2, 'xxx': 3}, {'zzz': math.cos(1), 'yyy': 2, 'xxx': 3})
    def test_case_3(self):
        self.base('./data.yaml', 'ale', {'ele': 1, 'ale': 2, 'ile': 3}, {'ele': 1, 'ale': math.cos(2), 'ile': 3})
    def test_case_4(self):
        self.base('./y.yaml', 'yyy', {'zzz': 1, 'yyy': 2, 'xxx': 3}, {'zzz': 1, 'yyy': math.cos(2), 'xxx': 3})
    def test_case_5(self):
        self.base('./data.yaml', 'ile', {'ele': 1, 'ale': 2, 'ile': 3}, {'ele': 1, 'ale': 2, 'ile': math.cos(3)})