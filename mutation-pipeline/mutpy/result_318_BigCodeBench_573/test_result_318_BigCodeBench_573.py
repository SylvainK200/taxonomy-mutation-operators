from result_318_BigCodeBench_573 import task_func
import unittest
import matplotlib.pyplot as plt
import numpy as np
class TestCases(unittest.TestCase):
    
    def test_default_length(self):
        df, ax = task_func()
        self.assertEqual(df.shape, (3, 2))
        self.assertTrue(all(df.index == ['Mean', 'Median', 'Standard Deviation']))
        self.assertTrue(all(df.columns == ['Array1', 'Array2']))
        self.assertIsInstance(ax, plt.Axes)
    
    def test_custom_length(self):
        df, ax = task_func(200)
        self.assertEqual(df.shape, (3, 2))
        self.assertTrue(all(df.index == ['Mean', 'Median', 'Standard Deviation']))
        self.assertTrue(all(df.columns == ['Array1', 'Array2']))
        self.assertIsInstance(ax, plt.Axes)
    
    def test_statistics_values(self):
        np.random.seed(42)  # Setting seed for reproducibility
        df, _ = task_func(1000)
        self.assertAlmostEqual(df['Array1']['Mean'], 0.4903, places=3)
        self.assertAlmostEqual(df['Array2']['Mean'], 0.5068, places=3)
        self.assertAlmostEqual(df['Array1']['Median'], 0.4968, places=3)
        self.assertAlmostEqual(df['Array2']['Median'], 0.5187, places=3)
        self.assertAlmostEqual(df['Array1']['Standard Deviation'], 0.2920, places=3)
        self.assertAlmostEqual(df['Array2']['Standard Deviation'], 0.2921, places=3)
    
    def test_negative_length(self):
        with self.assertRaises(ValueError):
            task_func(-50)
    
    def test_zero_length(self):
        df, ax = task_func(0)
        self.assertEqual(df.shape, (3, 2))
        self.assertTrue(all(df.index == ['Mean', 'Median', 'Standard Deviation']))
        self.assertTrue(all(df.columns == ['Array1', 'Array2']))
        self.assertIsInstance(ax, plt.Axes)