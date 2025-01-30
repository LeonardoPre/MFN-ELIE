import unittest
import os
import shutil
from pathlib import Path
from PIL import Image
from label_processing.detect_empty_labels_module import *

class TestImageFilter(unittest.TestCase):
    """
    A test suite for the image filtering functions.
    """

    def setUp(self):
        """Create test directories and images before each test."""
        self.test_input_dir = Path("../testdata/cropped_pictures")
        self.test_output_dir = Path("../testdata/output")

        # Ensure input directory exists
        self.test_input_dir.mkdir(parents=True, exist_ok=True)
        self.test_output_dir.mkdir(parents=True, exist_ok=True)

        # Create sample test images
        self.dark_image_path = self.test_input_dir / "dark.jpg"
        self.light_image_path = self.test_input_dir / "light.jpg"

        # Create a dark image (mostly black)
        dark_image = Image.new("RGB", (100, 100), color=(0, 0, 0))
        dark_image.save(self.dark_image_path)

        # Create a light image (mostly white)
        light_image = Image.new("RGB", (100, 100), color=(255, 255, 255))
        light_image.save(self.light_image_path)

    def tearDown(self):
        """Clean up test directories after each test."""
        if self.test_output_dir.exists():
            shutil.rmtree(self.test_output_dir)

    def test_detect_dark_pixels(self):
        """Test detecting dark pixels in an image."""
        dark_image = Image.open(self.dark_image_path)
        light_image = Image.open(self.light_image_path)

        dark_ratio = detect_dark_pixels(dark_image, (0, 0, 100, 100))
        light_ratio = detect_dark_pixels(light_image, (0, 0, 100, 100))

        self.assertGreater(dark_ratio, 0.9)  # Should be close to 1 (mostly black)
        self.assertLess(light_ratio, 0.1)  # Should be close to 0 (mostly white)

    def test_is_empty(self):
        """Test whether an image is classified as empty."""
        dark_image = Image.open(self.dark_image_path)
        light_image = Image.open(self.light_image_path)

        # Expect the dark image to be "empty" (mostly black)
        self.assertTrue(is_empty(dark_image, crop_margin=0.1, threshold=0.9))

        # Expect the light image to be "not empty" (mostly white)
        self.assertFalse(is_empty(light_image, crop_margin=0.1, threshold=0.1))

    def test_find_empty_labels(self):
        """Test the classification of images into empty and not empty folders."""
        find_empty_labels(str(self.test_input_dir), str(self.test_output_dir), threshold=0.9, crop_margin=0.1)

        empty_folder = self.test_output_dir / "empty"
        not_empty_folder = self.test_output_dir / "not_empty"

        self.assertTrue((empty_folder / "dark.jpg").exists())  # Dark image should be in "empty"
        self.assertTrue((not_empty_folder / "light.jpg").exists())  # Light image should be in "not_empty"

    def test_find_empty_labels_handles_non_images(self):
        """Ensure non-image files are ignored without crashing."""
        non_image_file = self.test_input_dir / "test.txt"
        with open(non_image_file, "w") as f:
            f.write("This is a test file.")

        find_empty_labels(str(self.test_input_dir), str(self.test_output_dir), threshold=0.9, crop_margin=0.1)

        # Ensure the non-image file is NOT moved
        self.assertTrue(non_image_file.exists())

if __name__ == "__main__":
    unittest.main()
