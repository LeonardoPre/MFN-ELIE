# Import third-party libraries
import unittest
import os
import tempfile
import json
from unittest.mock import patch

# Import the necessary module from the 'label_processing' module package
from label_processing.utils import *

class TestUtilityFunctions(unittest.TestCase):

    # Test check_dir function
    @patch('os.path.isdir')
    @patch('os.listdir')
    def test_check_dir(self, mock_listdir, mock_isdir):
        # Test with valid directory and jpg files
        mock_isdir.return_value = True
        mock_listdir.return_value = ['image1.jpg', 'image2.jpg']
        
        try:
            check_dir('/valid/dir')  # Mocked directory path
        except FileNotFoundError:
            self.fail("check_dir raised FileNotFoundError unexpectedly!")
        
        # Test with no jpg files
        mock_listdir.return_value = ['image1.png', 'image2.png']
        with self.assertRaises(FileNotFoundError):
            check_dir('/valid/dir')  # Mocked directory path
        
        # Test with invalid directory
        mock_isdir.return_value = False
        with self.assertRaises(FileNotFoundError):
            check_dir('/invalid/dir')  # Mocked directory path

    # Test generate_filename function
    def test_generate_filename(self):
        # Test with a valid file path
        original_path = os.path.join(os.path.dirname(__file__), '../testdata/cropped_pictures/BLF1562(11)-2_L_label_typed_3_printed.jpg')  # Define the file path
        appendix = 'processed'
        expected_filename = 'BLF1562(11)-2_L_label_typed_3_printed_processed'  # Expected output file name
        result = generate_filename(original_path, appendix)
        self.assertEqual(result, expected_filename)
        
        # Test with directory path (no file extension)
        original_path = os.path.join(os.path.dirname(__file__), '../testdata')  # Define directory path
        expected_filename = 'testdata_processed'  # Expected output directory name
        result = generate_filename(original_path, appendix)
        self.assertEqual(result, expected_filename)
        
        # Test with extension passed
        original_path = os.path.join(os.path.dirname(__file__), '../testdata/cropped_pictures/BLF1562(11)-2_L_label_typed_3_printed.jpg') 
        expected_filename = 'BLF1562(11)-2_L_label_typed_3_printed_processed.jpg'
        result = generate_filename(original_path, appendix, extension='jpg')
        self.assertEqual(result, expected_filename)

    # Test save_json function
    def test_save_json(self):
        # Create temporary directory to save the file
        with tempfile.TemporaryDirectory() as temp_dir:
            data = [{'ID': '123', 'text': 'example'}]
            filename = 'test_output.json'
            
            # Ensure directory exists before saving
            temp_data_dir = os.path.join(temp_dir, "../testdata")  # Define where the file will be saved
            os.makedirs(temp_data_dir, exist_ok=True)

            save_json(data, filename, temp_data_dir)
            
            # Check if the file is created
            filepath = os.path.join(temp_data_dir, filename)  # Final path to check
            self.assertTrue(os.path.exists(filepath))
            
            # Check file content
            with open(filepath, 'r', encoding='utf8') as f:
                loaded_data = json.load(f)
                self.assertEqual(loaded_data, data)

    # Test replace_nuri function
    def test_replace_nuri(self):
        # Test valid NURI format
        transcript = {'ID': '_u_123abc', 'text': 'Some text with _u_123abc'}
        result = replace_nuri(transcript)
        self.assertEqual(result['text'], 'http://coll.mfn-berlin.de/u/123abc')
        
        # Test valid Picturae NURI format
        transcript = {'ID': '_u_abcdef123456.jpg', 'text': 'Text with _u_abcdef123456.jpg'}
        result = replace_nuri(transcript)
        self.assertEqual(result['text'], 'http://coll.mfn-berlin.de/u/abcdef123456')
        
        # Test when no NURI pattern is present
        transcript = {'ID': 'no_nuri_pattern', 'text': 'No NURI pattern here'}
        result = replace_nuri(transcript)
        self.assertEqual(result['text'], 'No NURI pattern here')

if __name__ == '__main__':
    unittest.main()
