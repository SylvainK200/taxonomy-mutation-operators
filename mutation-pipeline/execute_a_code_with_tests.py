import io
import types
import unittest
from execute_code import execute_code


class TestResults:
    def __init__(self):
        self.wasSuccessful = False
        self.testsRun = 0
        self.failures = []
        self.errors = []

def test_full_code(full_code):
    try:
        namespace = execute_code(full_code, 3)
        # Load the tests
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(namespace["TestCases"])
        # Suppress default test output
        stream = io.StringIO()
        runner = unittest.TextTestRunner(stream=stream, verbosity=0)
        result = runner.run(suite)
        test_results = TestResults()
        test_results.wasSuccessful = result.wasSuccessful()
        test_results.testsRun = result.testsRun
        test_results.failures = result.failures
        test_results.errors = result.errors
        return test_results
    except:
        test_results = TestResults()
        test_results.wasSuccessful = False
        test_results.testsRun = 0
        test_results.failures = []
        test_results.errors =[]
        return test_results
    
