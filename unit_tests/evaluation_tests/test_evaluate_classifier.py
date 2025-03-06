import unittest
import pandas as pd
from pathlib import Path
import os
from label_evaluation.accuracy_classifier import *

class TestMetricsFunctions(unittest.TestCase):
    def setUp(self):
        """ Set up test data from CSV file. """
        file_path = "../testdata/gt_pred_classiferHP.csv"
        df = pd.read_csv(file_path, sep=';')
        
        self.pred = df['pred']
        self.gt = df['gt']
        self.target_names = list(set(self.gt.unique()))  # Extract unique class labels
        self.out_dir = Path("../testdata/output")
        self.out_dir.mkdir(parents=True, exist_ok=True)
        
    def test_metrics(self):
        """ Test metrics function output. """
        report = metrics(self.target_names, self.pred, self.gt, self.out_dir)
        
        # Check if report is a non-empty string
        self.assertIsInstance(report, str)
        self.assertTrue(len(report) > 0)
        
        # Check if file is created
        report_path = self.out_dir / "classification_report.txt"
        self.assertTrue(report_path.exists())
        
        # Check if file contains accuracy score
        with open(report_path, 'r') as file:
            content = file.read()
            self.assertIn("Accuracy Score", content)
    
    def test_cm(self):
        """ Test confusion matrix function output. """
        cm(self.target_names, self.pred, self.gt, self.out_dir)
        
        # Check if confusion matrix image is saved
        filename = f"{self.out_dir.stem}_cm.png"
        cm_path = self.out_dir / filename
        self.assertTrue(cm_path.exists())

    def tearDown(self):
        for file in Path("../testdata/output").glob("*"):
            try:
                file.unlink()
            except PermissionError:
                print(f"Warning: Could not delete {file}, skipping.")
            except FileNotFoundError:
                pass


if __name__ == "__main__":
    unittest.main()
