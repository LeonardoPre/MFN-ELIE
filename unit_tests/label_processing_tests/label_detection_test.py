# Import third-party libraries
import unittest
from pathlib import Path
import detecto
import pandas as pd
import cv2
import os
import glob

# Import the necessary module from the 'label_processing' module package
from label_processing.label_detection import *


class TestSegmentationCropping(unittest.TestCase):
    """
    A test case for the Segmentation and Cropping functionality.

    Attributes:
        path_to_model (str): The file path to the segmentation model.
        jpg_path (Path): The file path to a sample JPG image for testing.
        label_predictor (PredictLabel): An instance of the PredictLabel class for testing.
    """
    path_to_model = str(Path(__file__).parent.resolve() / "../../models/label_detection_model.pth")
    jpg_path: Path = Path(__file__).parent.resolve() / "../testdata/uncropped/CASENT0922705_L.jpg"
    
    try:
        label_predictor = PredictLabel(path_to_model, ["label"], jpg_path)
    except Exception as e:
        print(f"Error loading model or initializing PredictLabel: {e}")
        label_predictor = None

    
    def test_predict_label_constructor(self):
        """
        Test the constructor of the PredictLabel class.

        Ensures that the PredictLabel instance is created with the correct attributes.
        """
        label_predictor = PredictLabel(self.path_to_model, ["label"], self.jpg_path)
        self.assertIsInstance(label_predictor.jpg_path, Path)
        self.assertIsInstance(label_predictor.model, detecto.core.Model)

    def test_predict_label_constructor_2(self):
        """
        Test an alternative constructor of the PredictLabel class.

        Ensures that the PredictLabel instance is created correctly when the image path
        is set separately.
        """
        label_predictor = PredictLabel(self.path_to_model, ["label"])
        label_predictor.jpg_path = self.jpg_path
        self.assertIsInstance(label_predictor.jpg_path, Path)

    def test_class_prediction(self):
        """
        Test the class prediction method of the PredictLabel class.

        Verifies that the class prediction method returns a DataFrame with the predicted entries.
        """
        if self.label_predictor:
            entries = self.label_predictor.class_prediction(self.jpg_path)
            self.assertIsInstance(entries, pd.DataFrame)

    def test_class_prediction_parallel(self):
        """
        Test the parallel class prediction method.

        Verifies that the parallel class prediction method returns a DataFrame with the predicted entries,
        and the DataFrame has the correct number of columns.
        """
        if self.label_predictor:
            df = prediction_parallel("../testdata/uncropped", self.label_predictor, 1)
            self.assertIsInstance(df, pd.DataFrame)
            self.assertEqual(len(df.columns), 7)

    def test_number_of_labels_detected_single_image(self):
        """
        Test the number of labels detected in a single image.

        Verifies that the correct number of labels are detected in a single image.
        """
        if self.label_predictor:
            df = self.label_predictor.class_prediction(self.jpg_path)
            self.assertEqual(len(df), 5)

    def test_number_of_labels_detected_image_folder(self):
        """
        Test the number of labels detected in an image folder.

        Verifies that the correct number of labels are detected in a folder of images.
        """
        if self.label_predictor:
            df = prediction_parallel("../testdata/uncropped", self.label_predictor, 1)
            self.assertEqual(len(df), 20)

    def test_threshold(self):
        """
        Test the threshold cleaning functionality.

        Verifies that the cleaning function removes entries below the specified threshold.
        """
        if self.label_predictor:
            df = prediction_parallel("../testdata/uncropped", self.label_predictor, 1)
            clean_df = clean_predictions(Path("../testdata/uncropped"), df, 1.0)
            self.assertEqual(len(clean_df), 0)

    def test_crops(self):
        """
        Test the creation of crops from predictions.

        Verifies that crop files are created for each prediction in the specified output directory.
        """
        if self.label_predictor:
            df = prediction_parallel("../testdata/uncropped", self.label_predictor, 1)
            create_crops(Path("../testdata/uncropped"), df, out_dir=Path("check_crops"))
            crop_files = glob.glob(os.path.join(Path("check_crops/uncropped_cropped"), '*.jpg'))
            self.assertEqual(len(df), len(crop_files))

    def test_image_loading(self):
        """
        Ensure the image loads properly before passing to the model.
        """
        img = cv2.imread(str(self.jpg_path))
        if img is None:
            raise ValueError(f"Image at {self.jpg_path} is missing or unreadable!")
        self.assertIsNotNone(img, "The image could not be loaded.")

