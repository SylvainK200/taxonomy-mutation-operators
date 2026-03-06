from result_96_BigCodeBench_180 import task_func
import unittest
from PIL import Image
import numpy as np
class TestCases(unittest.TestCase):
    def setUp(self):
        # Create a dummy image for testing
        self.dummy_img_path = "test_image.png"
        Image.fromarray(np.random.randint(0, 255, (20, 20, 3), dtype=np.uint8)).save(self.dummy_img_path)
    def tearDown(self):
        # Cleanup the dummy image
        os.remove(self.dummy_img_path)
    def test_scale_factors(self):
        results = task_func(self.dummy_img_path)
        self.assertEqual(len(results), 4)  # Check for 4 scale factors
    def test_return_type(self):
        results = task_func(self.dummy_img_path)
        for ax, img in results:
            self.assertIsInstance(ax, plt.Axes)
            self.assertIsInstance(img, np.ndarray)
    def test_scale_factor_effect(self):
        original_image = Image.open(self.dummy_img_path)
        original_size = original_image.size
        results = task_func(self.dummy_img_path)
        for _, img in results:
            self.assertNotEqual(img.shape[:2], original_size)  # Scaled image should differ in size
    def test_invalid_path(self):
        with self.assertRaises(FileNotFoundError):
            task_func("nonexistent.png")