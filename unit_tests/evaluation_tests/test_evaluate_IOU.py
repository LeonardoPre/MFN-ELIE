import unittest
import pandas as pd
import numpy as np
from pathlib import Path
import os
from label_evaluation.iou_scores import *

class TestIOUModule(unittest.TestCase):
    def setUp(self):
        """ Set up test data from CSV file. """
        file_path = "../testdata/iou_scores.csv"
        self.df_concat = pd.read_csv(file_path)
        
        self.out_dir = Path("../testdata/output")
        self.out_dir.mkdir(parents=True, exist_ok=True)
        
    def test_calculate_iou(self):
        """ Test IOU calculation function. """
        iou = calculate_iou((259, 225, 2309, 860), ("label", 258.76, 222.87, 2310.09, 874.00))
        self.assertGreaterEqual(iou, 0)
        self.assertLessEqual(iou, 1)

    def test_comparison(self):
        """ Test comparison function using real data. """
        result_df = comparison(self.df_concat[['filename', 'class_pred', 'xmin_pred', 'ymin_pred', 'xmax_pred', 'ymax_pred']], 
                               self.df_concat[['filename', 'class_gt', 'xmin_gt', 'ymin_gt', 'xmax_gt', 'ymax_gt']])
        self.assertFalse(result_df.empty)
        self.assertIn("score", result_df.columns)

    def test_concat_frames(self):
        """ Test concatenation function using real data. """
        concatenated_df = concat_frames(self.df_concat[['filename', 'class_pred', 'xmin_pred', 'ymin_pred', 'xmax_pred', 'ymax_pred']], 
                                        self.df_concat[['filename', 'class_gt', 'xmin_gt', 'ymin_gt', 'xmax_gt', 'ymax_gt']])
        self.assertFalse(concatenated_df.empty)
        self.assertIn("score", concatenated_df.columns)

    def test_box_plot_iou(self):
        """ Test box plot generation. """
        fig = box_plot_iou(self.df_concat, self.out_dir / "accuracy.txt")
        self.assertIsNotNone(fig)

    def tearDown(self):
        """ Clean up test output files, handling permission errors. """
        for file in self.out_dir.iterdir():
            try:
                file.unlink()
            except PermissionError:
                print(f"Warning: Could not delete {file}, skipping.")
            except FileNotFoundError:
                pass  # File might have been deleted already
        try:
            self.out_dir.rmdir()  # Remove directory if empty
        except OSError:
            print(f"Warning: Could not remove directory {self.out_dir}, skipping.")


if __name__ == "__main__":
    unittest.main()
