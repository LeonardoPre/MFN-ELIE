# Import third-party libraries
import unittest
import numpy as np

# Import the necessary module from the 'label_processing' module package
from label_processing.label_rotation import load_image, rotate_image

class TestImageRotationModule(unittest.TestCase):
    
    def test_load_image(self):
        img_path = "../testdata/not_empty/147843c0-06a7-496c-a156-0b139e843d62_label_front_0001_label_single.jpg"
        
        # Ensure the image can be loaded successfully
        image = load_image(img_path)
        self.assertIsInstance(image, np.ndarray, "Loaded image is not a numpy array!")
        self.assertGreater(image.size, 0, "Loaded image is empty!")

    def test_rotate_image(self):
        img_path = "../testdata/not_empty/147843c0-06a7-496c-a156-0b139e843d62_label_front_0001_label_single.jpg"
        angle = 1  # Rotate by 90 degrees
        
        # Load the image
        image = load_image(img_path)
        
        # Rotate the image
        rotated_image = rotate_image(image, angle)
        
        # Ensure the rotated image is still a numpy array and has a shape
        self.assertIsInstance(rotated_image, np.ndarray, "Rotated image is not a numpy array!")
        self.assertEqual(len(rotated_image.shape), 3, "Rotated image does not have 3 dimensions (height, width, channels)!")

if __name__ == '__main__':
    unittest.main()
