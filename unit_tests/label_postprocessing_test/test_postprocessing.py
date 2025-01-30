import unittest
import json
import os
from label_postprocessing.ocr_postprocessing import *

class TestTextProcessing(unittest.TestCase):
    def setUp(self):
        """ Set up sample test data from OCR JSON file. """
        file_path = "../testdata/ocr_google_vision.json"
        with open(file_path, "r") as f:
            self.ocr_data = json.load(f)
        
        self.sample_transcripts = {item["ID"]: item["text"] for item in self.ocr_data}
        self.test_output_file = "test_output.json"

    def test_count_mean_token_length(self):
        """ Test mean token length calculation. """
        tokens = ["ECUADOR", "NAPO", "Prov"]
        self.assertEqual(count_mean_token_length(tokens), 5.33)
        self.assertEqual(count_mean_token_length([]), 0)

    def test_is_plausible_prediction(self):
        """ Test plausible prediction detection. """
        self.assertTrue(is_plausible_prediction("ECUADOR NAPO Prov"))
        self.assertFalse(is_plausible_prediction("X!"))

    def test_correct_transcript(self):
        """ Test transcript correction. """
        self.assertEqual(correct_transcript("NAPO Prov."), "NAPO Prov")
        self.assertEqual(correct_transcript("00°39'10'S, 076° 26'W"), "003910S 076 26W")

    def test_is_nuri(self):
        """ Test NURI detection. """
        self.assertTrue(is_nuri("http://example.com"))
        self.assertFalse(is_nuri("NAPO Prov"))

    def test_is_empty(self):
        """ Test empty transcript detection. """
        self.assertTrue(is_empty(" "))
        self.assertFalse(is_empty("HOLOTYPE Camptocerus"))

    def test_save_transcripts(self):
        """ Test saving transcripts to CSV. """
        save_transcripts(self.sample_transcripts, "test_transcripts.csv")
        self.assertTrue(os.path.exists("test_transcripts.csv"))
        os.remove("test_transcripts.csv")

    def test_save_json(self):
        """ Test saving transcripts to JSON. """
        save_json(self.ocr_data, self.test_output_file)
        self.assertTrue(os.path.exists(self.test_output_file))
        os.remove(self.test_output_file)

    def test_process_ocr_output(self):
        """ Test OCR output processing with real dataset. """
        process_ocr_output("../testdata/ocr_google_vision.json")
        
        self.assertTrue(os.path.exists("nuris.csv"))
        self.assertTrue(os.path.exists("empty_transcripts.csv"))
        self.assertTrue(os.path.exists("plausible_transcripts.json"))
        self.assertTrue(os.path.exists("corrected_transcripts.json"))
        
        for file in ["nuris.csv", "empty_transcripts.csv", "plausible_transcripts.json", "corrected_transcripts.json"]:
            os.remove(file)

if __name__ == "__main__":
    unittest.main()
