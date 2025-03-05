import unittest
import tempfile
from pathlib import Path
import cv2
import os

# Import the necessary module from the 'label_processing' module package
from label_processing.utils import * 

class TestUtils(unittest.TestCase):
    """
    A test suite for the utility functions in the label_processing module.
    """
    nuri_transcript = {"ID": "coll.mfn-berlin.de_u_43acfb_label_box_2.jpg", "text": "http   : //cl. \n mfn-berli.de\n /43acfb"}
    link = "http://coll.mfn-berlin.de/u/43acfb"
    
    
    def test_check_dir(self):
        """
        Test the check_dir function.

        This test checks if the check_dir function correctly handles directories with and without JPG files.
        """
        with tempfile.TemporaryDirectory() as tempdir:
            # Create a directory with a jpg file for testing
            dir_with_jpgs = Path(tempdir) / "not_empty"
            dir_with_jpgs.mkdir(parents=True, exist_ok=True)
            (dir_with_jpgs / "image.jpg").touch()

            # Create an empty directory for testing
            dir_without = Path(tempdir) / "output"
            dir_without.mkdir(parents=True, exist_ok=True)

            # Test directory with jpg file, should not raise an error
            self.assertIsNone(check_dir(dir_with_jpgs))

            # Test empty directory, should raise FileNotFoundError
            with self.assertRaises(FileNotFoundError):
                check_dir(dir_without)
    
    def test_generate_filename(self):
        """
        Test the generate_filename function.

        This test checks if the generate_filename function correctly generates filenames for files and directories.
        """
        mock_path_file = "../testdata/cropped_pictures/coll.mfn-berlin.de_u_1a8b13__Crambidae_sp_label_typed_1_printed.jpg"
        mock_path_dir = "../testdata/output"
        extension = ".jpg"
        appendix = "_test"
        filename_file  = generate_filename(mock_path_file, appendix, extension)
        filename_dir  = generate_filename(mock_path_dir, appendix, extension)
        self.assertEqual(filename_file, "coll.mfn-berlin.de_u_1a8b13__Crambidae_sp_label_typed_1_printed_test.jpg")
        self.assertEqual(filename_dir, "output_test.jpg")

    def test_check_text(self):
        """
        Test the check_text function.

        This test checks if the check_text function correctly identifies certain patterns in text.
        """
        pattern_1 = "http:/hello/world"
        pattern_2 = "CASENTO 56396"
        self.assertTrue(check_text(pattern_1))
        self.assertFalse(check_text(pattern_2))
    
    def test_replace_nuri_actual(self):
        """
        Test the replace_nuri function with a transcript containing a Nuri link.

        This test checks if the replace_nuri function correctly replaces the Nuri link in the transcript.
        """
        replaced = replace_nuri(self.nuri_transcript)
        self.assertEqual(replaced["text"], self.link)
    
    def test_replace_nuri_no_nuri(self):
        """
        Test the replace_nuri function with a transcript containing no Nuri link.

        This test checks if the replace_nuri function leaves the text unchanged when no Nuri link is present.
        """
        no_nuri_transcript = {"ID": "coll.mfn-berlin.de_u_43acfb_label_box_2.jpg",
                           "text": "Somewhere in Kasachstan"}
        replaced = replace_nuri(no_nuri_transcript)
        self.assertEqual(replaced["text"], no_nuri_transcript["text"])

    def test_process_qr_code_success(self):
        """
        Test the process_qr_code function when a valid QR code is detected.
        """
        with tempfile.NamedTemporaryFile(delete=False) as temp_img_file:
            temp_img_path = temp_img_file.name
            # Create a simple black image
            img = np.zeros((500, 500, 3), dtype=np.uint8)
            # QR code parameters
            qr = cv2.QRCodeDetector()
            # Create a simple QR code with 'Test QR'
            qr_code = qr.encode("Test QR")
            img = cv2.putText(img, "Test QR", (150, 250), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            cv2.imwrite(temp_img_path, img)

            # Test QR code detection
            result = process_qr_code(temp_img_path)
            self.assertEqual(result, "Test QR")
            os.remove(temp_img_path)

    def test_process_qr_code_fail(self):
        """
        Test the process_qr_code function when no QR code is detected.
        """
        with tempfile.NamedTemporaryFile(delete=False) as temp_img_file:
            temp_img_path = temp_img_file.name
            # Create a simple black image (no QR code)
            img = np.zeros((500, 500, 3), dtype=np.uint8)
            cv2.imwrite(temp_img_path, img)

            # Test QR code detection failure
            with self.assertRaises(ValueError):
                process_qr_code(temp_img_path)
            os.remove(temp_img_path)

    def test_process_qr_code_file_not_found(self):
        """
        Test the process_qr_code function when the image file does not exist.
        """
        fake_img_path = "../testdata/cropped_pictures/image.jpg"
        with self.assertRaises(FileNotFoundError):
            process_qr_code(fake_img_path)

if __name__ == '__main__':
    unittest.main()
