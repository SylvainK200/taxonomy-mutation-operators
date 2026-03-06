from result_174_BigCodeBench_325 import task_func
import unittest
import shutil
import doctest
import tempfile
import os
class TestCases(unittest.TestCase):
    regex_pattern = r'\(.+?\)'
    def setUp(self) -> None:
        self.base_tmp_dir = tempfile.mkdtemp()
        self.temp_dir = f"{self.base_tmp_dir}/test"
        if not os.path.exists(self.temp_dir):
            os.mkdir(self.temp_dir)
    def tearDown(self) -> None:
        if os.path.exists(self.base_tmp_dir):
            shutil.rmtree(self.base_tmp_dir)
    def test_case_1(self):
        # Test with the first sample directory
        input_text = {
            "file1.txt": ['world', 'H', 'e', 'l', 'l', 'o', ' ', '!', ' '],
            "file2.txt": ['Greetings', ' ', 'e', 'v', 'e', 'r', 'y', 'o', 'n', 'e', '.'],
            "file3.txt": ['test', 'S', 'i', 'm', 'p', 'l', 'e', ' ', ' ', 'f', 'i', 'l', 'e', '.']
        }
        expected = {
            "file1.txt": [],
            "file2.txt": [],
            "file3.txt": []
        }
        for file_name, content in input_text.items():
            with open(os.path.join(self.temp_dir, file_name), "w") as file:
                file.write(''.join(content))
        result = task_func(self.temp_dir, self.regex_pattern)
        self.assertEqual(result, expected)
    def test_case_2(self):
        # Test with an empty directory
        result = task_func(self.temp_dir, self.regex_pattern)
        self.assertEqual(result, {})
    def test_case_3(self):
        # Test with a directory containing a text file with no matches
        with open(os.path.join(self.temp_dir, "file4.txt"), "w") as file:
            file.write("No matches here!")
        result = task_func(self.temp_dir, self.regex_pattern)
        self.assertEqual(result, {'file4.txt': []})
    
    def test_case_4(self):
        # Test with a directory containing a text file with multiple matches
        with open(os.path.join(self.temp_dir, "file5.txt"), "w") as file:
            file.write("(A)(B)(C)(D)")
        result = task_func(self.temp_dir, self.regex_pattern)
        self.assertEqual(result, {"file5.txt": ['(A)', '(B)', '(C)', '(D)']})
    
    def test_case_5(self):
        # Test with a directory containing a text file with special characters
        with open(os.path.join(self.temp_dir, "file6.txt"), "w") as file:
            file.write("Special (characters) like #, $, %")
        result = task_func(self.temp_dir, self.regex_pattern)
        self.assertEqual(result, {"file6.txt": ['(characters)']})